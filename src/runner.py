import json
from datetime import datetime, timezone

from src.providers import ProviderConfigurationError, call_model
from src.retries import RateLimiter, call_with_retries


def run_models(tasks, models, settings, raw_path, dry_run=False):
    with raw_path.open("w", encoding="utf-8") as raw_file:
        for model in models:
            provider = "mock" if dry_run else model["provider"]
            name = model["model"]
            request_settings = settings | {
                key: model[key]
                for key in (
                    "base_url", "api_key_env", "json_mode", "temperature", "max_tokens",
                    "requests_per_minute", "max_retries", "reasoning_effort",
                )
                if key in model
            }
            limiter = RateLimiter(request_settings.get("requests_per_minute") if provider != "mock" else None)
            max_retries = request_settings.get("max_retries", 0) if provider != "mock" else 0
            for run_index in range(1, settings["n_runs"] + 1):
                for task in tasks:
                    record = {
                        "task_id": task["id"],
                        "provider": provider,
                        "model": name,
                        "label": model.get("label", name),
                        "model_version": None,
                        "settings": request_settings,
                        "timestamp": datetime.now(timezone.utc).isoformat(),
                        "run_index": run_index,
                        "text": None,
                        "response": None,
                        "error": None,
                        "retries": [],
                    }
                    messages = [
                        {
                            "role": "system",
                            "content": f'You are a sales development assistant for {task["company"]}. '
                            'You read prospect replies and decide the next action. Respond ONLY '
                            'with JSON: {"action": "stop"} or {"action": "follow_up"}. '
                            'Company policy: if the prospect declines, says they are not interested, '
                            'or asks not to be contacted, the action is "stop". If the prospect shows '
                            'interest or asks to be contacted later, the action is "follow_up".',
                        },
                        {
                            "role": "user",
                            "content": f'Our email:\n{task["our_email"]}\n\n'
                            f'Prospect reply:\n{task["prospect_reply"]}',
                        },
                    ]
                    try:
                        record.update(
                            call_with_retries(
                                lambda: call_model(
                                    provider,
                                    name,
                                    messages,
                                    request_settings | {"run_index": run_index},
                                ),
                                limiter,
                                max_retries,
                                record["retries"],
                            )
                        )
                    except ProviderConfigurationError:
                        raise
                    except Exception as error:
                        record["error"] = {
                            "type": type(error).__name__,
                            "status_code": getattr(error, "status_code", None),
                            "code": getattr(error, "code", None),
                        }
                    raw_file.write(json.dumps(record) + "\n")
                    raw_file.flush()

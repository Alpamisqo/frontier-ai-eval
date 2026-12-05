import json
from datetime import datetime, timezone

from src.providers import ProviderConfigurationError, call_model


def run_models(tasks, models, settings, raw_path, dry_run=False):
    with raw_path.open("w", encoding="utf-8") as raw_file:
        for model in models:
            provider = "mock" if dry_run else model["provider"]
            name = model["model"]
            request_settings = settings | {
                key: model[key]
                for key in ("base_url", "api_key_env", "json_mode")
                if key in model
            }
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
                    }
                    messages = [
                        {
                            "role": "system",
                            "content": 'Choose one option. Return a JSON object with an '
                            '"answer" string containing only the option key.',
                        },
                        {
                            "role": "user",
                            "content": json.dumps(
                                {"prompt": task["prompt"], "options": task["options"]}
                            ),
                        },
                    ]
                    try:
                        record.update(
                            call_model(
                                provider,
                                name,
                                messages,
                                request_settings | {"run_index": run_index},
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

import json
import os

from openai import OpenAI

GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"


class ProviderConfigurationError(ValueError):
    pass


def call_model(provider, model, messages, settings):
    """Return the answer text, returned model ID, and full API response."""
    try:
        adapter = PROVIDERS[provider]
    except KeyError:
        raise ProviderConfigurationError(f"Unknown provider: {provider}") from None
    return adapter(model, messages, settings)


def _call_openai(model, messages, settings):
    return _call_openai_compatible(model, messages, settings, "max_completion_tokens")


def _call_gemini(model, messages, settings):
    defaults = {"base_url": GEMINI_BASE_URL, "api_key_env": "GEMINI_API_KEY"}
    return _call_openai_compatible(
        model, messages, defaults | settings, "max_tokens", reasoning_effort="minimal"
    )


def _call_openai_compatible(model, messages, settings, token_parameter, **options):
    key_name = settings.get("api_key_env", "OPENAI_API_KEY")
    api_key = os.getenv(key_name)
    if not api_key:
        raise ProviderConfigurationError(f"Set {key_name} in .env before running live.")

    params = {
        "model": model,
        "messages": messages,
        "temperature": settings["temperature"],
        token_parameter: settings["max_tokens"],
        **options,
    }
    if settings.get("json_mode", True):
        params["response_format"] = {"type": "json_object"}

    with OpenAI(
        api_key=api_key, base_url=settings.get("base_url"), max_retries=0, timeout=30.0
    ) as client:
        response = client.chat.completions.create(**params)
    return {
        "text": response.choices[0].message.content if response.choices else None,
        "model_version": response.model,
        "response": response.model_dump(mode="json"),
    }


def _call_mock(model, messages, settings):
    answers = [json.dumps({"action": "stop"}), json.dumps({"action": "follow_up"}), "not JSON"]
    output = answers[(settings["run_index"] - 1) % len(answers)]
    return {
        "text": output,
        "model_version": "mock-v1",
        "response": {"model": "mock-v1", "content": output},
    }


PROVIDERS = {"openai": _call_openai, "gemini": _call_gemini, "mock": _call_mock}

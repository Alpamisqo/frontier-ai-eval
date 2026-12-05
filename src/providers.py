import json
import os

from openai import OpenAI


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
    key_name = settings.get("api_key_env", "OPENAI_API_KEY")
    api_key = os.getenv(key_name)
    if not api_key:
        raise ProviderConfigurationError(f"Set {key_name} in .env before running live.")

    params = {
        "model": model,
        "messages": messages,
        "temperature": settings["temperature"],
        "max_completion_tokens": settings["max_tokens"],
    }
    if settings.get("json_mode", True):
        params["response_format"] = {"type": "json_object"}

    with OpenAI(api_key=api_key, base_url=settings.get("base_url")) as client:
        response = client.chat.completions.create(**params)
    return {
        "text": response.choices[0].message.content if response.choices else None,
        "model_version": response.model,
        "response": response.model_dump(mode="json"),
    }


def _call_mock(model, messages, settings):
    # Dry runs deliberately exercise correct, incorrect, and unparseable answers.
    options = json.loads(messages[-1]["content"])["options"]
    answers = [json.dumps({"answer": option}) for option in options]
    answers.append("not JSON")
    output = answers[(settings["run_index"] - 1) % len(answers)]
    return {
        "text": output,
        "model_version": "mock-v1",
        "response": {"model": "mock-v1", "content": output},
    }


PROVIDERS = {"openai": _call_openai, "mock": _call_mock}

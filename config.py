SETTINGS = {"temperature": 0, "max_tokens": 128, "n_runs": 3}

LANGUAGE_RESOURCE_LEVELS = {
    **dict.fromkeys(("en", "es", "fr", "ja", "ko", "zh", "ru", "ar", "hi"), "high"),
    **dict.fromkeys(("ms", "nb", "kk", "uz"), "medium"),
    **dict.fromkeys(("kaa", "ky", "tg", "tk", "ga"), "low"),
}

MODELS = [
    {
        "provider": "gateway",
        "model": "openai/gpt-6.1-terra",
        "reasoning_effort": "none",
        "max_retries": 2,
    },
    {
        "provider": "gateway",
        "model": "anthropic/claude-sonnet-5",
        "reasoning_effort": "none",
        "temperature": None,
        "max_retries": 2,
    },
    {
        "provider": "gateway",
        "model": "google/gemini-3.8-flash",
        "reasoning_effort": "low",
        "max_tokens": 512,
        "max_retries": 2,
    },
]

FREE_GATEWAY_MODELS = [
    {
        "provider": "gateway",
        "model": "openai/gpt-5-nano",
        "reasoning_effort": "minimal",
        "max_retries": 4,
    },
    {
        "provider": "gateway",
        "model": "google/gemini-2.5-flash",
        "max_tokens": 512,
        "max_retries": 4,
    },
    {
        "provider": "gateway",
        "model": "openai/gpt-oss-120b",
        "max_retries": 4,
    },
]

AI_STUDIO_MODELS = [
    {
        "provider": "gemini",
        "model": "gemini-3.1-flash-lite",
        "max_tokens": 512,
        "requests_per_minute": 5,
        "max_retries": 2,
    },
]

MODAL_MODELS = [
    {
        "provider": "openai",
        "model": "Qwen/Qwen2.5-7B-Instruct",
        "label": "qwen",
        "base_url_env": "MODAL_QWEN_BASE_URL",
        "api_key_env": "VLLM_API_KEY",
    },
    {
        "provider": "openai",
        "model": "unsloth/Llama-3.1-8B-Instruct",
        "label": "llama",
        "base_url_env": "MODAL_LLAMA_BASE_URL",
        "api_key_env": "VLLM_API_KEY",
    },
    {
        "provider": "openai",
        "model": "unsloth/gemma-3-4b-it",
        "label": "gemma",
        "base_url_env": "MODAL_GEMMA_BASE_URL",
        "api_key_env": "VLLM_API_KEY",
    },
    {
        "provider": "openai",
        "model": "mistralai/Mistral-7B-Instruct-v0.3",
        "label": "mistral",
        "base_url_env": "MODAL_MISTRAL_BASE_URL",
        "api_key_env": "VLLM_API_KEY",
    },
]

TRANSLATION_MODEL = {
    "provider": "gemini",
    "model": "gemini-3.8-flash",
    "reasoning_effort": "low",
    "requests_per_minute": 5,
    "max_retries": 2,
}

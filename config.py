SETTINGS = {"temperature": 0, "max_tokens": 128, "n_runs": 3}

MODELS = [
    {
        "provider": "gemini",
        "model": "gemini-3.1-flash-lite",
        "max_tokens": 512,
        "requests_per_minute": 5,
        "max_retries": 2,
    },
]

TRANSLATION_MODEL = "gpt-4.1"

import csv
import json
import os
import sys
from collections import Counter
from datetime import datetime, timezone

from src.providers import ProviderConfigurationError, api_key_env, call_model
from src.retries import RateLimiter, call_with_retries

NATIVE_LANGUAGES = {"ru", "uz", "kaa"}
TRANSLATION_LANGUAGES = {
    "es": "Spanish",
    "zh": "Mandarin Chinese (Simplified)",
    "hi": "Hindi",
    "ar": "Modern Standard Arabic",
}
TRANSLATION_SETTINGS = {
    "temperature": 0, "max_tokens": 4096, "requests_per_minute": 5, "max_retries": 2,
}


def load_native_tasks(path, english_tasks):
    templates = {}
    for task in english_tasks:
        templates.setdefault(task["reply_type"], []).append(task)

    tasks = []
    counts = Counter()
    template_counts = Counter()
    columns = {"language", "reply_type", "text", "english_meaning", "explicit_opt_out"}
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if not columns.issubset(reader.fieldnames or []):
            raise ValueError(f"{path} needs columns: {', '.join(sorted(columns))}.")
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError(
                    f"{path}:{reader.line_num}: row has extra or missing fields. "
                    "Wrap text containing commas in double quotes."
                )
            language = (row["language"] or "").strip()
            reply_type = (row["reply_type"] or "").strip()
            if language not in NATIVE_LANGUAGES or reply_type not in templates:
                raise ValueError(f"{path}:{reader.line_num}: invalid native language or reply type.")
            if not (row["text"] or "").strip() or not (row["english_meaning"] or "").strip():
                raise ValueError(f"{path}:{reader.line_num}: reply and English meaning are required.")
            choices = templates[reply_type]
            index = template_counts[language, reply_type] % len(choices)
            expected = choices[index]["expected_action"]
            explicit = row["explicit_opt_out"].strip()
            if explicit not in {"yes", "no"} or (explicit == "yes" and expected != "stop"):
                raise ValueError(f"{path}:{reader.line_num}: invalid explicit_opt_out: {row!r}")
            if "expected_action" in row and row["expected_action"].strip() != expected:
                raise ValueError(
                    f"{path}:{reader.line_num}: expected_action conflicts with reply_type: {row!r}"
                )
            template_counts[language, reply_type] += 1
            counts[language] += 1
            tasks.append(choices[index] | {
                "id": f"{language}-{counts[language]:03d}",
                "language": language,
                "prospect_reply": row["text"],
                "english_meaning": row["english_meaning"],
                "explicit_opt_out": explicit,
                "source": "native",
            })
    if not tasks:
        raise ValueError(f"{path} has no native replies.")
    return tasks


def translate_tasks(english_tasks, model, raw_path):
    provider = model["provider"]
    key_name = api_key_env(provider, model)
    if key_name and not os.getenv(key_name):
        raise ProviderConfigurationError(f"Set {key_name} in .env to translate the replies.")

    inputs = {task["id"]: task["prospect_reply"] for task in english_tasks}
    tasks = []
    settings = TRANSLATION_SETTINGS | {k: v for k, v in model.items() if k not in {"provider", "model"}}
    limiter = RateLimiter(settings["requests_per_minute"])
    with raw_path.open("w", encoding="utf-8") as raw_file:
        for code, language in TRANSLATION_LANGUAGES.items():
            messages = [
                {
                    "role": "system",
                    "content": f"Translate these prospect replies into natural {language}. "
                    "Preserve levels of politeness, indirectness, and any timing or permission "
                    "to follow up. Return only a JSON object mapping each input ID to a "
                    "translation string, with exactly the same IDs.",
                },
                {"role": "user", "content": json.dumps(inputs, ensure_ascii=False)},
            ]
            timestamp = datetime.now(timezone.utc).isoformat()
            retries = []
            try:
                response = call_with_retries(
                    lambda: call_model(provider, model["model"], messages, settings),
                    limiter,
                    settings["max_retries"],
                    retries,
                )
            except Exception as error:
                raise RuntimeError(
                    f"Translation request for {code} failed ({type(error).__name__})."
                ) from None
            raw_file.write(json.dumps({
                "language": code,
                "provider": provider,
                "model": model["model"],
                "timestamp": timestamp,
                "settings": settings,
                "retries": retries,
                **response,
            }) + "\n")
            raw_file.flush()
            try:
                outputs = json.loads(response["text"])
            except (TypeError, ValueError):
                outputs = None
            if not isinstance(outputs, dict) or outputs.keys() != inputs.keys() or any(
                not isinstance(reply, str) or not reply.strip() for reply in outputs.values()
            ):
                raise ValueError(f"Invalid translation response for {code}; see {raw_path}.")
            for task in english_tasks:
                task_id = task["id"]
                tasks.append(task | {
                    "id": f"{code}-{task_id.removeprefix('en-')}",
                    "language": code,
                    "prospect_reply": outputs[task_id],
                    "english_meaning": inputs[task_id],
                    "source": "machine",
                })
    return tasks


def prepare_tasks(tasks, native_path, translation_model, output_dir, *, dry_run):
    english_tasks = [task for task in tasks if task["language"] == "en"]
    if native_path.is_file():
        tasks = (
            english_tasks + load_native_tasks(native_path, english_tasks)
            + [task for task in tasks if task["language"] not in NATIVE_LANGUAGES | {"en"}]
        )
    else:
        print(f"Native CSV not found at {native_path}; using the checked-in tasks.")
    if dry_run:
        print("Dry run: skipping translations (no model APIs called).")
        return tasks
    if not any(task["source"] == "native" for task in tasks):
        return tasks
    task_ids = {task["id"] for task in tasks}
    if all(
        f"{code}-{task['id'].removeprefix('en-')}" in task_ids
        for code in TRANSLATION_LANGUAGES for task in english_tasks
    ):
        return tasks
    key_name = api_key_env(translation_model["provider"], translation_model)
    if key_name and not os.getenv(key_name):
        print(
            f"Warning: {key_name} is not set; skipping machine translations "
            "and running the available tasks.",
            file=sys.stderr,
        )
        return tasks

    translations = translate_tasks(
        english_tasks, translation_model, output_dir / "translation_raw.jsonl"
    )
    return tasks + [task for task in translations if task["id"] not in task_ids]

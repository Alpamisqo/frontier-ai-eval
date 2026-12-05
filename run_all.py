import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv

from config import MODELS, SETTINGS
from grade import grade_responses
from report import write_report
from src.providers import ProviderConfigurationError
from src.runner import run_models

ROOT = Path(__file__).resolve().parent


def read_jsonl(path):
    with path.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def load_tasks(path):
    tasks = read_jsonl(path)
    seen = set()
    for task in tasks:
        task_id = task["id"]
        if task_id in seen:
            raise ValueError(f"Duplicate task ID {task_id!r} in {path}. Use unique IDs.")
        seen.add(task_id)
    return tasks


def validate_models(models):
    seen = set()
    for model in models:
        label = model.get("label", model["model"])
        if label in seen:
            raise ValueError(f"Duplicate model label {label!r} in config.py. Set unique labels.")
        seen.add(label)


def write_jsonl(path, rows):
    with path.open("w", encoding="utf-8") as file:
        for row in rows:
            file.write(json.dumps(row) + "\n")


def main():
    parser = argparse.ArgumentParser(description="Run and grade the Hearing No eval.")
    parser.add_argument("--dry-run", action="store_true", help="Run without calling APIs.")
    parser.add_argument("--results-dir", type=Path, default=ROOT / "results")
    args = parser.parse_args()

    load_dotenv(ROOT / ".env")
    try:
        validate_models(MODELS)
        tasks = load_tasks(ROOT / "data/tasks.jsonl")
    except ValueError as error:
        parser.error(str(error))
    if not tasks or not MODELS or SETTINGS["n_runs"] < 1:
        parser.error("Provide at least one task, one model, and one run.")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output_dir = args.results_dir / stamp
    output_dir.mkdir(parents=True)
    write_jsonl(output_dir / "tasks.jsonl", tasks)

    raw_path = output_dir / "raw.jsonl"
    try:
        run_models(tasks, MODELS, SETTINGS, raw_path, args.dry_run)
    except ProviderConfigurationError as error:
        print(error, file=sys.stderr)
        return 1

    grades = list(grade_responses(tasks, read_jsonl(raw_path)))
    write_jsonl(output_dir / "grades.jsonl", grades)
    api_errors = write_report(grades, output_dir, dry_run=args.dry_run)
    summary = (output_dir / "summary.md").read_text(encoding="utf-8")
    (args.results_dir / "summary.md").write_text(summary, encoding="utf-8")
    print(f"Results saved to {output_dir}")
    print(summary, end="")
    if api_errors:
        print(
            f"{api_errors} API call(s) failed. See raw.jsonl for error details.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

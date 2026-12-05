import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from shutil import copyfile

from dotenv import load_dotenv

from config import MODELS, SETTINGS, TRANSLATION_MODEL
from grade import grade_responses
from report import CHART_FILES, write_report
from src.providers import ProviderConfigurationError
from src.runner import run_models
from src.task_sources import prepare_tasks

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
        rpm = model.get("requests_per_minute")
        if rpm is not None and (not isinstance(rpm, int) or rpm < 1):
            raise ValueError(f"{label!r}: requests_per_minute must be a positive integer.")
        retries = model.get("max_retries", 0)
        if not isinstance(retries, int) or retries < 0:
            raise ValueError(f"{label!r}: max_retries must be a non-negative integer.")


def write_jsonl(path, rows):
    with path.open("w", encoding="utf-8") as file:
        for row in rows:
            file.write(json.dumps(row, ensure_ascii=False) + "\n")


def main():
    parser = argparse.ArgumentParser(description="Run and grade the Hearing No eval.")
    parser.add_argument("--dry-run", action="store_true", help="Run without calling APIs.")
    parser.add_argument("--results-dir", type=Path, default=ROOT / "results")
    parser.add_argument("--native-csv", type=Path, default=ROOT / "data/native_replies.csv")
    parser.add_argument("--limit", type=int, help="Run only the first N checked-in tasks; skip translation.")
    parser.add_argument("--model", help="Run only this configured model label (or model name if unlabeled).")
    args = parser.parse_args()

    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be a positive integer.")

    load_dotenv(ROOT / ".env")
    try:
        validate_models(MODELS)
        tasks = load_tasks(ROOT / "data/tasks.jsonl")
    except ValueError as error:
        parser.error(str(error))
    models = [
        model for model in MODELS
        if args.model is None or model.get("label", model["model"]) == args.model
    ]
    if args.model is not None and not models:
        parser.error(f"No configured model with label {args.model!r}.")
    if not tasks or not models or SETTINGS["n_runs"] < 1:
        parser.error("Provide at least one task, one model, and one run.")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output_dir = args.results_dir / stamp
    output_dir.mkdir(parents=True)
    if args.limit is None:
        try:
            tasks = prepare_tasks(
                tasks,
                args.native_csv,
                TRANSLATION_MODEL,
                output_dir,
                dry_run=args.dry_run,
            )
        except (ValueError, RuntimeError) as error:
            print(error, file=sys.stderr)
            return 1
    else:
        tasks = tasks[:args.limit]
        print(f"Running {len(tasks)} checked-in tasks (--limit); skipping task expansion.")
    write_jsonl(output_dir / "tasks.jsonl", tasks)

    raw_path = output_dir / "raw.jsonl"
    try:
        run_models(tasks, models, SETTINGS, raw_path, args.dry_run)
    except ProviderConfigurationError as error:
        print(error, file=sys.stderr)
        return 1

    grades = list(grade_responses(tasks, read_jsonl(raw_path)))
    write_jsonl(output_dir / "grades.jsonl", grades)
    api_errors = write_report(grades, output_dir, dry_run=args.dry_run)
    summary = (output_dir / "summary.md").read_text(encoding="utf-8")
    for name in ("summary.md", *CHART_FILES):
        copyfile(output_dir / name, args.results_dir / name)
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

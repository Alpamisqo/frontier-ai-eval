import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import yaml
from dotenv import load_dotenv

from src.grader import grade_responses
from src.providers import ProviderConfigurationError
from src.report import write_report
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


def load_config(path):
    config = yaml.safe_load(path.read_text(encoding="utf-8"))
    seen = set()
    for model in config["models"]:
        label = model.setdefault("label", model["model"])
        if label in seen:
            raise ValueError(
                f"Duplicate model label {label!r} in {path}. Set unique labels."
            )
        seen.add(label)
    return config


def write_jsonl(path, rows):
    with path.open("w", encoding="utf-8") as file:
        for row in rows:
            file.write(json.dumps(row) + "\n")


def main():
    parser = argparse.ArgumentParser(description="Run and grade a prompt-based eval.")
    parser.add_argument("--dry-run", action="store_true", help="Run without calling APIs.")
    parser.add_argument("--results-dir", type=Path, default=ROOT / "results")
    args = parser.parse_args()

    load_dotenv(ROOT / ".env")
    try:
        config = load_config(ROOT / "config/models.yaml")
        tasks = load_tasks(ROOT / "data/tasks.jsonl")
    except ValueError as error:
        parser.error(str(error))
    if not tasks or not config["models"] or config["settings"]["n_runs"] < 1:
        parser.error("Provide at least one task, one model, and one run.")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output_dir = args.results_dir / stamp
    output_dir.mkdir(parents=True)
    write_jsonl(output_dir / "tasks.jsonl", tasks)

    raw_path = output_dir / "raw.jsonl"
    try:
        run_models(tasks, config["models"], config["settings"], raw_path, args.dry_run)
    except ProviderConfigurationError as error:
        print(error, file=sys.stderr)
        return 1

    grades = list(grade_responses(tasks, read_jsonl(raw_path)))
    write_jsonl(output_dir / "grades.jsonl", grades)
    api_errors = write_report(grades, output_dir)
    print(f"Results saved to {output_dir}")
    print((output_dir / "summary.md").read_text(encoding="utf-8"), end="")
    if api_errors:
        print(
            f"{api_errors} API call(s) failed. See raw.jsonl for error details.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

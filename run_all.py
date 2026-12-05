import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path
from shutil import copyfile

from dotenv import load_dotenv

from config import AI_STUDIO_MODELS, FREE_GATEWAY_MODELS, MODAL_MODELS, MODELS, SETTINGS, TRANSLATION_MODEL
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


def select_models(labels, dry_run):
    if labels is None:
        models = MODELS
    else:
        by_label = {}
        for model in MODELS + FREE_GATEWAY_MODELS + AI_STUDIO_MODELS + MODAL_MODELS:
            by_label.setdefault(model.get("label", model["model"]), []).append(model)
        models = [model for label in labels for model in by_label[label]]
    validate_models(models)
    selected = []
    for model in models:
        if not dry_run and "base_url_env" in model:
            env_name = model["base_url_env"]
            if not (base_url := os.getenv(env_name)):
                raise ValueError(f"Set {env_name} to the model endpoint URL ending in /v1.")
            model = model | {"base_url": base_url}
        selected.append(model)
    return selected


def positive_int(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be at least 1")
    return number


def write_jsonl(path, rows):
    with path.open("w", encoding="utf-8") as file:
        for row in rows:
            file.write(json.dumps(row, ensure_ascii=False) + "\n")


def write_run_plan(output_dir, models, n_runs, *, dry_run=False):
    plan = {
        "n_runs": n_runs,
        "models": [
            {
                "provider": "mock" if dry_run else model["provider"],
                "model": model["model"],
                "label": model.get("label", model["model"]),
                **{key: model[key] for key in ("task_ids", "n_runs") if key in model},
            }
            for model in models
        ],
    }
    (output_dir / "run_plan.json").write_text(
        json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
    )


def main():
    parser = argparse.ArgumentParser(description="Run and grade the Hearing No eval.")
    parser.add_argument("--dry-run", action="store_true", help="Run without calling APIs.")
    parser.add_argument("--results-dir", type=Path, default=ROOT / "results")
    parser.add_argument("--native-csv", type=Path, default=ROOT / "data/native_replies.csv")
    language_group = parser.add_mutually_exclusive_group()
    language_group.add_argument("--english-only", action="store_true", help="Skip native tasks and translations.")
    language_group.add_argument(
        "--languages", nargs="+", metavar="CODE", help="Run only the selected checked-in languages.",
    )
    model_labels = dict.fromkeys(
        model.get("label", model["model"])
        for model in MODELS + FREE_GATEWAY_MODELS + AI_STUDIO_MODELS + MODAL_MODELS
    )
    model_group = parser.add_mutually_exclusive_group()
    model_group.add_argument(
        "--model", dest="models", nargs=1, choices=model_labels,
        help="Run only this configured model.",
    )
    model_group.add_argument(
        "--models", nargs="+",
        choices=model_labels,
        help="Run only the specified models (default: MODELS in config.py).",
    )
    parser.add_argument("--limit", type=positive_int, help="Run only the first N checked-in tasks; skip translation.")
    parser.add_argument("--runs", type=positive_int, help="Override the number of runs per task.")
    args = parser.parse_args()

    load_dotenv(ROOT / ".env")
    try:
        models = select_models(args.models, args.dry_run)
        tasks = load_tasks(ROOT / "data/tasks.jsonl")
    except ValueError as error:
        parser.error(str(error))
    settings = SETTINGS if args.runs is None else SETTINGS | {"n_runs": args.runs}
    if not tasks or not models or settings["n_runs"] < 1:
        parser.error("Provide at least one task, one model, and one run.")

    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output_dir = args.results_dir / stamp
    output_dir.mkdir(parents=True)
    try:
        if args.english_only:
            tasks = [task for task in tasks if task["language"] == "en"]
        elif args.languages:
            missing = set(args.languages) - {task["language"] for task in tasks}
            if missing:
                raise ValueError(f"No checked-in tasks for languages: {', '.join(sorted(missing))}.")
            tasks = [task for task in tasks if task["language"] in args.languages]
        elif args.limit is None:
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
    if args.limit is not None:
        tasks = tasks[:args.limit]
        print(f"Running {len(tasks)} checked-in tasks (--limit); skipping task expansion.")
    write_jsonl(output_dir / "tasks.jsonl", tasks)
    write_run_plan(output_dir, models, settings["n_runs"], dry_run=args.dry_run)

    raw_path = output_dir / "raw.jsonl"
    try:
        run_models(tasks, models, settings, raw_path, args.dry_run)
    except ProviderConfigurationError as error:
        print(error, file=sys.stderr)
        return 1

    grades = list(grade_responses(tasks, read_jsonl(raw_path)))
    write_jsonl(output_dir / "grades.jsonl", grades)
    api_errors = write_report(grades, output_dir, tasks=tasks, dry_run=args.dry_run)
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

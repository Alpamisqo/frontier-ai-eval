import argparse
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from shutil import copyfile

from grade import grade_responses
from report import CHART_FILES, write_report
from run_all import load_tasks, read_jsonl, write_jsonl, write_run_plan


def _model_key(record):
    return record["provider"], record.get("label", record["model"]), record["model"]


def _read_run_plan(run_dir, task_ids):
    path = run_dir / "run_plan.json"
    try:
        plan = json.loads(path.read_text(encoding="utf-8"))
        n_runs = plan["n_runs"]
        models = {
            _model_key(model): set(model.get("task_ids", task_ids)) for model in plan["models"]
        }
        if type(n_runs) is not int or n_runs < 1 or not models or len(models) != len(plan["models"]):
            raise ValueError("Expected unique models and a positive integer n_runs.")
        if any(not ids for ids in models.values()) or set().union(*models.values()) != task_ids:
            raise ValueError("Planned model task IDs must cover exactly the task snapshot.")
    except FileNotFoundError:
        raise ValueError(f"{path}: missing run plan. Supply the original models and n_runs.") from None
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError(f"{path}: invalid run plan: {error}") from error
    return models, n_runs


def combine_runs(run_dirs):
    tasks = {}
    raw = []
    combined_attempts = set()
    repeat_counts = set()
    model_names = {}
    for run_dir in run_dirs:
        run_tasks = load_tasks(run_dir / "tasks.jsonl")
        for task in run_tasks:
            task_id = task["id"]
            if tasks.setdefault(task_id, task) != task:
                raise ValueError(f"{run_dir}: task snapshot differs for {task_id}.")
        models, n_runs = _read_run_plan(run_dir, {task["id"] for task in run_tasks})
        for provider, label, name in models:
            if model_names.setdefault((provider, label), name) != name:
                raise ValueError(f"{run_dir}: model identity differs for {provider}/{label}.")
        repeat_counts.add(n_runs)
        planned_runs = {(model, index) for model in models for index in range(1, n_runs + 1)}
        attempts = defaultdict(set)
        records = read_jsonl(run_dir / "raw.jsonl")
        for record in records:
            model_run = _model_key(record), record["run_index"]
            if model_run not in planned_runs:
                raise ValueError(f"{run_dir}: unexpected model or repeat {model_run} in raw.jsonl.")
            task_id = record["task_id"]
            key = model_run[0][:2], model_run[1], task_id
            if key in combined_attempts:
                raise ValueError(f"{run_dir}: duplicate attempt for {model_run}, task {task_id}.")
            combined_attempts.add(key)
            attempts[model_run].add(task_id)
        for model_run in sorted(planned_runs):
            if attempts[model_run] != models[model_run[0]]:
                model, index = model_run
                raise ValueError(
                    f"{run_dir}: incomplete run for planned model {model[1]!r}, repeat {index}; "
                    "attempts do not match the task snapshot."
                )
        raw.extend(records)

    if len(repeat_counts) != 1:
        raise ValueError("Combined models must have the same run indices.")
    mock_flags = {record["provider"] == "mock" for record in raw}
    if len(mock_flags) != 1:
        raise ValueError("Cannot combine mock and live attempts.")
    return list(tasks.values()), raw, mock_flags.pop()


def main():
    parser = argparse.ArgumentParser(description="Regrade and report several completed Hearing No runs.")
    parser.add_argument("run_dirs", type=Path, nargs="+")
    parser.add_argument("--results-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    try:
        tasks, raw, dry_run = combine_runs(args.run_dirs)
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))

    grades = list(grade_responses(tasks, raw))
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output_dir = args.results_dir / f"combined-{stamp}"
    output_dir.mkdir(parents=True)
    write_jsonl(output_dir / "tasks.jsonl", tasks)
    write_jsonl(output_dir / "raw.jsonl", raw)
    write_jsonl(output_dir / "grades.jsonl", grades)
    model_tasks = defaultdict(set)
    for record in raw:
        model_tasks[_model_key(record)].add(record["task_id"])
    models = [
        {"provider": provider, "label": label, "model": model, "task_ids": sorted(task_ids)}
        for (provider, label, model), task_ids in model_tasks.items()
    ]
    write_run_plan(output_dir, models, max(record["run_index"] for record in raw))
    (output_dir / "source_runs.json").write_text(
        json.dumps([str(path) for path in args.run_dirs], ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    api_errors = write_report(grades, output_dir, tasks=tasks, dry_run=dry_run)
    for name in ("summary.md", *CHART_FILES):
        copyfile(output_dir / name, args.results_dir / name)
    print(f"Combined {len(raw)} attempts from {len(args.run_dirs)} run folders into {output_dir}")
    print(f"API errors: {api_errors}")
    return int(bool(api_errors))


if __name__ == "__main__":
    raise SystemExit(main())

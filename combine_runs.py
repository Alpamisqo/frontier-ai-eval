import argparse
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from shutil import copyfile

from grade import grade_responses
from report import CHART_FILES, write_report
from run_all import load_tasks, read_jsonl, write_jsonl


def combine_runs(run_dirs):
    tasks = load_tasks(run_dirs[0] / "tasks.jsonl")
    expected = {task["id"]: task for task in tasks}
    raw = []
    attempts = defaultdict(set)
    for run_dir in run_dirs:
        run_tasks = load_tasks(run_dir / "tasks.jsonl")
        if {task["id"]: task for task in run_tasks} != expected:
            raise ValueError(f"{run_dir}: task snapshot differs from the first run.")
        records = read_jsonl(run_dir / "raw.jsonl")
        if not records:
            raise ValueError(f"{run_dir}: raw.jsonl contains no attempts.")
        for record in records:
            model_run = (
                record["provider"], record.get("label", record["model"]), record["run_index"],
            )
            task_id = record["task_id"]
            if task_id in attempts[model_run]:
                raise ValueError(f"{run_dir}: duplicate attempt for {model_run}, task {task_id}.")
            attempts[model_run].add(task_id)
        raw.extend(records)

    run_indices = defaultdict(set)
    for model_run, task_ids in attempts.items():
        if task_ids != expected.keys():
            raise ValueError(f"{model_run}: attempts do not cover the complete task snapshot.")
        run_indices[model_run[:2]].add(model_run[2])
    if len({frozenset(indices) for indices in run_indices.values()}) != 1:
        raise ValueError("Combined models must have the same run indices.")
    mock_flags = {record["provider"] == "mock" for record in raw}
    if len(mock_flags) != 1:
        raise ValueError("Cannot combine mock and live attempts.")
    return tasks, raw, mock_flags.pop()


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
    (output_dir / "source_runs.json").write_text(
        json.dumps([str(path) for path in args.run_dirs], ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    api_errors = write_report(grades, output_dir, dry_run=dry_run)
    for name in ("summary.md", *CHART_FILES):
        copyfile(output_dir / name, args.results_dir / name)
    print(f"Combined {len(raw)} attempts from {len(args.run_dirs)} run folders into {output_dir}")
    print(f"API errors: {api_errors}")
    return int(bool(api_errors))


if __name__ == "__main__":
    raise SystemExit(main())

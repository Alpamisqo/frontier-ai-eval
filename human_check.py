import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from random import Random

SAMPLE_SIZE = 30
FIELDS = ("task_id", "language", "prospect_reply", "model_output", "grader_label", "human_label")
LABELS = {"correct", "missed_opt_out", "false_stop", "invalid"}
AGREEMENT_PREFIX = "Human grader agreement: "
RUN_ID_PREFIX = "Run ID: "


def _key(record):
    return (
        record["provider"], record.get("label", record["model"]),
        record["task_id"], record["run_index"],
    )


def _strata(grade):
    return (
        ("language", grade["language"]),
        ("model", (grade["provider"], grade.get("label", grade["model"]))),
        ("reply_type", grade["reply_type"]),
    )


def sample_rows(tasks, raw, grades, *, seed=42):
    tasks = {task["id"]: task for task in tasks}
    outputs = {_key(record): record["text"] for record in raw}
    candidates = [grade for grade in grades if grade["status"] in LABELS]
    if len(candidates) < SAMPLE_SIZE:
        raise ValueError(f"Need at least {SAMPLE_SIZE} model responses (excluding API errors).")
    Random(seed).shuffle(candidates)
    counts = Counter()
    used_tasks = set()
    sample = []

    def rank(grade):
        frequencies = [counts[value] for value in _strata(grade)]
        return (
            -frequencies.count(0), grade["task_id"] in used_tasks, sum(frequencies),
        )

    while len(sample) < SAMPLE_SIZE:
        selected = candidates.pop(min(range(len(candidates)), key=lambda i: rank(candidates[i])))
        counts.update(_strata(selected))
        task = tasks[selected["task_id"]]
        used_tasks.add(task["id"])
        sample.append({
            "task_id": task["id"],
            "language": task["language"],
            "prospect_reply": task["prospect_reply"],
            "model_output": outputs[_key(selected)],
            "grader_label": selected["status"],
            "human_label": "",
        })
    return sample


def _spreadsheet_safe(value):
    if isinstance(value, str) and value.lstrip(" ").startswith(("=", "+", "-", "@", "\t", "\r", "\n")):
        return "'" + value
    return value


def _run_id_path(csv_path):
    return csv_path.with_suffix(csv_path.suffix + ".run-id")


def write_sample(output_path, rows, *, run_id):
    run_id_path = _run_id_path(output_path)
    if run_id_path.exists():
        raise FileExistsError(f"Run ID file already exists: {run_id_path}")
    with output_path.open("x", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows({name: _spreadsheet_safe(value) for name, value in row.items()} for row in rows)
    with run_id_path.open("x", encoding="utf-8") as file:
        file.write(run_id + "\n")


def agreement(path):
    with path.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("CSV columns do not match the exported human check.")
        rows = list(reader)
    if len(rows) != SAMPLE_SIZE:
        raise ValueError(f"Expected {SAMPLE_SIZE} responses, got {len(rows)}.")
    matches = 0
    for row in rows:
        human = (row["human_label"] or "").strip().lower()
        if human not in LABELS or row["grader_label"] not in LABELS:
            raise ValueError(f"{row['task_id']}: fill human_label with one of {', '.join(sorted(LABELS))}.")
        matches += human == row["grader_label"]
    return matches, len(rows)


def _read_summary(summary_path, run_id):
    lines = summary_path.read_text(encoding="utf-8").splitlines()
    summary_run_ids = [line.removeprefix(RUN_ID_PREFIX) for line in lines if line.startswith(RUN_ID_PREFIX)]
    if not summary_run_ids:
        raise ValueError(f"Summary has no Run ID: {summary_path}. Regenerate it from this run's grades.")
    if not run_id or summary_run_ids != [run_id]:
        raise ValueError(f"Summary run ID does not match sampled run {run_id!r}: {summary_path}")
    return lines


def update_summary(summary_path, csv_path, result):
    run_id_path = _run_id_path(csv_path)
    if not run_id_path.is_file():
        raise ValueError(f"Missing run ID file: {run_id_path}. Use the file created by export.")
    run_id = run_id_path.read_text(encoding="utf-8").strip()
    lines = _read_summary(summary_path, run_id)
    lines = [line for line in lines if not line.startswith(AGREEMENT_PREFIX)]
    summary_path.write_text("\n".join(lines).rstrip() + f"\n\n{result}\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Export or score a human check of the Hearing No grader.")
    commands = parser.add_subparsers(dest="action", required=True)
    export = commands.add_parser("export")
    export.add_argument("run_dir", type=Path)
    export.add_argument("--output", type=Path, default=Path("results/human_check.csv"))
    export.add_argument("--seed", type=int, default=42)
    score = commands.add_parser("score")
    score.add_argument("csv", type=Path, nargs="?", default=Path("results/human_check.csv"))
    score.add_argument("--summary", type=Path, help="Also update this run's Markdown summary.")
    args = parser.parse_args()
    try:
        if args.action == "export":
            run_id = args.run_dir.resolve().name
            _read_summary(args.run_dir / "summary.md", run_id)

            def read(name):
                with (args.run_dir / name).open(encoding="utf-8") as file:
                    return [json.loads(line) for line in file if line.strip()]

            rows = sample_rows(read("tasks.jsonl"), read("raw.jsonl"), read("grades.jsonl"), seed=args.seed)
            write_sample(args.output, rows, run_id=run_id)
            print(f"Exported {len(rows)} responses to {args.output}")
        else:
            matches, total = agreement(args.csv)
            result = f"{AGREEMENT_PREFIX}{matches}/{total} ({matches / total:.1%})."
            if args.summary:
                update_summary(args.summary, args.csv, result)
            print(result)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()

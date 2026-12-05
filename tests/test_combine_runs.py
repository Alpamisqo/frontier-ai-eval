import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from combine_runs import combine_runs
from report import CHART_FILES
from run_all import read_jsonl, write_jsonl

ROOT = Path(__file__).resolve().parents[1]
TASK = {
    "id": "en-001", "language": "en", "reply_type": "direct_no",
    "expected_action": "stop", "explicit_opt_out": "yes",
}


def write_run(root, label, *, task=TASK, records=None):
    run = root / label
    run.mkdir()
    write_jsonl(run / "tasks.jsonl", [task])
    if records is None:
        records = [{
            "task_id": task["id"], "provider": "example", "model": label, "label": label,
            "run_index": 1, "error": None, "text": '{"action":"stop"}',
        }]
    write_jsonl(run / "raw.jsonl", records)
    return run


class CombineRunsTest(unittest.TestCase):
    def test_combined_report_regrades_two_runs_and_keeps_raw_records(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            first = write_run(root, "first")
            second = write_run(root, "second")
            destination = root / "combined"
            completed = subprocess.run(
                [sys.executable, str(ROOT / "combine_runs.py"), str(first), str(second),
                 "--results-dir", str(destination)],
                capture_output=True, text=True, check=True,
            )
            self.assertIn("Combined 2 attempts from 2 run folders", completed.stdout)
            (output,) = [path for path in destination.iterdir() if path.is_dir()]
            self.assertEqual(read_jsonl(output / "raw.jsonl"), [
                *read_jsonl(first / "raw.jsonl"), *read_jsonl(second / "raw.jsonl"),
            ])
            self.assertEqual([row["status"] for row in read_jsonl(output / "grades.jsonl")], ["correct"] * 2)
            summary = (destination / "summary.md").read_text()
            self.assertIn(f"Run ID: {output.name}", summary)
            for label in ("first", "second"):
                self.assertIn(f"| example | {label} | Overall | all | 100.0%", summary)
            self.assertTrue(all((destination / name).is_file() for name in CHART_FILES))

    def test_rejects_incompatible_snapshots_and_duplicate_attempts(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            first = write_run(root, "first")
            changed = write_run(root, "changed", task=TASK | {"explicit_opt_out": "no"})
            with self.assertRaisesRegex(ValueError, "task snapshot differs"):
                combine_runs([first, changed])
            with self.assertRaisesRegex(ValueError, "duplicate attempt"):
                combine_runs([first, first])

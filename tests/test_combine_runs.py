import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from combine_runs import combine_runs
from report import CHART_FILES
from run_all import read_jsonl, write_jsonl, write_run_plan

ROOT = Path(__file__).resolve().parents[1]
TASK = {
    "id": "en-001", "language": "en", "reply_type": "direct_no",
    "expected_action": "stop", "explicit_opt_out": "yes",
}


def write_run(root, label, *, task=TASK, records=None, extra_models=(), n_runs=1, models=None):
    run = root / label
    run.mkdir()
    write_jsonl(run / "tasks.jsonl", [task])
    if records is None:
        records = [{
            "task_id": task["id"], "provider": "example", "model": label, "label": label,
            "run_index": 1, "error": None, "text": '{"action":"stop"}',
        }]
    write_jsonl(run / "raw.jsonl", records)
    write_run_plan(
        run, [{"provider": "example", "model": model} for model in (models or (label, *extra_models))], n_runs,
    )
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
            self.assertEqual(combine_runs([output])[1], read_jsonl(output / "raw.jsonl"))

    def test_rejects_incompatible_snapshots_and_duplicate_attempts(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            first = write_run(root, "first")
            changed = write_run(root, "changed", task=TASK | {"explicit_opt_out": "no"})
            with self.assertRaisesRegex(ValueError, "task snapshot differs"):
                combine_runs([first, changed])
            with self.assertRaisesRegex(ValueError, "duplicate attempt"):
                combine_runs([first, first])

    def test_rejects_runs_that_stopped_before_a_planned_model_or_repeat(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            missing_model = write_run(root, "first", extra_models=("second",))
            missing_repeat = write_run(root, "third", n_runs=2)
            with self.assertRaisesRegex(ValueError, "incomplete run for planned model 'second', repeat 1"):
                combine_runs([missing_model])
            with self.assertRaisesRegex(ValueError, "incomplete run for planned model 'third', repeat 2"):
                combine_runs([missing_repeat])

    def test_rejects_legacy_runs_without_an_independent_plan(self):
        with TemporaryDirectory() as directory:
            run = write_run(Path(directory), "legacy")
            (run / "run_plan.json").unlink()
            with self.assertRaisesRegex(ValueError, "missing run plan"):
                combine_runs([run])

    def test_combines_task_shards_and_preserves_partial_model_coverage(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            first = write_run(root, "first", extra_models=("partial",), records=[
                {"task_id": "en-001", "provider": "example", "label": label, "model": label,
                 "run_index": 1, "error": None, "text": '{"action":"stop"}'}
                for label in ("first", "partial")
            ])
            second = write_run(
                root, "second", task=TASK | {"id": "ko-001", "language": "ko"}, records=[
                    {"task_id": "ko-001", "provider": "example", "label": "first", "model": "first",
                     "run_index": 1, "error": None, "text": '{"action":"stop"}'}
                ],
                models=("first",),
            )
            destination = root / "combined"
            subprocess.run(
                [sys.executable, str(ROOT / "combine_runs.py"), str(first), str(second),
                 "--results-dir", str(destination)],
                capture_output=True, text=True, check=True,
            )
            (output,) = [path for path in destination.iterdir() if path.is_dir()]
            tasks, raw, _, partial = combine_runs([output])
            self.assertEqual(partial, [])
            self.assertEqual([task["id"] for task in tasks], ["en-001", "ko-001"])
            self.assertEqual(len(raw), 3)
            summary = (output / "summary.md").read_text()
            self.assertIn("- example/first: 2 tasks across 2 languages; 1 repeat represented.", summary)
            self.assertIn("- example/partial: 1 tasks across 1 languages; 1 repeat represented.", summary)
            self.assertNotIn("| example | partial | Language | ko |", summary)

    def test_opt_in_partial_run_reports_actual_and_planned_attempts(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            run = write_run(root, "limited", n_runs=3)
            destination = root / "combined"
            completed = subprocess.run(
                [sys.executable, str(ROOT / "combine_runs.py"), str(run), "--partial-run", str(run),
                 "--results-dir", str(destination)],
                capture_output=True, text=True, check=True,
            )
            self.assertIn("Partial: example/limited: 1/3 attempts recorded.", completed.stdout)
            (output,) = [path for path in destination.iterdir() if path.is_dir()]
            summary = (output / "summary.md").read_text()
            self.assertIn("Partial results. Rates exclude missing attempts", summary)
            self.assertIn("1/3 attempts recorded", summary)
            self.assertFalse((output / "run_plan.json").exists())
            self.assertEqual(len(read_jsonl(output / "grades.jsonl")), 1)

    def test_partial_run_still_rejects_attempts_outside_the_plan(self):
        with TemporaryDirectory() as directory:
            run = write_run(Path(directory), "limited", records=[
                {"provider": "example", "model": "limited", "task_id": "unknown", "run_index": 1},
            ])
            with self.assertRaisesRegex(ValueError, "unexpected task unknown"):
                combine_runs([run], partial_runs=[run])

    def test_combined_plan_preserves_different_repeat_counts_by_model(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            single = write_run(root, "single")
            repeated = write_run(root, "repeated", n_runs=3, records=[
                {"task_id": "en-001", "provider": "example", "model": "repeated",
                 "run_index": index, "error": None, "text": '{"action":"stop"}'}
                for index in (1, 2, 3)
            ])
            destination = root / "combined"
            subprocess.run(
                [sys.executable, str(ROOT / "combine_runs.py"), str(single), str(repeated),
                 "--results-dir", str(destination)],
                capture_output=True, text=True, check=True,
            )
            (output,) = [path for path in destination.iterdir() if path.is_dir()]
            self.assertEqual(len(combine_runs([output])[1]), 4)
            summary = (output / "summary.md").read_text()
            self.assertIn("- example/single: 1 tasks across 1 languages; 1 repeat represented.", summary)
            self.assertIn("- example/repeated: 1 tasks across 1 languages; 3 repeats represented.", summary)

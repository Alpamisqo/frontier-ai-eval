import csv
import unittest
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory

from human_check import FIELDS, agreement, sample_rows, write_sample


class HumanCheckTest(unittest.TestCase):
    def test_sample_is_seeded_and_mixes_all_strata(self):
        languages = ("en", "ru", "uz", "kaa", "es", "zh", "hi", "ar")
        models = ("gpt", "claude", "gemini")
        types = ("direct_no", "polite_no", "indirect_no", "yes", "later")
        tasks, raw, grades = [], [], []
        for i, (language, model, reply_type) in enumerate(product(languages, models, types)):
            task_id = f"{language}-{i}"
            record = {
                "task_id": task_id, "provider": "gateway", "model": model, "run_index": 1,
            }
            tasks.append({"id": task_id, "language": language, "prospect_reply": reply_type})
            raw.append(record | {"text": model})
            grades.append(record | {
                "language": language, "reply_type": reply_type, "status": "correct",
            })
        grades[0]["status"] = "api_error"

        sample = sample_rows(tasks, raw, grades, seed=42)

        self.assertEqual(sample, sample_rows(tasks, raw, grades, seed=42))
        self.assertNotEqual(sample, sample_rows(tasks, raw, grades, seed=43))
        self.assertEqual(len(sample), 30)
        self.assertEqual(len({row["task_id"] for row in sample}), 30)
        self.assertEqual({row["language"] for row in sample}, set(languages))
        self.assertEqual({row["model_output"] for row in sample}, set(models))
        self.assertEqual({row["prospect_reply"] for row in sample}, set(types))
        self.assertEqual({row["human_label"] for row in sample}, {""})
        self.assertNotIn(grades[0]["task_id"], {row["task_id"] for row in sample})

    def test_export_neutralizes_spreadsheet_formulas_without_changing_normal_text(self):
        dangerous = ["=1+1", "+1", "-1", "@SUM(1)", "\tformula", "\rformula", "\nformula", "  =1"]
        outputs = dangerous + ['{"action":"stop"}', "", None]
        rows = [
            dict.fromkeys(FIELDS, "") | {"model_output": output, "prospect_reply": "No, thanks."}
            for output in outputs
        ]
        with TemporaryDirectory() as directory:
            path = Path(directory) / "human_check.csv"
            write_sample(path, rows)
            with path.open(encoding="utf-8", newline="") as file:
                exported = list(csv.DictReader(file))
        self.assertEqual(
            [row["model_output"] for row in exported],
            ["'" + value for value in dangerous] + ['{"action":"stop"}', "", ""],
        )
        self.assertTrue(all(row["prospect_reply"] == "No, thanks." for row in exported))

    def test_agreement_requires_all_labels_and_counts_mismatches(self):
        row = dict.fromkeys(FIELDS, "") | {"task_id": "en-001", "grader_label": "correct"}
        with TemporaryDirectory() as directory:
            path = Path(directory) / "human_check.csv"
            write_sample(path, [row] * 30)
            with self.assertRaisesRegex(ValueError, "fill human_label"):
                agreement(path)
            with self.assertRaises(FileExistsError):
                write_sample(path, [row] * 30)
            with path.open("w", encoding="utf-8", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows([row | {"human_label": " Correct "}] * 29)
                writer.writerow(row | {"human_label": "invalid"})
            self.assertEqual(agreement(path), (29, 30))

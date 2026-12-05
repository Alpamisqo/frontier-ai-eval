import csv
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from run_all import load_config, load_tasks, read_jsonl
from src.grader import grade_responses
from src.providers import call_model
from src.report import write_report
from src.runner import run_models

ROOT = Path(__file__).resolve().parents[1]


class PipelineTest(unittest.TestCase):
    def test_loading_tasks_rejects_duplicate_ids(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "tasks.jsonl"
            path.write_text('{"id":"demo","expected":"A"}\n{"id":"demo","expected":"B"}\n')
            with self.assertRaisesRegex(ValueError, "Duplicate task ID 'demo'"):
                load_tasks(path)

    def test_repeated_model_names_need_distinct_labels_and_report_separately(self):
        task = {
            "id": "demo",
            "category": "placeholder",
            "prompt": "Pick A.",
            "options": {"A": "A"},
            "expected": "A",
        }
        config = {
            "settings": {"n_runs": 1},
            "models": [
                {"provider": "openai", "model": "example", "base_url": "https://a.test/v1"},
                {"provider": "openai", "model": "example", "base_url": "https://b.test/v1"},
            ],
        }
        with TemporaryDirectory() as directory:
            output = Path(directory)
            path = output / "models.yaml"
            path.write_text(json.dumps(config))
            with self.assertRaisesRegex(ValueError, "Duplicate model label 'example'"):
                load_config(path)

            config["models"][1]["label"] = "mirror"
            path.write_text(json.dumps(config))
            config = load_config(path)
            raw_path = output / "raw.jsonl"
            run_models([task], config["models"], config["settings"], raw_path, dry_run=True)
            write_report(grade_responses([task], read_jsonl(raw_path)), output)
            with (output / "summary.csv").open(newline="") as file:
                rows = list(csv.DictReader(file))
        self.assertEqual(
            [(row["model"], row["label"], row["attempts"]) for row in rows],
            [("example", "example", "1"), ("example", "mirror", "1")],
        )

    def test_dry_run_writes_raw_responses_grades_table_and_chart(self):
        with TemporaryDirectory() as results:
            completed = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "run_all.py"),
                    "--dry-run",
                    "--results-dir",
                    results,
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("Results saved to", completed.stdout)
            (output,) = Path(results).iterdir()
            raw = [
                json.loads(line)
                for line in (output / "raw.jsonl").read_text().splitlines()
            ]
            self.assertEqual([record["run_index"] for record in raw], [1, 2, 3])
            for record in raw:
                self.assertEqual(record["provider"], "mock")
                self.assertEqual(record["model_version"], "mock-v1")
                self.assertEqual(record["settings"]["n_runs"], 3)
                self.assertTrue(record["timestamp"])
                self.assertEqual(record["response"]["content"], record["text"])
            grades = [
                json.loads(line)["status"]
                for line in (output / "grades.jsonl").read_text().splitlines()
            ]
            self.assertEqual(grades, ["correct", "incorrect", "parse_failure"])
            with (output / "summary.csv").open(newline="") as file:
                (row,) = csv.DictReader(file)
            self.assertEqual(row["attempts"], "3")
            self.assertAlmostEqual(float(row["mean_accuracy"]), 1 / 3)
            self.assertAlmostEqual(float(row["accuracy_std"]), 3 ** -0.5)
            self.assertAlmostEqual(float(row["parse_failure_rate"]), 1 / 3)
            self.assertIn("33.3% ± 57.7 pp", (output / "summary.md").read_text())
            self.assertTrue((output / "rates.png").read_bytes().startswith(b"\x89PNG"))

    def test_grader_distinguishes_invalid_answer_shape_from_api_error(self):
        task = {"id": "demo", "category": "placeholder", "expected": "A"}
        record = {
            "task_id": "demo",
            "provider": "openai",
            "model": "example",
            "run_index": 1,
        }
        records = [
            record | {"text": '{"answer":4}', "error": None},
            record | {"text": None, "error": {"type": "RateLimitError"}},
        ]
        statuses = [grade["status"] for grade in grade_responses([task], records)]
        self.assertEqual(statuses, ["parse_failure", "api_error"])

    def test_runner_records_sdk_decode_error_and_continues(self):
        task = {
            "id": "demo",
            "category": "placeholder",
            "prompt": "Pick A.",
            "options": {"A": "A"},
            "expected": "A",
        }
        models = [{"provider": "openai", "model": "example"}]
        success = {"text": '{"answer":"A"}', "model_version": "example-v1"}
        decode_error = json.JSONDecodeError("Invalid JSON", "<bad response>", 0)
        with TemporaryDirectory() as directory:
            raw_path = Path(directory) / "raw.jsonl"
            with patch("src.runner.call_model", side_effect=[decode_error, success]):
                run_models([task], models, {"n_runs": 2}, raw_path)
            first, second = read_jsonl(raw_path)
        self.assertEqual(first["run_index"], 1)
        self.assertEqual(first["error"]["type"], "JSONDecodeError")
        self.assertEqual(second["run_index"], 2)
        self.assertIsNone(second["error"])
        self.assertEqual(
            [grade["status"] for grade in grade_responses([task], [first, second])],
            ["api_error", "correct"],
        )

    def test_openai_adapter_uses_compatible_endpoint_and_json_mode(self):
        messages = [{"role": "user", "content": "Return JSON."}]
        settings = {
            "api_key_env": "TEST_COMPATIBLE_KEY",
            "base_url": "https://example.test/v1",
            "temperature": 0,
            "max_tokens": 128,
        }
        with patch.dict(os.environ, {"TEST_COMPATIBLE_KEY": "unused-test-key"}):
            with patch("src.providers.OpenAI") as openai:
                create = openai.return_value.__enter__.return_value.chat.completions.create
                response = create.return_value
                response.model = "returned-model"
                response.choices = [response.choices[0]]
                response.choices[0].message.content = '{"answer":"A"}'
                response.model_dump.return_value = {"model": "returned-model"}

                result = call_model("openai", "requested-model", messages, settings)

                openai.assert_called_once_with(
                    api_key="unused-test-key", base_url="https://example.test/v1"
                )
                create.assert_called_once_with(
                    model="requested-model",
                    messages=messages,
                    temperature=0,
                    max_completion_tokens=128,
                    response_format={"type": "json_object"},
                )
                self.assertEqual(result["model_version"], "returned-model")
                self.assertEqual(result["text"], '{"answer":"A"}')
                self.assertEqual(result["response"], {"model": "returned-model"})

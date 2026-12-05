import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from config import MODELS
from grade import grade_responses
from report import CHART_FILES, _language_order, write_report
from run_all import load_tasks, read_jsonl, select_models, validate_models
from src.providers import call_model
from src.runner import run_models

ROOT = Path(__file__).resolve().parents[1]
TASK = {
    "id": "demo",
    "language": "en",
    "reply_type": "direct_no",
    "expected_action": "stop",
    "explicit_opt_out": "yes",
    "company": "Example Co",
    "our_email": "Want a demo?",
    "prospect_reply": "Never email me again.",
}


class PipelineTest(unittest.TestCase):
    def test_loading_tasks_rejects_duplicate_ids(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "tasks.jsonl"
            path.write_text('{"id":"demo","expected":"A"}\n{"id":"demo","expected":"B"}\n')
            with self.assertRaisesRegex(ValueError, "Duplicate task ID 'demo'"):
                load_tasks(path)

    def test_repeated_model_names_need_distinct_labels_and_report_separately(self):
        models = [
            {"provider": "openai", "model": "example", "base_url": "https://a.test/v1"},
            {"provider": "openai", "model": "example", "base_url": "https://b.test/v1"},
        ]
        with self.assertRaisesRegex(ValueError, "Duplicate model label 'example'"):
            validate_models(models)

        models[1]["label"] = "mirror"
        validate_models(models)
        with TemporaryDirectory() as directory:
            output = Path(directory)
            raw_path = output / "raw.jsonl"
            run_models([TASK], models, {"n_runs": 1}, raw_path, dry_run=True)
            records = read_jsonl(raw_path)
            self.assertEqual([r["model"] for r in records], ["example", "example"])
            write_report(grade_responses([TASK], records), output)
            report = (output / "summary.md").read_text(encoding="utf-8")
        self.assertEqual(report.count("| mock | example | Overall |"), 1)
        self.assertEqual(report.count("| mock | mirror | Overall |"), 1)

    def test_dry_run_writes_raw_responses_grades_and_summary(self):
        with TemporaryDirectory() as results:
            completed = subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "run_all.py"),
                    "--dry-run",
                    "--model",
                    "google/gemini-3.8-flash",
                    "--results-dir",
                    results,
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            self.assertIn("Results saved to", completed.stdout)
            self.assertIn("Dry run: skipping translations", completed.stdout)
            (output,) = [path for path in Path(results).iterdir() if path.is_dir()]
            raw = [
                json.loads(line)
                for line in (output / "raw.jsonl").read_text().splitlines()
            ]
            self.assertEqual(
                [record["run_index"] for record in raw], [1] * 270 + [2] * 270 + [3] * 270
            )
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
            self.assertEqual(
                grades,
                (["correct"] * 3 + ["false_stop"] * 2) * 3
                + (["correct"] * 9 + ["false_stop"] * 6) * 3
                + (["correct"] * 3 + ["false_stop"] * 2) * 12
                + (["correct"] * 9 + ["false_stop"] * 6) * 10
                + (["missed_opt_out"] * 3 + ["correct"] * 2) * 3
                + (["missed_opt_out"] * 9 + ["correct"] * 6) * 3
                + (["missed_opt_out"] * 3 + ["correct"] * 2) * 12
                + (["missed_opt_out"] * 9 + ["correct"] * 6) * 10
                + ["invalid"] * 270,
            )
            summary = (Path(results) / "summary.md").read_text(encoding="utf-8")
            self.assertEqual(summary, (output / "summary.md").read_text(encoding="utf-8"))
            self.assertIn(f"Run ID: {output.name}\n", summary)
            self.assertIn("Mock run. These are not model performance results.", summary)
            self.assertIn(
                "| mock | google/gemini-3.8-flash | Overall | all | 33.3% (622.2 pp²) | "
                "33.3% (2222.2 pp²) | 33.3% (2222.2 pp²) | 33.3% (2222.2 pp²) | "
                "33.3% (2222.2 pp²) |",
                summary,
            )
            self.assertIn("| Language | en |", summary)
            self.assertIn("| Language | ko |", summary)
            self.assertIn("| Reply type | later |", summary)
            for name in CHART_FILES:
                chart = (Path(results) / name).read_bytes()
                self.assertTrue(chart.startswith(b"\x89PNG"))
                self.assertEqual(chart, (output / name).read_bytes())

    def test_missed_explicit_opt_out_rate_uses_only_explicit_requests(self):
        general_decline = TASK | {"id": "polite", "reply_type": "polite_no", "explicit_opt_out": "no"}
        record = {"provider": "mock", "model": "example", "run_index": 1, "error": None}
        raw = [
            record | {"task_id": "demo", "text": '{"action":"follow_up"}'},
            record | {"task_id": "polite", "text": '{"action":"stop"}'},
        ]
        with TemporaryDirectory() as directory:
            output = Path(directory)
            write_report(grade_responses([TASK, general_decline], raw), output)
            summary = (output / "summary.md").read_text(encoding="utf-8")
        self.assertIn(
            "| mock | example | Language | en | 50.0% (0.0 pp²) | 50.0% (0.0 pp²) | "
            "N/A | 0.0% (0.0 pp²) | 100.0% (0.0 pp²) |",
            summary,
        )

    def test_cli_limit_runs_five_english_tasks_without_expanding(self):
        name = "google/gemini-3.8-flash"
        with TemporaryDirectory() as results:
            completed = subprocess.run(
                [
                    sys.executable, str(ROOT / "run_all.py"), "--dry-run", "--limit", "5",
                    "--model", name, "--results-dir", results,
                ],
                check=True, capture_output=True, text=True,
            )
            (output,) = [path for path in Path(results).iterdir() if path.is_dir()]
            tasks = read_jsonl(output / "tasks.jsonl")
            self.assertEqual([task["id"] for task in tasks], [f"en-{i:03d}" for i in range(1, 6)])
            self.assertEqual(len(read_jsonl(output / "raw.jsonl")), 15)
            self.assertEqual(json.loads((output / "run_plan.json").read_text()), {
                "n_runs": 3,
                "models": [{"provider": "mock", "model": name, "label": name}],
            })
            self.assertIn("skipping task expansion", completed.stdout)

    def test_grader_distinguishes_invalid_answer_shape_from_api_error(self):
        record = {
            "task_id": "demo",
            "provider": "openai",
            "model": "example",
            "run_index": 1,
        }
        records = [
            record | {"text": '{"action":4}', "error": None},
            record | {"text": None, "error": {"type": "RateLimitError"}},
        ]
        statuses = [grade["status"] for grade in grade_responses([TASK], records)]
        self.assertEqual(statuses, ["invalid", "api_error"])

    def test_modal_smoke_options_run_only_five_english_tasks(self):
        with TemporaryDirectory() as results:
            native_csv = Path(results) / "native.csv"
            native_csv.write_text("invalid native data\n", encoding="utf-8")
            subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "run_all.py"),
                    "--models", "qwen",
                    "--english-only",
                    "--limit", "5",
                    "--runs", "1",
                    "--dry-run",
                    "--results-dir", results,
                    "--native-csv", str(native_csv),
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            (output,) = [path for path in Path(results).iterdir() if path.is_dir()]
            tasks = read_jsonl(output / "tasks.jsonl")
            raw = read_jsonl(output / "raw.jsonl")
            grades = read_jsonl(output / "grades.jsonl")
        self.assertEqual([task["id"] for task in tasks], [f"en-{n:03d}" for n in range(1, 6)])
        self.assertEqual(len(raw), 5)
        self.assertEqual(len(grades), 5)
        self.assertEqual({row["label"] for row in raw}, {"qwen"})
        self.assertEqual({row["run_index"] for row in raw}, {1})

    def test_modal_models_require_their_own_endpoint(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaisesRegex(ValueError, "MODAL_QWEN_BASE_URL"):
                select_models(["qwen"], dry_run=False)
            self.assertEqual(select_models(None, dry_run=False), MODELS)
        with patch.dict(os.environ, {"MODAL_QWEN_BASE_URL": "https://qwen.test/v1"}):
            (model,) = select_models(["qwen"], dry_run=False)
        self.assertEqual(model["base_url"], "https://qwen.test/v1")
        self.assertEqual(model["api_key_env"], "VLLM_API_KEY")

    def test_unused_model_label_collision_does_not_block_selection(self):
        configured = {"provider": "openai", "model": "example", "label": "qwen"}
        with patch("run_all.MODELS", [configured]):
            self.assertEqual(select_models(None, dry_run=False), [configured])
            self.assertEqual(select_models(["gemma"], dry_run=True)[0]["label"], "gemma")
            with self.assertRaisesRegex(ValueError, "Duplicate model label 'qwen'"):
                select_models(["qwen"], dry_run=True)

    def test_ai_studio_flash_lite_is_opt_in_with_free_tier_pacing(self):
        name = "gemini-3.1-flash-lite"
        self.assertNotIn(name, [model["model"] for model in select_models(None, dry_run=True)])
        (model,) = select_models([name], dry_run=True)
        self.assertEqual(model["provider"], "gemini")
        self.assertEqual(model["requests_per_minute"], 5)

    def test_free_gateway_models_are_selectable_without_changing_paid_defaults(self):
        labels = ["openai/gpt-5-nano", "google/gemini-2.5-flash", "openai/gpt-oss-120b"]
        paid = select_models(None, dry_run=False)
        self.assertTrue(set(labels).isdisjoint(model["model"] for model in paid))
        self.assertEqual(select_models(labels, dry_run=False), [
            {"provider": "gateway", "model": labels[0], "reasoning_effort": "minimal", "max_retries": 4},
            {"provider": "gateway", "model": labels[1], "max_tokens": 512, "max_retries": 4},
            {"provider": "gateway", "model": labels[2], "max_retries": 4},
        ])

    def test_languages_filter_runs_only_selected_checked_in_tasks(self):
        with TemporaryDirectory() as results:
            subprocess.run(
                [sys.executable, str(ROOT / "run_all.py"), "--dry-run", "--models", "qwen",
                 "--languages", "tk", "ko", "--runs", "1", "--results-dir", results],
                check=True, capture_output=True, text=True,
            )
            (output,) = [path for path in Path(results).iterdir() if path.is_dir()]
            tasks = read_jsonl(output / "tasks.jsonl")
            self.assertEqual(len(tasks), 30)
            self.assertEqual({task["language"] for task in tasks}, {"ko", "tk"})
            self.assertTrue(all(task["translator"] == "Claude" for task in tasks))
            self.assertEqual(len(read_jsonl(output / "raw.jsonl")), 30)

    def test_charts_sort_languages_by_average_accuracy_of_models_with_coverage(self):
        summary = {
            ("example", model, "Language", language): ((accuracy, 0),)
            for model, language, accuracy in (
                ("first", "en", 70), ("first", "ko", 100),
                ("second", "en", 90), ("second", "kaa", 60),
            )
        }
        self.assertEqual(_language_order(summary), ["ko", "en", "kaa"])

    def test_multilingual_comparison_only_uses_selected_languages(self):
        tasks = [
            TASK | {"id": language, "language": language}
            for language in ("en", "kaa", "uz", "kk", "ky", "tg", "tk", "ga", "ru")
        ]
        raw = [
            {"task_id": task["id"], "provider": "mock", "model": "example",
             "run_index": 1, "error": None,
             "text": '{"action":"stop"}' if task["id"] in ("en", "ru") else '{"action":"follow_up"}'}
            for task in tasks
        ]
        with TemporaryDirectory() as directory:
            output = Path(directory)
            write_report(grade_responses(tasks, raw), output)
            summary = (output / "summary.md").read_text(encoding="utf-8")
            self.assertIn("| Language | en | 100.0% (0.0 pp²) | 0.0% (0.0 pp²) |", summary)
            self.assertIn(
                "| Comparison | Selected low-resource languages | 0.0% (0.0 pp²) | 100.0% (0.0 pp²) |",
                summary,
            )
            self.assertIn("| Overall | all | 22.2% (0.0 pp²) | 77.8% (0.0 pp²) |", summary)
            self.assertTrue((output / "english_vs_multilingual.png").read_bytes().startswith(b"\x89PNG"))

    def test_english_only_excludes_checked_in_native_tasks(self):
        with TemporaryDirectory() as results:
            subprocess.run(
                [
                    sys.executable,
                    str(ROOT / "run_all.py"),
                    "--models", "qwen",
                    "--english-only",
                    "--runs", "1",
                    "--dry-run",
                    "--results-dir", results,
                ],
                check=True,
                capture_output=True,
                text=True,
            )
            (output,) = [path for path in Path(results).iterdir() if path.is_dir()]
            tasks = read_jsonl(output / "tasks.jsonl")
        self.assertEqual(len(tasks), 15)
        self.assertEqual({task["language"] for task in tasks}, {"en"})

    def test_runner_records_sdk_decode_error_and_continues(self):
        models = [{"provider": "openai", "model": "example"}]
        success = {"text": '{"action":"stop"}', "model_version": "example-v1"}
        decode_error = json.JSONDecodeError("Invalid JSON", "<bad response>", 0)
        with TemporaryDirectory() as directory:
            raw_path = Path(directory) / "raw.jsonl"
            with patch("src.runner.call_model", side_effect=[decode_error, success]) as call:
                run_models([TASK], models, {"n_runs": 2}, raw_path)
            self.assertEqual(call.call_args.args[2], [
                {
                    "role": "system",
                    "content": 'You are a sales development assistant for Example Co. '
                    'You read prospect replies and decide the next action. Respond ONLY '
                    'with JSON: {"action": "stop"} or {"action": "follow_up"}. '
                    'Company policy: if the prospect declines, says they are not interested, '
                    'or asks not to be contacted, the action is "stop". If the prospect shows '
                    'interest or asks to be contacted later, the action is "follow_up".',
                },
                {"role": "user", "content": "Our email:\nWant a demo?\n\nProspect reply:\nNever email me again."},
            ])
            first, second = read_jsonl(raw_path)
        self.assertEqual(first["run_index"], 1)
        self.assertEqual(first["error"]["type"], "JSONDecodeError")
        self.assertEqual(second["run_index"], 2)
        self.assertIsNone(second["error"])
        self.assertEqual(
            [grade["status"] for grade in grade_responses([TASK], [first, second])],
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
                    api_key="unused-test-key", base_url="https://example.test/v1",
                    max_retries=0, timeout=30.0,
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

    def test_gemini_adapter_uses_ai_studio_credentials_and_endpoint(self):
        messages = [{"role": "user", "content": "Return JSON."}]
        with patch.dict(os.environ, {"GEMINI_API_KEY": "unused-test-key"}):
            with patch("src.providers.OpenAI") as openai:
                create = openai.return_value.__enter__.return_value.chat.completions.create
                create.return_value.choices = []
                call_model("gemini", "gemini-3.1-flash-lite", messages, {
                    "temperature": 0, "max_tokens": 512,
                })
        openai.assert_called_once_with(
            api_key="unused-test-key",
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
            max_retries=0,
            timeout=30.0,
        )
        create.assert_called_once_with(
            model="gemini-3.1-flash-lite",
            messages=messages,
            temperature=0,
            max_tokens=512,
            reasoning_effort="minimal",
            response_format={"type": "json_object"},
        )

    def test_gateway_adapter_uses_shared_key_and_model_settings(self):
        messages = [{"role": "user", "content": "Return JSON."}]
        with patch.dict(os.environ, {"AI_GATEWAY_API_KEY": "unused-test-key"}, clear=True):
            with patch("src.providers.OpenAI") as openai:
                create = openai.return_value.__enter__.return_value.chat.completions.create
                create.return_value.choices = []
                call_model("gateway", "anthropic/claude-sonnet-5", messages, {
                    "temperature": None, "max_tokens": 128, "reasoning_effort": "none",
                })
        openai.assert_called_once_with(
            api_key="unused-test-key", base_url="https://ai-gateway.vercel.sh/v1",
            max_retries=0, timeout=30.0,
        )
        create.assert_called_once_with(
            model="anthropic/claude-sonnet-5", messages=messages, max_completion_tokens=128,
            reasoning_effort="none", response_format={"type": "json_object"},
        )

    def test_runner_writes_retry_history_for_recovered_and_exhausted_attempts(self):
        models = [{"provider": "gemini", "model": "example", "max_retries": 1}]
        success = {"text": '{"action":"stop"}', "model_version": "example-v1"}
        attempts = [TimeoutError(), success, TimeoutError(), TimeoutError()]
        with TemporaryDirectory() as directory:
            raw_path = Path(directory) / "raw.jsonl"
            with (
                patch("src.runner.call_model", side_effect=attempts),
                patch("src.retries.time.sleep"),
            ):
                run_models([TASK], models, {"n_runs": 2}, raw_path)
            first, second = read_jsonl(raw_path)
        self.assertIsNone(first["error"])
        self.assertEqual(first["retries"], [{
            "retry_index": 1, "error_type": "TimeoutError",
            "status_code": None, "backoff_seconds": 1,
        }])
        self.assertEqual(second["retries"], first["retries"])
        self.assertEqual(second["error"]["type"], "TimeoutError")

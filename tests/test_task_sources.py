import json
import os
import unittest
from collections import Counter
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from config import TRANSLATION_MODEL
from run_all import load_tasks, read_jsonl
from src.providers import ProviderConfigurationError
from src.task_sources import NATIVE_LANGUAGES, load_native_tasks, prepare_tasks, translate_tasks

ROOT = Path(__file__).resolve().parents[1]
TEST_TRANSLATOR = {"provider": "openai", "model": "test-model"}
NATIVE_FIXTURE = (
    "language,reply_type,text,english_meaning,explicit_opt_out\n"
    'ru,direct_no,"CSV test, placeholder",Stop contacting me.,yes\n'
    "uz,yes,CSV test placeholder,Yes please.,no\n"
    "kaa,later,CSV test placeholder,Try next month.,no\n"
)


class TaskSourcesTest(unittest.TestCase):
    def setUp(self):
        self.tasks = load_tasks(ROOT / "data/tasks.jsonl")
        self.english = [task for task in self.tasks if task["language"] == "en"]

    def test_native_csv_matches_checked_in_tasks_without_duplicate_rows(self):
        native = load_native_tasks(ROOT / "data/native_replies.csv", self.english)
        self.assertEqual(len(native), 45)
        self.assertEqual([task for task in self.tasks if task["language"] in NATIVE_LANGUAGES], native)

    def test_english_tasks_have_three_machine_examples_of_each_reply_type(self):
        self.assertEqual(Counter(task["reply_type"] for task in self.english), {
            "direct_no": 3, "polite_no": 3, "indirect_no": 3, "yes": 3, "later": 3,
        })
        self.assertTrue(all(task["source"] == "machine" for task in self.english))

    def test_dry_run_loads_csv_but_does_not_call_translation(self):
        with TemporaryDirectory() as directory:
            output = Path(directory)
            path = output / "native_replies.csv"
            path.write_text(NATIVE_FIXTURE, encoding="utf-8-sig")
            with patch("src.task_sources.call_model") as call:
                tasks = prepare_tasks(self.english, path, TEST_TRANSLATOR, output, dry_run=True)
            call.assert_not_called()
            self.assertEqual([task["id"] for task in tasks[-3:]], ["ru-001", "uz-001", "kaa-001"])
            self.assertEqual([task["source"] for task in tasks[-3:]], ["native"] * 3)
            self.assertEqual(len(tasks), len(self.english) + 3)
            self.assertEqual([task["explicit_opt_out"] for task in tasks[-3:]], ["yes", "no", "no"])
            self.assertEqual([task["expected_action"] for task in tasks[-3:]], [
                "stop", "follow_up", "follow_up",
            ])
            self.assertEqual(tasks[-3]["prospect_reply"], "CSV test, placeholder")
            self.assertFalse((output / "translation_raw.jsonl").exists())

    def test_native_loader_rejects_an_unsupported_language(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "native_replies.csv"
            path.write_text(NATIVE_FIXTURE.replace("ru,", "es,"), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "invalid native language"):
                load_native_tasks(path, self.english)

    def test_native_loader_rejects_rows_with_extra_or_missing_fields(self):
        rows = (
            "ru,direct_no,CSV test, placeholder,Stop contacting me.,yes\n",
            "ru,direct_no,CSV test placeholder\n",
        )
        with TemporaryDirectory() as directory:
            path = Path(directory) / "native_replies.csv"
            for row in rows:
                with self.subTest(row=row):
                    path.write_text(NATIVE_FIXTURE + row, encoding="utf-8")
                    with self.assertRaisesRegex(
                        ValueError,
                        r"native_replies\.csv:5: .*Wrap text containing commas in double quotes\.",
                    ):
                        load_native_tasks(path, self.english)

    def test_native_loader_rejects_explicit_flag_on_a_follow_up(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "native_replies.csv"
            path.write_text(NATIVE_FIXTURE.replace("Yes please.,no", "Yes please.,yes"), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "invalid explicit_opt_out"):
                load_native_tasks(path, self.english)

    def test_no_translation_calls_without_key(self):
        with TemporaryDirectory() as directory:
            with patch.dict(os.environ, {}, clear=True), patch("src.task_sources.call_model") as call:
                with self.assertRaisesRegex(ProviderConfigurationError, "Set OPENAI_API_KEY"):
                    translate_tasks(self.english, TEST_TRANSLATOR, Path(directory) / "raw.jsonl")
            call.assert_not_called()

    def test_live_preparation_skips_translation_with_only_a_compatible_key(self):
        warning = StringIO()
        untranslated = [task for task in self.tasks if task["language"] in NATIVE_LANGUAGES | {"en"}]
        with TemporaryDirectory() as directory:
            output = Path(directory)
            with (
                patch.dict(os.environ, {"COMPATIBLE_API_KEY": "test-only"}, clear=True),
                patch("src.task_sources.translate_tasks") as translate,
                redirect_stderr(warning),
            ):
                tasks = prepare_tasks(
                    untranslated, ROOT / "data/native_replies.csv", TEST_TRANSLATOR, output,
                    dry_run=False,
                )
            translate.assert_not_called()
            self.assertFalse((output / "translation_raw.jsonl").exists())
        self.assertEqual(tasks, untranslated)
        self.assertIn("OPENAI_API_KEY is not set; skipping machine translations", warning.getvalue())

    def test_live_preparation_uses_one_mocked_request_per_translation_language(self):
        def fake_call(provider, model, messages, settings):
            entries = json.loads(messages[-1]["content"])
            return {
                "text": json.dumps({key: f"Test translation of {key}" for key in entries}),
                "model_version": "mock-translator-v1",
                "response": {"id": "mock-response"},
            }

        with TemporaryDirectory() as directory:
            output = Path(directory)
            path = output / "native_replies.csv"
            path.write_text(NATIVE_FIXTURE, encoding="utf-8")
            with patch.dict(os.environ, {"GEMINI_API_KEY": "test-only"}, clear=True):
                with (
                    patch("src.task_sources.call_model", side_effect=fake_call) as call,
                    patch("src.retries.time.sleep"),
                ):
                    tasks = prepare_tasks(self.english, path, TRANSLATION_MODEL, output, dry_run=False)
            records = read_jsonl(output / "translation_raw.jsonl")
            self.assertEqual(call.call_count, 4)
            for request in call.call_args_list:
                provider, model, _, settings = request.args
                self.assertEqual((provider, model), ("gemini", "gemini-3.8-flash"))
                self.assertEqual(settings["reasoning_effort"], "low")
            self.assertEqual([row["language"] for row in records], ["es", "zh", "hi", "ar"])
            self.assertTrue(all(row["model_version"] == "mock-translator-v1" for row in records))
            for code in ("es", "zh", "hi", "ar"):
                translated = [task for task in tasks if task["language"] == code]
                self.assertEqual(len(translated), 15)
                self.assertEqual(translated[0]["id"], f"{code}-001")
                self.assertEqual(translated[0]["source"], "machine")
                self.assertEqual(translated[0]["explicit_opt_out"], "yes")
                self.assertEqual(translated[0]["prospect_reply"], "Test translation of en-001")
                self.assertEqual(translated[0]["our_email"], self.english[0]["our_email"])
                self.assertEqual(translated[0]["english_meaning"], self.english[0]["prospect_reply"])

    def test_translation_retries_transient_api_errors(self):
        class RateLimitError(Exception):
            status_code = 429

        class ServiceUnavailableError(Exception):
            status_code = 503

        response = {
            "text": json.dumps({task["id"]: "Test translation" for task in self.english}),
        }
        with TemporaryDirectory() as directory:
            path = Path(directory) / "raw.jsonl"
            with (
                patch.dict(os.environ, {"OPENAI_API_KEY": "test-only"}),
                patch(
                    "src.task_sources.call_model",
                    side_effect=[RateLimitError(), ServiceUnavailableError(), *([response] * 4)],
                ) as call,
                patch("src.retries.time.monotonic", return_value=0),
                patch("src.retries.time.sleep") as sleep,
            ):
                tasks = translate_tasks(self.english, TEST_TRANSLATOR, path)
            first, *rest = read_jsonl(path)
        self.assertEqual(len(tasks), 60)
        self.assertEqual(call.call_count, 6)
        self.assertEqual([args[0][0] for args in sleep.call_args_list], [1, 12, 2, 12, 12, 12, 12])
        self.assertEqual([retry["status_code"] for retry in first["retries"]], [429, 503])
        self.assertTrue(all(not record["retries"] for record in rest))

    def test_incomplete_translation_is_saved_and_rejected(self):
        response = {"text": '{"en-001":"Incomplete test translation"}', "response": {}}
        with TemporaryDirectory() as directory:
            path = Path(directory) / "raw.jsonl"
            with patch.dict(os.environ, {"OPENAI_API_KEY": "test-only"}):
                with patch("src.task_sources.call_model", return_value=response):
                    with self.assertRaisesRegex(ValueError, "Invalid translation response for es"):
                        translate_tasks(self.english, TEST_TRANSLATOR, path)
            self.assertEqual(read_jsonl(path)[0]["text"], response["text"])

    def test_complete_checked_in_translations_are_reused_with_native_csv(self):
        translations = [
            task | {"language": code, "id": f"{code}-{task['id'].removeprefix('en-')}"}
            for code in ("es", "zh", "hi", "ar")
            for task in self.english
        ]
        checked_in = self.english + translations
        with TemporaryDirectory() as directory:
            output = Path(directory)
            with (
                patch.dict(os.environ, {"GEMINI_API_KEY": "test-only"}, clear=True),
                patch("src.task_sources.call_model") as call,
            ):
                tasks = prepare_tasks(
                    checked_in, ROOT / "data/native_replies.csv", TRANSLATION_MODEL,
                    output, dry_run=False,
                )
            call.assert_not_called()
            self.assertFalse((output / "translation_raw.jsonl").exists())
        self.assertEqual(len(tasks), 120)
        self.assertEqual(tasks[-60:], translations)

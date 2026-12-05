import unittest
from datetime import datetime, timedelta, timezone
from email.utils import format_datetime
from types import SimpleNamespace
from unittest.mock import Mock, call, patch

from src.retries import RateLimiter, call_with_retries


class StatusError(Exception):
    def __init__(self, status, retry_after=None):
        self.status_code = status
        self.response = SimpleNamespace(headers={"Retry-After": retry_after})


class RetryTest(unittest.TestCase):
    def test_limiter_spaces_requests_and_is_independent_per_model(self):
        clock = [0.0]
        with (
            patch("src.retries.time.monotonic", side_effect=lambda: clock[0]),
            patch("src.retries.time.sleep", side_effect=lambda delay: clock.__setitem__(0, clock[0] + delay)) as sleep,
        ):
            first_model = RateLimiter(5)
            second_model = RateLimiter(5)
            first_model.wait_for_slot()
            second_model.wait_for_slot()
            sleep.assert_not_called()
            clock[0] = 3
            first_model.wait_for_slot()
            first_model.wait_for_slot()
        self.assertEqual(sleep.call_args_list, [call(9), call(12)])

    def test_retries_429_5xx_and_timeout_with_exponential_backoff(self):
        invoke = Mock(side_effect=[StatusError(429), StatusError(503), TimeoutError(), "ok"])
        retries = []
        limiter = Mock()
        with patch("src.retries.time.sleep") as sleep:
            self.assertEqual(call_with_retries(invoke, limiter, 3, retries), "ok")
        self.assertEqual(sleep.call_args_list, [call(1), call(2), call(4)])
        self.assertEqual(limiter.wait_for_slot.call_count, 4)
        self.assertEqual([retry["status_code"] for retry in retries], [429, 503, None])

    def test_retry_after_header_is_respected(self):
        now = datetime(2026, 12, 5, tzinfo=timezone.utc)
        for header in ("7", format_datetime(now + timedelta(seconds=7))):
            with (
                self.subTest(header=header),
                patch("src.retries.time.sleep") as sleep,
                patch("src.retries.datetime") as date,
            ):
                date.now.return_value = now
                invoke = Mock(side_effect=[StatusError(429, header), "ok"])
                call_with_retries(invoke, RateLimiter(None), 1, [])
                sleep.assert_called_once_with(7)

    def test_does_not_retry_unauthorized(self):
        invoke = Mock(side_effect=StatusError(401))
        retries = []
        with self.assertRaises(StatusError), patch("src.retries.time.sleep") as sleep:
            call_with_retries(invoke, RateLimiter(None), 2, retries)
        invoke.assert_called_once()
        sleep.assert_not_called()
        self.assertEqual(retries, [])

import time
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

from openai import APITimeoutError


class RateLimiter:
    def __init__(self, requests_per_minute):
        self.interval = 60 / requests_per_minute if requests_per_minute else 0
        self.next_request = None

    def wait_for_slot(self):
        if not self.interval:
            return
        if self.next_request is not None:
            delay = self.next_request - time.monotonic()
            if delay > 0:
                time.sleep(delay)
        self.next_request = time.monotonic() + self.interval


def _retry_after(error):
    response = getattr(error, "response", None)
    value = response.headers.get("Retry-After") if response is not None else None
    if not value:
        return 0
    try:
        return max(0, float(value))
    except ValueError:
        try:
            date = parsedate_to_datetime(value)
            if date.tzinfo is None:
                date = date.replace(tzinfo=timezone.utc)
            return max(0, (date - datetime.now(timezone.utc)).total_seconds())
        except (TypeError, ValueError, OverflowError):
            return 0


def call_with_retries(call, limiter, max_retries, retries):
    while True:
        limiter.wait_for_slot()
        try:
            return call()
        except Exception as error:
            status = getattr(error, "status_code", None)
            retryable = (
                status == 429
                or (isinstance(status, int) and 500 <= status < 600)
                or isinstance(error, (TimeoutError, APITimeoutError))
            )
            if not retryable or len(retries) >= max_retries:
                raise
            delay = max(2 ** len(retries), _retry_after(error))
            retries.append({
                "retry_index": len(retries) + 1,
                "error_type": type(error).__name__,
                "status_code": status,
                "backoff_seconds": delay,
            })
            time.sleep(delay)

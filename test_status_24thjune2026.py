import time
import pytest


def test_status_24thjune2026(before_each_test):
    """GET /status — retry until it returns 200 and {"status": "UP"}."""
    max_attempts = 10
    delay = 1
    expected = {"status": "UP"}
    endpoint = "/status"

    last_status = None
    last_body = None

    for attempt in range(1, max_attempts + 1):
        response = before_each_test.get(endpoint)
        last_status = response.status
        try:
            last_body = response.json()
        except Exception:
            last_body = None

        if last_status == 200 and last_body == expected:
            return

        time.sleep(delay)
        delay = min(delay * 2, 8)

    # Final assertions (will fail the test with helpful message if not matched)
    assert last_status == 200, f"Expected status 200, got {last_status}"
    assert last_body == expected, f"Expected body {expected}, got {last_body}"

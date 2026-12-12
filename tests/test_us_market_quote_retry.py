"""Data-layer Yahoo quote retry: bounded attempts alternating query1/query2.

Regression for 2026-12-12: the builder ^TWII fetch got bounded host-alternating
retries after failing outright in GitHub Actions; the data-layer primary
quote() was still single-attempt query1-only (20s). It now retries once on
query2 (8s per attempt + 2s backoff = 18s/symbol worst case, below the old
single 20s attempt) whenever an attempt does not produce ok=True, then
returns the same not-ok shape as before.
"""
import math
import unittest
from datetime import datetime, timezone
from unittest.mock import patch

import requests

from src.sources.us_market import (
    GROUPS,
    QUOTE_HOSTS,
    QUOTE_RETRY_BACKOFF_SECONDS,
    QUOTE_TIMEOUT_SECONDS,
    quote,
)


def _ts(iso_date):
    """21:00 UTC = 16:00 America/New_York (EST) on the given date."""
    return int(datetime.fromisoformat(f"{iso_date}T21:00:00+00:00").timestamp())


def _payload(bars):
    """Yahoo chart-shaped payload; bars = [(iso_date, close), ...] ascending."""
    return {"chart": {"result": [{
        "meta": {
            "regularMarketPrice": bars[-1][1],
            "regularMarketTime": _ts(bars[-1][0]),
            "exchangeTimezoneName": "America/New_York",
        },
        "timestamp": [_ts(d) for d, _ in bars],
        "indicators": {"quote": [{"close": [c for _, c in bars]}]},
    }]}}


_FRESH = _payload([("2026-12-10", 100.0), ("2026-12-11", 101.0)])
# Single bar: no previous close, so change/pct stay None and ok=False.
_INSUFFICIENT = _payload([("2026-12-11", 101.0)])


class _Resp:
    def __init__(self, status_code, payload=None):
        self.status_code = status_code
        self._payload = payload or {}

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"{self.status_code} error")

    def json(self):
        return self._payload


def _hosts_called(mock_get):
    return [call.args[0].split("/")[2] for call in mock_get.call_args_list]


class QuoteRetryTests(unittest.TestCase):
    def test_first_attempt_success_no_retry(self):
        with patch("requests.get", return_value=_Resp(200, _FRESH)) as get, \
                patch("time.sleep") as sleep:
            result = quote("^GSPC")
        self.assertTrue(result["ok"])
        self.assertEqual(result["price"], 101.0)
        self.assertEqual(result["date"], "2026-12-11")
        self.assertEqual(_hosts_called(get), ["query1.finance.yahoo.com"])
        self.assertEqual(get.call_args.kwargs.get("timeout"), QUOTE_TIMEOUT_SECONDS)
        sleep.assert_not_called()

    def test_http_error_then_success_on_second_host(self):
        side = [_Resp(503), _Resp(200, _FRESH)]
        with patch("requests.get", side_effect=side) as get, \
                patch("time.sleep") as sleep:
            result = quote("^GSPC")
        self.assertTrue(result["ok"])
        self.assertEqual(result["price"], 101.0)
        self.assertEqual(
            _hosts_called(get),
            ["query1.finance.yahoo.com", "query2.finance.yahoo.com"],
        )
        self.assertEqual(
            [c.args[0] for c in sleep.call_args_list],
            [QUOTE_RETRY_BACKOFF_SECONDS],
        )

    def test_insufficient_payload_then_fresh(self):
        side = [_Resp(200, _INSUFFICIENT), _Resp(200, _FRESH)]
        with patch("requests.get", side_effect=side) as get, \
                patch("time.sleep"):
            result = quote("^GSPC")
        self.assertTrue(result["ok"])
        self.assertEqual(result["change"], 1.0)
        self.assertEqual(get.call_count, 2)

    def test_both_attempts_fail_returns_not_ok_shape(self):
        side = [ConnectionError("boom"), _Resp(500)]
        with patch("requests.get", side_effect=side) as get, \
                patch("time.sleep") as sleep:
            result = quote("^GSPC")
        self.assertFalse(result["ok"])
        self.assertEqual(result["symbol"], "^GSPC")
        self.assertIsNone(result["price"])
        self.assertIsNone(result["change"])
        self.assertIsNone(result["pct"])
        self.assertIsNone(result["date"])
        self.assertIsNone(result["retrieved_at"])
        self.assertEqual(result["source"], "Yahoo Finance Chart API")
        self.assertEqual(get.call_count, 2)
        self.assertEqual(
            _hosts_called(get),
            ["query1.finance.yahoo.com", "query2.finance.yahoo.com"],
        )
        self.assertEqual(
            [c.args[0] for c in sleep.call_args_list],
            [QUOTE_RETRY_BACKOFF_SECONDS],
        )
        for call in get.call_args_list:
            self.assertEqual(call.kwargs.get("timeout"), QUOTE_TIMEOUT_SECONDS)

    def test_dated_not_ok_result_survives_transport_failure(self):
        # A dated payload carries freshness information downstream; a later
        # transport failure must not erase it.
        side = [_Resp(200, _INSUFFICIENT), ConnectionError("boom")]
        with patch("requests.get", side_effect=side), \
                patch("time.sleep"):
            result = quote("^GSPC")
        self.assertFalse(result["ok"])
        self.assertEqual(result["price"], 101.0)
        self.assertEqual(result["date"], "2026-12-11")

    def test_retry_budget_fits_three_minute_runtime_cap(self):
        self.assertEqual(
            QUOTE_HOSTS,
            ("query1.finance.yahoo.com", "query2.finance.yahoo.com"),
        )
        self.assertEqual(QUOTE_TIMEOUT_SECONDS, 8)
        self.assertEqual(QUOTE_RETRY_BACKOFF_SECONDS, 2)
        per_symbol_worst = (
            len(QUOTE_HOSTS) * QUOTE_TIMEOUT_SECONDS + QUOTE_RETRY_BACKOFF_SECONDS
        )
        # Below the previous single 20s attempt.
        self.assertLess(per_symbol_worst, 20)
        # get_all(): 25 symbols, 5 workers, fetched group by group.
        waves = sum(math.ceil(len(items) / 5) for items in GROUPS.values())
        self.assertEqual(sum(len(items) for items in GROUPS.values()), 25)
        self.assertEqual(waves, 7)
        stage_worst = waves * per_symbol_worst
        self.assertEqual(stage_worst, 126)
        # Stage worst case alone stays inside the 3-minute daily-data cap,
        # and below the previous 7 x 20s = 140s stage worst case.
        self.assertLess(stage_worst, 180)
        self.assertLess(stage_worst, waves * 20)


if __name__ == "__main__":
    unittest.main()

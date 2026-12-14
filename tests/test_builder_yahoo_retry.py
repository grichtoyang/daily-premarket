"""Builder Yahoo ^TWII retry: bounded attempts alternating query1/query2.

Regression for 2026-12-12: both V9 Pro builds failed the single-attempt
Yahoo history fetch in GitHub Actions and fell back to FinMind. The fetch
now retries up to 3 attempts (query1 -> query2 -> query1, 2s/5s backoff,
10s timeout each; worst case 37s) on non-200, exception, insufficient
(<14 sessions) and stale payloads, then returns None exactly as before.
"""
import unittest
from datetime import date, datetime, timedelta, timezone
from unittest.mock import patch

from scripts.v9_pro_builder import (
    fetch_technical_indicators_with_fallback,
    fetch_yahoo_twii_30d,
)


T0 = "2026-12-11"  # Friday
TAIPEI = timezone(timedelta(hours=8))


def _payload_ending(end_iso, count):
    """Yahoo chart-shaped payload with `count` weekday sessions ending end_iso."""
    end = date.fromisoformat(end_iso)
    days = []
    cursor = end
    while len(days) < count:
        if cursor.weekday() < 5:
            days.append(cursor)
        cursor -= timedelta(days=1)
    days.reverse()
    timestamps = [
        datetime(d.year, d.month, d.day, 12, 0, tzinfo=TAIPEI).timestamp()
        for d in days
    ]
    closes = [36000.0 + i * 10.0 for i in range(count)]
    return {"chart": {"result": [{
        "timestamp": timestamps,
        "indicators": {"quote": [{
            "close": closes,
            "high": [c + 100.0 for c in closes],
            "low": [c - 100.0 for c in closes],
            "volume": [5_000_000_000] * count,
        }]},
    }]}}


class _Resp:
    def __init__(self, status_code, payload=None):
        self.status_code = status_code
        self._payload = payload or {}

    def json(self):
        return self._payload


def _hosts_called(mock_get):
    return [call.args[0].split("/")[2] for call in mock_get.call_args_list]


class YahooTwiiRetryTests(unittest.TestCase):
    def test_first_attempt_success_no_retry(self):
        with patch("requests.get", return_value=_Resp(200, _payload_ending(T0, 30))) as get, \
                patch("time.sleep") as sleep:
            records = fetch_yahoo_twii_30d(T0)
        self.assertIsNotNone(records)
        self.assertEqual(len(records), 30)
        self.assertEqual(records[-1]["date"], T0)
        self.assertEqual(_hosts_called(get), ["query1.finance.yahoo.com"])
        sleep.assert_not_called()

    def test_http_failure_then_success_on_second_host(self):
        side = [_Resp(503), _Resp(200, _payload_ending(T0, 30))]
        with patch("requests.get", side_effect=side) as get, \
                patch("time.sleep") as sleep:
            records = fetch_yahoo_twii_30d(T0)
        self.assertIsNotNone(records)
        self.assertEqual(records[-1]["date"], T0)
        self.assertEqual(
            _hosts_called(get),
            ["query1.finance.yahoo.com", "query2.finance.yahoo.com"],
        )
        self.assertEqual([c.args[0] for c in sleep.call_args_list], [2])

    def test_stale_payload_then_fresh(self):
        side = [
            _Resp(200, _payload_ending("2026-12-10", 30)),
            _Resp(200, _payload_ending(T0, 30)),
        ]
        with patch("requests.get", side_effect=side) as get, \
                patch("time.sleep"):
            records = fetch_yahoo_twii_30d(T0)
        self.assertIsNotNone(records)
        self.assertEqual(records[-1]["date"], T0)
        self.assertEqual(get.call_count, 2)

    def test_insufficient_payload_then_fresh(self):
        side = [
            _Resp(200, _payload_ending(T0, 5)),
            _Resp(200, _payload_ending(T0, 30)),
        ]
        with patch("requests.get", side_effect=side) as get, \
                patch("time.sleep"):
            records = fetch_yahoo_twii_30d(T0)
        self.assertIsNotNone(records)
        self.assertEqual(len(records), 30)
        self.assertEqual(get.call_count, 2)

    def test_all_attempts_fail_returns_none_bounded(self):
        side = [
            ConnectionError("boom"),
            _Resp(500),
            _Resp(200, _payload_ending("2026-12-10", 30)),  # stale
        ]
        with patch("requests.get", side_effect=side) as get, \
                patch("time.sleep") as sleep:
            records = fetch_yahoo_twii_30d(T0)
        self.assertIsNone(records)
        self.assertEqual(
            _hosts_called(get),
            ["query1.finance.yahoo.com", "query2.finance.yahoo.com",
             "query1.finance.yahoo.com"],
        )
        self.assertEqual([c.args[0] for c in sleep.call_args_list], [2, 5])
        for call in get.call_args_list:
            self.assertEqual(call.kwargs.get("timeout"), 10)

    def test_single_attempt_insufficient_no_retry(self):
        # Seeding path: deterministic insufficiency must not burn retries.
        with patch("requests.get",
                   return_value=_Resp(200, _payload_ending(T0, 5))) as get, \
                patch("time.sleep") as sleep:
            records = fetch_yahoo_twii_30d(T0, attempts=1)
        self.assertIsNone(records)
        self.assertEqual(_hosts_called(get), ["query1.finance.yahoo.com"])
        sleep.assert_not_called()

    def test_seeding_fetch_single_yahoo_then_finmind(self):
        # yahoo_attempts=1: one Yahoo request, then FinMind fallback.
        finmind_rows = []
        cursor = date.fromisoformat(T0)
        days = []
        while len(days) < 30:
            if cursor.weekday() < 5:
                days.append(cursor)
            cursor -= timedelta(days=1)
        for i, d in enumerate(reversed(days)):
            close = 36000.0 + i * 10.0
            finmind_rows.append({
                "date": d.isoformat(), "close": close,
                "max": close + 100.0, "min": close - 100.0,
                "Trading_Volume": 5_000_000_000,
            })

        def fake_get(url, **kwargs):
            if "finance.yahoo.com" in url:
                return _Resp(200, _payload_ending(T0, 5))  # insufficient
            return _Resp(200, {"data": finmind_rows})

        with patch("requests.get", side_effect=fake_get) as get, \
                patch("time.sleep") as sleep:
            tech = fetch_technical_indicators_with_fallback(
                T0, yahoo_attempts=1)
        urls = [call.args[0] for call in get.call_args_list]
        self.assertEqual(
            sum("finance.yahoo.com" in u for u in urls), 1, urls)
        self.assertEqual(
            sum("finmindtrade.com" in u for u in urls), 1, urls)
        sleep.assert_not_called()
        self.assertEqual(tech["source"], "finmind")
        self.assertEqual(tech["latest_date"], T0)


if __name__ == "__main__":
    unittest.main()

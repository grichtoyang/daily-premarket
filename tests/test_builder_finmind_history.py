"""FinMind fallback history depth: MACD must compute on fallback days.

Regression for 2026-12-12: Yahoo ^TWII failed in the V9 build, the FinMind
fallback returned only ~23 sessions (30-calendar-day window), calc_macd needs
>=26 closes, so the MACD factor was disabled (16/17 active). The fallback now
requests 120 calendar days and keeps up to 90 sessions.
"""
import unittest
from datetime import date, timedelta
from unittest.mock import patch

from scripts.v9_pro_builder import calc_macd, fetch_finmind_twii_history


T0 = "2026-12-11"  # Friday


def _sessions_ending(end_iso, count):
    """`count` weekday sessions ending at end_iso, FinMind-shaped rows."""
    end = date.fromisoformat(end_iso)
    days = []
    cursor = end
    while len(days) < count:
        if cursor.weekday() < 5:
            days.append(cursor)
        cursor -= timedelta(days=1)
    days.reverse()
    rows = []
    for i, day in enumerate(days):
        close = 36000.0 + i * 12.0 + (80.0 if i % 2 else -60.0)
        rows.append({
            "date": day.isoformat(),
            "close": close,
            "max": close + 120.0,
            "min": close - 150.0,
            "Trading_Volume": 5_000_000_000 + i * 10_000_000,
        })
    return rows


class _FakeResponse:
    def __init__(self, payload):
        self.status_code = 200
        self._payload = payload

    def json(self):
        return self._payload


def _fetch_with_payload(rows, t0=T0):
    with patch("requests.get", return_value=_FakeResponse({"data": rows})) as mock_get:
        records = fetch_finmind_twii_history(t0)
    return records, mock_get


class FinMindHistoryDepthTests(unittest.TestCase):
    def test_deep_history_enables_macd(self):
        records, mock_get = _fetch_with_payload(_sessions_ending(T0, 90))
        self.assertIsNotNone(records)
        self.assertGreaterEqual(len(records), 26)
        self.assertEqual(records[-1]["date"], T0)
        macd, signal, hist = calc_macd([r["close"] for r in records])
        self.assertIsNotNone(macd)
        self.assertIsNotNone(signal)
        self.assertIsNotNone(hist)
        # Pin the widened request window: start = T0 - 120 calendar days.
        expected_start = (date.fromisoformat(T0) - timedelta(days=120)).isoformat()
        called_url = mock_get.call_args[0][0]
        self.assertIn(f"start_date={expected_start}", called_url)
        self.assertIn(f"end_date={T0}", called_url)

    def test_history_capped_at_90_sessions(self):
        records, _ = _fetch_with_payload(_sessions_ending(T0, 120))
        self.assertIsNotNone(records)
        self.assertEqual(len(records), 90)
        self.assertEqual(records[-1]["date"], T0)

    def test_short_history_keeps_macd_disabled(self):
        # >=14 sessions still accepted (RSI/volume usable) but MACD stays
        # honestly None below 26 closes.
        records, _ = _fetch_with_payload(_sessions_ending(T0, 20))
        self.assertIsNotNone(records)
        self.assertEqual(len(records), 20)
        self.assertEqual(calc_macd([r["close"] for r in records]), (None, None, None))

    def test_stale_history_still_rejected(self):
        records, _ = _fetch_with_payload(_sessions_ending("2026-12-10", 90))
        self.assertIsNone(records)


if __name__ == "__main__":
    unittest.main()

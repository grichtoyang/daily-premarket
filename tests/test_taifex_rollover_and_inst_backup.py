"""2026-12-17 defects: settled-expiry walls label + institutional backup/budget."""
import unittest
from unittest.mock import Mock, patch

from src.sources import taifex


def _chain_row(month, expiry, strike, kind, oi):
    return {"contract_month": month, "contract_expiry_date": expiry,
            "strike": strike, "type": kind, "open_interest": oi}


CHAIN = [
    _chain_row("202612", "20261216", 36600, "call", 6546),
    _chain_row("202612", "20261216", 28000, "put", 6394),
    _chain_row("202612F3", "20261218", 37000, "call", 100),
    _chain_row("202612F3", "20261218", 36000, "put", 100),
    _chain_row("202701", "20270120", 38000, "call", 5000),
    _chain_row("202701", "20270120", 37000, "call", 3000),
    _chain_row("202701", "20270120", 34000, "put", 4000),
    _chain_row("202701", "20270120", 35000, "put", 2000),
]


class RolloverPrimaryExpiryTests(unittest.TestCase):
    def test_settlement_day_rolls_to_next_monthly_and_recomputes(self):
        month, override, note = taifex._rollover_primary_expiry(
            CHAIN, {"contract_month": "202612", "expiry": "2026-12-16"}, "2026-12-16")
        self.assertEqual(month, "202701")
        self.assertEqual(override["call_wall"]["strike"], 38000)
        self.assertEqual(override["put_wall"]["strike"], 34000)
        self.assertIn("max_pain", override)
        self.assertIn("換月至 202701", note)

    def test_future_primary_unchanged(self):
        month, override, note = taifex._rollover_primary_expiry(
            CHAIN, {"contract_month": "202701", "expiry": "2027-01-20"}, "2026-12-16")
        self.assertEqual((month, override, note), ("202701", None, None))

    def test_no_future_expiry_honest_unavailable(self):
        month, override, note = taifex._rollover_primary_expiry(
            CHAIN[:2], {"contract_month": "202612", "expiry": "2026-12-16"}, "2026-12-16")
        self.assertIsNone(month)
        self.assertEqual(override, {})
        self.assertIn("unavailable", note)

    def test_weekly_only_fallback(self):
        month, override, _ = taifex._rollover_primary_expiry(
            CHAIN[:4], {"contract_month": "202612", "expiry": "2026-12-16"}, "2026-12-16")
        self.assertEqual(month, "202612F3")
        self.assertEqual(override["call_wall"]["strike"], 37000)


class Slow502FailFastTests(unittest.TestCase):
    def test_slow_502_no_immediate_retry(self):
        resp = Mock(status_code=502)
        resp.json.return_value = {}
        ticks = iter([0.0, 14.0])
        with patch.object(taifex.requests, "get", return_value=resp) as get, \
                patch("time.perf_counter", side_effect=lambda: next(ticks)), \
                patch("time.sleep") as sleep:
            self.assertIsNone(taifex._get_impl("futures-institutional", "2026-12-16"))
        self.assertEqual(get.call_count, 1)
        sleep.assert_not_called()

    def test_fast_502_still_retries_once(self):
        resp = Mock(status_code=502)
        resp.json.return_value = {}
        ticks = iter([0.0, 1.0, 2.0, 3.0])
        with patch.object(taifex.requests, "get", return_value=resp) as get, \
                patch("time.perf_counter", side_effect=lambda: next(ticks)), \
                patch("time.sleep"):
            self.assertIsNone(taifex._get_impl("futures-institutional", "2026-12-16"))
        self.assertEqual(get.call_count, 2)


class BudgetMathTests(unittest.TestCase):
    def test_backup_chain_worst_case_bounded(self):
        # Snapshot backup: 2 tries x timeout + 5s sleep between.
        snapshot_worst = 2 * taifex.FUT_INST_SNAPSHOT_TIMEOUT_S + 5
        # Delayed retry: _get_impl 2 attempts x timeout + max 4s backoff.
        retry_worst = 2 * taifex.FUT_INST_RETRY_TIMEOUT_S + 4
        # Sequential backup total must stay well inside the 180s daily-data cap
        # alongside a normal ~60-90s fetch; slow-502 fail-fast removes the
        # second ~14s+ wait per sick endpoint from the initial parallel batch.
        self.assertEqual(snapshot_worst, 25)
        self.assertEqual(retry_worst, 28)
        self.assertLess(snapshot_worst + retry_worst, 60)
        self.assertGreaterEqual(taifex.SLOW_502_FAILFAST_S, 5)
        self.assertLessEqual(taifex.SLOW_502_FAILFAST_S, 15)


if __name__ == "__main__":
    unittest.main()

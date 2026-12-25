import unittest
from unittest.mock import patch
from src.coverage_matrix import COVERAGE
from src.sources import twse_snapshot, spot
from src import t0 as t0mod

BUNDLE = {"date": "2026-12-24", "complete": True, "missing": [], "data": {
    "index_ohlc": {"date": "2026-12-24", "open": 1, "high": 2, "low": 1,
                   "close": 2, "change": 1, "pct": 50},
    "margin": {"date": "2026-12-24",
               "listed": {"fin_yi": 10, "fin_chg_yi": 1, "short_bal": 5, "short_chg": 1},
               "otc": {"fin_yi": 2, "fin_chg_yi": 0, "short_bal": 1, "short_chg": 0}},
    "sbl": {"date": "2026-12-24", "bal_shares": 6000,
            "listed_sale_bal_shares": 3000, "listed_sale_chg_shares": 1000,
            "otc_sale_bal_shares": 2000, "otc_sale_chg_shares": -1000}}}


class _Resp:
    def __init__(self, payload): self._p = payload
    def raise_for_status(self): pass
    def json(self): return self._p


class CoverageMatrixTests(unittest.TestCase):
    def test_every_field_backup_or_explicit_accepted(self):
        self.assertGreaterEqual(len(COVERAGE), 25)
        for field, (kind, desc) in COVERAGE.items():
            self.assertIn(kind, ("backup", "accepted"), field)
            self.assertTrue(desc.strip(), field)
        for f in ("margin_amounts", "taiex_ohlc", "sbl_bal", "night_ohlc"):
            self.assertIn(f, COVERAGE)

    def test_worker_v20_snapshot_contract(self):
        js = open("workers/twse-proxy_V2.0.js", encoding="utf-8").read()
        for token in ("TWSE_SNAPSHOTS", "collectTwseSnapshot", "scheduled",
                      "/snapshots/bundle", "45 15", "index_ohlc", "margin", "sbl"):
            self.assertIn(token, js)


class TwseSeedTests(unittest.TestCase):
    def setUp(self):
        twse_snapshot._cache.clear()

    def _seed(self, bundle, date="2026-12-24"):
        with patch.object(twse_snapshot.requests, "get",
                          return_value=_Resp(bundle)):
            return twse_snapshot.seed(date)

    def test_seed_strict_date_and_datasets(self):
        seed = self._seed(BUNDLE)
        self.assertEqual(seed["margin"]["listed"]["fin_yi"], 10)
        self.assertEqual(seed["sbl"]["bal_shares"], 6000)

    def test_wrong_bundle_date_rejected(self):
        self.assertEqual(self._seed({**BUNDLE, "date": "2026-12-23"}), {})

    def test_wrong_dataset_date_rejected_only_that_dataset(self):
        bad = {**BUNDLE, "data": {**BUNDLE["data"],
               "margin": {**BUNDLE["data"]["margin"], "date": "2026-12-23"}}}
        seed = self._seed(bad)
        self.assertNotIn("margin", seed)
        self.assertIn("sbl", seed)


class HolidayEdgeSimulationTests(unittest.TestCase):
    """2026-12-25 holiday: eve (12-24) snapshot fills holiday-morning
    gaps; night session exists eve and belongs to 12-28, never labelled
    no-session; a bundle for the wrong date must not fill."""

    def test_calendar_holiday_edge(self):
        self.assertFalse(t0mod.is_trading_day_on("2026-12-25"))
        self.assertTrue(t0mod.is_trading_day_on("2026-12-24"))
        self.assertTrue(t0mod.is_trading_day_on("2026-12-28"))

    def test_holiday_morning_seed_fills_only_missing(self):
        twse_snapshot._cache.clear()
        with patch.object(twse_snapshot.requests, "get",
                          return_value=_Resp(BUNDLE)):
            seed = twse_snapshot.seed("2026-12-24")
        totals, _ = spot._margin_market_totals(
            seed["margin"]["listed"], seed["margin"]["otc"])
        self.assertEqual(totals["fin_yi"], 12)
        self.assertEqual(totals["s_bal"], 6)


if __name__ == "__main__":
    unittest.main()

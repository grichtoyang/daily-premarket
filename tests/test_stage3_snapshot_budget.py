"""Stage 3: full snapshot-first + global time budget (2026-12-18)."""
import time
import unittest
from unittest.mock import patch

from src import budget
from src.sources import taifex


class BudgetMathTests(unittest.TestCase):
    def tearDown(self):
        budget.reset()

    def test_total_within_cap(self):
        # Whole-job cap: checkout 10 + process 150 + render 10 + commit 10.
        self.assertEqual(budget.CHECKOUT_RESERVE_S + budget.TOTAL_BUDGET_S
                         + budget.RENDER_RESERVE_S + budget.COMMIT_RESERVE_S,
                         180)

    def test_no_budget_passthrough(self):
        budget.reset()
        self.assertEqual(budget.cap(40, tier=2), 40)

    def test_tier_reserve_shrinks_optional_first(self):
        budget.start(170)
        # Simulate 120s elapsed.
        budget._deadline = time.monotonic() + 50
        self.assertIsNone(budget.cap(25, tier=2))       # 50-60 <0 degrade
        self.assertAlmostEqual(budget.cap(40, tier=1), 25, places=3)    # 50-25 reserve
        self.assertEqual(budget.cap(40, tier=0), 40)    # core protected
        budget._deadline = time.monotonic() + 2
        self.assertIsNone(budget.cap(40, tier=0))       # below minimum

    def test_compound_worst_case_bounded_by_deadline(self):
        # Every segment timeout is capped at remaining-reserve, so the
        # sum of sequential segments can never exceed the deadline:
        # each cap <= remaining at its start.
        budget.start(170)
        budget._deadline = time.monotonic() + 30
        for tier in (2, 1, 0):
            c = budget.cap(90, tier=tier)
            self.assertTrue(c is None or c <= 30)


def _inst_rows():
    return [{"institution": k, "long_volume": 10, "short_volume": 4,
             "net_volume": 6, "long_amount": 1000, "short_amount": 400,
             "net_amount": 600}
            for k in ("foreign", "investment_trust", "dealer")]


class SnapshotSeedTests(unittest.TestCase):
    def tearDown(self):
        taifex._SNAP_CACHE.clear()
        budget.reset()

    def _bundle(self, **over):
        b = {"date": "2026-12-17", "trust_pos": True, "data": {
            "fut_trade_day": _inst_rows(),
            "opt_pos_day": [{"institution": "foreign", "net_volume": 5},
                            {"institution": "dealer", "net_volume": -3}],
            "walls": {"call_wall": {"strike": 40500},
                      "put_wall": {"strike": 35000},
                      "max_pain": {"strike": 36500},
                      "primary_expiry": {"contract_month": "202701",
                                         "expiry": "2027-01-20"}},
            "fut_trade_night": _inst_rows(),
        }}
        b.update(over)
        return b

    def test_seed_all_bundle_datasets_not_night(self):
        with patch("src.sources.taifex.snapshot_bundle",
                   return_value=self._bundle()):
            seed, notes = taifex._snapshot_seed("2026-12-17")
        self.assertEqual(set(seed), {"futures-institutional",
                                     "options-institutional",
                                     "options-key-levels"})
        self.assertTrue(notes)

    def test_seed_rejects_wrong_date_and_untrusted_pos(self):
        with patch("src.sources.taifex.snapshot_bundle",
                   return_value=self._bundle(date="2026-12-16")):
            seed, _ = taifex._snapshot_seed("2026-12-17")
        self.assertEqual(seed, {})
        with patch("src.sources.taifex.snapshot_bundle",
                   return_value=self._bundle(trust_pos=False)):
            seed, _ = taifex._snapshot_seed("2026-12-17")
        # Walls (dated identity) still seed; dateless positions do not.
        self.assertEqual(set(seed), {"options-key-levels"})

    def test_initial_batch_skips_seeded(self):
        fetched = []
        taifex._fetch_initial_batch(
            lambda ep, t0: fetched.append(ep) or {"ok": True},
            "2026-12-17", skip=frozenset({"futures-institutional",
                                          "options-key-levels"}))
        self.assertNotIn("futures-institutional", fetched)
        self.assertNotIn("options-key-levels", fetched)
        self.assertIn("futures-price", fetched)


class WallsArchiveTests(unittest.TestCase):
    def test_parse_walls_baseline_strict_date(self):
        import pathlib, tempfile
        text = ("- 牆位基準：資料日期 2026-12-16；到期月份 202701；"
                "Call Wall 42,000；Put Wall 40,000；Max Pain 39,000\n")
        with tempfile.TemporaryDirectory() as tmp:
            d = pathlib.Path(tmp) / "data_reports"
            d.mkdir(parents=True)
            (d / "DATA_REPORT_20261216.md").write_text(text, encoding="utf-8")
            with patch("src.sources.taifex.__file__",
                       f"{tmp}/src/sources/taifex.py"):
                out = taifex._prev_report_baseline("2026-12-16")
                wrong = taifex._prev_report_baseline("2026-12-15")
        self.assertEqual(out["walls"]["call"], 42000)
        self.assertEqual(wrong, {})


if __name__ == "__main__":
    unittest.main()

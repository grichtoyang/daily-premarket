"""Snapshot narrative contradiction + field-list semantics (2026-12-18).

Seed read succeeded but a later second bundle read was budget-degraded
to unavailable, so the report said snapshot unavailable while seeded
data was in use. Single cached read (success or failure) is the truth.
"""
import unittest
from unittest.mock import MagicMock, patch

from src import budget
from src.fetch_data import _coverage_status_lines, _stamp_real_missing
from src.sources import taifex, taifex_official


class SnapshotSingleRead(unittest.TestCase):
    def setUp(self):
        taifex._SNAP_CACHE.clear()
        budget.reset()

    def tearDown(self):
        taifex._SNAP_CACHE.clear()
        budget.reset()

    def _ok_response(self):
        r = MagicMock(status_code=200)
        r.json.return_value = {"ok": True, "date": "2026-12-17",
                               "data": {"date": "2026-12-17", "data": {},
                                        "collected_at": "2026-12-17T10:00:00Z"}}
        return r

    def test_cached_bundle_survives_budget_exhaustion(self):
        with patch.object(taifex.requests, "get",
                          return_value=self._ok_response()) as get:
            first = taifex.snapshot_bundle("2026-12-17", attempts=1)
            self.assertIsNotNone(first)
            budget.start(total_s=0.001)  # deadline exhausted
            second = taifex.snapshot_bundle("2026-12-17")
            self.assertIs(second, first)
            self.assertEqual(get.call_count, 1)
            self.assertNotIn("snapshot:2026-12-17", budget.degraded())

    def test_failed_read_cached_never_refetched(self):
        with patch.object(taifex.requests, "get",
                          side_effect=RuntimeError("down")) as get:
            self.assertIsNone(taifex.snapshot_bundle("2026-12-17", attempts=1))
            self.assertIsNone(taifex.snapshot_bundle("2026-12-17"))
            self.assertEqual(get.call_count, 1)

    def test_budget_blocked_first_read_is_unavailable_once(self):
        budget.start(total_s=0.001)
        with patch.object(taifex.requests, "get") as get:
            self.assertIsNone(taifex.snapshot_bundle("2026-12-17"))
            self.assertIsNone(taifex.snapshot_bundle("2026-12-17"))
            get.assert_not_called()
            self.assertEqual(budget.degraded().count("snapshot:2026-12-17"), 1)


class FieldListSemantics(unittest.TestCase):
    def test_list_annotated_as_fetch_inventory(self):
        lines = _coverage_status_lines([], ["futures.top10_change"])
        self.assertIn("- 未取得欄位 (1)：futures.top10_change", lines[1])
        self.assertIn("本次抓取盤點", lines[1])
        self.assertIn("保護合併後最終值見表格", lines[1])
        self.assertIn("沿用前版", lines[1])

    def test_real_missing_line_says_final_state(self):
        text = "| a | unavailable |\n- 未取得欄位 (1)：x（本次抓取盤點）\n"
        stamped = _stamp_real_missing(text)
        self.assertIn("保護合併後最終 unavailable 格", stamped)
        self.assertIn("真實缺失：1 格", stamped)


class Top10BudgetPriority(unittest.TestCase):
    def setUp(self):
        taifex_official._cache.clear()
        budget.reset()

    def tearDown(self):
        taifex_official._cache.clear()
        budget.reset()

    def test_top10_official_is_tier0(self):
        # Remaining below tier1 reserve but above tier0 floor: tier1
        # would degrade, tier0 top10 must still fetch.
        budget.start(total_s=20)
        rows = [{"Contract": "TX", "TypeOfTraders": "0",
                 "SettlementMonth": "202701", "Date": "20261217",
                 "Top10Buy": "100", "Top10Sell": "40"}]
        r = MagicMock(status_code=200)
        r.json.return_value = rows
        r.raise_for_status.return_value = None
        with patch.object(taifex_official.requests, "get", return_value=r):
            out = taifex_official.top10_fut("202701", "")
        self.assertEqual(out["net"], 60)

    def test_budget_degrade_no_sleep(self):
        budget.start(total_s=0.001)
        with patch("time.sleep") as sleep:
            out = taifex_official.top10_fut("202701", "")
        self.assertIsNone(out["net"])
        sleep.assert_not_called()


if __name__ == "__main__":
    unittest.main()

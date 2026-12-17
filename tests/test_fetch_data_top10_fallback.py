"""Top10 變化備援基準：Worker 快照缺 dataset 時讀前日報告官方值。

2026-12-14 實例：Worker 18:00 收集時 TAIFEX 期貨前十大 OpenAPI 逾時，
bundle partial 缺 top10fut（catch-up 只補 chain/walls），報告變化 unavailable。
前日報告 DATA_REPORT_20261211 已發布官方淨值 +9,966（202612），
當前 12/14 淨值 +7,589，變化應為 -2,377。
"""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src import fetch_data

PREV_REPORT = """# DATA_REPORT_20261211

### 4．前十大交易人多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 84,873 | TAIFEX Proxy |
| 前十大交易人空方 OI | 74,907 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +9,966 | TAIFEX Proxy |
| 多空淨 OI 變化 (2026-12-10→2026-12-11) | -6,180 | TAIFEX Proxy snapshots (2026-12-10) |
- 資料日期：2026-12-11 (TypeOfTraders=0 全部交易人；契約月份 202612)

### 5．日盤、夜盤法人交易資料

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 44,065 | TAIFEX Proxy |
| 買權空方 OI | 54,619 | TAIFEX Proxy |
| 買權多空淨 OI | -10,554 | TAIFEX Proxy |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 30,599 | TAIFEX Proxy |
| 賣權空方 OI | 26,381 | TAIFEX Proxy |
| 賣權多空淨 OI | +4,218 | TAIFEX Proxy |
- 資料日期：買權 2026-12-11／賣權 2026-12-11 (TypeOfTraders=0 全部交易人；契約月份 202612)

#### 大戶流向（全日；前十大無日夜拆分）
"""


class PrevReportTop10FallbackTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out_dir = Path(self.tmp.name)
        (self.out_dir / "DATA_REPORT_20261211.md").write_text(
            PREV_REPORT, encoding="utf-8")
        for target, value in (
            ("src.fetch_data.OUT_DIR", self.out_dir),
        ):
            p = patch(target, value)
            p.start()
            self.addCleanup(p.stop)
        p = patch.object(fetch_data.taifex, "_previous_trading_day_iso",
                         side_effect=lambda d: {"2026-12-14": "2026-12-11"}.get(d))
        p.start()
        self.addCleanup(p.stop)

    def test_futures_fallback_computes_change_from_prev_report(self):
        result = fetch_data._prev_report_top10_change(
            "202612", "2026-12-14", 7589, cur_date="2026-12-14")
        self.assertIsNotNone(result)
        self.assertEqual(result["chg"], -2377)
        self.assertEqual(result["prev_date"], "2026-12-11")
        self.assertEqual(result["cur_date"], "2026-12-14")
        self.assertIn("DATA_REPORT_20261211", result["source_label"])

    def test_options_fallback_by_callput(self):
        result = fetch_data._prev_report_top10_change(
            "202612", "2026-12-14", -12398, cur_date="2026-12-14",
            dataset="top10opt", callput="買權")
        self.assertIsNotNone(result)
        self.assertEqual(result["chg"], -1844)

    def test_month_mismatch_is_unavailable_not_cross_month(self):
        self.assertIsNone(fetch_data._prev_report_top10_change(
            "202701", "2026-12-14", 7589, cur_date="2026-12-14"))

    def test_stale_current_date_is_unavailable(self):
        self.assertIsNone(fetch_data._prev_report_top10_change(
            "202612", "2026-12-14", 7589, cur_date="2026-12-11"))

    def test_missing_prev_report_is_unavailable(self):
        (self.out_dir / "DATA_REPORT_20261211.md").unlink()
        self.assertIsNone(fetch_data._prev_report_top10_change(
            "202612", "2026-12-14", 7589, cur_date="2026-12-14"))

    def test_inconsistent_prev_net_is_unavailable(self):
        path = self.out_dir / "DATA_REPORT_20261211.md"
        path.write_text(PREV_REPORT.replace("+9,966", "+9,000"),
                        encoding="utf-8")
        self.assertIsNone(fetch_data._prev_report_top10_change(
            "202612", "2026-12-14", 7589, cur_date="2026-12-14"))

    def test_snapshot_result_takes_precedence_over_fallback(self):
        snap = {"chg": 111, "status": "available",
                "prev_date": "2026-12-11", "cur_date": "2026-12-14"}
        with patch.object(fetch_data.taifex, "snap_top10_change",
                          return_value=snap):
            result = fetch_data._top10_change_with_fallback(
                "202612", "2026-12-14", 7589, cur_date="2026-12-14")
        self.assertIs(result, snap)

    def test_rollover_reset_does_not_fall_back_to_old_month(self):
        # Rollover to 202701: prev report main section is old month 202612
        # with no archived all-contract baseline and no CSV -> honest reset stands,
        # never cross-month subtraction. (With an archived baseline the
        # same-contract change is computed; see
        # test_top10_all_contract_substitute.)
        rollover = {"chg": None, "status": "rollover_baseline_reset"}
        with patch.object(fetch_data.taifex, "snap_top10_change",
                          return_value=rollover), \
             patch("src.fetch_data.taifex_official.large_trader_csv_all",
                   return_value={}):
            result = fetch_data._top10_change_with_fallback(
                "202701", "2026-12-14", 7589, cur_date="2026-12-14")
        self.assertIs(result, rollover)

    def test_missing_snapshot_dataset_falls_back(self):
        with patch.object(fetch_data.taifex, "snap_top10_change",
                          return_value=None):
            result = fetch_data._top10_change_with_fallback(
                "202612", "2026-12-14", 7589, cur_date="2026-12-14")
        self.assertEqual(result["chg"], -2377)


if __name__ == "__main__":
    unittest.main()

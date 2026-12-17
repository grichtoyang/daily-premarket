"""Top10 換月基準：每日報告存檔次月前十大，換月日同合約可比。

2026-12-17 實測：TAIFEX OpenAPI/Proxy/HTML 皆 latest-date only，
換月後無法回抓新合約前日 Top10。改由每日報告存檔次月基準行，
換月日 _prev_report_top10_change 讀回計算變化。
"""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src import fetch_data
from src.sources import taifex

PREV_WITH_BASELINE = """# DATA_REPORT_20261215

### 4．前十大交易人多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 90,000 | TAIFEX Proxy |
| 前十大交易人空方 OI | 80,000 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +10,000 | TAIFEX Proxy |
- 資料日期：2026-12-15 (TypeOfTraders=0 全部交易人；契約月份 202612)
- 次月前十大基準（換月用）：契約月份 202701；資料日期 2026-12-15；多方 OI 95,000；空方 OI 85,500；淨 OI +9,500

### 5．日盤、夜盤法人交易資料

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 7,000 | TAIFEX Proxy |
| 買權空方 OI | 9,000 | TAIFEX Proxy |
| 買權多空淨 OI | -2,000 | TAIFEX Proxy |
- 資料日期：買權 2026-12-15／賣權 2026-12-15 (TypeOfTraders=0 全部交易人；契約月份 202612)
- 買權次月前十大基準（換月用）：契約月份 202701；資料日期 2026-12-15；多方 OI 6,500；空方 OI 9,100；淨 OI -2,600
- 賣權次月前十大基準（換月用）：契約月份 202701；資料日期 2026-12-15；多方 OI 4,800；空方 OI 4,700；淨 OI +100

#### 大戶流向（全日；前十大無日夜拆分）
"""


class NextMonthBaselineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out_dir = Path(self.tmp.name)
        (self.out_dir / "DATA_REPORT_20261215.md").write_text(
            PREV_WITH_BASELINE, encoding="utf-8")
        p = patch("src.fetch_data.OUT_DIR", self.out_dir)
        p.start()
        self.addCleanup(p.stop)

    def test_next_contract_month(self):
        self.assertEqual(fetch_data._next_contract_month("202612"), "202701")
        self.assertEqual(fetch_data._next_contract_month("202701"), "202702")
        self.assertIsNone(fetch_data._next_contract_month("202613"))
        self.assertIsNone(fetch_data._next_contract_month(""))

    def test_baseline_line_strict_checks(self):
        ok = {"month": "202701", "date": "2026-12-15",
              "buy": 95000, "sell": 85500, "net": 9500}
        line = fetch_data._top10_next_month_baseline_line(
            "", ok, "202701", "2026-12-15")
        self.assertIn("次月前十大基準（換月用）：契約月份 202701", line)
        self.assertIsNone(fetch_data._top10_next_month_baseline_line(
            "", {**ok, "month": "202612"}, "202701", "2026-12-15"))
        self.assertIsNone(fetch_data._top10_next_month_baseline_line(
            "", {**ok, "date": "2026-12-14"}, "202701", "2026-12-15"))
        self.assertIsNone(fetch_data._top10_next_month_baseline_line(
            "", {**ok, "net": 1}, "202701", "2026-12-15"))

    def test_rollover_day_reads_archived_baseline_futures(self):
        r = fetch_data._prev_report_top10_change(
            "202701", "2026-12-16", 12558, "2026-12-16")
        self.assertIsNotNone(r)
        self.assertEqual(r["chg"], 12558 - 9500)
        self.assertIn("次月基準", r["source_label"])

    def test_rollover_day_reads_archived_baseline_options(self):
        r = fetch_data._prev_report_top10_change(
            "202701", "2026-12-16", -2567, "2026-12-16",
            dataset="top10opt", callput="買權")
        self.assertEqual(r["chg"], -2567 - (-2600))

    def test_rollover_reset_falls_through_to_baseline(self):
        reset = {"chg": None, "status": "rollover_baseline_reset",
                 "reason": "x", "prev_month": "202612",
                 "current_month": "202701"}
        with patch("src.fetch_data.taifex.snap_top10_change",
                   return_value=reset):
            r = fetch_data._top10_change_with_fallback(
                "202701", "2026-12-16", 12558, cur_date="2026-12-16")
        self.assertEqual(r["chg"], 12558 - 9500)

    def test_no_baseline_keeps_honest_reset(self):
        (self.out_dir / "DATA_REPORT_20261215.md").write_text(
            "# DATA_REPORT_20261215\n", encoding="utf-8")
        reset = {"chg": None, "status": "rollover_baseline_reset",
                 "reason": "x", "prev_month": "202612",
                 "current_month": "202701"}
        with patch("src.fetch_data.taifex.snap_top10_change",
                   return_value=reset):
            r = fetch_data._top10_change_with_fallback(
                "202701", "2026-12-16", 12558, cur_date="2026-12-16")
        self.assertEqual(r["status"], "rollover_baseline_reset")
        self.assertIsNone(r["chg"])


class ChainBudgetTests(unittest.TestCase):
    def test_chain_fetch_budget_constants(self):
        # Worst case: one slow chain attempt capped at 25s, then break;
        # never 3 dates x 90s stacking past the 3-minute cap.
        self.assertLessEqual(taifex.CHAIN_FETCH_TIMEOUT_S, 25)
        self.assertLess(taifex.CHAIN_SLOW_FAIL_BREAK_S,
                        taifex.CHAIN_FETCH_TIMEOUT_S)


class OiDistributionUnavailableTests(unittest.TestCase):
    """2026-12-17 V9 #852: chain down -> distribution unavailable rows must
    not become a fake chart series; honest state in template + audit."""

    def test_builder_filters_unavailable_distribution_rows(self):
        src = Path("scripts/v9_pro_builder.py").read_text(encoding="utf-8")
        self.assertIn("_valid_oi_rows(parse_table(\"#### Call OI 分布明細 Top10\"))", src)
        self.assertIn("_valid_oi_rows(parse_table(\"#### Put OI 分布明細 Top10\"))", src)

    def test_template_and_audit_honest_unavailable(self):
        tpl = Path("templates/v9-pro-react-template.html").read_text(encoding="utf-8")
        self.assertIn('"data-oi-state":oiUnavailable?"unavailable":"available"', tpl)
        self.assertIn("Call OI 分布 unavailable", tpl)
        audit = Path("tests/browser_dashboard_audit.mjs").read_text(encoding="utf-8")
        self.assertIn('oiState === "unavailable"', audit)
        self.assertIn("OI 分布 unavailable", audit)



class GexSynthesisUnavailableTests(unittest.TestCase):
    """2026-12-17 V9 #853: chain down -> GEX synthesis must state honest
    unavailable visibly; audit accepts only that explicit state."""

    def test_template_gex_unavailable_wording(self):
        tpl = Path("templates/v9-pro-react-template.html").read_text(encoding="utf-8")
        self.assertIn("GEX 綜合判讀 unavailable（chain 未取得，不推估）", tpl)
        self.assertIn("最大正曝險、最大負曝險與 OI／GEX 履約價重合檢查均無法判定", tpl)
        self.assertIn("GEX 曝險分布 unavailable（chain 未取得，不推估）", tpl)

    def test_audit_requires_explicit_unavailable_state(self):
        audit = Path("tests/browser_dashboard_audit.mjs").read_text(encoding="utf-8")
        self.assertIn('summaryText.includes("GEX 綜合判讀 unavailable")', audit)
        # Data-present path still requires the three exposure checks.
        self.assertIn('"最大正曝險",', audit)
        self.assertIn('"OI／GEX 履約價",', audit)

if __name__ == "__main__":
    unittest.main()

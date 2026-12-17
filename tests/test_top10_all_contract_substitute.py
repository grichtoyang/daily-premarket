"""Top10 兩定義並存：近月為主，換月日所有契約合計變化替代。

2026-12-17 實測：TAIFEX 大額交易人只公布週合計/近月/所有契約合計
三類列，次月合約自身 Top10 不存在，事前存檔次月基準是死路徑。
使用者決策兩者並存：每日存檔所有契約合計基準，換月首日以合計變化
替代並標明定義不同；缺檔時官網 CSV 回補。替代值不進法人序列。
"""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src import fetch_data
from src.sources import taifex, taifex_official

PREV_WITH_ALL = """# DATA_REPORT_20261215

### 4．前十大交易人多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 90,000 | TAIFEX Proxy |
| 前十大交易人空方 OI | 80,000 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +10,000 | TAIFEX Proxy |
- 資料日期：2026-12-15 (TypeOfTraders=0 全部交易人；契約月份 202612)
- 所有契約前十大基準：資料日期 2026-12-15；多方 OI 100,073；空方 OI 91,059；淨 OI +9,014

### 5．日盤、夜盤法人交易資料

### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | 7,000 | TAIFEX Proxy |
| 買權空方 OI | 9,000 | TAIFEX Proxy |
| 買權多空淨 OI | -2,000 | TAIFEX Proxy |
- 資料日期：買權 2026-12-15／賣權 2026-12-15 (TypeOfTraders=0 全部交易人；契約月份 202612)
- 買權所有契約前十大基準：資料日期 2026-12-15；多方 OI 78,086；空方 OI 107,924；淨 OI -29,838
- 賣權所有契約前十大基準：資料日期 2026-12-15；多方 OI 52,634；空方 OI 43,885；淨 OI +8,749

#### 大戶流向（全日；前十大無日夜拆分）
"""

CUR_ALL_FUT = {"date": "2026-12-16", "buy": 101369, "sell": 89035,
               "net": 12334, "month": "999912", "via": "official-all"}
RESET = {"chg": None, "status": "rollover_baseline_reset", "reason": "x",
         "prev_month": "202612", "current_month": "202701"}


class AllContractSubstituteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out_dir = Path(self.tmp.name)
        (self.out_dir / "DATA_REPORT_20261215.md").write_text(
            PREV_WITH_ALL, encoding="utf-8")
        p = patch("src.fetch_data.OUT_DIR", self.out_dir)
        p.start()
        self.addCleanup(p.stop)

    def test_baseline_line_strict_checks(self):
        line = fetch_data._top10_all_baseline_line("", CUR_ALL_FUT, "2026-12-16")
        self.assertIn("所有契約前十大基準：資料日期 2026-12-16", line)
        self.assertIsNone(fetch_data._top10_all_baseline_line(
            "", {**CUR_ALL_FUT, "date": "2026-12-15"}, "2026-12-16"))
        self.assertIsNone(fetch_data._top10_all_baseline_line(
            "", {**CUR_ALL_FUT, "net": 1}, "2026-12-16"))

    def test_rollover_substitute_from_archived_baseline(self):
        with patch("src.fetch_data.taifex.snap_top10_change",
                   return_value=dict(RESET)):
            r = fetch_data._top10_change_with_fallback(
                "202701", "2026-12-16", 12558, cur_date="2026-12-16",
                cur_all=CUR_ALL_FUT)
        self.assertEqual(r["status"], "available_all_contract_substitute")
        self.assertEqual(r["chg"], 12334 - 9014)
        self.assertIn("定義不同", r["source_label"])

    def test_rollover_substitute_options(self):
        cur_all = {"date": "2026-12-16", "buy": 45265, "sell": 58165,
                   "net": -12900, "month": "999912"}
        with patch("src.fetch_data.taifex.snap_top10_change",
                   return_value=dict(RESET)):
            r = fetch_data._top10_change_with_fallback(
                "202701", "2026-12-16", -2567, cur_date="2026-12-16",
                dataset="top10opt", callput="買權", cur_all=cur_all)
        self.assertEqual(r["chg"], -12900 - (-29838))

    def test_csv_backfill_when_archive_absent(self):
        (self.out_dir / "DATA_REPORT_20261215.md").write_text(
            "# DATA_REPORT_20261215\n", encoding="utf-8")
        csv_all = {"futures": {
            "2026-12-15": {"buy": 100073, "sell": 91059, "net": 9014},
            "2026-12-16": {"buy": 101369, "sell": 89035, "net": 12334}}}
        with patch("src.fetch_data.taifex.snap_top10_change",
                   return_value=dict(RESET)), \
             patch("src.fetch_data.taifex_official.large_trader_csv_all",
                   return_value=csv_all):
            r = fetch_data._top10_change_with_fallback(
                "202701", "2026-12-16", 12558, cur_date="2026-12-16",
                cur_all=None)
        self.assertEqual(r["chg"], 12334 - 9014)
        self.assertIn("CSV基準", r["source_label"])

    def test_no_baseline_no_csv_keeps_honest_reset(self):
        (self.out_dir / "DATA_REPORT_20261215.md").write_text(
            "# DATA_REPORT_20261215\n", encoding="utf-8")
        with patch("src.fetch_data.taifex.snap_top10_change",
                   return_value=dict(RESET)), \
             patch("src.fetch_data.taifex_official.large_trader_csv_all",
                   return_value={}):
            r = fetch_data._top10_change_with_fallback(
                "202701", "2026-12-16", 12558, cur_date="2026-12-16",
                cur_all=CUR_ALL_FUT)
        self.assertEqual(r["status"], "rollover_baseline_reset")
        self.assertIsNone(r["chg"])

    def test_non_rollover_missing_does_not_substitute(self):
        # Same month, snapshot missing, prev report same month but section
        # values absent -> no substitute (definition switch is rollover-only).
        with patch("src.fetch_data.taifex.snap_top10_change",
                   return_value=None), \
             patch("src.fetch_data.taifex_official.large_trader_csv_all") as csv_mock:
            r = fetch_data._top10_change_with_fallback(
                "202612", "2026-12-16", 12558, cur_date="2026-12-16",
                cur_all=CUR_ALL_FUT)
        # prev report section gives same-month change via fallback instead
        self.assertEqual(r["chg"], 12558 - 10000)
        csv_mock.assert_not_called()


class AllContractSourceTests(unittest.TestCase):
    def test_official_all_row_strict_date(self):
        rows = [{"Date": "20261216", "SettlementMonth": "999912",
                 "Top10Buy": "101369", "Top10Sell": "89035"},
                {"Date": "20261215", "SettlementMonth": "999912",
                 "Top10Buy": "1", "Top10Sell": "2"}]
        out = taifex_official._all_contract_row(rows, "2026-12-16")
        self.assertEqual(out["net"], 12334)
        out = taifex_official._all_contract_row(rows, "2026-12-17")
        self.assertIsNone(out["net"])

    def test_csv_parse_all_contract_only(self):
        text = (
            "日期,商品(契約),商品名稱(契約名稱),到期月份(週別),交易人類別,"
            "前五大交易人買方,前五大交易人賣方,前十大交易人買方,"
            "前十大交易人賣方,全市場未沖銷部位數\n"
            "2026/12/15,TX,臺股期貨,202612,0,1,2,90000,80000,137087\n"
            "2026/12/15,TX,臺股期貨,999999,0,88215,65951,100073,91059,137087\n"
            "2026/12/15,TX,臺股期貨,999999,1,88215,65951,96163,91059,137087\n")
        out = taifex_official._parse_large_trader_csv(
            text, "TX", {"2026-12-15"})
        self.assertEqual(out["futures"]["2026-12-15"]["net"], 9014)

    def test_budget_constants(self):
        # Daily archive: 2 official fetches, 1 attempt x 15s each worst
        # (cache-shared when official path already fetched). CSV backfill
        # rollover-only, parallel, 35s cap. Normal path adds ~4s x2
        # observed; worst stacked 30s archive + 35s CSV only on rollover
        # with archive absent.
        import inspect
        src = inspect.getsource(taifex_official.top10_all_fut)
        self.assertIn("timeout=15, attempts=1", src)
        sig = inspect.signature(taifex_official.large_trader_csv_all)
        self.assertEqual(sig.parameters["timeout"].default, 35)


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

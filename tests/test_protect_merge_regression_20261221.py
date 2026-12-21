import unittest
from src.fetch_data import merge_same_t0, count_real_missing_cells

OLD = """# DATA_REPORT_20261218
- T0 交易日期：`2026-12-18`
- 產出盤別：`全日`
### 11．Call Wall
| 項目 | 數值 | 資料來源 |
|---|---|---|
| 與前一交易日的變化 | unavailable | 本日 Chain 不完整（requested_expiry_not_found） |
### 14．Gamma Flip
| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | 前一交易日 Proxy（2026-12-17；僅供歷史參考，不作當日正式 Flip） | options-market-structure-compact (proxy) |
| Gamma Flip 價位 | 37,039.39 | options-market-structure-compact (proxy) |
| Gamma Flip 資料日期 | 2026-12-17 | TAIFEX Proxy (options-market-structure-compact (proxy)) |
- 台指期總 OI 前日變化：-2,939（來源：TAIFEX Proxy）
- 未取得欄位 (0)：無
"""
NEW = """# DATA_REPORT_20261218
- T0 交易日期：`2026-12-18`
- 產出盤別：`全日`
### 11．Call Wall
| 項目 | 數值 | 資料來源 |
|---|---|---|
| 與前一交易日的變化 (2026-12-17→2026-12-18) | +0 | TAIFEX Proxy snapshots (2026-12-17) |
### 14．Gamma Flip
| 項目 | 數值 | 資料來源 |
|---|---|---|
| Gamma Flip 狀態 | unavailable | unavailable |
| Gamma Flip 價位 | unavailable | unavailable |
| Gamma Flip 資料日期 | unavailable | unavailable |
- 台指期總 OI 前日變化：unavailable（來源：unavailable）
- 全域時間預算降級（reason=budget，誠實 unavailable）：taifex:options-market-structure-compact
- 未取得欄位 (1)：futures.gamma_flip
"""

class ProtectMergeRegression20261221(unittest.TestCase):
    def test_degraded_rerun_does_not_drop_published_values(self):
        merged, _ = merge_same_t0(OLD, NEW, prev_trading_day="2026-12-17")
        self.assertEqual(count_real_missing_cells(merged), 0)
        self.assertIn("37,039.39", merged)
        self.assertIn("-2,939（來源：沿用前版", merged)
        # 新值來源不得被舊的 unavailable 理由凍結
        self.assertIn("TAIFEX Proxy snapshots (2026-12-17)", merged)
        self.assertNotIn("本日 Chain 不完整", merged)

if __name__ == "__main__":
    unittest.main()

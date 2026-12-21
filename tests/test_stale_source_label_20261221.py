"""2026-12-21 residual: value present but source cell still carries the old
unavailable reason (wall_change via stable carryover; same class found on
PutCallRatio change rows labelled 端點未提供 with values present)."""
import unittest
from src.fetch_data import merge_same_t0, count_real_missing_cells

HEAD = """# DATA_REPORT_20261218
- T0 交易日期：`2026-12-18`
- 產出盤別：`全日`
"""
OLD = HEAD + """### 4．Call／Put 比例與變化
| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例變化 (2026-12-17→2026-12-18) | -11.04 | 百分點（pp） | 端點未提供 |
### 11．Call Wall
| 項目 | 數值 | 資料來源 |
|---|---|---|
| 與前一交易日的變化 (2026-12-17→2026-12-18) | +0 | 本日 Chain 不完整（requested_expiry_not_found） |
- 台指期總 OI 前日變化：-2,939（來源：端點未提供）
- 未取得欄位 (0)：無
"""
NEW_SAME = HEAD + """### 4．Call／Put 比例與變化
| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例變化 (2026-12-17→2026-12-18) | -11.04 | 百分點（pp） | TAIFEX Proxy PutCallRatio |
### 11．Call Wall
| 項目 | 數值 | 資料來源 |
|---|---|---|
| 與前一交易日的變化 (2026-12-17→2026-12-18) | +0 | TAIFEX Proxy snapshots (2026-12-17) |
- 台指期總 OI 前日變化：-2,939（來源：TAIFEX Proxy）
- 未取得欄位 (0)：無
"""
NEW_MISSING = HEAD + """### 4．Call／Put 比例與變化
| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| Call／Put 成交量比例變化 | unavailable | 百分點（pp） | 端點未提供 |
### 11．Call Wall
| 項目 | 數值 | 資料來源 |
|---|---|---|
| 與前一交易日的變化 | unavailable | 本日 Chain 不完整（budget_degraded） |
- 台指期總 OI 前日變化：unavailable（來源：unavailable）
- 未取得欄位 (2)：options.wall_change, options.putcall_change
"""

class StaleSourceLabel20261221(unittest.TestCase):
    def test_same_value_proper_source_not_frozen_to_stale_reason(self):
        merged, _ = merge_same_t0(OLD, NEW_SAME, prev_trading_day="2026-12-17")
        self.assertIn("TAIFEX Proxy snapshots (2026-12-17)", merged)
        self.assertIn("TAIFEX Proxy PutCallRatio", merged)
        self.assertNotIn("requested_expiry_not_found", merged)
        self.assertNotIn("端點未提供", merged)
        self.assertEqual(count_real_missing_cells(merged), 0)

    def test_carried_value_does_not_embed_stale_reason(self):
        merged, _ = merge_same_t0(OLD, NEW_MISSING, prev_trading_day="2026-12-17")
        self.assertIn("+0", merged)
        self.assertIn("-11.04", merged)
        self.assertIn("-2,939", merged)
        self.assertNotIn("requested_expiry_not_found", merged)
        self.assertNotIn("budget_degraded", merged)
        self.assertNotIn("端點未提供", merged)
        self.assertEqual(count_real_missing_cells(merged), 0)

if __name__ == "__main__":
    unittest.main()

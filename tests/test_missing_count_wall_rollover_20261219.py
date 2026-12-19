import unittest
from src.fetch_data import count_real_missing_cells

SAT = """| Call／Put 成交量比例變化 | unavailable | 百分點（pp） | 端點未提供 |
| Call／Put OI 比例變化 | unavailable | 百分點（pp） | 端點未提供 |
| 與前一交易日的變化 | unavailable | 本日 Chain 不完整（requested_expiry_not_found） |
| 與前一交易日的變化 | unavailable | 本日 Chain 不完整（requested_expiry_not_found） |
| 與前一交易日的變化 | unavailable | 本日 Chain 不完整（requested_expiry_not_found） |
- 全域時間預算降級（reason=budget，誠實 unavailable）：taifex_official
- TAIFEX 註記：選擇權牆位前日變化 unavailable：reason=current_chain_incomplete
**資料來源：** `Yahoo` (失敗標 unavailable，不推估)
- 真實缺失：7 格（保護合併後最終 unavailable 格）
"""

class CountTest(unittest.TestCase):
    def test_saturday_5_not_7(self):
        self.assertEqual(count_real_missing_cells(SAT), 5)
    def test_bullet_data_value_counts(self):
        self.assertEqual(count_real_missing_cells("- Worker KV 快照：`unavailable`（x）\n- GEX 明細 unavailable；y\n"), 2)
    def test_not_comparable_not_missing(self):
        self.assertEqual(count_real_missing_cells("| 與前一交易日的變化 | 換月不可比 | 前到期已結算 |\n"), 0)

if __name__ == "__main__":
    unittest.main()

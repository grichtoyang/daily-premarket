"""同 T0 沿用年齡門檻（2026-12-10，正確優先於零缺失）。

舊值只有在能證明其資料日期是 T0（前十大區段另允 T0 之前最近一個台股交易日）
時才能沿用；日期過期或無法判定時一律不沿用，維持 unavailable。
被沿用的前十大值，其日期／月份標籤隨值一起帶回。
前一交易日的舊值只允許補缺值，不允許凍結本次新值。
"""
import unittest

from src.fetch_data import merge_same_t0


def _top10_old(date, month="202612", buy="17,360", sell="19,111",
               net="-1,751", chg="+707", chg_src="TAIFEX Proxy snapshots (2026-11-27)"):
    return f"""# DATA_REPORT_20261130
- 報告日期：`2026-12-01`
- T0 交易日期：`2026-11-30`
- 產出盤別：`全日`

## 四、選擇權
### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | {buy} | TAIFEX Proxy |
| 買權空方 OI | {sell} | TAIFEX Proxy |
| 買權多空淨 OI | {net} | TAIFEX Proxy |
| 買權多空淨 OI 變化 | {chg} | {chg_src} |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | 13,865 | TAIFEX Proxy |
| 賣權空方 OI | 15,586 | TAIFEX Proxy |
| 賣權多空淨 OI | -1,721 | TAIFEX Proxy |
| 賣權多空淨 OI 變化 | +482 | {chg_src} |
- 資料日期：買權 {date}／賣權 {date} (TypeOfTraders=0 全部交易人；契約月份 {month})
"""


def _top10_new():
    return """# DATA_REPORT_20261130
- 報告日期：`2026-12-01`
- T0 交易日期：`2026-11-30`
- 產出盤別：`全日`

## 四、選擇權
### 17．選擇權前十大

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 買權多方 OI | unavailable | unavailable |
| 買權空方 OI | unavailable | unavailable |
| 買權多空淨 OI | unavailable | unavailable |
| 買權多空淨 OI 變化 | unavailable | unavailable |

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 賣權多方 OI | unavailable | unavailable |
| 賣權空方 OI | unavailable | unavailable |
| 賣權多空淨 OI | unavailable | unavailable |
| 賣權多空淨 OI 變化 | unavailable | unavailable |
- 資料日期：買權 unavailable／賣權 unavailable (TypeOfTraders=0 全部交易人；契約月份 unavailable)

- 未取得欄位 (options.top10_call.buy_oi)
"""


class AgeGateTop10Tests(unittest.TestCase):
    def test_prev_trading_day_top10_values_are_carried_on_monday(self):
        # T0=11/30（週一），舊值日期 11/27（週五）是前一交易日：前十大文件化
        # 落後約一日，交易日計允許沿用，日期標籤一起帶回。
        old = _top10_old("2026-11-27")
        new = _top10_new()
        merged, filled = merge_same_t0(
            old, new, new_session="全日", protect=True,
            prev_trading_day="2026-11-27")
        self.assertEqual(filled, 16)
        self.assertIn("| 買權多方 OI | 17,360 | 沿用前版（原來源：TAIFEX Proxy） |", merged)
        self.assertIn("| 賣權多方 OI | 13,865 | 沿用前版（原來源：TAIFEX Proxy） |", merged)
        self.assertIn("| 買權多空淨 OI 變化 | +707 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-11-27)） |", merged)
        self.assertIn("- 資料日期：買權 2026-11-27／賣權 2026-11-27 "
                      "(TypeOfTraders=0 全部交易人；契約月份 202612)", merged)
        self.assertIn("同 T0 保護：16 格沿用前版有值", merged)
        self.assertNotIn("同 T0 年齡門檻", merged)

    def test_current_day_top10_values_are_carried_with_date_label(self):
        # 舊值日期 = T0 → 沿用，且日期／月份標籤一起帶回。
        old = _top10_old("2026-11-30")
        new = _top10_new()
        merged, filled = merge_same_t0(old, new, new_session="全日", protect=True)
        self.assertEqual(filled, 16)
        self.assertIn("| 買權多方 OI | 17,360 | 沿用前版（原來源：TAIFEX Proxy） |", merged)
        self.assertIn("| 賣權多方 OI | 13,865 | 沿用前版（原來源：TAIFEX Proxy） |", merged)
        self.assertIn("| 買權多空淨 OI 變化 | +707 | 沿用前版（原來源：TAIFEX Proxy snapshots (2026-11-27)） |", merged)
        self.assertIn("- 資料日期：買權 2026-11-30／賣權 2026-11-30 "
                      "(TypeOfTraders=0 全部交易人；契約月份 202612)", merged)
        self.assertIn("同 T0 保護：16 格沿用前版有值", merged)
        self.assertNotIn("同 T0 年齡門檻", merged)

    def test_documented_lag_t1_top10_values_are_carried_with_date_label(self):
        # T0=12/01（週二），舊值日期 11/30（T0 前一日曆日）：前十大文件化落後
        # 約一日，允許沿用，日期標籤一起帶回。
        old = _top10_old("2026-11-30").replace(
            "# DATA_REPORT_20261130", "# DATA_REPORT_20261201").replace(
            "- T0 交易日期：`2026-11-30`", "- T0 交易日期：`2026-12-01`")
        new = _top10_new().replace(
            "# DATA_REPORT_20261130", "# DATA_REPORT_20261201").replace(
            "- T0 交易日期：`2026-11-30`", "- T0 交易日期：`2026-12-01`")
        merged, filled = merge_same_t0(
            old, new, new_session="全日", protect=True,
            prev_trading_day="2026-11-30")
        self.assertEqual(filled, 16)
        self.assertIn("| 買權多方 OI | 17,360 | 沿用前版（原來源：TAIFEX Proxy） |", merged)
        self.assertIn("- 資料日期：買權 2026-11-30／賣權 2026-11-30 "
                      "(TypeOfTraders=0 全部交易人；契約月份 202612)", merged)
        self.assertNotIn("同 T0 年齡門檻", merged)

    def test_fresh_values_win_over_stale_old_values(self):
        # 舊值過期、新值新鮮：不以舊值凍結新值，新值維持。
        old = _top10_old("2026-11-27")
        new = _top10_old("2026-11-30", buy="18,000", sell="19,500",
                         net="-1,500", chg="+900",
                         chg_src="TAIFEX Proxy snapshots (2026-11-29)")
        merged, filled = merge_same_t0(old, new, new_session="全日", protect=True)
        self.assertIn("| 買權多方 OI | 18,000 | TAIFEX Proxy |", merged)
        self.assertIn("| 買權多空淨 OI 變化 | +900 | TAIFEX Proxy snapshots (2026-11-29) |", merged)
        self.assertNotIn("17,360", merged)
        self.assertNotIn("+707", merged)
        self.assertNotIn("同 T0 年齡門檻", merged)

    def test_holiday_prev_trading_day_top10_values_are_carried(self):
        # 連假情境：T0=2026-04-07（週二），週一 2026-04-06 為清明連假休市日，
        # 前一交易日是週五 2026-04-03 → 允許沿用。
        # 前一交易日以 src/t0.py 的 TWSE 交易日曆判定（休市日集合傳入，不碰網路）。
        from datetime import date
        from src.t0 import prev_trading_day
        prev_td = prev_trading_day(date(2026, 4, 7), {"2026-04-06"})
        self.assertEqual(prev_td, date(2026, 4, 3))
        old = _top10_old("2026-04-03", month="202604").replace(
            "# DATA_REPORT_20261130", "# DATA_REPORT_20260407").replace(
            "- T0 交易日期：`2026-11-30`", "- T0 交易日期：`2026-04-07`")
        new = _top10_new().replace(
            "# DATA_REPORT_20261130", "# DATA_REPORT_20260407").replace(
            "- T0 交易日期：`2026-11-30`", "- T0 交易日期：`2026-04-07`")
        merged, filled = merge_same_t0(
            old, new, new_session="全日", protect=True,
            prev_trading_day=prev_td.isoformat())
        self.assertEqual(filled, 16)
        self.assertIn("| 買權多方 OI | 17,360 | 沿用前版（原來源：TAIFEX Proxy） |", merged)
        self.assertIn("- 資料日期：買權 2026-04-03／賣權 2026-04-03 "
                      "(TypeOfTraders=0 全部交易人；契約月份 202604)", merged)
        self.assertNotIn("同 T0 年齡門檻", merged)

    def test_two_trading_days_back_top10_values_are_not_carried(self):
        # T0=11/30（週一），舊值日期 11/26（週四）是再往前一個交易日，
        # 已過期 → 不沿用。
        old = _top10_old("2026-11-26")
        new = _top10_new()
        merged, filled = merge_same_t0(
            old, new, new_session="全日", protect=True,
            prev_trading_day="2026-11-27")
        self.assertEqual(filled, 0)
        self.assertIn("| 買權多方 OI | unavailable | unavailable |", merged)
        self.assertIn("| 賣權多空淨 OI | unavailable | unavailable |", merged)
        self.assertNotIn("17,360", merged)
        self.assertNotIn("13,865", merged)
        self.assertNotIn("沿用前版", merged)
        self.assertIn("- 資料日期：買權 unavailable／賣權 unavailable "
                      "(TypeOfTraders=0 全部交易人；契約月份 unavailable)", merged)
        self.assertIn("同 T0 年齡門檻", merged)
        self.assertIn("16 格因資料日期過期未沿用", merged)

    def test_t1_not_allowed_when_calendar_unavailable(self):
        # 日曆不可用（prev_trading_day 未傳入）時 fail-closed：即使舊值日期
        # 是 T0 前一日曆日，也不沿用。
        old = _top10_old("2026-11-30").replace(
            "# DATA_REPORT_20261130", "# DATA_REPORT_20261201").replace(
            "- T0 交易日期：`2026-11-30`", "- T0 交易日期：`2026-12-01`")
        new = _top10_new().replace(
            "# DATA_REPORT_20261130", "# DATA_REPORT_20261201").replace(
            "- T0 交易日期：`2026-11-30`", "- T0 交易日期：`2026-12-01`")
        merged, filled = merge_same_t0(old, new, new_session="全日", protect=True)
        self.assertEqual(filled, 0)
        self.assertIn("| 買權多方 OI | unavailable | unavailable |", merged)
        self.assertNotIn("17,360", merged)
        self.assertIn("同 T0 年齡門檻", merged)
        self.assertIn("16 格因資料日期過期未沿用", merged)

    def test_fresh_values_win_over_prev_trading_day_old_values(self):
        # 前一交易日舊值只允許補缺值：本次已有 T0 新值時，新值勝出，
        # 不以舊值凍結（即使舊值日期通過年齡門檻）。
        old = _top10_old("2026-11-27")
        new = _top10_old("2026-11-30", buy="18,000", sell="19,500",
                         net="-1,500", chg="+900",
                         chg_src="TAIFEX Proxy snapshots (2026-11-29)")
        merged, filled = merge_same_t0(
            old, new, new_session="全日", protect=True,
            prev_trading_day="2026-11-27")
        self.assertIn("| 買權多方 OI | 18,000 | TAIFEX Proxy |", merged)
        self.assertIn("| 買權多空淨 OI 變化 | +900 | TAIFEX Proxy snapshots (2026-11-29) |", merged)
        self.assertNotIn("17,360", merged)
        self.assertNotIn("+707", merged)
        self.assertNotIn("同 T0 年齡門檻", merged)


class AgeGateFuturesTop10Tests(unittest.TestCase):
    def _futures_old(self, date):
        return f"""# DATA_REPORT_20261130
- 報告日期：`2026-12-01`
- T0 交易日期：`2026-11-30`
- 產出盤別：`全日`

## 三、期貨
### 4．前十大交易人多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | 113,572 | TAIFEX Proxy |
| 前十大交易人空方 OI | 95,201 | TAIFEX Proxy |
| 前十大交易人多空淨 OI | +18,371 | TAIFEX Proxy |
- 資料日期：{date} (TypeOfTraders=0 全部交易人；契約月份 202612)
"""

    def _futures_new(self):
        return """# DATA_REPORT_20261130
- 報告日期：`2026-12-01`
- T0 交易日期：`2026-11-30`
- 產出盤別：`全日`

## 三、期貨
### 4．前十大交易人多空未平倉部位

| 項目 | 口數 | 資料來源 |
|---|---|---|
| 前十大交易人多方 OI | unavailable | unavailable |
| 前十大交易人空方 OI | unavailable | unavailable |
| 前十大交易人多空淨 OI | unavailable | unavailable |
- 資料日期：unavailable (TypeOfTraders=0 全部交易人；契約月份 unavailable)

- 未取得欄位 (futures.top10.buy_oi)
"""

    def test_prev_trading_day_futures_top10_values_are_carried_on_monday(self):
        # T0=11/30（週一），舊值日期 11/27（週五）是前一交易日 → 允許沿用。
        merged, filled = merge_same_t0(
            self._futures_old("2026-11-27"), self._futures_new(),
            new_session="全日", protect=True, prev_trading_day="2026-11-27")
        self.assertEqual(filled, 6)
        self.assertIn("| 前十大交易人多方 OI | 113,572 | 沿用前版（原來源：TAIFEX Proxy） |", merged)
        self.assertIn("- 資料日期：2026-11-27 (TypeOfTraders=0 全部交易人；契約月份 202612)", merged)
        self.assertNotIn("同 T0 年齡門檻", merged)

    def test_current_futures_top10_values_are_carried_with_date_label(self):
        merged, filled = merge_same_t0(
            self._futures_old("2026-11-30"), self._futures_new(),
            new_session="全日", protect=True)
        self.assertEqual(filled, 6)
        self.assertIn("| 前十大交易人多方 OI | 113,572 | 沿用前版（原來源：TAIFEX Proxy） |", merged)
        self.assertIn("- 資料日期：2026-11-30 (TypeOfTraders=0 全部交易人；契約月份 202612)", merged)
        self.assertNotIn("同 T0 年齡門檻", merged)


class AgeGateMarketRowTests(unittest.TestCase):
    def test_stale_self_dated_market_row_is_not_carried(self):
        # 列內即有資料日期欄：舊列日期 11/19、T0 11/20 → 過期，不沿用。
        old = """# DATA_REPORT_20261120
- T0 交易日期：`2026-11-20`
- 產出盤別：`全日`

## 二、重要市場
### 1. 美股指數
| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 6,800.00 | +10.00 | +0.15% | 2026-11-19 | 2026-11-20T00:00:00+00:00 | America/New_York | Yahoo Finance Chart API |
"""
        new = """# DATA_REPORT_20261120
- T0 交易日期：`2026-11-20`
- 產出盤別：`全日`

## 二、重要市場
### 1. 美股指數
| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | unavailable | unavailable | unavailable | 2026-11-19 | 2026-11-20T00:00:00+00:00 | America/New_York | Yahoo Finance Chart API |

- 未取得欄位 (us.sp500.price)
"""
        merged, filled = merge_same_t0(old, new, new_session="全日", protect=True)
        self.assertEqual(filled, 0)
        self.assertIn("| S&P 500 | ^GSPC | unavailable | unavailable | unavailable | 2026-11-19 |", merged)
        self.assertNotIn("6,800.00", merged)
        self.assertIn("同 T0 年齡門檻", merged)

    def test_current_self_dated_market_row_is_carried(self):
        old = """# DATA_REPORT_20261120
- T0 交易日期：`2026-11-20`
- 產出盤別：`全日`

## 二、重要市場
### 1. 美股指數
| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | 6,800.00 | +10.00 | +0.15% | 2026-11-20 | 2026-11-20T00:00:00+00:00 | America/New_York | Yahoo Finance Chart API |
"""
        new = """# DATA_REPORT_20261120
- T0 交易日期：`2026-11-20`
- 產出盤別：`全日`

## 二、重要市場
### 1. 美股指數
| 項目 | Yahoo Finance 代號 | 收盤／最新值 | 漲跌值 | 漲跌幅 | 資料日期（交易所時區） | 擷取時間（UTC） | 交易所時區 | 資料來源 |
|---|---|---|---|---|---|---|---|---|
| S&P 500 | ^GSPC | unavailable | unavailable | unavailable | 2026-11-20 | 2026-11-20T00:00:00+00:00 | America/New_York | Yahoo Finance Chart API |

- 未取得欄位 (us.sp500.price)
"""
        merged, filled = merge_same_t0(old, new, new_session="全日", protect=True)
        self.assertEqual(filled, 3)
        self.assertIn("| S&P 500 | ^GSPC | 6,800.00 | +10.00 | +0.15% | 2026-11-20 |", merged)
        self.assertNotIn("同 T0 年齡門檻", merged)


class AgeGateUndeterminableTests(unittest.TestCase):
    def test_no_date_anywhere_is_not_carried(self):
        # 沒有 T0 標頭、沒有標題日期、沒有任何日期證據 → 看不出日期，一律不沿用。
        old = """## 一、現貨
### 1. 台股大盤行情
| 項目 | 數值 | 資料來源 |
|---|---|---|
| 加權指數收盤 | 40,298 | TAIFEX Proxy |
"""
        new = """## 一、現貨
### 1. 台股大盤行情
| 項目 | 數值 | 資料來源 |
|---|---|---|
| 加權指數收盤 | unavailable | unavailable |

- 未取得欄位 (spot.taiex.close)
"""
        merged, filled = merge_same_t0(old, new, new_session="全日", protect=True)
        self.assertEqual(filled, 0)
        self.assertIn("| 加權指數收盤 | unavailable | unavailable |", merged)
        self.assertNotIn("40,298", merged)
        self.assertIn("同 T0 年齡門檻", merged)


if __name__ == "__main__":
    unittest.main()

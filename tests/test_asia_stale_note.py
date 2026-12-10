import unittest

from src.fetch_data import _asia_stale_note


def _row(name, symbol, price, date, stale=False, lagged=False):
    q = {"symbol": symbol, "price": price, "change": 1.0, "pct": 0.1,
         "date": date, "source": "Yahoo Finance Chart API", "ok": price is not None}
    if stale:
        q["stale"] = True
        q["stale_reason"] = f"{name}資料日期 {date} 與該市場最近已收盤交易日不一致"
        q["price"] = None
        q["change"] = None
        q["pct"] = None
        q["ok"] = False
    if lagged:
        q["lagged"] = True
        q["lag_sessions"] = 1
        q["lag_reason"] = f"{name}資料日期 {date}，較該市場最近已收盤交易日落後 1 日"
        q["source"] = f"Yahoo Finance Chart API（落後 1 日，資料日期 {date}）"
    return (name, q)


class AsiaStaleNoteTests(unittest.TestCase):
    def test_stale_rows_keep_exact_lagging_t0_sentence(self):
        # merge_same_t0 relies on this exact phrase to stop a stale row being
        # refilled from a previous same-T0 report.
        mk = {"亞洲主要指數": [
            _row("香港恆生", "^HSI", None, "2026-11-25", stale=True),
            _row("日經225", "^N225", 56000.0, "2026-11-26"),
        ]}
        note = _asia_stale_note(mk, "2026-11-26")
        self.assertIn("亞洲主要指數資料日期落後 T0 2026-11-26", note)
        self.assertIn("已將舊行情排除並標示 unavailable", note)
        self.assertIn("香港恆生 2026-11-25", note)

    def test_lagged_rows_are_reported_with_lag_label(self):
        mk = {"亞洲主要指數": [
            _row("香港恆生", "^HSI", 22841.62, "2026-11-25", lagged=True),
            _row("日經225", "^N225", 56000.0, "2026-11-26"),
        ]}
        note = _asia_stale_note(mk, "2026-11-26")
        self.assertIn("落後 1 日", note)
        self.assertIn("香港恆生 2026-11-25", note)
        self.assertIn("不代表 T0 當日走勢", note)
        self.assertNotIn("已將舊行情排除", note)

    def test_stale_and_lagged_rows_are_both_reported(self):
        mk = {"亞洲主要指數": [
            _row("香港恆生", "^HSI", None, "2026-11-25", stale=True),
            _row("上海綜合", "000001.SS", 3538.95, "2026-11-25", lagged=True),
        ]}
        note = _asia_stale_note(mk, "2026-11-26")
        self.assertIn("亞洲主要指數資料日期落後 T0 2026-11-26", note)
        self.assertIn("落後 1 日", note)
        self.assertIn("上海綜合 2026-11-25", note)

    def test_fresh_rows_with_unmatched_values_return_none(self):
        mk = {"亞洲主要指數": [
            _row("日經225", "^N225", 987654.32, "2026-11-26"),
            _row("香港恆生", "^HSI", 876543.21, "2026-11-26"),
        ]}
        self.assertIsNone(_asia_stale_note(mk, "2026-11-26"))


if __name__ == "__main__":
    unittest.main()

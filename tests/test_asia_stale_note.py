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

    def test_lagged_flag_no_longer_produces_a_lag_sentence(self):
        # 2026-12-11 rule: there is no lagged retention any more. A row that
        # still carries a legacy lagged flag produces no lag sentence, and
        # with no stale rows the note falls through to the prior-report check
        # (absurd prices match no previous report, so None).
        mk = {"亞洲主要指數": [
            _row("香港恆生", "^HSI", 987654.32, "2026-11-25", lagged=True),
            _row("日經225", "^N225", 876543.21, "2026-11-26"),
        ]}
        self.assertIsNone(_asia_stale_note(mk, "2026-11-26"))

    def test_stale_rows_reported_and_lagged_flag_ignored(self):
        mk = {"亞洲主要指數": [
            _row("香港恆生", "^HSI", None, "2026-11-25", stale=True),
            _row("上海綜合", "000001.SS", 3538.95, "2026-11-25", lagged=True),
        ]}
        note = _asia_stale_note(mk, "2026-11-26")
        self.assertIn("亞洲主要指數資料日期落後 T0 2026-11-26", note)
        self.assertIn("已將舊行情排除", note)
        self.assertIn("香港恆生 2026-11-25", note)
        self.assertNotIn("落後 1 日", note)

    def test_fresh_rows_with_unmatched_values_return_none(self):
        mk = {"亞洲主要指數": [
            _row("日經225", "^N225", 987654.32, "2026-11-26"),
            _row("香港恆生", "^HSI", 876543.21, "2026-11-26"),
        ]}
        self.assertIsNone(_asia_stale_note(mk, "2026-11-26"))


if __name__ == "__main__":
    unittest.main()

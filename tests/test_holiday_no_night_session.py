"""2026-12-25 holiday edge: night attribution + institutional OI backup.

Correction (user, 2026-12-25): holiday eve DOES have a night session.
T0=2026-12-24 (Thu) 15:00 -> 12/25 05:00 runs and is attributed to the
next trading day 2026-12-28. On the holiday morning official data still
ends at 20261224 (previous session; TX after-hours vol 36,025) and the
proxy payload dated 2026-12-25 is fetch-day stamped with that same
previous-session volume, so the session is honestly missing until the
attributed day publishes it -- never relabelled nonexistent, never
filled with the previous session. Fut OI / opt day split additionally
hit Worker institutional 502s; OI OpenAPI backup + V2.3 seed stay.
"""
import unittest
from unittest.mock import Mock, patch

from src import fetch_data
from src.sources import taifex


class NightAttributionTests(unittest.TestCase):
    def test_holiday_eve_night_attributed_next_trading_day(self):
        self.assertEqual(taifex._night_query_date("2026-12-24"), "2026-12-28")

    def test_normal_weekday_and_friday_attribution(self):
        self.assertEqual(taifex._night_query_date("2026-12-23"), "2026-12-24")
        # Fri evening session exists, booked to Monday.
        self.assertEqual(taifex._night_query_date("2026-12-18"), "2026-12-21")

    def test_calendar_or_fetch_day_payload_rejected(self):
        # 12/25 = calendar close / fetch-day stamp of previous session.
        self.assertFalse(taifex._night_payload_date_ok("2026-12-25", "2026-12-28"))
        self.assertFalse(taifex._night_payload_date_ok("2026-12-24", "2026-12-28"))
        self.assertFalse(taifex._night_payload_date_ok(None, "2026-12-28"))
        self.assertTrue(taifex._night_payload_date_ok("2026-12-28", "2026-12-28"))

    def test_missing_night_cells_counted_honestly(self):
        text = ("| 開盤價 | unavailable | 點 | unavailable |\n"
                "| 外資多方 OI | unavailable | unavailable |\n")
        self.assertEqual(fetch_data.count_real_missing_cells(text), 4)

    def test_no_no_night_session_logic_remains(self):
        self.assertFalse(hasattr(taifex, "_no_night_session"))


class InvalidLabelProtectMergeTests(unittest.TestCase):
    """Published 12/24 report froze 無夜盤節次 cells through protect
    merge: fresh unavailable got refilled with the retracted label and
    missing stayed understated. Invalid labels are not values."""

    OLD = ("# DATA_REPORT_20261224\n\n- T0 交易日期：`2026-12-24`\n\n"
           "### 2．台指期近月夜盤行情\n\n"
           "| 項目 | 數值 | 單位 | 資料來源 |\n|---|---|---|---|\n"
           "| 開盤價 | 無夜盤節次 | 點 | 無夜盤節次 |\n"
           "| 收盤價 | 38,306 | 點 | TAIFEX Proxy |\n\n"
           "- 未取得欄位 (0)：無\n")
    NEW = OLD.replace("無夜盤節次", "unavailable")

    def test_old_invalid_label_not_carried_or_frozen(self):
        merged, filled = fetch_data.merge_same_t0(
            self.OLD, self.NEW, protect=True,
            prev_trading_day="2026-12-23")
        self.assertNotIn("無夜盤節次", merged)
        self.assertIn("| 開盤價 | unavailable | 點 | unavailable |", merged)
        self.assertEqual(filled, 0)

    def test_invalid_label_counts_as_missing(self):
        self.assertEqual(fetch_data.count_real_missing_cells(self.OLD), 2)

    def test_fresh_invalid_cell_replaced_old_real_value_fills(self):
        old = self.OLD.replace("| 開盤價 | 無夜盤節次 | 點 | 無夜盤節次 |",
                               "| 開盤價 | 38,190 | 點 | TAIFEX Proxy |")
        merged, _ = fetch_data.merge_same_t0(
            old, self.OLD, protect=True, prev_trading_day="2026-12-23")
        self.assertNotIn("無夜盤節次", merged)
        self.assertIn("38,190", merged)

    def test_old_bullet_with_invalid_label_not_carried(self):
        old = self.OLD + "- 夜盤註記：無夜盤節次（來源：TAIFEX Proxy）\n"
        new = self.NEW + "- 夜盤註記：unavailable（來源：unavailable）\n"
        merged, _ = fetch_data.merge_same_t0(
            old, new, protect=True, prev_trading_day="2026-12-23")
        self.assertNotIn("無夜盤節次", merged)


def _oi_rows(date="20261224"):
    return [
        {"Date": date, "ContractCode": "臺股期貨", "Item": item,
         "OpenInterest(Long)": "100", "OpenInterest(Short)": "40",
         "OpenInterest(Net)": "60"}
        for item in ("自營商", "投信", "外資及陸資")
    ] + [{"Date": date, "ContractCode": "小型臺指期貨", "Item": "外資及陸資",
          "OpenInterest(Long)": "1", "OpenInterest(Short)": "1",
          "OpenInterest(Net)": "0"}]


class OpenApiOiBackupTests(unittest.TestCase):
    def _resp(self, data):
        r = Mock()
        r.status_code = 200
        r.json.return_value = data
        return r

    @patch("src.sources.taifex.requests.get")
    def test_accepts_strict_t0_rows(self, get):
        get.return_value = self._resp(_oi_rows())
        out = taifex._openapi_futures_institutional_oi("2026-12-24")
        self.assertEqual({r["institution"] for r in out},
                         {"foreign", "investment_trust", "dealer"})
        self.assertTrue(all(r["net_oi"] == 60 for r in out))

    @patch("src.sources.taifex.requests.get")
    def test_rejects_wrong_date_latest_only(self, get):
        get.return_value = self._resp(_oi_rows("20261223"))
        self.assertEqual(
            taifex._openapi_futures_institutional_oi("2026-12-24"), [])


class SnapshotSeedOptionalTests(unittest.TestCase):
    def test_seed_fut_oi_and_opt_split(self):
        bundle = {
            "date": "2026-12-24", "trust_pos": True,
            "data": {
                "fut_oi_day": [
                    {"institution": k, "long_oi": 1, "short_oi": 2,
                     "net_oi": -1}
                    for k in ("foreign", "investment_trust", "dealer")],
                "opt_split_day": {
                    side: [{"institution": k, "long_volume": 2,
                            "long_amount": 3, "short_volume": 1,
                            "short_amount": 1, "net_volume": 1,
                            "net_amount": 2}
                           for k in ("foreign", "investment_trust", "dealer")]
                    for side in ("call", "put")},
            },
        }
        with patch.object(taifex, "snapshot_bundle", return_value=bundle):
            seed, _notes = taifex._snapshot_seed("2026-12-24")
        self.assertIn("futures-institutional-oi", seed)
        self.assertIn("options-day-call-put", seed)

    def test_prev_report_oi_net_baseline(self):
        base = taifex._prev_report_baseline("2026-12-23")
        self.assertEqual(base.get("fut_oi_net", {}).get("foreign"), -98603)


if __name__ == "__main__":
    unittest.main()

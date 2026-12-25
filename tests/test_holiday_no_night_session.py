"""2026-12-25 holiday edge: no night session + institutional OI backup.

T0=2026-12-24 (Thu), 12/25 Fri holiday -> no night session Thu evening.
Report counted 231 missing: night cells (nonexistent session) + fut OI /
opt day split (Worker institutional endpoints 502 on holiday morning,
bundle 8/8 does not contain them).
"""
import unittest
from unittest.mock import Mock, patch

from src import fetch_data
from src.sources import taifex


class NoNightSessionTests(unittest.TestCase):
    def test_holiday_eve_has_no_night_session(self):
        self.assertTrue(taifex._no_night_session("2026-12-24"))

    def test_normal_weekday_has_night_session(self):
        self.assertFalse(taifex._no_night_session("2026-12-23"))
        self.assertFalse(taifex._no_night_session("2026-12-28"))

    def test_friday_has_night_session_despite_weekend(self):
        # Fri evening session exists, booked to Monday.
        self.assertFalse(taifex._no_night_session("2026-12-18"))

    def test_no_night_label_not_counted_as_missing(self):
        text = ("| 開盤價 | 無夜盤節次 | 點 | 無夜盤節次 |\n"
                "| 外資多方 OI | unavailable | unavailable |\n")
        self.assertEqual(fetch_data.count_real_missing_cells(text), 2)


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
                    side: [{"institution": k, "net_volume": 1}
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

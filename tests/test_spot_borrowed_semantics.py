import unittest
from datetime import datetime
from zoneinfo import ZoneInfo
from unittest.mock import patch

from src.sources import spot_raw, spot


class SBLPublicationMetadataTests(unittest.TestCase):
    def test_borrowed_source_shares_are_converted_to_thousand_share_lots(self):
        self.assertEqual(spot._shares_to_lots(33203111), 33203.111)
        self.assertEqual(spot._shares_to_lots(18225070), 18225.07)
        self.assertEqual(spot._shares_to_lots(358193), 358.193)
        self.assertIsNone(spot._shares_to_lots(None))

    def test_listed_and_otc_lot_changes_sum_without_rounding(self):
        total, status = spot._complete_market_sum(
            spot._shares_to_lots(358193),
            spot._shares_to_lots(2818),
        )
        self.assertAlmostEqual(total, 361.011, places=9)
        self.assertEqual(status, "complete")

    def test_historical_data_available_after_schedule_is_not_unknown(self):
        now = datetime(2026, 11, 8, 10, 38, tzinfo=ZoneInfo("Asia/Taipei"))
        result = spot_raw._sbl_publication_metadata(
            "2026-11-06", "23:30", now=now, data_available=True
        )
        self.assertEqual(result["status"], "available_after_schedule")
        self.assertEqual(result["checked_at"], "2026-11-08T10:38:00+08:00")
        self.assertNotIn("production_time", result)

    def test_same_day_before_schedule_remains_pending(self):
        now = datetime(2026, 11, 6, 22, 0, tzinfo=ZoneInfo("Asia/Taipei"))
        result = spot_raw._sbl_publication_metadata(
            "2026-11-06", "23:30", now=now, data_available=False
        )
        self.assertEqual(result["status"], "pending")

    def test_same_day_after_schedule_with_data_is_available(self):
        now = datetime(2026, 11, 6, 23, 45, tzinfo=ZoneInfo("Asia/Taipei"))
        result = spot_raw._sbl_publication_metadata(
            "2026-11-06", "23:30", now=now, data_available=True
        )
        self.assertEqual(result["status"], "available_after_schedule")

    def test_historical_date_without_data_remains_unknown(self):
        now = datetime(2026, 11, 8, 10, 38, tzinfo=ZoneInfo("Asia/Taipei"))
        result = spot_raw._sbl_publication_metadata(
            "2026-11-06", "23:30", now=now, data_available=False
        )
        self.assertEqual(result["status"], "unknown")


class TWT93USourceTests(unittest.TestCase):
    @patch("src.sources.spot_raw._get_json")
    def test_roc_date_is_converted_to_ad_and_named_fields_are_used(self, get_json):
        get_json.return_value = {
            "stat": "OK", "date": "115/10/30",
            "fields": [
                "代號", "名稱", "前日餘額", "賣出", "買進", "現券",
                "今日餘額", "次一營業日限額", "前日餘額", "當日賣出",
                "當日還券", "當日調整", "當日餘額",
                "次一營業日可限額", "備註",
            ],
            "data": [
                ["2330", "台積電", "1", "2", "3", "0", "4", "5",
                 "100", "20", "10", "0", "110", "200", ""],
                ["", "合計", "1", "2", "3", "0", "4", "5",
                 "16691222049", "323013000", "218375860", "0",
                 "16795859189", "200", ""],
            ],
        }
        result = spot_raw.twse_twt93u_sbl("1151030")
        get_json.assert_called_once_with(
            "https://www.twse.com.tw/rwd/zh/marginTrading/TWT93U?response=json&date=20261030",
            timeout=15,
            retries=1,
        )
        self.assertEqual(result["prev_bal"], 16691222049)
        self.assertEqual(result["sale_bal"], 16795859189)
        self.assertEqual(result["sale_chg"], 104637140)
        self.assertTrue(result["date_ok"])

    @patch("src.sources.spot_raw._get_json")
    def test_field_order_does_not_change_mapping(self, get_json):
        get_json.return_value = {
            "stat": "OK", "date": "2026/10/30",
            "fields": ["名稱", "借券賣出當日餘額", "代號", "借券賣出前日餘額",
                       "當日賣出", "當日還券", "當日調整"],
            "data": [["", "16795859189", "合計", "16691222049",
                      "323013000", "218375860", "0"]],
        }
        result = spot_raw.twse_twt93u_sbl("2026-10-30")
        self.assertEqual(result["sale_bal"], 16795859189)
        self.assertEqual(result["sale_chg"], 104637140)

    @patch("src.sources.spot_raw._get_json")
    def test_missing_semantic_fields_fails_closed(self, get_json):
        get_json.return_value = {
            "stat": "OK", "date": "115/10/30", "fields": ["代號", "名稱", "融券前日餘額"],
            "data": [["2330", "台積電", "10"]],
        }
        result = spot_raw.twse_twt93u_sbl("1151030")
        self.assertIsNone(result["sale_bal"])
        self.assertFalse(result["date_ok"])

    @patch("src.sources.spot_raw._get_json")
    def test_non_ok_response_fails_closed(self, get_json):
        get_json.return_value = {"stat": "查詢日期錯誤", "fields": [], "data": []}
        result = spot_raw.twse_twt93u_sbl("1151030")
        self.assertIsNone(result["sale_bal"])
        self.assertFalse(result["date_ok"])

    @patch("src.sources.spot_raw._get_json")
    def test_twt93u_roll_forward_mismatch_fails_closed(self, get_json):
        get_json.return_value = {
            "stat": "OK", "date": "115/10/30",
            "fields": ["代號", "名稱", "前日餘額", "賣出", "買進", "現券",
                       "今日餘額", "次一營業日限額", "前日餘額", "當日賣出",
                       "當日還券", "當日調整", "當日餘額", "次一營業日可限額", "備註"],
            "data": [["2330", "台積電", "1", "2", "3", "0", "4", "5",
                      "100", "20", "10", "0", "111", "200", ""]],
        }
        result = spot_raw.twse_twt93u_sbl("1151030")
        self.assertIsNone(result["sale_bal"])
        self.assertFalse(result["date_ok"])


class TWT72USourceTests(unittest.TestCase):
    @patch("src.sources.spot_raw._get_json")
    def test_twt72u_uses_official_overall_market_total_row(self, get_json):
        get_json.return_value = {
            "stat": "OK", "date": "115/10/30",
            "fields": ["證券代號", "證券名稱", "前日借券餘額(1)股",
                       "本日異動股借券(2)", "本日異動股還券(3)",
                       "本日借券餘額股(4)=(1)+(2)-(3)",
                       "本日收盤價(5)單位：元", "借券餘額市值單位：元(6)=(4)*(5)", "市場別"],
            "data": [
                ["合計", "", "29828535000", "813411000", "604261000", "30037685000", "", "", "整體市場"],
            ],
        }
        result = spot_raw.twse_twt72u_sbl("1151030")
        get_json.assert_called_once_with(
            "https://www.twse.com.tw/rwd/zh/lending/TWT72U?response=json&date=20261030",
            timeout=15,
            retries=1,
        )
        self.assertEqual(result["prev_bal"], 29828535000)
        self.assertEqual(result["bal"], 30037685000)
        self.assertEqual(result["chg"], 209150000)
        self.assertTrue(result["date_ok"])

    @patch("src.sources.spot_raw._get_json")
    def test_twt72u_date_mismatch_fails_closed(self, get_json):
        get_json.return_value = {
            "stat": "OK", "date": "115/10/29",
            "fields": ["證券代號", "前日借券餘額(1)股", "本日借券餘額股(4)=(1)+(2)-(3)"],
            "data": [["2330", "100", "110"]],
        }
        result = spot_raw.twse_twt72u_sbl("1151030")
        self.assertIsNone(result["bal"])
        self.assertFalse(result["date_ok"])

    @patch("src.sources.spot_raw._get_json")
    def test_twt72u_subtotal_mismatch_fails_closed(self, get_json):
        get_json.return_value = {
            "stat": "OK", "date": "115/10/30",
            "fields": ["證券代號", "前日借券餘額(1)股",
                       "本日異動股借券(2)", "本日異動股還券(3)",
                       "本日借券餘額股(4)=(1)+(2)-(3)", "市場別"],
            "data": [
                ["2330", "100", "20", "10", "110", "集中市場"],
                ["6488", "200", "30", "10", "220", "櫃檯買賣中心"],
                ["合計", "100", "20", "10", "110", "集中市場"],
                ["合計", "200", "30", "10", "220", "櫃檯買賣中心"],
                ["合計", "300", "50", "20", "331", "整體市場"],
            ],
        }
        result = spot_raw.twse_twt72u_sbl("1151030")
        self.assertIsNone(result["bal"])
        self.assertFalse(result["date_ok"])


class TPEXSBLS47SourceTests(unittest.TestCase):
    @patch("src.sources.spot_raw._get_json")
    def test_tpex_s47_uses_named_borrowed_short_fields_and_exact_date(self, get_json):
        get_json.return_value = {
            "date": "115/10/30",
            "tables": [{
                "fields": ["股票代號", "股票名稱", "前日餘額", "賣出",
                           "買進", "現券", "當日餘額", "限額",
                           "前日餘額", "當日賣出", "當日還券",
                           "當日調整數額", "當日餘額",
                           "次一營業日可借券賣出限額", "備註"],
                "data": [
                    ["6488", "環球晶", "10", "1", "0", "0", "11", "1000",
                     "1000", "200", "100", "0", "1100", "5000", ""],
                    ["合計", "", "10", "1", "0", "0", "11", "1000",
                     "1000", "200", "100", "0", "1100", "5000", ""],
                ],
            }],
        }
        result = spot_raw.tpex_sbl("1151030")
        get_json.assert_called_once_with(
            "https://www.tpex.org.tw/www/zh-tw/margin/sbl?response=json&date=2026/10/30",
            timeout=spot_raw.TPEX_WWW_TIMEOUT,
            retries=spot_raw.TPEX_BACKUP_RETRIES,
        )
        self.assertEqual(result["sale_bal"], 1100)
        self.assertEqual(result["sale_chg"], 100)
        self.assertTrue(result["date_ok"])

    @patch("src.sources.spot_raw._get_json")
    def test_tpex_s47_missing_date_fails_closed(self, get_json):
        get_json.return_value = {
            "tables": [{"fields": ["證券代號", "借券賣出前日餘額", "借券賣出當日餘額"],
                        "data": [["6488", "100", "110"]]}]
        }
        result = spot_raw.tpex_sbl("1151030")
        self.assertIsNone(result["sale_bal"])
        self.assertFalse(result["date_ok"])

    @patch("src.sources.spot_raw._get_json")
    def test_tpex_s47_roll_forward_mismatch_fails_closed(self, get_json):
        get_json.return_value = {
            "date": "115/10/30",
            "tables": [{
                "fields": ["股票代號", "股票名稱", "前日餘額", "賣出", "買進",
                           "現券", "當日餘額", "限額", "前日餘額", "當日賣出",
                           "當日還券", "當日調整數額", "當日餘額",
                           "次一營業日可借券賣出限額", "備註"],
                "data": [["6488", "環球晶", "10", "1", "0", "0", "11", "1000",
                          "1000", "200", "100", "0", "1101", "5000", ""]],
            }],
        }
        result = spot_raw.tpex_sbl("1151030")
        self.assertIsNone(result["sale_bal"])
        self.assertFalse(result["date_ok"])


if __name__ == "__main__":
    unittest.main()

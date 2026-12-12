import unittest
from unittest.mock import patch

from src.sources import spot, spot_raw


class ListedBreadthMergeTests(unittest.TestCase):

    def test_official_mi_index_ms_parses_historical_stock_breadth(self):
        class Response:
            def raise_for_status(self):
                return None
            def json(self):
                return {
                    "stat": "OK",
                    "date": "1151130",
                    "fields8": ["類型", "整體市場", "股票"],
                    "data8": [
                        ["上漲(漲停)", "8,523(246)", "788(84)"],
                        ["下跌(跌停)", "1,413(140)", "235(1)"],
                        ["持平", "370", "59"],
                        ["未成交", "26,474", "5"],
                        ["無比價", "5,820", "1"],
                    ],
                }

        with patch("src.sources.twse_proxy.requests.get", return_value=Response()):
            result = __import__("src.sources.twse_proxy", fromlist=["official_listed_breadth"]).official_listed_breadth("20261130")
        self.assertTrue(result["date_ok"], result)
        self.assertEqual(result["up"], 788)
        self.assertEqual(result["limit_up"], 84)
        self.assertEqual(result["down"], 235)
        self.assertEqual(result["limit_down"], 1)
        self.assertEqual(result["flat"], 59)

    def test_official_mi_index_ms_rejects_wrong_date(self):
        class Response:
            def raise_for_status(self):
                return None
            def json(self):
                return {
                    "stat": "OK", "date": "1151127",
                    "fields8": ["類型", "整體市場", "股票"],
                    "data8": [["上漲(漲停)", "1(0)", "1(0)"]],
                }

        with patch("src.sources.twse_proxy.requests.get", return_value=Response()):
            result = __import__("src.sources.twse_proxy", fromlist=["official_listed_breadth"]).official_listed_breadth("20261130")
        self.assertFalse(result["date_ok"])
        self.assertIsNone(result["up"])

    def test_fallback_fills_only_missing_fields_when_date_matches(self):
        primary = {"up": 100, "down": None, "flat": 20, "limit_up": None, "limit_down": 3}
        fallback = {
            "up": 101, "down": 200, "flat": 21, "limit_up": 5, "limit_down": 4,
            "date_ok": True,
        }
        merged, filled = spot._merge_listed_breadth(primary, fallback)
        self.assertEqual(merged, {
            "up": 100, "down": 200, "flat": 20, "limit_up": 5, "limit_down": 3,
        })
        self.assertEqual(filled, ["down", "limit_up"])

    def test_fallback_with_wrong_date_is_never_used(self):
        primary = {"up": 100, "down": None, "flat": None, "limit_up": None, "limit_down": None}
        fallback = {
            "up": 999, "down": 999, "flat": 999, "limit_up": 999, "limit_down": 999,
            "date_ok": False,
        }
        merged, filled = spot._merge_listed_breadth(primary, fallback)
        self.assertEqual(merged["up"], 100)
        self.assertIsNone(merged["down"])
        self.assertEqual(filled, [])


class BorrowedShortParserTests(unittest.TestCase):
    def test_twt93u_accepts_adjustment_alias_used_by_balance_pair(self):
        fields = [
            "證券代號", "名稱", "前日餘額", "當日賣出", "當日還券",
            "借券賣出當日調整", "當日餘額",
        ]
        self.assertEqual(spot_raw._borrowed_short_field_pair(fields), (2, 6))
        payload = {
            "stat": "OK",
            "date": "115/11/30",
            "fields": fields,
            "data": [["合計", "合計", "1000", "200", "100", "50", "1150"]],
        }
        with patch.object(spot_raw, "_get_json", return_value=payload):
            result = spot_raw.twse_twt93u_sbl("1151130")
        self.assertTrue(result["date_ok"], result)
        self.assertEqual(result["sale_bal"], 1150)
        self.assertEqual(result["sale_chg"], 150)



    def test_twt93u_accepts_adjustment_amount_alias(self):
        fields = [
            "證券代號", "名稱", "前日餘額", "當日賣出", "當日還券",
            "借券賣出當日調整數額", "當日餘額",
        ]
        payload = {
            "stat": "OK",
            "date": "115/11/30",
            "fields": fields,
            "data": [["合計", "合計", "1000", "200", "100", "50", "1150"]],
        }
        with patch.object(spot_raw, "_get_json", return_value=payload):
            result = spot_raw.twse_twt93u_sbl("1151130")
        self.assertTrue(result["date_ok"], result)
        self.assertEqual(result["sale_bal"], 1150)
        self.assertEqual(result["sale_chg"], 150)

    def test_twt72u_uses_official_overall_market_row(self):
        fields = [
            "市場別", "證券代號", "前日借券餘額(1)股",
            "本日異動股借券(2)", "本日異動股還券(3)",
            "本日借券餘額股(4)=(1)+(2)-(3)",
        ]
        payload = {
            "stat": "OK",
            "date": "115/11/30",
            "fields": fields,
            "data": [["整體市場", "合計", "1000", "200", "100", "1100"]],
        }
        with patch.object(spot_raw, "_get_json", return_value=payload):
            result = spot_raw.twse_twt72u_sbl("1151130")
        self.assertTrue(result["date_ok"], result)
        self.assertEqual(result["bal"], 1100)
        self.assertEqual(result["chg"], 100)

    def test_twt93u_rejects_mismatched_date(self):
        payload = {
            "stat": "OK", "date": "115/11/27",
            "fields": ["證券代號"], "data": [["合計"]],
        }
        with patch.object(spot_raw, "_get_json", return_value=payload):
            result = spot_raw.twse_twt93u_sbl("1151130")
        self.assertFalse(result["date_ok"])
        self.assertIsNone(result["sale_bal"])

    def test_tpex_s47_aggregates_only_valid_complete_stock_rows(self):
        fields = [
            "股票代號", "前日餘額", "當日賣出", "當日還券",
            "借券賣出當日調整", "當日餘額",
        ]
        payload = {
            "date": "2026/11/30",
            "tables": [{
                "date": "2026/11/30",
                "fields": fields,
                "data": [
                    ["2330", "1000", "200", "100", "0", "1100"],
                    ["0050", "500", "100", "50", "0", "550"],
                ],
            }],
        }
        with patch.object(spot_raw, "_get_json", return_value=payload):
            result = spot_raw.tpex_sbl("1151130")
        self.assertTrue(result["date_ok"], result)
        self.assertEqual(result["sale_bal"], 1650)
        self.assertEqual(result["sale_chg"], 150)


    def test_raw_json_retries_once_after_transient_failure(self):
        class Response:
            def raise_for_status(self):
                return None
            def json(self):
                return {"ok": True}

        with patch("src.sources.spot_raw.requests.get", side_effect=[TimeoutError("temporary"), Response()]) as get, \
                patch("src.sources.spot_raw.time.sleep") as sleep:
            result = spot_raw._get_json("https://example.invalid/data", timeout=3, retries=1)
        self.assertEqual(result, {"ok": True})
        self.assertEqual(get.call_count, 2)
        sleep.assert_called_once_with(2)

    def test_sbl_endpoint_requests_use_bounded_timeout(self):
        with patch.object(spot_raw, "_get_json", return_value={}) as get_json:
            spot_raw.twse_twt93u_sbl("1151130")
        self.assertEqual(get_json.call_args.kwargs["timeout"], 15)


if __name__ == "__main__":
    unittest.main(verbosity=2)

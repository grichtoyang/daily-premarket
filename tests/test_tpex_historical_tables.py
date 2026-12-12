import unittest
from unittest.mock import call, patch

import requests

from src.sources import spot_raw


class _Response:
    def __init__(self, payload):
        self._payload = payload

    def raise_for_status(self):
        return None

    def json(self):
        return self._payload


_HIGHLIGHT_PAYLOAD = {
    "tables": [{
        "fields": [
            "上櫃家數", "總資本額(佰萬元)", "總市值(佰萬元)",
            "本日總成交值(佰萬元)", "本日總成交股數(張數)",
            "收市指數", "指數漲跌", "上漲家數", "漲停家數",
            "下跌家數", "跌停家數", "平盤家數", "未成交(含暫停交易)家數",
        ],
        "data": [[
            "900", "848,213", "8,153,266", "85,157", "602,178",
            "290.70", "-19.57", "99", "7", "725", "63", "39", "37",
        ]],
    }],
    "date": "20261211",
    "stat": "ok",
}

_ST41_PAYLOAD = {
    "tables": [{
        "fields": ["日期", "成交張數", "金額（仟元）", "筆數", "櫃買指數", "漲/跌"],
        "data": [["115/12/11", "602,178", "85,157,000", "600,000", 290.70, -19.57]],
    }],
    "date": "20261201",
    "stat": "ok",
}

_SBL_PAYLOAD = {
    "date": "2026/12/11",
    "tables": [{
        "date": "2026/12/11",
        "fields": [
            "股票代號", "前日餘額", "當日賣出", "當日還券",
            "借券賣出當日調整", "當日餘額",
        ],
        "data": [
            ["2330", "1000", "200", "100", "0", "1100"],
            ["0050", "500", "100", "50", "0", "550"],
        ],
    }],
}

_MARGIN_PAYLOAD = [{
    "Date": "1151211",
    "MarginPurchaseBalance": "1000", "MarginPurchase": "100", "MarginSales": "40",
    "ShortSaleBalance": "500", "ShortSale": "30", "ShortConvering": "10",
}]


class TPExHistoricalTablesTests(unittest.TestCase):
    def test_highlight_parses_real_tables_schema_by_field_names(self):
        payload = {
            "tables": [{
                "fields": [
                    "上櫃家數", "總資本額(佰萬元)", "總市值(佰萬元)",
                    "本日總成交值(佰萬元)", "本日總成交股數(張數)",
                    "收市指數", "指數漲跌", "上漲家數", "漲停家數",
                    "下跌家數", "跌停家數", "平盤家數", "未成交(含暫停交易)家數",
                ],
                "data": [[
                    "898", "846,606", "8,939,164", "170,543", "1,016,875",
                    "319.12", "-23.29", "97", "24", "746", "85", "35", "20",
                ]],
            }],
            "date": "20261116",
            "flagField": [],
            "stat": "ok",
        }
        with patch.object(spot_raw, "_get_json", return_value=payload):
            result = spot_raw.tpex_highlight("1151116")
        self.assertTrue(result["date_ok"])
        self.assertEqual(result["row"]["PriceRiseCompanyNumbers"], "97")
        self.assertEqual(result["row"]["PriceDeclineCompanyNumbers"], "746")
        self.assertEqual(result["row"]["PriceFlatCompanyNumbers"], "35")
        self.assertEqual(result["row"]["LimitUpCompanyNumbers"], "24")
        self.assertEqual(result["row"]["LimitDownCompanyNumbers"], "85")
        self.assertEqual(result["row"]["DailyTradingValue"], "170,543")

    def test_highlight_rejects_wrong_response_date(self):
        payload = {"tables": [{"fields": ["上漲家數"], "data": [["97"]]}],
                   "date": "20261117", "stat": "ok"}
        with patch.object(spot_raw, "_get_json", return_value=payload):
            result = spot_raw.tpex_highlight("1151116")
        self.assertFalse(result["date_ok"])
        self.assertIsNone(result["row"])

    def test_st41_finds_requested_date_inside_monthly_tables(self):
        payload = {
            "tables": [{
                "fields": ["日期", "成交張數", "金額（仟元）", "筆數", "櫃買指數", "漲/跌"],
                "data": [
                    ["115/11/02", "687,422", "154,820,241", "685,524", 369.24, -1.02],
                    ["115/11/16", "700,000", "160,000,000", "700,000", 319.12, -23.29],
                ],
            }],
            "date": "20261101",
            "stat": "ok",
        }
        with patch.object(spot_raw, "_get_json", return_value=payload):
            result = spot_raw.tpex_turnover_st41("1151116")
        self.assertTrue(result["date_ok"])
        self.assertEqual(result["value"], 160000000.0)

    def test_st41_does_not_substitute_first_day_for_missing_target(self):
        payload = {
            "tables": [{
                "fields": ["日期", "成交張數", "金額（仟元）", "筆數", "櫃買指數", "漲/跌"],
                "data": [["115/11/02", "687,422", "154,820,241", "685,524", 369.24, -1.02]],
            }],
            "date": "20261101",
            "stat": "ok",
        }
        with patch.object(spot_raw, "_get_json", return_value=payload):
            result = spot_raw.tpex_turnover_st41("1151116")
        self.assertFalse(result["date_ok"])
        self.assertIsNone(result["value"])


class TPExWwwRetryTests(unittest.TestCase):
    """TPEx www endpoints must ride out a brief unresponsiveness window
    (2026-12-12 morning: all three timed out, blanking every OTC field),
    but stay bounded and honest-unavailable if the outage persists."""

    def _flaky_then_ok(self, payload):
        return [
            requests.Timeout("read timed out"),
            requests.ConnectionError("connection reset"),
            _Response(payload),
        ]

    def _assert_policy(self, get, sleep):
        self.assertEqual(get.call_count, 3)
        for kwargs in (c.kwargs for c in get.call_args_list):
            self.assertEqual(kwargs["timeout"], spot_raw.TPEX_WWW_TIMEOUT)
        self.assertEqual(sleep.call_args_list, [call(2), call(5)])

    def _assert_backup_policy(self, get, sleep):
        # st41 / sbl / margin: one retry only (3-minute runtime cap).
        self.assertEqual(get.call_count, 2)
        for kwargs in (c.kwargs for c in get.call_args_list):
            self.assertEqual(kwargs["timeout"], spot_raw.TPEX_WWW_TIMEOUT)
        self.assertEqual(sleep.call_args_list, [call(2)])

    def test_highlight_retries_then_recovers(self):
        with patch("src.sources.spot_raw.requests.get",
                   side_effect=self._flaky_then_ok(_HIGHLIGHT_PAYLOAD)) as get, \
                patch("src.sources.spot_raw.time.sleep") as sleep:
            result = spot_raw.tpex_highlight("1151211")
        self.assertTrue(result["date_ok"], result)
        self.assertEqual(result["row"]["PriceRiseCompanyNumbers"], "99")
        self.assertEqual(result["row"]["DailyTradingValue"], "85,157")
        self._assert_policy(get, sleep)

    def test_st41_retries_then_recovers(self):
        # st41 is the sequential backup after highlight, so its budget is
        # reduced to one retry to protect the 3-minute total runtime cap.
        with patch("src.sources.spot_raw.requests.get",
                   side_effect=[requests.Timeout("read timed out"),
                                _Response(_ST41_PAYLOAD)]) as get, \
                patch("src.sources.spot_raw.time.sleep") as sleep:
            result = spot_raw.tpex_turnover_st41("1151211")
        self.assertTrue(result["date_ok"], result)
        self.assertEqual(result["value"], 85157000.0)
        self._assert_backup_policy(get, sleep)

    def test_sbl_retries_then_recovers(self):
        with patch("src.sources.spot_raw.requests.get",
                   side_effect=[requests.Timeout("read timed out"), _Response(_SBL_PAYLOAD)]) as get, \
                patch("src.sources.spot_raw.time.sleep") as sleep:
            result = spot_raw.tpex_sbl("1151211")
        self.assertTrue(result["date_ok"], result)
        self.assertEqual(result["sale_bal"], 1650)
        self.assertEqual(result["sale_chg"], 150)
        self._assert_backup_policy(get, sleep)

    def test_margin_retries_then_recovers(self):
        with patch("src.sources.spot_raw.requests.get",
                   side_effect=[requests.Timeout("read timed out"), _Response(_MARGIN_PAYLOAD)]) as get, \
                patch("src.sources.spot_raw.time.sleep") as sleep:
            result = spot_raw.tpex_margin("1151211")
        self.assertTrue(result["date_ok"], result)
        self.assertEqual(result["bal"], 1000)
        self._assert_backup_policy(get, sleep)

    def test_retry_budget_fits_three_minute_runtime_cap(self):
        # Sequential TPEx stages: www highlight -> OpenAPI highlight ->
        # st41 (only when OpenAPI answered with a wrong date); SBL pool
        # overlaps, then OpenAPI sbl stacks after it if S47 is missing.
        # Normal fetch is roughly a minute, so the sequential TPEx worst
        # case must stay under the remaining ~2 minutes.
        backoff = spot_raw.RETRY_BACKOFF_SECONDS
        highlight_worst = (spot_raw.TPEX_WWW_RETRIES + 1) * spot_raw.TPEX_WWW_TIMEOUT \
            + sum(backoff[:spot_raw.TPEX_WWW_RETRIES])
        backup_worst = (spot_raw.TPEX_BACKUP_RETRIES + 1) * spot_raw.TPEX_WWW_TIMEOUT \
            + sum(backoff[:spot_raw.TPEX_BACKUP_RETRIES])
        self.assertEqual(highlight_worst, 37)
        self.assertEqual(backup_worst, 22)
        # Pure-outage path: OpenAPI fetch fails, st41 is skipped.
        # www highlight + OpenAPI highlight + OpenAPI sbl.
        outage_worst = highlight_worst + 2 * backup_worst
        self.assertEqual(outage_worst, 81)
        # Date-mismatch path (historical re-run): st41 also runs.
        # www highlight + OpenAPI highlight + st41 + OpenAPI sbl.
        mismatch_worst = highlight_worst + 3 * backup_worst
        self.assertEqual(mismatch_worst, 103)
        # On top of the ~1-minute normal fetch, both paths stay under
        # the 3-minute total runtime cap.
        self.assertLess(60 + outage_worst, 180)
        self.assertLess(60 + mismatch_worst, 180)

    def test_persistent_failure_stays_unavailable_after_bounded_attempts(self):
        cases = [
            ("highlight", lambda: spot_raw.tpex_highlight("1151211"),
             {"row": None, "date_ok": False}, 3, [call(2), call(5)]),
            ("st41", lambda: spot_raw.tpex_turnover_st41("1151211"),
             {"value": None, "date_ok": False}, 2, [call(2)]),
            ("margin", lambda: spot_raw.tpex_margin("1151211"),
             {"bal": None, "chg": None, "sbal": None, "schg": None, "date_ok": False},
             2, [call(2)]),
        ]
        for name, fetch, expected, attempts, sleeps in cases:
            with self.subTest(endpoint=name), \
                    patch("src.sources.spot_raw.requests.get",
                          side_effect=requests.Timeout("read timed out")) as get, \
                    patch("src.sources.spot_raw.time.sleep") as sleep:
                result = fetch()
            self.assertEqual(result, expected)
            self.assertEqual(get.call_count, attempts)
            self.assertEqual(sleep.call_args_list, sleeps)

        with patch("src.sources.spot_raw.requests.get",
                   side_effect=requests.Timeout("read timed out")) as get, \
                patch("src.sources.spot_raw.time.sleep") as sleep:
            result = spot_raw.tpex_sbl("1151211")
        self.assertFalse(result["date_ok"])
        self.assertIsNone(result["sale_bal"])
        self.assertIsNone(result["sale_chg"])
        self.assertEqual(get.call_count, 2)
        self.assertEqual(sleep.call_args_list, [call(2)])


if __name__ == "__main__":
    unittest.main()

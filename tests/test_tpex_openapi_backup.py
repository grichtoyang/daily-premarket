"""TPEx OpenAPI backup chain tests (mock transport, no live network).

2026-12-12 morning every TPEx www endpoint timed out and blanked all OTC
fields, while TPEx OpenAPI answered with identical data. The OpenAPI
layer is latest-trading-day only, so Date==T0 is verified strictly:
wrong-date data is rejected honestly, never substituted.
"""
import unittest
from unittest.mock import patch

from src.sources import spot, spot_raw

ROC = "1151211"
T0 = "2026-12-11"

_OPENAPI_HIGHLIGHT_ROW = {
    "Date": "1151211",
    "ListedCompanyNumbers": "900",
    "DailyTradingValue": "85157",
    "PriceRiseCompanyNumbers": "99",
    "LimitUpCompanyNumbers": "7",
    "PriceDeclineCompanyNumbers": "725",
    "LimitDownCompanyNumbers": "63",
    "PriceFlatCompanyNumbers": "39",
}

_OPENAPI_SBL_ROWS = [
    {"Date": "1151211", "SecuritiesCompanyCode": "6488",
     "SecuritiesBorrowingBalancePreviousDay": "1000",
     "SecuritiesBorrowingSale": "200",
     "SecuritiesBorrowingReturn": "100",
     "SecuritiesBorrowingAdjustment": "0",
     "SecuritiesBorrowingBalanceOfTheMarketDay": "1100"},
    {"Date": "1151211", "SecuritiesCompanyCode": "0050",
     "SecuritiesBorrowingBalancePreviousDay": "500",
     "SecuritiesBorrowingSale": "100",
     "SecuritiesBorrowingReturn": "50",
     "SecuritiesBorrowingAdjustment": "0",
     "SecuritiesBorrowingBalanceOfTheMarketDay": "550"},
]


class TPExOpenAPIHighlightParserTests(unittest.TestCase):
    def test_ok_row_matches_www_shape_and_budget(self):
        with patch.object(spot_raw, "_get_json",
                          return_value=[dict(_OPENAPI_HIGHLIGHT_ROW)]) as get_json:
            result = spot_raw.tpex_highlight_openapi(ROC)
        get_json.assert_called_once_with(
            "https://www.tpex.org.tw/openapi/v1/tpex_mainborad_highlight",
            timeout=spot_raw.TPEX_WWW_TIMEOUT,
            retries=spot_raw.TPEX_BACKUP_RETRIES,
        )
        self.assertEqual(result["status"], "ok")
        self.assertTrue(result["date_ok"])
        self.assertEqual(result["row"]["Date"], "20261211")
        self.assertEqual(result["row"]["PriceRiseCompanyNumbers"], "99")
        self.assertEqual(result["row"]["PriceDeclineCompanyNumbers"], "725")
        self.assertEqual(result["row"]["DailyTradingValue"], "85157")

    def test_wrong_latest_date_is_date_mismatch_not_data(self):
        row = dict(_OPENAPI_HIGHLIGHT_ROW, Date="1151210")
        with patch.object(spot_raw, "_get_json", return_value=[row]):
            result = spot_raw.tpex_highlight_openapi(ROC)
        self.assertEqual(result["status"], "date_mismatch")
        self.assertFalse(result["date_ok"])
        self.assertIsNone(result["row"])

    def test_fetch_failure_and_bad_schema_are_failed(self):
        for payload in (None, [], {}, [None], [{"Date": "20261211"}],
                        [dict(_OPENAPI_HIGHLIGHT_ROW, PriceRiseCompanyNumbers="--")],
                        [dict(_OPENAPI_HIGHLIGHT_ROW, DailyTradingValue=None)]):
            with self.subTest(payload=repr(payload)[:60]), \
                    patch.object(spot_raw, "_get_json", return_value=payload):
                result = spot_raw.tpex_highlight_openapi(ROC)
            self.assertEqual(result["status"], "failed")
            self.assertFalse(result["date_ok"])
            self.assertIsNone(result["row"])


class TPExOpenAPISBLParserTests(unittest.TestCase):
    def test_ok_sums_identity_and_budget(self):
        with patch.object(spot_raw, "_get_json",
                          return_value=[dict(r) for r in _OPENAPI_SBL_ROWS]) as get_json:
            result = spot_raw.tpex_sbl_openapi(ROC)
        get_json.assert_called_once_with(
            "https://www.tpex.org.tw/openapi/v1/tpex_margin_sbl",
            timeout=spot_raw.TPEX_WWW_TIMEOUT,
            retries=spot_raw.TPEX_BACKUP_RETRIES,
        )
        self.assertEqual(result["status"], "ok")
        self.assertTrue(result["date_ok"])
        self.assertEqual(result["sale_bal"], 1650)
        self.assertEqual(result["sale_chg"], 150)
        self.assertEqual(result["publication"]["data_date"], "20261211")

    def test_wrong_latest_date_is_date_mismatch_not_data(self):
        rows = [dict(r, Date="1151210") for r in _OPENAPI_SBL_ROWS]
        with patch.object(spot_raw, "_get_json", return_value=rows):
            result = spot_raw.tpex_sbl_openapi(ROC)
        self.assertEqual(result["status"], "date_mismatch")
        self.assertFalse(result["date_ok"])
        self.assertIsNone(result["sale_bal"])

    def test_identity_violation_rejects_whole_aggregate(self):
        rows = [dict(r) for r in _OPENAPI_SBL_ROWS]
        rows[0]["SecuritiesBorrowingBalanceOfTheMarketDay"] = "1101"
        with patch.object(spot_raw, "_get_json", return_value=rows):
            result = spot_raw.tpex_sbl_openapi(ROC)
        self.assertEqual(result["status"], "failed")
        self.assertFalse(result["date_ok"])
        self.assertIsNone(result["sale_bal"])
        self.assertIsNone(result["sale_chg"])

    def test_fetch_failure_and_bad_schema_are_failed(self):
        for payload in (None, [], {}, [{"Date": "1151211"}],
                        [dict(_OPENAPI_SBL_ROWS[0], Date="2026/12/11")]):
            with self.subTest(payload=repr(payload)[:60]), \
                    patch.object(spot_raw, "_get_json", return_value=payload):
                result = spot_raw.tpex_sbl_openapi(ROC)
            self.assertEqual(result["status"], "failed")
            self.assertFalse(result["date_ok"])
            self.assertIsNone(result["sale_bal"])


def _highlight_ok():
    return {"row": {"Date": "20261211",
                    "PriceRiseCompanyNumbers": "99",
                    "PriceDeclineCompanyNumbers": "725",
                    "PriceFlatCompanyNumbers": "39",
                    "LimitUpCompanyNumbers": "7",
                    "LimitDownCompanyNumbers": "63",
                    "DailyTradingValue": "85,157"},
            "date_ok": True}


def _highlight_missing():
    return {"row": None, "date_ok": False}


def _openapi_highlight_ok():
    return {"row": {"Date": "20261211",
                    "PriceRiseCompanyNumbers": "99",
                    "PriceDeclineCompanyNumbers": "725",
                    "PriceFlatCompanyNumbers": "39",
                    "LimitUpCompanyNumbers": "7",
                    "LimitDownCompanyNumbers": "63",
                    "DailyTradingValue": "85157"},
            "date_ok": True, "status": "ok"}


def _sbl_ok(sale_bal=1650000, sale_chg=150000):
    return {"bal": None, "sale_bal": sale_bal, "sale_chg": sale_chg,
            "date_ok": True, "publication": {"data_date": "20261211"}}


def _sbl_missing():
    return {"bal": None, "sale_bal": None, "sale_chg": None,
            "date_ok": False, "publication": {"data_date": "20261211"}}


class TPExOpenAPIChainTests(unittest.TestCase):
    """spot.build chain wiring with every non-TPEx source mocked benign."""

    def _build(self, *, highlight, openapi_highlight, st41, sbl, openapi_sbl):
        patchers = {
            "twse_proxy_fetch": patch.object(
                spot.twse_proxy, "fetch", return_value={"payload": True}),
            "parse_taiex": patch.object(
                spot.twse_proxy, "parse_taiex",
                return_value={"close": 36814.39, "change": -2065.73, "pct": -5.31}),
            "parse_listed_breadth": patch.object(
                spot.twse_proxy, "parse_listed_breadth",
                return_value={"up": 45, "down": 1009, "flat": 24,
                              "limit_up": 4, "limit_down": 75}),
            "parse_listed_turnover": patch.object(
                spot.twse_proxy, "parse_listed_turnover",
                return_value=619680000000),
            "finmind_ohlc": patch.object(
                spot.finmind, "taiex_ohlc",
                return_value={"date": T0, "open": 37758.85, "high": 37758.85,
                              "low": 36743.82, "close": 36814.39,
                              "money_yuan": 619680000000}),
            "institutional": patch.object(
                spot.twse, "get_institutional",
                return_value={"foreign": -501.9, "trust": -97.2,
                              "dealer": -108.5, "total": -707.5,
                              "date": "20261211", "via": "proxy"}),
            "histock": patch.object(
                spot.histock, "get",
                return_value={
                    "listed": {"fin_yi": 4000.0, "fin_chg_yi": -80.0,
                               "short_bal": 150000, "short_chg": 2000},
                    "otc": {"fin_yi": 1554.8, "fin_chg_yi": -42.0,
                            "short_bal": 77630, "short_chg": 912}}),
            "margin_ratio": patch.object(
                spot, "_get_margin_ratio",
                return_value={"ratio": 150.43, "source": "test",
                              "note": "test note"}),
            "twt72u": patch.object(
                spot_raw, "twse_twt72u_sbl",
                return_value={"bal": 33628014000, "prev_bal": None,
                              "chg": None, "date_ok": True}),
            "twt93u": patch.object(
                spot_raw, "twse_twt93u_sbl",
                return_value={"sale_bal": 17623088476, "sale_chg": 45884180,
                              "prev_bal": None, "date_ok": True,
                              "publication": {"data_date": "20261211"}}),
            "highlight": patch.object(
                spot_raw, "tpex_highlight", return_value=highlight),
            "openapi_highlight": patch.object(
                spot_raw, "tpex_highlight_openapi", return_value=openapi_highlight),
            "st41": patch.object(
                spot_raw, "tpex_turnover_st41", return_value=st41),
            "sbl": patch.object(
                spot_raw, "tpex_sbl", return_value=sbl),
            "openapi_sbl": patch.object(
                spot_raw, "tpex_sbl_openapi", return_value=openapi_sbl),
        }
        mocks = {}
        for name, patcher in patchers.items():
            mocks[name] = patcher.start()
            self.addCleanup(patcher.stop)
        return spot.build(T0), mocks

    def test_www_highlight_success_skips_openapi_and_st41(self):
        result, mocks = self._build(
            highlight=_highlight_ok(),
            openapi_highlight=_openapi_highlight_ok(),
            st41={"value": 85157000.0, "date_ok": True},
            sbl=_sbl_ok(),
            openapi_sbl={**_sbl_ok(), "status": "ok"},
        )
        mocks["openapi_highlight"].assert_not_called()
        mocks["st41"].assert_not_called()
        mocks["openapi_sbl"].assert_not_called()
        self.assertEqual(result["otc_breadth"]["up"], 99.0)
        self.assertAlmostEqual(result["turnover"]["otc"], 851.57)
        self.assertEqual(result["sources"]["otc_breadth"],
                         "TPEx 歷史市場現況 highlight_result.php")
        self.assertEqual(result["sources"]["sbl_sale_bal_otc"], "TPEx S47（上櫃）")

    def test_www_failure_openapi_fills_breadth_and_turnover(self):
        result, mocks = self._build(
            highlight=_highlight_missing(),
            openapi_highlight=_openapi_highlight_ok(),
            st41={"value": 85157000.0, "date_ok": True},
            sbl=_sbl_ok(),
            openapi_sbl={**_sbl_ok(), "status": "ok"},
        )
        mocks["openapi_highlight"].assert_called_once_with(ROC)
        mocks["st41"].assert_not_called()
        self.assertEqual(result["otc_breadth"],
                         {"up": 99.0, "down": 725.0, "flat": 39.0,
                          "limit_up": 7.0, "limit_down": 63.0})
        self.assertAlmostEqual(result["turnover"]["otc"], 851.57)
        self.assertEqual(result["sources"]["otc_breadth"],
                         "TPEx OpenAPI tpex_mainborad_highlight")
        self.assertEqual(result["sources"]["otc_turnover"],
                         "TPEx OpenAPI tpex_mainborad_highlight")
        self.assertIn("漲跌家數：TPEx OpenAPI tpex_mainborad_highlight",
                      result["sources"]["otc"])
        self.assertNotIn("otc_breadth.up", result["unavailable"])
        self.assertTrue(any("OpenAPI" in n and "備援補齊" in n
                            for n in result["notes"]))

    def test_openapi_date_mismatch_rejected_and_st41_still_tried(self):
        result, mocks = self._build(
            highlight=_highlight_missing(),
            openapi_highlight={"row": None, "date_ok": False,
                               "status": "date_mismatch"},
            st41={"value": 85157000.0, "date_ok": True},
            sbl=_sbl_ok(),
            openapi_sbl={**_sbl_ok(), "status": "ok"},
        )
        mocks["st41"].assert_called_once_with(ROC)
        # Breadth stays honestly unavailable; turnover comes from st41.
        self.assertIsNone(result["otc_breadth"]["up"])
        self.assertIn("otc_breadth.up", result["unavailable"])
        self.assertAlmostEqual(result["turnover"]["otc"], 851.57)
        self.assertEqual(result["sources"]["otc_turnover"],
                         "TPEx 日成交量值 st41_result.php")
        self.assertTrue(any("最新交易日非 T0" in n for n in result["notes"]))

    def test_openapi_fetch_failure_skips_st41(self):
        result, mocks = self._build(
            highlight=_highlight_missing(),
            openapi_highlight={"row": None, "date_ok": False, "status": "failed"},
            st41={"value": 85157000.0, "date_ok": True},
            sbl=_sbl_ok(),
            openapi_sbl={**_sbl_ok(), "status": "ok"},
        )
        mocks["st41"].assert_not_called()
        self.assertIsNone(result["otc_breadth"]["up"])
        self.assertIsNone(result["turnover"]["otc"])
        self.assertIn("turnover.otc", result["unavailable"])
        self.assertTrue(any("st41 備援因 TPEx OpenAPI 連線失敗而跳過" in n
                            for n in result["notes"]))

    def test_s47_failure_openapi_sbl_fills_and_completes(self):
        result, mocks = self._build(
            highlight=_highlight_ok(),
            openapi_highlight=_openapi_highlight_ok(),
            st41={"value": None, "date_ok": False},
            sbl=_sbl_missing(),
            openapi_sbl={**_sbl_ok(sale_bal=2000269123, sale_chg=-6114417),
                         "status": "ok"},
        )
        mocks["openapi_sbl"].assert_called_once_with(ROC)
        self.assertAlmostEqual(result["sbl"]["otc_sale_bal"], 2000269.123)
        self.assertAlmostEqual(result["sbl"]["otc_sale_chg"], -6114.417)
        self.assertEqual(result["sbl"]["status"]["sale_bal"], "complete")
        self.assertEqual(result["sbl"]["status"]["sale_chg"], "complete")
        self.assertEqual(result["sources"]["sbl_sale_bal_otc"],
                         "TPEx OpenAPI tpex_margin_sbl（上櫃）")
        self.assertIn("TPEx OpenAPI tpex_margin_sbl（上櫃）",
                      result["sources"]["sbl_sale_bal"])
        self.assertNotIn("sbl.sale_bal", result["partial"])

    def test_openapi_sbl_rejection_keeps_partial(self):
        for status in ("date_mismatch", "failed"):
            with self.subTest(status=status):
                result, mocks = self._build(
                    highlight=_highlight_ok(),
                    openapi_highlight=_openapi_highlight_ok(),
                    st41={"value": None, "date_ok": False},
                    sbl=_sbl_missing(),
                    openapi_sbl={**_sbl_missing(), "status": status},
                )
                mocks["openapi_sbl"].assert_called_once_with(ROC)
                self.assertIsNone(result["sbl"]["otc_sale_bal"])
                self.assertEqual(result["sbl"]["status"]["sale_bal"], "partial")
                self.assertIn("sbl.sale_bal", result["partial"])
                self.assertEqual(result["sources"]["sbl_sale_bal_otc"], "unavailable")


if __name__ == "__main__":
    unittest.main()

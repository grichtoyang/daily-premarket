"""OpenAPI chain fallback + authoritative contract/expiry resolver.

2026-12-17: Worker chain 502 left 29 cells unavailable; TAIFEX OpenAPI
DailyMarketReportOpt served the identical TXO chain. Rollover audit:
consumers picked months from different sources and diverged on
settlement day; resolve_* is now the single decision point.
"""
import unittest

from src.sources import taifex
from src.fetch_data import merge_same_t0


def _oa_row(month="202701", strike="36000", cp="買權", oi="100", vol="10",
            date="20261216", session="一般", contract="TXO"):
    return {"Date": date, "Contract": contract, "ContractMonth(Week)": month,
            "StrikePrice": strike, "CallPut": cp, "Volume": vol,
            "OpenInterest": oi, "TradingSession": session}


def _chain_row(month, expiry, strike, kind, oi):
    return {"contract_month": month, "contract_expiry_date": expiry,
            "strike": strike, "type": kind, "open_interest": oi,
            "total_volume": 1}


def _full_chain(month="202701", expiry="20270120"):
    return [_chain_row(month, expiry, 36000, "call", 500),
            _chain_row(month, expiry, 37000, "call", 100),
            _chain_row(month, expiry, 35000, "put", 400),
            _chain_row(month, expiry, 34000, "put", 50)]


class OpenApiChainParseTests(unittest.TestCase):
    def test_parse_txo_regular_only_with_monthly_expiry(self):
        rows = [_oa_row(), _oa_row(cp="賣權", strike="35000"),
                _oa_row(session="盤後"), _oa_row(contract="CAO"),
                _oa_row(month="202612F3")]
        out = taifex._parse_openapi_txo_chain(rows, "2026-12-16")
        self.assertEqual(len(out), 3)
        self.assertEqual(out[0]["contract_expiry_date"], "20270120")
        self.assertEqual(out[0]["type"], "call")
        self.assertIsNone(out[2]["contract_expiry_date"])  # weekly: unpublished

    def test_wrong_date_rejects_whole_payload(self):
        rows = [_oa_row(), _oa_row(date="20261215")]
        self.assertEqual(taifex._parse_openapi_txo_chain(rows, "2026-12-16"), [])

    def test_malformed_row_rejects_whole_payload(self):
        self.assertEqual(
            taifex._parse_openapi_txo_chain([_oa_row(oi="-")], "2026-12-16"), [])

    def test_monthly_expiry_third_wednesday(self):
        self.assertEqual(taifex._monthly_expiry_date("202612"), "20261216")
        self.assertEqual(taifex._monthly_expiry_date("202701"), "20270120")
        self.assertIsNone(taifex._monthly_expiry_date("202612F3"))

    def test_budget_constants(self):
        # Chain failure path worst case: endpoint attempt (25s cap) +
        # OpenAPI fallback (15s) stays inside the chain segment budget.
        self.assertLessEqual(
            taifex.CHAIN_FETCH_TIMEOUT_S + taifex.OPENAPI_CHAIN_TIMEOUT_S, 45)


class ResolverSimulationTests(unittest.TestCase):
    def test_settlement_day_rolls_to_next_monthly(self):
        chain = _full_chain("202612", "20261216") + _full_chain()
        prim = {"contract_month": "202612", "expiry": "2026-12-16"}
        month, override, note = taifex.resolve_options_primary(
            chain, prim, "2026-12-16")
        self.assertEqual(month, "202701")
        self.assertEqual(override["call_wall"]["strike"], 36000)
        self.assertIn("已於", note)

    def test_day_after_settlement_keeps_future_primary(self):
        prim = {"contract_month": "202701", "expiry": "2027-01-20"}
        month, override, note = taifex.resolve_options_primary(
            _full_chain(), prim, "2026-12-17")
        self.assertEqual((month, override, note), ("202701", None, None))

    def test_missing_primary_derived_from_chain(self):
        month, override, note = taifex.resolve_options_primary(
            _full_chain(), {}, "2026-12-16")
        self.assertEqual(month, "202701")
        self.assertEqual(override["put_wall"]["strike"], 35000)
        self.assertIn("推導", note)

    def test_settled_with_no_future_expiry_honest_unavailable(self):
        chain = _full_chain("202612", "20261216")
        prim = {"contract_month": "202612", "expiry": "2026-12-16"}
        month, override, note = taifex.resolve_options_primary(
            chain, prim, "2026-12-16")
        self.assertIsNone(month)
        self.assertEqual(override, {})
        self.assertIn("unavailable", note)

    def test_weekly_only_chain_no_monthly_unavailable(self):
        chain = [_chain_row("202612F3", None, 36000, "call", 10),
                 _chain_row("202612F3", None, 35000, "put", 10)]
        month, override, _ = taifex.resolve_options_primary(chain, {}, "2026-12-16")
        self.assertIsNone(month)
        self.assertEqual(override, {})

    def test_futures_near_month_by_day_volume_rolls_settlement_day(self):
        prices = [{"contract_month": "202612", "regular_volume": 33584},
                  {"contract_month": "202701", "regular_volume": 70504}]
        self.assertEqual(
            taifex.resolve_futures_near_month(prices)["contract_month"], "202701")
        self.assertEqual(taifex.resolve_futures_near_month([]), {})


class ProtectMergeSettledWallsTests(unittest.TestCase):
    def test_settled_walls_not_carried_forward(self):
        old = ("### 11．Call Wall\n\n| 項目 | 數值 | 資料來源 |\n|---|---|---|\n"
               "| Call Wall 價位 | 36,600 | TAIFEX |\n"
               "| 對應到期月份 | 202612 | TAIFEX |\n")
        new = ("### 11．Call Wall\n\n| 項目 | 數值 | 資料來源 |\n|---|---|---|\n"
               "| Call Wall 價位 | unavailable | unavailable |\n"
               "| 對應到期月份 | unavailable | unavailable |\n"
               "- 註記：Call/Put Wall 與 Max Pain unavailable（主到期已結算）\n")
        merged, _ = merge_same_t0(old, new)
        self.assertNotIn("36,600", merged)
        self.assertNotIn("202612", merged)


if __name__ == "__main__":
    unittest.main()

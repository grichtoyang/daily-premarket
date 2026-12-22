"""開盤情境速查表 + 資料新鮮度總燈 (user-approved 2026-12-16).

Zones derive deterministically from the existing trade plan (no new
direction logic); freshness aggregates real source state with honest
red/yellow/green tiers.
"""
import unittest

from scripts.v9_pro_builder import (
    build_data_freshness, build_trade_plan, parse_data_report)


class _Analyzer:
    def __init__(self, bias, active=17, missing=None):
        self.bias_score = bias
        self.factor_details = [
            {"name": "現貨趨勢", "status": "active", "contribution": -5.0}]
        self.signals = {"vix": None}
        self.factor_quality = {"active_count": active, "total_factors": 17,
                               "missing_factors": missing or []}


def _parsed_20261215_like():
    # Night close 35,788; nearest resistance 35,981 (prev low/close
    # merged), stop level 36,600 (Call/Gamma Wall), support 35,771.
    return {
        "spot": {"close": 36102.06, "open": 36560.97, "high": 36694.53,
                 "low": 35980.87},
        "tx": {"day": {"o": 36731.0, "h": 36786.0, "l": 35966.0,
                       "c": 35967.0, "basis": -135.06, "prem": -0.37},
               "night": {"o": 36034.0, "h": 36448.0, "l": 35730.0,
                         "c": 35788.0}},
        "options": {"putWall": 28000.0, "callWall": 36600.0,
                    "gammaWall": 36600.0, "flip": 35770.81,
                    "pcr": 0.64},
        "inst": {"foreign": -89.8},
        "margin": {"ratio": 146.66, "ratio_is_t0": True},
        "meta": {"data_quality_warnings": []},
        "source_flags": {"stockq": True, "tpex_openapi": False,
                         "top10_prev_report": True,
                         "treasury_yieldxml": False,
                         "real_missing_count": 0},
    }


class OpeningZoneTests(unittest.TestCase):
    def test_strong_short_zones_20261215_shape(self):
        plan = build_trade_plan(_parsed_20261215_like(), _Analyzer(29))
        zones = plan["opening_zones"]
        self.assertEqual([z["zone"] for z in zones], [
            "開盤即越主停損區", "開在壓力上方", "開在錨點上方、壓力下方",
            "開在錨點下方、支撐上方", "跳空跌破支撐（主目標）"])
        self.assertIn("36,600", zones[0]["range_text"])
        self.assertIn("失效", zones[0]["action"])
        self.assertIn("順勢情境不執行", zones[2]["action"])
        self.assertIn("順勢情境條件成立", zones[3]["action"])
        self.assertIn("不追空", zones[4]["action"])
        # Partition: descending, contiguous breakpoints.
        lows = [z["low"] for z in zones if z["low"] is not None]
        self.assertEqual(lows, sorted(lows, reverse=True))

    def test_weak_short_has_no_trend_row_wording(self):
        plan = build_trade_plan(_parsed_20261215_like(), _Analyzer(36))
        text = " ".join(z["action"] for z in plan["opening_zones"])
        self.assertNotIn("順勢情境條件成立", text)
        self.assertIn("不追空", text)

    def test_long_zones_mirror(self):
        parsed = _parsed_20261215_like()
        parsed["tx"]["night"]["c"] = 36000.0
        plan = build_trade_plan(parsed, _Analyzer(60))
        zones = plan["opening_zones"]
        self.assertTrue(zones)
        text = " ".join(z["zone"] + z["action"] for z in zones)
        self.assertIn("做多", text)
        lows = [z["low"] for z in zones if z["low"] is not None]
        self.assertEqual(lows, sorted(lows, reverse=True))

    def test_neutral_wait_zones(self):
        plan = build_trade_plan(_parsed_20261215_like(), _Analyzer(45))
        zones = plan["opening_zones"]
        text = " ".join(z["action"] for z in zones)
        self.assertIn("中性等待", text)
        self.assertIn("突破情境", text)
        self.assertIn("跌破情境", text)

    def test_missing_anchor_no_zones(self):
        parsed = _parsed_20261215_like()
        parsed["spot"] = {"close": None, "open": None, "high": None,
                          "low": None}
        parsed["tx"] = {"day": {}, "night": {}}
        plan = build_trade_plan(parsed, _Analyzer(29))
        self.assertEqual(plan["opening_zones"], [])


class FreshnessTests(unittest.TestCase):
    def _fresh(self, parsed=None, tech=None, analyzer=None, vp=None,
               mtf=None, plan=None):
        parsed = parsed or _parsed_20261215_like()
        tech = tech or {"source": "yahoo", "latest_date": "2026-12-15"}
        analyzer = analyzer or _Analyzer(29)
        vp = {"status": "ok", "date": "2026-12-15",
              "contract_month": "202612"} if vp is None else vp
        mtf = {"status": "ok", "date": "2026-12-15"} if mtf is None else mtf
        plan = plan or {"anchor": 35788.0, "anchor_label": "夜盤收"}
        return build_data_freshness(parsed, tech, analyzer, vp, mtf, plan)

    def test_yellow_when_backups_fired(self):
        f = self._fresh()
        self.assertEqual(f["level"], "yellow")
        # Zero real missing + backup must not read as partial missing.
        self.assertEqual(f["label"], "零缺失（部分資料使用備援來源）")
        self.assertNotIn("部分缺失", f["label"])
        self.assertIn("StockQ", f["summary"])
        self.assertIn("前日報告", f["summary"])

    def test_green_all_primary(self):
        parsed = _parsed_20261215_like()
        parsed["source_flags"] = {"stockq": False, "tpex_openapi": False,
                                  "top10_prev_report": False,
                                  "treasury_yieldxml": False,
                                  "real_missing_count": 0}
        f = self._fresh(parsed=parsed)
        self.assertEqual(f["level"], "green")
        self.assertEqual(f["label"], "全部最新")

    def test_red_important_missing(self):
        f = self._fresh(plan={"anchor": None, "anchor_label": None})
        self.assertEqual(f["level"], "red")
        parsed = _parsed_20261215_like()
        parsed["options"]["pcr"] = None
        self.assertEqual(self._fresh(parsed=parsed)["level"], "red")
        self.assertEqual(
            self._fresh(analyzer=_Analyzer(29, active=12))["level"], "red")

    def test_yellow_profile_unavailable_and_finmind(self):
        parsed = _parsed_20261215_like()
        parsed["source_flags"] = {"real_missing_count": 3}
        f = self._fresh(parsed=parsed,
                        tech={"source": "finmind",
                              "latest_date": "2026-12-15"},
                        vp={"status": "unavailable"},
                        mtf={"status": "unavailable"})
        self.assertEqual(f["level"], "yellow")
        self.assertEqual(f["label"],
                         "缺失 3 格（部分資料使用備援來源）")
        self.assertIn("FinMind", f["summary"])
        self.assertIn("3 格", f["summary"])

    def test_missing_cells_label_without_backup(self):
        parsed = _parsed_20261215_like()
        parsed["source_flags"] = {"real_missing_count": 3}
        f = self._fresh(parsed=parsed)
        self.assertEqual(f["level"], "yellow")
        self.assertEqual(f["label"], "缺失 3 格")

    def test_evidence_missing_zero_report_label(self):
        parsed = _parsed_20261215_like()
        parsed["source_flags"] = {"real_missing_count": 0}
        f = self._fresh(parsed=parsed, vp={"status": "unavailable"})
        self.assertEqual(f["level"], "yellow")
        self.assertEqual(f["label"], "部分證據缺席（報告零缺失）")

    def test_red_missing_cells_label_names_important_and_backup(self):
        parsed = _parsed_20261215_like()
        parsed["source_flags"]["real_missing_count"] = 2
        f = self._fresh(parsed=parsed,
                        plan={"anchor": None, "anchor_label": None})
        self.assertEqual(f["level"], "red")
        self.assertEqual(
            f["label"], "缺失 2 格（含重要缺失，部分資料使用備援來源）")

    def test_report_source_flags_real_20261215(self):
        parsed = parse_data_report("data_reports/DATA_REPORT_20261215.md")
        flags = parsed["source_flags"]
        self.assertTrue(flags["stockq"])
        self.assertTrue(flags["top10_prev_report"])
        self.assertFalse(flags["tpex_openapi"])
        self.assertEqual(flags["real_missing_count"], 0)


class TemplateWiringTests(unittest.TestCase):
    def test_template_has_freshness_and_zones(self):
        html = open("templates/v9-pro-react-template.html",
                    encoding="utf-8").read()
        self.assertIn("function v9FreshnessLight", html)
        self.assertIn("資料新鮮度", html)
        self.assertIn("開盤情境速查", html)
        self.assertIn("opening_zones", html)
        # Freshness light renders above the plan card on overview.
        self.assertLess(html.index("p(v9FreshnessLight,{data:e})"),
                        html.index("p(v9TradePlanCard,{data:e})"))


if __name__ == "__main__":
    unittest.main()

"""Trade-plan card rule engine (approved design 2026-12-14).

Direction by Bias bucket with calibration confidence, key-level ladder
anchored at TX night close (±3% band), scenarios with stop/target/RR,
risk notes. All narrative generated from the day's numbers; missing
inputs degrade gracefully, never fabricated.
"""
import unittest

from scripts.v9_pro_builder import build_trade_plan


class _Analyzer:
    def __init__(self, bias, details=None, vix=None):
        self.bias_score = bias
        self.factor_details = details or [
            {"name": "現貨趨勢", "status": "active", "contribution": -5.05},
            {"name": "美股費半", "status": "active", "contribution": 3.20},
        ]
        self.signals = {"vix": vix}


def _parsed_20261211():
    return {
        "spot": {"close": 36814.39, "open": 37758.85, "high": 37758.85, "low": 36743.82},
        "tx": {
            "day": {"o": 37500.0, "h": 37584.0, "l": 36480.0, "c": 36554.0,
                    "basis": -260.39, "prem": -0.71},
            "night": {"o": 36659.0, "h": 37499.0, "l": 36180.0, "c": 37301.0},
        },
        "options": {"putWall": 36900.0, "callWall": 42000.0,
                    "gammaWall": 36600.0, "flip": 35190.46},
    }


class TradePlanBucketTests(unittest.TestCase):
    def test_bucket_boundaries(self):
        cases = [(29, "strong_short", "強空"), (30, "weak_short", "弱空"),
                 (39, "weak_short", "弱空"), (40, "neutral", "中性等待"),
                 (49, "neutral", "中性等待"), (50, "long", "偏多"),
                 (80, "long", "偏多")]
        for bias, code, label in cases:
            plan = build_trade_plan(_parsed_20261211(), _Analyzer(bias))
            self.assertEqual(plan["direction"], code, bias)
            self.assertEqual(plan["direction_label"], label, bias)
            self.assertIn("歷史樣本有限", plan["confidence_text"], bias)

    def test_confidence_carries_calibration_numbers(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(36))
        self.assertIn("-0.24%", plan["confidence_text"])
        self.assertIn("n=14", plan["confidence_text"])
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(20))
        self.assertIn("-2.20%", plan["confidence_text"])


class TradePlanLadderTests(unittest.TestCase):
    def test_20261211_ladder_matches_design_example(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(36))
        self.assertEqual(plan["anchor"], 37301.0)
        self.assertEqual(plan["anchor_label"], "夜盤收")
        # Phase 1: plan levels are structural entries of the single
        # level_ladder; coincident reference levels merge into source
        # labels (day high/low, Max Pain absent in this fixture).
        got = [(l["label"], l["price"], l["dist_pts"]) for l in plan["levels"]]
        self.assertEqual(got, [
            ("前日高", 37758.85, 458),
            ("夜盤高＋日盤高", 37499.0, 198),
            ("Put Wall＋前日收＋整數關卡", 36900.0, -401),
            ("Gamma Wall＋前日低＋日盤低", 36600.0, -701),
            ("夜盤低", 36180.0, -1121),
        ])

    def test_far_walls_and_flip_excluded_by_band(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(36))
        labels = [l["label"] for l in plan["levels"]]
        self.assertFalse(any("Call Wall" in l for l in labels))   # +12.6%
        self.assertFalse(any("Gamma Flip" in l for l in labels))  # -5.7%
        far = [l["label"] for l in plan["far_levels"]]
        self.assertIn("Call Wall", far)
        self.assertIn("Gamma Flip", far)

    def test_missing_walls_flip_degrade_gracefully(self):
        parsed = _parsed_20261211()
        parsed["options"] = {"putWall": None, "callWall": None,
                             "gammaWall": None, "flip": None}
        plan = build_trade_plan(parsed, _Analyzer(36))
        labels = [l["label"] for l in plan["levels"]]
        self.assertTrue(any("夜盤高" in l for l in labels))
        self.assertFalse(any("Put Wall" in l for l in labels))
        # Breakdown scenario needs a support level; night low still serves.
        types = [s["type"] for s in plan["scenarios"]]
        self.assertIn("main", types)


class TradePlanScenarioTests(unittest.TestCase):
    def test_weak_short_scenarios_and_rr_flag(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(36))
        by_type = {s["type"]: s for s in plan["scenarios"]}
        main = by_type["main"]
        self.assertEqual(main["direction"], "做空")
        self.assertEqual(main["entry"], 37499.0)
        self.assertEqual(main["stop"], 37758.85)
        self.assertEqual(main["target"], 36900.0)
        self.assertGreater(main["rr"], 1)
        self.assertIsNone(main["rr_flag"])
        breakdown = by_type["breakdown"]
        self.assertEqual(breakdown["entry"], 36900.0)
        self.assertEqual(breakdown["target"], 36600.0)
        self.assertLess(breakdown["rr"], 1)
        self.assertIn("不划算", breakdown["rr_flag"])
        self.assertIn("失效", by_type["invalidation"]["trigger"])

    def test_neutral_waits_with_triggers(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(45))
        wait = plan["scenarios"][0]
        self.assertEqual(wait["type"], "wait")
        self.assertIn("今日無明確機會", wait["trigger"])
        self.assertIn("37,499", wait["trigger"])
        self.assertIn("36,900", wait["trigger"])

    def test_long_mirror_scenarios(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(60))
        by_type = {s["type"]: s for s in plan["scenarios"]}
        self.assertEqual(by_type["main"]["direction"], "做多")
        self.assertEqual(by_type["main"]["entry"], 36900.0)
        self.assertEqual(by_type["main"]["target"], 37499.0)
        self.assertIn("breakout", by_type)
        self.assertIn("invalidation", by_type)

    def test_no_levels_waits_without_fabrication(self):
        parsed = {"spot": {"close": None, "high": None, "low": None},
                  "tx": {"day": {}, "night": {"c": 37000.0}},
                  "options": {}}
        plan = build_trade_plan(parsed, _Analyzer(36))
        self.assertEqual(plan["levels"], [])
        self.assertEqual(plan["scenarios"][0]["type"], "wait")
        self.assertIsNone(plan["scenarios"][0]["entry"])

    def test_no_anchor_waits(self):
        parsed = {"spot": {}, "tx": {"day": {}, "night": {}}, "options": {}}
        plan = build_trade_plan(parsed, _Analyzer(36))
        self.assertIsNone(plan["anchor"])
        self.assertEqual(plan["scenarios"][0]["type"], "wait")


class TradePlanRiskTests(unittest.TestCase):
    def test_risks_from_numbers(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(36, vix=23.25))
        joined = "；".join(plan["risks"])
        self.assertIn("夜盤振幅 3.5%", joined)
        self.assertIn("停損距離需放大", joined)
        self.assertIn("基差 -0.71%", joined)
        self.assertNotIn("VIX", joined)

    def test_vix_high_flagged(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(36, vix=31.5))
        self.assertTrue(any("VIX 31.50" in r for r in plan["risks"]))

    def test_basis_text_follows_contributions(self):
        details = [{"name": "外資現貨", "status": "active", "contribution": 4.0},
                   {"name": "PCR", "status": "active", "contribution": -1.0},
                   {"name": "MACD", "status": "disabled", "contribution": -9.0}]
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(60, details))
        self.assertIn("最大正貢獻 外資現貨 +4.00", plan["basis_text"])
        self.assertIn("最大負貢獻 PCR -1.00", plan["basis_text"])
        self.assertNotIn("MACD", plan["basis_text"])


if __name__ == "__main__":
    unittest.main()


class TradePlanPlainLanguageTests(unittest.TestCase):
    """白話 plan card (user 2026-12-16): plain arithmetic + breakeven."""

    def test_rr_above_one_plain_arithmetic(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(36))
        main = {s["type"]: s for s in plan["scenarios"]}["main"]
        # entry 37,499 stop 37,758.85 target 36,900
        self.assertEqual(main["risk_pts"], 260)
        self.assertEqual(main["reward_pts"], 599)
        # breakeven = risk/(risk+reward) = 259.85/858.85 ~= 30%
        self.assertEqual(main["breakeven_win_rate"], 30)
        self.assertIn("冒 260 點賺 599 點", main["plain_text"])
        self.assertIn("勝率要約 30% 以上才不虧", main["plain_text"])
        self.assertNotIn("不划算", main["plain_text"])

    def test_rr_below_one_plain_arithmetic_and_breakeven(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(36))
        bd = {s["type"]: s for s in plan["scenarios"]}["breakdown"]
        # entry 36,900 stop 37,301 (anchor) target 36,600
        self.assertEqual(bd["risk_pts"], 401)
        self.assertEqual(bd["reward_pts"], 300)
        self.assertEqual(bd["breakeven_win_rate"], 57)  # 401/701
        self.assertIn("冒 401 點賺 300 點", bd["plain_text"])
        self.assertIn("不划算，等更好的位置", bd["plain_text"])

    def test_long_plain_mirrored(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(60))
        main = {s["type"]: s for s in plan["scenarios"]}["main"]
        self.assertIn("做多", main["plain_text"])
        self.assertEqual(main["risk_pts"], 300)
        self.assertEqual(main["reward_pts"], 599)
        self.assertEqual(main["breakeven_win_rate"], 33)  # 300/899

    def test_wait_and_invalidation_plain(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(45))
        wait = plan["scenarios"][0]
        self.assertIn("先不進場", wait["plain_text"])
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(36))
        inv = {s["type"]: s for s in plan["scenarios"]}["invalidation"]
        self.assertIn("方向判斷錯了", inv["plain_text"])

    def test_direction_plain_and_confidence_plain(self):
        for bias, needle in [(29, "偏空而且力道強"), (36, "稍微偏空"),
                             (45, "看不出方向"), (60, "偏多")]:
            plan = build_trade_plan(_parsed_20261211(), _Analyzer(bias))
            self.assertIn(needle, plan["direction_plain"], bias)
            self.assertIn("歷史上 Bias", plan["confidence_text"], bias)
            self.assertIn("歷史樣本有限", plan["confidence_text"], bias)

    def test_no_duplicate_night_label_in_texts(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(36))
        self.assertNotIn("夜盤劇本考量", plan["night_scenario"]["text"])
        for s in plan["scenarios"]:
            self.assertEqual(s["plain_text"].count("白話："), 1)


class TradePlanTrendScenarioTests(unittest.TestCase):
    """順勢情境 (user 2026-12-16): additional scenario on strong days.

    Replay variant B: enter at day open only if open has not reclaimed
    the anchor; stop nearest resistance/support; target breakdown/
    breakout target. Existing main/breakdown/breakout unchanged.
    """

    def test_strong_short_trend_scenario(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(29))
        types = [s["type"] for s in plan["scenarios"]]
        self.assertEqual(types, ["main", "trend", "breakdown",
                                 "invalidation"])
        trend = plan["scenarios"][1]
        self.assertEqual(trend["title"], "順勢情境")
        self.assertEqual(trend["direction"], "做空")
        self.assertEqual(trend["condition"], "open_lte_anchor")
        self.assertTrue(trend["entry_is_reference"])
        self.assertEqual(trend["entry"], 37301.0)   # anchor reference
        self.assertEqual(trend["stop"], 37499.0)    # nearest resistance
        self.assertEqual(trend["target"], 36600.0)  # breakdown target
        self.assertEqual(trend["risk_pts"], 198)
        self.assertEqual(trend["reward_pts"], 701)
        self.assertEqual(trend["breakeven_win_rate"], 22)
        self.assertIn("開盤站不上錨點 37,301", trend["trigger"])
        self.assertIn("不等反彈", trend["plain_text"])
        self.assertIn("兩者擇一，不要同時加碼", trend["plain_text"])
        self.assertIn("未證實，先當備案劇本", trend["plain_text"])
        self.assertIn("不要追空在地板", trend["plain_text"])
        # Existing scenarios unchanged by the addition.
        main = plan["scenarios"][0]
        self.assertEqual((main["entry"], main["stop"], main["target"]),
                         (37499.0, 37758.85, 36900.0))

    def test_long_trend_mirror(self):
        plan = build_trade_plan(_parsed_20261211(), _Analyzer(60))
        types = [s["type"] for s in plan["scenarios"]]
        self.assertEqual(types, ["main", "trend", "breakout",
                                 "invalidation"])
        trend = plan["scenarios"][1]
        self.assertEqual(trend["direction"], "做多")
        self.assertEqual(trend["condition"], "open_gte_anchor")
        self.assertEqual(trend["entry"], 37301.0)
        self.assertEqual(trend["stop"], 36900.0)     # nearest support
        self.assertEqual(trend["target"], 37758.85)  # breakout target
        self.assertIn("不等回檔", trend["plain_text"])
        self.assertIn("不要追高", trend["plain_text"])

    def test_weak_and_neutral_have_no_trend(self):
        for bias in (30, 36, 39, 40, 45, 49):
            plan = build_trade_plan(_parsed_20261211(), _Analyzer(bias))
            self.assertNotIn("trend",
                             [s["type"] for s in plan["scenarios"]], bias)

    def test_trend_missing_levels_honest(self):
        parsed = {"spot": {"close": None, "high": None, "low": None},
                  "tx": {"day": {}, "night": {"c": 37000.0}},
                  "options": {}}
        plan = build_trade_plan(parsed, _Analyzer(29))
        trend = {s["type"]: s for s in plan["scenarios"]}["trend"]
        self.assertIsNone(trend["stop"])
        self.assertIsNone(trend["target"])
        self.assertIsNone(trend["rr"])
        self.assertIn("缺停損、目標價位", trend["plain_text"])
        self.assertIn("不硬做", trend["plain_text"])

    def test_trend_rr_below_one_flagged(self):
        # 20261215 shape: anchor close to support, resistance far.
        parsed = {
            "spot": {"close": 35900.0, "open": 36100.0,
                     "high": 36200.0, "low": 35980.87},
            "tx": {"day": {"o": 36100.0, "h": 36200.0, "l": 35900.0,
                           "c": 35950.0},
                   "night": {"o": 36034.0, "h": 36448.0, "l": 35730.0,
                             "c": 35788.0}},
            "options": {"putWall": None, "callWall": 36600.0,
                        "gammaWall": None, "flip": 35770.81},
        }
        plan = build_trade_plan(parsed, _Analyzer(29))
        trend = {s["type"]: s for s in plan["scenarios"]}["trend"]
        self.assertEqual(trend["entry"], 35788.0)
        self.assertLess(trend["rr"], 1)
        self.assertIn("不划算", trend["rr_flag"])
        self.assertIn("不划算", trend["plain_text"])

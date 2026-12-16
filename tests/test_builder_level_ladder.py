"""Single key-level ladder (audit integration Phase 1, design 6.1).

One ladder anchored at TX night close merging walls/flip/Max Pain,
night/day/prev-day OHLC, pivot and MAs; coincident levels merge keeping
all sources and accumulating strength; ±3% main band, far levels kept
in far_levels; missing inputs degrade gracefully.
"""
import unittest

from scripts.v9_pro_builder import build_level_ladder, build_trade_plan
from tests.test_builder_trade_plan import _Analyzer, _parsed_20261211


def _parsed_full():
    parsed = _parsed_20261211()
    parsed["options"].update({
        "maxPain": 37400.0,
        "grossGex1pct": 100.0,
        "callOiDist": [["C1", "42,000", "5,694", "5.09%", "TAIFEX Proxy"]],
        "putOiDist": [["P1", "36,900", "4,574", "9.11%", "TAIFEX Proxy"],
                      ["P9", "36,600", "1,639", "3.26%", "TAIFEX Proxy"]],
        "gexLevels": [{"strike": 36600.0, "gross_gex_1pct": 10.56},
                      {"strike": 36900.0, "gross_gex_1pct": 0.40}],
    })
    return parsed


class LevelLadder20261211Tests(unittest.TestCase):
    def test_anchor_gap_and_main_ladder(self):
        ladder = build_level_ladder(_parsed_full())
        self.assertEqual(ladder["anchor"], 37301.0)
        self.assertEqual(ladder["anchor_label"], "夜盤收")
        self.assertEqual(ladder["gap_pts"], 487)
        self.assertEqual(ladder["gap_pct"], 1.32)
        got = [(l["label"], l["price"], l["side"]) for l in ladder["levels"]]
        self.assertEqual(got, [
            ("整數關卡", 38000.0, "resistance"),
            ("前日高", 37758.85, "resistance"),
            ("夜盤高＋日盤高＋Max Pain", 37499.0, "resistance"),
            ("P 樞紐", 37105.69, "support"),
            ("Put Wall＋前日收＋整數關卡", 36900.0, "support"),
            ("Gamma Wall＋前日低＋日盤低", 36600.0, "support"),
            ("夜盤低", 36180.0, "support"),
        ])

    def test_far_levels_kept_not_dropped(self):
        ladder = build_level_ladder(_parsed_full())
        far = {l["label"]: l for l in ladder["far_levels"]}
        self.assertEqual(set(far), {"Call Wall", "Gamma Flip"})
        self.assertEqual(far["Call Wall"]["dist_pct"], 12.6)
        self.assertFalse(far["Call Wall"]["plan_trigger"])

    def test_strength_from_oi_gex_and_merges(self):
        ladder = build_level_ladder(_parsed_full())
        by_label = {l["label"]: l for l in ladder["levels"]}
        put = by_label["Put Wall＋前日收＋整數關卡"]
        self.assertEqual(put["strength"], "強")          # OI share 9.11%
        self.assertIn("OI佔比9.1%", put["strength_note"])
        gamma = by_label["Gamma Wall＋前日低＋日盤低"]
        self.assertEqual(gamma["strength"], "強")        # GEX share 10.56%
        self.assertIn("GEX佔比10.6%", gamma["strength_note"])
        night_high = by_label["夜盤高＋日盤高＋Max Pain"]
        self.assertEqual(night_high["strength"], "強")   # 3 sources merge
        self.assertEqual(by_label["前日高"]["strength"], "弱")
        call = ladder["far_levels"][0]
        self.assertEqual(call["strength"], "中")         # OI share 5.09%

    def test_sources_keep_own_prices(self):
        ladder = build_level_ladder(_parsed_full())
        put = [l for l in ladder["levels"] if l["price"] == 36900.0][0]
        src = {s["kind"]: s["price"] for s in put["sources"]}
        self.assertEqual(src["put_wall"], 36900.0)
        self.assertEqual(src["prev_close"], 36814.39)

    def test_reference_levels_do_not_trigger_plan(self):
        ladder = build_level_ladder(_parsed_full())
        pivot = [l for l in ladder["levels"] if l["label"] == "P 樞紐"][0]
        self.assertFalse(pivot["plan_trigger"])
        plan = build_trade_plan(_parsed_full(), _Analyzer(36), ladder)
        self.assertEqual(plan["direction_label"], "弱空")
        main = {s["type"]: s for s in plan["scenarios"]}["main"]
        self.assertEqual(main["entry"], 37499.0)
        self.assertEqual(main["stop"], 37758.85)
        self.assertEqual(main["target"], 36900.0)
        self.assertNotIn(37105.69, [l["price"] for l in plan["levels"]])


class LevelLadderDegradationTests(unittest.TestCase):
    def test_missing_fields_degrade(self):
        parsed = {"spot": {}, "tx": {"day": {}, "night": {"c": 37000.0}},
                  "options": {}}
        ladder = build_level_ladder(parsed)
        # Only anchor-derived round numbers survive with no other data.
        self.assertEqual([l["label"] for l in ladder["levels"]],
                         ["整數關卡", "整數關卡"])
        self.assertEqual(ladder["far_levels"], [])
        self.assertIsNone(ladder["gap_pts"])

    def test_anchor_fallback_labelled(self):
        parsed = _parsed_20261211()
        parsed["tx"]["night"] = {}
        ladder = build_level_ladder(parsed)
        self.assertEqual(ladder["anchor"], 36554.0)
        self.assertEqual(ladder["anchor_label"], "日盤收")
        self.assertIsNone(ladder["gap_pts"])  # gap only vs night close

    def test_no_anchor_empty_ladder(self):
        ladder = build_level_ladder({"spot": {}, "tx": {}, "options": {}})
        self.assertIsNone(ladder["anchor"])
        self.assertEqual(ladder["levels"], [])

    def test_ma_and_atr_from_tech(self):
        closes = [37000.0 + i * 10 for i in range(30)]
        tech = {"closes": closes,
                "highs": [c + 100 for c in closes],
                "lows": [c - 100 for c in closes]}
        ladder = build_level_ladder(_parsed_full(), tech)
        labels = [l["label"] for l in ladder["levels"] + ladder["far_levels"]]
        self.assertTrue(any("5MA" in l for l in labels))
        self.assertTrue(any("20MA" in l for l in labels))
        self.assertIsNotNone(ladder["atr14"])


if __name__ == "__main__":
    unittest.main()

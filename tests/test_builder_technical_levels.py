"""Technical / volume-price ladder levels (user 2026-12-16).

Ladder was mostly chip-based; these families are evidence-only
(never plan triggers), strength 弱 alone, honestly absent when
history is insufficient, and grouped separately in key-level
measurement so source accuracy can be compared.
"""
import datetime
import math
import unittest

from scripts.v9_pro_builder import (_key_level_stats,
                                    _technical_ladder_candidates,
                                    build_level_ladder)


def _tech(n=70, start=34000.0):
    """Synthetic rising-with-waves TWII history on business days."""
    dates, closes, opens, highs, lows, volumes = [], [], [], [], [], []
    day = datetime.date(2026, 9, 1)
    i = 0
    while len(dates) < n:
        if day.weekday() < 5:
            close = start + i * 20 + 300 * math.sin(i / 5.0)
            dates.append(day.isoformat())
            closes.append(round(close, 2))
            opens.append(round(close - 30, 2))
            highs.append(round(close + 120, 2))
            lows.append(round(close - 120, 2))
            volumes.append(1000.0 + (5000.0 if i == n - 5 else i))
            i += 1
        day += datetime.timedelta(days=1)
    return {"closes": closes, "opens": opens, "highs": highs,
            "lows": lows, "volumes": volumes, "dates": dates}


def _by_kind(cands):
    out = {}
    for label, kind, price, prio, points, basis in cands:
        out.setdefault(kind, []).append((label, price, points))
    return out


class TechnicalCandidateTests(unittest.TestCase):
    def setUp(self):
        self.tech = _tech()
        self.anchor = self.tech["closes"][-1]
        self.kinds = _by_kind(
            _technical_ladder_candidates(self.tech, self.anchor))

    def test_all_families_present(self):
        for kind in ("swing_low", "bollinger_upper",
                     "bollinger_lower", "ma10", "ma60",
                     "prev_week_high", "prev_week_low",
                     "prev_month_high", "prev_month_low",
                     "volume_day_high", "volume_day_low", "vwap20",
                     "round_number"):
            self.assertIn(kind, self.kinds, kind)

    def test_swing_nearest_two_each_side(self):
        # Mid-range anchor so confirmed swings exist on both sides.
        anchor = sorted(self.tech["closes"])[len(self.tech["closes"]) // 2]
        kinds = _by_kind(_technical_ladder_candidates(self.tech, anchor))
        self.assertTrue(1 <= len(kinds["swing_high"]) <= 2)
        self.assertTrue(1 <= len(kinds["swing_low"]) <= 2)
        for label, price, _ in kinds["swing_high"]:
            self.assertGreater(price, anchor)
            self.assertTrue(label.startswith("前波高 "))
        for label, price, _ in kinds["swing_low"]:
            self.assertLess(price, anchor)
            self.assertTrue(label.startswith("前波低 "))

    def test_ma_and_bollinger_math(self):
        closes = self.tech["closes"]
        self.assertAlmostEqual(self.kinds["ma10"][0][1],
                               sum(closes[-10:]) / 10, places=1)
        self.assertAlmostEqual(self.kinds["ma60"][0][1],
                               sum(closes[-60:]) / 60, places=1)
        c20 = closes[-20:]
        mean = sum(c20) / 20
        sd = math.sqrt(sum((c - mean) ** 2 for c in c20) / 20)
        self.assertAlmostEqual(self.kinds["bollinger_upper"][0][1],
                               mean + 2 * sd, places=1)
        self.assertAlmostEqual(self.kinds["bollinger_lower"][0][1],
                               mean - 2 * sd, places=1)

    def test_volume_peak_and_vwap(self):
        peak = -5  # synthetic max-volume session
        self.assertEqual(self.kinds["volume_day_high"][0][1],
                         self.tech["highs"][peak])
        self.assertEqual(self.kinds["volume_day_low"][0][1],
                         self.tech["lows"][peak])
        rows = list(zip(self.tech["highs"][-20:], self.tech["lows"][-20:],
                        self.tech["closes"][-20:],
                        self.tech["volumes"][-20:]))
        expect = (sum((h + l + c) / 3 * v for h, l, c, v in rows)
                  / sum(v for *_, v in rows))
        self.assertAlmostEqual(self.kinds["vwap20"][0][1], expect, places=1)

    def test_round_numbers_bracket_anchor(self):
        prices = sorted(p for _, p, _ in self.kinds["round_number"])
        self.assertEqual(len(prices), 2)
        self.assertLess(prices[0], self.anchor)
        self.assertGreater(prices[1], self.anchor)
        self.assertTrue(all(p % 1000 == 0 for p in prices))

    def test_single_technical_source_is_weak(self):
        for entries in self.kinds.values():
            for _, _, points in entries:
                self.assertEqual(points, 1)

    def test_insufficient_history_absent(self):
        tech = _tech(12)
        kinds = _by_kind(_technical_ladder_candidates(
            tech, tech["closes"][-1]))
        self.assertNotIn("ma60", kinds)
        self.assertNotIn("bollinger_upper", kinds)
        self.assertIn("ma10", kinds)
        empty = _by_kind(_technical_ladder_candidates({}, 35000.0))
        self.assertEqual(set(empty), {"round_number"})

    def test_unfilled_gap_detected_and_filled_ignored(self):
        tech = _tech(30)
        # Force an unfilled gap-up three sessions ago.
        i = -3
        tech["opens"][i] = tech["highs"][i - 1] + 400
        tech["lows"][i] = tech["opens"][i] - 50
        tech["highs"][i] = tech["opens"][i] + 100
        tech["closes"][i] = tech["opens"][i] + 50
        for j in (-2, -1):
            tech["lows"][j] = tech["opens"][i] + 100
            tech["highs"][j] = tech["lows"][j] + 200
            tech["closes"][j] = tech["lows"][j] + 100
            tech["opens"][j] = tech["lows"][j] + 50
        anchor = tech["closes"][-1]
        kinds = _by_kind(_technical_ladder_candidates(tech, anchor))
        self.assertIn("gap", kinds)
        # No opens (DB fallback) -> gap honestly absent.
        tech["opens"] = [None] * len(tech["closes"])
        kinds = _by_kind(_technical_ladder_candidates(tech, anchor))
        self.assertNotIn("gap", kinds)


class TechnicalLadderIntegrationTests(unittest.TestCase):
    def test_evidence_only_never_plan_trigger(self):
        tech = _tech()
        parsed = {"spot": {"close": tech["closes"][-1]},
                  "tx": {"day": {}, "night": {"c": tech["closes"][-1]}},
                  "options": {}}
        ladder = build_level_ladder(parsed, tech)
        tech_kinds = {"swing_high", "swing_low", "fib",
                      "bollinger_upper", "bollinger_lower", "ma10",
                      "ma60", "prev_week_high", "prev_week_low",
                      "prev_month_high", "prev_month_low", "gap",
                      "volume_day_high", "volume_day_low", "vwap20",
                      "round_number"}
        seen = set()
        for lvl in ladder["levels"] + ladder["far_levels"]:
            kinds = {s["kind"] for s in lvl["sources"]}
            seen |= kinds & tech_kinds
            if kinds & tech_kinds and not kinds - tech_kinds:
                self.assertFalse(lvl["plan_trigger"], lvl["label"])
        self.assertTrue({"ma10", "round_number", "vwap20"} <= seen)

    def test_measurement_groups_new_families(self):
        def outcome(kind):
            return {"status": "touched_reversed", "strength": "弱",
                    "pierced": False, "overshoot_pts": 10.0,
                    "sources": [{"kind": kind}]}
        entries = [{"outcome": {
            "status": "settled", "key_levels_status": "ok",
            "key_level_outcomes": [outcome(k) for k in (
                "swing_high", "fib", "bollinger_upper", "ma60",
                "prev_week_high", "prev_month_low", "gap",
                "volume_day_high", "vwap20", "round_number")]}}]
        stats = _key_level_stats(entries)
        for group in ("前波高/低", "Fibonacci", "布林通道", "均線",
                      "前週高/低", "前月高/低", "跳空缺口",
                      "量價（爆量日）", "量價（VWAP）", "整數關卡"):
            self.assertIn(group, stats["by_source"], group)
            self.assertEqual(stats["by_source"][group]["reversed"], 1)


if __name__ == "__main__":
    unittest.main()

"""Methodology fixes from the analysis-layer review, step 4 (2026-12-11).

Covers the seven items, each with probe values, boundary cases and a
20261210 regression test built from the real committed data JSON plus the
real Yahoo ^TWII volume windows:
- Item 1: single-factor adaptive-weight cap (VIX>25 used to push us_sox
  12 -> 20, ~25% of the 20261210 Bias move).
- Item 2: foreign-spot continuous grading (was one band for 0 to -200億).
- Item 3: spot-trend continuous grading (was a ±1% dead zone).
- Item 4: MACD scored on level + histogram (histogram alone rewarded a
  decelerating decline).
- Item 5: volume factor wired from Yahoo/FinMind history (was never
  supplied; ratio = T0 volume / prior-20-session mean).
- Item 6: GEX directional rule from net/gross (was disabled by design).
- Item 7: news relevance ranking (lead item was a retirement-home
  lifestyle article).
"""
import json
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT / "scripts"))

from v9_pro_builder import (
    V9Analyzer,
    _calc_volume_ratio,
    _interp_score,
    news_relevance_score,
    parse_data_report,
    rank_news_events,
)

TEMPLATE = ROOT / "templates" / "v9-pro-react-template.html"

# Real Yahoo ^TWII daily volumes (shares), 21 sessions ending on T0.
VOLUMES_20261210 = [
    5242800, 4605600, 4285200, 4545600, 4771900, 4766300, 4978400, 5382100,
    3009800, 4999900, 3998400, 3383700, 5056900, 4794500, 4774200, 3821700,
    3674700, 3063600, 2763400, 2677200, 2870900,
]
VOLUMES_20261120 = [
    4161800, 4348200, 4543200, 3428100, 3837400, 4001100, 3232000, 4346200,
    4641300, 4239400, 5813000, 3890100, 4766000, 4012900, 5242800, 4605600,
    4285200, 4545600, 4771900, 4766300, 4978400,
]


def _factor(analyzer, key):
    return next(item for item in analyzer.factor_details if item["key"] == key)


def _analyzer(parsed_overrides=None, tech_overrides=None):
    parsed = {
        "spot": {}, "inst": {}, "tx": {"day": {}, "night": {}}, "options": {},
        "futures": {}, "usPct_full": [], "adrPct_full": [], "yieldPct_full": [],
    }
    if parsed_overrides:
        for section, values in parsed_overrides.items():
            if isinstance(values, dict):
                parsed.setdefault(section, {}).update(values)
            else:
                parsed[section] = values
    tech = {}
    if tech_overrides:
        tech.update(tech_overrides)
    analyzer = V9Analyzer(parsed, tech)
    analyzer.calculate_bias()
    return analyzer


def _run_node(script):
    node = shutil.which("node")
    if node is None:
        raise unittest.SkipTest("node is not available")
    with tempfile.TemporaryDirectory() as tmp:
        script_path = Path(tmp) / "runtime_test.js"
        script_path.write_text(script, encoding="utf-8")
        return subprocess.run(
            [node, str(script_path)], capture_output=True, text=True, check=False
        )


class InterpScoreTests(unittest.TestCase):
    def test_clamps_outside_anchors(self):
        anchors = [(-2.0, -1.0), (0.0, 0.0), (1.0, 0.6)]
        self.assertEqual(_interp_score(-99.0, anchors), -1.0)
        self.assertEqual(_interp_score(99.0, anchors), 0.6)
        self.assertEqual(_interp_score(-2.0, anchors), -1.0)
        self.assertEqual(_interp_score(1.0, anchors), 0.6)

    def test_midpoints_are_linear(self):
        anchors = [(-100.0, -0.35), (-50.0, -0.2)]
        self.assertAlmostEqual(_interp_score(-75.0, anchors), -0.275, places=6)
        self.assertAlmostEqual(_interp_score(-83.0, anchors), -0.299, places=3)

    def test_none_returns_none(self):
        self.assertIsNone(_interp_score(None, [(0.0, 0.0)]))


class ForeignSpotGradingTests(unittest.TestCase):
    def _score(self, value):
        return _factor(
            _analyzer({"inst": {"foreign": value}}), "foreign_spot")["score"]

    def test_83_distinguished_from_10_and_190(self):
        self.assertAlmostEqual(self._score(-10.0), -0.04, places=3)
        self.assertAlmostEqual(self._score(-83.0), -0.299, places=3)
        self.assertAlmostEqual(self._score(-190.0), -0.485, places=3)

    def test_band_edges_match_old_bands(self):
        self.assertAlmostEqual(self._score(-800.0), -1.0, places=6)
        self.assertAlmostEqual(self._score(-500.0), -0.8, places=6)
        self.assertAlmostEqual(self._score(-200.0), -0.5, places=6)
        self.assertAlmostEqual(self._score(200.0), 0.6, places=6)
        self.assertAlmostEqual(self._score(0.0), 0.0, places=6)


class SpotTrendGradingTests(unittest.TestCase):
    def _score(self, value):
        return _factor(
            _analyzer({"spot": {"pct": value}}), "spot_trend")["score"]

    def test_small_positive_day_scores_nonzero(self):
        self.assertAlmostEqual(self._score(0.64), 0.384, places=3)
        self.assertAlmostEqual(self._score(0.5), 0.3, places=6)
        self.assertAlmostEqual(self._score(-0.5), -0.3, places=6)
        self.assertAlmostEqual(self._score(0.0), 0.0, places=6)

    def test_band_edges_match_old_bands(self):
        self.assertAlmostEqual(self._score(-3.0), -1.0, places=6)
        self.assertAlmostEqual(self._score(-2.0), -0.8, places=6)
        self.assertAlmostEqual(self._score(-1.0), -0.6, places=6)
        self.assertAlmostEqual(self._score(1.0), 0.6, places=6)
        self.assertAlmostEqual(self._score(1.5), 0.6, places=6)
        self.assertAlmostEqual(self._score(-2.5), -0.9, places=6)


class MacdLevelHistTests(unittest.TestCase):
    def _score(self, macd, hist, close=38880.12):
        tech = {"macd": macd, "macd_hist": hist, "closes": []}
        return _factor(
            _analyzer({"spot": {"close": close}}, tech), "macd")["score"]

    def test_decelerating_decline_is_negative_not_positive(self):
        # 20261210: MACD -1051.45 (deeply negative), hist +114.21.
        self.assertAlmostEqual(
            self._score(-1051.45, 114.21), -0.5, places=6)

    def test_agreeing_histogram_keeps_level_score(self):
        # MACD -500 (-1.29% of close) with a negative histogram: level score.
        self.assertAlmostEqual(self._score(-500.0, -20.0), -0.7143, places=3)
        # MACD +800 (+2.06% of close) with a positive histogram: capped +1.0.
        self.assertAlmostEqual(self._score(800.0, 50.0), 1.0, places=6)

    def test_decelerating_rise_is_halved_not_flipped(self):
        self.assertAlmostEqual(self._score(800.0, -50.0), 0.5, places=6)

    def test_level_near_zero_falls_back_to_small_hist_score(self):
        self.assertAlmostEqual(self._score(0.0, 50.0), 0.3, places=6)
        self.assertAlmostEqual(self._score(0.0, -50.0), -0.3, places=6)
        self.assertAlmostEqual(self._score(0.0, 0.0), 0.0, places=6)

    def test_level_missing_falls_back_to_legacy_hist_rule(self):
        self.assertAlmostEqual(self._score(None, 114.21), 0.5, places=6)
        self.assertAlmostEqual(self._score(None, -114.21), -1.0, places=6)

    def test_both_missing_is_disabled(self):
        factor = _factor(_analyzer({"spot": {"close": 38880.12}},
                                    {"closes": []}), "macd")
        self.assertEqual(factor["status"], "disabled")


class VixWeightCapTests(unittest.TestCase):
    def _adaptive(self, vix_close):
        parsed = {"usPct_full": [{"l": "VIX", "v": 0.0, "close": vix_close}]}
        return _analyzer(parsed)

    def test_vix_above_25_caps_us_sox_at_16(self):
        analyzer = self._adaptive(26.23)
        self.assertEqual(_factor(analyzer, "us_sox")["adaptive_weight"], 16)
        self.assertEqual(_factor(analyzer, "spot_trend")["adaptive_weight"], 8)
        self.assertEqual(_factor(analyzer, "foreign_spot")["adaptive_weight"], 15)
        self.assertEqual(_factor(analyzer, "vix_factor")["adaptive_weight"], 5)

    def test_vix_below_15_caps_spot_trend_at_16(self):
        analyzer = self._adaptive(14.0)
        self.assertEqual(_factor(analyzer, "spot_trend")["adaptive_weight"], 16)
        self.assertEqual(_factor(analyzer, "us_sox")["adaptive_weight"], 7)

    def test_win_rate_optimizer_still_applies_on_top_of_cap(self):
        analyzer = self._adaptive(14.0)
        baseline = _factor(analyzer, "spot_trend")["adaptive_weight"]
        analyzer.calculate_bias({"spot_trend": 0.7})
        self.assertGreater(
            _factor(analyzer, "spot_trend")["adaptive_weight"], baseline)


class GexDirectionalRuleTests(unittest.TestCase):
    def _gex(self, net, gross):
        return _factor(
            _analyzer({"options": {"netGex1pct": net, "grossGex1pct": gross}}),
            "gex")

    def test_20261210_positive_net_gex_scores_bullish(self):
        factor = self._gex(4454267000.6, 10782214178.7)
        self.assertEqual(factor["status"], "active")
        self.assertAlmostEqual(factor["score"], 0.3305, places=4)

    def test_negative_net_gex_scores_bearish(self):
        factor = self._gex(-920749537.0, 8438153714.6)
        self.assertEqual(factor["status"], "active")
        self.assertAlmostEqual(factor["score"], -0.0873, places=4)

    def test_strongly_one_sided_caps_at_0_8(self):
        factor = self._gex(9000000.0, 10000000.0)
        self.assertAlmostEqual(factor["score"], 0.72, places=6)
        factor = self._gex(10000000.0, 10000000.0)
        self.assertAlmostEqual(factor["score"], 0.8, places=6)

    def test_gross_missing_stays_disabled(self):
        factor = self._gex(123456.0, None)
        self.assertEqual(factor["status"], "disabled")
        self.assertIn("不等同市場多空方向", factor["reason"])

    def test_gross_zero_stays_disabled(self):
        factor = self._gex(123456.0, 0.0)
        self.assertEqual(factor["status"], "disabled")


class VolumeRatioTests(unittest.TestCase):
    def test_real_20261210_window(self):
        self.assertAlmostEqual(_calc_volume_ratio(VOLUMES_20261210), 0.6787,
                               places=4)

    def test_real_20261120_window(self):
        self.assertAlmostEqual(_calc_volume_ratio(VOLUMES_20261120), 1.1382,
                               places=4)

    def test_zero_t0_volume_is_missing_not_zero(self):
        vols = [4000000.0] * 20 + [0.0]
        self.assertIsNone(_calc_volume_ratio(vols))

    def test_short_history_is_missing(self):
        self.assertIsNone(_calc_volume_ratio([4000000.0] * 10 + [5000000.0]))

    def test_volume_factor_scores_only_on_high_volume(self):
        up = _analyzer({"spot": {"pct": 1.5}},
                        {"volume_ratio": 1.3, "closes": []})
        self.assertEqual(_factor(up, "volume")["status"], "active")
        self.assertAlmostEqual(_factor(up, "volume")["score"], 0.5, places=6)
        down = _analyzer({"spot": {"pct": -1.5}},
                          {"volume_ratio": 1.3, "closes": []})
        self.assertAlmostEqual(_factor(down, "volume")["score"], -0.5,
                               places=6)
        thin = _analyzer({"spot": {"pct": 0.64}},
                          {"volume_ratio": 0.6787, "closes": []})
        self.assertEqual(_factor(thin, "volume")["status"], "active")
        self.assertAlmostEqual(_factor(thin, "volume")["score"], 0.0,
                               places=6)

    def test_volume_factor_disabled_without_ratio(self):
        factor = _factor(_analyzer({"spot": {"pct": 0.64}}), "volume")
        self.assertEqual(factor["status"], "disabled")


class NewsRankingTests(unittest.TestCase):
    def test_retirement_article_scores_negative(self):
        item = {"t": "｜退休宅挑選攻略｜",
                "d": "換屋時機？退休宅又要怎麼換？以大換小節稅全攻略！"}
        self.assertLess(news_relevance_score(item), 0)

    def test_market_crash_scores_high(self):
        item = {"t": "台股崩跌逾2000點 16檔千金股臉綠台達電跌破千元", "d": ""}
        self.assertGreaterEqual(news_relevance_score(item), 5)

    def test_ai_word_boundary_does_not_match_said(self):
        # 'said' contains the letters 'ai' but is not the word AI.
        self.assertEqual(
            news_relevance_score({"t": "He said the market fell", "d": ""}),
            0)
        self.assertGreaterEqual(
            news_relevance_score({"t": "AI stocks fell sharply", "d": ""}),
            1)

    def test_20261210_real_list_leads_with_market_news(self):
        data = json.loads((ROOT / "dashboards" / "data-20261210.json")
                          .read_text(encoding="utf-8"))
        ranked = rank_news_events(data["news"])
        self.assertEqual(ranked[0]["t"],
                         "台股崩跌逾2000點 16檔千金股臉綠台達電跌破千元")
        self.assertEqual(ranked[-1]["t"], "｜退休宅挑選攻略｜")
        self.assertTrue(all("rel" in item for item in ranked))
        self.assertGreater(ranked[0]["rel"], ranked[-1]["rel"])

    def test_template_market_relevant_regex(self):
        html = TEMPLATE.read_text(encoding="utf-8")
        m = re.search(r"marketRelevant=item=>/(.+?)/i\.test", html)
        self.assertIsNotNone(m, "marketRelevant regex not found in template")
        script = (
            "const marketRelevant=item=>/%s/i.test(String(item.t||'')+' '+String(item.d||''));\n"
            "const cases=["
            "['台股崩跌逾2000點',true],"
            "['聯發科11月營收單月新高',true],"
            "['黃仁勳再赴閉門聽證會',true],"
            "['電子五哥11月業績全出爐',true],"
            "['Federal Reserve issues FOMC statement',true],"
            "['｜退休宅挑選攻略｜',false],"
            "['He said the market fell',false],"
            "['AI stocks fell sharply',true]"
            "];\n"
            "const failed=cases.filter(([t,want])=>marketRelevant({t})!==want);\n"
            "if(failed.length){console.log('FAIL '+JSON.stringify(failed));process.exit(1);}\n"
            "console.log('OK');\n" % m.group(1)
        )
        result = _run_node(script)
        self.assertEqual(result.returncode, 0,
                         f"marketRelevant regex failed: {result.stdout} {result.stderr}")


class Regression20261210Tests(unittest.TestCase):
    """Full 20261210 factor table after the step-4 rule changes."""

    @classmethod
    def setUpClass(cls):
        data = json.loads((ROOT / "dashboards" / "data-20261210.json")
                          .read_text(encoding="utf-8"))
        tech = data["technical"]
        parsed = {
            "spot": data["spot"],
            "inst": data["institutional"],
            "tx": data["tx"],
            "options": data["options"],
            "futures": data["futures"],
            "usPct_full": [{"l": "費城半導體 SOX", "v": -4.69},
                           {"l": "VIX", "v": 26.53, "close": 26.23}],
            "adrPct_full": [{"l": "台積電 ADR", "v": -5.03}],
            "yieldPct_full": [{"l": "美國 10 年期殖利率", "v": -0.01}],
        }
        tech_in = {
            "rsi": tech["rsi"], "macd": tech["macd"],
            "macd_hist": tech["macd_hist"], "closes": tech["closes"],
            "volume_ratio": _calc_volume_ratio(VOLUMES_20261210),
        }
        cls.analyzer = V9Analyzer(parsed, tech_in)
        cls.bias, _, _ = cls.analyzer.calculate_bias()
        cls.factors = {item["key"]: item
                       for item in cls.analyzer.factor_details}

    def test_bias_moves_31_to_33(self):
        self.assertEqual(self.bias, 33)

    def test_all_17_factors_active(self):
        self.assertEqual(
            self.analyzer.factor_quality["active_count"], 17)

    def test_changed_scores(self):
        self.assertAlmostEqual(
            self.factors["spot_trend"]["score"], 0.384, places=3)
        self.assertAlmostEqual(
            self.factors["foreign_spot"]["score"], -0.299, places=3)
        self.assertAlmostEqual(
            self.factors["macd"]["score"], -0.5, places=6)
        self.assertAlmostEqual(
            self.factors["gex"]["score"], 0.3305, places=4)
        self.assertAlmostEqual(
            self.factors["volume"]["score"], 0.0, places=6)
        self.assertEqual(self.factors["volume"]["status"], "active")
        self.assertAlmostEqual(
            self.factors["volume"]["raw_value"], 0.6787, places=4)

    def test_changed_contributions(self):
        self.assertAlmostEqual(
            self.factors["spot_trend"]["contribution"], 1.4092, places=3)
        self.assertAlmostEqual(
            self.factors["foreign_spot"]["contribution"], -2.0573, places=3)
        self.assertAlmostEqual(
            self.factors["us_sox"]["contribution"], -3.6697, places=3)
        self.assertAlmostEqual(
            self.factors["us_sox"]["effective_weight"], 14.679, places=2)
        self.assertAlmostEqual(
            self.factors["gex"]["contribution"], 1.0612, places=3)
        self.assertAlmostEqual(
            self.factors["macd"]["contribution"], -0.6881, places=3)

    def test_unchanged_scores(self):
        self.assertAlmostEqual(
            self.factors["foreign_fut"]["score"], -1.0, places=6)
        self.assertAlmostEqual(
            self.factors["night"]["score"], -1.0, places=6)
        self.assertAlmostEqual(
            self.factors["us_sox"]["score"], -0.5, places=6)
        self.assertAlmostEqual(
            self.factors["pcr"]["score"], -0.8, places=6)
        self.assertAlmostEqual(
            self.factors["vix_factor"]["score"], -1.0, places=6)


class Regression20261120Tests(unittest.TestCase):
    """Second-day cross-check: full pipeline on the real 20261120 report."""

    def test_bias_moves_14_to_21(self):
        parsed = parse_data_report(
            ROOT / "data_reports" / "DATA_REPORT_20261120.md")
        data = json.loads((ROOT / "dashboards" / "data-20261120.json")
                          .read_text(encoding="utf-8"))
        tech = data["technical"]
        tech_in = {
            "rsi": tech["rsi"], "macd": tech["macd"],
            "macd_hist": tech["macd_hist"], "closes": tech["closes"],
            "volume_ratio": _calc_volume_ratio(VOLUMES_20261120),
        }
        analyzer = V9Analyzer(parsed, tech_in)
        bias, _, _ = analyzer.calculate_bias()
        self.assertEqual(bias, 21)
        self.assertEqual(analyzer.factor_quality["active_count"], 17)
        factors = {item["key"]: item
                   for item in analyzer.factor_details}
        self.assertAlmostEqual(factors["gex"]["score"], 0.5737, places=4)
        self.assertAlmostEqual(factors["us_sox"]["adaptive_weight"], 16)
        self.assertAlmostEqual(
            factors["volume"]["raw_value"], 1.1382, places=4)


if __name__ == "__main__":
    unittest.main()

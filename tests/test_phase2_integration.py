"""Phase 2 integration: single authoritative trade plan.

- DATA_REPORT §7.4 records classification facts only (no uncalibrated
  probability claims, no direction instructions).
- Narrative cards are deduplicated; card targets are observation evidence,
  never independent entry/stop/target instructions.
- Confidence naming separates 資料完整度 (factor coverage) from
  歷史校準信心 (calibration).
- 夜盤劇本 stays a prominent analysis module (user correction 2026-12-14),
  aligned to the single level ladder and reconciled with the plan.
"""
import unittest
from pathlib import Path

from src.fetch_data import _night_scenario

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = (ROOT / "templates" / "v9-pro-react-template.html").read_text(encoding="utf-8")
BUILDER = (ROOT / "scripts" / "v9_pro_builder.py").read_text(encoding="utf-8")


def _cards():
    parsed = {
        "meta": {"data_quality_warnings": []},
        "spot": {"close": 100.0, "open": 101.0, "high": 102.0, "low": 98.0,
                 "diff": -1.5, "pct": -1.5, "up": 100, "down": 800, "flat": 50, "vol": 1000},
        "inst": {"foreign": -300.0, "trust": 50.0, "dealer": -10.0, "all": -260.0},
        "tx": {
            "day": {"o": 101.0, "h": 103.0, "l": 99.0, "c": 100.0, "diff": -1.0,
                    "pct": -0.1, "vol": 1000, "basis": 10.0, "prem": 0.1},
            "night": {"o": 99.0, "h": 100.0, "l": 90.0, "c": 95.0, "diff": -5.0,
                      "pct": -1.2, "vol": 500, "change": -5.0},
        },
        "futures": {"top10": 10000, "foreign_day": -2000, "foreign_night": 1000,
                    "foreign_oi": -90000},
        "options": {
            "pcr": 0.6, "putWall": 90.0, "callWall": 110.0, "gammaWall": 95.0,
            "flip": 92.0, "maxPain": 100.0, "netGex1pct": 100000.0,
            "grossGex1pct": 200000.0,
            "instOpt": [["外資", "1000", "500", "+500", "100", "1100", "-1000"]],
        },
        "usPct_full": [{"l": "S&P 500", "v": -1.0, "close": 5000.0}],
        "fxPct_full": [], "adrPct_full": [], "yieldPct_full": [],
        "asiaPct_full": [], "futPct_full": [], "commPct_full": [], "news": [],
    }
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    from v9_pro_builder import V9Analyzer, build_41_cards
    analyzer = V9Analyzer(parsed, {"rsi": 40.0, "macd_hist": -1.0,
                                    "closes": [float(80 + i) for i in range(25)]})
    analyzer.calculate_bias()
    return build_41_cards(analyzer, parsed, None,
                          {"exists": False, "rows": 0, "filled": 0, "mode": "no-db"})


class NightScenarioFactOnlyTests(unittest.TestCase):
    def test_no_probability_claims_any_combination(self):
        for nchg in (120, -80, 0):
            for fgn in (1500, -1500, 0):
                play, cond, feat = _night_scenario(nchg, fgn)
                for text in (play, cond, feat):
                    self.assertNotIn("機率高", text)
                    self.assertNotIn("續漲", text)
                    self.assertNotIn("續跌", text)
                self.assertIn("分類事實", feat)
                self.assertIn("機率未校準", feat)


class CardDedupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cards = _cards()

    def test_duplicate_groups_removed(self):
        for gone in ("開盤前必核", "AI 5面向", "AI結論", "交易計畫", "期貨籌碼",
                     "期貨籌碼深度圖", "PCR 極低", "OI結構", "美股指數",
                     "VIX & DXY", "資金流向", "台指夜盤劇本", "前十大與分歧bar",
                     "三劇本", "盤前核心判斷", "IV Skew", "Term", "相關性熱圖",
                     "重大經濟數據"):
            self.assertNotIn(gone, self.cards)
        self.assertLessEqual(len(self.cards), 30)

    def test_no_verbatim_duplicate_cards(self):
        seen = {}
        for name, card in self.cards.items():
            key = (card.get("look"), card.get("compass"), card.get("target"))
            self.assertNotIn(key, seen, f"{name} duplicates {seen.get(key)}")
            seen[key] = name

    def test_card_targets_are_observation_not_instructions(self):
        for name, card in self.cards.items():
            target = card.get("target") or ""
            self.assertNotIn("依Bias", target, name)
            self.assertNotIn("確認條件", target, name)
            self.assertNotIn("機率高", target, name)

    def test_night_scenario_card_kept_as_important_evidence(self):
        self.assertIn("夜盤劇本", self.cards)
        self.assertIn("重要分析證據", self.cards["夜盤劇本"]["compass"])

    def test_confidence_naming_separated(self):
        self.assertIn("資料完整度檢查", self.cards)
        self.assertIn("資料完整度", self.cards["資料完整度檢查"]["compass"])
        self.assertIn("歷史校準信心", self.cards["資料完整度檢查"]["target"])
        self.assertIn("歷史校準信心：", BUILDER)
        self.assertNotIn("信心等級", BUILDER)
        self.assertNotIn("'visible_block_count': 42", BUILDER)


class TemplateAlignmentTests(unittest.TestCase):
    def test_night_scenario_prominent_and_reconciled(self):
        for text in ("夜盤劇本（重要分析證據）", "情境一｜偏多延續",
                     "情境二｜區間震盪", "情境三｜偏空延續",
                     "背離提示：夜盤劇本證據指向",
                     "區塊C 日夜盤劇本", "三劇本路徑",
                     "重要分析證據｜價格×流量分類"):
            self.assertIn(text, TEMPLATE)

    def test_no_independent_scenario_systems(self):
        for text in ("情境一｜偏多\"", "偏空觸發已成立", "多方觸發",
                     "空方觸發", "機率高"):
            self.assertNotIn(text, TEMPLATE)

    def test_night_scenario_decision_steps_are_evidence_framed(self):
        # CI browser audit requires explicit 觸發/確認/失效 steps on 期貨 tab;
        # they must stay framed as night-scenario evidence, with execution
        # triggers deferred to the trade-plan card.
        for text in ("第一步｜觸發（觀察條件）", "第二步｜確認（確認證據）",
                     "第三步｜失效（否定證據）",
                     "進出場觸發、停損與目標以總覽操作計畫卡為準"):
            self.assertIn(text, TEMPLATE)

    def test_observation_label_not_operation(self):
        self.assertNotIn('children:"操作"', TEMPLATE)
        self.assertIn('children:"觀察"', TEMPLATE)

    def test_old_json_fallbacks_present(self):
        self.assertIn("舊版 data JSON", TEMPLATE)
        self.assertIn("plan:u.trade_plan,ladder:u.level_ladder", TEMPLATE)


if __name__ == "__main__":
    unittest.main()


class NightScenarioConsiderationTests(unittest.TestCase):
    """夜盤劇本 as an important plan consideration factor (user 2026-12-14)."""

    def _plan(self, bias, night, foreign_night):
        import sys
        sys.path.insert(0, str(ROOT / "scripts"))
        from v9_pro_builder import build_trade_plan

        class _A:
            bias_score = bias
            factor_details = [{"name": "現貨趨勢", "status": "active", "contribution": -5.05}]
            signals = {"vix": None}

        parsed = {
            "spot": {"close": 36814.39, "open": 37758.85, "high": 37758.85, "low": 36743.82},
            "tx": {"day": {"o": 37500.0, "h": 37584.0, "l": 36480.0, "c": 36554.0,
                           "basis": -260.39, "prem": -0.71},
                   "night": night},
            "options": {"putWall": 36900.0, "callWall": 42000.0,
                        "gammaWall": 36600.0, "flip": 35190.46},
            "futures": {"foreign_night": foreign_night},
        }
        return build_trade_plan(parsed, _A())

    def test_20261211_conflict_downgrades_confidence(self):
        # Actual 20261211: night candle +642, foreign night +2,024
        # => 偏多條件對齊 vs Bias 36 弱空 plan => conflict.
        plan = self._plan(36, {"o": 36659.0, "h": 37499.0, "l": 36180.0, "c": 37301.0}, 2024.0)
        ns = plan["night_scenario"]
        self.assertEqual(ns["classification"], "偏多條件對齊")
        self.assertEqual(ns["relation"], "conflict")
        self.assertIn("背離", ns["text"])
        self.assertIn("信心降級", plan["confidence_text"])
        self.assertIn("夜盤劇本背離", plan["scenarios"][0]["trigger"])
        self.assertTrue(any("背離" in r for r in plan["risks"]))

    def test_agree_strengthens_confidence(self):
        plan = self._plan(60, {"o": 36659.0, "h": 37499.0, "l": 36180.0, "c": 37301.0}, 2024.0)
        self.assertEqual(plan["night_scenario"]["relation"], "agree")
        self.assertIn("同向支持", plan["confidence_text"])
        self.assertIn("同向支持", plan["scenarios"][0]["trigger"])

    def test_price_flow_divergence_waits(self):
        plan = self._plan(36, {"o": 36659.0, "h": 37499.0, "l": 36180.0, "c": 37301.0}, -1500.0)
        self.assertEqual(plan["night_scenario"]["classification"], "價格與籌碼背離")
        self.assertEqual(plan["night_scenario"]["relation"], "diverge")
        self.assertIn("等待同向", plan["confidence_text"])

    def test_night_text_has_no_duplicated_label(self):
        # Template renders 「夜盤劇本考量」 as a badge; builder text must
        # not repeat it (rendered duplication found 2026-12-16).
        for night, flow in [
                ({"o": 36659.0, "h": 37499.0, "l": 36180.0, "c": 37301.0}, 2024.0),
                ({"o": None, "h": None, "l": None, "c": 37301.0}, None)]:
            plan = self._plan(36, night, flow)
            self.assertNotIn("夜盤劇本考量", plan["night_scenario"]["text"])
        template = (ROOT / "templates" / "v9-pro-react-template.html").read_text(
            encoding="utf-8")
        self.assertIn('children:"夜盤劇本考量"', template)

    def test_missing_night_data_stated_not_fabricated(self):
        plan = self._plan(36, {"o": None, "h": None, "l": None, "c": 37301.0}, None)
        ns = plan["night_scenario"]
        self.assertEqual(ns["relation"], "unavailable")
        self.assertIn("unavailable", ns["text"])
        self.assertNotIn("信心降級", plan["confidence_text"])
        self.assertNotIn("同向支持", plan["confidence_text"])

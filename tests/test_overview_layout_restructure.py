"""Overview restructure 2026-12-16 (user: 資訊量太多有點混亂).

Order: freshness -> conclusion -> opening zones -> scenarios ->
ladder chart -> collapsed evidence. Presentation only.
"""
import pathlib
import unittest

TEMPLATE = pathlib.Path(
    "templates/v9-pro-react-template.html").read_text(encoding="utf-8")


class OverviewLayoutTests(unittest.TestCase):
    def test_plan_card_section_order(self):
        # scen() helper is defined before the card return, so its
        # expandable label precedes the header in source order.
        markers = ["今日結論 · 操作計畫", "開盤情境速查",
                   "關鍵帶圖", "關鍵帶明細", "結論依據細節"]
        positions = [TEMPLATE.index(m) for m in markers]
        self.assertEqual(positions, sorted(positions))

    def test_scenario_compact_line_before_expandable(self):
        self.assertLess(TEMPLATE.index('"進場 "'),
                        TEMPLATE.index("觸發條件與白話說明"))

    def test_evidence_cards_collapsed_below_plan(self):
        for label in ("證據：多週期結構", "證據：計畫覆盤",
                      "證據：法人連續序列"):
            self.assertIn(label, TEMPLATE)
            self.assertGreater(TEMPLATE.index(label),
                               TEMPLATE.index("p(v9TradePlanCard,{data:e})"))

    def test_freshness_still_first(self):
        self.assertLess(TEMPLATE.index("p(v9FreshnessLight,{data:e})"),
                        TEMPLATE.index("p(v9TradePlanCard,{data:e})"))


if __name__ == "__main__":
    unittest.main()

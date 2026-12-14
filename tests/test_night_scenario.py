import unittest

from src.fetch_data import MISSING, _night_scenario


class NightScenarioTests(unittest.TestCase):
    def test_flat_night_with_short_foreign_flow_is_scenario_five(self):
        # 20261126: night change +0, foreign night net -1,580; both present.
        play, cond, feat = _night_scenario(0, -1580)
        self.assertEqual(play, "劇本五（夜盤持平）")
        self.assertEqual(cond, "夜盤持平＋外資偏空")
        self.assertIn("分類事實", feat)
        self.assertIn("機率未校準", feat)

    def test_flat_night_with_long_foreign_flow_is_scenario_five(self):
        play, cond, feat = _night_scenario(0, 1200)
        self.assertEqual(play, "劇本五（夜盤持平）")
        self.assertEqual(cond, "夜盤持平＋外資偏多")
        self.assertIn("分類事實", feat)
        self.assertIn("機率未校準", feat)

    def test_flat_night_with_neutral_foreign_flow_is_scenario_five(self):
        play, cond, feat = _night_scenario(0, 0)
        self.assertEqual(play, "劇本五（夜盤持平）")
        self.assertEqual(cond, "夜盤持平＋外資中性")
        self.assertIn("分類事實", feat)
        self.assertIn("機率未校準", feat)

    def test_neutral_foreign_flow_with_up_night_is_scenario_six(self):
        play, cond, feat = _night_scenario(120, 0)
        self.assertEqual(play, "劇本六（外資中性）")
        self.assertEqual(cond, "夜盤上漲＋外資中性")

    def test_neutral_foreign_flow_with_down_night_is_scenario_six(self):
        play, cond, feat = _night_scenario(-80, 0)
        self.assertEqual(play, "劇本六（外資中性）")
        self.assertEqual(cond, "夜盤下跌＋外資中性")

    def test_existing_four_scenarios_are_unchanged(self):
        self.assertEqual(_night_scenario(120, 1500)[0], "劇本一")
        self.assertEqual(_night_scenario(120, -1500)[0], "劇本二")
        self.assertEqual(_night_scenario(-80, -1500)[0], "劇本三")
        self.assertEqual(_night_scenario(-80, 1500)[0], "劇本四")

    def test_missing_input_stays_unavailable(self):
        self.assertEqual(_night_scenario(None, -1500), (MISSING, MISSING, MISSING))
        self.assertEqual(_night_scenario(120, None), (MISSING, MISSING, MISSING))
        self.assertEqual(_night_scenario(None, None), (MISSING, MISSING, MISSING))


if __name__ == "__main__":
    unittest.main()

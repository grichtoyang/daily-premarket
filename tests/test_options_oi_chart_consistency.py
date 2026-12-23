"""Options OI concentration chart must tell the same story as its text.

Regression (2026-12-16): chart plotted top-4 strikes per side while
chips listed top-3, so Call 46,000 / Put 36,000 stems were unexplained;
far strikes compressed the x-axis and dashed markers were unlabelled.
"""
import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
TEMPLATE = (ROOT / 'templates' / 'v9-pro-react-template.html').read_text(
    encoding='utf-8')


class TestOiConcentrationConsistency(unittest.TestCase):
    def test_chart_and_chips_same_top_n(self):
        i = TEMPLATE.index('title:"主要 OI 集中"')
        slices = re.findall(r'slice\(0,(\d)\)', TEMPLATE[i:i + 1400])
        # chart call, chart put, chips call, chips put — all same N
        self.assertEqual(slices, ['4', '4', '4', '4'])

    def test_far_strike_domain_clip_and_annotation(self):
        chart = TEMPLATE[TEMPLATE.index('function OiCompareChart'):]
        chart = chart[:chart.index('function Ct(')]
        self.assertIn('cur*.75', chart)
        self.assertIn('cur*1.25', chart)
        self.assertIn('farNotes', chart)
        # dashed markers labelled
        for label in ('"Put Wall"', '"現價"', '"Call Wall"'):
            self.assertIn(label, chart)

    def test_single_side_distribution_same_treatment(self):
        chart = TEMPLATE[TEMPLATE.index('function Ct('):]
        chart = chart[:chart.index('function Nt(')]
        self.assertIn('cur*.75', chart)
        self.assertIn('farNotes', chart)
        self.assertIn('"現價"', chart)

    def test_oi_chart_labels_use_collision_avoidance(self):
        # 2026-12-23 V9 #875: mobile 現價 marker label overprinted the
        # Put OI legend (14x7px) and the audit blocked publishing. Both
        # OI charts must route legend/marker/value/far-note labels through
        # the shared collision-avoidance placer, not fixed rows.
        self.assertIn('function v9PlaceLabels(', TEMPLATE)
        compare = TEMPLATE[TEMPLATE.index('function OiCompareChart'):]
        compare = compare[:compare.index('function Ct(')]
        self.assertIn('v9PlaceLabels(ctx,chartLabels)', compare)
        single = TEMPLATE[TEMPLATE.index('function Ct('):]
        single = single[:single.index('function Nt(')]
        self.assertIn('v9PlaceLabels(t,chartLabels)', single)

    def test_chart_note_explains_top4_and_far_strikes(self):
        self.assertIn('各前四大 OI 集中履約價（與下方標籤相同）', TEMPLATE)
        self.assertIn('距現價逾 25% 的遠履約價畫在圖緣並標示', TEMPLATE)


if __name__ == '__main__':
    unittest.main()

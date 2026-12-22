"""Decision charts: profile chart buckets, MTF chart export, template."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'scripts'))
import v9_pro_builder as b  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]


class TestProfileChartBuckets(unittest.TestCase):
    def test_buckets_aggregated_25pt_from_ticks(self):
        # 25pt display buckets aggregate from ticks (25 is not a
        # multiple of the 10pt calc bucket; re-bucketing would
        # misalign). POC/VA stay 10pt-exact.
        ticks = [(90000, 36005, 10), (90100, 36045, 5),
                 (90200, 36055, 7), (90300, 35980, 3)]
        prof = b._tx_volume_profile(ticks, [])
        self.assertEqual(prof['chart_bucket_pts'], 25)
        self.assertEqual(prof['chart_buckets'],
                         [[35975, 3], [36000, 10], [36025, 5],
                          [36050, 7]])
        self.assertEqual(sum(v for _, v in prof['chart_buckets']), 25)
        self.assertEqual(prof['poc'], 36005)

    def test_night_profile_overlay_data(self):
        day = [(90000, 36005, 10)]
        night = [(150000, 36105, 4), (150100, 36155, 6)]
        prof = b._tx_volume_profile(day, night)
        self.assertEqual(prof['night_profile']['chart_buckets'],
                         [[36100, 4], [36150, 6]])
        self.assertEqual(prof['night_profile']['poc'], 36155)
        # No night ticks -> honest absence, day intact.
        prof2 = b._tx_volume_profile(day, [])
        self.assertIsNone(prof2['night_profile'])
        self.assertEqual(prof2['poc'], 36005)
        # Night-only still computes overlay, day poc stays None.
        prof3 = b._tx_volume_profile([], night)
        self.assertIsNone(prof3['poc'])
        self.assertIsNotNone(prof3['night_profile'])

    def test_empty_day_no_buckets(self):
        prof = b._tx_volume_profile([], [(150000, 36000, 2)])
        self.assertNotIn('chart_buckets', prof)


def _bars(n, base=36000):
    return [{'date': '2026-12-15', 'label': f'{845 + i * 5:04d}',
             'o': base + i, 'h': base + i + 10, 'l': base + i - 10,
             'c': base + i + 5, 'v': 100} for i in range(n)]


class TestMtfChartExport(unittest.TestCase):
    def test_last_60_bars_bb_aligned(self):
        chart = b._mtf_chart(_bars(100))
        self.assertEqual(len(chart['bars']), 60)
        self.assertEqual(len(chart['bb']), 60)
        self.assertEqual(chart['date_first'], '2026-12-15')
        self.assertEqual(chart['date_last'], '2026-12-15')
        self.assertTrue(all(x is not None for x in chart['bb']))
        upper, mid, lower = chart['bb'][-1]
        self.assertGreater(upper, mid)
        self.assertGreater(mid, lower)

    def test_bb_null_until_period(self):
        chart = b._mtf_chart(_bars(25))
        self.assertEqual(len(chart['bars']), 25)
        self.assertTrue(all(x is None for x in chart['bb'][:19]))
        self.assertIsNotNone(chart['bb'][19])

    def test_swing_markers_in_window(self):
        bars = _bars(80)
        bars[70]['h'] = 37000
        bars[75]['l'] = 35000
        chart = b._mtf_chart(bars)
        kinds = {(i, k) for i, _, k in chart['swings']}
        self.assertIn((50, 'H'), kinds)   # 70 - offset 20
        self.assertIn((55, 'L'), kinds)
        self.assertTrue(all(0 <= i < 60 for i, _, _ in chart['swings']))


class TestTemplateCharts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tpl = (ROOT / 'templates' / 'v9-pro-react-template.html') \
            .read_text(encoding='utf-8')

    def test_ladder_chart_wired(self):
        self.assertIn('function v9LadderChart', self.tpl)
        self.assertIn('p(v9LadderChart,{data:e})', self.tpl)
        self.assertIn('chart_buckets', self.tpl)
        # VA shading + VAH/VAL/POC self-labels (merged ladder levels
        # hide these names; overlay must label itself).
        self.assertIn('va-band', self.tpl)
        self.assertIn('"VAH"', self.tpl)
        self.assertIn('"VAL"', self.tpl)
        self.assertIn('"POC"', self.tpl)
        self.assertIn('價值區VA涵蓋70%量', self.tpl)
        self.assertIn('night_profile', self.tpl)
        self.assertIn('前一夜盤量價分布', self.tpl)
        # Night overlay toggle default OFF + persisted; VWAP lines.
        self.assertIn('夜盤量價疊加', self.tpl)
        self.assertIn('v9-ladder-night-overlay', self.tpl)
        self.assertIn('role:"switch"', self.tpl)
        self.assertIn('"全日VWAP"', self.tpl)
        self.assertIn('"日盤VWAP"', self.tpl)
        self.assertNotIn('"夜VWAP"', self.tpl)
        self.assertIn('vwap-full-line', self.tpl)
        # Enlarged chart geometry.
        self.assertIn('const W=400,H=480', self.tpl)
        self.assertIn('maxWidth:780', self.tpl)
        self.assertIn('遠端位階未入圖', self.tpl)
        self.assertIn('量價分布 unavailable', self.tpl)

    def test_mtf_mini_wired(self):
        self.assertIn('function v9MtfMini', self.tpl)
        self.assertIn('日盤 "+tf+"分K', self.tpl)
        self.assertIn('夜盤K線圖', self.tpl)
        self.assertIn('漲紅跌綠', self.tpl)

    def test_ladder_chip_visibility(self):
        # Max Pain/walls merged into bands or far levels self-label.
        for token in ('chipDefs', '"max_pain","Max Pain"', 'chip-far-up',
                      'chip-far-down', '邊緣箭頭', '距錨點%'):
            self.assertIn(token, self.tpl)

    def test_taiwan_candle_colors(self):
        self.assertIn('const up=b[4]>=b[1],color=up?"#ff6b6b":"#3dd68c"',
                      self.tpl)
        self.assertIn('l.side==="resistance"?"#ff6b6b":"#3dd68c"',
                      self.tpl)

    def test_glossary_collapsed_under_key_band_chart(self):
        for token in ('名詞說明（點開看）', 'P 樞紐', '（前日高＋低＋收）÷3',
                      'Gamma Wall', 'Gamma Flip', 'Max Pain', 'Fib 回撤',
                      'POC', 'VAH / VAL', 'VWAP', '共振星等', '錨點', 'ATR',
                      'Bias（偏向分數）', '量測中'):
            self.assertIn(token, self.tpl)
        # Glossary sits after the ladder caption, inside a details
        # (collapsed by default: no open attribute).
        self.assertLess(self.tpl.index('階梯圖：壓力紅'),
                        self.tpl.index('名詞說明（點開看）'))
        seg = self.tpl[self.tpl.index('名詞說明（點開看）') - 320:
                       self.tpl.index('名詞說明（點開看）')]
        self.assertIn('"details"', seg)
        self.assertNotIn('open:', seg)



if __name__ == '__main__':
    unittest.main()

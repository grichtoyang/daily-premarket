"""Decision charts: profile chart buckets, MTF chart export, template."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'scripts'))
import v9_pro_builder as b  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[1]


class TestProfileChartBuckets(unittest.TestCase):
    def test_buckets_aggregated_50pt(self):
        ticks = [(90000, 36005, 10), (90100, 36045, 5),
                 (90200, 36055, 7), (90300, 35980, 3)]
        prof = b._tx_volume_profile(ticks, [])
        self.assertEqual(prof['chart_bucket_pts'], 50)
        self.assertEqual(prof['chart_buckets'],
                         [[35950, 3], [36000, 15], [36050, 7]])
        self.assertEqual(sum(v for _, v in prof['chart_buckets']), 25)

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
        self.assertIn('遠端位階未入圖', self.tpl)
        self.assertIn('量價分布 unavailable', self.tpl)

    def test_mtf_mini_wired(self):
        self.assertIn('function v9MtfMini', self.tpl)
        self.assertIn('日盤 "+tf+"分K', self.tpl)
        self.assertIn('夜盤K線圖', self.tpl)
        self.assertIn('漲紅跌綠', self.tpl)

    def test_taiwan_candle_colors(self):
        self.assertIn('const up=b[4]>=b[1],color=up?"#ff6b6b":"#3dd68c"',
                      self.tpl)
        self.assertIn('l.side==="resistance"?"#ff6b6b":"#3dd68c"',
                      self.tpl)


if __name__ == '__main__':
    unittest.main()

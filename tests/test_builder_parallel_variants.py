"""Parallel measured variants (2026-12-19): band-stop + breakout
extension. Main plan unchanged; variants archive/settle separately."""
import unittest

from scripts.v9_pro_builder import (
    build_trade_plan, _plan_archive_entry, _settle_plan_entry,
    _plan_variant_stats)


class _Analyzer:
    def __init__(self, bias):
        self.bias_score = bias
        self.factor_details = []
        self.signals = {}


def _ladder_20261218():
    def lvl(label, price, side, trigger, sources=None):
        return {'label': label, 'price': price, 'side': side,
                'plan_trigger': trigger, 'sources': sources or [],
                'stars': 3, 'evidence_groups': [], 'strength': '中'}
    levels = [
        lvl('Fib 38.2%', 40624, 'resistance', False),
        lvl('前波高 11-24', 40180, 'resistance', False),
        lvl('夜盤高', 39766, 'resistance', True),
        lvl('前日高', 39409, 'support', True),
        lvl('20MA', 38970, 'support', False),
        lvl('夜盤低', 38651, 'support', True),
        lvl('前日收', 38437, 'support', True),
    ]
    bands = [
        {'side': 'support', 'low': 38437, 'high': 38651, 'is_band': True,
         'stars': 5, 'level_prices': [38651, 38437], 'labels': [],
         'sources': [], 'evidence_groups': [], 'plan_trigger': True},
    ]
    return {'anchor': 39571, 'anchor_label': '夜盤收', 'gap_pts': None,
            'gap_pct': None, 'atr14': 1390, 'levels': levels,
            'far_levels': [], 'bands': bands}


def _parsed():
    return {'spot': {'close': 38437}, 'tx': {
        'day': {'c': 38500}, 'night': {'h': 39766, 'l': 38651,
                                       'c': 39571}}, 'options': {}}


class ParallelVariantTests(unittest.TestCase):
    def test_20261218_example(self):
        plan = build_trade_plan(_parsed(), _Analyzer(51),
                                ladder=_ladder_20261218())
        by = {s['type']: s for s in plan['scenarios']}
        # Main unchanged.
        self.assertEqual((by['main']['entry'], by['main']['stop'],
                          by['main']['target']), (39409, 38651, 39766))
        self.assertEqual(by['main']['rr'], 0.47)
        # Band-stop: band 38437-38651, buffer round(39571*.001)=40.
        bs = by['band_stop']
        self.assertEqual(bs['stop'], 38397)
        self.assertTrue(bs['measuring'])
        self.assertIn('量測中', bs['title'])
        self.assertEqual(bs['risk_pts'], 1012)
        self.assertEqual(bs['rr'], 0.35)
        # Breakout extension: R2 missing, nearest evidence above R.
        bo = by['breakout']
        self.assertIsNone(bo['target'])
        ext = by['breakout_ext']
        self.assertEqual(ext['target'], 40180)
        self.assertIn('前波高', ext['trigger'])
        self.assertEqual(ext['rr'], 2.12)

    def test_no_band_no_variant(self):
        lad = _ladder_20261218(); lad['bands'] = []
        plan = build_trade_plan(_parsed(), _Analyzer(51), ladder=lad)
        self.assertNotIn('band_stop',
                         [s['type'] for s in plan['scenarios']])

    def test_archive_settle_stats(self):
        plan = build_trade_plan(_parsed(), _Analyzer(51),
                                ladder=_ladder_20261218())
        entry = _plan_archive_entry(plan, '2026-12-18',
                                    ladder=_ladder_20261218())
        types = [s['type'] for s in entry['scenarios']]
        self.assertIn('band_stop', types)
        self.assertIn('breakout_ext', types)
        outcome = _settle_plan_entry(
            entry, '2026-12-21',
            {'o': 39600, 'h': 40200, 'l': 39600, 'c': 40100})
        entry['outcome'] = outcome
        self.assertEqual(outcome['breakout_ext_status'], 'target')
        stats = _plan_variant_stats([entry], 'breakout_ext')
        self.assertEqual(stats['n_triggered'], 1)
        self.assertEqual(stats['target'], 1)


if __name__ == '__main__':
    unittest.main()

"""Band levels + confluence stars + MTF ladder evidence (2026-12-16).

User compared a third-party script table (price bands, confluence
stars, multi-timeframe MA/swing sources) and approved absorbing the
presentation into our ladder with objective, measurable definitions.
"""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
import v9_pro_builder as b


def _parsed():
    return {
        'spot': {'close': 36102.06, 'high': 36786, 'low': 35966},
        'tx': {'night': {'o': 36034, 'h': 36448, 'l': 35730, 'c': 35788},
               'day': {'o': 36731, 'h': 36786, 'l': 35966, 'c': 35967}},
        'options': {'putWall': 28000, 'callWall': 36600,
                    'gammaWall': 36600, 'flip': 35771, 'maxPain': 36700,
                    'callOiDist': [[1, '36,600', '6,546', '5.0%']],
                    'putOiDist': [[1, '28,000', '6,394', '7.7%']],
                    'gexLevels': [], 'grossGex1pct': None},
        'futures': {'contract_month': '202612'},
    }


def _mtf(levels):
    return {'status': 'ok', 'ladder_levels': levels}


class BandStarsMtfTests(unittest.TestCase):
    def test_mtf_levels_enter_ladder_evidence_only(self):
        mtf = _mtf([
            {'label': '60分MA20（日盤）', 'kind': 'mtf_ma', 'price': 36300},
            {'label': '15分轉折LH（夜盤）', 'kind': 'mtf_swing',
             'price': 36400},
            {'label': '30分結構跌破位（日盤）', 'kind': 'mtf_bos',
             'price': 35800},
        ])
        ladder = b.build_level_ladder(_parsed(), mtf_structure=mtf)
        kinds = {s['kind'] for l in ladder['levels'] + ladder['far_levels']
                 for s in l['sources']}
        self.assertTrue({'mtf_ma', 'mtf_swing', 'mtf_bos'} <= kinds)
        for lvl in ladder['levels']:
            if any(s['kind'].startswith('mtf_') for s in lvl['sources']):
                # MTF alone never makes a scenario trigger; merged
                # entries keep trigger only from structural kinds.
                structural = {'put_wall', 'call_wall', 'gamma_wall', 'flip',
                              'night_high', 'night_low', 'prev_high',
                              'prev_low', 'prev_close'}
                self.assertEqual(
                    lvl['plan_trigger'],
                    any(s['kind'] in structural for s in lvl['sources']))

    def test_star_formula(self):
        ladder = b.build_level_ladder(_parsed())
        for lvl in ladder['levels'] + ladder['far_levels']:
            self.assertEqual(
                lvl['stars'],
                b._confluence_stars(lvl['evidence_count'],
                                    lvl['strength_points']))
            self.assertTrue(1 <= lvl['stars'] <= 5)
        # Call+Gamma wall merge at 36,600: one 選擇權牆 group (dedup)
        # plus night/prev/day highs nearby may add groups; stars >= 2.
        wall = [l for l in ladder['levels'] if l['price'] == 36600][0]
        self.assertIn('選擇權牆', wall['evidence_groups'])
        self.assertGreaterEqual(wall['stars'], 2)
        # Threshold table pins discrimination (no saturation).
        self.assertEqual([b._confluence_stars(n, 1) for n in (1, 2, 3, 5, 7)],
                         [1, 2, 3, 4, 5])
        self.assertEqual(b._confluence_stars(1, 3), 2)  # lone strong wall

    def test_band_clustering_rules(self):
        anchor = 36000
        def lvl(price, side, groups, points=1, trigger=False):
            return {'price': price, 'side': side, 'label': str(price),
                    'evidence_groups': groups,
                    'strength_points': points,
                    'plan_trigger': trigger,
                    'sources': [{'label': str(price), 'kind': 'x',
                                 'price': price}]}
        levels = [
            lvl(36500, 'resistance', ['A']),
            lvl(36300, 'resistance', ['B'], trigger=True),  # gap 200=0.56%
            lvl(35500, 'support', ['C']),
            lvl(35320, 'support', ['D']),   # gap 180=0.5% -> band
            lvl(34000, 'support', ['E']),   # far -> single
        ]
        bands = b._ladder_bands(levels, anchor)
        res = [x for x in bands if x['side'] == 'resistance']
        sup = [x for x in bands if x['side'] == 'support']
        self.assertEqual(len(res), 1)
        self.assertTrue(res[0]['is_band'])
        self.assertEqual((res[0]['low'], res[0]['high']), (36300, 36500))
        self.assertTrue(res[0]['plan_trigger'])
        self.assertEqual(res[0]['evidence_count'], 2)
        self.assertEqual(len(sup), 2)
        band = [x for x in sup if x['is_band']][0]
        self.assertEqual((band['low'], band['high']), (35320, 35500))
        single = [x for x in sup if not x['is_band']][0]
        self.assertEqual(single['low'], single['high'])

    def test_band_width_cap_stops_chaining(self):
        anchor = 36000
        def lvl(price):
            return {'price': price, 'side': 'support', 'label': str(price),
                    'evidence_groups': ['A'], 'strength_points': 1,
                    'plan_trigger': False, 'sources': []}
        # Each gap 0.5% but total span > 1.0% must not chain into one.
        bands = b._ladder_bands(
            [lvl(35650), lvl(35460), lvl(35270)], anchor)
        self.assertGreater(len(bands), 1)
        for band in bands:
            self.assertLessEqual(band['high'] - band['low'],
                                 anchor * 0.010 + 1)

    def test_mtf_ladder_levels_from_cache(self):
        # Synthetic cache: 3 days day+night 5m bars, rising then falling
        # so swings and a BOS exist; MA20 computable at 15/30/60.
        days = {}
        price = 36000
        for d in ('2026-12-08', '2026-12-09', '2026-12-10',
                  '2026-12-11', '2026-12-14', '2026-12-15'):
            day, night = [], []
            for i in range(60):
                price += 10 if i < 40 else -25
                label = f"{8 + (45 + i * 5) // 60:02d}{(45 + i * 5) % 60:02d}"
                day.append([label, price, price + 5, price - 5, price, 100])
            for i in range(60):
                price -= 5
                label = f"{15 + (i * 5) // 60:02d}{(i * 5) % 60:02d}"
                night.append([label, price, price + 5, price - 5, price, 50])
            days[d] = {'date': d, 'contract_month': '202612',
                       'day': day, 'night': night, 'profile': {}}
        mtf = b.build_mtf_structure('2026-12-15',
                                    cache={'days': days, 'unavailable': []})
        self.assertEqual(mtf['status'], 'ok')
        levels = mtf['ladder_levels']
        kinds = {l['kind'] for l in levels}
        self.assertIn('mtf_ma', kinds)
        self.assertIn('mtf_swing', kinds)
        labels = ' '.join(l['label'] for l in levels)
        for token in ('15分MA20', '30分MA20', '60分MA20', '日盤', '夜盤'):
            self.assertIn(token, labels)
        # Card frames unchanged: still 5/15/60 only.
        self.assertEqual(set(mtf['sessions']['day']['frames']),
                         {'5', '15', '60'})

    def test_archive_stars_and_stats_by_stars(self):
        ladder = b.build_level_ladder(_parsed(), mtf_structure=_mtf([
            {'label': '60分MA20（日盤）', 'kind': 'mtf_ma', 'price': 36300}]))
        archived = b._archive_key_levels(ladder)
        self.assertTrue(archived['levels'])
        for lvl in archived['levels']:
            self.assertIn('stars', lvl)
            self.assertIn('band_low', lvl)
            self.assertIn('band_stars', lvl)
        entry = {'key_levels': archived,
                 'outcome': {'status': 'settled',
                             'key_levels_status': 'ok',
                             'key_level_outcomes': [
                                 b._classify_key_level(
                                     l, {'h': 37000, 'l': 35000,
                                         'c': 35800})
                                 for l in archived['levels']]}}
        stats = b._key_level_stats([entry])
        self.assertTrue(stats['by_stars'])
        total = sum(v['n_levels'] for v in stats['by_stars'].values())
        self.assertEqual(total, stats['overall']['n_levels'])
        # MTF source groups measured separately.
        self.assertIn('多週期MA', stats['by_source'])

    def test_template_band_star_wiring(self):
        html = (pathlib.Path(__file__).resolve().parents[1]
                / 'templates' / 'v9-pro-react-template.html') \
            .read_text(encoding='utf-8')
        for token in ('level_ladder?.bands', '關鍵帶', '共振星等',
                      'mtf_ma:"技術面"', '依共振星等', '上方壓力帶',
                      '下方支撐帶'):
            self.assertIn(token, html)


if __name__ == '__main__':
    unittest.main()

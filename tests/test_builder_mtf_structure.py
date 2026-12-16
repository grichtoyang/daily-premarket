"""Phase 2 technical expansion: multi-timeframe structure + Bollinger.

Post-market evidence from cached TX 5m bars (5/15/60m, day/night
separate, rollover-segmented). Evidence only: no Bias/plan impact.
"""
import json
import pathlib
import tempfile
import unittest

from scripts import v9_pro_builder as b


def _bar(label, o, h, l, c, v=10):
    return [label, o, h, l, c, v]


def _series(closes, date="2026-12-15"):
    return [{'date': date, 'label': f"{8 + i // 12:02d}{(i % 12) * 5:02d}",
             'o': c, 'h': c + 5, 'l': c - 5, 'c': c, 'v': 10}
            for i, c in enumerate(closes)]


def _zigzag(peaks, troughs):
    """Bars whose fractal swings hit the given peak/trough sequence."""
    closes = []
    points = []
    for p, t in zip(peaks, troughs):
        points += [p, t]
    for a, bb in zip(points, points[1:]):
        closes += [a + (bb - a) * k / 4 for k in range(4)]
    closes.append(points[-1])
    return _series(closes)


class ResampleTests(unittest.TestCase):
    def test_15m_60m_buckets_never_cross_dates(self):
        day1 = _series([100 + i for i in range(12)], "2026-12-14")
        day2 = _series([200 + i for i in range(12)], "2026-12-15")
        bars15 = b._mtf_resample(day1 + day2, 15)
        self.assertEqual(len(bars15), 8)
        self.assertEqual(bars15[0]['o'], 100)
        self.assertEqual(bars15[0]['c'], 102)
        self.assertEqual(bars15[0]['h'], 107)
        self.assertEqual(bars15[4]['date'], "2026-12-15")
        bars60 = b._mtf_resample(day1 + day2, 60)
        self.assertEqual(len(bars60), 2)
        self.assertEqual(bars60[1]['o'], 200)

    def test_night_chronological_rotation(self):
        bars = [_bar("0000", 1, 1, 1, 1), _bar("0455", 2, 2, 2, 2),
                _bar("1500", 3, 3, 3, 3), _bar("2355", 4, 4, 4, 4)]
        ordered = b._mtf_chronological(bars, 'night')
        self.assertEqual([x[0] for x in ordered],
                         ["1500", "2355", "0000", "0455"])


class StructureTests(unittest.TestCase):
    def test_uptrend_hh_hl(self):
        bars = _zigzag([110, 120, 130], [100, 105, 112])
        result = b._mtf_structure(bars)
        self.assertEqual(result['state'], 'uptrend')

    def test_downtrend_lh_ll(self):
        bars = _zigzag([130, 120, 110], [112, 105, 100])
        result = b._mtf_structure(bars)
        self.assertEqual(result['state'], 'downtrend')

    def test_contracting_range(self):
        bars = _zigzag([130, 125, 120], [100, 105, 110])
        result = b._mtf_structure(bars)
        self.assertEqual(result['state'], 'contracting')

    def test_bos_down_on_close_below_swing_low(self):
        bars = _zigzag([130, 120, 110], [112, 105, 100])
        bars += _series([95, 90])
        result = b._mtf_structure(bars)
        self.assertEqual(result['bos'], 'down')

    def test_insufficient_swings_unavailable(self):
        result = b._mtf_structure(_series([100, 101, 102]))
        self.assertEqual(result['state'], 'unavailable')


class BollingerTests(unittest.TestCase):
    def test_flat_series_zero_bandwidth(self):
        bb = b._mtf_bollinger(_series([100] * 30))
        self.assertEqual(bb['bandwidth_pct'], 0.0)
        self.assertEqual(bb['pct_b'], 0.5)

    def test_squeeze_percentile_low_after_volatile_history(self):
        closes = [100 + (10 if i % 2 else -10) for i in range(40)]
        closes += [100] * 25
        bb = b._mtf_bollinger(_series(closes))
        self.assertLessEqual(bb['bandwidth_percentile'], 20)
        self.assertIn('收縮', bb['state'])

    def test_too_few_bars_none(self):
        self.assertIsNone(b._mtf_bollinger(_series([100] * 10)))


def _cache(days):
    return {'version': 1, 'days': days, 'unavailable': []}


def _day(contract, base=36000, n=60):
    bars = []
    price = base
    for i in range(n):
        price -= 2
        bars.append(_bar(f"{8 + (45 + i * 5) // 60:02d}{(45 + i * 5) % 60:02d}",
                         price + 2, price + 6, price - 6, price, 100))
    night = [_bar(f"{15 + i // 12:02d}{(i % 12) * 5:02d}",
                  price, price + 5, price - 5, price - 1, 50)
             for i in range(60)]
    return {'date': None, 'contract_month': contract,
            'day': bars, 'night': night, 'profile': {}}


class BuildMtfTests(unittest.TestCase):
    def test_rollover_segmentation_excludes_old_contract(self):
        days = {}
        for i in range(5):
            days[f"2026-12-{7 + i:02d}"] = _day("202612", 37000)
        for i in range(5):
            days[f"2026-12-{14 + i:02d}"] = _day("202701", 36000)
        # T0 beyond cache end: latest day <= T0 defines contract.
        result = b.build_mtf_structure("2026-12-18", cache=_cache(days))
        self.assertEqual(result['status'], 'ok')
        self.assertEqual(result['sessions']['day']['contract_month'],
                         "202701")
        self.assertEqual(result['sessions']['day']['segment_start'],
                         "2026-12-14")
        self.assertEqual(result['sessions']['day']['bars_5m'], 300)

    def test_missing_cache_honest_unavailable_frames(self):
        result = b.build_mtf_structure("2026-12-15", cache=_cache({}))
        self.assertEqual(result['status'], 'ok')
        frame = result['sessions']['day']['frames']['60']
        self.assertEqual(frame['status'], 'unavailable')
        self.assertIn('樣本不足', frame['note'])

    def test_archive_state_compact_and_none_when_unavailable(self):
        days = {f"2026-12-{7 + i:02d}": _day("202612", 37000 - i * 100)
                for i in range(6)}
        result = b.build_mtf_structure("2026-12-12", cache=_cache(days))
        state = b._mtf_archive_state(result)
        self.assertIn('alignment', state)
        self.assertIn('5', state['sessions']['day']['frames'])
        self.assertIsNone(b._mtf_archive_state({'status': 'unavailable'}))
        self.assertIsNone(b._mtf_archive_state(None))

    def test_plan_archive_records_mtf_without_backfill(self):
        plan = {'direction': 'short', 'direction_label': '強空',
                'bias': 29, 'anchor': 35788, 'anchor_label': '夜盤收',
                'night_scenario': {}, 'levels': [], 'scenarios': []}
        days = {f"2026-12-{7 + i:02d}": _day("202612", 37000 - i * 100)
                for i in range(6)}
        mtf = b.build_mtf_structure("2026-12-12", cache=_cache(days))
        with tempfile.TemporaryDirectory() as tmp:
            archive = pathlib.Path(tmp) / "plan_history.json"
            # Pre-Phase-2 entry for same date: no mtf field.
            archive.write_text(json.dumps({'version': 1, 'entries': [
                {'date': '2026-12-12', 'direction': 'short',
                 'outcome': None}]}), encoding='utf-8')
            parsed = {'meta': {'t0_date': '2026-12-12'}, 'tx': {'day': {}}}
            b.update_plan_archive(parsed, plan, archive_path=str(archive),
                                  report_dir=tmp, mtf=mtf)
            entry = json.loads(archive.read_text(
                encoding='utf-8'))['entries'][0]
            self.assertIsNone(entry['mtf_structure'])


class TemplateTests(unittest.TestCase):
    def test_mtf_card_rendered_below_plan_card(self):
        # Overview restructure 2026-12-16: evidence cards collapsed by
        # default below the plan card (conclusion -> operation -> evidence).
        template = pathlib.Path(
            "templates/v9-pro-react-template.html").read_text(
                encoding="utf-8")
        self.assertIn("多週期結構（台指期近月", template)
        self.assertIn("證據：多週期結構", template)
        self.assertLess(template.index("p(v9TradePlanCard,{data:e})"),
                        template.index("p(v9MtfCard,{data:e})"))
        self.assertIn("mtf_structure", template)


if __name__ == "__main__":
    unittest.main()

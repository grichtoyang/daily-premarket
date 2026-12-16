"""Key-level touch-outcome measurement (user 2026-12-16).

Classification boundaries, aggregation math, archive idempotency and
old-archive compatibility. Forward-only: entries archived before the
ladder snapshot existed settle as unavailable, never backfilled.
"""
import json
import pathlib
import tempfile
import unittest

import scripts.v9_pro_builder as builder
from scripts.v9_pro_builder import (
    _classify_key_level, _key_level_stats, _settle_plan_entry,
    update_plan_archive)


def _level(price=36000.0, side="resistance", strength="強",
           kinds=("call_wall",)):
    return {"label": "＋".join(kinds), "price": price, "side": side,
            "strength": strength, "plan_trigger": True,
            "sources": [{"label": k, "kind": k, "price": price}
                        for k in kinds]}


def _ladder():
    return {"anchor": 35788.0, "anchor_label": "夜盤收",
            "levels": [
                _level(36600.0, "resistance", "強",
                       ("call_wall", "gamma_wall", "night_high")),
                _level(35981.0, "resistance", "強", ("prev_low",)),
                _level(35771.0, "support", "強", ("flip", "night_low")),
                _level(35500.0, "support", "弱", ("put_wall", "max_pain")),
            ],
            "far_levels": [_level(34000.0, "support", "弱", ("ma20",))]}


def _plan():
    return {"direction": "strong_short", "direction_label": "強空",
            "bias": 29, "anchor": 35788.0, "anchor_label": "夜盤收",
            "night_scenario": {"relation": "agree",
                               "classification": "偏空條件對齊"},
            "levels": [], "scenarios": [
                {"type": "main", "title": "主情境", "direction": "做空",
                 "entry": 35981.0, "stop": 36600.0, "target": 35771.0,
                 "rr": 0.34}]}


def _parsed(t0, day=None):
    return {"meta": {"t0_date": t0},
            "tx": {"day": day or {"o": 35800.0, "h": 36712.0,
                                  "l": 34848.0, "c": 36500.0}}}


class ClassifyTests(unittest.TestCase):
    def test_resistance_untouched_reversed_broken_exact(self):
        lvl = _level(36000.0, "resistance")
        un = _classify_key_level(lvl, {"h": 35900, "l": 35500, "c": 35800})
        self.assertEqual(un["status"], "untouched")
        self.assertEqual(un["overshoot_pts"], -100.0)
        rev = _classify_key_level(lvl, {"h": 36100, "l": 35500, "c": 35900})
        self.assertEqual(rev["status"], "touched_reversed")
        self.assertEqual(rev["overshoot_pts"], 100.0)
        self.assertEqual(rev["close_distance_pts"], -100.0)
        self.assertFalse(rev["pierced"])
        brk = _classify_key_level(lvl, {"h": 36100, "l": 35500, "c": 36050})
        self.assertEqual(brk["status"], "touched_broken")
        exact = _classify_key_level(lvl, {"h": 36000, "l": 35500, "c": 36000})
        self.assertTrue(exact["touched"])
        self.assertEqual(exact["status"], "touched_broken")

    def test_support_mirror_and_pierced_flag(self):
        lvl = _level(35771.0, "support")
        # 2026-12-16 style: pierced far below, recovered by close.
        out = _classify_key_level(lvl, {"h": 36712, "l": 34848, "c": 36500})
        self.assertEqual(out["status"], "touched_reversed")
        self.assertTrue(out["pierced"])  # 923 > 0.5% of 35771
        self.assertEqual(out["overshoot_pts"], 923.0)
        brk = _classify_key_level(lvl, {"h": 36000, "l": 35600, "c": 35700})
        self.assertEqual(brk["status"], "touched_broken")
        self.assertFalse(brk["pierced"])
        un = _classify_key_level(lvl, {"h": 36200, "l": 35800, "c": 36100})
        self.assertEqual(un["status"], "untouched")
        # Exactly 0.5% beyond is not pierced (strict >).
        edge = _classify_key_level(_level(36000.0, "support"),
                                   {"h": 36200, "l": 35820, "c": 36100})
        self.assertFalse(edge["pierced"])

    def test_anchor_side_and_unavailable(self):
        out = _classify_key_level(_level(35788.0, "anchor"),
                                  {"h": 36000, "l": 35500, "c": 35900})
        self.assertEqual(out["status"], "anchor")
        bad = _classify_key_level(_level(None), {"h": 1, "l": 1, "c": 1})
        self.assertEqual(bad["status"], "unavailable")


class StatsTests(unittest.TestCase):
    def test_aggregation_multi_source_and_strength(self):
        entry = {"date": "2026-12-15", "direction": "strong_short",
                 "anchor": 35788.0, "scenarios": _plan()["scenarios"],
                 "key_levels": builder._archive_key_levels(_ladder())}
        entry["outcome"] = _settle_plan_entry(
            entry, "2026-12-16",
            {"o": 35800, "h": 36712, "l": 34848, "c": 36500})
        self.assertEqual(entry["outcome"]["key_levels_status"], "ok")
        self.assertEqual(entry["outcome"]["anchor_close_side"], "above")
        stats = _key_level_stats([entry])
        self.assertEqual(stats["n_days"], 1)
        # All 4 main levels touched; far level excluded.
        self.assertEqual(stats["overall"]["n_levels"], 4)
        self.assertEqual(stats["overall"]["n_touched"], 4)
        # 36600 reversed, 35981 broken+pierced (overshoot 731),
        # 35771 reversed+pierced, 35500 reversed+pierced.
        self.assertEqual(stats["overall"]["reversed"], 3)
        self.assertEqual(stats["overall"]["broken"], 1)
        self.assertEqual(stats["overall"]["pierced"], 3)
        self.assertEqual(stats["overall"]["reversal_rate"], 75.0)
        # Call+Gamma wall dedupe into one 選擇權牆 count for 36600,
        # plus put_wall level = 2.
        self.assertEqual(stats["by_source"]["選擇權牆"]["n_levels"], 2)
        self.assertEqual(stats["by_source"]["夜盤高/低"]["n_levels"], 2)
        self.assertEqual(stats["by_source"]["Max Pain"]["n_levels"], 1)
        self.assertEqual(stats["by_strength"]["強"]["n_levels"], 3)
        self.assertEqual(stats["by_strength"]["弱"]["n_levels"], 1)
        self.assertIn("樣本累積中", stats["caveat"])

    def test_old_entry_unavailable_not_measured(self):
        entry = {"date": "2026-12-11", "direction": "weak_short",
                 "anchor": 37301.0, "scenarios": _plan()["scenarios"]}
        entry["outcome"] = _settle_plan_entry(
            entry, "2026-12-14",
            {"o": 37600, "h": 37829, "l": 36987, "c": 37066})
        self.assertEqual(entry["outcome"]["key_levels_status"],
                         "unavailable")
        self.assertEqual(entry["outcome"]["key_level_outcomes"], [])
        stats = _key_level_stats([entry])
        self.assertEqual(stats["n_days"], 0)
        self.assertEqual(stats["overall"]["n_levels"], 0)


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self._orig = builder._is_trading_day_iso
        builder._is_trading_day_iso = lambda iso: True

    def tearDown(self):
        builder._is_trading_day_iso = self._orig

    def test_archive_settle_and_idempotent_rebuild(self):
        with tempfile.TemporaryDirectory() as td:
            path = str(pathlib.Path(td) / "plan_history.json")
            review = update_plan_archive(_parsed("2026-12-15"), _plan(),
                                         path, td, ladder=_ladder())
            self.assertEqual(review["key_level_stats"]["n_days"], 0)
            saved = json.loads(pathlib.Path(path).read_text())
            entry = saved["entries"][0]
            self.assertEqual(entry["key_levels"]["max_pain"], 35500.0)
            self.assertEqual(len(entry["key_levels"]["levels"]), 4)
            # Next day build settles it with level outcomes.
            review = update_plan_archive(
                _parsed("2026-12-16"), _plan(), path, td, ladder=_ladder())
            saved = json.loads(pathlib.Path(path).read_text())
            settled = saved["entries"][0]
            self.assertEqual(settled["outcome"]["key_levels_status"], "ok")
            self.assertEqual(
                len(settled["outcome"]["key_level_outcomes"]), 4)
            self.assertEqual(review["key_level_stats"]["n_days"], 1)
            recent = {r["date"]: r for r in review["recent"]}
            self.assertEqual(
                recent["2026-12-15"]["key_levels_summary"]["touched"], 4)
            # Same-day rebuild of settled date preserves outcome+ladder.
            update_plan_archive(_parsed("2026-12-15"), _plan(),
                                path, td, ladder=_ladder())
            saved = json.loads(pathlib.Path(path).read_text())
            again = [e for e in saved["entries"]
                     if e["date"] == "2026-12-15"][0]
            self.assertEqual(again["outcome"]["status"], "settled")
            self.assertIsNotNone(again["key_levels"])

    def test_preexisting_entry_never_backfilled(self):
        with tempfile.TemporaryDirectory() as td:
            path = pathlib.Path(td) / "plan_history.json"
            old = {"version": 1, "entries": [
                {"date": "2026-12-15", "direction": "strong_short",
                 "direction_label": "強空", "bias": 29, "anchor": 35788.0,
                 "levels": [], "scenarios": _plan()["scenarios"],
                 "outcome": None}]}
            path.write_text(json.dumps(old))
            # Rebuild same date WITH ladder available: still no backfill.
            update_plan_archive(_parsed("2026-12-15"), _plan(),
                                str(path), td, ladder=_ladder())
            saved = json.loads(path.read_text())
            self.assertIsNone(saved["entries"][0]["key_levels"])
            review = update_plan_archive(
                _parsed("2026-12-16"), _plan(), str(path), td,
                ladder=_ladder())
            saved = json.loads(path.read_text())
            self.assertEqual(
                saved["entries"][0]["outcome"]["key_levels_status"],
                "unavailable")
            self.assertEqual(review["key_level_stats"]["n_days"], 0)


if __name__ == "__main__":
    unittest.main()

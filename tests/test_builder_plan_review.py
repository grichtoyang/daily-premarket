"""Phase 5 forward plan-vs-actual review loop.

Archive idempotency, adjacency-gated settlement (ambiguous/gap cases),
stats aggregation with bounds, and failure safety. Calendar is pinned via
the builder override hook; no network, no repo writes (temp dirs only).
"""
import json
import pathlib
import tempfile
import unittest

import scripts.v9_pro_builder as builder
from scripts.v9_pro_builder import (
    _plan_review_stats, _settle_scenario, update_plan_archive)


def _plan(direction="weak_short", label="弱空", relation="conflict"):
    return {
        "direction": direction, "direction_label": label, "bias": 36,
        "anchor": 37301.0, "anchor_label": "夜盤收",
        "night_scenario": {"relation": relation,
                           "classification": "偏多條件對齊"},
        "levels": [{"label": "夜盤高", "price": 37499.0,
                    "side": "resistance", "strength": "強"}],
        "scenarios": [
            {"type": "main", "title": "主情境", "direction": "做空",
             "entry": 37499.0, "stop": 37759.0, "target": 36900.0,
             "rr": 2.31},
            {"type": "breakdown", "title": "跌破情境", "direction": "做空",
             "entry": 36900.0, "stop": 37301.0, "target": 36600.0,
             "rr": 0.75},
            {"type": "invalidation", "title": "失效", "direction": "觀望",
             "entry": None, "stop": None, "target": None, "rr": None},
        ],
    }


def _parsed(t0, day=None):
    return {"meta": {"t0_date": t0},
            "tx": {"day": day or {"o": 37000.0, "h": 37100.0,
                                  "l": 36800.0, "c": 36950.0}}}


class SettleScenarioTests(unittest.TestCase):
    def test_main_short_target_stop_ambiguous_close(self):
        scen = _plan()["scenarios"][0]
        target = _settle_scenario(
            scen, {"o": 37500, "h": 37600, "l": 36850, "c": 37000})
        self.assertEqual(target["status"], "target")
        self.assertEqual(target["points_conservative"], 599.0)
        stop = _settle_scenario(
            scen, {"o": 37500, "h": 37800, "l": 37400, "c": 37700})
        self.assertEqual(stop["status"], "stop")
        self.assertEqual(stop["points_conservative"], -260.0)
        amb = _settle_scenario(
            scen, {"o": 37500, "h": 37800, "l": 36850, "c": 37000})
        self.assertEqual(amb["status"], "ambiguous")
        self.assertEqual(amb["points_conservative"], -260.0)
        self.assertEqual(amb["points_optimistic"], 599.0)
        close = _settle_scenario(
            scen, {"o": 37500, "h": 37600, "l": 37100, "c": 37200})
        self.assertEqual(close["status"], "close")
        self.assertEqual(close["points_conservative"], 299.0)

    def test_not_triggered_and_breakdown_trigger(self):
        main, breakdown = _plan()["scenarios"][:2]
        ohlc = {"o": 37200, "h": 37400, "l": 37100, "c": 37300}
        self.assertEqual(_settle_scenario(main, ohlc)["status"],
                         "not_triggered")
        self.assertEqual(_settle_scenario(breakdown, ohlc)["status"],
                         "not_triggered")
        hit = _settle_scenario(
            breakdown, {"o": 37000, "h": 37100, "l": 36500, "c": 36700})
        self.assertTrue(hit["triggered"])
        self.assertEqual(hit["status"], "target")
        self.assertEqual(hit["points_conservative"], 300.0)

    def test_gap_through_stop_flagged(self):
        scen = _plan()["scenarios"][0]
        out = _settle_scenario(
            scen, {"o": 37900, "h": 38000, "l": 37600, "c": 37700})
        self.assertEqual(out["status"], "stop")
        self.assertTrue(out["gap_through_stop"])


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        self._saved = builder._CALENDAR_CLOSED_OVERRIDE
        # 2026-12-25 (Fri) closed; 12/11 Fri -> next session 12/14 Mon.
        builder._CALENDAR_CLOSED_OVERRIDE = {2026: {"2026-12-25"}}
        self.tmp = tempfile.TemporaryDirectory()
        self.archive = str(pathlib.Path(self.tmp.name) / "plan_history.json")
        self.reports = str(pathlib.Path(self.tmp.name) / "data_reports")
        pathlib.Path(self.reports).mkdir()

    def tearDown(self):
        builder._CALENDAR_CLOSED_OVERRIDE = self._saved
        self.tmp.cleanup()

    def _update(self, t0, plan=None, day=None):
        return update_plan_archive(_parsed(t0, day), plan or _plan(),
                                   archive_path=self.archive,
                                   report_dir=self.reports)

    def test_archive_then_settle_next_session(self):
        review = self._update("2026-12-11")
        self.assertEqual((review["total"], review["settled"]), (1, 0))
        self.assertEqual(review["recent"][0]["status"], "pending")
        # Next build (Mon 12/14) settles Fri plan with Mon TX day OHLC:
        # high 37600 triggers main short, low 36850 reaches target.
        review = self._update(
            "2026-12-14",
            day={"o": 37400.0, "h": 37600.0, "l": 36850.0, "c": 37000.0})
        self.assertEqual((review["total"], review["settled"]), (2, 1))
        settled = [r for r in review["recent"]
                   if r["status"] == "settled"][0]
        self.assertEqual(settled["date"], "2026-12-11")
        self.assertEqual(settled["session_date"], "2026-12-14")
        self.assertEqual(settled["main_status"], "target")
        self.assertEqual(settled["points_conservative"], 599.0)
        self.assertTrue(settled["direction_hit"])  # close < anchor
        stats = review["stats_by_bucket"]["weak_short"]
        self.assertEqual(stats["n_settled"], 1)
        self.assertEqual(stats["ev_per_triggered_day"], [599.0, 599.0])
        self.assertIn("conflict", review["stats_by_night"])

    def test_rebuild_same_date_idempotent_preserves_outcome(self):
        self._update("2026-12-11")
        self._update("2026-12-14",
                     day={"o": 37400.0, "h": 37600.0, "l": 36850.0,
                          "c": 37000.0})
        # Rebuilding 12/11 (historical) must not duplicate or unsettle.
        review = self._update("2026-12-11")
        self.assertEqual(review["total"], 2)
        entry = [r for r in review["recent"]
                 if r["date"] == "2026-12-11"][0]
        self.assertEqual(entry["status"], "settled")
        self.assertEqual(entry["main_status"], "target")
        # And rebuilding 12/14 again settles nothing twice.
        review = self._update("2026-12-14")
        self.assertEqual((review["total"], review["settled"]), (2, 1))

    def test_gap_missing_next_report_stays_pending(self):
        self._update("2026-12-11")
        # Build jumps to Wed 12/16; Mon 12/14 report absent from repo:
        # must NOT settle Fri plan with Wed OHLC.
        review = self._update(
            "2026-12-16",
            day={"o": 36000.0, "h": 36100.0, "l": 35500.0, "c": 35600.0})
        entry = [r for r in review["recent"]
                 if r["date"] == "2026-12-11"][0]
        self.assertEqual(entry["status"], "pending")
        self.assertIn("2026-12-14", entry["reason"])

    def test_calendar_unknown_stays_pending(self):
        builder._CALENDAR_CLOSED_OVERRIDE = {2026: None}
        self._update("2026-12-11")
        review = self._update("2026-12-14")
        entry = [r for r in review["recent"]
                 if r["date"] == "2026-12-11"][0]
        self.assertEqual(entry["status"], "pending")
        self.assertIn("日曆", entry["reason"])

    def test_corrupt_archive_rebuilt_with_note(self):
        pathlib.Path(self.archive).write_text("{broken", encoding="utf-8")
        review = self._update("2026-12-11")
        self.assertEqual(review["total"], 1)
        self.assertIn("讀取失敗", review["note"])
        data = json.loads(pathlib.Path(self.archive).read_text(
            encoding="utf-8"))
        self.assertEqual(data["entries"][0]["source"], "forward")

    def test_save_failure_reported_not_raised(self):
        bad = str(pathlib.Path(self.tmp.name) / "nope" / "x.json")
        # Parent creation succeeds normally; force failure via file-as-dir.
        blocker = pathlib.Path(self.tmp.name) / "blocker"
        blocker.write_text("x", encoding="utf-8")
        bad = str(blocker / "plan_history.json")
        review = update_plan_archive(_parsed("2026-12-11"), _plan(),
                                     archive_path=bad,
                                     report_dir=self.reports)
        self.assertEqual(review["status"], "save_failed")
        self.assertEqual(review["total"], 1)


class StatsTests(unittest.TestCase):
    def test_stats_bounds_and_counts(self):
        def entry(status, cons, opt, hit, relation="agree"):
            return {"direction": "weak_short", "night_relation": relation,
                    "outcome": {"status": "settled", "main_status": status,
                                "main_triggered": status != "not_triggered",
                                "points_conservative": cons,
                                "points_optimistic": opt,
                                "direction_hit": hit}}
        entries = [entry("target", 599, 599, True),
                   entry("ambiguous", -260, 599, False),
                   entry("not_triggered", 0, 0, True),
                   {"direction": "weak_short", "night_relation": "agree",
                    "outcome": {"status": "pending"}}]
        stats = _plan_review_stats(entries, "direction")["weak_short"]
        self.assertEqual(stats["n_settled"], 3)
        self.assertEqual(stats["n_triggered"], 2)
        self.assertEqual(stats["ambiguous"], 1)
        self.assertEqual(stats["direction_hit"], 2)
        self.assertEqual(stats["ev_per_triggered_day"], [169.5, 599.0])
        self.assertEqual(stats["ev_per_settled_day"], [113.0, 399.3])


if __name__ == "__main__":
    unittest.main()

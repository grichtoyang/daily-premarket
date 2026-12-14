"""History label adjacency gate + non-trading-day ingestion guard.

Regression for the 2026-12-12 Bias calibration findings: next_day_pct
meant "return to the next available report's close", so labels spanning
report gaps covered 2/5/8 sessions (2026-11-30 labeled -5.45% over 8
sessions; true next day +1.02%), and a duplicate report (2026-10-23)
entered the history DB. Labeling is now gated on TWSE trading-day
adjacency (src/t0.py calendar); calendar unavailable means labels stay
NULL (honest missing) while ingestion proceeds. 2026-10-23 turned out to
be an official trading day with no market data (unscheduled no-trade
day), so seeding also skips suspect duplicates: exact-equal close plus
missing/identical open/high/low vs the previous kept report.
"""
import pathlib
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from scripts import v9_pro_builder as builder


# Fixture calendar: 2026-10-26 (Mon) and 2026-12-25 (Fri) are TWSE
# closures; every other weekday in the fixtures is a trading day.
FIXTURE_CLOSED = {2026: {"2026-10-26", "2026-12-25"}}


class _StubAnalyzer:
    def __init__(self, parsed, tech):
        self.signals = {
            "spot_close": parsed["spot"]["close"], "spot_pct": 0.5,
            "foreign": -10.0, "foreign_futures": -100.0, "pcr": 0.5,
            "gex": 1.0, "put_wall": 30000, "vix": 20.0,
        }

    def calculate_bias(self, *args, **kwargs):
        return 50, None, None


def _stub_parse(path, spots=None):
    stamp = pathlib.Path(path).stem.rsplit("_", 1)[1]  # YYYYMMDD
    iso = f"{stamp[:4]}-{stamp[4:6]}-{stamp[6:]}"
    if spots is not None and stamp in spots:
        spot = dict(spots[stamp])
    else:
        # Distinct close/open per date: identical closes with no open
        # would (correctly) trip the suspect-duplicate guard.
        close = 100.0 + int(stamp[6:])
        spot = {"open": close - 1.0, "high": close + 1.0,
                "low": close - 2.0, "close": close}
    return {"meta": {"t0_date": iso}, "spot": spot}


class HistoryLabelGateTests(unittest.TestCase):
    def setUp(self):
        self._saved_override = builder._CALENDAR_CLOSED_OVERRIDE
        builder._CALENDAR_CLOSED_OVERRIDE = {
            year: set(days) for year, days in FIXTURE_CLOSED.items()
        }
        self._tmp = tempfile.TemporaryDirectory()
        self.db = str(pathlib.Path(self._tmp.name) / "history.db")

    def tearDown(self):
        builder._CALENDAR_CLOSED_OVERRIDE = self._saved_override
        self._tmp.cleanup()

    def _rows(self):
        conn = sqlite3.connect(self.db)
        try:
            return conn.execute(
                "SELECT date,next_day_pct FROM v9_pro_history ORDER BY date"
            ).fetchall()
        finally:
            conn.close()

    def _insert_rows(self, closes_by_date):
        conn = builder.init_db(self.db)
        self.assertIsNotNone(conn)
        for day, close in closes_by_date.items():
            conn.execute(
                "INSERT INTO v9_pro_history (date,spot_close) VALUES (?,?)",
                (day, close))
        conn.commit()
        conn.close()

    # --- update_next_day_pct (daily path) ---

    def test_update_adjacent_trading_day_writes_label(self):
        self.assertTrue(builder.save_today_to_db(
            50, {"spot_close": 100.0}, {}, "20261027", self.db))
        self.assertTrue(builder.update_next_day_pct("20261028", 102.0, self.db))
        rows = self._rows()
        self.assertEqual(rows[0][0], "2026-10-27")
        self.assertAlmostEqual(rows[0][1], 2.0)

    def test_update_across_weekend_is_adjacent(self):
        # Fri 2026-12-11 -> Mon 2026-12-14 is the next trading day.
        self.assertTrue(builder.save_today_to_db(
            50, {"spot_close": 100.0}, {}, "20261211", self.db))
        self.assertTrue(builder.update_next_day_pct("20261214", 99.0, self.db))
        self.assertAlmostEqual(self._rows()[0][1], -1.0)

    def test_update_across_report_gap_leaves_null(self):
        # The 2026-11-30 -> 12-10 case: 8 sessions, must not be labeled.
        self.assertTrue(builder.save_today_to_db(
            50, {"spot_close": 100.0}, {}, "20261130", self.db))
        self.assertFalse(builder.update_next_day_pct("20261210", 90.0, self.db))
        self.assertIsNone(self._rows()[0][1])

    def test_gate_reports_session_gap(self):
        allowed, reason = builder._next_day_label_gate("2026-11-30", "2026-12-10")
        self.assertFalse(allowed)
        self.assertIn("8 sessions", reason)
        allowed, _ = builder._next_day_label_gate("2026-10-23", "2026-10-27")
        self.assertTrue(allowed)  # weekend + 10-26 closure in between

    # --- label_seeded_next_day_returns (seeding path) ---

    def test_seeded_gap_pair_stays_null_adjacent_pairs_labeled(self):
        closes = {"2026-11-26": 100.0, "2026-11-27": 102.0,
                  "2026-11-30": 101.0, "2026-12-10": 105.0}
        self._insert_rows(closes)
        labeled = builder.label_seeded_next_day_returns(closes, self.db)
        self.assertEqual(labeled, 2)
        rows = dict(self._rows())
        self.assertAlmostEqual(rows["2026-11-26"], 2.0)
        self.assertAlmostEqual(rows["2026-11-27"], (101.0 - 102.0) / 102.0 * 100)
        self.assertIsNone(rows["2026-11-30"])  # gap to 12-10
        self.assertIsNone(rows["2026-12-10"])  # latest row

    def test_seeded_adjacent_across_holiday_labeled(self):
        closes = {"2026-10-23": 100.0, "2026-10-27": 102.0}
        self._insert_rows(closes)
        self.assertEqual(
            builder.label_seeded_next_day_returns(closes, self.db), 1)
        self.assertAlmostEqual(dict(self._rows())["2026-10-23"], 2.0)

    # --- non-trading-day ingestion guard ---

    def test_save_today_rejects_confirmed_non_trading_day(self):
        self.assertFalse(builder.save_today_to_db(
            50, {"spot_close": 100.0}, {}, "20261026", self.db))
        conn = builder.init_db(self.db)
        count = conn.execute("SELECT COUNT(*) FROM v9_pro_history").fetchone()[0]
        conn.close()
        self.assertEqual(count, 0)

    def _seed_stubbed(self, report_dates, as_of, spots=None):
        report_dir = pathlib.Path(self._tmp.name) / "reports"
        report_dir.mkdir(exist_ok=True)
        for stamp in report_dates:
            (report_dir / f"DATA_REPORT_{stamp}.md").write_text(
                "stub", encoding="utf-8")
        tech = {"rsi": 50.0, "macd": 0.0, "k": 50.0, "d": 50.0}
        with patch.object(builder, "parse_data_report",
                          lambda path: _stub_parse(path, spots)), \
                patch.object(builder, "fetch_technical_indicators_with_fallback",
                             lambda t0, **kw: tech), \
                patch.object(builder, "V9Analyzer", _StubAnalyzer):
            builder.seed_correlation_history_for_dashboard(
                as_of, report_dir=str(report_dir), db_path=self.db, lookback=60)

    def test_seeding_skips_non_trading_day_report(self):
        self._seed_stubbed(
            ["20261023", "20261026", "20261027", "20261028"], "20261028")
        rows = self._rows()
        self.assertEqual([r[0] for r in rows],
                         ["2026-10-23", "2026-10-27", "2026-10-28"])
        # 10-23 -> 10-27 is adjacent (weekend + closure); labels written.
        self.assertIsNotNone(rows[0][1])
        self.assertIsNotNone(rows[1][1])
        self.assertIsNone(rows[2][1])

    # --- suspect-duplicate ingestion guard ---

    _REAL_1022 = {"open": 99.0, "high": 101.0, "low": 98.0, "close": 100.0}

    def test_seeding_skips_duplicate_close_equal_open_unavailable(self):
        # The 2026-10-23 shape: close identical to 10/22, O/H/L missing.
        spots = {
            "20261022": dict(self._REAL_1022),
            "20261023": {"open": None, "high": None, "low": None,
                         "close": 100.0},
            "20261027": {"open": 101.0, "high": 103.0, "low": 100.5,
                         "close": 102.0},
        }
        self._seed_stubbed(["20261022", "20261023", "20261027"],
                           "20261027", spots=spots)
        rows = self._rows()
        self.assertEqual([r[0] for r in rows], ["2026-10-22", "2026-10-27"])
        # Accepted consequence: prev_trading_day(10/27)=10/23 on the
        # calendar, so the adjacency gate leaves 10/22's label NULL
        # (honest missing) instead of writing the 10/27 return.
        self.assertIsNone(rows[0][1])

    def test_seeding_keeps_legit_flat_close(self):
        # Close equal to the cent but open present and differing: a real
        # flat day, must be kept and labeled 0.0.
        spots = {
            "20261022": dict(self._REAL_1022),
            "20261023": {"open": 101.0, "high": 102.0, "low": 99.0,
                         "close": 100.0},
        }
        self._seed_stubbed(["20261022", "20261023"], "20261023", spots=spots)
        rows = self._rows()
        self.assertEqual([r[0] for r in rows], ["2026-10-22", "2026-10-23"])
        self.assertAlmostEqual(rows[0][1], 0.0)

    def test_seeding_skips_duplicate_full_ohlc_equal(self):
        spots = {
            "20261022": dict(self._REAL_1022),
            "20261023": dict(self._REAL_1022),
            "20261027": {"open": 101.0, "high": 103.0, "low": 100.5,
                         "close": 102.0},
        }
        self._seed_stubbed(["20261022", "20261023", "20261027"],
                           "20261027", spots=spots)
        self.assertEqual([r[0] for r in self._rows()],
                         ["2026-10-22", "2026-10-27"])

    def test_seeding_keeps_differing_close_even_if_open_unavailable(self):
        spots = {
            "20261022": dict(self._REAL_1022),
            "20261023": {"open": None, "high": None, "low": None,
                         "close": 101.0},
        }
        self._seed_stubbed(["20261022", "20261023"], "20261023", spots=spots)
        self.assertEqual([r[0] for r in self._rows()],
                         ["2026-10-22", "2026-10-23"])

    def test_seeding_first_report_never_duplicate(self):
        spots = {"20261022": {"open": None, "high": None, "low": None,
                              "close": 100.0}}
        self._seed_stubbed(["20261022"], "20261022", spots=spots)
        self.assertEqual([r[0] for r in self._rows()], ["2026-10-22"])

    def test_duplicate_rule_boundary_open_equal_high_differs_kept(self):
        # Close and open equal but high differs: not all-equal O/H/L and
        # open is present, so the rule keeps it.
        suspect, _ = builder._suspect_duplicate_spot(
            {"open": 99.0, "high": 102.0, "low": 98.0, "close": 100.0},
            dict(self._REAL_1022))
        self.assertFalse(suspect)

    # --- calendar unavailable ---

    def test_calendar_unavailable_skips_labeling_without_raising(self):
        builder._CALENDAR_CLOSED_OVERRIDE = {2026: None}
        # Ingestion proceeds (unknown calendar must not drop data)...
        self.assertTrue(builder.save_today_to_db(
            50, {"spot_close": 100.0}, {}, "20261027", self.db))
        # ...but labeling is skipped even for adjacent dates.
        self.assertFalse(builder.update_next_day_pct("20261028", 102.0, self.db))
        self.assertIsNone(self._rows()[0][1])
        closes = {"2026-10-27": 100.0, "2026-10-28": 102.0}
        self.assertEqual(
            builder.label_seeded_next_day_returns(closes, self.db), 0)
        self.assertIsNone(self._rows()[0][1])

    def test_calendar_unavailable_seeding_keeps_reports(self):
        builder._CALENDAR_CLOSED_OVERRIDE = {2026: None}
        self._seed_stubbed(["20261026", "20261027"], "20261027")
        rows = self._rows()
        self.assertEqual([r[0] for r in rows], ["2026-10-26", "2026-10-27"])
        self.assertTrue(all(r[1] is None for r in rows))

    # --- dead factor_performance schema ---

    def test_factor_performance_table_absent_and_dropped(self):
        conn = builder.init_db(self.db)
        tables = {r[0] for r in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'")}
        conn.close()
        self.assertNotIn("factor_performance", tables)
        # A DB created before the removal loses the dead table on init.
        conn = sqlite3.connect(self.db)
        conn.execute("CREATE TABLE factor_performance (factor TEXT PRIMARY KEY)")
        conn.commit()
        conn.close()
        conn = builder.init_db(self.db)
        tables = {r[0] for r in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'")}
        conn.close()
        self.assertNotIn("factor_performance", tables)


if __name__ == "__main__":
    unittest.main()

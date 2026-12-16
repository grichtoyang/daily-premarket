"""Phase 3: multi-day institutional/OI series + settlement countdown."""
import importlib.util
import pathlib
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location(
    "v9_builder", ROOT / "scripts" / "v9_pro_builder.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


def fake_parsed(close, foreign, oi, basis=10.0, prem=0.03, sbl_scope="上市+上櫃"):
    return {
        "meta": {"t0_date": ""},
        "spot": {"close": close, "open": close - 10, "high": close + 20,
                 "low": close - 20},
        "inst": {"foreign": foreign, "trust": 5.0, "dealer": -2.0,
                 "all": (foreign + 3.0) if foreign is not None else None},
        "futures": {"foreign_oi": oi, "top10": 100.0,
                    "contract_month": "202612"},
        "margin": {"finance": 5000.0, "finance_diff": -10.0, "short": 200000.0,
                   "ratio": 160.0, "borrowed_sell": 19000000.0,
                   "borrowed_sell_diff": 1000.0,
                   "borrowed_sell_diff_scope": sbl_scope},
        "options": {"pcr": 0.5, "maxPain": 37400.0,
                    "expiry_code": "202612F2",
                    "gamma_expiry_date": "2026-12-16"},
        "tx": {"day": {"basis": basis, "prem": prem}},
    }


class SeriesFixtureTest(unittest.TestCase):
    def setUp(self):
        self._saved = builder._CALENDAR_CLOSED_OVERRIDE
        # 2026-12-25 closed; fixture dates otherwise trading days.
        builder._CALENDAR_CLOSED_OVERRIDE = {2026: {"2026-12-25"}}
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = pathlib.Path(self.tmp.name)
        # date -> parsed fixture
        self.fixtures = {
            "20261207": fake_parsed(37000, -100.0, -90000.0),
            "20261208": fake_parsed(37100, -200.0, -91000.0),
            # 12-09 report missing (gap), 12-10/11 sell streak of 2 only
            "20261210": fake_parsed(36900, -50.0, -92000.0,
                                    basis=3512.11, prem=9.54),
            "20261211": fake_parsed(36814, -501.9, -96653.0,
                                    sbl_scope="上櫃（上市 TWT93U 未取得）"),
            # suspect duplicate of 12-11 (same close, OHL missing)
            "20261214": None,
        }
        dup = fake_parsed(36814, -1.0, -1.0)
        dup["spot"] = {"close": 36814, "open": None, "high": None, "low": None}
        self.fixtures["20261214"] = dup
        for date in self.fixtures:
            (self.dir / f"DATA_REPORT_{date}.md").write_text("x", encoding="utf-8")

    def tearDown(self):
        builder._CALENDAR_CLOSED_OVERRIDE = self._saved
        self.tmp.cleanup()

    def parse_fn(self, path):
        date = path.name[len("DATA_REPORT_"):-3]
        return self.fixtures[date]

    def test_series_gaps_streak_and_exclusions(self):
        s = builder.build_institutional_series(
            "2026-12-14", report_dir=str(self.dir), parse_fn=self.parse_fn)
        dates = [r["date"] for r in s["rows"]]
        self.assertEqual(dates, ["2026-12-07", "2026-12-08",
                                 "2026-12-10", "2026-12-11"])
        self.assertEqual(s["excluded"]["suspect_duplicate"], ["2026-12-14"])
        self.assertEqual(s["excluded"]["implausible_basis"], 1)
        self.assertEqual(s["excluded"]["partial_scope_sbl"], 1)
        # Implausible basis and partial-scope SBL become gaps, not values.
        self.assertIsNone(s["rows"][2]["basis"])
        self.assertIsNone(s["rows"][3]["sbl_sold_balance"])
        # OI change across the 12-08 -> 12-10 gap is None (not adjacent).
        self.assertIsNone(s["rows"][2]["foreign_fut_oi_change"])
        self.assertEqual(s["rows"][3]["foreign_fut_oi_change"], -4653.0)
        facts = "；".join(s["facts"])
        # Streak breaks across gap: 2 days, not 4.
        self.assertIn("外資現貨連續2日賣超", facts)
        self.assertIn("報告缺口", facts)
        self.assertIn("外資現貨近4日累計-851.9億元", facts)

    def test_missing_history_degrades(self):
        s = builder.build_institutional_series(
            "2026-12-07", report_dir=str(self.dir), parse_fn=self.parse_fn)
        self.assertEqual(len(s["rows"]), 1)
        self.assertIn("unavailable", s["note"])


class SettlementTest(unittest.TestCase):
    def setUp(self):
        self._saved = builder._CALENDAR_CLOSED_OVERRIDE

    def tearDown(self):
        builder._CALENDAR_CLOSED_OVERRIDE = self._saved

    def test_third_wednesday_and_countdown(self):
        builder._CALENDAR_CLOSED_OVERRIDE = {2026: {"2026-12-25"}}
        info = builder.build_settlement_info(
            fake_parsed(36814, -1.0, -1.0), "2026-12-11", anchor=37301)
        self.assertEqual(info["settlement_date"], "2026-12-16")
        self.assertEqual(info["trading_days"], 3)
        self.assertEqual(info["max_pain_dist_pts"], 99)
        self.assertIn("202612F2", info["text"])

    def test_holiday_shift_forward(self):
        # Third Wednesday 2026-12-16 closed -> settle next trading day.
        builder._CALENDAR_CLOSED_OVERRIDE = {2026: {"2026-12-16"}}
        info = builder.build_settlement_info(
            fake_parsed(36814, -1.0, -1.0), "2026-12-11", anchor=37301)
        self.assertEqual(info["settlement_date"], "2026-12-17")
        self.assertTrue(info["adjusted"])

    def test_calendar_unknown_flagged_not_guessed(self):
        builder._CALENDAR_CLOSED_OVERRIDE = {}
        info = builder.build_settlement_info(
            fake_parsed(36814, -1.0, -1.0), "2026-12-11", anchor=37301)
        self.assertTrue(info["calendar_unknown"])
        self.assertIsNone(info["trading_days"])

    def test_next_session_is_settlement_day_label(self):
        # 20261215 instance: T0=12/15, settlement 12/16 is the upcoming
        # (plan) session -> labelled 今日月結算， not 距今1個交易日.
        builder._CALENDAR_CLOSED_OVERRIDE = {2026: {"2026-12-25"}}
        info = builder.build_settlement_info(
            fake_parsed(36814, -1.0, -1.0), "2026-12-15", anchor=35788)
        self.assertEqual(info["status"], "next_session")
        self.assertEqual(info["trading_days"], 1)
        self.assertEqual(info["sessions_from_next_session"], 0)
        self.assertEqual(info["next_session_date"], "2026-12-16")
        self.assertIn("今日（2026-12-16）月結算", info["text"])
        self.assertNotIn("距今", info["text"])

    def test_t0_is_settlement_day(self):
        builder._CALENDAR_CLOSED_OVERRIDE = {2026: {"2026-12-25"}}
        info = builder.build_settlement_info(
            fake_parsed(36814, -1.0, -1.0), "2026-12-16", anchor=35788)
        self.assertEqual(info["status"], "today")
        self.assertEqual(info["trading_days"], 0)
        self.assertIn("即T0當日結算", info["text"])

    def test_upcoming_label_states_t0_basis(self):
        builder._CALENDAR_CLOSED_OVERRIDE = {2026: {"2026-12-25"}}
        info = builder.build_settlement_info(
            fake_parsed(36814, -1.0, -1.0), "2026-12-11", anchor=37301)
        self.assertEqual(info["status"], "upcoming")
        self.assertEqual(info["sessions_from_next_session"], 2)
        self.assertEqual(info["next_session_date"], "2026-12-14")
        self.assertIn("距結算3個交易日（自T0起算", info["text"])

    def test_past_settlement(self):
        builder._CALENDAR_CLOSED_OVERRIDE = {2026: {"2026-12-25"}}
        info = builder.build_settlement_info(
            fake_parsed(36814, -1.0, -1.0), "2026-12-17", anchor=35788)
        self.assertEqual(info["status"], "past")
        self.assertIn("已過", info["text"])

    def test_missing_contract_month_unavailable(self):
        parsed = fake_parsed(36814, -1.0, -1.0)
        parsed["futures"]["contract_month"] = None
        info = builder.build_settlement_info(parsed, "2026-12-11")
        self.assertEqual(info["status"], "unavailable")
        self.assertIsNone(info["settlement_date"])


class RealReportTest(unittest.TestCase):
    def test_expiry_fields_and_series_20261211(self):
        parsed = builder.parse_data_report(
            ROOT / "data_reports" / "DATA_REPORT_20261211.md")
        self.assertEqual(parsed["futures"]["contract_month"], "202612")
        self.assertEqual(parsed["options"]["expiry_code"], "202612F2")
        self.assertEqual(parsed["options"]["gamma_expiry_date"], "2026-12-16")
        s = builder.build_institutional_series(
            "2026-12-11", report_dir=str(ROOT / "data_reports"),
            current_parsed=parsed)
        self.assertEqual(len(s["rows"]), 20)
        self.assertEqual(s["rows"][-1]["foreign_spot"], -501.9)
        self.assertIn("2026-10-23", s["excluded"]["suspect_duplicate"])
        self.assertGreaterEqual(s["excluded"]["implausible_basis"], 1)
        facts = "；".join(s["facts"])
        self.assertIn("外資現貨連續2日賣超", facts)
        self.assertIn("空單回補", facts)


if __name__ == "__main__":
    unittest.main()

"""Phase 1 technical expansion: TAIFEX tick pipeline + volume profile.

Post-market TX near-month analysis (user 2026-12-16): official daily
tick file -> 5m bars cache + prev-day POC/value-area/VWAP ladder
levels (evidence-only) + Fib extension. Failure = honest unavailable.
"""
import io
import json
import pathlib
import tempfile
import unittest
import zipfile

from scripts import v9_pro_builder as b


def _tick_zip(rows):
    """rows: (date, product, month, time, price, qty_b_plus_s)."""
    lines = ["成交日期,商品代號,到期月份(週別),成交時間,成交價格,"
             "成交數量(B+S),近月價格,遠月價格,開盤集合競價 "]
    for r in rows:
        lines.append(",".join(str(x) for x in r) + ",-,-,")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr("Daily_test.csv",
                   "\n".join(lines).encode("big5"))
    return buf.getvalue()


def _fixture_zip():
    rows = []
    # Night session (prev evening + after midnight), near month 202612.
    rows += [
        (20261214, "TX    ", "202612", 150100, 36000, 20),
        (20261215, "TX    ", "202612", 10000, 36100, 10),
    ]
    # Day session: volume concentrated at 36030-36039 bucket.
    rows += [
        (20261215, "TX    ", "202612", 84500, 36005, 20),    # 10 lots
        (20261215, "TX    ", "202612", 90000, 36032, 200),   # 100
        (20261215, "TX    ", "202612", 90100, 36035, 100),   # 50
        (20261215, "TX    ", "202612", 100000, 36055, 40),   # 20
        (20261215, "TX    ", "202612", 110000, 35985, 20),   # 10
        (20261215, "TX    ", "202612", 134500, 36040, 20),   # 10
    ]
    # Far month + spread + other product must be excluded.
    rows += [
        (20261215, "TX    ", "202701", 90000, 35900, 60),
        (20261215, "TX    ", "202612/202701", 90000, 130, 400),
        (20261215, "MTX   ", "202612", 90000, 36032, 9998),
        # Out-of-session trial row ignored.
        (20261215, "TX    ", "202612", 83000, 36032, 9998),
    ]
    return _tick_zip(rows)


class TickParseTests(unittest.TestCase):
    def setUp(self):
        self.parsed = b.parse_tx_tick_zip(_fixture_zip(), "2026-12-15")

    def test_near_month_and_sessions(self):
        self.assertEqual(self.parsed["contract_month"], "202612")
        self.assertEqual(len(self.parsed["night"]), 2)
        day_vol = sum(bar[5] for bar in self.parsed["day"])
        self.assertEqual(day_vol, 200)  # B+S halved, exclusions applied

    def test_bars_ohlcv(self):
        bar0900 = [x for x in self.parsed["day"] if x[0] == "0900"][0]
        self.assertEqual(bar0900[1:], [36032, 36035, 36032, 36035, 150])

    def test_profile_math(self):
        p = self.parsed["profile"]
        self.assertEqual(p["poc"], 36035)          # 36030 bucket center
        self.assertEqual(p["poc_bucket"], [36030, 36040])
        self.assertEqual(p["day_volume"], 200)
        self.assertEqual(p["night_volume"], 15)
        # VA: POC bucket 150/200=75% already >=70%.
        self.assertEqual((p["val"], p["vah"]), (36030, 36040))
        expected_vwap = (36005*10 + 36032*100 + 36035*50 + 36055*20
                         + 35985*10 + 36040*10) / 200
        self.assertAlmostEqual(p["vwap_day"], round(expected_vwap, 1))
        self.assertAlmostEqual(p["vwap_night"],
                               round((36000*10 + 36100*5) / 15, 1))
        # Single full-day VWAP: day+night ticks volume-weighted.
        self.assertAlmostEqual(
            p["vwap_full"],
            round((expected_vwap * 200 + (36000*10 + 36100*5)) / 215, 1))
        value, scope = b._profile_vwap(p)
        self.assertEqual((value, scope), (p["vwap_full"], "full"))
        # Old cache without vwap_full derives the same from volumes.
        legacy = {k: v for k, v in p.items() if k != "vwap_full"}
        value2, scope2 = b._profile_vwap(legacy)
        self.assertEqual(scope2, "full")
        self.assertAlmostEqual(value2, p["vwap_full"], delta=0.2)
        # Night missing: honest day-only scope.
        day_only = dict(p, vwap_full=None, vwap_night=None,
                        night_volume=0)
        self.assertEqual(b._profile_vwap(day_only),
                         (p["vwap_day"], "day"))

    def test_malformed_raises(self):
        with self.assertRaises(Exception):
            b.parse_tx_tick_zip(b"not a zip", "2026-12-15")


class FetchStateTests(unittest.TestCase):
    class Resp:
        def __init__(self, code, content=b""):
            self.status_code = code
            self.content = content

    def test_404_distinct_no_retry(self):
        calls = []
        def getter(url, timeout):
            calls.append(url)
            return self.Resp(404)
        status, parsed = b._fetch_tx_tick_day(
            "2026-12-15", attempts=2, getter=getter)
        self.assertEqual(status, "not_found")
        self.assertIsNone(parsed)
        self.assertEqual(len(calls), 1)

    def test_failure_retries_then_failed(self):
        calls = []
        def getter(url, timeout):
            calls.append(url)
            raise TimeoutError("slow")
        status, _ = b._fetch_tx_tick_day(
            "2026-12-15", attempts=2, getter=getter)
        self.assertEqual(status, "failed")
        self.assertEqual(len(calls), 2)


class CacheTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cache = str(pathlib.Path(self.tmp.name) / "cache.json")
        self._saved = b._CALENDAR_CLOSED_OVERRIDE
        b._CALENDAR_CLOSED_OVERRIDE = {2026: {"2026-12-25"}}

    def tearDown(self):
        b._CALENDAR_CLOSED_OVERRIDE = self._saved
        self.tmp.cleanup()

    def _fetcher(self, log):
        def fetch(date_iso, attempts=b.TX_TICK_ATTEMPTS):
            log.append(date_iso)
            if date_iso == "2026-12-11":
                return "not_found", None
            return "ok", b.parse_tx_tick_zip(_fixture_zip(), date_iso)
        return fetch

    def test_backfill_bounded_and_idempotent(self):
        log = []
        profile = b.ensure_tx_volume_profile(
            "2026-12-15", cache_path=self.cache,
            fetcher=self._fetcher(log), backfill_days=3)
        self.assertEqual(profile["status"], "ok")
        self.assertEqual(profile["poc"], 36035)
        self.assertEqual(sorted(log),
                         ["2026-12-11", "2026-12-14", "2026-12-15"])
        cache = json.loads(pathlib.Path(self.cache).read_text())
        self.assertEqual(sorted(cache["days"]),
                         ["2026-12-14", "2026-12-15"])
        self.assertEqual(cache["unavailable"], ["2026-12-11"])
        # Second run: everything cached/unavailable, zero fetches.
        log2 = []
        again = b.ensure_tx_volume_profile(
            "2026-12-15", cache_path=self.cache,
            fetcher=self._fetcher(log2), backfill_days=3)
        self.assertEqual(again["status"], "ok")
        self.assertEqual(log2, [])

    def test_t0_failure_honest_unavailable(self):
        def fetch(date_iso, attempts=2):
            return "failed", None
        profile = b.ensure_tx_volume_profile(
            "2026-12-15", cache_path=self.cache, fetcher=fetch,
            backfill_days=1)
        self.assertEqual(profile["status"], "unavailable")
        self.assertIn("2026-12-15", profile["note"])
        self.assertEqual(
            b._volume_profile_candidates(profile, "202612"), [])


class LadderIntegrationTests(unittest.TestCase):
    def _profile(self):
        p = b.parse_tx_tick_zip(_fixture_zip(), "2026-12-15")["profile"]
        p.update({"status": "ok", "date": "2026-12-15",
                  "contract_month": "202612"})
        return p

    def test_candidates_kinds_and_old_contract_label(self):
        kinds = {c[1] for c in b._volume_profile_candidates(
            self._profile(), "202612")}
        self.assertEqual(kinds, {"poc", "value_area_high",
                                 "value_area_low", "vwap_full"})
        old = b._volume_profile_candidates(self._profile(), "202701")
        self.assertTrue(all("202612舊約" in c[0] for c in old))

    def test_ladder_evidence_only_and_groups(self):
        parsed = {"spot": {"close": 36102.06, "high": 36200,
                           "low": 35900},
                  "tx": {"night": {"c": 36050, "h": 36200, "l": 35950},
                         "day": {"c": 36000, "h": 36250, "l": 35850}},
                  "options": {},
                  "futures": {"contract_month": "202612"}}
        ladder = b.build_level_ladder(
            parsed, tech=None, volume_profile=self._profile())
        kinds = {s["kind"] for lvl in ladder["levels"]
                  + ladder["far_levels"] for s in lvl["sources"]}
        self.assertTrue({"poc", "value_area_high", "vwap_full"} <= kinds)
        # Evidence-only kinds: never scenario triggers by themselves
        # (a merged entry may still be plan_trigger via another source).
        self.assertFalse({"poc", "value_area_high", "value_area_low",
                          "vwap_day", "vwap_night", "vwap_full",
                          "fib_ext"}
                         & b._PLAN_TRIGGER_KINDS)
        self.assertEqual(b._KEY_LEVEL_SOURCE_GROUPS["poc"], "量價（POC）")
        self.assertEqual(b._KEY_LEVEL_SOURCE_GROUPS["value_area_high"],
                         "量價（價值區）")
        self.assertEqual(b._KEY_LEVEL_SOURCE_GROUPS["fib_ext"],
                         "Fibonacci擴展")

    def test_fib_extension_candidates(self):
        from tests.test_builder_technical_levels import _tech
        tech = _tech()
        anchor = tech["closes"][-1]
        cands = [c for c in b._technical_ladder_candidates(tech, anchor)
                 if c[1] == "fib_ext"]
        self.assertTrue(cands)
        self.assertTrue(all("Fib擴展" in c[0] for c in cands))


if __name__ == "__main__":
    unittest.main()

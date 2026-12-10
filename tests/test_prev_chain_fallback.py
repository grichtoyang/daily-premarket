import unittest
from unittest.mock import patch

from src.sources import taifex
from src.fetch_data import _snapshot_chain_source_label

T0 = "2026-11-27"
T1 = "2026-11-26"
MONTH = "202611W2"
EXPIRY = "2026-12-09"


def chain_row(strike, kind, oi):
    return {"contract_month": MONTH, "contract_expiry_date": EXPIRY,
            "strike": strike, "type": kind, "open_interest": oi}


def chain_payload(date, rows):
    return {"ok": True, "date": date, "data": rows}


def key_levels_payload():
    return {"ok": True, "date": T0, "data": {
        "primary_expiry": {"contract_month": MONTH, "expiry": EXPIRY},
        "call_wall": {"strike": 40000, "open_interest": 120},
        "put_wall": {"strike": 40000, "open_interest": 80},
        "max_pain": {"strike": 40000, "total_pain": 0},
    }}


CURRENT = [chain_row(40000, "call", 120), chain_row(40000, "put", 80),
           chain_row(40500, "call", 50)]
PREVIOUS = [chain_row(40000, "call", 100), chain_row(40000, "put", 90),
            chain_row(40500, "call", 40)]
ZEROED = [chain_row(40000, "call", 0), chain_row(40000, "put", 0),
          chain_row(40500, "call", 0)]


class PrevChainFallbackTests(unittest.TestCase):
    def setUp(self):
        taifex._SNAP_CACHE.clear()
        self.calls = []

    def tearDown(self):
        taifex._SNAP_CACHE.clear()

    def snapshot(self, chain):
        return {
            "date": T1,
            "data": {"chain": chain,
                     "walls": {"primary_expiry": {"contract_month": MONTH}}},
            "trust_pos": False,
            "collection_status": "partial",
            "coverage": {
                "expected": ["top10fut", "top10opt", "chain", "fut_trade_day",
                             "fut_trade_night", "opt_pos_day", "walls"],
                "available": ["top10fut", "top10opt", "fut_trade_day",
                              "fut_trade_night", "opt_pos_day"],
                "missing": ["chain", "walls"],
                "complete": False,
            },
            "diagnostics": {},
        }

    def run_build(self, snapshot_chain, t1_payload):
        def fake_fetch(_get):
            def fetch(ep, day, timeout=40):
                self.calls.append((ep, day))
                if ep == "options-key-levels" and day == T0:
                    return key_levels_payload()
                if ep == "futures-options-chain" and day == T0:
                    return chain_payload(T0, CURRENT)
                if ep == "futures-options-chain" and day == T1:
                    return t1_payload
                return None
            return fetch

        with (patch("src.sources.taifex._memoized_build_fetch") as cache_factory,
              patch("src.sources.taifex.snapshot_bundle",
                    return_value=self.snapshot(snapshot_chain)),
              patch("src.sources.taifex._previous_trading_day_iso", return_value=T1),
              patch("src.sources.taifex._prev_dates", return_value=[T0]),
              patch("src.sources.taifex._night_ohlc", return_value=None),
              patch("src.sources.taifex._night_query_date", return_value=None)):
            cache_factory.side_effect = fake_fetch
            return taifex.build(T0, session="日盤")

    def test_empty_snapshot_chain_falls_back_to_worker_endpoint(self):
        result = self.run_build(snapshot_chain=[], t1_payload=chain_payload(T1, PREVIOUS))
        chg = result["snapchg"]["chain"]
        self.assertIsNotNone(chg)
        self.assertEqual(chg["c_chg"], 30)
        self.assertEqual(chg["p_chg"], -10)
        self.assertEqual(chg["matched_count"], 3)
        self.assertEqual(chg["previous_chain_source"], "worker_fallback")
        self.assertEqual(chg["previous_chain_date"], T1)
        self.assertIn("fallback", chg["source"])
        self.assertIn(T1, chg["source"])
        self.assertIn(("futures-options-chain", T1), self.calls)
        self.assertTrue(any("備援" in note and T1 in note for note in result["notes"]))
        # The Walls comparison also uses the fallback chain.
        walls = result["snapchg"]["walls"]
        self.assertIsNotNone(walls)
        self.assertEqual(walls["call"], 0)
        self.assertEqual(walls["put"], 0)
        self.assertEqual(walls["maxpain"], 0)
        # Monitoring fields ride along on snapchg.
        self.assertEqual(result["snapchg"]["snapshot_collection_status"], "partial")
        self.assertIn("chain", result["snapchg"]["snapshot_coverage"]["missing"])

    def test_both_snapshot_and_endpoint_failing_stays_unavailable(self):
        result = self.run_build(snapshot_chain=[], t1_payload=None)
        self.assertIsNone(result["snapchg"]["chain"])
        self.assertEqual(result["snapchg"]["chain_diagnostic"]["reason"],
                         "primary_expiry_chain_empty")
        self.assertTrue(any("備援未取得" in note for note in result["notes"]))

    def test_endpoint_date_mismatch_stays_unavailable(self):
        result = self.run_build(snapshot_chain=[],
                                t1_payload=chain_payload("2026-11-25", PREVIOUS))
        self.assertIsNone(result["snapchg"]["chain"])
        self.assertEqual(result["snapchg"]["chain_diagnostic"]["reason"],
                         "primary_expiry_chain_empty")

    def test_snapshot_chain_present_never_calls_fallback(self):
        result = self.run_build(snapshot_chain=PREVIOUS,
                                t1_payload=chain_payload(T1, ZEROED))
        chg = result["snapchg"]["chain"]
        self.assertIsNotNone(chg)
        self.assertEqual(chg["c_chg"], 30)
        self.assertEqual(chg["previous_chain_source"], "snapshot")
        self.assertNotIn(("futures-options-chain", T1), self.calls)

    def test_source_label_names_fallback_and_keeps_snapshot_label(self):
        fallback = {"c_chg": 30, "p_chg": -10, "snapshot_date": T1,
                    "previous_chain_source": "worker_fallback",
                    "previous_chain_date": T1}
        label = _snapshot_chain_source_label(fallback, T1, T0)
        self.assertIn("備援", label)
        self.assertIn(T1, label)
        snapshot = {"c_chg": 30, "snapshot_date": T1}
        self.assertEqual(_snapshot_chain_source_label(snapshot, T1, T0),
                         f"TAIFEX Proxy snapshot bundle ({T1}→{T0})")


if __name__ == "__main__":
    unittest.main()

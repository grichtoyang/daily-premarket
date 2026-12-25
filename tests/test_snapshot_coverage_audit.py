import unittest
from unittest.mock import patch
from src.sources import taifex

INST = ("foreign", "investment_trust", "dealer")

def split_row(k):
    return {"institution": k, "long_volume": 2, "long_amount": 3,
            "short_volume": 1, "short_amount": 1,
            "net_volume": 1, "net_amount": 2}

class CoverageAuditSeedTests(unittest.TestCase):
    def _seed(self, bundle):
        with patch.object(taifex, "snapshot_bundle", return_value=bundle):
            return taifex._snapshot_seed("2026-12-24")[0]

    def test_tx_day_seed_excludes_night_partial_volume(self):
        bundle = {"date": "2026-12-24", "data": {"tx_day_ohlc": {
            "date": "2026-12-24", "rows": [{
                "contract_month": "202701", "open": 1, "high": 2,
                "low": 1, "close": 2, "regular_volume": 100,
                "total_volume": 999, "after_hours_volume": 899}]}}}
        seed = self._seed(bundle)
        row = seed["futures-price"]["data"][0]
        self.assertEqual(row["total_volume"], 100)
        self.assertIsNone(row["after_hours_volume"])

    def test_tx_day_wrong_date_rejected(self):
        bundle = {"date": "2026-12-24", "data": {"tx_day_ohlc": {
            "date": "2026-12-23", "rows": [{
                "contract_month": "202701", "open": 1, "high": 2,
                "low": 1, "close": 2, "regular_volume": 100}]}}}
        self.assertNotIn("futures-price", self._seed(bundle))

    def test_optional_seed_without_trust_pos_when_dated(self):
        bundle = {"date": "2026-12-24", "trust_pos": False,
                  "diagnostics": {
                      "fut_oi_day": {"source_date": "2026-12-24"},
                      "opt_split_day": {"source_date": "2026-12-24"}},
                  "data": {
                      "fut_oi_day": [{"institution": k, "long_oi": 1,
                                      "short_oi": 2, "net_oi": -1}
                                     for k in INST],
                      "opt_split_day": {side: [split_row(k) for k in INST]
                                        for side in ("call", "put")}}}
        seed = self._seed(bundle)
        self.assertIn("futures-institutional-oi", seed)
        self.assertIn("options-day-call-put", seed)

    def test_split_missing_amounts_rejected(self):
        bundle = {"date": "2026-12-24", "trust_pos": True, "data": {
            "opt_split_day": {side: [{"institution": k, "net_volume": 1}
                                     for k in INST]
                              for side in ("call", "put")}}}
        self.assertNotIn("options-day-call-put", self._seed(bundle))

    def test_worker_v23_collects_and_preserves_optional(self):
        js = open("workers/taifex-proxy_V2.3.js", encoding="utf-8").read()
        self.assertIn("collectSnapshotTxDay", js)
        self.assertIn("SNAPSHOT_OPTIONAL_DATASETS", js)
        self.assertIn("srcDate === taipeiISO", js)

if __name__ == "__main__":
    unittest.main()

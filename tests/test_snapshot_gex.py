"""Worker V2.0: GEX detail in bundle, Python snapshot-first."""
import unittest
from unittest.mock import patch

from src.sources import taifex


def _gex(date="2026-12-17", **over):
    g = {"found": True, "date": date,
         "levels": [{"strike": 36000, "net_gex_1pct": 1.5,
                     "gross_gex_1pct": 2.5, "call_gex_1pct": 2.0,
                     "put_gex_1pct": -0.5}],
         "net_gex_1pct": 1.5, "gross_gex_1pct": 2.5,
         "gamma_wall": {"strike": 36000},
         "gamma_flip": {"estimated_underlying": 35500}}
    g.update(over)
    return g


def _bundle(gex, date="2026-12-17"):
    return {"ok": True, "date": date, "data": {"gex": gex}}


class SnapshotGexTest(unittest.TestCase):
    def _call(self, bundle):
        with patch.object(taifex, "snapshot_bundle", return_value=bundle):
            return taifex._snapshot_gex("2026-12-17")

    def test_valid_snapshot_gex_accepted(self):
        pay = self._call(_bundle(_gex()))
        self.assertIsNotNone(pay)
        self.assertEqual(pay["date"], "2026-12-17")
        self.assertEqual(pay["data"]["net_gex_1pct"], 1.5)
        self.assertEqual(pay["source"], "snapshot_bundle")

    def test_wrong_bundle_date_rejected(self):
        self.assertIsNone(self._call(_bundle(_gex(), date="2026-12-16")))

    def test_wrong_gex_content_date_rejected(self):
        self.assertIsNone(self._call(_bundle(_gex(date="2026-12-16"))))

    def test_not_found_and_malformed_rejected(self):
        self.assertIsNone(self._call(_bundle(_gex(found=False))))
        self.assertIsNone(self._call(_bundle(_gex(levels=[]))))
        self.assertIsNone(self._call(_bundle(_gex(net_gex_1pct=float("nan")))))
        self.assertIsNone(self._call(_bundle(_gex(gamma_wall={}))))
        self.assertIsNone(self._call(None))
        self.assertIsNone(self._call({"date": "2026-12-17", "data": {}}))

    def test_budget_constant_shared_with_chain(self):
        # One cached 10s KV read serves both chain and GEX snapshot paths.
        self.assertEqual(taifex.SNAPSHOT_CHAIN_TIMEOUT_S, 10)


if __name__ == "__main__":
    unittest.main()

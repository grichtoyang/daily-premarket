"""2026-12-21: wall_change still requested_expiry_not_found on protect merge.

Root cause: prim is Worker primary BEFORE rollover (202612F3, expiry
2026-12-18 settled that day); walls/prim_month already rolled to 202701.
Wall-change passed prim expiry into the rolled month's level recompute,
filtering every 202701 row out. Sat fix's same-expiry prior chain and
rollover-not-comparable branches were never reached (not-comparable also
compared walls expiry to post-rollover prim_month, always equal).
"""
import pathlib
import unittest

from src.sources import taifex


def _row(month, expiry, strike, kind, oi):
    return {"contract_month": month, "contract_expiry_date": expiry,
            "strike": strike, "type": kind, "open_interest": oi}


CUR = [_row("202701", "20270120", 42000, "call", 5000),
       _row("202701", "20270120", 30600, "put", 4000),
       _row("202612F3", "20261218", 37000, "call", 100),
       _row("202612F3", "20261218", 36000, "put", 100)]
PREV = [_row("202701", "20270120", 41000, "call", 4500),
        _row("202701", "20270120", 31000, "put", 3800)]


class SettledPrimaryWallChangeTests(unittest.TestCase):
    def test_settled_expiry_arg_reproduces_defect(self):
        bad = taifex._options_chain_key_levels_for_month(
            CUR, "202701", "2026-12-18")
        self.assertEqual(bad["reason"], "requested_expiry_not_found")

    def test_derived_expiry_finds_levels_and_prior_same_expiry(self):
        cur = taifex._options_chain_key_levels_for_month(CUR, "202701", None)
        self.assertTrue(cur["found"])
        self.assertEqual(cur["expiry_date"], "2027-01-20")
        prev = taifex._options_chain_key_levels_for_month(
            PREV, "202701", cur["expiry_date"])
        self.assertTrue(prev["found"])
        self.assertEqual(cur["call_wall"]["strike"]
                         - prev["call_wall"]["strike"], 1000)

    def test_build_guards_prim_expiry_by_contract_month(self):
        src = pathlib.Path(taifex.__file__).read_text(encoding="utf-8")
        self.assertIn('prim.get("contract_month") == _wall_month', src)
        self.assertIn('walls.get("expiry") != prim.get("contract_month")', src)
        self.assertNotIn(
            '_options_chain_key_levels_for_month(chain, _wall_month, prim.get("expiry"))',
            src)


if __name__ == "__main__":
    unittest.main()

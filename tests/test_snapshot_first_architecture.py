"""Snapshot-first architecture + report baseline source of record.

2026-12-18 root-cause ruling: eradicate, don't patch per incident.
- Current chain: Worker bundle (evening collection + catch-up) is
  source of record; live endpoint fills gaps; OpenAPI third.
- Change baselines: previous published report archives primary chain
  OI + institution day nets daily, surviving bundle partiality.
- MTF night is the night BEFORE T0 day session; label truthfully.
  Alignment wording counts only available timeframes.
"""
import unittest
from unittest.mock import patch

from src.sources import taifex


def _row(month="202701", expiry="2027-01-20", strike=36000,
         kind="call", oi=500):
    return {"contract_month": month, "contract_expiry_date": expiry,
            "strike": strike, "type": kind, "open_interest": oi,
            "total_volume": 1}


CHAIN = [_row(), _row(strike=35000, kind="put", oi=400)]


class SnapshotChainTests(unittest.TestCase):
    def setUp(self):
        taifex._SNAP_CACHE.clear()

    def tearDown(self):
        taifex._SNAP_CACHE.clear()

    def test_snapshot_chain_strict_date_and_identity(self):
        bundle = {"date": "2026-12-17", "data": {"chain": CHAIN}}
        with patch("src.sources.taifex.snapshot_bundle", return_value=bundle):
            self.assertEqual(taifex._snapshot_txo_chain("2026-12-17"), CHAIN)
            self.assertEqual(taifex._snapshot_txo_chain("2026-12-16"), [])

    def test_snapshot_chain_malformed_rejected_wholesale(self):
        bad = CHAIN + [_row(strike=34000, kind="put", oi=-1)]
        bundle = {"date": "2026-12-17", "data": {"chain": bad}}
        with patch("src.sources.taifex.snapshot_bundle", return_value=bundle):
            self.assertEqual(taifex._snapshot_txo_chain("2026-12-17"), [])

    def test_budget_segment_worst_case_pinned(self):
        # All three chain sources fail: snapshot 10 + endpoint 25 +
        # OpenAPI 20. Normal snapshot-hit path skips endpoint+OpenAPI.
        self.assertEqual(
            taifex.SNAPSHOT_CHAIN_TIMEOUT_S
            + taifex.CHAIN_FETCH_TIMEOUT_S
            + taifex.OPENAPI_CHAIN_TIMEOUT_S, 55)


class PrevReportBaselineTests(unittest.TestCase):
    def _write(self, tmp, text):
        import pathlib
        d = pathlib.Path(tmp) / "data_reports"
        d.mkdir(parents=True)
        (d / "DATA_REPORT_20261216.md").write_text(text, encoding="utf-8")
        return d

    def test_parse_archive_lines_strict_date(self):
        import tempfile
        text = ("- 主力選擇權 chain 基準：資料日期 2026-12-16；到期月份 202701；"
                "到期日 2027-01-20；合約 36000:C:500;35000:P:400\n"
                "- 法人部位基準：資料日期 2026-12-16；外資期貨日淨 -2,409；"
                "外資選擇權日淨 +1,999；自營商期貨日淨 -1,243；"
                "自營商選擇權日淨 +6,862\n")
        with tempfile.TemporaryDirectory() as tmp:
            self._write(tmp, text)
            with patch("src.sources.taifex.__file__",
                       f"{tmp}/src/sources/taifex.py"):
                out = taifex._prev_report_baseline("2026-12-16")
                wrong = taifex._prev_report_baseline("2026-12-15")
        self.assertEqual(len(out["chain"]), 2)
        self.assertEqual(out["chain"][0]["open_interest"], 500)
        self.assertEqual(out["pos"]["foreign"], (-2409.0, 1999.0))
        self.assertEqual(wrong, {})


class MtfTruthTests(unittest.TestCase):
    def test_alignment_counts_only_available_timeframes(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "builder", "scripts/v9_pro_builder.py")
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        # Two day sessions of 202701: 5/15m enough, 60m only 10 bars.
        def bars(close0):
            return [[f"{8 + i // 12:02d}{(i % 12) * 5:02d}",
                     close0 + i, close0 + i + 5, close0 + i - 5,
                     close0 + i + 2, 100] for i in range(60)]
        cache = {"days": {
            "2026-12-16": {"contract_month": "202701",
                           "day": bars(37000), "night": bars(36900)},
            "2026-12-17": {"contract_month": "202701",
                           "day": bars(38000), "night": bars(37800)}}}
        mtf = builder.build_mtf_structure("2026-12-17", cache=cache)
        self.assertEqual(mtf["status"], "ok")
        self.assertNotIn("三週期同為", mtf["alignment"])
        self.assertIn("前一夜盤", mtf["sessions"]["night"]["label"])
        self.assertIn("前一夜盤", mtf["caveat"])


if __name__ == "__main__":
    unittest.main()

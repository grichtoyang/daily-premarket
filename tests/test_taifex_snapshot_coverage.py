import unittest
from unittest.mock import Mock, patch

from src.sources import taifex


class SnapshotCoverageTests(unittest.TestCase):
    def setUp(self):
        taifex._SNAP_CACHE.clear()

    def tearDown(self):
        taifex._SNAP_CACHE.clear()

    def response(self, bundle):
        response = Mock()
        response.status_code = 200
        response.json.return_value = {
            "ok": True,
            "date": "2026-11-27",
            "data": bundle,
        }
        return response

    @patch("src.sources.taifex.requests.get")
    def test_partial_bundle_without_position_data_is_not_trusted(self, get):
        bundle = {
            "date": "2026-11-27",
            "collected_at": "2026-11-27T07:00:00Z",
            "data": {"top10fut": [{"Date": "2026/11/26"}]},
            "collection_status": "partial",
            "diagnostics": {
                "top10opt": {
                    "found": False, "source": None, "reason": "OpenAPI invalid JSON; HTML fallback unavailable"
                }
            },
            "coverage": {
                "expected": ["top10fut", "fut_trade_day", "opt_pos_day"],
                "available": ["top10fut"],
                "missing": ["fut_trade_day", "opt_pos_day"],
                "complete": False,
            },
        }
        get.return_value = self.response(bundle)

        result = taifex.snapshot_bundle("2026-11-27")

        self.assertEqual(result["collection_status"], "partial")
        self.assertFalse(result["coverage"]["complete"])
        self.assertFalse(result["trust_pos"])
        self.assertEqual(result["data"], bundle["data"])
        self.assertEqual(
            result["diagnostics"]["top10opt"]["reason"],
            "OpenAPI invalid JSON; HTML fallback unavailable",
        )

    @patch("src.sources.taifex.requests.get")
    def test_partial_bundle_can_still_trust_present_position_datasets(self, get):
        bundle = {
            "date": "2026-11-27",
            "collected_at": "2026-11-27T07:00:00Z",
            "data": {
                "fut_trade_day": [{"institution": "foreign"}],
                "opt_pos_day": [{"institution": "foreign"}],
            },
            "collection_status": "partial",
            "coverage": {
                "expected": ["top10fut", "fut_trade_day", "opt_pos_day"],
                "available": ["fut_trade_day", "opt_pos_day"],
                "missing": ["top10fut"],
                "complete": False,
            },
        }
        get.return_value = self.response(bundle)

        result = taifex.snapshot_bundle("2026-11-27")

        self.assertEqual(result["collection_status"], "partial")
        self.assertTrue(result["trust_pos"])


if __name__ == "__main__":
    unittest.main()

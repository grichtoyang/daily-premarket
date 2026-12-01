import unittest

from src.sources.spot import _taiex_close_fallback


class TaiexCloseFallbackTests(unittest.TestCase):
    def test_uses_finmind_close_only_when_primary_close_is_missing_and_date_matches(self):
        primary = {"close": None, "change": None, "pct": None}
        finmind = {"close": 41119.55, "date": "2026-11-30"}
        result, used = _taiex_close_fallback(primary, finmind, "2026-11-30")
        self.assertTrue(used)
        self.assertEqual(result["close"], 41119.55)

    def test_does_not_overwrite_primary_close(self):
        primary = {"close": 41119.55, "change": 10, "pct": 0.02}
        finmind = {"close": 41200.0, "date": "2026-11-30"}
        result, used = _taiex_close_fallback(primary, finmind, "2026-11-30")
        self.assertFalse(used)
        self.assertEqual(result["close"], 41119.55)

    def test_rejects_finmind_close_from_another_date(self):
        primary = {"close": None, "change": None, "pct": None}
        finmind = {"close": 41200.0, "date": "2026-11-27"}
        result, used = _taiex_close_fallback(primary, finmind, "2026-11-30")
        self.assertFalse(used)
        self.assertIsNone(result["close"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

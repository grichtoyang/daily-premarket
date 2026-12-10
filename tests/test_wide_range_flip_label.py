import unittest

from src.fetch_data import MISSING, _wide_range_flip_label


class WideRangeFlipLabelTests(unittest.TestCase):
    def test_found_flip_renders_estimated_underlying(self):
        label = _wide_range_flip_label(
            {"zero_crossings": 1, "min_net_gex_1pct": -100.0, "max_net_gex_1pct": 200.0},
            {"estimated_underlying": 35542.63},
        )
        self.assertEqual(label, "35,542.63")

    def test_zero_crossings_with_positive_gex_is_no_crossing(self):
        # 20261120 / 20261125: 0 crossings, Net GEX positive across ±15%.
        label = _wide_range_flip_label(
            {"zero_crossings": 0, "min_net_gex_1pct": 28838257.36, "max_net_gex_1pct": 2106331561.77},
            {"estimated_underlying": None},
        )
        self.assertEqual(label, "無交叉（區間內 Net GEX 恆正）")

    def test_zero_crossings_with_negative_gex_is_no_crossing(self):
        label = _wide_range_flip_label(
            {"zero_crossings": 0, "min_net_gex_1pct": -2106331561.77, "max_net_gex_1pct": -100.0},
            {},
        )
        self.assertEqual(label, "無交叉（區間內 Net GEX 恆負）")

    def test_zero_crossings_without_gex_range_is_plain_no_crossing(self):
        label = _wide_range_flip_label({"zero_crossings": 0}, {})
        self.assertEqual(label, "無交叉")

    def test_crossings_without_value_stays_unavailable(self):
        label = _wide_range_flip_label({"zero_crossings": 2}, {"estimated_underlying": None})
        self.assertEqual(label, MISSING)

    def test_missing_diagnostics_stays_unavailable(self):
        self.assertEqual(_wide_range_flip_label(None, None), MISSING)
        self.assertEqual(_wide_range_flip_label({}, {}), MISSING)


if __name__ == "__main__":
    unittest.main()

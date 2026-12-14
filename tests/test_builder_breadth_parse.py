"""Phase 0 regression: breadth parsing must be section-bounded and
comma-safe. 20261211 listed breadth was 45 up / 1,009 down but the
dashboard showed 45上725下 (725 = OTC down) because [0-9]+ failed on
the comma and the whole-text search fell through to the OTC section.
"""
import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "v9_pro_builder", ROOT / "scripts" / "v9_pro_builder.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)

FIXTURE = """### 2. 市場漲跌家數

#### 2.1 上市公司

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 45 | twse-proxy |
| 下跌家數 | 1,009 | twse-proxy |
| 平盤家數 | 24 | twse-proxy |
| 漲停家數 | 4 | twse-proxy |
| 跌停家數 | 75 | twse-proxy |

#### 2.2 上櫃公司

| 項目 | 家數 | 資料來源 |
|---|---|---|
| 上漲家數 | 99 | TPEx |
| 下跌家數 | 725 | TPEx |
| 平盤家數 | 39 | TPEx |
| 漲停家數 | 7 | TPEx |
| 跌停家數 | 63 | TPEx |

### 3. 三大法人現貨買賣超
"""


class BreadthParseTest(unittest.TestCase):
    def test_listed_comma_count_not_substituted_from_otc(self):
        listed = builder._parse_breadth_section(FIXTURE, "#### 2.1 上市公司")
        self.assertEqual(listed["up"], 45)
        self.assertEqual(listed["down"], 1009)
        self.assertEqual(listed["flat"], 24)
        self.assertEqual(listed["limit_up"], 4)
        self.assertEqual(listed["limit_down"], 75)

    def test_otc_section_parsed_separately(self):
        otc = builder._parse_breadth_section(FIXTURE, "#### 2.2 上櫃公司")
        self.assertEqual((otc["up"], otc["down"], otc["flat"]), (99, 725, 39))

    def test_missing_listed_value_stays_missing(self):
        text = FIXTURE.replace("| 下跌家數 | 1,009 | twse-proxy |",
                                "| 下跌家數 | unavailable | twse-proxy |")
        listed = builder._parse_breadth_section(text, "#### 2.1 上市公司")
        self.assertIsNone(listed["down"])  # never the OTC 725
        self.assertIn("down", listed["_present"])

    def test_absent_row_not_present(self):
        text = FIXTURE.replace("| 下跌家數 | 1,009 | twse-proxy |\n", "")
        listed = builder._parse_breadth_section(text, "#### 2.1 上市公司")
        self.assertIsNone(listed["down"])
        self.assertNotIn("down", listed["_present"])

    def test_real_20261211_report(self):
        text = (ROOT / "data_reports" / "DATA_REPORT_20261211.md").read_text(
            encoding="utf-8")
        listed = builder._parse_breadth_section(text, "#### 2.1 上市公司")
        otc = builder._parse_breadth_section(text, "#### 2.2 上櫃公司")
        self.assertEqual((listed["up"], listed["down"]), (45, 1009))
        self.assertEqual((otc["up"], otc["down"]), (99, 725))

    def test_consistency_catches_substitution_sum(self):
        warnings = builder.validate_data_report_consistency(
            {}, {}, {}, {}, {},
            breadth={"listed": {"up": 45, "down": 725, "flat": 24,
                                "limit_up": 4, "limit_down": 75},
                     "otc": {"up": 99, "down": 725, "flat": 39,
                             "limit_up": 7, "limit_down": 63}})
        self.assertTrue(any("上市漲跌家數總和異常" in w for w in warnings))

    def test_consistency_clean_for_correct_breadth(self):
        warnings = builder.validate_data_report_consistency(
            {}, {}, {}, {}, {},
            breadth={"listed": {"up": 45, "down": 1009, "flat": 24,
                                "limit_up": 4, "limit_down": 75},
                     "otc": {"up": 99, "down": 725, "flat": 39,
                             "limit_up": 7, "limit_down": 63}})
        self.assertEqual(warnings, [])


if __name__ == "__main__":
    unittest.main()

"""News title whitespace normalization (V9 #856 audit failure).

Feed title 「土洋對作也擋不住  智邦開高走高飆漲停」 contains a double
space; browsers collapse it in innerText, so the audit's verbatim
includes() check false-failed. Builder normalizes at parse time and
the audit normalizes both sides; full wording must still appear.
"""
import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location(
    "v9_pro_builder", ROOT / "scripts" / "v9_pro_builder.py")
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)


class NewsTitleWhitespaceTests(unittest.TestCase):
    def test_double_space_collapsed(self):
        self.assertEqual(
            builder._normalize_news_text("土洋對作也擋不住  智邦開高走高飆漲停"),
            "土洋對作也擋不住 智邦開高走高飆漲停")

    def test_fullwidth_and_tab_collapsed(self):
        self.assertEqual(
            builder._normalize_news_text("法人喊買進　先進封裝\t15檔"),
            "法人喊買進 先進封裝 15檔")

    def test_trim_and_empty(self):
        self.assertEqual(builder._normalize_news_text("  標題  "), "標題")
        self.assertEqual(builder._normalize_news_text(None), "")
        self.assertEqual(builder._normalize_news_text(""), "")

    def test_audit_normalizes_both_sides(self):
        audit = (ROOT / "tests" / "browser_dashboard_audit.mjs").read_text(
            encoding="utf-8")
        self.assertIn("normalizeWs(marketText)", audit)
        self.assertIn("normalizedMarketText.includes(normalizeWs(item.t))", audit)


if __name__ == "__main__":
    unittest.main()

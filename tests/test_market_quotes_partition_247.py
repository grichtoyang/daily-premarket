"""#247: core market quotes starved by spot-first scheduling.

Root cause: spot (tier 0) consumed the whole deadline before
us_market quotes (tier 1) started; validation then failed the run
and the workflow shell retried the full fetch (5m28 total).
Fix pinned here: quotes fetch first inside a reserved domain slice
(partition both ways), quotes/yields are tier 0 domain-tagged, and
missing-quote validation reports loudly instead of raising.
"""
import inspect
import unittest

from src import budget
from src.fetch_data import _validate_data_report_text, _validate_market_quote_completeness
import src.fetch_data as fetch_data
import src.sources.treasury as treasury
import src.sources.us_market as us_market


class DomainPartitionTest(unittest.TestCase):
    def setUp(self):
        budget.reset()

    def tearDown(self):
        budget.reset()

    def test_non_domain_cannot_consume_reserved_slice(self):
        budget.start(150)
        budget.reserve_domain(budget.MARKET_QUOTES_DOMAIN,
                              budget.MARKET_QUOTES_SLICE_S)
        # spot tier 0 cap leaves the 50s slice untouched: 150-50=100.
        self.assertAlmostEqual(budget.cap(500, tier=0), 100, places=2)
        # domain segment bounded by its slice, not the whole budget.
        self.assertAlmostEqual(
            budget.cap(500, tier=0, domain=budget.MARKET_QUOTES_DOMAIN),
            50, places=2)
        budget.release_domain(budget.MARKET_QUOTES_DOMAIN)
        self.assertAlmostEqual(budget.cap(500, tier=0), 150, places=2)

    def test_domain_slice_expiry_degrades_domain_only(self):
        budget.start(150)
        budget.reserve_domain(budget.MARKET_QUOTES_DOMAIN, 0.01)
        import time
        time.sleep(0.05)
        self.assertIsNone(
            budget.cap(8, tier=0, domain=budget.MARKET_QUOTES_DOMAIN))
        # Rest of the budget is intact for spot/TAIFEX.
        self.assertGreater(budget.cap(500, tier=0), 140)

    def test_slice_math_pinned(self):
        # 150s process budget: 50s quotes slice + 100s everything else.
        self.assertEqual(budget.MARKET_QUOTES_SLICE_S, 50.0)
        self.assertEqual(budget.TOTAL_BUDGET_S, 150.0)


class SchedulingWiringTest(unittest.TestCase):
    def test_quotes_fetched_before_spot_inside_reservation(self):
        src = inspect.getsource(fetch_data.build)
        self.assertLess(src.index("reserve_domain"),
                        src.index("us_market.get_all"))
        self.assertLess(src.index("us_market.get_all"),
                        src.index("spot.build"))
        self.assertLess(src.index("treasury.get_yields"),
                        src.index("spot.build"))
        self.assertLess(src.index("release_domain"),
                        src.index("spot.build"))

    def test_quote_paths_are_tier0_domain_tagged(self):
        for module in (us_market, treasury):
            src = inspect.getsource(module)
            self.assertNotIn("tier=1, label='us_quote'", src)
            self.assertNotIn("tier=2, label='treasury'", src)
            self.assertIn("domain=_budget.MARKET_QUOTES_DOMAIN", src)


class ValidationPolicyTest(unittest.TestCase):
    TEXT = """# DATA_REPORT_20261217
- T0 交易日期：`2026-12-17`
## 一、現貨
## 二、重要市場
| 項目 | 價格 |
|---|---|
| 日經225 | unavailable |
## 三、期貨
## 四、選擇權
## 五、資料來源、時間與完整性
## 六、期現選方向對照
""" + ("x" * 1200)

    def test_missing_quotes_do_not_fail_validation(self):
        self.assertEqual(
            _validate_market_quote_completeness(self.TEXT), ["日經225"])
        _validate_data_report_text(self.TEXT, "2026-12-17")  # no raise

    def test_structural_validation_still_raises(self):
        with self.assertRaises(ValueError):
            _validate_data_report_text("# wrong\n", "2026-12-17")


if __name__ == "__main__":
    unittest.main()

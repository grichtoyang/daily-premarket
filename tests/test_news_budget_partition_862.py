"""V9 #862: news starved by tier-2 reserve + late scheduling."""
import pathlib
import unittest

from src import budget

ROOT = pathlib.Path(__file__).resolve().parents[1]


class NewsPartitionTest(unittest.TestCase):
    def tearDown(self):
        budget.reset()

    def test_news_slice_survives_other_work_consuming_to_slice(self):
        budget.start(150)
        budget.reserve_domain(budget.NEWS_DOMAIN, budget.NEWS_SLICE_S)
        # Simulate other work consuming everything except the slice:
        # shrink deadline so remaining ~= slice.
        import time
        budget._deadline = time.monotonic() + budget.NEWS_SLICE_S
        capped = budget.cap(25, tier=2, domain=budget.NEWS_DOMAIN)
        self.assertIsNotNone(capped)
        self.assertGreaterEqual(capped, budget.MIN_SEGMENT_S)
        # Non-domain tier-2 still degrades (reserve applies).
        self.assertIsNone(budget.cap(25, tier=2))

    def test_other_segments_cannot_consume_news_slice(self):
        budget.start(150)
        budget.reserve_domain(budget.NEWS_DOMAIN, budget.NEWS_SLICE_S)
        import time
        budget._deadline = time.monotonic() + budget.NEWS_SLICE_S + 10
        # tier0 allowed = remaining - slice = 10
        self.assertAlmostEqual(budget.cap(60, tier=0), 10, delta=1)

    def test_news_fetched_early_parallel_and_status_distinguished(self):
        src = (ROOT / 'src/fetch_data.py').read_text()
        self.assertIn('reserve_domain(_budget.NEWS_DOMAIN', src)
        self.assertIn('_news_future = _news_pool.submit', src)
        self.assertLess(src.index('_news_future'), src.index('spot.build'))
        self.assertIn('上游無符合條件新聞（非預算降級）', src)
        self.assertIn('reason=budget，預算降級', src)
        news_src = (ROOT / 'src/sources/news.py').read_text()
        self.assertEqual(news_src.count('domain=_budget.NEWS_DOMAIN'), 4)

    def test_audit_honest_empty_only_upstream_none(self):
        audit = (ROOT / 'tests/browser_dashboard_audit.mjs').read_text()
        self.assertIn('news_status', audit)
        self.assertIn('upstream_none', audit)
        builder = (ROOT / 'scripts/v9_pro_builder.py').read_text()
        self.assertIn("'news_status'", builder)


if __name__ == '__main__':
    unittest.main()

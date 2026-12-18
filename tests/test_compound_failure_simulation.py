"""Full-chain compound-failure simulation harness (user-approved
discipline 2026-12-18: fix A must not break B/C).

Mocks upstream behaviours (502 / timeout / empty) in combination and
runs the real budget + news scheduling code paths locally, reproducing
#247 (quotes starved), #862 (news starved), #863/#249 (dual-domain
partition double-subtraction + body-enrichment discarding items).
Run before every push touching budget/scheduling: 
  python -m unittest tests.test_compound_failure_simulation
"""
import time
import unittest
from unittest import mock

from src import budget
from src.sources import news


class Resp:
    def __init__(self, text="", status=200, content=None):
        self.text = text
        self.status_code = status
        self.content = content if content is not None else text.encode()

    def raise_for_status(self):
        if self.status_code >= 400:
            raise RuntimeError(f"HTTP {self.status_code}")


TW_LIST = "".join(
    f'<a href="/news/item-{i}.html">台股重大新聞標題第{i}則內容</a>'
    for i in range(8))
FEED = ("<rss><channel><item><title>Fed rate cut expectations rise</title>"
        "<link>https://example.com/a</link>"
        "<pubDate>Fri, 18 Dec 2026 00:00:00 GMT</pubDate>"
        "<description>desc</description></item></channel></rss>")


def fake_get_factory(behaviour):
    """behaviour: dict url-substr -> Resp | Exception | callable"""
    def fake_get(url, headers=None, timeout=None):
        for key, val in behaviour.items():
            if key in url:
                if isinstance(val, Exception):
                    raise val
                return val() if callable(val) else val
        return Resp("", 404)
    return fake_get


class CompoundFailureSimulationTest(unittest.TestCase):
    def tearDown(self):
        budget.reset()

    def _start_dual_domain(self):
        budget.start(150)
        budget.reserve_domain(budget.NEWS_DOMAIN, budget.NEWS_SLICE_S)
        budget.reserve_domain(budget.MARKET_QUOTES_DOMAIN,
                              budget.MARKET_QUOTES_SLICE_S)

    # --- #249/#863: dual-domain partition must not double-subtract ---
    def test_dual_domain_caps_equal_own_slices(self):
        self._start_dual_domain()
        # Simulate 110s of other work: remaining 40s, slices untouched.
        budget._deadline = time.monotonic() + 40
        budget._reservations[budget.NEWS_DOMAIN]['deadline'] = \
            time.monotonic() + budget.NEWS_SLICE_S
        budget._reservations[budget.MARKET_QUOTES_DOMAIN]['deadline'] = \
            time.monotonic() + budget.MARKET_QUOTES_SLICE_S
        self.assertAlmostEqual(
            budget.cap(25, tier=2, domain=budget.NEWS_DOMAIN), 25, delta=1)
        self.assertAlmostEqual(
            budget.cap(25, tier=0, domain=budget.MARKET_QUOTES_DOMAIN),
            25, delta=1)

    # --- #247: non-domain work cannot consume either slice ---
    def test_non_domain_cannot_consume_slices(self):
        self._start_dual_domain()
        budget._deadline = time.monotonic() + 90
        budget._reservations[budget.NEWS_DOMAIN]['deadline'] = \
            time.monotonic() + budget.NEWS_SLICE_S
        budget._reservations[budget.MARKET_QUOTES_DOMAIN]['deadline'] = \
            time.monotonic() + budget.MARKET_QUOTES_SLICE_S
        # tier0 non-domain: 90 - 30 - 50 = 10
        self.assertAlmostEqual(budget.cap(60, tier=0), 10, delta=1)

    # --- compound: bodies 502 + feeds 502, list OK -> items survive ---
    def test_news_survives_body_and_feed_502(self):
        self._start_dual_domain()
        behaviour = {
            "tw.stock.yahoo.com/news": Resp(TW_LIST),
            "item-": Resp("", 502),
            "federalreserve": Resp("", 502),
            "cnbc": Resp("", 502),
            "marketwatch": Resp("", 502),
        }
        with mock.patch.object(news.requests, "get",
                               side_effect=fake_get_factory(behaviour)):
            out = news.get()
        self.assertTrue(out["items"], "news emptied by body/feed 502")
        self.assertEqual(out["items"][0]["summary"], "unavailable")

    # --- compound: TW list timeout, investor + intl OK -> items ---
    def test_news_survives_tw_list_timeout(self):
        self._start_dual_domain()
        inv_list = ('TODAY_NEWS_TITLE"><a href="NewsContent.asp?'
                    'articleNo=01202612180001">財訊台股新聞標題內容</a>')
        behaviour = {
            "tw.stock.yahoo.com": TimeoutError("timed out"),
            "TodayNews.asp": Resp("", 200,
                                  inv_list.encode("cp950", "replace")),
            "NewsContent.asp": Resp("", 502),
            "federalreserve": Resp(FEED),
            "cnbc": Resp("", 502),
            "marketwatch": Resp("", 502),
        }
        with mock.patch.object(news.requests, "get",
                               side_effect=fake_get_factory(behaviour)):
            out = news.get()
        self.assertTrue(out["items"])

    # --- all news upstreams down -> honest empty, no hang ---
    def test_all_news_upstreams_down_honest_empty(self):
        self._start_dual_domain()
        behaviour = {"": Resp("", 502)}
        t0 = time.monotonic()
        with mock.patch.object(news.requests, "get",
                               side_effect=fake_get_factory(behaviour)):
            out = news.get()
        self.assertEqual(out["items"], [])
        self.assertLess(time.monotonic() - t0, 20)

    # --- slice expiry degrades labelled, other domain unaffected ---
    def test_news_slice_expiry_only_degrades_news(self):
        self._start_dual_domain()
        budget._reservations[budget.NEWS_DOMAIN]['deadline'] = \
            time.monotonic() - 1
        with self.assertRaises(budget.BudgetDegraded):
            budget.require(25, tier=2, label='news',
                           domain=budget.NEWS_DOMAIN)
        self.assertIn('news', budget.degraded())
        self.assertIsNotNone(budget.cap(
            25, tier=0, domain=budget.MARKET_QUOTES_DOMAIN))


if __name__ == '__main__':
    unittest.main()

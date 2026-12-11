"""Stooq fallback for Asia market-index quotes (Yahoo backup).

Fixtures are the real rows verified live 2026-12-11 ~09:10 from Stooq's free
daily CSVs: Yahoo had no 2026-12-10 close for ^N225/^KS11, Stooq did, and
Stooq's 12/07-12/09 completed-session closes match Yahoo exactly. The HTTP
fetch is always mocked; unit tests never hit the live network.
"""
import contextlib
import io
import unittest
from unittest.mock import Mock, patch

from src.sources.us_market import (
    _apply_asia_freshness,
    _quote_stooq,
    _refresh_stooq_fallback,
    get_all,
)

# Real Stooq CSV text, header + last 5 rows, as downloaded 2026-12-11.
NKX_CSV = """Date,Open,High,Low,Close,Volume
2026-12-07,60407.23,60737.57,59328.76,59623.36,1813778400
2026-12-08,59080.78,60012.33,58608.7,60012.33,1777297000
2026-12-09,59556.19,59657.64,59111.52,59354.99,1611878200
2026-12-10,59722.32,60446.61,59214.55,59814.04,
2026-12-11,58793.04,58851.28,57819.9,58282.56,
"""

KOSPI_CSV = """Date,Open,High,Low,Close,Volume
2026-12-07,5341.38,5341.38,5132.41,5223.94,198678000
2026-12-08,5113.64,5328.41,5107.33,5328.41,213744000
2026-12-09,5241.31,5308.79,5227.81,5260.88,202342000
2026-12-10,5424.23,5445.97,5292.49,5351.09,
2026-12-11,5139.76,5175.61,5112.99,5172.99,
"""

# Same NKX history, but the 2026-12-10 row is missing: Stooq must not
# substitute the 12/09 close, and the later 12/11 intraday row must not
# be taken either.
NKX_CSV_NO_EXPECTED = """Date,Open,High,Low,Close,Volume
2026-12-07,60407.23,60737.57,59328.76,59623.36,1813778400
2026-12-08,59080.78,60012.33,58608.7,60012.33,1777297000
2026-12-09,59556.19,59657.64,59111.52,59354.99,1611878200
2026-12-11,58793.04,58851.28,57819.9,58282.56,
"""


def _csv_response(text, content_type="text/csv"):
    response = Mock()
    response.raise_for_status.return_value = None
    response.status_code = 200
    response.headers = {"Content-Type": content_type}
    response.content = text.encode("utf-8")
    response.text = text
    return response


# A non-CSV body Stooq might return to a blocked client (run #229 shape:
# 2xx, no exception, no usable row, and nothing was logged).
HTML_BODY = (
    "<html><head><title>Access denied</title></head>"
    "<body>Please enable JavaScript to continue</body></html>"
)


def _yahoo_quote(symbol, price, date):
    return {
        "symbol": symbol, "price": price, "change": 1.0, "pct": 0.1,
        "date": date, "retrieved_at": "2026-12-11T00:30:00+00:00",
        "exchange_timezone": "Asia/Tokyo",
        "source": "Yahoo Finance Chart API", "ok": True,
    }


class StooqFallbackTests(unittest.TestCase):
    def test_quote_stooq_returns_expected_date_close_for_n225(self):
        with patch("requests.get", return_value=_csv_response(NKX_CSV)) as get:
            result = _quote_stooq("^N225", "2026-12-10")
        url = get.call_args.args[0]
        self.assertIn("stooq.com/q/d/l/", url)
        self.assertIn("s=^NKX", url)
        # The 12/10 close Yahoo was missing, not the 12/11 intraday row.
        self.assertEqual(result["price"], 59814.04)
        self.assertEqual(result["date"], "2026-12-10")
        self.assertNotEqual(result["price"], 58282.56)
        self.assertAlmostEqual(result["change"], 59814.04 - 59354.99, places=2)
        self.assertAlmostEqual(result["pct"], (59814.04 - 59354.99) / 59354.99 * 100, places=4)
        self.assertIn("Stooq", result["source"])
        self.assertTrue(result["ok"])

    def test_quote_stooq_returns_expected_date_close_for_kospi(self):
        with patch("requests.get", return_value=_csv_response(KOSPI_CSV)):
            result = _quote_stooq("^KS11", "2026-12-10")
        self.assertEqual(result["price"], 5351.09)
        self.assertEqual(result["date"], "2026-12-10")
        self.assertAlmostEqual(result["change"], 5351.09 - 5260.88, places=2)
        self.assertAlmostEqual(result["pct"], (5351.09 - 5260.88) / 5260.88 * 100, places=4)
        self.assertIn("Stooq", result["source"])
        self.assertTrue(result["ok"])

    def test_stooq_request_uses_browser_user_agent(self):
        # Run #229: the runner's custom "daily-premarket/1.0" User-Agent got
        # a 2xx response with no usable CSV row. Stooq must now be asked
        # with a desktop-browser User-Agent; the shared HEADERS (Yahoo) and
        # the Accept header are untouched.
        with patch("requests.get", return_value=_csv_response(NKX_CSV)) as get:
            self.assertIsNotNone(_quote_stooq("^N225", "2026-12-10"))
        headers = get.call_args.kwargs["headers"]
        self.assertIn("Mozilla/5.0", headers["User-Agent"])
        self.assertNotIn("daily-premarket/1.0", headers["User-Agent"])
        self.assertEqual(headers["Accept"], "text/csv")

    def test_html_body_returns_none_and_logs_diagnostics(self):
        # A 2xx non-CSV body must return None and log what Stooq actually
        # returned (status, content type, body length, snippet) so the next
        # failure is diagnosable instead of a silent no_quote.
        response = _csv_response(HTML_BODY, content_type="text/html; charset=utf-8")
        with contextlib.redirect_stdout(io.StringIO()) as out:
            with patch("requests.get", return_value=response):
                self.assertIsNone(_quote_stooq("^N225", "2026-12-10"))
        log = out.getvalue()
        self.assertIn("[WARN] stooq fallback unusable ^N225", log)
        self.assertIn("expected=2026-12-10", log)
        self.assertIn("status=200", log)
        self.assertIn("text/html; charset=utf-8", log)
        self.assertIn("Access denied", log)
        self.assertIn("body_len=", log)

    def test_empty_or_missing_row_logs_diagnostics(self):
        # Empty CSV, header-only CSV, and a CSV without the expected-date
        # row all return None, and each logs the unusable-response line.
        for text in ("", "Date,Open,High,Low,Close,Volume\n", NKX_CSV_NO_EXPECTED):
            with self.subTest(text=text[:40]):
                with contextlib.redirect_stdout(io.StringIO()) as out:
                    with patch("requests.get", return_value=_csv_response(text)):
                        self.assertIsNone(_quote_stooq("^N225", "2026-12-10"))
                log = out.getvalue()
                self.assertIn("[WARN] stooq fallback unusable ^N225", log)
                self.assertIn("expected=2026-12-10", log)
                self.assertIn("status=200", log)
                self.assertIn("body_len=", log)

    def test_stale_yahoo_quote_is_replaced_by_fresh_stooq_quote(self):
        # The 2026-12-11 run #228 shape: Yahoo returned the 12/11 intraday
        # bar, which freshness rejects as look-ahead. Stooq rescues the 12/10
        # close; without it the quote would be unavailable.
        quote = _yahoo_quote("^N225", 58035.65, "2026-12-11")
        data = {"亞洲主要指數": [("日經225", quote)]}
        with patch("requests.get", return_value=_csv_response(NKX_CSV)):
            _refresh_stooq_fallback(data, {"^N225": "2026-12-10"})
        self.assertEqual(quote["price"], 59814.04)
        self.assertEqual(quote["date"], "2026-12-10")
        self.assertAlmostEqual(quote["change"], 59814.04 - 59354.99, places=2)
        self.assertIn("Stooq", quote["source"])
        self.assertTrue(quote["fallback_used"])
        self.assertTrue(quote["stooq_fallback"])

        result = _apply_asia_freshness(
            data["亞洲主要指數"],
            {"^N225": "2026-12-10"}, {"^N225": "2026-12-09"},
        )
        self.assertNotIn("stale", result[0][1])
        self.assertNotIn("lagged", result[0][1])
        self.assertTrue(result[0][1]["ok"])

    def test_stooq_without_expected_date_row_falls_through(self):
        # Stooq has 12/09 and a 12/11 intraday row but no 12/10 row: neither
        # may be substituted. The Yahoo quote stays untouched so the existing
        # freshness logic marks it stale/unavailable.
        with patch("requests.get", return_value=_csv_response(NKX_CSV_NO_EXPECTED)):
            self.assertIsNone(_quote_stooq("^N225", "2026-12-10"))

        quote = _yahoo_quote("^N225", 58035.65, "2026-12-11")
        data = {"亞洲主要指數": [("日經225", quote)]}
        with patch("requests.get", return_value=_csv_response(NKX_CSV_NO_EXPECTED)):
            _refresh_stooq_fallback(data, {"^N225": "2026-12-10"})
        self.assertEqual(quote["price"], 58035.65)
        self.assertEqual(quote["date"], "2026-12-11")
        self.assertNotIn("fallback_used", quote)

        result = _apply_asia_freshness(
            data["亞洲主要指數"],
            {"^N225": "2026-12-10"}, {"^N225": "2026-12-09"},
        )
        self.assertTrue(result[0][1]["stale"])
        self.assertFalse(result[0][1]["ok"])
        self.assertIsNone(result[0][1]["price"])

    def test_fresh_yahoo_quote_never_calls_stooq(self):
        quote = _yahoo_quote("^N225", 59814.04, "2026-12-10")
        data = {"亞洲主要指數": [("日經225", quote)]}
        with patch("requests.get") as get:
            _refresh_stooq_fallback(data, {"^N225": "2026-12-10"})
        get.assert_not_called()
        self.assertEqual(quote["price"], 59814.04)
        self.assertNotIn("fallback_used", quote)

    def test_shenzhen_never_attempts_stooq(self):
        with patch("requests.get") as get:
            self.assertIsNone(_quote_stooq("399001.SZ", "2026-12-10"))
        get.assert_not_called()

        quote = _yahoo_quote("399001.SZ", 10600.0, "2026-12-11")
        data = {"亞洲主要指數": [("深圳成分", quote)]}
        with patch("requests.get") as get:
            _refresh_stooq_fallback(data, {"399001.SZ": "2026-12-10"})
        get.assert_not_called()
        self.assertEqual(quote["price"], 10600.0)

    def test_stooq_http_error_and_empty_csv_are_unavailable_not_crash(self):
        import requests as requests_module

        with patch("requests.get", side_effect=requests_module.ConnectionError("down")):
            self.assertIsNone(_quote_stooq("^N225", "2026-12-10"))
        with patch("requests.get", return_value=_csv_response("")):
            self.assertIsNone(_quote_stooq("^N225", "2026-12-10"))
        with patch("requests.get", return_value=_csv_response("Date,Open,High,Low,Close,Volume\n")):
            self.assertIsNone(_quote_stooq("^N225", "2026-12-10"))

        quote = _yahoo_quote("^N225", 58035.65, "2026-12-11")
        data = {"亞洲主要指數": [("日經225", quote)]}
        with patch("requests.get", side_effect=requests_module.ConnectionError("down")):
            _refresh_stooq_fallback(data, {"^N225": "2026-12-10"})
        self.assertEqual(quote["price"], 58035.65)
        self.assertNotIn("fallback_used", quote)

    def test_get_all_uses_stooq_for_yahoo_hole(self):
        # End-to-end shape of run #228: Yahoo gives 12/11 intraday bars for
        # ^N225/^KS11/399001.SZ, chart-meta has no 12/10 bar, Stooq fills the
        # two it carries; Shenzhen has no Stooq symbol and stays stale.
        def _fake_quote(symbol, expected_date=None):
            if symbol in ("^N225", "^KS11", "399001.SZ"):
                return _yahoo_quote(symbol, 58035.65, "2026-12-11")
            return _yahoo_quote(symbol, 100.0, expected_date or "2026-12-10")

        def _fake_get(url, **kwargs):
            if "s=^NKX" in url:
                return _csv_response(NKX_CSV)
            if "s=^KOSPI" in url:
                return _csv_response(KOSPI_CSV)
            raise AssertionError(f"unexpected Stooq call: {url}")

        with patch("src.sources.us_market.quote", side_effect=_fake_quote), \
                patch("src.sources.us_market._quote_chart_meta", return_value=None), \
                patch("src.sources.us_market._expected_us_session_date",
                      return_value="2026-12-10"), \
                patch("requests.get", side_effect=_fake_get):
            result = get_all(expected_date="2026-12-10")

        asia = {q["symbol"]: q for _, q in result["亞洲主要指數"]}
        self.assertEqual(asia["^N225"]["price"], 59814.04)
        self.assertEqual(asia["^N225"]["date"], "2026-12-10")
        self.assertIn("Stooq", asia["^N225"]["source"])
        self.assertTrue(asia["^N225"]["ok"])
        self.assertEqual(asia["^KS11"]["price"], 5351.09)
        self.assertEqual(asia["^KS11"]["date"], "2026-12-10")
        self.assertIn("Stooq", asia["^KS11"]["source"])
        self.assertTrue(asia["^KS11"]["ok"])
        # Shenzhen: Yahoo stale, no Stooq symbol, stays unavailable.
        self.assertTrue(asia["399001.SZ"]["stale"])
        self.assertFalse(asia["399001.SZ"]["ok"])
        self.assertIsNone(asia["399001.SZ"]["price"])
        # Fresh Yahoo quotes were not replaced.
        self.assertEqual(asia["^HSI"]["price"], 100.0)
        self.assertNotIn("stooq_fallback", asia["^HSI"])


if __name__ == "__main__":
    unittest.main()

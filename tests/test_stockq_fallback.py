"""StockQ fallback for Asia and US market-index quotes (Yahoo backup).

Replaces the dead Stooq fallback (removed: Stooq answers GitHub Actions
with a JavaScript bot-verification page, run #230). Fixtures are built from
the real inline decoder scripts of the live m.stockq.org detail pages,
fetched 2026-12-11: the (pieces, seed, element id) triples below are copied
verbatim from those pages, so the decoder and the history-table parser are
tested against the site's real obfuscation. The HTTP fetch is always
mocked; unit tests never hit the live network.
"""
import contextlib
import io
import unittest
from unittest.mock import Mock, patch

from src.sources.us_market import (
    _apply_asia_freshness,
    _quote_stockq,
    _refresh_stockq_fallback,
    _stockq_decode_value,
    get_all,
)


def _decoder_script(pieces, seed, element_id):
    """Emit the inline decoder script in the exact form the StockQ page uses."""
    quoted = ",".join(f"'{p}'" for p in pieces)
    return (
        "<script>(function(){var a=[" + quoted + "],z=" + str(seed) + ";"
        "var r=function(){z=z*48271%2147483647;return z/2147483647};r();r();"
        "var o=[0,1,2];for(var i=2;i>0;i--){var j=Math.floor(r()*(i+1));"
        "var t=o[i];o[i]=o[j];o[j]=t}r();var f1=Math.floor(r()*4);r();"
        "var f2=Math.floor(r()*5);a.splice(f2,1);a.splice(f1,1);"
        "var v=['','',''];for(var i=0;i<3;i++){v[o[i]]=a[i]}"
        f"document.getElementById('{element_id}').textContent=v.join('');"
        "var q=document.currentScript;if(q){q.remove()}})();</script>"
    )


def _history_row(date, price, pct):
    """One history-table row; price/pct are (pieces, seed, element id)."""
    return (
        f'<tr><td align=center>{date}</td>'
        f'<td align=center><span id="{price[2]}"></span>'
        f'{_decoder_script(price[0], price[1], price[2])}</td>'
        f'<td align=center><span id="{pct[2]}"></span>'
        f'{_decoder_script(pct[0], pct[1], pct[2])}</td></tr>'
    )


def _history_page(rows):
    return (
        "<html><head><title>StockQ</title></head><body><table>"
        "<tr><td>Date</td><td>Price</td><td>Change%</td></tr>"
        + "".join(rows)
        + "</table></body></html>"
    )


# Real NKY (Nikkei 225) decoder triples from the live m.stockq.org page.
NKY_1211_P = (['57', '57896.', '5', '7', '371'], 1245395034, 'sqprice_22054_1375_24227')
NKY_1211_C = (['919', '21', '3.', '924', '-'], 338832265, 'sqprice_22054_1376_209369')
NKY_1210_P = (['59814.', '0', '849', '4', '438'], 1840693109, 'sqprice_22054_1383_737140')
NKY_1210_C = (['77', '0', '625', '.', '346'], 1406096159, 'sqprice_22054_1384_86071')
NKY_1209_P = (['5935', '4', '.99', '598', '550'], 118761547, 'sqprice_22054_1391_194145')
NKY_1209_C = (['-1', '613', '10', '334', '.'], 1847260793, 'sqprice_22054_1392_499348')
NKY_1208_P = (['60012', '3', '.3', '255', '855'], 491673331, 'sqprice_22054_1399_652216')
NKY_1208_C = (['576', '6', '306', '5', '0.'], 173397789, 'sqprice_22054_1400_353363')

NKY_HTML = _history_page([
    _history_row('2026/12/11', NKY_1211_P, NKY_1211_C),
    _history_row('2026/12/10', NKY_1210_P, NKY_1210_C),
    _history_row('2026/12/09', NKY_1209_P, NKY_1209_C),
    _history_row('2026/12/08', NKY_1208_P, NKY_1208_C),
])

# Same NKY history, but the 2026-12-10 row is missing: StockQ must not
# substitute the 12/09 close, and the later 12/11 intraday row must not
# be taken either.
NKY_HTML_NO_EXPECTED = _history_page([
    _history_row('2026/12/11', NKY_1211_P, NKY_1211_C),
    _history_row('2026/12/09', NKY_1209_P, NKY_1209_C),
    _history_row('2026/12/08', NKY_1208_P, NKY_1208_C),
])

# Real KOSPI decoder triples from the live m.stockq.org page.
KOSPI_1211_P = (['33.66', '1', '788', '59', '5'], 1404495994, 'sqprice_22587_3999_290545')
KOSPI_1211_C = (['6', '105', '-4.', '989', '0'], 1527620139, 'sqprice_22587_4000_475416')
KOSPI_1210_P = (['0', '183', '200', '5351.', '9'], 612866283, 'sqprice_22587_4007_316192')
KOSPI_1210_C = (['1', '610', '.7', '1', '110'], 1944322882, 'sqprice_22587_4008_841881')
KOSPI_1209_P = (['439', '6', '739', '52', '0.88'], 852584358, 'sqprice_22587_4015_181687')
KOSPI_1209_C = (['1.', '-', '27', '771', '267'], 1951301841, 'sqprice_22587_4016_823750')
KOSPI_1208_P = (['8', '332', '532', '.41', '409'], 216499659, 'sqprice_22587_4023_32884')
KOSPI_1208_C = (['945', '2', '.', '356', '00'], 1506242908, 'sqprice_22587_4024_937568')

KOSPI_HTML = _history_page([
    _history_row('2026/12/11', KOSPI_1211_P, KOSPI_1211_C),
    _history_row('2026/12/10', KOSPI_1210_P, KOSPI_1210_C),
    _history_row('2026/12/09', KOSPI_1209_P, KOSPI_1209_C),
    _history_row('2026/12/08', KOSPI_1208_P, KOSPI_1208_C),
])

# Real HSI decoder triples from the live m.stockq.org page.
HSI_1211_P = (['333', '.', '84', '378', '22087'], 974991170, 'sqprice_22587_11871_159209')
HSI_1211_C = (['-', '793', '1', '413', '.50'], 2096191264, 'sqprice_22587_11872_860379')
HSI_1210_P = (['22424.', '3', '285', '311', '4'], 211403342, 'sqprice_22587_11879_233269')
HSI_1210_C = (['398', '99', '08', '-', '0.'], 1093385306, 'sqprice_22587_11880_6403')
HSI_1209_P = (['224', '781', '116', '.29', '43'], 935072095, 'sqprice_22587_11887_342674')
HSI_1209_C = (['.4', '719', '9', '-0', '669'], 653281319, 'sqprice_22587_11888_429192')
HSI_1208_P = (['78', '2.', '2255', '491', '499'], 1735013526, 'sqprice_22587_11895_688648')
HSI_1208_C = (['.', '824', '245', '90', '0'], 704647178, 'sqprice_22587_11896_455634')

HSI_HTML = _history_page([
    _history_row('2026/12/11', HSI_1211_P, HSI_1211_C),
    _history_row('2026/12/10', HSI_1210_P, HSI_1210_C),
    _history_row('2026/12/09', HSI_1209_P, HSI_1209_C),
    _history_row('2026/12/08', HSI_1208_P, HSI_1208_C),
])

# Real SHCOMP (Shanghai Composite) decoder triples from the live page.
SHCOMP_1211_P = (['39', '500', '8', '36', '14.6'], 894404567, 'sqprice_22587_5967_489525')
SHCOMP_1211_C = (['04', '83', '119', '-1', '.'], 803295797, 'sqprice_22587_5968_89450')
SHCOMP_1210_P = (['331', '7', '3652.', '1', '439'], 1126121550, 'sqprice_22587_5975_748213')
SHCOMP_1210_C = (['205', '0', '885', '9', '.4'], 1296354589, 'sqprice_22587_5976_707418')
SHCOMP_1209_P = (['3635.', '318', '7', '0', '30'], 441047233, 'sqprice_22587_5983_240997')
SHCOMP_1209_C = (['.12', '602', '-', '0', '377'], 822455109, 'sqprice_22587_5984_962213')
SHCOMP_1208_P = (['9', '406', '5', '3639.', '429'], 1751272458, 'sqprice_22587_5991_320132')
SHCOMP_1208_C = (['0', '8', '965', '1.', '275'], 1336509166, 'sqprice_22587_5992_495885')

SHCOMP_HTML = _history_page([
    _history_row('2026/12/11', SHCOMP_1211_P, SHCOMP_1211_C),
    _history_row('2026/12/10', SHCOMP_1210_P, SHCOMP_1210_C),
    _history_row('2026/12/09', SHCOMP_1209_P, SHCOMP_1209_C),
    _history_row('2026/12/08', SHCOMP_1208_P, SHCOMP_1208_C),
])

# Real SICOM (Shenzhen Component) decoder triples from the live page.
SICOM_1211_P = (['8.06', '1', '309', '951', '057'], 225737947, 'sqprice_22587_7935_393945')
SICOM_1211_C = (['0', '507', '1', '-2.', '594'], 1059300237, 'sqprice_22587_7936_125969')
SICOM_1210_P = (['.1', '117', '0', '10795', '95'], 443225028, 'sqprice_22587_7943_974100')
SICOM_1210_C = (['330', '1', '0', '.2', '595'], 25906627, 'sqprice_22587_7944_811596')
SICOM_1209_P = (['106', '592', '67.4', '5', '76'], 1044953813, 'sqprice_22587_7951_79816')
SICOM_1209_C = (['512', '9', '-0.', '4', '736'], 1884419194, 'sqprice_22587_7952_617206')
SICOM_1208_P = (['8.', '334', '18', '447', '1076'], 391698097, 'sqprice_22587_7959_395610')
SICOM_1208_C = (['9', '5', '32', '1.', '243'], 398593471, 'sqprice_22587_7960_722744')

SICOM_HTML = _history_page([
    _history_row('2026/12/11', SICOM_1211_P, SICOM_1211_C),
    _history_row('2026/12/10', SICOM_1210_P, SICOM_1210_C),
    _history_row('2026/12/09', SICOM_1209_P, SICOM_1209_C),
    _history_row('2026/12/08', SICOM_1208_P, SICOM_1208_C),
])


def _html_response(text, content_type="text/html; charset=utf-8"):
    response = Mock()
    response.raise_for_status.return_value = None
    response.status_code = 200
    response.headers = {"Content-Type": content_type}
    response.content = text.encode("utf-8")
    response.text = text
    return response


# A page with no history table at all (e.g. a bot-check or error page).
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


class StockqDecoderTests(unittest.TestCase):
    def test_decoder_matches_real_page_values(self):
        # Real (pieces, seed) triples copied from the live NKY page.
        self.assertEqual(
            _stockq_decode_value(['59814.', '0', '849', '4', '438'], 1840693109),
            "59814.04",
        )
        # The 12/11 intraday price from the same page.
        self.assertEqual(
            _stockq_decode_value(['57', '57896.', '5', '7', '371'], 1245395034),
            "57896.75",
        )
        # The 12/10 Change% from the same page.
        self.assertEqual(
            _stockq_decode_value(['77', '0', '625', '.', '346'], 1406096159),
            "0.77",
        )

    def test_decoder_rejects_malformed_payloads(self):
        self.assertIsNone(_stockq_decode_value(['a', 'b'], 1))
        self.assertIsNone(_stockq_decode_value(['a'] * 6, 1))
        self.assertIsNone(_stockq_decode_value(['a'] * 5, 'not-a-seed'))


class StockqFallbackTests(unittest.TestCase):
    def test_quote_stockq_returns_expected_date_close_for_n225(self):
        with patch("requests.get", return_value=_html_response(NKY_HTML)) as get:
            result = _quote_stockq("^N225", "2026-12-10")
        url = get.call_args.args[0]
        self.assertEqual(url, "https://m.stockq.org/index/NKY.php")
        # The 12/10 close Yahoo was missing, not the 12/11 intraday row.
        self.assertEqual(result["price"], 59814.04)
        self.assertEqual(result["date"], "2026-12-10")
        self.assertNotEqual(result["price"], 57896.75)
        self.assertAlmostEqual(result["change"], 59814.04 - 59354.99, places=2)
        self.assertAlmostEqual(result["pct"], (59814.04 - 59354.99) / 59354.99 * 100, places=4)
        self.assertIn("StockQ", result["source"])
        self.assertTrue(result["ok"])

    def test_quote_stockq_returns_expected_date_close_for_kospi(self):
        with patch("requests.get", return_value=_html_response(KOSPI_HTML)):
            result = _quote_stockq("^KS11", "2026-12-10")
        self.assertEqual(result["price"], 5351.09)
        self.assertEqual(result["date"], "2026-12-10")
        self.assertAlmostEqual(result["change"], 5351.09 - 5260.88, places=2)
        self.assertAlmostEqual(result["pct"], (5351.09 - 5260.88) / 5260.88 * 100, places=4)
        self.assertIn("StockQ", result["source"])
        self.assertTrue(result["ok"])

    def test_stockq_request_uses_browser_user_agent(self):
        # The shared HEADERS carry a custom "daily-premarket/1.0"
        # User-Agent; StockQ must be asked with a desktop-browser one.
        with patch("requests.get", return_value=_html_response(NKY_HTML)) as get:
            self.assertIsNotNone(_quote_stockq("^N225", "2026-12-10"))
        headers = get.call_args.kwargs["headers"]
        self.assertIn("Mozilla/5.0", headers["User-Agent"])
        self.assertNotIn("daily-premarket/1.0", headers["User-Agent"])
        self.assertEqual(headers["Accept"], "text/html")

    def test_html_body_returns_none_and_logs_diagnostics(self):
        # A 2xx page with no history table must return None and log what
        # StockQ actually returned (status, content type, body length,
        # snippet) so the next failure is diagnosable instead of silent.
        response = _html_response(HTML_BODY)
        with contextlib.redirect_stdout(io.StringIO()) as out:
            with patch("requests.get", return_value=response):
                self.assertIsNone(_quote_stockq("^N225", "2026-12-10"))
        log = out.getvalue()
        self.assertIn("[WARN] stockq fallback unusable ^N225", log)
        self.assertIn("expected=2026-12-10", log)
        self.assertIn("status=200", log)
        self.assertIn("text/html; charset=utf-8", log)
        self.assertIn("Access denied", log)
        self.assertIn("body_len=", log)

    def test_empty_or_missing_row_logs_diagnostics(self):
        # Empty page, page without a history table, and a page without the
        # expected-date row all return None, and each logs the
        # unusable-response line.
        for text in ("", "<html><body>no table here</body></html>", NKY_HTML_NO_EXPECTED):
            with self.subTest(text=text[:40]):
                with contextlib.redirect_stdout(io.StringIO()) as out:
                    with patch("requests.get", return_value=_html_response(text)):
                        self.assertIsNone(_quote_stockq("^N225", "2026-12-10"))
                log = out.getvalue()
                self.assertIn("[WARN] stockq fallback unusable ^N225", log)
                self.assertIn("expected=2026-12-10", log)
                self.assertIn("status=200", log)
                self.assertIn("body_len=", log)

    def test_stale_yahoo_quote_is_replaced_by_fresh_stockq_quote(self):
        # The 2026-12-11 run #230 shape: Yahoo returned the 12/11 intraday
        # bar, which freshness rejects as look-ahead. StockQ rescues the
        # 12/10 close; without it the quote would be unavailable.
        quote = _yahoo_quote("^N225", 57896.75, "2026-12-11")
        data = {"亞洲主要指數": [("日經225", quote)]}
        with patch("requests.get", return_value=_html_response(NKY_HTML)):
            _refresh_stockq_fallback(data, {"^N225": "2026-12-10"})
        self.assertEqual(quote["price"], 59814.04)
        self.assertEqual(quote["date"], "2026-12-10")
        self.assertAlmostEqual(quote["change"], 59814.04 - 59354.99, places=2)
        self.assertIn("StockQ", quote["source"])
        self.assertTrue(quote["fallback_used"])
        self.assertTrue(quote["stockq_fallback"])

        result = _apply_asia_freshness(
            data["亞洲主要指數"],
            {"^N225": "2026-12-10"}, {"^N225": "2026-12-09"},
        )
        self.assertNotIn("stale", result[0][1])
        self.assertNotIn("lagged", result[0][1])
        self.assertTrue(result[0][1]["ok"])

    def test_stockq_without_expected_date_row_falls_through(self):
        # StockQ has 12/09 and a 12/11 intraday row but no 12/10 row: neither
        # may be substituted. The Yahoo quote stays untouched so the existing
        # freshness logic marks it stale/unavailable.
        with patch("requests.get", return_value=_html_response(NKY_HTML_NO_EXPECTED)):
            self.assertIsNone(_quote_stockq("^N225", "2026-12-10"))

        quote = _yahoo_quote("^N225", 57896.75, "2026-12-11")
        data = {"亞洲主要指數": [("日經225", quote)]}
        with patch("requests.get", return_value=_html_response(NKY_HTML_NO_EXPECTED)):
            _refresh_stockq_fallback(data, {"^N225": "2026-12-10"})
        self.assertEqual(quote["price"], 57896.75)
        self.assertEqual(quote["date"], "2026-12-11")
        self.assertNotIn("fallback_used", quote)

        result = _apply_asia_freshness(
            data["亞洲主要指數"],
            {"^N225": "2026-12-10"}, {"^N225": "2026-12-09"},
        )
        self.assertTrue(result[0][1]["stale"])
        self.assertFalse(result[0][1]["ok"])
        self.assertIsNone(result[0][1]["price"])

    def test_fresh_yahoo_quote_never_calls_stockq(self):
        quote = _yahoo_quote("^N225", 59814.04, "2026-12-10")
        data = {"亞洲主要指數": [("日經225", quote)]}
        with patch("requests.get") as get:
            _refresh_stockq_fallback(data, {"^N225": "2026-12-10"})
        get.assert_not_called()
        self.assertEqual(quote["price"], 59814.04)
        self.assertNotIn("fallback_used", quote)

    def test_shenzhen_is_covered_by_stockq(self):
        # Unlike Stooq, StockQ carries the Shenzhen Component (SICOM), so
        # all five Asia indices now have a backup.
        with patch("requests.get", return_value=_html_response(SICOM_HTML)) as get:
            result = _quote_stockq("399001.SZ", "2026-12-10")
        self.assertEqual(get.call_args.args[0], "https://m.stockq.org/index/SICOM.php")
        self.assertEqual(result["price"], 10795.10)
        self.assertEqual(result["date"], "2026-12-10")
        self.assertAlmostEqual(result["change"], 10795.10 - 10667.45, places=2)
        self.assertAlmostEqual(result["pct"], (10795.10 - 10667.45) / 10667.45 * 100, places=4)
        self.assertIn("StockQ", result["source"])
        self.assertTrue(result["ok"])

    def test_stockq_http_error_and_empty_page_are_unavailable_not_crash(self):
        import requests as requests_module

        with patch("requests.get", side_effect=requests_module.ConnectionError("down")):
            self.assertIsNone(_quote_stockq("^N225", "2026-12-10"))
        with patch("requests.get", return_value=_html_response("")):
            self.assertIsNone(_quote_stockq("^N225", "2026-12-10"))
        with patch("requests.get", return_value=_html_response("<html><body>no table</body></html>")):
            self.assertIsNone(_quote_stockq("^N225", "2026-12-10"))

        quote = _yahoo_quote("^N225", 57896.75, "2026-12-11")
        data = {"亞洲主要指數": [("日經225", quote)]}
        with patch("requests.get", side_effect=requests_module.ConnectionError("down")):
            _refresh_stockq_fallback(data, {"^N225": "2026-12-10"})
        self.assertEqual(quote["price"], 57896.75)
        self.assertNotIn("fallback_used", quote)

    def test_get_all_uses_stockq_for_yahoo_hole(self):
        # End-to-end shape of run #230: Yahoo gives 12/11 intraday bars for
        # all five Asia indices, chart-meta has no 12/10 bar, StockQ fills
        # all five it carries — including Shenzhen, which Stooq never had.
        def _fake_quote(symbol, expected_date=None):
            if symbol in ("^N225", "^KS11", "^HSI", "000001.SS", "399001.SZ"):
                return _yahoo_quote(symbol, 57896.75, "2026-12-11")
            return _yahoo_quote(symbol, 100.0, expected_date or "2026-12-10")

        pages = {
            "index/NKY.php": NKY_HTML,
            "index/KOSPI.php": KOSPI_HTML,
            "index/HSI.php": HSI_HTML,
            "index/SHCOMP.php": SHCOMP_HTML,
            "index/SICOM.php": SICOM_HTML,
        }

        def _fake_get(url, **kwargs):
            for key, page in pages.items():
                if key in url:
                    return _html_response(page)
            raise AssertionError(f"unexpected StockQ call: {url}")

        with patch("src.sources.us_market.quote", side_effect=_fake_quote), \
                patch("src.sources.us_market._quote_chart_meta", return_value=None), \
                patch("src.sources.us_market._expected_us_session_date",
                      return_value="2026-12-10"), \
                patch("requests.get", side_effect=_fake_get):
            result = get_all(expected_date="2026-12-10")

        asia = {q["symbol"]: q for _, q in result["亞洲主要指數"]}
        expected_prices = {
            "^N225": 59814.04, "^KS11": 5351.09, "^HSI": 22424.43,
            "000001.SS": 3652.71, "399001.SZ": 10795.10,
        }
        for symbol, price in expected_prices.items():
            with self.subTest(symbol=symbol):
                self.assertEqual(asia[symbol]["price"], price)
                self.assertEqual(asia[symbol]["date"], "2026-12-10")
                self.assertIn("StockQ", asia[symbol]["source"])
                self.assertTrue(asia[symbol]["ok"])
                self.assertTrue(asia[symbol]["stockq_fallback"])

    def test_us_index_stockq_codes_and_refresh(self):
        # 2026-12-23: Yahoo ^DJI meta stuck on 12/21 while ^GSPC recovered
        # via chart-meta. StockQ carries all six US indices; codes verified
        # live against 12/22 closes (INDU 49,781.23 etc.).
        from src.sources.us_market import _STOCKQ_SYMBOLS
        self.assertEqual(
            {k: _STOCKQ_SYMBOLS[k] for k in
             ("^GSPC", "^IXIC", "^NDX", "^DJI", "^SOX", "^VIX")},
            {"^GSPC": "SPX", "^IXIC": "CCMP", "^NDX": "NDX",
             "^DJI": "INDU", "^SOX": "SOX", "^VIX": "VIX"})
        stale = _yahoo_quote("^DJI", 49799.80, "2026-12-21")
        fresh = _yahoo_quote("^GSPC", 7318.07, "2026-12-22")
        data = {"美股指數": [("S&P 500", fresh), ("Dow Jones", stale)]}
        candidate = {"symbol": "^DJI", "price": 49781.23, "change": -18.60,
                     "pct": -0.037, "date": "2026-12-22",
                     "source": "StockQ 備援（指數明細頁）", "ok": True}
        with patch("src.sources.us_market._quote_stockq",
                   return_value=candidate) as fetch:
            _refresh_stockq_fallback(data, {}, "2026-12-22")
        fetch.assert_called_once_with("^DJI", "2026-12-22")
        self.assertEqual(stale["price"], 49781.23)
        self.assertTrue(stale["stockq_fallback"])
        self.assertNotIn("fallback_used", fresh)


if __name__ == "__main__":
    unittest.main()

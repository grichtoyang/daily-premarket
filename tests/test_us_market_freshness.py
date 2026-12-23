import unittest
from datetime import datetime, timezone
from unittest.mock import patch

import pandas as pd

from src.sources.us_market import (
    _apply_asia_freshness, _apply_adr_freshness, _expected_us_session_date,
    _expected_asia_session_dates, _expected_exchange_session_on_or_before,
    _previous_asia_session_dates, _quote_chart_meta, _refresh_stale_market_quotes,
    get_all,
)


class AsianMarketFreshnessTests(unittest.TestCase):
    def _rows(self, dates):
        return [
            (name, {
                "symbol": symbol,
                "price": price,
                "change": 10.0,
                "pct": 1.0,
                "date": day,
                "source": "Yahoo Finance Chart API",
                "ok": True,
            })
            for name, symbol, price, day in dates
        ]

    def test_one_session_old_batch_is_now_unavailable(self):
        # 2026-12-11 rule: missing data is preferable to carrying an outdated
        # quote. A previous-session close is no longer kept with a lag label.
        rows = self._rows([
            ("日經225", "^N225", 59444.21, "2026-11-19"),
            ("韓國KOSPI", "^KS11", 5137.89, "2026-11-19"),
            ("香港恆生", "^HSI", 22841.62, "2026-11-19"),
        ])
        expected = {"^N225": "2026-11-20", "^KS11": "2026-11-20", "^HSI": "2026-11-20"}
        previous = {"^N225": "2026-11-19", "^KS11": "2026-11-19", "^HSI": "2026-11-19"}

        result = _apply_asia_freshness(rows, expected, previous)

        for _, quote in result:
            self.assertNotIn("lagged", quote)
            self.assertTrue(quote["stale"])
            self.assertFalse(quote["ok"])
            self.assertIsNone(quote["price"])
            self.assertIsNone(quote["change"])
            self.assertIsNone(quote["pct"])
            self.assertEqual(quote["date"], "2026-11-19")
            self.assertTrue(quote["stale_reason"])
            self.assertIn("上一交易日收盤", quote["stale_reason"])

    def test_two_sessions_old_batch_is_still_blanked(self):
        rows = self._rows([
            ("日經225", "^N225", 59444.21, "2026-11-18"),
            ("香港恆生", "^HSI", 22841.62, "2026-11-18"),
        ])

        result = _apply_asia_freshness(
            rows,
            {"^N225": "2026-11-20", "^HSI": "2026-11-20"},
            {"^N225": "2026-11-19", "^HSI": "2026-11-19"},
        )

        for _, quote in result:
            self.assertTrue(quote["stale"])
            self.assertFalse(quote["ok"])
            self.assertIsNone(quote["price"])
            self.assertIsNone(quote["change"])
            self.assertIsNone(quote["pct"])
            self.assertEqual(quote["date"], "2026-11-18")
            self.assertTrue(quote["stale_reason"])
            self.assertIn("不一致", quote["stale_reason"])

    def test_older_quote_without_previous_info_still_fails_closed(self):
        # Legacy callers (plain date, no previous-session mapping) keep the old
        # fail-closed behaviour; this is what v9_pro_builder's self-test relies on.
        rows = self._rows([
            ("日經225", "^N225", 59444.21, "2026-11-19"),
        ])

        result = _apply_asia_freshness(rows, "2026-11-20")

        quote = result[0][1]
        self.assertTrue(quote["stale"])
        self.assertFalse(quote["ok"])
        self.assertIsNone(quote["price"])
        self.assertIn("不一致", quote["stale_reason"])

    def test_quote_dated_after_expected_is_rejected(self):
        # The 2026-11-26 report carried 2026-11-27 intraday prices for T0 11-26;
        # a quote newer than the T0-anchored expected date must never be accepted.
        rows = self._rows([("日經225", "^N225", 57485.82, "2026-11-27")])

        result = _apply_asia_freshness(
            rows, {"^N225": "2026-11-26"}, {"^N225": "2026-11-25"},
        )

        quote = result[0][1]
        self.assertTrue(quote["stale"])
        self.assertFalse(quote["ok"])
        self.assertIsNone(quote["price"])
        self.assertIn("T0 之後", quote["stale_reason"])

    def test_batch_with_t0_data_is_not_rejected(self):
        rows = self._rows([
            ("日經225", "^N225", 56000.0, "2026-11-20"),
            ("韓國KOSPI", "^KS11", 48000.0, "2026-11-20"),
        ])

        result = _apply_asia_freshness(rows, "2026-11-20")

        for _, quote in result:
            self.assertNotIn("stale", quote)
            self.assertTrue(quote["ok"])
            self.assertIsNotNone(quote["price"])

    def test_older_single_market_is_unavailable_while_fresh_market_passes(self):
        # Freshness is evaluated per index; another market's T0 quote cannot
        # make this older quote appear current. A previous-session close is
        # unavailable, not kept with a lag label.
        rows = self._rows([
            ("日經225", "^N225", 56000.0, "2026-11-20"),
            ("香港恆生", "^HSI", 22841.62, "2026-11-19"),
        ])

        result = _apply_asia_freshness(
            rows,
            {"^N225": "2026-11-20", "^HSI": "2026-11-20"},
            {"^N225": "2026-11-19", "^HSI": "2026-11-19"},
        )

        self.assertFalse(result[0][1].get("stale", False))
        self.assertNotIn("lagged", result[0][1])
        self.assertEqual(result[0][1]["price"], 56000.0)
        self.assertTrue(result[1][1]["stale"])
        self.assertFalse(result[1][1]["ok"])
        self.assertIsNone(result[1][1]["price"])
        self.assertEqual(result[1][1]["date"], "2026-11-19")
        self.assertIn("上一交易日收盤", result[1][1]["stale_reason"])


    def test_asia_freshness_uses_exchange_specific_expected_dates(self):
        rows = self._rows([
            ("日經225", "^N225", 56000.0, "2026-11-26"),
            ("香港恆生", "^HSI", 22000.0, "2026-11-27"),
        ])
        expected = {"^N225": "2026-11-26", "^HSI": "2026-11-27"}
        result = _apply_asia_freshness(rows, expected)
        self.assertTrue(result[0][1]["ok"])
        self.assertFalse(result[0][1].get("stale", False))
        self.assertTrue(result[1][1]["ok"])
        self.assertFalse(result[1][1].get("stale", False))

    def test_missing_asia_quote_is_marked_stale(self):
        rows = self._rows([("日經225", "^N225", None, None)])
        result = _apply_asia_freshness(rows, {"^N225": "2026-11-27"})
        quote = result[0][1]
        self.assertTrue(quote["stale"])
        self.assertFalse(quote["ok"])
        self.assertIsNone(quote["price"])
        self.assertIn("本次未取得報價", quote["stale_reason"])

    def test_asia_calendar_dates_are_resolved_per_exchange(self):
        expected = {"JPX": "2026-11-27", "XKRX": "2026-11-27",
                    "HKEX": "2026-11-27", "SSE": "2026-11-27"}
        with patch(
            "src.sources.us_market._expected_exchange_session_date",
            side_effect=lambda calendar, timezone_name, now: expected[calendar],
        ):
            result = _expected_asia_session_dates(
                datetime(2026, 11, 28, 1, 45, tzinfo=timezone.utc)
            )
        self.assertEqual(result, {
            "^N225": "2026-11-27", "^KS11": "2026-11-27",
            "^HSI": "2026-11-27", "000001.SS": "2026-11-27",
            "399001.SZ": "2026-11-27",
        })

    def test_expected_asia_dates_anchor_to_t0_not_wall_clock(self):
        # 2026-11-23 is a JPX holiday (Labour Thanksgiving Day); T0 anchoring
        # must give ^N225 the previous JPX session 2026-11-20, and the result
        # must not move when the run happens days later.
        early = _expected_asia_session_dates(
            datetime(2026, 11, 24, 16, 15, tzinfo=timezone.utc), t0="2026-11-23"
        )
        late = _expected_asia_session_dates(
            datetime(2026, 11, 26, 9, 0, tzinfo=timezone.utc), t0="2026-11-23"
        )
        self.assertEqual(early, late)
        self.assertEqual(early["^N225"], "2026-11-20")
        self.assertEqual(early["^KS11"], "2026-11-23")
        self.assertEqual(early["^HSI"], "2026-11-23")
        self.assertEqual(early["000001.SS"], "2026-11-23")
        self.assertEqual(early["399001.SZ"], "2026-11-23")

    def test_expected_exchange_session_on_or_before_t0(self):
        self.assertEqual(_expected_exchange_session_on_or_before("JPX", "2026-11-23"), "2026-11-20")
        self.assertEqual(_expected_exchange_session_on_or_before("JPX", "2026-11-20"), "2026-11-20")
        self.assertEqual(_expected_exchange_session_on_or_before("SSE", "2026-11-23"), "2026-11-23")

    def test_previous_asia_session_dates(self):
        result = _previous_asia_session_dates({
            "^N225": "2026-11-20", "^KS11": "2026-11-20", "^HSI": "2026-11-20",
            "000001.SS": "2026-11-20", "399001.SZ": "2026-11-20",
        })
        self.assertEqual(result, {
            "^N225": "2026-11-19", "^KS11": "2026-11-19", "^HSI": "2026-11-19",
            "000001.SS": "2026-11-19", "399001.SZ": "2026-11-19",
        })

    def test_get_all_anchors_asia_to_t0(self):
        seen = {}

        def _fake_quote(symbol, expected_date=None):
            seen[symbol] = expected_date
            return {"symbol": symbol, "price": 100.0, "change": 1.0, "pct": 1.0,
                    "date": expected_date, "retrieved_at": "2026-11-24T00:00:00+00:00",
                    "exchange_timezone": "Asia/Tokyo", "source": "mock", "ok": True}

        with patch("src.sources.us_market.quote", side_effect=_fake_quote), \
                patch("src.sources.us_market._expected_us_session_date",
                      return_value="2026-11-24"):
            result = get_all(expected_date="2026-11-23")
        self.assertEqual(seen["^N225"], "2026-11-20")
        self.assertEqual(seen["^HSI"], "2026-11-23")
        for _, q in result["亞洲主要指數"]:
            self.assertNotIn("stale", q)
            self.assertTrue(q["ok"])


    def test_quote_prefers_fresher_meta_timestamp_over_stale_daily_bars(self):
        meta_time = int(datetime(2026, 11, 27, 6, 30, tzinfo=timezone.utc).timestamp())
        old_bar_time = int(datetime(2026, 11, 26, 6, 30, tzinfo=timezone.utc).timestamp())
        response = unittest.mock.Mock()
        response.raise_for_status.return_value = None
        response.json.return_value = {"chart": {"result": [{
            "meta": {
                "regularMarketPrice": 60000.0, "chartPreviousClose": 59000.0,
                "regularMarketTime": meta_time, "exchangeTimezoneName": "Asia/Tokyo",
            },
            "timestamp": [old_bar_time],
            "indicators": {"quote": [{"close": [58000.0]}]},
        }]}}
        with patch("requests.get", return_value=response):
            from src.sources.us_market import quote
            result = quote("^N225")
        self.assertEqual(result["price"], 60000.0)
        self.assertEqual(result["date"], "2026-11-27")
        self.assertEqual(result["change"], 2000.0)
        self.assertAlmostEqual(result["pct"], 2000 / 58000 * 100)
        self.assertIn("meta.regularMarketPrice", result["source"])


    def test_quote_ignores_newer_intraday_meta_when_report_requires_previous_close(self):
        meta_time = int(datetime(2026, 11, 30, 2, 0, tzinfo=timezone.utc).timestamp())
        bar_times = [
            int(datetime(2026, 11, 26, 6, 30, tzinfo=timezone.utc).timestamp()),
            int(datetime(2026, 11, 27, 6, 30, tzinfo=timezone.utc).timestamp()),
        ]
        response = unittest.mock.Mock()
        response.raise_for_status.return_value = None
        response.json.return_value = {"chart": {"result": [{
            "meta": {
                "regularMarketPrice": 60000.0, "chartPreviousClose": 59000.0,
                "regularMarketTime": meta_time, "exchangeTimezoneName": "Asia/Tokyo",
            },
            "timestamp": bar_times,
            "indicators": {"quote": [{"close": [58000.0, 59000.0]}]},
        }]}}
        with patch("requests.get", return_value=response):
            from src.sources.us_market import quote
            result = quote("^N225", expected_date="2026-11-27")
        self.assertEqual(result["price"], 59000.0)
        self.assertEqual(result["date"], "2026-11-27")
        self.assertEqual(result["change"], 1000.0)

    def test_quote_uses_previous_daily_bar_not_stale_meta_previous_close(self):
        meta_time = int(datetime(2026, 11, 27, 6, 30, tzinfo=timezone.utc).timestamp())
        bar_times = [
            int(datetime(2026, 11, 25, 6, 30, tzinfo=timezone.utc).timestamp()),
            int(datetime(2026, 11, 26, 6, 30, tzinfo=timezone.utc).timestamp()),
        ]
        response = unittest.mock.Mock()
        response.raise_for_status.return_value = None
        response.json.return_value = {"chart": {"result": [{
            "meta": {
                "regularMarketPrice": 60000.0, "chartPreviousClose": 50000.0,
                "regularMarketTime": meta_time, "exchangeTimezoneName": "Asia/Tokyo",
            },
            "timestamp": bar_times,
            "indicators": {"quote": [{"close": [57000.0, 58000.0]}]},
        }]}}
        with patch("requests.get", return_value=response):
            from src.sources.us_market import quote
            result = quote("^N225")
        self.assertEqual(result["price"], 60000.0)
        self.assertEqual(result["date"], "2026-11-27")
        self.assertEqual(result["change"], 2000.0)
        self.assertAlmostEqual(result["pct"], 2000 / 58000 * 100)

    def test_fx_quote_uses_new_york_session_date_when_vendor_timezone_rolls_to_saturday(self):
        meta_time = int(datetime(2026, 11, 28, 4, 51, tzinfo=timezone.utc).timestamp())
        bar_times = [
            int(datetime(2026, 11, 26, 21, 0, tzinfo=timezone.utc).timestamp()),
            int(datetime(2026, 11, 27, 21, 0, tzinfo=timezone.utc).timestamp()),
        ]
        response = unittest.mock.Mock()
        response.raise_for_status.return_value = None
        response.json.return_value = {"chart": {"result": [{
            "meta": {
                "regularMarketPrice": 1333.90, "regularMarketTime": meta_time,
                "exchangeTimezoneName": "Europe/London",
            },
            "timestamp": bar_times,
            "indicators": {"quote": [{"close": [1343.53, 1333.90]}]},
        }]}}
        with patch("requests.get", return_value=response):
            from src.sources.us_market import quote
            result = quote("KRW=X")
        self.assertEqual(result["date"], "2026-11-27")
        self.assertEqual(result["exchange_timezone"], "America/New_York")
        self.assertAlmostEqual(result["change"], -9.63, places=2)
        self.assertAlmostEqual(result["pct"], -9.63 / 1343.53 * 100, places=4)

    def test_chart_meta_fallback_requires_a_previous_close(self):
        timestamp = int(datetime(2026, 11, 27, 21, 0, tzinfo=timezone.utc).timestamp())
        response = unittest.mock.Mock()
        response.raise_for_status.return_value = None
        response.json.return_value = {"chart": {"result": [{
            "meta": {
                "regularMarketPrice": 353.34, "regularMarketTime": timestamp,
                "exchangeTimezoneName": "America/New_York",
            },
            "timestamp": [timestamp],
            "indicators": {"quote": [{"close": [353.34]}]},
        }]}}
        with patch("requests.get", return_value=response):
            self.assertIsNone(_quote_chart_meta("TSM", "2026-11-27"))

    def test_chart_meta_fallback_parses_exchange_timestamp_without_v7_quote(self):
        timestamp = int(datetime(2026, 11, 27, 21, 0, tzinfo=timezone.utc).timestamp())
        response = unittest.mock.Mock()
        response.raise_for_status.return_value = None
        response.json.return_value = {"chart": {"result": [{
            "meta": {
                "regularMarketPrice": 353.34, "chartPreviousClose": 300.00,
                "regularMarketTime": timestamp, "exchangeTimezoneName": "America/New_York",
            },
            "timestamp": [
                int(datetime(2026, 11, 26, 21, 0, tzinfo=timezone.utc).timestamp()),
                timestamp,
            ],
            "indicators": {"quote": [{"close": [342.34, 350.00]}]},
        }]}}
        with patch("requests.get", return_value=response):
            result = _quote_chart_meta("TSM", "2026-11-27")
        self.assertEqual(result["date"], "2026-11-27")
        self.assertEqual(result["price"], 353.34)
        self.assertAlmostEqual(result["change"], 11.0)
        self.assertAlmostEqual(result["pct"], 11.0 / 342.34 * 100)
        self.assertIn("Chart API meta fallback", result["source"])

    def test_stale_chart_quote_is_replaced_only_by_matching_fallback_date(self):
        chart_quote = {
            "symbol": "^N225", "price": 59000.0, "change": 10.0, "pct": 0.1,
            "date": "2026-11-26", "source": "Yahoo Finance Chart API", "ok": True,
        }
        fresh_quote = {
            "symbol": "^N225", "price": 60000.0, "change": 1000.0, "pct": 1.69,
            "date": "2026-11-27", "retrieved_at": "2026-11-28T01:45:00+00:00",
            "exchange_timezone": "Asia/Tokyo",
            "source": "Yahoo Finance Chart API meta fallback", "ok": True,
        }
        data = {"亞洲主要指數": [("日經225", chart_quote)]}
        with patch("src.sources.us_market._quote_chart_meta", return_value=fresh_quote):
            _refresh_stale_market_quotes(data, {"^N225": "2026-11-27"}, None)
        self.assertEqual(chart_quote["price"], 60000.0)
        self.assertEqual(chart_quote["date"], "2026-11-27")
        self.assertTrue(chart_quote["fallback_used"])


    def test_fresh_dated_quote_with_missing_change_is_refreshed(self):
        chart_quote = {
            "symbol": "^N225", "price": 60000.0, "change": None, "pct": None,
            "date": "2026-11-27", "source": "Yahoo Finance Chart API", "ok": False,
        }
        fresh_quote = {
            "symbol": "^N225", "price": 60000.0, "change": 1000.0, "pct": 1.69,
            "date": "2026-11-27", "retrieved_at": "2026-11-28T01:45:00+00:00",
            "exchange_timezone": "Asia/Tokyo",
            "source": "Yahoo Finance Chart API meta fallback", "ok": True,
        }
        data = {"亞洲主要指數": [("日經225", chart_quote)]}
        with patch("src.sources.us_market._quote_chart_meta", return_value=fresh_quote):
            _refresh_stale_market_quotes(data, {"^N225": "2026-11-27"}, None)
        self.assertEqual(chart_quote["change"], 1000.0)
        self.assertEqual(chart_quote["pct"], 1.69)
        self.assertTrue(chart_quote["fallback_used"])

    def test_stale_fallback_quote_is_not_used(self):
        chart_quote = {
            "symbol": "^N225", "price": 59000.0, "change": 10.0, "pct": 0.1,
            "date": "2026-11-26", "source": "Yahoo Finance Chart API", "ok": True,
        }
        stale_fallback = {
            "symbol": "^N225", "price": 58000.0, "change": -1000.0, "pct": -1.7,
            "date": "2026-11-25", "source": "Yahoo Finance Quote API v7", "ok": True,
        }
        data = {"亞洲主要指數": [("日經225", chart_quote)]}
        with patch("src.sources.us_market._quote_chart_meta", return_value=stale_fallback):
            _refresh_stale_market_quotes(data, {"^N225": "2026-11-27"}, None)
        self.assertEqual(chart_quote["price"], 59000.0)
        self.assertNotIn("fallback_used", chart_quote)

    def test_missing_expected_date_preserves_legacy_behavior(self):
        rows = self._rows([
            ("日經225", "^N225", 59444.21, "2026-11-19"),
        ])

        result = _apply_asia_freshness(rows, None)

        self.assertEqual(result[0][1]["price"], 59444.21)
        self.assertNotIn("stale", result[0][1])



class ADRMarketFreshnessTests(unittest.TestCase):
    def _rows(self, dates):
        return [
            (name, {
                "symbol": symbol, "price": price, "change": 1.5, "pct": 1.0,
                "date": day, "source": "Yahoo Finance Chart API", "ok": True,
            })
            for name, symbol, price, day in dates
        ]

    def test_each_adr_must_match_latest_closed_us_session(self):
        rows = self._rows([
            ("台積電ADR", "TSM", 353.34, "2026-11-27"),
            ("聯電ADR", "UMC", 13.19, "2026-11-25"),
            ("日月光ADR", "ASX", 31.34, "2026-11-27"),
        ])
        result = _apply_adr_freshness(rows, "2026-11-27")
        self.assertTrue(result[0][1]["ok"])
        self.assertTrue(result[0][1]["price"])
        self.assertTrue(result[1][1]["stale"])
        self.assertFalse(result[1][1]["ok"])
        self.assertIsNone(result[1][1]["price"])
        self.assertIsNone(result[1][1]["change"])
        self.assertIsNone(result[1][1]["pct"])
        self.assertEqual(result[1][1]["date"], "2026-11-25")
        self.assertTrue(result[2][1]["ok"])

    def test_missing_date_is_rejected(self):
        rows = self._rows([("台積電ADR", "TSM", 353.34, None)])
        result = _apply_adr_freshness(rows, "2026-11-27")
        self.assertTrue(result[0][1]["stale"])
        self.assertIsNone(result[0][1]["price"])

    def test_missing_price_is_marked_stale_to_block_same_t0_carry_forward(self):
        rows = self._rows([("台積電ADR", "TSM", None, None)])
        result = _apply_adr_freshness(rows, "2026-11-27")
        quote = result[0][1]
        self.assertTrue(quote["stale"])
        self.assertFalse(quote["ok"])
        self.assertIsNone(quote["price"])
        self.assertIsNone(quote["change"])
        self.assertIsNone(quote["pct"])
        self.assertIn("本次未取得可驗證報價", quote["stale_reason"])

    def test_unavailable_calendar_fails_closed(self):
        rows = self._rows([("台積電ADR", "TSM", 353.34, "2026-11-27")])
        result = _apply_adr_freshness(rows, None)
        self.assertTrue(result[0][1]["stale"])
        self.assertIn("無法驗證美國交易日", result[0][1]["stale_reason"])
        self.assertIsNone(result[0][1]["price"])

    def test_nyse_calendar_uses_last_fully_closed_session_and_holiday_schedule(self):
        schedule = pd.DataFrame(
            {"market_close": pd.to_datetime([
                "2026-11-25T21:00:00Z", "2026-11-27T18:00:00Z"
            ], utc=True)},
            index=pd.to_datetime(["2026-11-25", "2026-11-27"]),
        )
        calendar = unittest.mock.Mock()
        calendar.schedule.return_value = schedule
        with patch("pandas_market_calendars.get_calendar", return_value=calendar):
            # Friday's early close has passed; the calendar skips Thanksgiving.
            actual = _expected_us_session_date(
                datetime(2026, 11, 27, 19, 0, tzinfo=timezone.utc)
            )
        self.assertEqual(actual, "2026-11-27")

    def test_before_market_close_uses_previous_completed_session(self):
        schedule = pd.DataFrame(
            {"market_close": pd.to_datetime([
                "2026-11-25T21:00:00Z", "2026-11-27T18:00:00Z"
            ], utc=True)},
            index=pd.to_datetime(["2026-11-25", "2026-11-27"]),
        )
        calendar = unittest.mock.Mock()
        calendar.schedule.return_value = schedule
        with patch("pandas_market_calendars.get_calendar", return_value=calendar):
            actual = _expected_us_session_date(
                datetime(2026, 11, 27, 17, 0, tzinfo=timezone.utc)
            )
        self.assertEqual(actual, "2026-11-25")


if __name__ == "__main__":
    unittest.main()


class USIndexAndContinuousFreshnessTests(unittest.TestCase):
    """2026-12-23: S&P/Dow stale closes counted as zero missing."""

    def _rows(self, dates):
        return [
            (name, {"symbol": symbol, "price": price, "change": 1.0,
                    "pct": 0.1, "date": day,
                    "source": "Yahoo Finance Chart API", "ok": True})
            for name, symbol, price, day in dates
        ]

    def test_us_index_previous_session_close_is_unavailable(self):
        from src.sources.us_market import _apply_session_freshness
        rows = self._rows([
            ("S&P 500", "^GSPC", 7349.16, "2026-12-21"),
            ("Nasdaq Composite", "^IXIC", 24745.98, "2026-12-22"),
            ("Dow Jones", "^DJI", 49799.80, "2026-12-21"),
        ])
        result = _apply_session_freshness(rows, "2026-12-22", "美國")
        self.assertTrue(result[0][1]["stale"])
        self.assertIsNone(result[0][1]["price"])
        self.assertFalse(result[1][1].get("stale", False))
        self.assertEqual(result[1][1]["price"], 24745.98)
        self.assertTrue(result[2][1]["stale"])
        self.assertIsNone(result[2][1]["price"])

    def test_continuous_quote_before_t0_is_stale_at_or_after_t0_passes(self):
        from src.sources.us_market import _apply_continuous_freshness
        rows = self._rows([
            ("S&P500期貨", "ES=F", 7387.75, "2026-12-21"),
            ("USD/TWD", "TWD=X", 33.08, "2026-12-22"),
            ("Bitcoin", "BTC-USD", 47480.43, "2026-12-23"),
            ("黃金期貨", "GC=F", None, None),
        ])
        result = _apply_continuous_freshness(rows, "2026-12-22")
        self.assertTrue(result[0][1]["stale"])
        self.assertIsNone(result[0][1]["price"])
        self.assertFalse(result[1][1].get("stale", False))
        self.assertFalse(result[2][1].get("stale", False))
        # Missing price stays fillable by same-T0 protect merge.
        self.assertFalse(result[3][1].get("stale", False))

    def test_get_all_rejects_stale_us_index_and_recovers_via_chart_meta(self):
        def _fake_quote(symbol, expected_date=None):
            if symbol == "^GSPC":
                return {"symbol": symbol, "price": 7349.16, "change": 47.83,
                        "pct": 0.66, "date": "2026-12-21", "source": "mock",
                        "ok": False}
            return {"symbol": symbol, "price": 100.0, "change": 1.0,
                    "pct": 1.0, "date": expected_date or "2026-12-22",
                    "source": "mock", "ok": True}

        fresh = {"symbol": "^GSPC", "price": 7400.0, "change": 50.84,
                 "pct": 0.69, "date": "2026-12-22",
                 "source": "Yahoo Finance Chart API daily-bar fallback",
                 "ok": True}
        with patch("src.sources.us_market.quote", side_effect=_fake_quote), \
                patch("src.sources.us_market._quote_chart_meta",
                      return_value=fresh):
            result = get_all(expected_date="2026-12-22")
        sp = dict(result["美股指數"])["S&P 500"]
        self.assertEqual(sp["price"], 7400.0)
        self.assertEqual(sp["date"], "2026-12-22")
        self.assertTrue(sp["fallback_used"])

    def test_get_all_stale_us_index_without_fallback_counts_missing(self):
        def _fake_quote(symbol, expected_date=None):
            if symbol in ("^GSPC", "^DJI"):
                return {"symbol": symbol, "price": 100.0, "change": 1.0,
                        "pct": 1.0, "date": "2026-12-21", "source": "mock",
                        "ok": False}
            return {"symbol": symbol, "price": 100.0, "change": 1.0,
                    "pct": 1.0, "date": expected_date or "2026-12-22",
                    "source": "mock", "ok": True}

        with patch("src.sources.us_market.quote", side_effect=_fake_quote), \
                patch("src.sources.us_market._quote_chart_meta",
                      return_value=None), \
                patch("src.sources.us_market._quote_stockq",
                      return_value=None):
            result = get_all(expected_date="2026-12-22")
        us = dict(result["美股指數"])
        for name in ("S&P 500", "Dow Jones"):
            self.assertTrue(us[name]["stale"])
            self.assertIsNone(us[name]["price"])
        from src.fetch_data import _market_coverage, _quote_stale_note
        _, unavailable = _market_coverage(result)
        self.assertTrue(any("^GSPC" in item for item in unavailable))
        self.assertTrue(any("^DJI" in item for item in unavailable))
        note = _quote_stale_note(result)
        self.assertIn("QUOTE_STALE_SYMBOLS:^GSPC", note)
        self.assertIn("QUOTE_STALE_SYMBOLS:^DJI", note)

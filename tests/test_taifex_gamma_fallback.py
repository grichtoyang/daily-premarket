import unittest
from unittest.mock import Mock, patch

from src.sources.taifex import (
    BASE, DATE_EPS, TXO_CHAIN_EPS, BUILD_INITIAL_EPS, _LAST_FETCH_ERRORS, _get, _fetch_initial_batch, _gamma_status, _chain_rollover,
    _sync_gamma_unavailable, _valid_gex_levels, _complete_sum, _complete_ratio, _oi_distribution,
    _gamma_proxy_fallback,
    _gamma_expiry_metadata,
    _options_chain_oi_change_diagnostic,
)


class GammaFallbackAvailabilityTests(unittest.TestCase):

    def test_initial_batch_submits_all_endpoints_to_bounded_executor(self):
        calls = []

        def fetch(ep, day):
            calls.append((ep, day))
            return {"endpoint": ep, "date": day}

        with patch("src.sources.taifex.ThreadPoolExecutor") as executor:
            pool = executor.return_value.__enter__.return_value

            def fake_submit(fn, ep, day):
                future = Mock()
                future.result.return_value = fn(ep, day)
                return future

            pool.submit.side_effect = fake_submit
            result = _fetch_initial_batch(fetch, "2026-11-30")

        self.assertEqual(executor.call_args.kwargs["max_workers"], 4)
        self.assertEqual(pool.submit.call_count, len(BUILD_INITIAL_EPS))
        self.assertEqual(set(result), set(BUILD_INITIAL_EPS))
        self.assertTrue(all(result[ep]["endpoint"] == ep for ep in BUILD_INITIAL_EPS))
        self.assertTrue(all(day == "2026-11-30" for _, day in calls))

    def test_build_initial_fetch_excludes_unused_legacy_market_structure_endpoint(self):
        self.assertNotIn("options-market-structure", BUILD_INITIAL_EPS)
        self.assertIn("options-gamma-levels", DATE_EPS)
        self.assertIn("options-market-structure-compact", DATE_EPS)
        self.assertIn("options-key-levels", BUILD_INITIAL_EPS)
        self.assertIn("futures-options-chain", DATE_EPS)

    def test_compact_proxy_fallback_searches_flip_independently_of_wall(self):
        payloads = {
            "2026-11-05": {"data": {"gamma": {
                "gamma_wall_proxy": 38900, "gamma_flip_proxy": None,
                "contract_month": "202612W1", "expiry_date": "2026-12-02",
            }, "call_wall": {"strike": 39000}}},
            "2026-11-04": {"data": {"gamma": {
                "gamma_wall_proxy": 38800, "gamma_flip_proxy": 39750.5,
                "contract_month": "202611F4", "expiry_date": "2026-11-27",
                "gamma_flip_diagnostics": {"zero_crossings": 1},
            }}},
        }
        result = _gamma_proxy_fallback(
            lambda day: payloads[day], ["2026-11-05", "2026-11-04"])
        self.assertEqual(result["wall"], 38900)
        self.assertEqual(result["wall_date"], "2026-11-05")
        self.assertEqual(result["flip"], 39750.5)
        self.assertEqual(result["flip_date"], "2026-11-04")
        self.assertEqual(result["flip_meta"]["contract_month"], "202611F4")
        self.assertEqual(result["flip_meta"]["expiry_date"], "2026-11-27")
        self.assertEqual(result["flip_meta"]["gamma_flip_diagnostics"], {"zero_crossings": 1})
        self.assertEqual(result["wall_meta"]["contract_month"], "202612W1")

        self.assertEqual(result["payload"]["data"]["gamma"]["gamma_flip_proxy"], 39750.5)
        self.assertEqual(result["payload"]["data"]["call_wall"]["strike"], 39000)

    def test_compact_proxy_fallback_does_not_rescan_primary_gamma_wall(self):
        queried = []
        payload = {"date": "2026-11-06", "data": {"gamma": {
            "gamma_wall_proxy": 38900, "gamma_flip_proxy": 39750.5,
        }}}
        result = _gamma_proxy_fallback(
            lambda day: queried.append(day) or payload,
            ["2026-11-06", "2026-11-05", "2026-11-04"],
            initial_wall=38800,
        )
        self.assertEqual(queried, ["2026-11-06"])
        self.assertEqual(result["wall"], 38800)
        self.assertIsNone(result["wall_date"])
        self.assertEqual(result["flip"], 39750.5)
        self.assertEqual(result["flip_date"], "2026-11-06")

    def test_compact_proxy_fallback_skips_all_requests_when_primary_has_both_fields(self):
        queried = []
        result = _gamma_proxy_fallback(
            lambda day: queried.append(day),
            [],
            initial_wall=38800,
            initial_flip=39750.5,
        )
        self.assertEqual(queried, [])
        self.assertEqual(result["wall"], 38800)
        self.assertEqual(result["flip"], 39750.5)
        self.assertIsNone(result["payload"])

    def test_compact_proxy_fallback_stops_when_both_fields_are_found(self):
        queried = []
        payload = {"data": {"gamma": {
            "gamma_wall_proxy": 38900, "gamma_flip_proxy": 39750.5,
        }}}
        result = _gamma_proxy_fallback(
            lambda day: queried.append(day) or payload,
            ["2026-11-06", "2026-11-05", "2026-11-04"])
        self.assertEqual(queried, ["2026-11-06"])
        self.assertEqual(result["wall_date"], "2026-11-06")
        self.assertEqual(result["flip_date"], "2026-11-06")

    def test_no_compact_proxy_values_returns_empty_payload(self):
        result = _gamma_proxy_fallback(
            lambda day: {"data": {"gamma": {}}}, ["2026-11-05", "2026-11-04"])
        self.assertIsNone(result["payload"])
        self.assertIsNone(result["wall"])
        self.assertIsNone(result["flip"])
        self.assertEqual(
            [item["requested_date"] for item in result["attempts"]],
            ["2026-11-05", "2026-11-04"],
        )
        self.assertTrue(all(item["response"] == "available" for item in result["attempts"]))
        self.assertTrue(all(item["gamma_flip_proxy"] is None for item in result["attempts"]))

    def test_build_fetch_cache_retries_compact_failure_at_longer_timeout(self):
        from src.sources.taifex import _memoized_build_fetch

        recovered = {"ok": True, "data": {"gamma": {"gamma_flip_proxy": 39750}}}
        fetch = Mock(side_effect=[None, recovered])
        cached = _memoized_build_fetch(fetch)
        self.assertIsNone(cached("options-market-structure-compact", "2026-11-06", timeout=40))
        self.assertIs(cached("options-market-structure-compact", "2026-11-06", timeout=90), recovered)
        self.assertEqual(fetch.call_args_list, [
            unittest.mock.call("options-market-structure-compact", "2026-11-06", timeout=40),
            unittest.mock.call("options-market-structure-compact", "2026-11-06", timeout=90),
        ])

    def test_build_fetch_cache_does_not_repeat_compact_failure_at_same_or_shorter_timeout(self):
        from src.sources.taifex import _memoized_build_fetch

        fetch = Mock(return_value=None)
        cached = _memoized_build_fetch(fetch)
        self.assertIsNone(cached("options-market-structure-compact", "2026-11-06", timeout=90))
        self.assertIsNone(cached("options-market-structure-compact", "2026-11-06", timeout=40))
        self.assertIsNone(cached("options-market-structure-compact", "2026-11-06", timeout=90))
        fetch.assert_called_once_with("options-market-structure-compact", "2026-11-06", timeout=90)

    def test_build_fetch_cache_reuses_compact_success_at_longer_timeout(self):
        from src.sources.taifex import _memoized_build_fetch

        recovered = {"ok": True, "data": {"gamma": {"gamma_flip_proxy": 39750}}}
        fetch = Mock(return_value=recovered)
        cached = _memoized_build_fetch(fetch)
        self.assertIs(cached("options-market-structure-compact", "2026-11-06", timeout=40), recovered)
        self.assertIs(cached("options-market-structure-compact", "2026-11-06", timeout=90), recovered)
        fetch.assert_called_once_with("options-market-structure-compact", "2026-11-06", timeout=40)

    def test_build_fetch_cache_does_not_hide_keylevels_long_timeout_retry(self):
        from src.sources.taifex import _memoized_build_fetch

        first = {"ok": True, "data": {"call_wall": None}}
        second = {"ok": True, "data": {"call_wall": {"strike": 39000}}}
        fetch = Mock(side_effect=[first, second])
        cached = _memoized_build_fetch(fetch)
        self.assertIs(cached("options-key-levels", "2026-11-06", timeout=40), first)
        self.assertIs(cached("options-key-levels", "2026-11-06", timeout=90), second)
        self.assertEqual(fetch.call_count, 2)

    def test_build_fetch_cache_allows_longer_timeout_after_noncompact_failure(self):
        from src.sources.taifex import _memoized_build_fetch

        fetch = Mock(side_effect=[None, {"ok": True, "data": {}}])
        cached = _memoized_build_fetch(fetch)
        self.assertIsNone(cached("options-key-levels", "2026-11-06", timeout=40))
        result = cached("options-key-levels", "2026-11-06", timeout=90)
        self.assertTrue(result["ok"])
        self.assertEqual(fetch.call_count, 2)

    def test_compact_proxy_fallback_records_endpoint_failure_per_date(self):
        with patch.dict(_LAST_FETCH_ERRORS, {
            "options-market-structure-compact": {
                "error_code": "HTTP_503", "error": "Worker HTTP 503",
            }
        }, clear=True):
            result = _gamma_proxy_fallback(
                lambda day: None, ["2026-11-06", "2026-11-05"])
        self.assertEqual(result["payload"], None)
        self.assertEqual(
            [item["error_code"] for item in result["attempts"]],
            ["HTTP_503", "HTTP_503"],
        )
        self.assertTrue(all(item["response"] == "unavailable" for item in result["attempts"]))

    def test_missing_flip_with_usable_gex_and_no_wide_crossing_is_not_blamed_on_search_bug(self):
        unavailable, notes = _gamma_status(
            ["gamma_flip"], False, 38900, None,
            "options-gamma-levels", gex_model_available=True,
            flip_diagnostics={"search_lower_underlying": 35731.48,
                              "search_upper_underlying": 43671.80,
                              "zero_crossings": 0},
            wide_range_diagnostics={"found": False, "zero_crossings": 0})
        self.assertIn("gamma_flip", unavailable)
        self.assertTrue(any("正式 Gamma Flip 搜尋範圍未找到零交叉" in note for note in notes))
        self.assertTrue(any("擴大診斷範圍亦未找到零交叉" in note for note in notes))
        self.assertFalse(any("需檢查零交叉搜尋條件" in note for note in notes))

    def test_missing_formal_flip_reports_wide_range_diagnostic_crossing(self):
        unavailable, notes = _gamma_status(
            ["gamma_flip"], False, 38900, None,
            "options-gamma-levels", gex_model_available=True,
            flip_diagnostics={"search_lower_underlying": 35731.48,
                              "search_upper_underlying": 43671.80,
                              "zero_crossings": 0},
            wide_range_flip={"estimated_underlying": 35542.63},
            wide_range_diagnostics={"found": True, "zero_crossings": 1})
        self.assertIn("gamma_flip", unavailable)
        self.assertTrue(any("35542.63" in note for note in notes))
        self.assertTrue(any("不取代正式 ±10% 結果" in note for note in notes))
        self.assertFalse(any("需檢查零交叉搜尋條件" in note for note in notes))

    def test_gamma_levels_fetch_uses_requested_t0_date(self):
        response = Mock(status_code=200)
        response.json.return_value = {
            "ok": True,
            "date": "2026-10-30",
            "data": {"levels": []},
        }
        with patch("src.sources.taifex.requests.get", return_value=response) as get:
            payload = _get("options-gamma-levels", "2026-10-30")

        self.assertIsNotNone(payload)
        self.assertIn("options-gamma-levels", DATE_EPS)
        self.assertEqual(
            get.call_args.args[0],
            f"{BASE}/options-gamma-levels?date=2026-10-30",
        )

    def test_gamma_502_retries_once_after_two_second_backoff_only(self):
        response = Mock(status_code=502)
        response.json.return_value = {
            "ok": False,
            "error_code": "TXO_CHAIN_UPSTREAM_UNAVAILABLE",
            "stage": "txo_chain_primary",
            "error": "TAIFEX HTTP 502",
        }
        with patch("src.sources.taifex.requests.get", return_value=response) as get:
            with patch("time.sleep", return_value=None) as sleep:
                payload = _get("options-gamma-levels", "2026-10-30")

        self.assertIn("options-gamma-levels", TXO_CHAIN_EPS)
        self.assertIsNone(payload)
        self.assertEqual(get.call_count, 2)
        sleep.assert_called_once_with(2)
        self.assertEqual(_LAST_FETCH_ERRORS["options-gamma-levels"]["http_status"], 502)

    def test_worker_http_502_preserves_stage_and_detail(self):
        response = Mock(status_code=502)
        response.json.return_value = {
            "ok": False,
            "error_code": "TAIEX_SPOT_UNAVAILABLE",
            "stage": "taiex_underlying",
            "error": "TAIEX underlying price unavailable",
            "detail": "TWSE FMTQIK HTTP 503",
            "data": {"reason": "TWSE FMTQIK HTTP 503"},
        }
        with patch("src.sources.taifex.requests.get", return_value=response):
            with patch("time.sleep", return_value=None):
                payload = _get("options-gamma-levels", "2026-10-30")

        self.assertIsNone(payload)
        diagnostic = _LAST_FETCH_ERRORS["options-gamma-levels"]
        self.assertEqual(diagnostic["error_code"], "TAIEX_SPOT_UNAVAILABLE")
        self.assertEqual(diagnostic["stage"], "taiex_underlying")
        self.assertEqual(diagnostic["detail"], "TWSE FMTQIK HTTP 503")
        self.assertEqual(diagnostic["http_status"], 502)

    def test_worker_http_200_ok_false_preserves_data_reason(self):
        response = Mock(status_code=200)
        response.json.return_value = {
            "ok": False,
            "error_code": "GEX_NO_COMMON_EXPIRY",
            "stage": "gex_input_match",
            "error": "GEX unavailable",
            "data": {"reason": "No common Chain/Delta expiry"},
        }
        with patch("src.sources.taifex.requests.get", return_value=response):
            with patch("time.sleep", return_value=None):
                payload = _get("options-gamma-levels", "2026-10-30")

        self.assertIsNone(payload)
        diagnostic = _LAST_FETCH_ERRORS["options-gamma-levels"]
        self.assertEqual(diagnostic["error_code"], "GEX_NO_COMMON_EXPIRY")
        self.assertEqual(diagnostic["stage"], "gex_input_match")
        self.assertEqual(diagnostic["data_reason"], "No common Chain/Delta expiry")

    def test_validates_source_schema_and_sorts_levels(self):
        rows = [
            {"strike": 45600, "call_gex_1pct": 20, "put_gex_1pct": -5,
             "net_gex_1pct": 15, "gross_gex_1pct": 25},
            {"strike": 45500, "call_gex_1pct": 10, "put_gex_1pct": -8,
             "net_gex_1pct": 2, "gross_gex_1pct": 18},
            {"strike": 0, "call_gex_1pct": 1, "put_gex_1pct": -1,
             "net_gex_1pct": 0, "gross_gex_1pct": 2},
            {"strike": 45700, "call_gex_1pct": "bad", "put_gex_1pct": -1,
             "net_gex_1pct": 0, "gross_gex_1pct": 2},
        ]
        result = _valid_gex_levels(rows)
        self.assertEqual([row["strike"] for row in result], [45500.0, 45600.0])
        self.assertEqual(result[0]["net_gex_1pct"], 2.0)

    def test_missing_levels_returns_empty_list(self):
        self.assertEqual(_valid_gex_levels(None), [])
    def test_proxy_success_clears_recovered_gamma_fields(self):
        unavailable = ["gamma_wall", "gamma_flip", "gex"]
        result = _sync_gamma_unavailable(unavailable, 44500, 44049.22)
        self.assertEqual(result, ["gex"])

    def test_partial_proxy_keeps_missing_gamma_field_unavailable(self):
        unavailable = ["gamma_wall", "gamma_flip"]
        result = _sync_gamma_unavailable(unavailable, 44500, None)
        self.assertEqual(result, ["gamma_flip"])

    def test_no_gamma_values_keeps_both_unavailable(self):
        unavailable = ["gamma_wall", "gamma_flip"]
        result = _sync_gamma_unavailable(unavailable, None, None)
        self.assertEqual(result, unavailable)

    def test_primary_502_with_proxy_values_is_not_unavailable(self):
        unavailable, notes = _gamma_status(
            [], True, 44500, 44049.22, "options-market-structure-compact (proxy)"
        )
        self.assertEqual(unavailable, [])
        self.assertEqual(len(notes), 1)
        self.assertIn("原始端點不可用", notes[0])
        self.assertIn("備援取得", notes[0])
        self.assertNotIn("unavailable", notes[0])

    def test_partial_proxy_marks_only_missing_field_unavailable(self):
        unavailable, notes = _gamma_status([], True, 44500, None, "compact proxy")
        self.assertEqual(unavailable, ["gamma_flip"])
        self.assertEqual(len(notes), 2)
        self.assertIn("Wall 有值", notes[0])
        self.assertIn("Gamma Flip 原始端點與 Proxy 備援皆未取得有效價位", notes[1])

    def test_primary_and_proxy_failure_marks_both_unavailable(self):
        unavailable, notes = _gamma_status([], True, None, None, "compact proxy")
        self.assertEqual(unavailable, ["gamma_wall", "gamma_flip"])
        self.assertEqual(len(notes), 2)
        self.assertTrue(all("unavailable" in note for note in notes))





class CompleteAggregateContractTests(unittest.TestCase):
    def test_futures_institutional_oi_requires_all_three_values(self):
        self.assertEqual(_complete_sum([100, 20, 3]), 123)
        self.assertIsNone(_complete_sum([100, None, 3]))
        self.assertIsNone(_complete_sum([None, None, None]))

    def test_zero_is_a_valid_oi_or_volume_value(self):
        self.assertEqual(_complete_sum([0, 2, 3]), 5)
        self.assertEqual(_complete_sum([0, 0]), 0)

    def test_option_chain_empty_side_is_unavailable(self):
        self.assertIsNone(_complete_sum([]))
        self.assertIsNone(_complete_ratio(100, None))

    def test_option_chain_partial_row_invalidates_only_that_aggregate(self):
        self.assertIsNone(_complete_sum([10, None, 5]))
        self.assertEqual(_complete_sum([10, 0, 5]), 15)

    def test_ratios_require_complete_nonzero_denominator(self):
        self.assertEqual(_complete_ratio(20, 10), 2)
        self.assertIsNone(_complete_ratio(20, 0))
        self.assertIsNone(_complete_ratio(None, 10))
        self.assertIsNone(_complete_ratio(20, None))

    def test_oi_distribution_uses_complete_denominator(self):
        rows = [{"strike": 100, "open_interest": 25},
                {"strike": 110, "open_interest": 75}]
        result = _oi_distribution(rows)
        self.assertEqual([row["pct"] for row in result], [75.0, 25.0])

    def test_partial_oi_distribution_preserves_values_but_hides_percentages(self):
        rows = [{"strike": 100, "open_interest": 25},
                {"strike": 110, "open_interest": None},
                {"strike": 120, "open_interest": 75}]
        result = _oi_distribution(rows)
        self.assertEqual([row["oi"] for row in result], [75, 25, None])
        self.assertTrue(all(row["pct"] is None for row in result))

    def test_empty_oi_distribution_is_empty(self):
        self.assertEqual(_oi_distribution([]), [])


class ChainRolloverThreeStateTests(unittest.TestCase):
    def test_explicit_same_primary_month_means_no_rollover(self):
        result = _chain_rollover(
            [{"type": "call", "contract_month": "202611", "open_interest": 100}],
            "202611", "202611")
        self.assertEqual(result, (False, "202611"))

    def test_explicit_different_primary_month_means_rollover(self):
        result = _chain_rollover([], "202611", "202612")
        self.assertEqual(result, (True, "202611"))

    def test_missing_prior_primary_is_unknown_even_if_chain_looks_populated(self):
        # Chain may be partial; its OI ranking cannot establish the prior primary expiry.
        rows = [
            {"type": "call", "contract_month": "202611", "open_interest": 10000},
            {"type": "call", "contract_month": "202612", "open_interest": 100},
            {"type": "put", "contract_month": "202611", "open_interest": 9000},
        ]
        self.assertEqual(_chain_rollover(rows, None, "202611"), (None, None))

    def test_missing_current_primary_is_unknown(self):
        self.assertEqual(_chain_rollover([], "202611", None), (None, "202611"))

    def test_empty_or_invalid_snapshot_chain_does_not_infer_old_primary(self):
        for rows in ([], None, [{"type": "call", "contract_month": "202611",
                                 "open_interest": None}]):
            with self.subTest(rows=rows):
                self.assertEqual(_chain_rollover(rows, None, "202611"), (None, None))


class OptionsChainOICoverageDiagnosticTests(unittest.TestCase):
    def _row(self, strike, oi):
        return {"contract_month": "202611", "contract_expiry_date": "2026-11-18",
                "strike": strike, "type": "call", "open_interest": oi}

    def test_reports_contract_set_mismatch_counts(self):
        current = [self._row(22000, 100), self._row(22100, 200)]
        previous = [self._row(22000, 90), self._row(22200, 180)]
        result = _options_chain_oi_change_diagnostic(current, previous, "202611")
        self.assertEqual(result["reason"], "contract_set_mismatch")
        self.assertEqual(result["current_only"], 1)
        self.assertEqual(result["previous_only"], 1)

    def test_reports_missing_oi_separately_for_each_snapshot(self):
        result = _options_chain_oi_change_diagnostic([self._row(22000, None)], [self._row(22000, 90)], "202611")
        self.assertEqual(result["reason"], "open_interest_missing_or_invalid")
        self.assertEqual(result["current_missing_oi"], 1)
        self.assertEqual(result["previous_missing_oi"], 0)

    def test_reports_aligned_contract_sets(self):
        result = _options_chain_oi_change_diagnostic([self._row(22000, 100)], [self._row(22000, 90)], "202611")
        self.assertEqual(result["reason"], "aligned")

    def test_reports_missing_primary_expiry(self):
        result = _options_chain_oi_change_diagnostic([], [], None)
        self.assertEqual(result["reason"], "primary_expiry_missing")


class GammaExpiryMetadataTests(unittest.TestCase):
    def test_preserves_actual_gex_expiry_and_oi_totals(self):
        result = _gamma_expiry_metadata({
            "contract_month": "202611W2",
            "expiry_date": "2026-11-11",
            "call_oi": {"rows": 120, "valid_rows": 120, "invalid_rows": 0, "total": 43644},
            "put_oi": {"rows": 90, "valid_rows": 90, "invalid_rows": 0, "total": 7235},
        }, "202611F1")
        self.assertEqual(result["gex_contract_month"], "202611W2")
        self.assertEqual(result["gex_expiry_date"], "2026-11-11")
        self.assertEqual(result["gex_call_oi"]["total"], 43644)
        self.assertEqual(result["gex_put_oi"]["total"], 7235)
        self.assertFalse(result["gex_expiry_matches_primary"])

    def test_missing_or_invalid_metadata_does_not_claim_expiry_match(self):
        result = _gamma_expiry_metadata({}, "202611F1")
        self.assertIsNone(result["gex_contract_month"])
        self.assertIsNone(result["gex_expiry_date"])
        self.assertIsNone(result["gex_expiry_matches_primary"])
        self.assertEqual(result["gex_call_oi"], {})
        self.assertEqual(result["gex_put_oi"], {})

    def test_matching_expiry_is_explicit(self):
        result = _gamma_expiry_metadata({"contract_month": "202611F1"}, "202611F1")
        self.assertTrue(result["gex_expiry_matches_primary"])

if __name__ == "__main__":
    unittest.main()

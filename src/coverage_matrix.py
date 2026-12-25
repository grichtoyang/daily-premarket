"""Backup-coverage matrix: every report field family must name a backup
path or an explicit accepted-no-backup reason.  Enforced by
tests/test_coverage_matrix.py so a new field cannot ship silently
single-sourced (user standard 2026-12-25: no toothpaste-squeezing).
Values: ("backup", description) | ("accepted", reason).
"""
COVERAGE = {
    # spot / TWSE-TPEx
    "taiex_close": ("backup", "twse-proxy→MI_INDEX→FinMind→twse snapshot"),
    "taiex_ohlc": ("backup", "FinMind→twse snapshot index_ohlc (V2.0)"),
    "listed_breadth": ("backup", "twse-proxy→MI_INDEX MS→twtazu_od"),
    "listed_turnover": ("backup", "FinMind/proxy→FMTQIK"),
    "otc_breadth_turnover": ("backup", "TPEx highlight→OpenAPI→st41"),
    "spot_institutional": ("backup", "twse-proxy /institutional→BFI82U"),
    "margin_amounts": ("backup", "HiStock→twse snapshot margin (V2.0); official lots only"),
    "margin_ratio": ("backup", "TWSE self-built→Blave→manual same-T0"),
    "sbl_bal": ("backup", "TWT72U→twse snapshot sbl (V2.0)"),
    "sbl_sale_listed": ("backup", "TWT93U→twse snapshot sbl (V2.0)"),
    "sbl_sale_otc": ("backup", "TPEx S47→OpenAPI tpex_margin_sbl→twse snapshot (V2.0)"),
    # TAIFEX day session (evening bundle snapshot-first)
    "tx_day_ohlc": ("backup", "TAIFEX bundle tx_day_ohlc (V2.3)→live"),
    "fut_trade_day": ("backup", "TAIFEX bundle→live"),
    "fut_oi_day": ("backup", "TAIFEX bundle fut_oi_day (V2.3)→OpenAPI→live"),
    "opt_split_day": ("backup", "TAIFEX bundle opt_split_day (V2.3)→live"),
    "opt_chain_walls_gex": ("backup", "TAIFEX bundle chain/walls/gex→live/OpenAPI chain"),
    "top10": ("backup", "live→snapshot/archive baseline; change three-layer"),
    "put_call_ratio": ("backup", "tier0 fetch→archive baseline"),
    # night session: physically cannot snapshot evening before close
    "night_ohlc": ("accepted", "night closes 05:00 next day; morning dual-path only"),
    "night_institutional": ("accepted", "published after night close; morning only"),
    "opt_split_night": ("accepted", "night not closed at evening collection"),
    # global markets: evening value would impersonate latest
    "us_indices": ("backup", "Yahoo q1→q2→chart-meta→StockQ"),
    "adr": ("backup", "Yahoo retry waves, freshness-gated"),
    "us_yields": ("backup", "fiscaldata→Treasury yield.xml→Yahoo"),
    "asia_indices": ("backup", "Yahoo→StockQ exact-date"),
    "futures_fx_commodities_btc": ("accepted", "continuous quotes; evening value stale by morning, freshness gate + retry"),
    "news": ("backup", "multi-source complementary"),
    "technical_history": ("backup", "Yahoo→FinMind deep history"),
}

"""現貨正規化：twse-proxy (主) + spot_raw/FinMind/HiStock/istock (輔) → 模板可用 dict。

輸出键：
  taiex {close, open, high, low, change, pct}  (OHLC: FinMind 主、Yahoo ^TWII 備援)
  listed_breadth / otc_breadth {up, down, flat, limit_up, limit_down}
  inst {foreign, trust, dealer, total} 單位億元
  margin {fin_yi, fin_chg_yi, s_bal, s_chg, ratio} 上市+上櫃合計；融資億元、融券張、維持率%
    (HiStock 金額口徑為主；失敗則官方逐股張數備援 → 融資改 unavailable)
  sbl {bal, sale_bal, sale_chg}；借券餘額 TWT72U，借券賣出餘額 TWT93U（上市）+ TPEx S47（上櫃，OpenAPI tpex_margin_sbl 備援）
  turnover {listed, otc, total} 單位億元 (上櫃 highlight www 主、OpenAPI 備援、st41 精確日期備援)
  unavailable[] / notes[] / sources{}
"""
from __future__ import annotations
from concurrent.futures import ThreadPoolExecutor
from src.sources import twse, twse_proxy, spot_raw, finmind, histock, listed_maint_ratio, blave_maint_ratio, twse_snapshot
from src import budget as _budget

def _institutional_matches_t0(inst: dict, date8: str) -> bool:
    return (
        isinstance(inst, dict)
        and inst.get("foreign") is not None
        and twse._normalize_date8(inst.get("date")) == twse._normalize_date8(date8)
        and bool(twse._normalize_date8(date8))
    )


def _add(a, b):
    if a is None:
        return b
    if b is None:
        return a
    return a + b


def _complete_market_sum(listed, otc):
    """Return a total only when both markets are present, with explicit coverage status."""
    if listed is None and otc is None:
        return None, "unavailable"
    if listed is None or otc is None:
        return None, "partial"
    return listed + otc, "complete"


def _shares_to_lots(value):
    """Convert source share counts to thousand-share lots without rounding."""
    return value / 1000 if value is not None else None


def _partial_coverage_note(field: str) -> str:
    return f"[partial] {field}僅取得單一市場；不提供不完整的合計數值"

def _turnover_values(listed_turnover_yuan, otc_turnover_yi):
    """Return turnover values without treating one market as the combined total."""
    listed_yi = (listed_turnover_yuan / 1e8
                 if listed_turnover_yuan is not None else None)
    total, status = _complete_market_sum(listed_yi, otc_turnover_yi)
    return {"listed": listed_yi, "otc": otc_turnover_yi, "total": total}, status

def _select_listed_turnover(finmind_value, proxy_value):
    """Prefer a valid proxy value; never let a missing proxy field erase FinMind data."""
    if proxy_value is not None:
        return proxy_value, "twse-proxy market_statistics"
    if finmind_value is not None:
        return finmind_value, "FinMind Trading_money"
    return None, None


_LISTED_BREADTH_KEYS = ("up", "down", "flat", "limit_up", "limit_down")


def _merge_listed_breadth(primary: dict, fallback: dict) -> tuple[dict, list[str]]:
    """Fill only missing breadth fields from a date-validated TWSE fallback."""
    merged = {key: (primary or {}).get(key) for key in _LISTED_BREADTH_KEYS}
    filled: list[str] = []
    if isinstance(fallback, dict) and fallback.get("date_ok") is True:
        for key in _LISTED_BREADTH_KEYS:
            if merged[key] is None and fallback.get(key) is not None:
                merged[key] = fallback[key]
                filled.append(key)
    return merged, filled



def _taiex_close_fallback(primary: dict, finmind: dict, t0: str) -> tuple[dict, bool]:
    """Use only an exact-T0 FinMind close when TWSE/MI_INDEX has no close."""
    result = dict(primary or {})
    if (
        result.get("close") is None
        and isinstance(finmind, dict)
        and finmind.get("date") == t0
        and finmind.get("close") is not None
    ):
        result["close"] = finmind["close"]
        return result, True
    return result, False


def _optional_float(value):
    """Parse a present numeric value while preserving a legitimate zero."""
    if value is None or value == "":
        return None
    try:
        return float(str(value).replace(",", ""))
    except (TypeError, ValueError):
        return None


_OTC_BREADTH_FIELDS = {
    "up": "PriceRiseCompanyNumbers",
    "down": "PriceDeclineCompanyNumbers",
    "flat": "PriceFlatCompanyNumbers",
    "limit_up": "LimitUpCompanyNumbers",
    "limit_down": "LimitDownCompanyNumbers",
}


def _otc_highlight_values(row: dict) -> tuple[dict, float | None]:
    """Breadth + turnover （億元） from a TPEx highlight row.

    www highlight_result.php and OpenAPI tpex_mainborad_highlight rows
    share this shape; DailyTradingValue is 百萬元 in both.
    """
    breadth = {key: _optional_float(row.get(field))
               for key, field in _OTC_BREADTH_FIELDS.items()}
    value = _optional_float(row.get("DailyTradingValue"))
    return breadth, (value / 100 if value is not None else None)


def _margin_market_totals(listed: dict | None, otc: dict | None) -> tuple[dict, dict]:
    """Build listed+OTC margin totals; never expose a one-sided value as a combined total."""
    fields = {
        "fin_yi": ("fin_yi", "fin_yi"),
        "fin_chg_yi": ("fin_chg_yi", "fin_chg_yi"),
        "s_bal": ("short_bal", "short_bal"),
        "s_chg": ("short_chg", "short_chg"),
    }
    totals, statuses = {}, {}
    for output, (listed_key, otc_key) in fields.items():
        value, status = _complete_market_sum(
            (listed or {}).get(listed_key), (otc or {}).get(otc_key)
        )
        totals[output], statuses[output] = value, status
    return totals, statuses


SELF_BUILT_RATIO_TIMEOUT = 10
BLAVE_RATIO_TIMEOUT = 3
BLAVE_CROSS_CHECK_MAX_DIFF_PP = 1.0


def _ratio_cross_check(self_ratio: float, blave_ratio: float) -> str:
    """PASS only when two same-T0 listed-market estimates differ by <1 percentage point."""
    diff = abs(self_ratio - blave_ratio)
    status = "PASS" if diff < BLAVE_CROSS_CHECK_MAX_DIFF_PP else "FAIL"
    return (f"Blave 同 T0 交叉驗證 {blave_ratio:.4f}%；差異 {diff:.3f} 個百分點；"
            f"門檻 <{BLAVE_CROSS_CHECK_MAX_DIFF_PP:.2f} 個百分點；{status}")


def _valid_ratio(result, t0: str) -> float | None:
    if not isinstance(result, dict) or not result.get("ok") or result.get("date") != t0:
        return None
    try:
        ratio = float(result.get("ratio"))
        coverage = float(result.get("coverage", 1.0))
    except (TypeError, ValueError):
        return None
    if not (50 < ratio < 500) or coverage < 0.999999:
        return None
    return ratio


def _get_margin_ratio(t0: str, env=None) -> dict:
    """TWSE self-built primary -> Blave cross-check/fallback -> exact-T0 manual input."""
    import os
    values = os.environ if env is None else env

    try:
        self_result = listed_maint_ratio.get(t0, timeout=_budget.require(SELF_BUILT_RATIO_TIMEOUT, tier=1, label='maint_ratio_self'))
    except Exception as exc:
        self_result = {"ok": False, "date": None, "ratio": None,
                       "reason": f"{type(exc).__name__}: {exc}"}
    self_ratio = _valid_ratio(self_result, t0)
    self_reason = (self_result or {}).get("reason", "invalid result/date/coverage")
    self_partial_note = ""
    if isinstance(self_result, dict) and self_result.get("partial"):
        partial_ratio = self_result.get("ratio")
        coverage = self_result.get("coverage")
        priced = self_result.get("priced_security_count")
        financed = self_result.get("financed_security_count")
        missing_codes = self_result.get("missing_price_security_codes") or []
        self_partial_note = (
            f"TWSE 自建部分計算僅供診斷（部分估算 {partial_ratio}%；"
            f"價格覆蓋率 {coverage}；已估值 {priced}/{financed} 檔；"
            f"缺價 {len(missing_codes)} 檔：{missing_codes}），不得作為正式維持率。"
        )

    try:
        blave_result = blave_maint_ratio.get(t0, timeout=_budget.require(BLAVE_RATIO_TIMEOUT, tier=1, label='maint_ratio_blave'))
    except Exception as exc:
        blave_result = {"ok": False, "date": None, "ratio": None,
                        "reason": f"{type(exc).__name__}: {exc}"}
    blave_ratio = _valid_ratio(blave_result, t0)
    blave_reason = (blave_result or {}).get("reason", "invalid result/date")

    if self_ratio is not None:
        financed_count = int(self_result.get("financed_security_count") or 0)
        stale_count = int(self_result.get("stale_price_security_count") or 0)
        price_min = self_result.get("price_date_min")
        price_max = self_result.get("price_date_max")
        if blave_ratio is not None:
            diff = abs(self_ratio - blave_ratio)
            cross_check = _ratio_cross_check(self_ratio, blave_ratio)
        else:
            cross_check = f"Blave 交叉驗證未取得（{blave_reason}）；不影響自建值"
        price_note = (
            f"{stale_count} 檔採最近有效收盤價"
            + (f"（價格日期 {price_min} 至 {price_max}）" if stale_count and price_min and price_max else "")
        )
        source = (
            f"TWSE 上市自建估算（當日暫估；資料日期：{t0}；估值 {financed_count} 檔；"
            f"{price_note}；{cross_check}）"
        )
        return {
            "ratio": round(self_ratio, 4),
            "source": source,
            "note": (
                f"上市市場維持率為當日暫估，以 TWSE 自建計算為主；{price_note}。"
                f"{cross_check}。Blave 不可用不影響 DATA_REPORT 產出。"
            ),
        }

    if blave_ratio is not None:
        return {
            "ratio": round(blave_ratio, 4),
            "source": f"Blave 上市市場融資維持率估算（當日暫估；資料日期：{t0}；自建計算備援）",
            "note": (
                f"上市市場維持率為當日暫估；{self_partial_note}"
                f"TWSE 自建計算未成功（{self_reason}）；改用 Blave 同 T0 數值（{t0}）。"
            ),
        }

    manual_date = str(values.get("MANUAL_LISTED_MARGIN_RATIO_DATE", "")).strip()
    manual_value = str(values.get("MANUAL_LISTED_MARGIN_RATIO", "")).strip()
    try:
        manual_ratio = float(manual_value)
    except (TypeError, ValueError):
        manual_ratio = None
    if manual_date == t0 and manual_ratio is not None and 50 < manual_ratio < 500:
        return {
            "ratio": round(manual_ratio, 4),
            "source": f"人工輸入（當日暫估；MANUAL_LISTED_MARGIN_RATIO；資料日期：{t0}）",
            "note": (
                f"上市市場維持率為當日暫估；TWSE 自建計算未成功（{self_reason}）；Blave 備援未取得（{blave_reason}）；"
                f"最後採用同 T0 人工輸入（資料日期：{t0}）。"
            ),
        }

    return {
        "ratio": None,
        "source": "unavailable（TWSE 自建、Blave、同 T0 人工輸入皆不可用）",
        "note": (
            f"上市融資維持率 unavailable；自建計算：{self_reason}；Blave：{blave_reason}。"
            "不影響其他融資融券欄位、DATA_REPORT、JSON 與 Dashboard 產出。"
        ),
    }

def build(t0: str) -> dict:
    date8 = t0.replace("-", "")
    roc = spot_raw.roc8(t0)
    unavailable: list[str] = []
    notes: list[str] = []
    sources: dict = {}
    partial: list[str] = []

    # ---- twse-proxy ----
    listed_turnover_yuan = None  # 後續 FinMind/proxy/FMTQIK 依序填入
    finmind_turnover_yuan = None
    proxy_turnover_yuan = None
    payload = twse_proxy.fetch(date8)
    if payload is None:
        notes.append("twse-proxy 連線失敗，TAIEX 改用 MI_INDEX 備援")
        t = twse_proxy.official_ind_taiex(date8)
        sources["taiex"] = "TWSE OpenAPI MI_INDEX (備援)"
    else:
        t = twse_proxy.parse_taiex(payload)
        sources["taiex"] = "twse-proxy"
        if t["close"] is None:
            notes.append("twse-proxy taiex 缺值，改用 MI_INDEX 備援")
            t = twse_proxy.official_ind_taiex(date8)
            sources["taiex"] = "TWSE OpenAPI MI_INDEX (備援)"
    taiex = {"close": t["close"], "open": None, "high": None, "low": None,
             "change": t["change"], "pct": t["pct"]}
    # ---- 大盤 OHLC：FinMind 主、Yahoo ^TWII 備援 ----
    fm = finmind.taiex_ohlc(t0)
    taiex, finmind_close_used = _taiex_close_fallback(taiex, fm, t0)
    if finmind_close_used:
        sources["taiex"] = "FinMind TaiwanStockPrice TAIEX (TWSE/MI_INDEX fallback)"
        notes.append("加權指數收盤採用 FinMind 同 T0 close 備援；未取得的漲跌點數／漲跌幅仍標 unavailable")
    # Keep each observed OHLC field; partial rows must not hide missing siblings.
    if any(taiex[k] is None for k in ("open", "high", "low", "close")):
        _idx = twse_snapshot.seed(t0).get("index_ohlc") or {}
        _filled = [k for k in ("open", "high", "low", "close", "change", "pct")
                   if taiex.get(k) is None and _idx.get(k) is not None]
        for k in _filled:
            taiex[k] = _idx[k]
        if _filled:
            sources["taiex_ohlc"] = "twse-proxy 晚間快照 index_ohlc（備援）"
            notes.append(f"大盤指數欄位由晚間快照補齊：{', '.join(_filled)}")
    for k in ("open", "high", "low"):
        if fm.get(k) is not None:
            taiex[k] = fm[k]
        elif taiex[k] is None:
            unavailable.append(f"taiex.{k}")
    if any(fm.get(k) is not None for k in ("open", "high", "low")):
        sources["taiex_ohlc"] = "FinMind TaiwanStockPrice TAIEX"
    if any(fm.get(k) is None for k in ("open", "high", "low")):
        notes.append("大盤開高低部分欄位未取得 (FinMind T0 欄位缺值；MI_INDEX 無此欄)")
    finmind_turnover_yuan = fm["money_yuan"]

    # ---- 上市漲跌/成交 ----
    lb = {"up": None, "down": None, "flat": None, "limit_up": None, "limit_down": None}
    if payload is not None:
        lb = twse_proxy.parse_listed_breadth(payload)
        proxy_turnover_yuan = twse_proxy.parse_listed_turnover(payload)
        sources["listed_breadth"] = "twse-proxy"
    if any(lb.get(key) is None for key in _LISTED_BREADTH_KEYS):
        primary_had_values = any(lb.get(key) is not None for key in _LISTED_BREADTH_KEYS)
        official_ms = twse_proxy.official_listed_breadth(date8)
        lb, ms_filled = _merge_listed_breadth(lb, official_ms)
        if ms_filled:
            primary_source = sources.get("listed_breadth") if primary_had_values else None
            fallback_source = "TWSE MI_INDEX type=MS (日期驗證後逐欄補齊)"
            sources["listed_breadth"] = (
                f"{primary_source} + {fallback_source}" if primary_source else fallback_source
            )
            notes.append(f"上市漲跌家數由 MI_INDEX type=MS 補齊缺漏欄位：{', '.join(ms_filled)}")

        if any(lb.get(key) is None for key in _LISTED_BREADTH_KEYS):
            raw = spot_raw.listed_breadth_raw(date8)
            before_raw = any(lb.get(key) is not None for key in _LISTED_BREADTH_KEYS)
            lb, raw_filled = _merge_listed_breadth(lb, raw)
            if raw_filled:
                existing_source = sources.get("listed_breadth") if before_raw else None
                fallback_source = "TWSE OpenAPI twtazu_od (日期驗證後逐欄補齊)"
                sources["listed_breadth"] = (
                    f"{existing_source} + {fallback_source}" if existing_source else fallback_source
                )
                notes.append(f"上市漲跌家數由 twtazu_od 補齊缺漏欄位：{', '.join(raw_filled)}")
            elif any(raw.get(key) is not None for key in _LISTED_BREADTH_KEYS) and raw.get("date_ok") is not True:
                notes.append("twtazu_od 備援日期不符；拒絕採用備援資料，保留已驗證欄位")
        if any(lb.get(key) is None for key in _LISTED_BREADTH_KEYS):
            notes.append("上市漲跌家數仍有欄位未取得 (twse-proxy、MI_INDEX type=MS 與日期驗證後 twtazu_od 備援皆不足)")
    listed_turnover_yuan, _listed_turnover_source = _select_listed_turnover(
        finmind_turnover_yuan, proxy_turnover_yuan)
    if _listed_turnover_source is not None:
        sources["listed_turnover"] = _listed_turnover_source
    if listed_turnover_yuan is None:
        v = spot_raw.turnover_tw(roc)
        if v is not None:
            listed_turnover_yuan = v
            sources["listed_turnover"] = "TWSE OpenAPI FMTQIK (備援)"
    for k in ("up", "down", "flat", "limit_up", "limit_down"):
        if lb[k] is None:
            unavailable.append(f"listed_breadth.{k}")

    # ---- 上櫃漲跌/成交 ----
    ob = {"up": None, "down": None, "flat": None, "limit_up": None, "limit_down": None}
    otc_turnover_yi = None
    otc_breadth_source = None
    otc_turnover_source = None
    hl = spot_raw.tpex_highlight(roc)
    if hl["row"] is not None and hl["date_ok"]:
        ob, otc_turnover_yi = _otc_highlight_values(hl["row"])
        otc_breadth_source = "TPEx 歷史市場現況 highlight_result.php"
        if otc_turnover_yi is not None:
            otc_turnover_source = "TPEx 歷史市場現況 highlight_result.php"
    else:
        notes.append(f"上櫃 highlight 日期不符或缺值 (回傳 {(hl['row'] or {}).get('Date')}, T0={roc})")

    # OpenAPI 備援：www highlight 未取得時改走 TPEx OpenAPI 不同路徑
    # (2026-12-12 www 全掛時 OpenAPI 正常)。OpenAPI 僅最新交易日，
    # spot_raw 已嚴格驗 Date==T0；日期不符 (歷史重跑) 才輪到 st41
    # 精確日期備援，OpenAPI 連線失敗則視為 TPEx 整體異常、跳過 st41
    # 以保留 3 分鐘時間預算。
    openapi_status = None
    if any(ob[k] is None for k in _OTC_BREADTH_FIELDS) or otc_turnover_yi is None:
        oa = spot_raw.tpex_highlight_openapi(roc)
        openapi_status = oa["status"]
        if oa["status"] == "ok":
            oa_breadth, oa_turnover_yi = _otc_highlight_values(oa["row"])
            filled = []
            for k in _OTC_BREADTH_FIELDS:
                if ob[k] is None and oa_breadth[k] is not None:
                    ob[k] = oa_breadth[k]
                    filled.append(k)
            if filled:
                openapi_label = "TPEx OpenAPI tpex_mainborad_highlight"
                otc_breadth_source = (
                    f"{otc_breadth_source} + {openapi_label}"
                    if otc_breadth_source else openapi_label
                )
            if otc_turnover_yi is None and oa_turnover_yi is not None:
                otc_turnover_yi = oa_turnover_yi
                otc_turnover_source = "TPEx OpenAPI tpex_mainborad_highlight"
                filled.append("turnover")
            if filled:
                notes.append(
                    "上櫃欄位由 TPEx OpenAPI tpex_mainborad_highlight "
                    f"備援補齊：{', '.join(filled)}"
                )
        elif oa["status"] == "date_mismatch":
            notes.append(f"上櫃 OpenAPI 備援最新交易日非 T0 (T0={roc})；拒絕採用非 T0 資料")
        else:
            notes.append("上櫃 OpenAPI 備援未取得 (連線/格式失敗)")

    # 成交金額精確日期備援：僅在 OpenAPI 日期不符 (歷史重跑) 時才跑 st41；
    # OpenAPI 連線失敗代表 TPEx 整體異常，再燒 www 預算意義不大。
    if otc_turnover_yi is None:
        if openapi_status == "date_mismatch":
            st41 = spot_raw.tpex_turnover_st41(roc)
            if st41.get("date_ok") and st41.get("value") is not None:
                otc_turnover_yi = st41["value"] / 100000  # 仟元→億元
                otc_turnover_source = "TPEx 日成交量值 st41_result.php"
            else:
                notes.append(f"上櫃成交金額歷史備援缺值或日期不符 (T0={roc})")
        elif openapi_status == "failed":
            notes.append("上櫃成交金額 st41 備援因 TPEx OpenAPI 連線失敗而跳過 (TPEx 整體異常，保留時間預算)")

    if otc_breadth_source:
        sources["otc_breadth"] = otc_breadth_source
    if otc_turnover_source:
        sources["otc_turnover"] = otc_turnover_source
    if otc_breadth_source or otc_turnover_source:
        sources["otc"] = "；".join(
            part for part in (
                f"漲跌家數：{otc_breadth_source}" if otc_breadth_source else None,
                f"成交金額：{otc_turnover_source}" if otc_turnover_source else None,
            ) if part
        )
    for k in ("up", "down", "flat", "limit_up", "limit_down"):
        if ob[k] is None:
            unavailable.append(f"otc_breadth.{k}")

    # ---- 三大法人 (億元) ----
    inst = twse.get_institutional(query_date=date8)
    if inst.get("foreign") is not None and not _institutional_matches_t0(inst, date8):
        notes.append(f"三大法人資料日期缺失或不符 T0（回傳 {inst.get('date') or 'missing'}，要求 {date8}），拒絕採用")
        inst = {}
    if inst.get("foreign") is None:
        notes.append("三大法人未取得")
        for k in ("foreign", "trust", "dealer", "total"):
            unavailable.append(f"institutional.{k}")
    else:
        sources["institutional"] = "twse-proxy /institutional" if inst.get("via") == "proxy" else "TWSE RWD BFI82U"

    # ---- 融資融券 (HiStock 金額口徑為主：融資億元/融券張) ----
    hs = histock.get(t0)
    margin = {"fin_yi": None, "fin_chg_yi": None, "s_bal": None, "s_chg": None, "ratio": None}
    L, O = hs.get("listed"), hs.get("otc")
    margin_totals, margin_status = _margin_market_totals(L, O)
    margin = {**margin_totals, "ratio": None}
    if L is not None or O is not None:
        sources["margin"] = "HiStock 上市+上櫃融資融券 (金額口徑；合計需雙市場欄位完整)"
        if L is None or O is None:
            notes.append("HiStock 僅取得單一市場；不將單邊值冒充上市+上櫃合計")
    else:
        # Official per-stock endpoints are true fallbacks; do not fetch them
        # when HiStock already supplied the primary margin data.
        mtw = spot_raw.margin_tw()
        mtp = spot_raw.tpex_margin(roc)
        notes.append("HiStock 未取得，融資餘額/增減標 unavailable (官方逐股加總僅有張數)")
        if mtw["sbal"] is not None or mtp["sbal"] is not None:
            margin["s_bal"], s_bal_status = _complete_market_sum(mtw["sbal"], mtp["sbal"])
            margin["s_chg"], s_chg_status = _complete_market_sum(mtw["schg"], mtp["schg"])
            for field, status in (("s_bal", s_bal_status), ("s_chg", s_chg_status)):
                if status == "partial":
                    partial.append(f"margin.{field}")
                    notes.append(_partial_coverage_note(f"官方融券 {field}"))
            notes.append("融券沿用官方逐股加總 (張)")
            sources["margin_short"] = "TWSE MI_MARGN + TPEX margin_balance (張)"
    if any(margin[k] is None for k in ("fin_yi", "fin_chg_yi", "s_bal", "s_chg")):
        _mg = twse_snapshot.seed(t0).get("margin") or {}
        if _mg:
            def _merge_market(primary, snap):
                primary = dict(primary or {})
                for k, v in (snap or {}).items():
                    if primary.get(k) is None and v is not None:
                        primary[k] = v
                return primary or None
            _L2 = _merge_market(L, _mg.get("listed"))
            _O2 = _merge_market(O, _mg.get("otc"))
            _totals2, _status2 = _margin_market_totals(_L2, _O2)
            _filled = [k for k, v in _totals2.items()
                       if margin.get(k) is None and v is not None]
            for k in _filled:
                margin[k] = _totals2[k]
            if _filled:
                margin_status = _status2
                sources["margin"] = "twse-proxy 晚間快照 margin（備援；上市+上櫃合計）"
                notes.append(f"融資融券欄位由晚間快照補齊：{', '.join(_filled)}")
    if L is not None or O is not None:
        for field, status in margin_status.items():
            if status == "partial":
                partial.append(f"margin.{field}")
                notes.append(_partial_coverage_note(f"融資融券 {field}"))
    # ---- 上市大盤融資維持率：TWSE 自建主引擎 → Blave 交叉驗證／備援 → 同 T0 人工最後備援 ----
    ratio_result = _get_margin_ratio(t0)
    margin["ratio"] = ratio_result["ratio"]
    sources["margin_ratio"] = ratio_result["source"]
    notes.append(ratio_result["note"])

    notes.append("上市 MI_MARGN 無日期欄，採用最新可得")
    for k in ("fin_yi", "fin_chg_yi", "s_bal", "s_chg", "ratio"):
        if margin[k] is None:
            unavailable.append(f"margin.{k}")

    # ---- 借券：借券餘額與借券賣出餘額分開取自官方歷史資料 ----
    # TWT96U 是當日可借券賣出股數，不屬於借券餘額；完全不納入此區。
    # Three independent official endpoints are fetched concurrently. Each has a
    # bounded 15s request timeout so one slow exchange does not serialize 120s of waits.
    with ThreadPoolExecutor(max_workers=3, thread_name_prefix="sbl-source") as pool:
        f_tw72 = pool.submit(spot_raw.twse_twt72u_sbl, roc)
        f_tw93 = pool.submit(spot_raw.twse_twt93u_sbl, roc)
        f_tpex = pool.submit(spot_raw.tpex_sbl, roc)
        tw72 = f_tw72.result()
        tw93 = f_tw93.result()
        tp_sbl = f_tpex.result()
    # 上櫃借券 OpenAPI 備援：S47 (www) 未取得時改走 tpex_margin_sbl
    # 不同路徑；嚴格驗 Date==T0，日期不符/連線失敗維持 partial 誠實標示。
    tp_sbl_source = "TPEx S47（上櫃）"
    tp_sbl_scope_label = "TPEX S47（上櫃）"
    if tp_sbl["sale_bal"] is None or tp_sbl["sale_chg"] is None:
        oa_sbl = spot_raw.tpex_sbl_openapi(roc)
        if oa_sbl["date_ok"]:
            tp_sbl = oa_sbl
            tp_sbl_source = "TPEx OpenAPI tpex_margin_sbl（上櫃）"
            tp_sbl_scope_label = tp_sbl_source
            notes.append("上櫃借券賣出由 TPEx OpenAPI tpex_margin_sbl 備援補齊 (S47 未取得)")
        elif oa_sbl["status"] == "date_mismatch":
            notes.append(f"上櫃借券 OpenAPI 備援最新交易日非 T0 (T0={roc})；拒絕採用非 T0 資料")
        else:
            notes.append("上櫃借券 OpenAPI 備援未取得 (連線/格式失敗)")
    if tw72["bal"] is None or tw93["sale_bal"] is None or tp_sbl["sale_bal"] is None:
        _sb = twse_snapshot.seed(t0).get("sbl") or {}
        _filled = []
        if tw72["bal"] is None and _sb.get("bal_shares") is not None:
            tw72 = {**tw72, "bal": _sb["bal_shares"]}; _filled.append("bal")
        if tw93["sale_bal"] is None and _sb.get("listed_sale_bal_shares") is not None:
            tw93 = {**tw93, "sale_bal": _sb["listed_sale_bal_shares"],
                    "sale_chg": _sb.get("listed_sale_chg_shares")}
            _filled.append("listed_sale")
        if tp_sbl["sale_bal"] is None and _sb.get("otc_sale_bal_shares") is not None:
            tp_sbl = {**tp_sbl, "sale_bal": _sb["otc_sale_bal_shares"],
                      "sale_chg": _sb.get("otc_sale_chg_shares")}
            tp_sbl_source = "twse-proxy 晚間快照 sbl（上櫃備援）"
            tp_sbl_scope_label = tp_sbl_source
            _filled.append("otc_sale")
        if _filled:
            notes.append(f"借券欄位由晚間快照補齊：{', '.join(_filled)}")
    sbl_bal = _shares_to_lots(tw72["bal"])
    _tw_sale = _shares_to_lots(tw93["sale_bal"])
    _tp_sale = _shares_to_lots(tp_sbl["sale_bal"])
    _tw_schg = _shares_to_lots(tw93["sale_chg"])
    _tp_schg = _shares_to_lots(tp_sbl["sale_chg"])
    _sale, _sale_status = _complete_market_sum(_tw_sale, _tp_sale)
    _schg, _schg_status = _complete_market_sum(_tw_schg, _tp_schg)
    sbl = {
        "bal": sbl_bal,
        "listed_sale_bal": _tw_sale, "otc_sale_bal": _tp_sale, "sale_bal": _sale,
        "listed_sale_chg": _tw_schg, "otc_sale_chg": _tp_schg, "sale_chg": _schg,
        "status": {"sale_bal": _sale_status, "sale_chg": _schg_status},
        "publication": {"twse_twt93u": tw93.get("publication"), "tpex_s47": tp_sbl.get("publication")},
    }
    def _sbl_scope(*parts):
        available = [name for name, value in parts if value is not None]
        return " + ".join(available) if available else "unavailable"
    sources["sbl_bal"] = "TWSE TWT72U（SLBNLB；上市+上櫃）" if sbl_bal is not None else "unavailable"
    sources["sbl_sale_bal_listed"] = "TWSE TWT93U（上市）" if _tw_sale is not None else "unavailable"
    sources["sbl_sale_bal_otc"] = tp_sbl_source if _tp_sale is not None else "unavailable"
    sources["sbl_sale_chg_listed"] = "TWSE TWT93U（上市）" if _tw_schg is not None else "unavailable"
    sources["sbl_sale_chg_otc"] = tp_sbl_source if _tp_schg is not None else "unavailable"
    sources["sbl_sale_bal"] = _sbl_scope(
        ("TWSE TWT93U（上市）", _tw_sale), (tp_sbl_scope_label, _tp_sale))
    sources["sbl_sale_chg"] = _sbl_scope(
        ("TWSE TWT93U（上市）", _tw_schg), (tp_sbl_scope_label, _tp_schg))
    if sbl_bal is None:
        unavailable.append("sbl.bal")
        notes.append("借券餘額未取得：TWSE TWT72U（SLBNLB）資料日期或欄位驗證失敗")
    if _tw_sale is None or _tp_sale is None:
        notes.append("借券賣出餘額市場覆蓋不完整；來源欄已明確標示實際取得市場")
    if _tw_schg is None or _tp_schg is None:
        notes.append("借券賣出增減市場覆蓋不完整；來源欄已明確標示實際取得市場")
    if _sale_status == "partial":
        partial.append("sbl.sale_bal")
        notes.append(_partial_coverage_note("借券賣出餘額"))
    elif _sale_status == "unavailable":
        unavailable.append("sbl.sale_bal")
    if _schg_status == "partial":
        partial.append("sbl.sale_chg")
        notes.append(_partial_coverage_note("借券賣出增減"))
    elif _schg_status == "unavailable":
        unavailable.append("sbl.sale_chg")

    # ---- 成交結構 (億元) ----
    turnover, turnover_status = _turnover_values(listed_turnover_yuan, otc_turnover_yi)
    for k in ("listed", "otc"):
        if turnover[k] is None:
            unavailable.append(f"turnover.{k}")
    if turnover_status == "partial":
        partial.append("turnover.total")
        notes.append(_partial_coverage_note("成交金額合計"))
    elif turnover_status == "unavailable":
        unavailable.append("turnover.total")

    return {"taiex": taiex, "listed_breadth": lb, "otc_breadth": ob,
            "inst": {"foreign": inst.get("foreign"), "trust": inst.get("trust"),
                     "dealer": inst.get("dealer"), "total": inst.get("total")},
            "margin": margin, "sbl": sbl, "turnover": turnover,
            "unavailable": unavailable, "partial": partial,
            "notes": notes, "sources": sources}

"""資料層主程式 V2：對齊 DATA_REPORT_TEMPLATE.md (新規範)。

用法：
    python src/fetch_data.py --date 2026-09-16 --t0 2026-09-15
    --date     報告日期 (預設今天 Asia/Taipei)
    --t0       T0 交易日期 (預設自動取 <= date 的最近平日)
    --session  日盤/全日 (空白=依 t0.resolve；手動 --t0 時預設全日)
               影響夜盤查詢日：全日→T0+1，日盤→今天（期交所查 D 得 D-1 當晚節；10-16 官網截圖實證）

產出 data_reports/DATA_REPORT_yyyymmdd.md (yyyymmdd 取自 T0)。
缺值一律 `unavailable`，不推估。
"""
from __future__ import annotations
import argparse
import json
import os
import sys
import time
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.sources import spot, us_market, treasury, taifex, taifex_official, news  # noqa: E402
from src import budget as _budget  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "data_reports"
TAIPEI = ZoneInfo("Asia/Taipei")
MISSING = "unavailable"


def _timed_call(label: str, fn, *args, **kwargs):
    """Log elapsed wall time for a top-level data-source operation."""
    _started = time.perf_counter()
    try:
        return fn(*args, **kwargs)
    finally:
        print(f"[TIMING] source={label} elapsed={time.perf_counter() - _started:.2f}s", flush=True)

def _f2(v) -> str:
    return f"{float(v):,.2f}" if v is not None else MISSING

def _f1s(v) -> str:  # signed 1位 (買賣超用)
    if v is None:
        return MISSING
    f = float(v)
    return f"{f:+,.1f}"

def _f1u(v) -> str:  # unsigned 1位 (成交金額用)
    return f"{float(v):,.1f}" if v is not None else MISSING

def _fi(v) -> str:
    if v is None:
        return MISSING
    try:
        return f"{int(round(float(v))):,}"
    except (ValueError, TypeError):
        return MISSING

def _f2s(v) -> str:  # signed 口數/價差 (整數無小數，其餘2位)
    if v is None:
        return MISSING
    try:
        f = float(v)
        return f"{f:+,.0f}" if f == int(f) else f"{f:+,.2f}"
    except (ValueError, TypeError):
        return MISSING

def _f3(v) -> str:
    """Format share-to-lot conversions without rounding away sub-lot precision."""
    if v is None:
        return MISSING
    try:
        return f"{float(v):,.3f}".rstrip("0").rstrip(".")
    except (ValueError, TypeError):
        return MISSING


def _f3s(v) -> str:
    """Signed variant of _f3 for daily borrowed-short changes."""
    if v is None:
        return MISSING
    try:
        return f"{float(v):+,.3f}".rstrip("0").rstrip(".")
    except (ValueError, TypeError):
        return MISSING


def _sum_gex_model_oi(levels: list[dict], side: str):
    """Sum only the OI carried into valid strike-level GEX rows."""
    if side not in {"call_oi", "put_oi"}:
        raise ValueError(f"unsupported GEX OI side: {side}")
    total = 0.0
    for row in levels or []:
        if not isinstance(row, dict):
            continue
        value = row.get(side, 0)
        try:
            number = float(value or 0)
        except (TypeError, ValueError):
            return None
        if number < 0 or not __import__("math").isfinite(number):
            return None
        total += number
    return total

def _market_combo_source_label(spot_value, taifex_values) -> str:
    """List only source families that contributed at least one observed value."""
    sources = []
    if spot_value is not None:
        sources.append("twse-proxy")
    if any(value is not None for value in taifex_values):
        sources.append("TAIFEX Proxy")
    return "／".join(sources) if sources else MISSING


def _source_if_available(value, source: str) -> str:
    """Show a source only when the value it describes was actually obtained."""
    return source if value is not None else MISSING


# 來源格若是「為何拿不到」的理由文字，而同列已有值，就是過期標籤
# （2026-12-21：wall_change 值已補上，來源仍凍結舊的
# requested_expiry_not_found；比例變化同類掛「端點未提供」）。
_UNAVAILABLE_REASON_MARKERS = (
    "不完整（", "無法可靠重算", "端點未提供", "快照不存在",
    "日期不符", "交易日曆不可用", "unavailable",
)


def _is_unavailable_reason_source(source: str) -> bool:
    s = (source or "").strip()
    return bool(s) and any(m in s for m in _UNAVAILABLE_REASON_MARKERS)


# 已撤回的錯誤標籤（2026-12-25）：「無夜盤節次」曾被誤判寫入已發布
# 12/24 報告（假日前一晚其實有夜盤、歸次一交易日）。2026-12-28 同
# T0 保護合併又把 7.4 舊分類句（次一曆日休市／假日前一晚無夜盤，
# 不分類）凍結在已重算的劇本四旁。這類標籤不是資料值：protect
# merge 不得凍結/沿用，缺失計數視同 unavailable，本次新格若再出現
# 也改誠實 unavailable。未來再撤回標籤時加進來。
_INVALID_CELL_LABELS = ("無夜盤節次", "次一曆日休市",
                        "假日前一晚無夜盤，不分類")


def _is_invalid_cell(value: str) -> bool:
    s = (value or "").strip().strip("`")
    return any(s == label or s.startswith(label + "（")
               for label in _INVALID_CELL_LABELS)




def _gamma_flip_status_label(t0: str, flip, flip_date: str | None, flip_source: str | None) -> str:
    """Describe whether a reported Flip is current-day formal GEX or a dated Proxy reference."""
    if flip is None:
        return MISSING
    if flip_source == "options-market-structure-compact (proxy)":
        if flip_date and flip_date != t0:
            return f"前一交易日 Proxy（{flip_date}；僅供歷史參考，不作當日正式 Flip）"
        return "T0 Proxy（非正式 GEX 模型結果）"
    if flip_source == "options-gamma-levels":
        return "T0 正式 GEX 模型 Flip（模型估算，非實際 Dealer 部位）"
    return "來源／日期未能驗證"


def _snapshot_chain_source_label(chain: dict | None, snapshot_date: str | None, t0: str) -> str:
    """Attribute calculated OI changes to the snapshot bundle that supplied the prior chain."""
    data = chain if isinstance(chain, dict) else {}
    if data.get("c_chg") is None and data.get("p_chg") is None:
        return MISSING
    prior_date = data.get("snapshot_date") or snapshot_date
    date_label = prior_date or "快照日期未提供"
    if data.get("previous_chain_source") == "worker_fallback":
        fb_date = data.get("previous_chain_date") or prior_date
        return f"TAIFEX Proxy futures-options-chain 備援（{fb_date}→{t0}；快照 chain 缺失）"
    if data.get("previous_chain_source") == "report_archive":
        fb_date = data.get("previous_chain_date") or prior_date
        return f"前日 DATA_REPORT chain 存檔基準（{fb_date}→{t0}；快照 chain 缺失）"
    return f"TAIFEX Proxy snapshot bundle ({date_label}→{t0})"


def _combine_source_labels(*sources: str) -> str:
    """Join distinct available source labels, omitting unavailable entries."""
    return "／".join(dict.fromkeys(s for s in sources if s and s != MISSING)) or MISSING


def count_real_missing_cells(text: str) -> int:
    """Single missing-data definition shared by report, JSON and lamp.

    Real missing = ``unavailable`` DATA cells only: table cells whose
    whole content is ``unavailable``, plus bullet data lines whose value
    is unavailable. Narrative mentions (budget-degradation list, TAIFEX
    notes, boilerplate) never count -- 2026-12-19 they inflated 5 real
    cells to 7. The 未取得欄位 list is a field inventory
    (grouped names), NOT the missing count -- the two numbers differed
    (3 fields vs 12 cells on 2026-12-18) and confused口徑.
    """
    total = 0
    for line in text.splitlines():
        if ("失敗標 unavailable" in line or line.startswith("- 真實缺失：")
                or "註記" in line or "降級" in line or "未取得欄位" in line):
            continue
        if line.lstrip().startswith("|"):
            total += sum(1 for c in line.split("|")
                         if c.strip().strip("`") == "unavailable"
                         or _is_invalid_cell(c))
        elif line.startswith("- ") and ("：`unavailable`" in line
                                       or "明細 unavailable" in line):
            total += 1
    return total


def _stamp_real_missing(text: str) -> str:
    """Insert/refresh the machine-readable 真實缺失 line before 未取得欄位."""
    import re as _re
    text = _re.sub(r"^- 真實缺失：.*\n", "", text, flags=_re.M)
    n = count_real_missing_cells(text)
    line = f"- 真實缺失：{n} 格（保護合併後最終 unavailable 格，扣除說明文字；下方未取得欄位為本次抓取盤點，非最終格數）"
    if "\n- 未取得欄位 (" in text:
        return text.replace("\n- 未取得欄位 (", f"\n{line}\n- 未取得欄位 (", 1)
    return text.rstrip("\n") + "\n" + line + "\n"

def _coverage_status_lines(partial: list[str], unavailable: list[str]) -> list[str]:
    """Render partial and unavailable fields as separate, explicit DATA_REPORT lists."""
    partial_fields = list(dict.fromkeys(partial or []))
    unavailable_fields = list(dict.fromkeys(unavailable or []))
    return [
        f"- 部分取得欄位 ({len(partial_fields)})：{', '.join(partial_fields) if partial_fields else '無'}",
        f"- 未取得欄位 ({len(unavailable_fields)})：{', '.join(unavailable_fields) if unavailable_fields else '無'}"
        "（本次抓取盤點；保護合併後最終值見表格，沿用前版者來源欄標示「沿用前版」）",
    ]

def _snapshot_coverage_fields(bundle: dict) -> tuple[str, str, list[str] | None, list[str] | None]:
    """Keep legacy snapshots with no coverage metadata distinct from incomplete snapshots."""
    coverage = bundle.get("coverage")
    collection_status = bundle.get("collection_status") or "unknown"
    if not isinstance(coverage, dict):
        return collection_status, "unknown", None, None
    complete = coverage.get("complete")
    complete_label = "true" if complete is True else "false" if complete is False else "unknown"
    available = coverage.get("available")
    missing = coverage.get("missing")
    return (
        collection_status,
        complete_label,
        available if isinstance(available, list) else [],
        missing if isinstance(missing, list) else [],
    )


def _top10_oi_coverage(call_data: dict, put_data: dict) -> tuple[list[str], list[str]]:
    """Track raw Call/Put Top10 OI independently from its historical change."""
    partial: list[str] = []
    unavailable: list[str] = []
    for side, data in (("call", call_data or {}), ("put", put_data or {})):
        missing = [
            field for key, field in (("buy", "buy_oi"), ("sell", "sell_oi"))
            if data.get(key) is None
        ]
        if missing and len(missing) < 2:
            partial.append(f"options.top10_{side}")
        unavailable.extend(f"options.top10_{side}.{field}" for field in missing)
        if data.get("net") is None:
            unavailable.append(f"options.top10_{side}.net_oi")
    return partial, unavailable


def _market_coverage(market_data: dict) -> tuple[list[str], list[str]]:
    """Count missing/partial quote fields across every overseas market table."""
    partial: list[str] = []
    unavailable: list[str] = []
    for group, rows in (market_data or {}).items():
        for name, quote_data in rows or []:
            q = quote_data if isinstance(quote_data, dict) else {}
            symbol = q.get("symbol") or name
            label = f"{group}.{name}({symbol})"
            missing = [
                field for field in ("price", "change", "pct")
                if q.get(field) is None
            ]
            if q.get("price") is None:
                unavailable.extend(f"{label}.{field}" for field in missing)
            elif missing:
                partial.extend(f"{label}.{field}" for field in missing)
    return partial, unavailable


def _treasury_coverage(yields: dict) -> tuple[list[str], list[str]]:
    """Count missing US Treasury yield/one-day-change fields by tenor."""
    partial: list[str] = []
    unavailable: list[str] = []
    for tenor, data in (yields or {}).items():
        item = data if isinstance(data, dict) else {}
        if item.get("yield") is None:
            unavailable.append(f"美國國債殖利率.{tenor}.yield")
        if item.get("chg") is None:
            target = unavailable if item.get("yield") is None else partial
            target.append(f"美國國債殖利率.{tenor}.日變化")
    return partial, unavailable


def _market_quote_missing_rows(text: str) -> list[str]:
    """Names of 重要市場 table rows containing unavailable cells."""
    lines = text.splitlines()
    try:
        start = lines.index("## 二、重要市場")
        end = lines.index("## 三、期貨")
    except ValueError:
        return []
    missing_rows = []
    for line in lines[start + 1:end]:
        if not line.lstrip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if any(cell.lower() == MISSING for cell in cells):
            missing_rows.append(cells[0] if cells else "unknown")
    return missing_rows


def _validate_market_quote_completeness(text: str) -> list[str]:
    """Report missing core-quote rows loudly; never fail the whole run.

    Policy (#247): core quotes are protected by scheduling (fetched
    first, reserved budget slice), not by rejecting the report.
    Raising here discarded an otherwise complete report and made the
    workflow shell retry the full fetch (sleep 90 + attempt 2),
    doubling runtime past the cap. If upstream truly has no quote,
    the report publishes with honest unavailable cells plus the loud
    note build() inserts; structural validation still raises.
    Returns the missing row names (empty when complete).
    """
    missing_rows = _market_quote_missing_rows(text)
    if missing_rows:
        labels = "、".join(dict.fromkeys(missing_rows))
        print(f"[WARN] DATA_REPORT 重要市場行情缺值 ({len(missing_rows)} 列)："
              f"{labels}（誠實 unavailable 發布，不觸發全量重試）", flush=True)
    return missing_rows

def _add3(a, b, c):
    """Return a complete three-party total; never present a partial sum as the total."""
    if any(value is None for value in (a, b, c)):
        return None
    return a + b + c


def _diff2(a, b):
    return a - b if a is not None and b is not None else None

def _prefer_not_none(primary, fallback):
    """Use fallback only when primary is None; zero is a valid observed value."""
    return fallback if primary is None else primary

def _pct(v) -> str:
    return f"{float(v):+.2f}" if v is not None else MISSING


def _night_scenario(nchg, fgn):
    """Classify the night-session scenario; zero is a valid observed value, not missing data.

    The 2x2 rule (night up/down x foreign long/short) had no branch for a flat
    night session or a neutral foreign flow, so a change of exactly +0 rendered
    all three scenario rows unavailable even though both inputs were present.
    Flat night -> 劇本五（夜盤持平）; neutral foreign flow -> 劇本六（外資中性）.
    Either input genuinely missing still renders unavailable.
    """
    if nchg is None or fgn is None:
        return MISSING, MISSING, MISSING
    # Phase 2 integration: the data layer records classification facts only.
    # No probability claims (續漲機率高 etc. were never calibrated) and no
    # direction instructions; the single authoritative plan is the dashboard
    # trade-plan card (Bias bucket + key-level ladder).
    _fact = "分類事實（夜盤價格方向 × 外資夜盤流量方向）；機率未校準，操作計畫見 dashboard 操作計畫卡"
    if nchg == 0:
        if fgn > 0:
            return "劇本五（夜盤持平）", "夜盤持平＋外資偏多", _fact
        if fgn < 0:
            return "劇本五（夜盤持平）", "夜盤持平＋外資偏空", _fact
        return "劇本五（夜盤持平）", "夜盤持平＋外資中性", _fact
    if fgn == 0:
        _up = nchg > 0
        return ("劇本六（外資中性）",
                f"夜盤{'上漲' if _up else '下跌'}＋外資中性",
                _fact)
    _up, _bull = nchg > 0, fgn > 0
    _play = ("劇本一" if _up and _bull else "劇本二" if _up else "劇本三" if not _bull else "劇本四")
    _cond = f"夜盤{'上漲' if _up else '下跌'}＋外資偏{'多' if _bull else '空'}"
    return _play, _cond, _fact


def _wide_range_flip_label(diag, flip) -> str:
    """Render a wide-range Flip outcome.

    A zero-crossing search that finds no crossing is a result, not missing
    data: the value is honestly "no crossing in the scanned range", never a
    fabricated Flip level. The formal Flip column stays unavailable, because
    no crossing inside the scanned range says nothing about prices outside it.
    """
    value = (flip or {}).get("estimated_underlying")
    if value is not None:
        return _f2(value)
    diag = diag or {}
    if diag.get("zero_crossings") == 0:
        min_gex = diag.get("min_net_gex_1pct")
        max_gex = diag.get("max_net_gex_1pct")
        if min_gex is not None and float(min_gex) >= 0:
            return "無交叉（區間內 Net GEX 恆正）"
        if max_gex is not None and float(max_gex) <= 0:
            return "無交叉（區間內 Net GEX 恆負）"
        return "無交叉"
    return MISSING


def _sbl_publication_line(market: str, metadata: dict | None) -> str:
    """Render scheduled update and observed query time separately.

    The source never publishes a production timestamp, so that field is
    rendered as not applicable; never fabricate one.
    """
    meta = metadata if isinstance(metadata, dict) else {}
    data_date = meta.get("data_date") or MISSING
    expected = meta.get("expected_time") or MISSING
    checked = meta.get("checked_at") or MISSING
    status = meta.get("status") if meta.get("status") in {"published", "pending", "available_after_schedule", "unknown"} else "unknown"
    return f"- {market}：資料日期：`{data_date}`；最後預定更新：`{expected}`；來源回報產製時間：`不適用（來源未發布）`；本次查詢時間：`{checked}`；狀態：`{status}`"
def _sbl_status_line(label: str, status: str | None) -> str:
    """Render an explicit, fail-closed market-coverage status for SBL aggregates."""
    value = status if status in {"complete", "partial", "unavailable"} else "unavailable"
    return f"- {label}完整性：`{value}`"

def _sbl_market_source(label: str | None, market: str) -> str:
    """Per-market SBL source descriptor from the label spot.py resolved.

    The label already names the path that actually supplied the data
    (e.g. TPEx S47 vs TPEx OpenAPI tpex_margin_sbl); when nothing was
    obtained it is "unavailable" and rendering must say so instead of
    restating a static source name.
    """
    if label and label != MISSING:
        return label
    return f"{market}（unavailable）"

def _sbl_source_header(listed_label: str | None, otc_label: str | None) -> str:
    """SBL section source header naming each market's actual supplying path."""
    # A space separates 使用/與 from a Latin source label; the CJK
    # unavailable descriptor joins without one.
    listed = _sbl_market_source(listed_label, "上市")
    otc = _sbl_market_source(otc_label, "上櫃")
    if listed_label and listed_label != MISSING:
        listed = f" {listed}"
    if otc_label and otc_label != MISSING:
        otc = f" {otc}"
    return ("**資料來源：** 各欄位依實際取得市場分別標示；"
            f"借券賣出餘額／增減使用{listed}與{otc}，缺值市場不納入加總。")

def _sbl_publication_label(label: str | None, attempted: str, market: str) -> str:
    """Label for a market's SBL publication-metadata line.

    When data was obtained, the label is the supplying path. When it was
    not, the metadata still describes the primary endpoint attempt, so
    name that endpoint and mark the market unobtained.
    """
    if label and label != MISSING:
        return label
    return f"{attempted}（{market}，未取得）"

def _sbl_market_table(sb: dict) -> str:
    """Render listed, OTC, and combined borrowed-short figures without hiding market splits."""
    return _tbl([
        ("借券賣出餘額", _f3(sb.get("listed_sale_bal")), _f3(sb.get("otc_sale_bal")), _f3(sb.get("sale_bal")), "張"),
        ("借券賣出增減", _f3s(sb.get("listed_sale_chg")), _f3s(sb.get("otc_sale_chg")), _f3s(sb.get("sale_chg")), "張"),
    ], ("項目", "上市", "上櫃", "兩者合計", "單位"))


def _market_quote_table(rows: list[tuple], column_label: str) -> str:
    """Render quote date, retrieval timestamp, and exchange timezone as distinct metadata."""
    return _tbl([
        (name, q["symbol"], _f2(q["price"]), _f2(q["change"]), _pct(q["pct"]),
         q.get("date") or MISSING, q.get("retrieved_at") or MISSING,
         q.get("exchange_timezone") or MISSING,
         (q.get("source") or "Yahoo Finance Chart API") if (q.get("price") is not None or q.get("stale")) else MISSING)
        for name, q in rows
    ], ("項目", "Yahoo Finance 代號", column_label, "漲跌值", "漲跌幅",
        "資料日期（交易所時區）", "擷取時間（UTC）", "交易所時區", "資料來源"))


def _treasury_yield_table(yields: dict) -> str:
    """Render each Treasury tenor with its own source data date and UTC retrieval time."""
    return _tbl([
        (f"美國 {label} 年期殖利率", api_label, _f2(yields[key]["yield"]),
         _f2(yields[key]["chg"]), yields[key].get("date") or MISSING, yields[key].get("retrieved_at") or MISSING,
         yields[key]["source"] if yields[key]["yield"] is not None else MISSING)
        for key, label, api_label in (("2Y", "2", "2 Yr"), ("10Y", "10", "10 Yr"),
                                      ("20Y", "20", "20 Yr"), ("30Y", "30", "30 Yr"))
    ], ("項目", "API 資料欄位／識別", "殖利率（%）", "日變化（百分點）", "資料日期", "擷取時間（UTC）", "資料來源"))


def _tbl(rows: list[tuple], headers: tuple) -> str:
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join(["---"] * len(headers)) + "|"]
    for r in rows:
        lines.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(lines)

# ── F11（2026-10-19）：protect 模式（該 T0 已有已發布報告）三項凍結 ──
# 表格欄位早由 merge_same_t0 保護，但「表格以外」的內容會被新抓取整段覆寫：
# 新聞是當天事件流（必然輪替）、標頭四行是已驗證報告的稽核憑據。
# 維持率缺值必須維持 unavailable，不得沿用前一交易日數值。
# 以下純函式只在 protect=True 時套用；protect=False（無凍結對象）完全不動。

_HEADER_FIELDS = ("報告日期", "資料產出時間", "首次資料產出時間", "產出者", "排定班別")


def _freeze_header(old_text: str, new_text: str) -> str:
    """protect 模式：首次產出時間與報告識別欄位沿用前版值；本次更新時間另行刷新。

    舊版「資料產出時間」與新版「首次資料產出時間」視為同一欄位，
    只改本次文本已存在且前版有值的行；前版缺行不補行。
    """
    import re as _r
    _pat = _r.compile(r"^(\s*-\s*)(報告日期|資料產出時間|首次資料產出時間|產出者|排定班別)(：)(.*?)(\s*)$")
    def _key(label: str) -> str:
        return "首次資料產出時間" if label in ("資料產出時間", "首次資料產出時間") else label
    old_vals: dict = {}
    for ln in old_text.split("\n"):
        m = _pat.match(ln)
        if m and m.group(4).strip():
            old_vals.setdefault(_key(m.group(2)), m.group(4))
    if not old_vals:
        return new_text
    out: list[str] = []
    for ln in new_text.split("\n"):
        m = _pat.match(ln)
        if m and old_vals.get(_key(m.group(2))):
            ln = m.group(1) + m.group(2) + m.group(3) + old_vals[_key(m.group(2))] + m.group(5)
        out.append(ln)
    return "\n".join(out)


def _freeze_first_output_time(old_text: str, new_text: str) -> str:
    """Keep the first publication timestamp immutable, including --force-rewrite runs."""
    import re as _r
    _pat = _r.compile(r"^(\s*-\s*)(資料產出時間|首次資料產出時間)(：)(.*?)(\s*)$")
    old_value = None
    for ln in old_text.split("\n"):
        m = _pat.match(ln)
        if m and m.group(4).strip():
            old_value = m.group(4)
            break
    if old_value is None:
        return new_text
    out = []
    replaced = False
    for ln in new_text.split("\n"):
        m = _pat.match(ln)
        if m and not replaced:
            ln = m.group(1) + m.group(2) + m.group(3) + old_value + m.group(5)
            replaced = True
        out.append(ln)
    return "\n".join(out)


_NEWS_ANCHOR = "重大經濟數據、央行事件與重大市場新聞"


def _news_span(lines: list[str]) -> tuple[int, int] | None:
    """新聞區塊行號區間 [start, end)：標題行之後到下一個 '## ' 章節之前。"""
    start = None
    for i, ln in enumerate(lines):
        s = ln.strip()
        if s.startswith("###") and _NEWS_ANCHOR in s:
            start = i + 1
            break
    if start is None:
        return None
    for j in range(start, len(lines)):
        if lines[j].startswith("## "):
            return (start, j)
    return (start, len(lines))


def _freeze_news(old_text: str, new_text: str) -> str:
    """protect 模式：新聞區塊整段沿用前版（本次抓到的新聞丟棄）。

    新聞是事件流不是 T0 快照，同 T0 重跑必然換成當天新聞，等於改寫已發布報告
    所引用的內容（事件 1-12 的標題／時間／連結會整批位移）。
    """
    ol, nl = old_text.split("\n"), new_text.split("\n")
    os_, ns = _news_span(ol), _news_span(nl)
    if not os_ or not ns:
        return new_text
    seg = ol[os_[0]:os_[1]]
    if not any(x.strip() for x in seg):
        return new_text
    return "\n".join(nl[:ns[0]] + seg + nl[ns[1]:])


_SRC_TIME_PAT = r"^(\s*-\s*資料日期：.*?；(?:資料時間|報告產製時間)：)([^；]*)(；.*)$"


def _freeze_src_time(old_text: str, new_text: str) -> str:
    """protect 模式（Case A 同盤別重跑）：`四.資料來源` 的報告產製時間沿用前版。

    舊報告的「資料時間」與新報告的「報告產製時間」均代表報告產製時間，
    性質與標頭的「資料產出時間」相同。兼容舊標籤，避免既有報告重跑時失去凍結。
    若不凍結，同盤別重跑必然逐字不同 →
    sha 漂移＋無意義 commit，main() 的「不寫檔」等於白做。
    只換時間值（資料日期／時區等其餘部分不動）；前版無此行不補行（補行屬改寫）。
    """
    import re as _r
    _pat = _r.compile(_SRC_TIME_PAT)
    old_t: str | None = None
    for ln in old_text.split("\n"):
        m = _pat.match(ln)
        if m and m.group(2).strip():
            old_t = m.group(2)
            break
    if old_t is None:
        return new_text
    out: list[str] = []
    for ln in new_text.split("\n"):
        m = _pat.match(ln)
        if m:
            ln = m.group(1) + old_t + m.group(3)
        out.append(ln)
    return "\n".join(out)


_SESSION_RANK = {"日盤": 1, "全日": 2}


def _old_session(old_text: str) -> str:
    """由舊檔自身推得盤別；認不出回 ""（呼叫端須保守視為同盤別 → 走凍結）。

    優先讀標頭 `- 產出盤別：`；該行缺漏時退回 `四.資料來源` 區的
    `- 日盤／夜盤標記：`（含夜盤 → 全日，僅日盤 → 日盤）。
    """
    import re as _r
    m = _r.search(r"(?m)^- 產出盤別：`?(\S+?)`?\s*$", old_text)
    if m:
        return m.group(1)
    m = _r.search(r"(?m)^- 日盤／夜盤標記：(.+)$", old_text)
    if m:
        return "全日" if "夜盤" in m.group(1) else "日盤"
    return ""


def _is_session_upgrade(old_text: str, new_session: str) -> bool:
    """本次是否盤別升級（Case B：前版日盤 → 本次全日，或任何更高盤別/更多節次）。

    Case B 是每日盤前報告的正規路徑（週二早上的報告＝週一全日＋週二盤前新聞），
    新聞必須刷新，否則每天早上的報告永遠只拿到前一晚的新聞。
    前版或本次盤別認不出 → False（保守、安全失敗，走 Case A 凍結）。
    """
    o, n = _old_session(old_text), new_session
    if o not in _SESSION_RANK or n not in _SESSION_RANK:
        return False
    return _SESSION_RANK[n] > _SESSION_RANK[o]


def _coerce_report_date(value) -> str | None:
    """把報告文字裡的日期格正規化為 YYYY-MM-DD；無法判定回 None。

    接受 YYYY-MM-DD 與 YYYYMMDD；unavailable／空白／非法日期一律回 None。
    """
    import datetime as _dt
    import re as _re
    if value is None:
        return None
    s = str(value).strip().strip("`").strip()
    if not s or s in (MISSING, "—", "-"):
        return None
    m = _re.match(r"^(\d{4})-(\d{2})-(\d{2})$", s)
    if not m:
        m = _re.match(r"^(\d{4})(\d{2})(\d{2})$", s)
        if not m:
            return None
        s = f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    try:
        _dt.date.fromisoformat(s)
    except ValueError:
        return None
    return s


def _extract_report_t0(text: str) -> str | None:
    """從報告文字取出 T0（報告本身的交易日期）。

    優先順序：`- T0 交易日期：` 標頭行 → `# DATA_REPORT_YYYYMMDD` 標題
    → §18 `- 資料日期：...；本次報告產製時間` 行。都沒有回 None。
    """
    import re as _re
    m = _re.search(r"T0 交易日期：`?(\d{4}-\d{2}-\d{2})`?", text)
    if m:
        return _coerce_report_date(m.group(1))
    m = _re.search(r"^# DATA_REPORT_(\d{8})\s*$", text, _re.M)
    if m:
        return _coerce_report_date(m.group(1))
    m = _re.search(r"- 資料日期：(\d{4}-\d{2}-\d{2})；本次報告產製時間", text)
    if m:
        return _coerce_report_date(m.group(1))
    return None


def _top10_dates_from_text(text: str) -> dict:
    """從報告文字取出前十大區段的資料日期（以前版文字為準）。

    回傳 {"futures": date|None, "call": date|None, "put": date|None,
            "futures_month": str|None, "month": str|None}；
    某邊日期為 unavailable 或該日期行缺失時對應值為 None。
    """
    import re as _re
    out = {"futures": None, "call": None, "put": None,
           "futures_month": None, "month": None}
    hkey: tuple = (None, None, None)
    for ln in text.split("\n"):
        s = ln.strip()
        m = _re.match(r"^(#{2,4})\s+(.*\S)\s*$", s)
        if m:
            lv = len(m.group(1))
            cur = list(hkey)
            cur[lv - 2] = m.group(2)
            for k in range(lv - 1, 3):
                cur[k] = None
            hkey = tuple(cur)
            continue
        m = _re.match(
            r"^- 資料日期：買權 (\d{4}-\d{2}-\d{2}|unavailable)／賣權 "
            r"(\d{4}-\d{2}-\d{2}|unavailable) \(TypeOfTraders=0 全部交易人；"
            r"契約月份 (\d{6}|unavailable)\)", s)
        if m and any("選擇權前十大" in (p or "") for p in hkey):
            out["call"] = _coerce_report_date(m.group(1))
            out["put"] = _coerce_report_date(m.group(2))
            out["month"] = None if m.group(3) == "unavailable" else m.group(3)
            continue
        m = _re.match(
            r"^- 資料日期：(\d{4}-\d{2}-\d{2}|unavailable) \(TypeOfTraders=0 全部交易人；"
            r"契約月份 (\d{6}|unavailable)\)", s)
        if m and any("前十大交易人多空未平倉部位" in (p or "") for p in hkey):
            out["futures"] = _coerce_report_date(m.group(1))
            out["futures_month"] = None if m.group(2) == "unavailable" else m.group(2)
    return out


def _is_top10_section(hkey) -> bool:
    """該區段是否為前十大（期貨 §三-4 或選擇權 §17）：其底層 TAIFEX 前十大
    資料集文件化落後約一日（最新 = T-1），為年齡門檻唯一允許 T-1 的區段。"""
    return any(
        ("選擇權前十大" in (p or "") or "前十大交易人多空未平倉部位" in (p or ""))
        for p in hkey)


def _age_gate_allows(data_date, t0, allow_t1, prev_trading_day=None) -> bool:
    """年齡門檻：資料日期須為 T0；文件化落後來源另允 T0 之前最近一個台股交易日。

    T-1 以交易日計：prev_trading_day 由呼叫端以 src/t0.py 的
    prev_trading_day（TWSE 休市日曆）算出並傳入。例如 T0=11/30（週一）時
    11/27（週五）是前一交易日，允許沿用；T0=11/30、舊值 11/26（再往前
    一個交易日）則過期，不沿用。prev_trading_day 為 None（日曆不可用、
    無法驗證）時 fail-closed：只允許資料日期 = T0。日期缺失或過期回 False。"""
    if not data_date or not t0:
        return False
    if data_date == t0:
        return True
    if allow_t1 and prev_trading_day:
        return data_date == prev_trading_day
    return False


def _resolve_carried_value_date(hkey, label, old_cells, cur_header,
                                old_top10, old_table_dates, t0):
    """判定舊列被沿用值的資料日期；無法判定回 None（不沿用）。

    優先順序：列內資料日期欄（重要市場等表）→ 前十大區段日期行
    （§三-4 期貨前十大、§17 選擇權前十大，分買權／賣權邊）
    → 同表資料日期列（Gamma Wall／Flip、GEX 等表內的「…資料日期」列）
    → 來源格「資料日期：」標示（融資維持率、履約價資料筆數等）
    → 報告 T0（管線契約：未標示日期的列皆為 T0 資料；T0 本身取不到時回 None）。
    """
    import re as _re
    # 1. 列內資料日期欄：日期即在列中，最直接的證據。
    if cur_header:
        for _idx, _h in enumerate(cur_header):
            if "資料日期" in (_h or ""):
                if _idx >= len(old_cells):
                    return None
                _d = _coerce_report_date(old_cells[_idx])
                return _d  # 欄位存在但值無效 → 無法判定（不沿用）
    # 2. 前十大區段日期行：買權／賣權分邊；期貨前十大單一日期。
    if _is_top10_section(hkey):
        if label.startswith("買權"):
            return old_top10.get("call")
        if label.startswith("賣權"):
            return old_top10.get("put")
        if label.startswith("期貨前十大") or any(
                "前十大交易人多空未平倉部位" in (p or "") for p in hkey):
            return old_top10.get("futures")
        return None
    # 3. 同表資料日期列。
    if hkey in old_table_dates:
        return old_table_dates[hkey]
    # 4. 來源格「資料日期：」標示。
    if old_cells:
        _src = old_cells[-1] or ""
        if "資料日期" in _src:
            _m = _re.search(r"資料日期：?\s*(\d{4}-\d{2}-\d{2}|\d{8})", _src)
            if _m:
                return _coerce_report_date(_m.group(1))
            return None
    # 5. 報告 T0。
    return t0


def _count_would_carry(new_cells, old_cells) -> int:
    """計算某列若未被年齡門檻擋下、合併迴圈會填入的缺值格數（供註記用）。

    只計本次缺值、舊版有值的填入格；新舊皆有值時新值勝出（非維持
    unavailable），不計入——註記的目的是讓誠實空白的格子看得見。"""
    n = 0
    for j in range(1, len(new_cells)):
        if j >= len(old_cells):
            break
        if ((new_cells[j] == MISSING or _is_invalid_cell(new_cells[j]))
                and old_cells[j] not in (MISSING, "")
                and not _is_invalid_cell(old_cells[j])):
            n += 1
    return n


def _carry_top10_date_labels(merged: str, old_text: str, t0, prev_trading_day=None):
    """被沿用的前十大值，其日期／月份標籤一起帶過來（fix (b)）。

    只處理：新日期為 unavailable、舊日期通過年齡門檻、且該邊表格在合併後
    確有沿用值（來源格以「沿用前版」開頭）的情況；否則維持本次結果
    （誠實 unavailable）。日期行一律按舊行原樣帶回，不加修飾，
    以免破壞 builder 對該行的解析。"""
    import re as _re
    if not t0:
        return merged
    old_top10 = _top10_dates_from_text(old_text)

    def _section_span(text, heading_pat):
        m = _re.search(heading_pat, text, _re.M)
        if not m:
            return None, None
        start = m.end()
        m2 = _re.search(r"^### ", text[start:], _re.M)
        end = start + m2.start() if m2 else len(text)
        return start, end

    def _side_carried(span, side_prefix):
        for ln in span.split("\n"):
            s = ln.strip()
            if not (s.startswith("|") and s.endswith("|")):
                continue
            cells = [c.strip() for c in s.strip("|").split("|")]
            if len(cells) < 2 or not cells[0].startswith(side_prefix):
                continue
            if (cells[-1] or "").startswith("沿用前版"):
                return True
        return False

    # --- §17 選擇權前十大：買權／賣權分邊 ---
    start, end = _section_span(merged, r"^### (?:17|18)．選擇權前十大\s*$")
    if start is not None:
        span = merged[start:end]
        m = _re.search(
            r"^- 資料日期：買權 (\d{4}-\d{2}-\d{2}|unavailable)／賣權 "
            r"(\d{4}-\d{2}-\d{2}|unavailable) \(TypeOfTraders=0 全部交易人；"
            r"契約月份 (\d{6}|unavailable)\)", span, _re.M)
        if m:
            new_call, new_put, new_month = m.group(1), m.group(2), m.group(3)
            rep_call, rep_put, rep_month = new_call, new_put, new_month
            if (new_call == "unavailable" and old_top10.get("call")
                    and _age_gate_allows(old_top10["call"], t0, True, prev_trading_day)
                    and _side_carried(span, "買權")):
                rep_call = old_top10["call"]
            if (new_put == "unavailable" and old_top10.get("put")
                    and _age_gate_allows(old_top10["put"], t0, True, prev_trading_day)
                    and _side_carried(span, "賣權")):
                rep_put = old_top10["put"]
            if (new_month == "unavailable" and old_top10.get("month")
                    and (rep_call != new_call or rep_put != new_put)):
                rep_month = old_top10["month"]
            if (rep_call, rep_put, rep_month) != (new_call, new_put, new_month):
                span = span.replace(
                    m.group(0),
                    f"- 資料日期：買權 {rep_call}／賣權 {rep_put} "
                    f"(TypeOfTraders=0 全部交易人；契約月份 {rep_month})", 1)
                merged = merged[:start] + span + merged[end:]

    # --- §三-4 期貨前十大 ---
    start, end = _section_span(merged, r"^### 4．前十大交易人多空未平倉部位\s*$")
    if start is not None:
        span = merged[start:end]
        m = _re.search(
            r"^- 資料日期：(\d{4}-\d{2}-\d{2}|unavailable) \(TypeOfTraders=0 全部交易人；"
            r"契約月份 (\d{6}|unavailable)\)", span, _re.M)
        if m:
            new_date, new_month = m.group(1), m.group(2)
            rep_date, rep_month = new_date, new_month
            if (new_date == "unavailable" and old_top10.get("futures")
                    and _age_gate_allows(old_top10["futures"], t0, True, prev_trading_day)
                    and _side_carried(span, "前十大交易人")):
                rep_date = old_top10["futures"]
            if (new_month == "unavailable" and old_top10.get("futures_month")
                    and rep_date != new_date):
                rep_month = old_top10["futures_month"]
            if (rep_date, rep_month) != (new_date, new_month):
                span = span.replace(
                    m.group(0),
                    f"- 資料日期：{rep_date} (TypeOfTraders=0 全部交易人；契約月份 {rep_month})", 1)
                merged = merged[:start] + span + merged[end:]
    return merged


def merge_same_t0(old_text: str, new_text: str, new_session: str = "全日",
                  protect: bool = True, prev_trading_day: str | None = None) -> tuple[str, int]:
    """同 T0 保護：次日晨間全日刷新會覆寫同檔，若本次某格缺失而前版同位有值，沿用舊格。

    規則（穩定優先，2026-10-14 定案：已發布報告只認凍結版 bytes，
    同 T0 重跑一律不得靜默改值，否則已驗證報告隔幾小時就變紅）：
    - 只處理表格資料列；標籤格 (j==0) 永不覆寫，列名去裝飾比對（增減區間後綴不影響對齊）。
    - 新格 == 'unavailable' 且舊格有值才填入；有填入列的來源格隨值沿用。
    - 新舊皆有實值但不同 → 沿用舊值（連 Yahoo 浮動、新聞輪替一併凍結；
      真正的新值走 gapfill/SOP 3.5 明示補登，報告跟著重驗）。
      融資維持率另允許較高優先級來源覆寫較低優先級來源（TWSE 自建 > Blave > 人工）；新列前值遞補而舊列不是時也沿用舊值。
    - 表頭／分隔列／標題／註記行一律不動；有填入才在未取得行後加註記。
    - 盤別規則（C1，2026-10-16：同一 T0 檔先被 19:00 日盤寫、隔晨全日後寫，
      舊規則會把後寫的正確夜盤蓋回去）：
      舊檔=日盤、新檔=全日 → 以新檔為準（仍對舊檔做 MISSING 填空）；
      舊檔=全日、新檔=日盤（延遲班次倒插）→ 保留舊檔（全日為權威）；
      盤別相同或未知 → 維持上述穩定優先行為。
    - protect=False（B1，2026-10-17：該 T0 尚無報告、無凍結對象，或 --force-rewrite
      人工明示）：取消「新舊皆有實值沿用舊值」，改以本次新抓取覆蓋並計數於
      「同 T0 覆蓋」註記；MISSING 填空、_fb 遞補取舊、標籤格永不覆寫、
      盤別規則全部照舊。
    - 年齡門檻（2026-12-10，正確優先於零缺失）：沿用舊值之前，須先證明其
      資料日期是 T0；文件化落後來源（前十大，TAIFEX 官方／Proxy，落後約一日）
      另允 T0 之前最近一個台股交易日（由呼叫端以 src/t0.py 的 TWSE 交易日曆
      算出，經 prev_trading_day 參數傳入；日曆不可用時 fail-closed，只允 T0）。
      日期過期或無法判定時一律不沿用，維持 unavailable（fail-closed）。
      前一交易日的舊值只允許補缺值，不允許凍結本次新值（本次有 T0 新值時
      新值勝出）。日期判定優先順序：列內資料日期欄 →
      前十大區段日期行 → 同表資料日期列 → 來源格「資料日期：」標示 →
      報告 T0（管線契約：未標示日期的列皆為 T0 資料）。被沿用的前十大值，
      其日期／月份標籤隨值一起帶回（新日期為 unavailable 時才帶）。
      擋下的格數與涉及列記入註記行與 [INFO] log。
    - protect=True 時另在表格比對之前凍結表格以外的內容（F11，2026-10-19：
      已發布報告的 T0 被重跑時 DATA 不得被破壞）：
       · 維持率列：本次 unavailable 時不得沿用前版數值；由表格合併的 T0 缺值特例處理。
      · 同盤別重跑（Case A：週五全日已發布，週一早上又是同 T0 同盤別）→ 新聞
        凍結沿用前版（否則被換成週一的新聞）、標頭四行凍結、報告產製時間行凍結。
      · 盤別升級（Case B：前版日盤 → 本次全日）→ 新聞與標頭、資料時間都允許
        更新；這是每日盤前報告的正規路徑（週二早上的報告＝週一全日＋週二盤前
        新聞），凍結等於讓每天早上的報告只拿到前一晚的新聞。
      判斷不出前版盤別時一律保守走 Case A（凍結）；詳見 _is_session_upgrade。
    回傳 (合併後文本, 填入格數)。
    """
    import re as _re
    old_session = _old_session(old_text)
    if old_session == "日盤" and new_session == "全日":
        prefer_new = True
    elif old_session == "全日" and new_session == "日盤":
        return old_text, 0
    else:
        prefer_new = False

    # Publication lineage is immutable even when --force-rewrite intentionally replaces data values.
    new_text = _freeze_first_output_time(old_text, new_text)
    # 本次合併註記由本次結果重新產生；新文本若帶著前次合併的註記
    # （重跑已合併報告），先移除避免過期註記殘留誤導。
    new_text = _re.sub(r"(?m)^- 註記：同 T0 (?:保護|穩定|覆蓋|年齡門檻)：.*\n", "", new_text)

    if protect:  # F11：表格以外的三塊（標頭／新聞／維持率來源）也沿用前版
        if not _is_session_upgrade(old_text, new_session):
            new_text = _freeze_header(old_text, new_text)
            new_text = _freeze_news(old_text, new_text)
            new_text = _freeze_src_time(old_text, new_text)

    def _parse(text: str) -> tuple[list[str], dict]:
        import re as _re2
        lines = text.split("\n")
        hkey: tuple = (None, None, None)
        rows: dict = {}
        for i, ln in enumerate(lines):
            s = ln.strip()
            m = _re2.match(r"^(#{2,4})\s+(.*\S)\s*$", s)
            if m:
                lv = len(m.group(1))
                cur = list(hkey)
                cur[lv - 2] = m.group(2)
                for k in range(lv - 1, 3):
                    cur[k] = None
                hkey = tuple(cur)
                continue
            if s.startswith("|") and s.endswith("|"):
                cells = [c.strip() for c in s.strip("|").split("|")]
                if cells and all(_re2.fullmatch(r":?-{3,}:?", c or "") for c in cells):
                    continue  # 分隔列
                nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
                nc = [c.strip() for c in nxt.strip("|").split("|")] if nxt.startswith("|") else []
                if nc and all(_re2.fullmatch(r":?-{3,}:?", c or "") for c in nc):
                    continue  # 表頭列（下一行是分隔列）
                if cells:
                    rows[(hkey, cells[0])] = cells
        return lines, rows

    new_lines, new_rows = _parse(new_text)
    _, old_rows = _parse(old_text)

    def _norm_label(s: str) -> str:
        # 列名去裝飾（…增減 (2026-09-22→2026-09-24) → …增減），新舊標籤才能對上；
        # j==0 標籤格永不覆寫，只填數值格。
        return _re.sub(r"[（(].*$", "", s).strip()

    # 舊表改以正規化標籤索引
    old_norm: dict = {}
    for (hkey, first), cells in old_rows.items():
        old_norm[(hkey, _norm_label(first))] = cells
    # 年齡門檻前置：T0、前十大舊日期、同表資料日期列。
    t0 = _extract_report_t0(old_text) or _extract_report_t0(new_text)
    old_top10 = _top10_dates_from_text(old_text)
    old_table_dates: dict = {}
    for (_hk, _first), _ocells in old_rows.items():
        if "資料日期" in _norm_label(_first) and len(_ocells) > 1:
            old_table_dates.setdefault(_hk, _coerce_report_date(_ocells[1]))
    filled = 0
    kept = 0
    kept_rows: list[str] = []
    overwritten = 0
    blocked_cells = 0
    blocked_rows: list[str] = []
    out_lines = []
    hkey: tuple = (None, None, None)
    cur_header: list | None = None
    import re as _re3
    for i, ln in enumerate(new_lines):
        s = ln.strip()
        m = _re3.match(r"^(#{2,4})\s+(.*\S)\s*$", s)
        if m:
            lv = len(m.group(1))
            cur = list(hkey)
            cur[lv - 2] = m.group(2)
            for k in range(lv - 1, 3):
                cur[k] = None
            hkey = tuple(cur)
            cur_header = None
            out_lines.append(ln)
            continue
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            is_sep = bool(cells) and all(_re3.fullmatch(r":?-{3,}:?", c or "") for c in cells)
            nxt = new_lines[i + 1].strip() if i + 1 < len(new_lines) else ""
            nc = [c.strip() for c in nxt.strip("|").split("|")] if nxt.startswith("|") else []
            is_hdr = bool(nc) and all(_re3.fullmatch(r":?-{3,}:?", c or "") for c in nc)
            if is_hdr:
                cur_header = cells
            if not is_sep and not is_hdr and cells:
                _label = _norm_label(cells[0])
                old = old_norm.get((hkey, _label))
                # 已撤回標籤（如「無夜盤節次」）不是資料值：舊格視同
                # unavailable 不得凍結/沿用；本次新格若出現改誠實
                # unavailable（舊版真值仍可填入）。標籤格 j==0 不動。
                if any(_is_invalid_cell(c) for c in cells[1:]):
                    cells = [cells[0]] + [
                        MISSING if _is_invalid_cell(c) else c
                        for c in cells[1:]]
                    ln = "| " + " | ".join(cells) + " |"
                if old is not None and any(_is_invalid_cell(c) for c in old[1:]):
                    old = [old[0]] + [
                        MISSING if _is_invalid_cell(c) else c
                        for c in old[1:]]
                # Borrowed-security balances are source-sensitive and unit-sensitive.
                # Never carry forward an older T0 value: it may have legacy share/lot
                # semantics. Use this run's validated source value, or keep unavailable.
                _borrowed_row = (
                    any("借券資料" in (part or "") for part in hkey)
                    and _label in {"整體市場借券餘額", "借券賣出餘額", "借券賣出增減"}
                )
                if _borrowed_row:
                    old = None
                # If the complete Asian-index batch is stale versus T0, the current
                # unavailable values are authoritative. Do not let same-T0 protection
                # silently restore yesterday's prices from the previous report.
                _asia_stale_row = (
                    any("亞洲主要指數" in (part or "") for part in hkey)
                    and "亞洲主要指數資料日期落後 T0" in new_text
                )
                if _asia_stale_row:
                    old = None
                # ADR stale rows are authoritative unavailable values. Never refill
                # their quote/date/source cells from the previous same-T0 report.
                _adr_stale_row = (
                    any("台灣相關ADR" in (part or "") for part in hkey)
                    and len(cells) > 1
                    and f"<!-- ADR_STALE_SYMBOLS:{cells[1]} -->" in new_text
                )
                if _adr_stale_row:
                    old = None
                # Same rule for every other quote group （美股指數/期貨/匯率/
                # 原油黃金Bitcoin): a row this run rejected as stale is
                # authoritative unavailable; never refill it from the
                # published same-T0 report (2026-12-23 S&P/Dow stale close
                # counted as zero missing). Section match is exact because
                # 美股指數期貨 contains 美股指數 as a substring.
                _quote_stale_row = (
                    any(part in {"美股指數", "美股指數期貨", "主要匯率",
                                 "原油黃金Bitcoin"} for part in hkey if part)
                    and len(cells) > 1
                    and f"<!-- QUOTE_STALE_SYMBOLS:{cells[1]} -->" in new_text
                )
                if _quote_stale_row:
                    old = None
                # Settled-expiry walls are stale for the next session even
                # though they were published under the same T0 earlier that
                # day. When this run declares walls unavailable because the
                # primary expiry settled, never carry the settled contract's
                # Call/Put Wall / Max Pain forward as current.
                _settled_wall_row = (
                    _label in {"Call Wall 價位", "Put Wall 價位", "Max Pain 價位",
                               "對應到期月份"}
                    and "Call/Put Wall 與 Max Pain unavailable" in new_text
                )
                if _settled_wall_row:
                    old = None
                # GEX is a model output tied to this run's chain/delta
                # inputs and to the GEX_LEVELS_JSON block (not a table,
                # never carried). Carrying old Net/Gross GEX cells while
                # the JSON block is absent made the report show values
                # the builder correctly treated as unavailable/disabled.
                # 寧缺勿舊: GEX rows always take this run's result.
                _gex_row = (
                    any("GEX 整體曝險" in (part or "") for part in hkey)
                    or _label.startswith("GEX ")
                    or _label in {"Net GEX", "Gross GEX", "模型品質", "部位正負號假設", "履約價資料筆數",
                                  "正 Net GEX 最大履約價", "負 Net GEX 最低履約價",
                                  "原始 Call OI", "原始 Put OI",
                                  "模型納入 Call OI", "模型納入 Put OI"}
                )
                if _gex_row:
                    old = None
                # 年齡門檻（2026-12-10）：舊值須證明其資料日期是 T0（前十大區段
                # 另允 T0 之前最近一個台股交易日）；日期過期或無法判定時不沿用
                # （old=None），缺值維持 unavailable；新舊皆有值時不以過期舊值
                # 凍結新值。前一交易日舊值只允許補缺值：本次已有 T0 新值時新值
                # 勝出，不以舊值凍結（_old_may_freeze=False）。
                _old_may_freeze = True
                if old is not None and len(old) == len(cells):
                    _row_date = _resolve_carried_value_date(
                        hkey, _label, old, cur_header, old_top10, old_table_dates, t0)
                    # Gamma Flip 前一交易日 Proxy 是明示的歷史參考列（狀態列
                    # 標「前一交易日…僅供歷史參考」），不是冒充當日值；同 T0
                    # 重跑本次 compact 降級時，沿用已發布的參考列（只補缺值、
                    # 不凍結新值），日期須恰為前一交易日。
                    _flip_reference = (
                        any("Gamma Flip" in (part or "") for part in hkey)
                        and prev_trading_day and _row_date == prev_trading_day)
                    if _flip_reference:
                        _old_may_freeze = False
                    elif not _age_gate_allows(_row_date, t0, _is_top10_section(hkey),
                                            prev_trading_day):
                        _would = _count_would_carry(cells, old)
                        blocked_cells += _would
                        if _would:
                            _section = "／".join(x for x in hkey if x)
                            _row_label = f"{_section}／{_label}" if _section else _label
                            if _row_label not in blocked_rows:
                                blocked_rows.append(_row_label)
                        old = None
                    elif _row_date != t0:
                        _old_may_freeze = False
                # 衍生判定列（2026-12-28）：7.4 夜盤流量分類三列與
                # Gamma Flip 狀態是本次輸入的確定性重算，不是待凍結的
                # 已發布資料值。輸入補齊後舊判定（尤其已撤回前提下算出
                # 的分類句）不得凍結蓋過本次重算；本次缺值時仍可沿用
                # 前版補空（_old_may_freeze=False 只取消凍結、不取消填空）。
                # 六、期現選方向對照的判定／期選組合欄同理，但同列數值
                # 欄維持原凍結，故以欄位索引逐格豁免。
                _derived_judgment_row = (
                    (any("7.4 夜盤流量分類" in (part or "") for part in hkey)
                     and _label in {"流量分類", "分類條件", "分類說明"})
                    or _label == "Gamma Flip 狀態")
                if _derived_judgment_row:
                    _old_may_freeze = False
                _no_freeze_cells = set()
                if (any("期現選方向對照" in (part or "") for part in hkey)
                        and cur_header):
                    _no_freeze_cells = {
                        j for j, name in enumerate(cur_header)
                        if name in {"判定", "期選組合"}}
                if old and len(old) == len(cells):
                    # 夜盤衍生欄位若數值完全相同、只有來源標籤改善，應更新來源欄，
                    # 不應把「沿用前版」凍結成永久標籤；數值有差異時仍走原同 T0 保護。
                    _night_derived_row = (
                        (any("期貨與現貨關係" in (part or "") for part in hkey)
                         and _label == "夜盤價格相對日盤收盤的變化")
                        or (any("7.1 日夜盤價格與成交量對照" in (part or "") for part in hkey)
                            and _label in {"收盤價", "成交量"})
                    )
                    if (_night_derived_row and len(cells) >= 3
                            and cells[1:-1] == old[1:-1]
                            and cells[-1] not in (MISSING, "")
                            and cells[-1] != old[-1]):
                        old = None
                    # 本次 OI 增減是由前後日快照共同合約計算；若前版數值缺失、
                    # 本次已有計算值，舊版「端點未提供」不得凍結覆蓋本次來源。
                    _oi_change_row = (
                        "OI 增減" in _label
                        or "OI 增加最多" in _label
                        or "OI 減少最多" in _label
                    )
                    if (_oi_change_row and len(cells) > 2
                            and cells[1] not in (MISSING, "")):
                        # OI 變化是本次由共同合約快照重算；即使舊版數值存在，
                        # 也必須讓本次數值與本次快照來源一起更新，不能凍結舊來源。
                        old = None
                    # Gamma Flip 本次沒有零交叉時，只清除 Flip 價位；GEX 資料日期仍須保留本次來源日期。
                    # 選擇權表內的「本次報告產製時間」是執行稽核時間，不是 T0 市場數據，必須每次重跑刷新。
                    _volatile_option_timestamp = (
                        _label == "本次報告產製時間"
                        and any("選擇權交易日期" in (part or "") for part in hkey)
                    )
                    if _volatile_option_timestamp:
                        old = None
                    _gamma_flip_section = any("Gamma Flip" in (part or "") for part in hkey)
                    if _gamma_flip_section:
                        # 本次正式搜尋無零交叉時 Flip 缺值是權威結果，不沿用；
                        # 但 compact 預算降級造成的缺值不是權威結果，沿用已
                        # 發布的前一交易日參考列（年齡門檻另驗日期）。
                        if (_label == "Gamma Flip 價位" and len(cells) > 1
                                and cells[1] == MISSING
                                and "options-market-structure-compact" not in new_text.split("全域時間預算降級")[-1].split("\n")[0]):
                            old = None
                        # GEX 資料日期描述本次輸入資料，不是 Flip 是否找到；每次以本次來源刷新。
                        if _label == "GEX 資料日期":
                            old = None
                # T0 維持率來源優先序：TWSE 自建 > Blave > 同 T0 人工輸入。
                # unavailable 必須清除舊值；較高優先級新來源可取代舊來源，低優先級不可倒灌。
                if _label == "融資維持率":
                    if len(cells) > 1 and cells[1] == MISSING:
                        old = None
                    elif old and len(old) == len(cells):
                        def _ratio_source_priority(source):
                            if "TWSE 上市自建估算" in source:
                                return 3
                            if "Blave" in source:
                                return 2
                            if "人工輸入" in source:
                                return 1
                            return 0
                        new_priority = _ratio_source_priority(cells[-1])
                        old_priority = _ratio_source_priority(old[-1])
                        if old_priority > new_priority:
                            out_lines.append("| " + " | ".join(old) + " |")
                            continue
                        elif new_priority > old_priority:
                            old = None
                if old and len(old) == len(cells):
                    new_cells = list(cells)
                    new_last = new_cells[-1]
                    old_last = old[-1]
                    # 新列是 fallback（前值遞補）而舊列不是 → 舊值較新，整列優先舊值
                    _fb = ("遞補" in new_last) and ("遞補" not in old_last)
                    _touched = False
                    _carried_forward = False
                    _night_quote_row = (
                        any("台指期近月夜盤行情" in (part or "") for part in hkey)
                        and _label in {"開盤價", "最高價", "最低價", "收盤價", "漲跌點數", "漲跌幅", "成交量", "夜盤高點及低點"}
                    )
                    # 舊列有值但來源格是過期的 unavailable 理由（值後來補上、
                    # 標籤沒跟著更新）：本次來源正常時不得把舊理由凍結回來。
                    _old_src_stale = (
                        _is_unavailable_reason_source(old_last)
                        and any(old[k] not in (MISSING, "")
                                for k in range(1, len(old) - 1)))
                    _new_src_ok = (new_last not in (MISSING, "")
                                   and not _is_unavailable_reason_source(new_last))
                    for j in range(1, len(new_cells)):
                        if new_cells[j] == MISSING and old[j] not in (MISSING, ""):
                            new_cells[j] = old[j]
                            filled += 1
                            _touched = True
                            _carried_forward = True
                        elif (_fb and old[j] not in (MISSING, "") and new_cells[j] != old[j]
                                and not (j == len(new_cells) - 1
                                         and _old_src_stale and _new_src_ok)):
                            new_cells[j] = old[j]
                            filled += 1
                            _touched = True
                        elif (_night_quote_row and protect and not _fb
                                and new_last not in (MISSING, "", "unavailable")
                                and not new_last.startswith("沿用前版")
                                and new_cells[j] not in (MISSING, "")
                                and new_cells[j] != old[j]):
                            # 夜盤是已完成的特定 T0 節次；本次有有效來源的新行情應更新舊值。
                            # 只有本次缺值／遞補時才沿用前版，避免永久凍結舊報價。
                            overwritten += 1
                        elif (not prefer_new and protect and _old_may_freeze
                                and j not in _no_freeze_cells
                                and old[j] not in (MISSING, "") and new_cells[j] not in (MISSING, "")
                                and new_cells[j] != old[j]
                                and not (j == len(new_cells) - 1 and any(
                                    new_cells[k] not in (MISSING, "")
                                    and old[k] in (MISSING, "")
                                    for k in range(1, len(new_cells) - 1)))
                                and not (j == len(new_cells) - 1
                                         and _old_src_stale and _new_src_ok)):
                            new_cells[j] = old[j]
                            if _night_quote_row:
                                _carried_forward = True
                            kept += 1
                            _section = "／".join(x for x in hkey if x)
                            _row_label = f"{_section}／{_label}" if _section else _label
                            if _row_label not in kept_rows:
                                kept_rows.append(_row_label)
                            _touched = True
                        elif (not prefer_new and not protect
                                and old[j] not in (MISSING, "") and new_cells[j] not in (MISSING, "")
                                and new_cells[j] != old[j]):
                            overwritten += 1  # 取新值（new_cells 原樣保留），僅計數供註記
                    if _carried_forward and old_last not in (MISSING, ""):
                        # 缺值沿用舊值時，來源不可偽裝成這次成功抓取的來源；
                        # 舊來源若是過期 unavailable 理由，不把理由嵌回標籤。
                        if _old_src_stale:
                            new_cells[-1] = "沿用前版（前版來源標籤與值不一致，未沿用標籤）"
                        else:
                            new_cells[-1] = (old_last if old_last.startswith("沿用前版")
                                             else f"沿用前版（原來源：{old_last}）")
                    elif (_touched and old_last not in (MISSING, "")
                            and new_cells[-1] != old_last
                            and not (_old_src_stale and _new_src_ok)
                            and not any(new_cells[k] not in (MISSING, "")
                                        and old[k] in (MISSING, "")
                                        for k in range(1, len(new_cells) - 1))):
                        new_cells[-1] = old_last  # 同 T0 凍結值的來源格隨值沿用
                    if new_cells != cells:
                        out_lines.append("| " + " | ".join(new_cells) + " |")
                        continue
        out_lines.append(ln)
    merged = "\n".join(out_lines)
    # 非表格資料行保護：bullet 資料行（如台指期總 OI 前日變化）與區段
    # 資料來源標頭不在表格合併範圍，本次降級時會把已發布值覆寫成
    # unavailable（2026-12-21 重跑）。同標籤舊行有值時沿用並標示。
    if protect:
        _old_bullets = {}
        for _ln in old_text.split("\n"):
            _m = _re.match(r"^- ([^：]+)：(.+)$", _ln.strip())
            if (_m and "unavailable" not in _m.group(2)
                    and not any(label in _m.group(2)
                                for label in _INVALID_CELL_LABELS)):
                _old_bullets.setdefault(_m.group(1).strip(), _ln.strip())
        _lines = merged.split("\n")
        for _i, _ln in enumerate(_lines):
            _m = _re.match(r"^- ([^：]+)：unavailable（來源：unavailable）$", _ln.strip())
            if _m and _m.group(1).strip() in _old_bullets:
                _old_line = _old_bullets[_m.group(1).strip()]
                _src_m = _re.search(r"（來源：(.+)）$", _old_line)
                if _src_m and _is_unavailable_reason_source(_src_m.group(1)):
                    _lines[_i] = _re.sub(
                        r"（來源：.+）$",
                        "（來源：沿用前版（前版來源標籤與值不一致，未沿用標籤））",
                        _old_line)
                else:
                    _lines[_i] = _re.sub(r"（來源：(.+)）$",
                                         r"（來源：沿用前版（原來源：\1））", _old_line)
                filled += 1
            elif _ln.startswith("**資料來源：**") and "`unavailable`" in _ln:
                for _oln in old_text.split("\n"):
                    if (_oln.startswith("**資料來源：**")
                            and "`unavailable`" not in _oln
                            and not any(label in _oln
                                        for label in _INVALID_CELL_LABELS)
                            and _oln.split("`")[0] == _ln.split("`")[0]):
                        _lines[_i] = _oln
                        break
        merged = "\n".join(_lines)
    merged = _carry_top10_date_labels(merged, old_text, t0, prev_trading_day)
    if filled:
        merged = merged.replace(
            "\n- 未取得欄位 (",
            f"\n- 註記：同 T0 保護：{filled} 格沿用前版有值（本次抓取缺失不覆寫）\n- 未取得欄位 (",
            1)
    if kept:
        _kept_detail = "；涉及資料列：" + "、".join(kept_rows) if kept_rows else ""
        merged = merged.replace(
            "\n- 未取得欄位 (",
            f"\n- 註記：同 T0 穩定：{kept} 格新舊皆有值，沿用前版（不再靜默覆寫）{_kept_detail}\n- 未取得欄位 (",
            1)
    if overwritten:
        merged = merged.replace(
            "\n- 未取得欄位 (",
            f"\n- 註記：同 T0 覆蓋：{overwritten} 格以本次新抓取覆蓋（該 T0 尚無報告，無凍結對象）\n- 未取得欄位 (",
            1)
    if blocked_cells:
        _blocked_detail = "；涉及資料列：" + "、".join(blocked_rows) if blocked_rows else ""
        merged = merged.replace(
            "\n- 未取得欄位 (",
            f"\n- 註記：同 T0 年齡門檻：{blocked_cells} 格因資料日期過期未沿用（維持 unavailable）{_blocked_detail}\n- 未取得欄位 (",
            1)
        print(f"[INFO] 同 T0 年齡門檻：擋下 {blocked_cells} 格過期沿用（維持 unavailable）"
              f"{_blocked_detail}")
    return merged, filled

def _asia_stale_note(mk: dict, t0: str) -> str | None:
    """Report Asian-index batch staleness explicitly; retain prior-report comparison as a secondary hint.

    Stale rows keep the exact "亞洲主要指數資料日期落後 T0" sentence: merge_same_t0
    relies on it to stop a stale row being refilled from a previous report.
    There is no lagged retention any more (2026-12-11 rule: missing data is
    preferable to carrying an outdated quote), so no lagged sentence is produced.
    """
    try:
        rows = mk.get("亞洲主要指數") or []
        stale = [(name, q.get("date")) for name, q in rows if q.get("stale")]
        parts = []
        if stale:
            dates = "、".join(f"{name} {date or MISSING}" for name, date in stale)
            parts.append(f"亞洲主要指數資料日期落後 T0 {t0}，已將舊行情排除並標示 unavailable；"
                         f"原始資料日期：{dates}")
        if parts:
            return "；".join(parts)
        cur = [(q.get("symbol"), _f2(q.get("price")), _f2(q.get("change")))
               for _, q in rows if q.get("price") is not None]
        if not cur:
            return None
        files = sorted(OUT_DIR.glob("DATA_REPORT_*.md"))
        prev = [p for p in files if p.stem.replace("DATA_REPORT_", "") < t0.replace("-", "")]
        if not prev:
            return None
        import re as _re4
        txt = prev[-1].read_text(encoding="utf-8")
        m = _re4.search(r"### 2\. 亞洲主要指數([\s\S]*?)(?=^### |\Z)", txt, _re4.M)
        if not m:
            return None
        seg = m.group(1)
        if all(pr in seg and ch in seg for _, pr, ch in cur):
            return (f"亞洲指數與前份 DATA ({prev[-1].name}) 完全相同，"
                    "疑似 Yahoo 未更新，僅參考不解讀方向")
        return None
    except Exception:
        return None

def _adr_stale_note(mk: dict) -> str | None:
    """Describe ADR quotes rejected by the NYSE-session freshness guard."""
    rows = mk.get("台灣相關ADR") or []
    stale = [(name, q.get("symbol"), q.get("date"), q.get("stale_reason"))
             for name, q in rows if q.get("stale")]
    if not stale:
        return None
    symbols = [symbol for _, symbol, _, _ in stale if symbol]
    details = "；".join(
        f"{name}（{symbol}，資料日期 {date or MISSING}；{reason or '新鮮度驗證失敗'}）"
        for name, symbol, date, reason in stale
    )
    marker = "\n".join(f"<!-- ADR_STALE_SYMBOLS:{symbol} -->" for symbol in symbols)
    return (f"台灣相關 ADR 新鮮度異常，已排除舊行情：{details}\n{marker}")


def _quote_stale_note(mk: dict) -> str | None:
    """Describe non-Asia/ADR quotes rejected by the freshness gates.

    The QUOTE_STALE_SYMBOLS markers let merge_same_t0 keep those rows
    unavailable instead of refilling the published stale values.
    """
    stale = []
    for group in ("美股指數", "美股指數期貨", "主要匯率", "原油黃金Bitcoin"):
        for name, q in mk.get(group) or []:
            if q.get("stale"):
                stale.append((group, name, q.get("symbol"), q.get("date"),
                              q.get("stale_reason")))
    if not stale:
        return None
    symbols = [symbol for _, _, symbol, _, _ in stale if symbol]
    details = "；".join(
        f"{group} {name}（{symbol}，資料日期 {date or MISSING}；{reason or '新鮮度驗證失敗'}）"
        for group, name, symbol, date, reason in stale
    )
    marker = "\n".join(f"<!-- QUOTE_STALE_SYMBOLS:{symbol} -->" for symbol in symbols)
    return (f"重要市場新鮮度異常，已排除舊行情：{details}\n{marker}")


def _top10_all_baseline_line(label: str, data: dict,
                             expect_date: str) -> str | None:
    """Machine-readable all-contract Top10 baseline archived daily.

    TAIFEX publishes large-trader rows only for weekly total / near
    month / all-contract total (probed 2026-12-17); the next contract's
    own Top10 does not exist before rollover, so a same-contract
    baseline cannot be archived. Instead every report archives the
    all-contract total (999912); on rollover day the change falls back
    to the all-contract change, labelled as a different definition
    (user decision 2026-12-17: both definitions coexist, near-month
    primary)."""
    if not data or str(data.get("date") or "") != expect_date:
        return None
    buy, sell, net = data.get("buy"), data.get("sell"), data.get("net")
    if buy is None or sell is None or net is None or buy - sell != net:
        return None
    return (f"- {label}所有契約前十大基準：資料日期 {expect_date}；"
            f"多方 OI {_fi(buy)}；空方 OI {_fi(sell)}；"
            f"淨 OI {_f2s(net)}")


def _prev_report_all_top10(prev: str, label: str) -> dict | None:
    """前日報告存檔的所有契約合計基準 (嚴格日期/恆等驗證)。"""
    import re as _re

    path = OUT_DIR / f"DATA_REPORT_{prev.replace('-', '')}.md"
    try:
        txt = path.read_text(encoding="utf-8")
    except OSError:
        return None
    m = _re.search(
        r"- " + _re.escape(label) + r"所有契約前十大基準：資料日期\s*"
        + _re.escape(prev)
        + r"；多方 OI\s*([+-]?[\d,]+)；空方 OI\s*([+-]?[\d,]+)；淨 OI\s*([+-]?[\d,]+)",
        txt)
    if not m:
        return None
    b, s_, n = (float(m.group(i).replace(",", "")) for i in (1, 2, 3))
    if b - s_ != n:
        return None
    return {"buy": b, "sell": s_, "net": n,
            "source": f"前日報告所有契約基準 {path.name}（{prev} 官方值）"}


def _all_contract_substitute_change(t0: str, cur_all: dict | None,
                                    dataset: str = "top10fut",
                                    callput: str | None = None) -> dict | None:
    """換月首日替代變化：所有契約合計淨 OI 變化 (定義不同，明確標示)。

    基準優先序：前日報告存檔的所有契約基準；缺檔時官網大額交易人
    CSV 回補 (僅此路徑，兩檔並行、35s 封頂)。當日合計缺失時 CSV
    同批補當日值。任一環節驗證不符回 None，維持 unavailable。
    替代值僅供報告/儀表板顯示，不進法人序列近月統計。"""
    prev = taifex._previous_trading_day_iso(t0)
    if not prev:
        return None
    label = "" if dataset == "top10fut" else (callput or "")
    key = "futures" if dataset == "top10fut" else (
        "call" if callput == "買權" else "put")
    cur_net = (cur_all or {}).get("net") if (cur_all or {}).get("date") == t0 else None
    base = _prev_report_all_top10(prev, label)
    if base is None or cur_net is None:
        csv_all = taifex_official.large_trader_csv_all(prev, t0)
        series = csv_all.get(key) or {}
        if base is None and prev in series:
            base = {**series[prev],
                    "source": f"期交所大額交易人CSV基準（{prev} 所有契約合計）"}
        if cur_net is None and t0 in series:
            cur_net = series[t0]["net"]
    if base is None or cur_net is None:
        return None
    return {"chg": float(cur_net) - base["net"],
            "status": "available_all_contract_substitute",
            "prev_date": prev, "cur_date": t0, "snap_date": None,
            "prev_month": "所有契約", "current_month": "所有契約",
            "source_label": ("換月日以所有契約合計變化替代（定義不同）；"
                             + base["source"])}


def _prev_report_top10_change(month: str, t0: str, cur_net, cur_date: str | None,
                              dataset: str = "top10fut",
                              callput: str | None = None) -> dict | None:
    """前十大淨變化備援基準：前一交易日已發布 DATA_REPORT 的官方 Top10 值。

    Worker KV 快照缺 top10fut/top10opt 時（例：2026-12-14 18:00 收集時
    TAIFEX OpenAPI 逾時、bundle partial，且 catch-up 只補 chain/walls），
    變化基準改讀前一交易日報告同一章節已發布的官方值。嚴格驗證：
    報告檔名日期＝前一交易日、章節資料日期＝前一交易日、契約月份與
    當前相同（不跨月相減）、多方－空方＝淨值、當前值日期＝T0。
    任一不符回 None，維持 unavailable，不推估、不沿用更舊日期。
    """
    import re as _re

    if cur_net is None or not month or cur_date != t0:
        return None
    prev = taifex._previous_trading_day_iso(t0)
    if not prev:
        return None
    path = OUT_DIR / f"DATA_REPORT_{prev.replace('-', '')}.md"
    try:
        txt = path.read_text(encoding="utf-8")
    except OSError:
        return None

    def _section(start_pat: str, end_pat: str) -> str | None:
        m = _re.search(start_pat + r"([\s\S]*?)(?=" + end_pat + r"|\Z)", txt, _re.M)
        return m.group(1) if m else None

    def _row(seg: str, label: str):
        m = _re.search(r"\|\s*" + _re.escape(label) +
                       r"\s*\|\s*([+-]?[\d,]+)\s*\|", seg)
        if not m:
            return None
        try:
            return float(m.group(1).replace(",", ""))
        except ValueError:
            return None

    if dataset == "top10fut":
        seg = _section(r"### 4．前十大交易人多空未平倉部位", r"^### 5．")
        if seg is None:
            return None
        if not _re.search(r"資料日期：" + _re.escape(prev) +
                          r"\b.*契約月份\s*" + _re.escape(str(month)) + r"\b", seg):
            return None
        buy = _row(seg, "前十大交易人多方 OI")
        sell = _row(seg, "前十大交易人空方 OI")
        net = _row(seg, "前十大交易人多空淨 OI")
    elif dataset == "top10opt" and callput in ("買權", "賣權"):
        seg = _section(r"### 17．選擇權前十大", r"^#### 大戶流向")
        if seg is None:
            return None
        if not _re.search(r"資料日期：買權\s*" + _re.escape(prev) +
                          r"／賣權\s*" + _re.escape(prev) +
                          r"\b.*契約月份\s*" + _re.escape(str(month)) + r"\b", seg):
            return None
        buy = _row(seg, f"{callput}多方 OI")
        sell = _row(seg, f"{callput}空方 OI")
        net = _row(seg, f"{callput}多空淨 OI")
    else:
        return None

    if buy is None or sell is None or net is None or buy - sell != net:
        return None
    try:
        current_net = float(cur_net)
    except (TypeError, ValueError):
        return None
    return {"chg": current_net - net, "status": "available",
            "prev_date": prev, "cur_date": t0, "snap_date": None,
            "prev_month": str(month), "current_month": str(month),
            "source_label": f"前日報告基準 {path.name}（{prev} 官方值）"}


def _top10_change_with_fallback(month: str, t0: str, cur_net,
                                cur_date: str | None = None,
                                dataset: str = "top10fut",
                                callput: str | None = None,
                                cur_all: dict | None = None) -> dict | None:
    """快照基準優先；快照缺該 dataset 時退前日報告官方值基準。

    換月首日 (rollover_baseline_reset，或前日報告月份不同) 近月變化
    無同合約基準，改以所有契約合計變化替代並標明定義不同 (使用者
    2026-12-17 決策：兩者並存、近月為主)。替代失敗才維持誠實
    rollover reset，不跨月相減近月值。"""
    result = taifex.snap_top10_change(month, t0, cur_net, cur_date=cur_date,
                                      dataset=dataset, callput=callput)
    if result is not None and result.get("status") != "rollover_baseline_reset":
        return result
    prev_result = _prev_report_top10_change(month, t0, cur_net, cur_date,
                                            dataset=dataset, callput=callput)
    if prev_result is not None:
        return prev_result
    is_rollover = bool(result and result.get("status") == "rollover_baseline_reset")
    if not is_rollover:
        is_rollover = _prev_report_top10_month_differs(month, t0, dataset, callput)
    if is_rollover:
        substitute = _all_contract_substitute_change(
            t0, cur_all, dataset=dataset, callput=callput)
        if substitute is not None:
            return substitute
    return result


def _prev_report_top10_month_differs(month: str, t0: str, dataset: str,
                                     callput: str | None) -> bool:
    """前日報告 Top10 章節契約月份與當前不同 -> 換月日。"""
    import re as _re

    if not month:
        return False
    prev = taifex._previous_trading_day_iso(t0)
    if not prev:
        return False
    path = OUT_DIR / f"DATA_REPORT_{prev.replace('-', '')}.md"
    try:
        txt = path.read_text(encoding="utf-8")
    except OSError:
        return False
    if dataset == "top10fut":
        m = _re.search(r"### 4．前十大交易人多空未平倉部位[\s\S]*?"
                       r"資料日期：" + _re.escape(prev) +
                       r"\b.*契約月份\s*(\d{6})\b", txt)
    else:
        m = _re.search(r"### 17．選擇權前十大[\s\S]*?"
                       r"資料日期：買權\s*" + _re.escape(prev) +
                       r"／賣權\s*" + _re.escape(prev) +
                       r"\b.*契約月份\s*(\d{6})\b", txt)
    return bool(m and m.group(1) != str(month))


def last_weekday(d: date) -> date:
    """相容舊介面：T0 取今天之前的最近平日。新邏輯請用 src.t0.resolve。"""
    from datetime import timedelta
    d -= timedelta(days=1)
    while d.weekday() >= 5:
        d -= timedelta(days=1)
    return d

def build(report_date: str, t0: str, session: str = "全日", slot: str = "") -> str:
    if not _budget.active():
        _budget.start()  # direct build() callers; main() starts earlier
    now = datetime.now(TAIPEI).strftime("%Y-%m-%d %H:%M:%S")
    # #247 scheduling root fix: core market quotes (Asia/US/yields/
    # ADR/crypto) fetch FIRST inside a reserved budget slice that
    # spot/TAIFEX optional paths cannot consume; the slice also caps
    # quotes so a Yahoo hang cannot starve the rest. Previously spot
    # (tier 0) ran first and exhausted the deadline, quotes degraded
    # with remaining=0, validation failed, shell retried everything.
    # V9 #862: news is user-visible content but was tier-2 and fetched
    # late (after spot/market render), so the 60s tier reserve degraded
    # it to empty and the dashboard audit failed. Fetch it FIRST, in
    # parallel, inside its own reserved slice other segments cannot
    # consume; join at the news section.
    _budget.reserve_domain(_budget.NEWS_DOMAIN, _budget.NEWS_SLICE_S)
    from concurrent.futures import ThreadPoolExecutor as _NewsPool
    _news_pool = _NewsPool(max_workers=1)
    _news_future = _news_pool.submit(_timed_call, "news.get", news.get)
    _budget.reserve_domain(_budget.MARKET_QUOTES_DOMAIN,
                           _budget.MARKET_QUOTES_SLICE_S)
    try:
        mk = _timed_call("us_market.get_all", us_market.get_all, expected_date=t0)
        y = _timed_call("treasury.get_yields", treasury.get_yields)
    finally:
        _budget.release_domain(_budget.MARKET_QUOTES_DOMAIN)
    s = _timed_call("spot.build", spot.build, t0)
    tx, lb, ob = s["taiex"], s["listed_breadth"], s["otc_breadth"]
    inst, mg, sb, to = s["inst"], s["margin"], s["sbl"], s["turnover"]
    _src = s["sources"]
    SRC_TX = _src.get("taiex", "twse-proxy")
    SRC_OHLC = _src.get("taiex_ohlc", "FinMind")
    SRC_LB = _src.get("listed_breadth", "twse-proxy")
    SRC_LTO = _src.get("listed_turnover", "twse-proxy")
    SRC_OTC = _src.get("otc", "TPEX")
    SRC_INST = _src.get("institutional", "TWSE BFI82U")
    SRC_MG = _src.get("margin", "HiStock")
    SRC_MR = _src.get("margin_ratio", "Blave（同 T0）→ 人工輸入（同 T0）→ unavailable")
    SRC_SBL_BAL = _src.get("sbl_bal", "端點未提供")
    SRC_SBL_SALE_BAL = _src.get("sbl_sale_bal", "端點未提供")
    SRC_SBL_SALE_CHG = _src.get("sbl_sale_chg", "端點未提供")
    SRC_SBL_LISTED = _src.get("sbl_sale_bal_listed", "unavailable")
    SRC_SBL_OTC = _src.get("sbl_sale_bal_otc", "unavailable")

    L: list[str] = []
    A = L.append
    A(f"# DATA_REPORT_{t0.replace('-', '')}")
    A("")
    A(f"- 報告日期：`{report_date}`")
    A(f"- T0 交易日期：`{t0}`")
    A(f"- 首次資料產出時間：`{now}`")
    # 同 T0 重跑時「首次資料產出時間」保留首次發布時間；此欄記錄本次重新建構開始時間。
    A(f"- 本次更新開始時間：`{now}`")
    A("- 時區：`Asia/Taipei`")
    A(f"- 產出盤別：`{session}`")
    A(f"- 產出者：`{'actions' if os.getenv('GITHUB_ACTIONS') == 'true' else 'local'}`")
    A(f"- 排定班別：`{slot or 'manual'}`")
    A("")
    A("---")
    A("")
    A("## 一、現貨")
    A("")
    A("### 1. 台股大盤行情")
    A("")
    A("**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE OpenAPI MI_INDEX`)")
    A("")
    A(_tbl([("加權指數", _f2(tx["close"]), "點", _source_if_available(tx["close"], SRC_TX)),
            ("開盤", _f2(tx["open"]), "點", _source_if_available(tx["open"], SRC_OHLC)),
            ("最高", _f2(tx["high"]), "點", _source_if_available(tx["high"], SRC_OHLC)),
            ("最低", _f2(tx["low"]), "點", _source_if_available(tx["low"], SRC_OHLC)),
            ("收盤", _f2(tx["close"]), "點", _source_if_available(tx["close"], SRC_TX)),
            ("漲跌點數", _f2(tx["change"]), "點", _source_if_available(tx["change"], SRC_TX)),
            ("漲跌幅", _pct(tx["pct"]), "%", _source_if_available(tx["pct"], SRC_TX)),
            ("成交金額", _f1u(to["listed"]), "億元", _source_if_available(to["listed"], SRC_LTO))],
           ("項目", "數值", "單位", "資料來源")))
    A("")
    A("### 2. 市場漲跌家數")
    A("")
    A("#### 2.1 上市公司")
    A("")
    A("**資料來源：** `Cloudflare Worker：twse-proxy` (備援 `TWSE MI_INDEX type=MS`；最後備援 `TWSE OpenAPI twtazu_od`)")
    A("")
    A(_tbl([("上漲家數", _fi(lb["up"]), _source_if_available(lb["up"], SRC_LB)),
            ("下跌家數", _fi(lb["down"]), _source_if_available(lb["down"], SRC_LB)),
            ("平盤家數", _fi(lb["flat"]), _source_if_available(lb["flat"], SRC_LB)),
            ("漲停家數", _fi(lb["limit_up"]), _source_if_available(lb["limit_up"], SRC_LB)),
            ("跌停家數", _fi(lb["limit_down"]), _source_if_available(lb["limit_down"], SRC_LB))],
           ("項目", "家數", "資料來源")))
    A("")
    A("#### 2.2 上櫃公司")
    A("")
    A(f"**資料來源：** `{SRC_OTC}`")
    A("")
    A(_tbl([("上漲家數", _fi(ob["up"]), _source_if_available(ob["up"], SRC_OTC)),
            ("下跌家數", _fi(ob["down"]), _source_if_available(ob["down"], SRC_OTC)),
            ("平盤家數", _fi(ob["flat"]), _source_if_available(ob["flat"], SRC_OTC)),
            ("漲停家數", _fi(ob["limit_up"]), _source_if_available(ob["limit_up"], SRC_OTC)),
            ("跌停家數", _fi(ob["limit_down"]), _source_if_available(ob["limit_down"], SRC_OTC))],
           ("項目", "家數", "資料來源")))
    A("")
    A("### 3. 三大法人現貨買賣超")
    A("")
    A(f"**資料來源：** `{_source_if_available(inst['foreign'], SRC_INST)}`")
    A("")
    A(_tbl([("外資", _f1s(inst["foreign"]), "億元", _source_if_available(inst["foreign"], SRC_INST)),
            ("投信", _f1s(inst["trust"]), "億元", _source_if_available(inst["trust"], SRC_INST)),
            ("自營商", _f1s(inst["dealer"]), "億元", _source_if_available(inst["dealer"], SRC_INST)),
            ("三大法人合計", _f1s(inst["total"]), "億元", _source_if_available(inst["total"], SRC_INST))],
           ("法人別", "買賣超金額", "單位", "資料來源")))
    A("")
    A("### 4. 融資融券")
    A("")
    _mg_src_note = SRC_MG if any(mg[k] is not None for k in ("fin_yi", "fin_chg_yi", "s_bal", "s_chg")) else MISSING
    A(f"**資料來源：** 上市+上櫃 `{_mg_src_note}` (金額口徑)；維持率 `{_source_if_available(mg['ratio'], SRC_MR)}`；官方無每日維持率序列")
    A("")
    A(_tbl([("融資餘額", _f1u(mg["fin_yi"]), "億元", _source_if_available(mg["fin_yi"], SRC_MG)),
            ("融資增減", _f1s(mg["fin_chg_yi"]), "億元", _source_if_available(mg["fin_chg_yi"], SRC_MG)),
            ("融券餘額", _fi(mg["s_bal"]), "張", _source_if_available(mg["s_bal"], SRC_MG)),
            ("融券增減", _fi(mg["s_chg"]), "張", _source_if_available(mg["s_chg"], SRC_MG)),
            ("融資維持率", _f2(mg["ratio"]), "%", _source_if_available(mg["ratio"], SRC_MR))],
           ("項目", "數值", "單位", "資料來源")))
    A("")
    A("### 5. 借券資料")
    A("")
    A(_sbl_source_header(SRC_SBL_LISTED, SRC_SBL_OTC))
    A("")
    A(_tbl([("整體市場借券餘額", _f3(sb["bal"]), "張", _source_if_available(sb["bal"], SRC_SBL_BAL))],
           ("項目", "數值", "單位", "資料來源")))
    A("")
    A(_sbl_market_table(sb))
    A("")
    A(f"- 上市來源：{_src.get('sbl_sale_bal_listed', 'unavailable')}；增減來源：{_src.get('sbl_sale_chg_listed', 'unavailable')}")
    A(f"- 上櫃來源：{_src.get('sbl_sale_bal_otc', 'unavailable')}；增減來源：{_src.get('sbl_sale_chg_otc', 'unavailable')}")
    A(_sbl_status_line("借券賣出餘額", (sb.get("status") or {}).get("sale_bal")))
    A(_sbl_status_line("借券賣出增減", (sb.get("status") or {}).get("sale_chg")))
    A(_sbl_publication_line(_sbl_publication_label(SRC_SBL_LISTED, "TWSE TWT93U", "上市"), (sb.get("publication") or {}).get("twse_twt93u")))
    A(_sbl_publication_line(_sbl_publication_label(SRC_SBL_OTC, "TPEx S47", "上櫃"), (sb.get("publication") or {}).get("tpex_s47")))
    A("")
    A("### 6. 市場成交結構")
    A("")
    A(f"**資料來源：** 上市 `{_source_if_available(to['listed'], SRC_LTO)}`、上櫃 `{_source_if_available(to['otc'], SRC_OTC)}`")
    A("")
    A(_tbl([("上市成交金額", _f1u(to["listed"]), "億元", _source_if_available(to["listed"], SRC_LTO)),
            ("上櫃成交金額", _f1u(to["otc"]), "億元", _source_if_available(to["otc"], SRC_OTC)),
            ("上市櫃成交金額合計", _f1u(to["total"]), "億元",
             _source_if_available(to["total"], _combine_source_labels(SRC_LTO, SRC_OTC)))],
           ("項目", "成交金額", "單位", "資料來源")))
    A("")
    A("## 二、重要市場")
    A("")
    _mq_partial, _mq_unavail = _market_coverage(mk)
    _ty_partial, _ty_unavail = _treasury_coverage(y)
    _mq_missing = _mq_unavail + _ty_unavail
    if _mq_missing:
        A(f"- ⚠️ 重要市場核心行情缺值 {len(_mq_missing)} 欄："
          f"{'、'.join(_mq_missing)}（上游未取得，誠實 unavailable，不推估；"
          "其餘章節照常發布）")
        A("")
    _asia_note = _asia_stale_note(mk, t0)
    _adr_note = _adr_stale_note(mk)
    _quote_note = _quote_stale_note(mk)
    titles = {"美股指數": ("美股指數", "收盤／最新值"), "亞洲主要指數": ("亞洲主要指數", "收盤／最新值"),
              "美股指數期貨": ("美股指數期貨", "最新值"), "主要匯率": ("主要匯率", "最新值"),
              "台灣相關ADR": ("台灣相關ADR", "收盤／最新值"), "原油黃金Bitcoin": ("原油黃金Bitcoin", "收盤／最新值")}
    order = ["美股指數", "亞洲主要指數", "美股指數期貨"]
    num = 0
    for group in order:
        num += 1
        title, col = titles[group]
        rows = mk[group]
        A(f"### {num}. {title}")
        A("")
        A("**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)")
        A("")
        A(_market_quote_table(rows, col))
        A("")
    num += 1
    A(f"### {num}. 美國國債殖利率")
    A("")
    A("**資料來源：** `U.S. Treasury Fiscal Data API` (失敗時備援 Treasury yield.xml 與 `Yahoo Finance`)")
    A("")
    A(_treasury_yield_table(y))
    A("")
    for group in ["主要匯率", "台灣相關ADR", "原油黃金Bitcoin"]:
        num += 1
        title, col = titles[group]
        rows = mk[group]
        A(f"### {num}. {title}")
        A("")
        A("**資料來源：** `Yahoo Finance Chart API` (API 優先；失敗標 unavailable，不推估)")
        if group == "主要匯率":
            A("- FX 交易日依 New York 時間 17:00 週末切分（週日 17:00 開始、週五 17:00 結束）；不直接採 Yahoo vendor timezone 作為交易日。")
        A("")
        A(_market_quote_table(rows, col))
        A("")
    num += 1
    A(f"### {num}. 重大經濟數據、央行事件與重大市場新聞")
    A("")
    A("**資料來源：** 台股 `tw.stock.yahoo.com` (含內文摘要)；國際 `Fed 公告 RSS`＋`CNBC`＋`MarketWatch` (標題、來源、時間與連結)")
    A("")
    try:
        _nw = _news_future.result()
    except Exception as _news_exc:  # noqa: BLE001 - honest empty, labelled
        _nw = {"items": [], "note": f"unavailable ({_news_exc})", "ok": False}
    finally:
        _news_pool.shutdown(wait=False)
        _budget.release_domain(_budget.NEWS_DOMAIN)
    if not _nw["items"]:
        # Distinguish budget degradation from genuinely no upstream
        # news: builder/audit treat only the latter as honest-empty.
        _news_degraded = any(d.startswith("news")
                             for d in _budget.degraded())
        _nw = {**_nw, "status": "degraded" if _news_degraded else "upstream_none"}
        A(f"- 新聞狀態：{'unavailable（reason=budget，預算降級）' if _news_degraded else '上游無符合條件新聞（非預算降級）'}")
        A("")
    if _nw["items"]:
        for _i, it in enumerate(_nw["items"], 1):
            A(f"- 事件{_i}：{it['title']}")
            A(f"  - 來源：{it['source']}；發布時間：{it['pub']}；台北時間：{it['taipei']}")
            A(f"  - 摘要：{it.get('summary', MISSING)}")
            A(f"  - 原文連結：{it['link']}")
    else:
        A(_tbl([(MISSING, MISSING, MISSING, MISSING, MISSING, MISSING)],
               ("事件／新聞", "來源", "發布時間", "台北時間", "摘要", "原文連結")))
    A("")
    _news_note = _nw["note"]
    A("")
    A("## 三、期貨")
    A("")
    A("**資料來源：**")
    A("1. Cloudflare Workers：TAIFEX Proxy — https://taifex.grichtoyang.workers.dev/")
    A("2. TAIFEX Open API — https://openapi.taifex.com.tw/")
    A("")
    fx = _timed_call("taifex.build", taifex.build, t0, taiex_close=tx["close"], session=session)
    d, n = fx["day"], fx["night"]
    SRC_FX = "TAIFEX Proxy"
    SRC_FX_OFF = "TAIFEX OpenAPI"
    _sg = fx.get("snapchg") or {}
    _sdate = _sg.get("date")
    # SRC_SNAP 只在值存在時使用（各引用處皆有值守衛）；無快照日期時
    # 不得標「端點未提供」，否則有值列掛 unavailable 理由（標籤不一致）。
    SRC_SNAP = (f"TAIFEX Proxy snapshots ({_sdate})" if _sdate
                else "TAIFEX Proxy snapshots（快照日期未提供）")
    _ch = (_sg.get("chain") or {})
    SRC_CHAIN_SNAP = _snapshot_chain_source_label(_ch, _sdate, t0)
    A(f"近月契約月份：{d['month'] or MISSING} (日盤成交量最大者)；交易日期：{t0}")
    A("")
    A("### 1．台指期近月日盤行情")
    A("")
    A(_tbl([("開盤價", _fi(d["open"]), "點", SRC_FX if d["open"] is not None else MISSING),
            ("最高價", _fi(d["high"]), "點", SRC_FX if d["high"] is not None else MISSING),
            ("最低價", _fi(d["low"]), "點", SRC_FX if d["low"] is not None else MISSING),
            ("收盤價", _fi(d["close"]), "點", SRC_FX if d["close"] is not None else MISSING),
            ("漲跌點數", _f2s(d["change"]), "點", SRC_FX if d["change"] is not None else MISSING),
            ("漲跌幅", _pct(d["pct"]), "%", SRC_FX if d["pct"] is not None else MISSING),
            # 日盤行情只取 regular_volume；total 含前夜盤，會與 §三.7.1 日盤成交量矛盾（2026-10-22 修正）
            ("成交量", _fi(d.get("vol_day")), "口",
             SRC_FX if d.get("vol_day") is not None else MISSING),
            ("日盤高點及低點", f"{_fi(d['high'])} / {_fi(d['low'])}", "點",
             SRC_FX if d["high"] is not None and d["low"] is not None else MISSING)],
           ("項目", "數值", "單位", "資料來源")))
    A("")
    A("### 2．台指期近月夜盤行情")
    A("")
    _nvia = "TAIFEX Proxy" if n.get("via") == "proxy" else SRC_FX_OFF
    _nmiss = MISSING
    A(_tbl([("開盤價", _fi(n["open"]), "點", _nvia if n["open"] is not None else _nmiss),
            ("最高價", _fi(n["high"]), "點", _nvia if n["high"] is not None else _nmiss),
            ("最低價", _fi(n["low"]), "點", _nvia if n["low"] is not None else _nmiss),
            ("收盤價", _fi(n["close"]), "點", _nvia if n["close"] is not None else _nmiss),
            ("漲跌點數", _f2s(n["change"]), "點", _nvia if n["change"] is not None else _nmiss),
            ("漲跌幅", _pct(n["pct"]), "%", _nvia if n["pct"] is not None else _nmiss),
            ("成交量", _fi(n["vol"]), "口", _source_if_available(n["vol"], SRC_FX)),
            ("夜盤高點及低點", f"{_fi(n['high'])} / {_fi(n['low'])}", "點",
             _source_if_available(_diff2(n["high"], n["low"]), _nvia)),
            ],
           ("項目", "數值", "單位", "資料來源")))
    A("")
    A("### 3．法人台指期多空未平倉部位")
    A("")
    _oi = fx["fut_oi"]
    A(_tbl([("外資多方 OI", _fi(_oi["foreign"]["long"]), SRC_FX if _oi["foreign"]["long"] is not None else MISSING),
            ("外資空方 OI", _fi(_oi["foreign"]["short"]), SRC_FX if _oi["foreign"]["short"] is not None else MISSING),
            ("外資多空淨 OI", _f2s(_oi["foreign"]["net"]), SRC_FX if _oi["foreign"]["net"] is not None else MISSING),
            ("投信多方 OI", _fi(_oi["investment_trust"]["long"]), SRC_FX if _oi["investment_trust"]["long"] is not None else MISSING),
            ("投信空方 OI", _fi(_oi["investment_trust"]["short"]), SRC_FX if _oi["investment_trust"]["short"] is not None else MISSING),
            ("投信多空淨 OI", _f2s(_oi["investment_trust"]["net"]), SRC_FX if _oi["investment_trust"]["net"] is not None else MISSING),
            ("自營商多方 OI", _fi(_oi["dealer"]["long"]), SRC_FX if _oi["dealer"]["long"] is not None else MISSING),
            ("自營商空方 OI", _fi(_oi["dealer"]["short"]), SRC_FX if _oi["dealer"]["short"] is not None else MISSING),
            ("自營商多空淨 OI", _f2s(_oi["dealer"]["net"]), SRC_FX if _oi["dealer"]["net"] is not None else MISSING),
            ("三大法人合計多方 OI", _fi(_oi["total"]["long"]), SRC_FX if _oi["total"]["long"] is not None else MISSING),
            ("三大法人合計空方 OI", _fi(_oi["total"]["short"]), SRC_FX if _oi["total"]["short"] is not None else MISSING),
            ("三大法人合計多空淨 OI", _f2s(_oi["total"]["net"]), SRC_FX if _oi["total"]["net"] is not None else MISSING),
            ("外資多空淨 OI 變化", _f2s(_oi["foreign"]["d_net"]), SRC_FX if _oi["foreign"]["d_net"] is not None else MISSING),
            ("投信多空淨 OI 變化", _f2s(_oi["investment_trust"]["d_net"]), SRC_FX if _oi["investment_trust"]["d_net"] is not None else MISSING),
            ("自營商多空淨 OI 變化", _f2s(_oi["dealer"]["d_net"]), SRC_FX if _oi["dealer"]["d_net"] is not None else MISSING)],
           ("項目", "口數", "資料來源")))
    A("")
    A("### 4．前十大交易人多空未平倉部位")
    A("")
    A("**資料來源：** `TAIFEX OpenAPI OpenInterestOfLargeTradersFutures`（備援 TAIFEX Proxy；欄位依實際取得來源標示）")
    A("")
    _top10_rollover_notes = []
    _t10 = _timed_call("taifex_official.top10_fut", taifex_official.top10_fut, d["month"] or "", t0)
    _t10_src = "TAIFEX Proxy" if _t10.get("via") == "proxy" else SRC_FX_OFF
    _t10_all = _timed_call("taifex_official.top10_all_fut",
                           taifex_official.top10_all_fut, t0)
    _t10chg = _top10_change_with_fallback(d["month"] or "", t0, _t10.get("net"),
                                           cur_date=_t10.get("date"),
                                           cur_all=_t10_all)
    _t10chg_lbl = (f" ({_t10chg['prev_date']}→{_t10chg['cur_date']})" if _t10chg and _t10chg.get("chg") is not None else "")
    if _t10chg and _t10chg.get("status") == "rollover_baseline_reset":
        _top10_rollover_notes.append("期貨前十大：" + _t10chg["reason"])
    elif _t10chg and _t10chg.get("status") == "available_all_contract_substitute":
        _top10_rollover_notes.append(
            "期貨前十大：換月日以所有契約合計變化替代（定義不同）")
    A(_tbl([("前十大交易人多方 OI", _fi(_t10["buy"]), _t10_src if _t10["buy"] is not None else MISSING),
            ("前十大交易人空方 OI", _fi(_t10["sell"]), _t10_src if _t10["sell"] is not None else MISSING),
            ("前十大交易人多空淨 OI", _f2s(_t10["net"]), _t10_src if _t10["net"] is not None else MISSING),
            ("多空淨 OI 變化" + _t10chg_lbl,
             _f2s(_t10chg["chg"]) if _t10chg else MISSING,
             (_t10chg.get("source_label") or SRC_SNAP) if _t10chg and _t10chg.get("chg") is not None else ("換月首日，無前日基準" if _t10chg and _t10chg.get("status") == "rollover_baseline_reset" else MISSING))],
           ("項目", "口數", "資料來源")))
    A(f"- 資料日期：{_t10['date'] or MISSING} (TypeOfTraders=0 全部交易人；契約月份 {_t10['month'] or MISSING})")
    _line = _top10_all_baseline_line("", _t10_all, t0)
    if _line:
        A(_line)
    A("")
    A("### 5．日盤、夜盤法人交易資料")
    A("")
    _tr = fx["fut_trade"]
    def _t(sess, k):
        v = _tr[(sess, k)]
        return v
    _fut_trade_rows = [
        ("外資日盤多單交易量", _fi(_t("day", "foreign")["long"]), "口", SRC_FX),
        ("外資日盤空單交易量", _fi(_t("day", "foreign")["short"]), "口", SRC_FX),
        ("外資日盤多空淨交易量", _f2s(_t("day", "foreign")["net"]), "口", SRC_FX),
        ("外資夜盤多單交易量", _fi(_t("night", "foreign")["long"]), "口", SRC_FX),
        ("外資夜盤空單交易量", _fi(_t("night", "foreign")["short"]), "口", SRC_FX),
        ("外資夜盤多空淨交易量", _f2s(_t("night", "foreign")["net"]), "口", SRC_FX),
        ("外資日盤／夜盤交易量變化", _f2s(_diff2(_t("day", "foreign")["net"], _t("night", "foreign")["net"])), "口", SRC_FX),
        ("投信日盤多空淨交易量", _f2s(_t("day", "investment_trust")["net"]), "口", SRC_FX),
        ("投信夜盤多空淨交易量", _f2s(_t("night", "investment_trust")["net"]), "口", SRC_FX),
        ("投信日盤／夜盤交易量變化", _f2s(_diff2(_t("day", "investment_trust")["net"], _t("night", "investment_trust")["net"])), "口", SRC_FX),
        ("自營商日盤多空淨交易量", _f2s(_t("day", "dealer")["net"]), "口", SRC_FX),
        ("自營商夜盤多空淨交易量", _f2s(_t("night", "dealer")["net"]), "口", SRC_FX),
        ("自營商日盤／夜盤交易量變化", _f2s(_diff2(_t("day", "dealer")["net"], _t("night", "dealer")["net"])), "口", SRC_FX),
        ("三大法人日盤多空淨交易量", _f2s(_add3(_t("day", "foreign")["net"], _t("day", "investment_trust")["net"], _t("day", "dealer")["net"])), "口", SRC_FX),
        ("三大法人夜盤多空淨交易量", _f2s(_add3(_t("night", "foreign")["net"], _t("night", "investment_trust")["net"], _t("night", "dealer")["net"])), "口", SRC_FX),
        ("法人日盤交易金額淨額", _f1s(_add3(_t("day", "foreign")["net_amt_yi"], _t("day", "investment_trust")["net_amt_yi"], _t("day", "dealer")["net_amt_yi"])), "億元", SRC_FX),
        ("法人夜盤交易金額淨額", _f1s(_add3(_t("night", "foreign")["net_amt_yi"], _t("night", "investment_trust")["net_amt_yi"], _t("night", "dealer")["net_amt_yi"])), "億元", SRC_FX),
    ]
    _fut_trade_rows = [(name, value, unit, src if value != MISSING else MISSING)
                       for name, value, unit, src in _fut_trade_rows]
    A(_tbl(_fut_trade_rows, ("項目", "數值", "單位", "資料來源")))
    A("")
    A("### 6．期貨與現貨關係")
    A("")
    _night_vs_day = _diff2(n["close"], d["close"])
    _night_compare_src = _combine_source_labels(
        _source_if_available(d["close"], SRC_FX),
        _source_if_available(n["close"], _nvia),
    )
    A(_tbl([("台指期近月價格", _fi(d["close"]), _source_if_available(d["close"], SRC_FX)),
            ("加權指數價格", _f2(tx["close"]), _source_if_available(tx["close"], SRC_TX)),
            ("台指期與加權指數價差", _f2s(fx["basis"]),
             _source_if_available(fx["basis"], _combine_source_labels(SRC_FX, SRC_TX))),
            ("價差百分比", _pct(fx["basis_pct"]),
             _source_if_available(fx["basis_pct"], _combine_source_labels(SRC_FX, SRC_TX))),
            ("日盤基差", _f2s(fx["basis"]),
             _source_if_available(fx["basis"], _combine_source_labels(SRC_FX, SRC_TX))),
            ("夜盤價格相對日盤收盤的變化", _f2s(_night_vs_day),
             _source_if_available(_night_vs_day, _night_compare_src))],
           ("項目", "數值", "資料來源")))
    A("")
    A("### 7．日盤、夜盤與籌碼變化對照")
    A("")
    A("#### 7.1 日夜盤價格與成交量對照 (變化 = 日盤 - 夜盤)")
    A("")
    A(_tbl([("收盤價", _fi(d["close"]), _fi(n["close"]), _f2s(_diff2(d["close"], n["close"])),
             _source_if_available(_diff2(d["close"], n["close"]),
                                  _combine_source_labels(SRC_FX, _nvia))),
            ("成交量", _fi(d["vol_day"]), _fi(n["vol"]), _f2s(_diff2(d["vol_day"], n["vol"])),
             _source_if_available(_diff2(d["vol_day"], n["vol"]), _combine_source_labels(SRC_FX, _nvia)))],
           ("項目", "日盤", "夜盤", "變化 (日-夜)", "資料來源")))
    A(f"- 台指期總 OI 前日變化：{_f2s(fx['oi_chg'])}（來源：{SRC_FX if fx['oi_chg'] is not None else MISSING}）")
    A("")
    A("")
    A("#### 7.2 法人籌碼日夜盤對照 (淨變化 = 日盤淨 - 夜盤淨；OI 為日盤收盤後總量，前日變化另列)")
    A("")
    _rows72 = [(("", "**日盤多單**", "**日盤空單**", "**日盤淨**", "**夜盤多單**", "**夜盤空單**",
                 "**夜盤淨**", "**淨變化 (日-夜)**", "**OI多方**", "**OI空方**", "**OI淨**",
                 "**OI前日變化**", ""))]
    for _k, _zh in (("foreign", "外資"), ("investment_trust", "投信"), ("dealer", "自營商")):
        _rows72.append((_zh, _fi(_t("day", _k)["long"]), _fi(_t("day", _k)["short"]),
                        _f2s(_t("day", _k)["net"]), _fi(_t("night", _k)["long"]),
                        _fi(_t("night", _k)["short"]), _f2s(_t("night", _k)["net"]),
                        _f2s(_diff2(_t("day", _k)["net"], _t("night", _k)["net"])),
                        _fi(_oi[_k]["long"]), _fi(_oi[_k]["short"]), _f2s(_oi[_k]["net"]),
                        _f2s(_oi[_k]["d_net"]), SRC_FX))
    _rows72.append(("三大法人合計", _fi(_add3(_t("day", "foreign")["long"], _t("day", "investment_trust")["long"], _t("day", "dealer")["long"])),
                    _fi(_add3(_t("day", "foreign")["short"], _t("day", "investment_trust")["short"], _t("day", "dealer")["short"])),
                    _f2s(_add3(_t("day", "foreign")["net"], _t("day", "investment_trust")["net"], _t("day", "dealer")["net"])),
                    _fi(_add3(_t("night", "foreign")["long"], _t("night", "investment_trust")["long"], _t("night", "dealer")["long"])),
                    _fi(_add3(_t("night", "foreign")["short"], _t("night", "investment_trust")["short"], _t("night", "dealer")["short"])),
                    _f2s(_add3(_t("night", "foreign")["net"], _t("night", "investment_trust")["net"], _t("night", "dealer")["net"])),
                    _f2s(_diff2(_add3(_t("day", "foreign")["net"], _t("day", "investment_trust")["net"], _t("day", "dealer")["net"]),
                                _add3(_t("night", "foreign")["net"], _t("night", "investment_trust")["net"], _t("night", "dealer")["net"]))),
                    _fi(_oi["total"]["long"]), _fi(_oi["total"]["short"]), _f2s(_oi["total"]["net"]),
                    _f2s(_oi["total"]["d_net"]), SRC_FX))
    for _ri in range(1, len(_rows72)):
        _row = _rows72[_ri]
        _rows72[_ri] = (*_row[:-1], SRC_FX if all(v != MISSING for v in _row[1:-1]) else MISSING)
    A(_tbl(_rows72, ("法人", "交易量", "", "", "", "", "", "", "未平倉量", "", "", "", "資料來源")))
    A("")
    A("#### 7.3 前十大交易人日夜盤對照 (OI 無日夜拆分，列收盤後總量)")
    A("")
    A(_tbl([("前十大交易人多方 OI", _fi(_t10["buy"]), _t10_src if _t10["buy"] is not None else MISSING),
            ("前十大交易人空方 OI", _fi(_t10["sell"]), _t10_src if _t10["sell"] is not None else MISSING),
            ("前十大交易人多空淨 OI", _f2s(_t10["net"]), _t10_src if _t10["net"] is not None else MISSING),
            ("前十大交易人多空淨 OI 變化" + _t10chg_lbl,
             _f2s(_t10chg["chg"]) if _t10chg else MISSING,
             (_t10chg.get("source_label") or SRC_SNAP) if _t10chg and _t10chg.get("chg") is not None else ("換月首日，無前日基準" if _t10chg and _t10chg.get("status") == "rollover_baseline_reset" else MISSING))],
           ("項目", "口數", "資料來源")))
    A("")
    A("#### 7.4 夜盤流量分類 (規則對應：夜盤漲跌（漲／跌／持平）× 外資夜盤偏多空（偏多／偏空／中性）；分類事實，機率未校準)")
    A("")
    _nv, _dv = n["vol"], d["vol_day"]
    _nratio = (_nv / (_nv + _dv)) if _nv is not None and _dv is not None and (_nv + _dv) else None
    _nchg = n["change"] if n["change"] is not None else _night_vs_day
    _nchg_src = (_nvia if n["change"] is not None else _night_compare_src) if _nchg is not None else MISSING
    _fgn = _tr[("night", "foreign")]["net"]
    _play, _cond, _feat = _night_scenario(_nchg, _fgn)
    A(_tbl([("夜盤成交量占比 (夜盤量／(夜盤量＋日盤量))",
             f"{_nratio * 100:.2f}%" if _nratio is not None else MISSING, _combine_source_labels(SRC_FX, _nvia) if _nratio is not None else MISSING),
            ("夜盤漲跌點數", _f2s(_nchg), _nchg_src),
            ("外資夜盤多空淨交易量", _f2s(_fgn), _source_if_available(_fgn, SRC_FX)),
            ("流量分類", _play, "規則對應"),
            ("分類條件", _cond, "規則對應"),
            ("分類說明", _feat, "規則對應")],
           ("項目", "數值", "資料來源")))
    A("")
    A("## 四、選擇權")
    A("")
    A("**資料來源：** 主要 TAIFEX 經 Cloudflare Worker Proxy；時區 `Asia/Taipei`")
    A("")
    _ot, _oc, _op, _w = fx["opt_tot"], fx["opt_conc"], fx["opt_pos"], fx["walls"]
    _od = fx.get("opt_dist") or {"call": [], "put": []}
    A("### 1．選擇權交易日期、到期日與報告產製時間")
    A("")
    A(_tbl([("交易日期", fx['trade_date'], SRC_FX),
            ("到期月份／到期日", _ot['expiry'] or MISSING, SRC_FX if _ot['expiry'] is not None else MISSING),
            ("本次報告產製時間", now, "本機"),
            ("日盤／夜盤標記", "日盤收盤後資料", SRC_FX)],
           ("項目", "數值", "資料來源")))
    A("")
    A("### 2．Call 總成交量、OI、OI 增減")
    A("")
    A(_tbl([("Call 總成交量", _fi(_ot['c_vol']), SRC_FX if _ot['c_vol'] is not None else MISSING),
            ("Call 總未平倉量 OI", _fi(_ot['c_oi']), SRC_FX if _ot['c_oi'] is not None else MISSING),
            ("Call OI 增減（共同合約）" + (f" ({_sdate}→{t0})" if _ch.get("c_chg") is not None else ""),
             _f2s(_ch.get("c_chg")), SRC_CHAIN_SNAP if _ch.get("c_chg") is not None else MISSING)],
           ("項目", "數值", "資料來源")))
    A("")
    A("### 3．Put 總成交量、OI、OI 增減")
    A("")
    A(_tbl([("Put 總成交量", _fi(_ot['p_vol']), SRC_FX if _ot['p_vol'] is not None else MISSING),
            ("Put 總未平倉量 OI", _fi(_ot['p_oi']), SRC_FX if _ot['p_oi'] is not None else MISSING),
            ("Put OI 增減（共同合約）" + (f" ({_sdate}→{t0})" if _ch.get("p_chg") is not None else ""),
             _f2s(_ch.get("p_chg")), SRC_CHAIN_SNAP if _ch.get("p_chg") is not None else MISSING)],
           ("項目", "數值", "資料來源")))
    A("")
    A("### 4．Call／Put 比例與變化")
    A("")
    _pch = _timed_call("taifex_official.putcall_history", taifex_official.putcall_history)
    _pc_rows = [
        ("Call／Put 成交量比例", _f2(_ot['vol_ratio']), "倍", SRC_FX if _ot['vol_ratio'] is not None else MISSING),
        ("Call／Put 未平倉量比例", _f2(_ot['oi_ratio']), "倍", SRC_FX if _ot['oi_ratio'] is not None else MISSING),
        ("Put／Call Ratio", _f2(_ot['pc_ratio']), "倍", SRC_FX if _ot['pc_ratio'] is not None else MISSING),
    ]
    _pch_rows = _pch.get("rows") or []
    if len(_pch_rows) == 1 and _pch_rows[0].get("date") == t0 and _sdate:
        _arch_pc = taifex._prev_report_baseline(_sdate).get("putcall")
        if _arch_pc and _arch_pc.get("date") == _sdate:
            _pch_rows = [_arch_pc, _pch_rows[0]]
            _pch = {**_pch, "via": "archive+endpoint"}
    _pch_src = ("TAIFEX Proxy" if _pch.get("via") == "proxy" else
                "TAIFEX PutCallRatio＋前日報告存檔基準" if _pch.get("via") == "archive+endpoint" else SRC_FX_OFF)
    if len(_pch_rows) >= 2:
        _a, _b = _pch_rows[-2], _pch_rows[-1]
        _vol_ratio_change = _diff2(_b["vol_ratio"], _a["vol_ratio"])
        _oi_ratio_change = _diff2(_b["oi_ratio"], _a["oi_ratio"])
        _pc_rows += [(f"Call／Put 成交量比例變化 ({_a['date']}→{_b['date']})",
                      _f2(_vol_ratio_change), "百分點（pp）",
                      _source_if_available(_vol_ratio_change, _pch_src)),
                     (f"Call／Put OI 比例變化 ({_a['date']}→{_b['date']})",
                      _f2(_oi_ratio_change), "百分點（pp）",
                      _source_if_available(_oi_ratio_change, _pch_src))]
    else:
        _pc_rows += [("Call／Put 成交量比例變化", MISSING, "百分點（pp）", "端點未提供"),
                     ("Call／Put OI 比例變化", MISSING, "百分點（pp）", "端點未提供")]
    A(_tbl(_pc_rows, ("項目", "數值", "單位", "資料來源")))
    _ratio_summary_src = "TAIFEX Proxy chain" if any(_ot[k] is not None for k in ("vol_ratio", "oi_ratio", "pc_ratio")) else MISSING
    _pch_summary_src = (_pch_src + " PutCallRatio"
                        if any(row[3] != MISSING for row in _pc_rows[3:]) else MISSING)
    A(f"**資料來源：** 比例 `{_ratio_summary_src}`；變化 `{_pch_summary_src}`")
    A("")
    A("### 5．外資 Call／Put 部位")
    A("")
    _spl = fx.get("opt_split", {})
    def _sp(sess, k):
        return _spl.get((sess, k)) or {}
    def _full_rows(k, zh):
        dd, nn = _sp("day", k), _sp("night", k)
        c_diff = _diff2(dd.get("c_net"), nn.get("c_net"))
        p_diff = _diff2(dd.get("p_net"), nn.get("p_net"))
        _rows = [("Call日買", _fi(dd.get("c_long")), dd.get("c_long")),
                 ("Call日賣", _fi(dd.get("c_short")), dd.get("c_short")),
                 ("Call日淨", _f2s(dd.get("c_net")), dd.get("c_net")),
                 ("Put日買", _fi(dd.get("p_long")), dd.get("p_long")),
                 ("Put日賣", _fi(dd.get("p_short")), dd.get("p_short")),
                 ("Put日淨", _f2s(dd.get("p_net")), dd.get("p_net")),
                 ("Call夜買", _fi(nn.get("c_long")), nn.get("c_long")),
                 ("Call夜賣", _fi(nn.get("c_short")), nn.get("c_short")),
                 ("Call夜淨", _f2s(nn.get("c_net")), nn.get("c_net")),
                 ("Put夜買", _fi(nn.get("p_long")), nn.get("p_long")),
                 ("Put夜賣", _fi(nn.get("p_short")), nn.get("p_short")),
                 ("Put夜淨", _f2s(nn.get("p_net")), nn.get("p_net")),
                 ("日盤淨總量", _f2s(_op[k]['net']), _op[k]['net']),
                 ("Call日夜淨增減 (日－夜)", _f2s(c_diff), c_diff),
                 ("Put日夜淨增減 (日－夜)", _f2s(p_diff), p_diff)]
        return [(f"{zh} {n}", v, SRC_FX if raw is not None else MISSING)
                for n, v, raw in _rows]
    A(_tbl(_full_rows("foreign", "外資"), ("項目", "口數", "資料來源")))
    A("")
    A("### 6．自營商 Call／Put 部位")
    A("")
    A(_tbl(_full_rows("dealer", "自營商"), ("項目", "口數", "資料來源")))
    A("")
    A("### 7．主要 Call OI 集中區")
    A("")
    _crows = [("Call OI 第%d大履約價" % (i + 1), _fi(kk), _fi(vv), SRC_FX if kk is not None and vv is not None else MISSING)
              for i, (kk, vv) in enumerate(_oc["c_top"][:3])]
    _crows.append(("Call OI 最大履約價", _fi(_oc['c_max'][0]), _fi(_oc['c_max'][1]),
                   SRC_FX if _oc['c_max'][0] is not None and _oc['c_max'][1] is not None else MISSING))
    A(_tbl(_crows, ("項目", "履約價", "OI", "資料來源")))
    A("")
    A("#### Call OI 分布明細 Top10 (機器可讀，到期月份 {})".format(_od.get("expiry") or MISSING))
    A("")
    if _od["call"]:
        A(_tbl([(f"C{i + 1}", _fi(r["strike"]), _fi(r["oi"]),
                 f"{r['pct']}%" if r["pct"] is not None else MISSING,
                 SRC_FX if r.get("strike") is not None and r.get("oi") is not None else MISSING)
                for i, r in enumerate(_od["call"])],
               ("#", "履約價", "OI", "佔比", "資料來源")))
    else:
        A(_tbl([(MISSING, MISSING, MISSING, MISSING, "端點未提供")],
               ("#", "履約價", "OI", "佔比", "資料來源")))
    A("")
    A("")
    A("### 8．主要 Put OI 集中區")
    A("")
    _prows = [("Put OI 第%d大履約價" % (i + 1), _fi(kk), _fi(vv), SRC_FX if kk is not None and vv is not None else MISSING)
              for i, (kk, vv) in enumerate(_oc["p_top"][:3])]
    _prows.append(("Put OI 最大履約價", _fi(_oc['p_max'][0]), _fi(_oc['p_max'][1]),
                   SRC_FX if _oc['p_max'][0] is not None and _oc['p_max'][1] is not None else MISSING))
    A(_tbl(_prows, ("項目", "履約價", "OI", "資料來源")))
    A("")
    A("#### Put OI 分布明細 Top10 (機器可讀，到期月份 {})".format(_od.get("expiry") or MISSING))
    A("")
    if _od["put"]:
        A(_tbl([(f"P{i + 1}", _fi(r["strike"]), _fi(r["oi"]),
                 f"{r['pct']}%" if r["pct"] is not None else MISSING,
                 SRC_FX if r.get("strike") is not None and r.get("oi") is not None else MISSING)
                for i, r in enumerate(_od["put"])],
               ("#", "履約價", "OI", "佔比", "資料來源")))
    else:
        A(_tbl([(MISSING, MISSING, MISSING, MISSING, "端點未提供")],
               ("#", "履約價", "OI", "佔比", "資料來源")))
    A("")
    A("")
    A("### 9．Call OI 增減集中區")
    A("")
    def _mv(x, kind):
        if not x:
            return MISSING
        return f"{_fi(x['strike'])} ({_f2s(x['d_oi'])})"
    A(_tbl([("Call OI 增加最多的履約價（共同合約）", _mv(_ch.get("c_up"), 1),
             SRC_CHAIN_SNAP if _ch.get("c_up") else MISSING),
            ("Call OI 減少最多的履約價（共同合約）", _mv(_ch.get("c_dn"), 1),
             SRC_CHAIN_SNAP if _ch.get("c_dn") else MISSING)],
           ("項目", "履約價 (增減口數)", "資料來源")))
    A("")
    A("### 10．Put OI 增減集中區")
    A("")
    A(_tbl([("Put OI 增加最多的履約價（共同合約）", _mv(_ch.get("p_up"), 1),
             SRC_CHAIN_SNAP if _ch.get("p_up") else MISSING),
            ("Put OI 減少最多的履約價（共同合約）", _mv(_ch.get("p_dn"), 1),
             SRC_CHAIN_SNAP if _ch.get("p_dn") else MISSING)],
           ("項目", "履約價 (增減口數)", "資料來源")))
    A("")
    A("### 11．Call Wall")
    A("")
    _wl = (_sg.get("walls") or {})
    _wl_nc = _wl.get("status") == "rollover_not_comparable"
    def _wall_val(k):
        return "換月不可比" if _wl_nc else _f2s(_wl.get(k))
    def _wall_src(k):
        if _wl_nc:
            return "前到期已結算，無同到期前日基準（定義不同，不計缺失）"
        return SRC_SNAP if _wl.get(k) is not None else _wall_unavailable
    _wdiag = _sg.get("walls_diagnostic") or {}
    _wall_unavailable = {
        "snapshot_date_mismatch": "前日快照日期不符（實際 {}／應為 {}）".format(
            _wdiag.get("actual_date"), _wdiag.get("expected_date")),
        "current_chain_date_mismatch": "本日 Chain 日期不符（實際 {}／應為 {}）".format(
            _wdiag.get("actual_date"), _wdiag.get("expected_date")),
        "current_key_levels_date_mismatch": "本日 Key Levels 日期不符（實際 {}／應為 {}）".format(
            _wdiag.get("actual_date"), _wdiag.get("expected_date")),
        "previous_trading_day_calendar_unavailable": "交易日曆不可用",
        "previous_snapshot_unavailable": "前日快照不存在",
        "current_chain_incomplete": "本日 Chain 不完整（{}）".format(_wdiag.get("detail") or "資料不足"),
        "previous_chain_incomplete": "前日同月份 Chain 不完整（{}）".format(_wdiag.get("detail") or "資料不足"),
        "current_key_levels_mismatch": "本日 Chain 重算結果與當前 Key Levels 不一致",
    }.get(_wdiag.get("reason"), "無法可靠重算（{}）".format(_wdiag.get("reason") or "原因未提供"))
    A(_tbl([("Call Wall 價位", _fi(_w['call'].get('strike')), SRC_FX if _w['call'].get('strike') is not None else MISSING),
            ("對應到期月份", _w['expiry'] or MISSING, SRC_FX if _w['expiry'] is not None else MISSING),
            ("與前一交易日的變化" + (f" ({_sdate}→{t0})" if _wl.get("call") is not None else ""),
             _wall_val("call"), _wall_src("call"))],
           ("項目", "數值", "資料來源")))
    A("")
    A("### 12．Put Wall")
    A("")
    A(_tbl([("Put Wall 價位", _fi(_w['put'].get('strike')), SRC_FX if _w['put'].get('strike') is not None else MISSING),
            ("對應到期月份", _w['expiry'] or MISSING, SRC_FX if _w['expiry'] is not None else MISSING),
            ("與前一交易日的變化" + (f" ({_sdate}→{t0})" if _wl.get("put") is not None else ""),
             _wall_val("put"), _wall_src("put"))],
           ("項目", "數值", "資料來源")))
    A("")
    A("### 13．Gamma Wall")
    A("")
    _gm = fx["gamma"]
    _gm_src = _gm.get("wall_src") or MISSING
    _gm_flip_src = (_gm.get("flip_src") or MISSING) if _gm.get("flip") is not None else MISSING
    _gm_wall_date = _gm.get("wall_date") or _gm.get("date")
    # GEX 與 Gamma Flip Proxy 可能來自不同端點、不同到期日；日期與到期月份分開標示。
    _gm_flip_date = (_gm.get("flip_date") or _gm.get("date")) if _gm.get("flip") is not None else None
    _gm_gex_date = _gm.get("gex_date") if _gm.get("gex_status") == "available" else None
    _gm_wall_date_src = f"{SRC_FX} ({_gm_src})" if _gm_wall_date is not None else MISSING
    _gm_flip_date_src = f"{SRC_FX} ({_gm_flip_src})" if _gm_flip_date is not None else MISSING
    _gm_gex_date_src = f"{SRC_FX} (options-gamma-levels)" if _gm_gex_date is not None else MISSING
    _gm_expiry_month = _gm.get("gex_contract_month") if _gm.get("gex_status") == "available" else None
    _gm_expiry_date = _gm.get("gex_expiry_date") if _gm.get("gex_status") == "available" else None
    _gex_diag_available = _gm.get("flip_diagnostics_source") == "options-gamma-levels"
    _flip_proxy_used = _gm_flip_src == "options-market-structure-compact (proxy)"
    _flip_source_expiry_month = (
        _gm.get("flip_proxy_contract_month") if _flip_proxy_used
        else _gm.get("gex_contract_month") if _gm_flip_src == "options-gamma-levels"
        else None
    )
    _flip_source_expiry_date = (
        _gm.get("flip_proxy_expiry_date") if _flip_proxy_used
        else _gm.get("gex_expiry_date") if _gm_flip_src == "options-gamma-levels"
        else None
    )
    _gm_primary_month = _gm.get("primary_expiry_month") or _w.get("expiry")
    _wall_source_expiry_month = (
        _gm.get("wall_proxy_contract_month") if _gm_src == "options-market-structure-compact (proxy)"
        else _gm.get("gex_contract_month") if _gm_src == "options-gamma-levels"
        else None
    )
    _wall_source_expiry_date = (
        _gm.get("wall_proxy_expiry_date") if _gm_src == "options-market-structure-compact (proxy)"
        else _gm.get("gex_expiry_date") if _gm_src == "options-gamma-levels"
        else None
    )
    _gm_expiry_src = "options-gamma-levels（GEX 實際使用）" if _gm_expiry_month else MISSING
    _gm_call_oi = _gm.get("gex_call_oi") if isinstance(_gm.get("gex_call_oi"), dict) else {}
    _gm_put_oi = _gm.get("gex_put_oi") if isinstance(_gm.get("gex_put_oi"), dict) else {}
    A(_tbl([("Gamma Wall 價位", _f2(_gm['wall']), _gm_src),
            ("Gamma Wall 來源到期月份", _wall_source_expiry_month or MISSING, _gm_src),
            ("Gamma Wall 來源到期日", _wall_source_expiry_date or MISSING, _gm_src if _wall_source_expiry_date else MISSING),
            ("GEX 實際使用到期月份", _gm_expiry_month or MISSING, _gm_expiry_src),
            ("GEX 實際到期日", _gm_expiry_date or MISSING, _gm_expiry_src if _gm_expiry_date else MISSING),
            ("Options Key Levels 主到期月份", _gm_primary_month or MISSING,
             SRC_FX if _gm_primary_month is not None else MISSING),
            ("Gamma Wall 資料日期", _gm_wall_date or MISSING, _gm_wall_date_src)],
           ("項目", "數值", "資料來源")))
    A("")
    A("### 14．Gamma Flip")
    A("")
    _gamma_flip_status = _gamma_flip_status_label(t0, _gm.get("flip"), _gm_flip_date, _gm_flip_src)
    A(_tbl([("Gamma Flip 狀態", _gamma_flip_status, _gm_flip_src),
            ("Gamma Flip 價位", _f2(_gm['flip']), _gm_flip_src),
            ("Gamma Flip 來源到期月份", _flip_source_expiry_month or MISSING, _gm_flip_src),
            ("Gamma Flip 來源到期日", _flip_source_expiry_date or MISSING, _gm_flip_src if _flip_source_expiry_date else MISSING),
            ("Gamma Flip 資料日期", _gm_flip_date or MISSING, _gm_flip_date_src),
            ("GEX 實際使用到期月份", _gm_expiry_month or MISSING, _gm_expiry_src),
            ("GEX 實際到期日", _gm_expiry_date or MISSING, _gm_expiry_src if _gm_expiry_date else MISSING),
            ("GEX 資料日期", _gm_gex_date or MISSING, _gm_gex_date_src),
            ("主到期月份（Key Levels）", _gm_primary_month or MISSING,
             SRC_FX if _gm_primary_month is not None else MISSING),
            ("原始 Call OI（選定到期日全部有效 Chain 合約）", _fi(_gm_call_oi.get("total")), "options-gamma-levels（GEX 到期日）"),
            ("模型納入 Call OI（通過 GEX 計算條件）", _fi(_sum_gex_model_oi(_gm.get("levels") or [], "call_oi")), "TAIFEX Gamma model（逐履約價）"),
            ("原始 Put OI（選定到期日全部有效 Chain 合約）", _fi(_gm_put_oi.get("total")), "options-gamma-levels（GEX 到期日）"),
            ("模型納入 Put OI（通過 GEX 計算條件）", _fi(_sum_gex_model_oi(_gm.get("levels") or [], "put_oi")), "TAIFEX Gamma model（逐履約價）")],
           ("項目", "數值", "資料來源")))
    if _flip_proxy_used and _gm_flip_date and _gm_flip_date != t0:
        A("- 使用限制：此值為前一交易日 Proxy，並非 T0 正式 Gamma Flip；其到期月份可能與 T0 正式 GEX 不同，不得直接互相驗證或作為當日 Gamma 區域判斷。")
    A("- OI 對帳口徑：原始 OI 統計選定到期日全部有效 Chain 合約；模型納入 OI 僅統計通過結算價、IV 與 Gamma 計算條件並納入逐履約價 GEX 的合約。兩者差額不等於 Chain 缺漏。")
    _flip_diag = _gm.get("flip_diagnostics") or {}
    _flip_diag_source = _gm.get("flip_diagnostics_source")
    if _flip_diag:
        A("")
        A("**正式 GEX 模型 Gamma Flip 零交叉搜尋診斷**" if _flip_diag_source == "options-gamma-levels" else "**Gamma Flip Proxy 零交叉搜尋診斷**")
        A(f"- 搜尋標的區間：{_f2(_flip_diag.get('search_lower_underlying'))}～{_f2(_flip_diag.get('search_upper_underlying'))}")
        A(f"- 搜尋步長／計算次數：{_f2(_flip_diag.get('step'))}／{_flip_diag.get('evaluations', MISSING)}")
        A(f"- 起點／終點 Net GEX：{_f2(_flip_diag.get('start_net_gex_1pct'))}／{_f2(_flip_diag.get('end_net_gex_1pct'))}")
        A(f"- 搜尋區間最低／最高 Net GEX：{_f2(_flip_diag.get('min_net_gex_1pct'))}／{_f2(_flip_diag.get('max_net_gex_1pct'))}")
        A(f"- 正負號交叉次數：{_flip_diag.get('zero_crossings', MISSING)}")
        if _flip_diag_source == "options-market-structure-compact (proxy)":
            A("- 注意：本段診斷與上方 Proxy Flip 使用同一來源欄位；它不是正式 GEX 模型的零交叉結果，也不代表 Dealer 實際淨部位。")
        else:
            A("- 解讀限制：此正式 GEX Flip 僅代表目前 Call 正／Put 負假設下的模型零交叉；Aggregate OI 無法識別 Dealer 實際淨部位，不等同市場實際 Dealer Gamma Flip。")
    _gex_flip_diag = _gm.get("gex_flip_diagnostics") or {}
    if _gex_flip_diag and _flip_diag_source != "options-gamma-levels":
        A("")
        A("**正式 options-gamma-levels GEX 模型零交叉診斷（獨立於上方 Proxy Flip）**")
        A(f"- 搜尋標的區間：{_f2(_gex_flip_diag.get('search_lower_underlying'))}～{_f2(_gex_flip_diag.get('search_upper_underlying'))}")
        A(f"- 搜尋步長／計算次數：{_f2(_gex_flip_diag.get('step'))}／{_gex_flip_diag.get('evaluations', MISSING)}")
        A(f"- 起點／終點 Net GEX：{_f2(_gex_flip_diag.get('start_net_gex_1pct'))}／{_f2(_gex_flip_diag.get('end_net_gex_1pct'))}")
        A(f"- 搜尋區間最低／最高 Net GEX：{_f2(_gex_flip_diag.get('min_net_gex_1pct'))}／{_f2(_gex_flip_diag.get('max_net_gex_1pct'))}")
        A(f"- 正負號交叉次數：{_gex_flip_diag.get('zero_crossings', MISSING)}")
        A("- 結果僅適用於正式 GEX 模型；不可拿來驗證或否定上方 Proxy Flip。")
    _expiry_diag = _gm.get("gex_expiry_selection_diagnostics") or _gm.get("expiry_selection_diagnostics") or {}
    _expiry_diag_source = "options-gamma-levels" if _gm.get("gex_expiry_selection_diagnostics") else "options-market-structure-compact (proxy)"
    if _expiry_diag:
        A("")
        A("**GEX 到期日配對診斷（原始候選清單）**" if _expiry_diag_source == "options-gamma-levels" else "**Gamma Proxy 到期日配對診斷（原始候選清單）**")
        A("\x60\x60\x60json")
        A(json.dumps(_expiry_diag, ensure_ascii=False, separators=(",", ":")))
        A("\x60\x60\x60")
    _wall_proxy_expiry_diag = _gm.get("wall_proxy_expiry_selection_diagnostics") or {}
    if _wall_proxy_expiry_diag and _wall_proxy_expiry_diag != _expiry_diag:
        A("")
        A("**Gamma Wall Proxy 到期日配對診斷（原始候選清單）**")
        A("\x60\x60\x60json")
        A(json.dumps(_wall_proxy_expiry_diag, ensure_ascii=False, separators=(",", ":")))
        A("\x60\x60\x60")
    _flip_proxy_expiry_diag = _gm.get("flip_proxy_expiry_selection_diagnostics") or {}
    if _flip_proxy_expiry_diag and _flip_proxy_expiry_diag != _expiry_diag:
        A("")
        A("**Gamma Flip Proxy 到期日配對診斷（原始候選清單）**")
        A("\x60\x60\x60json")
        A(json.dumps(_flip_proxy_expiry_diag, ensure_ascii=False, separators=(",", ":")))
        A("\x60\x60\x60")
    _delta_fetch_diag = _gm.get("delta_fetch_diagnostics") or {}
    if _delta_fetch_diag:
        A("")
        A("**TAIFEX Delta 原始資料與 Parser 階段診斷**")
        A("\x60\x60\x60json")
        A(json.dumps(_delta_fetch_diag, ensure_ascii=False, separators=(",", ":")))
        A("\x60\x60\x60")
    _wide_flip_diag = _gm.get("wide_range_flip_diagnostics") or {}
    if _wide_flip_diag:
        A("")
        A("**正式 GEX 擴大區間診斷（±15%；不覆蓋正式 ±10% 結果）**" if _gm.get("wide_range_flip_diagnostics_source") == "options-gamma-levels" else "**Gamma Flip Proxy 擴大區間診斷（±15%）**")
        A(f"- 搜尋標的區間：{_f2(_wide_flip_diag.get('search_lower_underlying'))}～{_f2(_wide_flip_diag.get('search_upper_underlying'))}")
        A(f"- 搜尋步長／計算次數：{_f2(_wide_flip_diag.get('step'))}／{_wide_flip_diag.get('evaluations', MISSING)}")
        A(f"- 起點／終點 Net GEX：{_f2(_wide_flip_diag.get('start_net_gex_1pct'))}／{_f2(_wide_flip_diag.get('end_net_gex_1pct'))}")
        A(f"- 搜尋區間最低／最高 Net GEX：{_f2(_wide_flip_diag.get('min_net_gex_1pct'))}／{_f2(_wide_flip_diag.get('max_net_gex_1pct'))}")
        A(f"- 正負號交叉次數：{_wide_flip_diag.get('zero_crossings', MISSING)}")
        A(f"- 擴大區間診斷 Flip：{_wide_range_flip_label(_wide_flip_diag, _gm.get('wide_range_flip'))}")
    _gex_wide_flip_diag = _gm.get("gex_wide_range_flip_diagnostics") or {}
    if _gex_wide_flip_diag and _gm.get("wide_range_flip_diagnostics_source") != "options-gamma-levels":
        A("")
        A("**正式 GEX 擴大區間診斷（±15%；獨立於上方 Proxy）**")
        A(f"- 搜尋標的區間：{_f2(_gex_wide_flip_diag.get('search_lower_underlying'))}～{_f2(_gex_wide_flip_diag.get('search_upper_underlying'))}")
        A(f"- 搜尋步長／計算次數：{_f2(_gex_wide_flip_diag.get('step'))}／{_gex_wide_flip_diag.get('evaluations', MISSING)}")
        A(f"- 起點／終點 Net GEX：{_f2(_gex_wide_flip_diag.get('start_net_gex_1pct'))}／{_f2(_gex_wide_flip_diag.get('end_net_gex_1pct'))}")
        A(f"- 搜尋區間最低／最高 Net GEX：{_f2(_gex_wide_flip_diag.get('min_net_gex_1pct'))}／{_f2(_gex_wide_flip_diag.get('max_net_gex_1pct'))}")
        A(f"- 正負號交叉次數：{_gex_wide_flip_diag.get('zero_crossings', MISSING)}")
        A(f"- 擴大區間 GEX Flip：{_wide_range_flip_label(_gex_wide_flip_diag, _gm.get('gex_wide_range_flip'))}")
    A("")
    A("### 14A．GEX 整體曝險與履約價分布")
    A("")
    _gex_levels = _gm.get("levels") or []
    _gex_valid = (_gm.get("gex_status") == "available" and bool(_gex_levels))
    # Worker dimensional contract: gamma × OI × 50 NT$/point × underlying² × 1% = NT$ exposure per 1% move.
    _gex_pos = sorted((r for r in _gex_levels if r.get("net_gex_1pct") is not None),
                      key=lambda r: r["net_gex_1pct"], reverse=True)[:5]
    _gex_neg = sorted((r for r in _gex_levels if r.get("net_gex_1pct") is not None),
                      key=lambda r: r["net_gex_1pct"])[:5]
    A(_tbl([
        ("Net GEX（標的變動 1%）", f"{_f2(_gm.get('net_gex_1pct'))} NT$" if _gex_valid else MISSING, "TAIFEX Gamma model；NT$／標的變動 1%" if _gex_valid else "端點未提供"),
        ("Gross GEX（標的變動 1%）", f"{_f2(_gm.get('gross_gex_1pct'))} NT$" if _gex_valid else MISSING, "TAIFEX Gamma model；NT$／標的變動 1%" if _gex_valid else "端點未提供"),
        ("模型品質", _gm.get("quality") or MISSING, _gm.get("model") or MISSING),
        ("部位正負號假設", _gm.get("sign_convention_note") or MISSING, "模型限制；非 TAIFEX 公布的 Dealer 部位"),
        ("履約價資料筆數", str(len(_gex_levels)) if _gex_valid else MISSING, f"資料日期：{_gm.get('date') or MISSING}"),
        ("正 Net GEX 最大履約價", _fi(_gex_pos[0]["strike"]) if _gex_pos else MISSING, "依 Net GEX 排序"),
        ("負 Net GEX 最低履約價", _fi(_gex_neg[0]["strike"]) if _gex_neg else MISSING, "依 Net GEX 排序")
    ], ("項目", "數值", "資料來源")))
    if _gex_valid:
        A("- 正 Net GEX Top 5：" + "、".join(f"{_fi(r['strike'])}（{_f2(r['net_gex_1pct'])} NT$）" for r in _gex_pos))
        A("- 負 Net GEX Top 5：" + "、".join(f"{_fi(r['strike'])}（{_f2(r['net_gex_1pct'])} NT$）" for r in _gex_neg))
        A("")
        A("#### GEX_LEVELS_JSON（僅衍生後逐履約價 GEX，不含原始報價；GEX 單位 NT$／標的變動 1%）")
        A("")
        A("```json")
        A(json.dumps({"date": _gm_gex_date or _gm.get("date"), "gex_date": _gm_gex_date, "flip_source": _gm.get("flip_src"), "flip_date": _gm_flip_date, "underlying": _gm.get("underlying"),
                      "unit": "NTD per 1% underlying move",
                      "model": _gm.get("model"), "quality": _gm.get("quality"),
                      "net_gex_1pct": _gm.get("net_gex_1pct"),
                      "gross_gex_1pct": _gm.get("gross_gex_1pct"),
                       "gamma_diagnostics": _gm.get("diagnostics"),
                       "formal_flip_diagnostics": _gm.get("gex_flip_diagnostics"), "formal_wide_range_flip": _gm.get("gex_wide_range_flip"), "formal_wide_range_flip_diagnostics": _gm.get("gex_wide_range_flip_diagnostics"),
                       "flip_diagnostics": _gm.get("flip_diagnostics"), "flip_diagnostics_source": _gm.get("flip_diagnostics_source"), "proxy_expiry_selection_diagnostics": _gm.get("flip_proxy_expiry_selection_diagnostics"), "wall_proxy_expiry_selection_diagnostics": _gm.get("wall_proxy_expiry_selection_diagnostics"),
                       "wide_range_flip": _gm.get("wide_range_flip"),
                       "wide_range_flip_diagnostics": _gm.get("wide_range_flip_diagnostics"),
                       "expiry_selection_diagnostics": _gm.get("expiry_selection_diagnostics"),
                      "levels": _gex_levels}, ensure_ascii=False, separators=(",", ":")))
        A("```")
    else:
        A("- GEX 明細 unavailable；不以 Wall／Flip proxy 代替。")
    A("")
    A("### 15．Max Pain")
    A("")
    A(_tbl([("Max Pain 價位", _fi(_w['maxpain'].get('strike')), SRC_FX if _w['maxpain'].get('strike') is not None else MISSING),
            ("對應到期月份", _w['expiry'] or MISSING, SRC_FX if _w['expiry'] is not None else MISSING),
            ("與前一交易日的變化" + (f" ({_sdate}→{t0})" if _wl.get("maxpain") is not None else ""),
             _wall_val("maxpain"), _wall_src("maxpain"))],
           ("項目", "數值", "資料來源")))
    A("")
    A("### 16．選擇權法人日盤、夜盤交易")
    A("")
    _ot = fx.get("opt_trade", {})
    def _otg(sess, k):
        return _ot.get((sess, k)) or {}
    def _orow(k, zh):
        dd, nn = _otg("day", k), _otg("night", k)
        day_vals = (dd.get("long"), dd.get("short"), dd.get("net"))
        night_vals = (nn.get("long"), nn.get("short"), nn.get("net"))
        diff = _diff2(dd.get("net"), nn.get("net"))
        row_src = SRC_FX if all(v is not None for v in (*day_vals, *night_vals, diff)) else "端點未提供"
        return (zh, _fi(day_vals[0]), _fi(day_vals[1]), _f2s(day_vals[2]),
                _fi(night_vals[0]), _fi(night_vals[1]), _f2s(night_vals[2]),
                _f2s(diff), row_src)
    _o_rows = [_orow("foreign", "外資"), _orow("investment_trust", "投信"),
               _orow("dealer", "自營商")]
    _o_tot = lambda s, f: _add3(_otg(s, "foreign").get(f), _otg(s, "investment_trust").get(f),
                                _otg(s, "dealer").get(f))
    _tot_day = tuple(_o_tot("day", f) for f in ("long", "short", "net"))
    _tot_night = tuple(_o_tot("night", f) for f in ("long", "short", "net"))
    _tot_diff = _diff2(_tot_day[2], _tot_night[2])
    _tot_src = SRC_FX if all(v is not None for v in (*_tot_day, *_tot_night, _tot_diff)) else "端點未提供"
    _o_rows.append(("三大法人合計", _fi(_tot_day[0]), _fi(_tot_day[1]), _f2s(_tot_day[2]),
                    _fi(_tot_night[0]), _fi(_tot_night[1]), _f2s(_tot_night[2]),
                    _f2s(_tot_diff), _tot_src))
    A(_tbl(_o_rows, ("法人", "日盤多單", "日盤空單", "日盤淨", "夜盤多單", "夜盤空單",
                     "夜盤淨", "淨變化 (日-夜)", "資料來源")))
    A("- 方法論：多方＝買Call＋賣Put（看多），空方＝賣Call＋買Put（看空），淨額＝看多－看空"
      "（已用 Call／Put 拆分頁交叉驗算一致）")
    A("- 公式：多方(買)－空方(賣)＝（買call＋賣put）－（賣call＋買put）＝看多－看空")
    A("- 速記：多＝BC＋SP、空＝SC＋BP")
    A("")
    A("#### 法人多空力道表（金額・億元；上游千元／1e5）")
    A("")
    def _yisum(*vs):
        return None if any(v is None for v in vs) else sum(vs) / 1e5
    def _prow(k, zh):
        dd, nn = _sp("day", k), _sp("night", k)
        _db = _yisum(dd.get("c_lamt"), dd.get("p_samt"))
        _ds = _yisum(dd.get("c_samt"), dd.get("p_lamt"))
        _nb = _yisum(nn.get("c_lamt"), nn.get("p_samt"))
        _ns = _yisum(nn.get("c_samt"), nn.get("p_lamt"))
        _strength_diff = _diff2(_diff2(_db, _ds), _diff2(_nb, _ns))
        _strength_values = (_db, _ds, _nb, _ns, _diff2(_db, _ds), _diff2(_nb, _ns), _strength_diff)
        _strength_src = SRC_FX if all(v is not None for v in _strength_values) else MISSING
        return (zh, _f2(_db), _f2(_ds), _f2s(_diff2(_db, _ds)),
                _f2(_nb), _f2(_ns), _f2s(_diff2(_nb, _ns)),
                _f2s(_strength_diff), _strength_src)
    _p_rows = [_prow("foreign", "外資"), _prow("investment_trust", "投信"),
               _prow("dealer", "自營商")]
    def _ptot(s, kind):
        vals = []
        for k in ("foreign", "investment_trust", "dealer"):
            r = _sp(s, k)
            if kind == "b":
                vals.append(_yisum(r.get("c_lamt"), r.get("p_samt")))
            else:
                vals.append(_yisum(r.get("c_samt"), r.get("p_lamt")))
        return None if any(v is None for v in vals) else sum(vals)
    _pt_day_b, _pt_day_s = _ptot("day", "b"), _ptot("day", "s")
    _pt_night_b, _pt_night_s = _ptot("night", "b"), _ptot("night", "s")
    _pt_day_net, _pt_night_net = _diff2(_pt_day_b, _pt_day_s), _diff2(_pt_night_b, _pt_night_s)
    _pt_net_diff = _diff2(_pt_day_net, _pt_night_net)
    _pt_tot_src = SRC_FX if all(v is not None for v in (
        _pt_day_b, _pt_day_s, _pt_night_b, _pt_night_s, _pt_day_net, _pt_night_net, _pt_net_diff
    )) else MISSING
    _p_rows.append(("三大法人合計", _f2(_pt_day_b), _f2(_pt_day_s), _f2s(_pt_day_net),
                    _f2(_pt_night_b), _f2(_pt_night_s), _f2s(_pt_night_net),
                    _f2s(_pt_net_diff), _pt_tot_src))
    A(_tbl(_p_rows, ("法人", "日多方力道", "日空方力道", "日淨多空力道",
                     "夜多方力道", "夜空方力道", "夜淨多空力道", "日淨－夜淨", "資料來源")))
    A("")
    A("### 17．選擇權前十大")
    A("")
    _t10c = _timed_call("taifex_official.top10_opt.call", taifex_official.top10_opt, d["month"] or "", "買權", t0)
    _t10p = _timed_call("taifex_official.top10_opt.put", taifex_official.top10_opt, d["month"] or "", "賣權", t0)
    _t10c_src = "TAIFEX Proxy" if _t10c.get("via") == "proxy" else SRC_FX_OFF
    _t10p_src = "TAIFEX Proxy" if _t10p.get("via") == "proxy" else SRC_FX_OFF
    _t10c_all = _timed_call("taifex_official.top10_all_opt.call",
                            taifex_official.top10_all_opt, "買權", t0)
    _t10p_all = _timed_call("taifex_official.top10_all_opt.put",
                            taifex_official.top10_all_opt, "賣權", t0)
    _t10c_chg = _top10_change_with_fallback(d["month"] or "", t0, _t10c.get("net"),
                                         cur_date=_t10c.get("date"),
                                         dataset="top10opt", callput="買權",
                                         cur_all=_t10c_all)
    _t10p_chg = _top10_change_with_fallback(d["month"] or "", t0, _t10p.get("net"),
                                         cur_date=_t10p.get("date"),
                                         dataset="top10opt", callput="賣權",
                                         cur_all=_t10p_all)
    _t10c_lbl = (f" ({_t10c_chg['prev_date']}→{_t10c_chg['cur_date']})" if _t10c_chg and _t10c_chg.get("chg") is not None else "")
    _t10p_lbl = (f" ({_t10p_chg['prev_date']}→{_t10p_chg['cur_date']})" if _t10p_chg and _t10p_chg.get("chg") is not None else "")
    for _label, _chg in (("買權前十大", _t10c_chg), ("賣權前十大", _t10p_chg)):
        if _chg and _chg.get("status") == "rollover_baseline_reset":
            _top10_rollover_notes.append(_label + "：" + _chg["reason"])
        elif _chg and _chg.get("status") == "available_all_contract_substitute":
            _top10_rollover_notes.append(
                _label + "：換月日以所有契約合計變化替代（定義不同）")
    A(_tbl([("買權多方 OI", _fi(_t10c["buy"]), _t10c_src if _t10c["buy"] is not None else MISSING),
            ("買權空方 OI", _fi(_t10c["sell"]), _t10c_src if _t10c["sell"] is not None else MISSING),
            ("買權多空淨 OI", _f2s(_t10c["net"]), _t10c_src if _t10c["net"] is not None else MISSING),
            ("買權多空淨 OI 變化" + _t10c_lbl,
             _f2s(_t10c_chg["chg"]) if _t10c_chg else MISSING,
             (_t10c_chg.get("source_label") or SRC_SNAP) if _t10c_chg and _t10c_chg.get("chg") is not None else ("換月首日，無前日基準" if _t10c_chg and _t10c_chg.get("status") == "rollover_baseline_reset" else MISSING))],
           ("項目", "口數", "資料來源")))
    A("")
    A(_tbl([("賣權多方 OI", _fi(_t10p["buy"]), _t10p_src if _t10p["buy"] is not None else MISSING),
            ("賣權空方 OI", _fi(_t10p["sell"]), _t10p_src if _t10p["sell"] is not None else MISSING),
            ("賣權多空淨 OI", _f2s(_t10p["net"]), _t10p_src if _t10p["net"] is not None else MISSING),
            ("賣權多空淨 OI 變化" + _t10p_lbl,
             _f2s(_t10p_chg["chg"]) if _t10p_chg else MISSING,
             (_t10p_chg.get("source_label") or SRC_SNAP) if _t10p_chg and _t10p_chg.get("chg") is not None else ("換月首日，無前日基準" if _t10p_chg and _t10p_chg.get("status") == "rollover_baseline_reset" else MISSING))],
           ("項目", "口數", "資料來源")))
    A(f"- 資料日期：買權 {_t10c['date'] or MISSING}／賣權 {_t10p['date'] or MISSING} "
      f"(TypeOfTraders=0 全部交易人；契約月份 {_t10c['month'] or MISSING})")
    for _cp, _all in (("買權", _t10c_all), ("賣權", _t10p_all)):
        _line = _top10_all_baseline_line(_cp, _all, t0)
        if _line:
            A(_line)
    _opt_t10chg_missing = (not _t10c_chg or _t10c_chg.get("chg") is None or not _t10p_chg or _t10p_chg.get("chg") is None)
    _opt_t10_partial, _opt_t10_unav = _top10_oi_coverage(_t10c, _t10p)
    A("")
    A("#### 大戶流向（全日；前十大無日夜拆分）")
    A("")
    def _t10r(chg, zh):
        if chg and chg.get("chg") is not None:
            return (zh, _f2s(chg["chg"]),
                    f"{chg['prev_date']}→{chg['cur_date']}", chg.get("source_label") or SRC_SNAP)
        if chg and chg.get("status") == "rollover_baseline_reset":
            return (zh, MISSING, "—", "換月首日，無前日基準")
        return (zh, MISSING, "—", "歷史快照／比較資料不可用")
    A(_tbl([_t10r(_t10chg, "期貨前十大"),
            _t10r(_t10c_chg, "買權前十大"),
            _t10r(_t10p_chg, "賣權前十大")],
           ("項目", "淨變化", "區間", "資料來源")))
    A("")
    A("### 18．資料來源、時間、時區與狀態")
    A("")
    A("- 資料來源：TAIFEX 經 Cloudflare Worker Proxy")
    A(f"- 資料日期：{t0}；本次報告產製時間：{now}；時區：`Asia/Taipei`")
    A("- 日盤／夜盤標記：日盤收盤後 + 夜盤盤後")
    _snap = fx.get("snapchg", {})
    _snap_unav = []
    _t0_bundle = taifex.snapshot_bundle(t0)
    _bundle_unav = []
    if not isinstance(_t0_bundle, dict) or _t0_bundle.get("date") != t0:
        A("- Worker KV 快照：`unavailable`（未取得與 T0 完全相符的快照）")
        _bundle_unav.append("worker.snapshot_bundle")
    else:
        _bundle_status, _coverage_complete, _bundle_available, _bundle_missing = _snapshot_coverage_fields(_t0_bundle)
        A(f"- Worker KV 快照：日期 `{_t0_bundle.get('date')}`；collection_status `{_bundle_status}`；coverage.complete `{_coverage_complete}`")
        if _bundle_available is None or _bundle_missing is None:
            A("- Worker KV Bundle 覆蓋資訊：`unknown`（此快照未包含 coverage metadata；不能據此判定完整或不完整）")
        else:
            A(f"- Worker KV Bundle：available `{', '.join(_bundle_available) if _bundle_available else '無'}`；missing `{', '.join(_bundle_missing) if _bundle_missing else '無'}`")
        _top10_diag = (_t0_bundle.get("diagnostics") or {}).get("top10opt", {})
        if _top10_diag:
            A("- Worker KV 選擇權前十大診斷：" +
              f"source `{_top10_diag.get('source') or 'unavailable'}`；" +
              f"found `{bool(_top10_diag.get('found'))}`；" +
              f"date `{_top10_diag.get('date') or MISSING}`；" +
              f"rows `{_top10_diag.get('row_count', 0)}`；" +
              f"call/put `{_top10_diag.get('call_rows', 0)}/{_top10_diag.get('put_rows', 0)}`")
            if _top10_diag.get("reason"):
                A(f"- Worker KV 選擇權前十大原因：`{_top10_diag.get('reason')}`")
    _t1_expected = _snap.get("expected_date")
    if _t1_expected:
        _t1_cov = {"collection_status": _snap.get("snapshot_collection_status"),
                   "coverage": _snap.get("snapshot_coverage")}
        _t1_status, _t1_complete, _t1_available, _t1_missing = _snapshot_coverage_fields(_t1_cov)
        A(f"- Worker KV 前日快照（T-1 {_t1_expected}）：日期 `{_snap.get('date') or MISSING}`；collection_status `{_t1_status}`；coverage.complete `{_t1_complete}`")
        if _t1_available is None or _t1_missing is None:
            A("- Worker KV 前日快照覆蓋資訊：`unknown`（此快照未包含 coverage metadata；不能據此判定完整或不完整）")
        else:
            A(f"- Worker KV 前日快照：available `{', '.join(_t1_available) if _t1_available else '無'}`；missing `{', '.join(_t1_missing) if _t1_missing else '無'}`")
        if (_snap.get("chain") or {}).get("previous_chain_source") == "worker_fallback":
            A(f"- 選擇權 OI 前日 Chain 來源：Worker 端點備援（快照 chain 缺失），資料日期 `{(_snap.get('chain') or {}).get('previous_chain_date') or MISSING}`")
    if not _snap.get("chain"):
        _snap_unav.append("options.chain_oi_change")
    if not _snap.get("pos"):
        _snap_unav.append("options.pos_change")
    if not _snap.get("walls"):
        _snap_unav.append("options.wall_change")
    if not _t10chg or _t10chg.get("chg") is None:
        _snap_unav.append("futures.top10_change")
    if _opt_t10chg_missing:
        _snap_unav.append("options.top10_change")
    if _top10_rollover_notes:
        A("- 換月註記：" + "；".join(_top10_rollover_notes))
    _market_partial, _market_unav = _market_coverage(mk)
    _treasury_partial, _treasury_unav = _treasury_coverage(y)
    _all_unav = list(dict.fromkeys(
        s["unavailable"]
        + [f"futures.{x}" for x in fx["unavailable"]]
        + _snap_unav
        + _opt_t10_unav
        + _bundle_unav
        + _market_unav
        + _treasury_unav
    ))
    _all_partial = list(dict.fromkeys(
        s.get("partial", []) + _opt_t10_partial + _market_partial + _treasury_partial
    ))
    for _coverage_line in _coverage_status_lines(_all_partial, _all_unav):
        A(_coverage_line)
    # Baseline source of record (2026-12-18): archive primary chain OI
    # and institution day nets so tomorrow's change fields survive
    # Worker bundle partiality (top historical missing fields).
    _ca = fx.get("chain_archive") or {}
    if _ca.get("date") == t0 and _ca.get("rows"):
        _blob = ";".join(
            f"{int(s) if float(s) == int(s) else s}:"
            f"{'C' if k == 'call' else 'P'}:{int(oi)}"
            for s, k, oi in _ca["rows"])
        A(f"- 主力選擇權 chain 基準：資料日期 {t0}；到期月份 {_ca['month']}；"
          f"到期日 {_ca.get('expiry')}；合約 {_blob}")
    _pf = (fx.get("fut_trade") or {})
    _po = (fx.get("opt_pos") or {})
    _pos_vals = [(_pf.get(("day", "foreign")) or {}).get("net"),
                 (_po.get("foreign") or {}).get("net"),
                 (_pf.get(("day", "dealer")) or {}).get("net"),
                 (_po.get("dealer") or {}).get("net")]
    if all(v is not None for v in _pos_vals):
        A(f"- 法人部位基準：資料日期 {t0}；外資期貨日淨 {_f2s(_pos_vals[0])}；"
          f"外資選擇權日淨 {_f2s(_pos_vals[1])}；"
          f"自營商期貨日淨 {_f2s(_pos_vals[2])}；"
          f"自營商選擇權日淨 {_f2s(_pos_vals[3])}")
    _warch = fx.get("walls") or {}
    if (_warch.get("date") == t0 and _warch.get("expiry")
            and all((_warch.get(k) or {}).get("strike") is not None
                    for k in ("call", "put", "maxpain"))):
        A(f"- 牆位基準：資料日期 {t0}；到期月份 {_warch['expiry']}；"
          f"Call Wall {_fi(_warch['call']['strike'])}；"
          f"Put Wall {_fi(_warch['put']['strike'])}；"
          f"Max Pain {_fi(_warch['maxpain']['strike'])}")
    _pc_latest = (_pch.get("rows") or [None])[-1] if _pch.get("rows") else None
    if (_pc_latest and _pc_latest.get("date") == t0
            and _pc_latest.get("vol_ratio") is not None
            and _pc_latest.get("oi_ratio") is not None):
        A(f"- 比例基準：資料日期 {t0}；成交量比例 {_pc_latest['vol_ratio']}；"
          f"OI 比例 {_pc_latest['oi_ratio']}")
    if _budget.degraded():
        A(f"- 全域時間預算降級（reason=budget，誠實 unavailable）："
          f"{'、'.join(_budget.degraded())}")
    A("")
    A("## 五、資料來源、時間與完整性")
    A("")
    A("- 台股現貨、TAIFEX 期貨／選擇權以 T0 為基準；海外指數、匯率、ADR、原油、黃金與 Bitcoin 採各來源最新可得報價。各表格均列示實際資料日期；時間皆為 `Asia/Taipei`。")
    for k, v in s["sources"].items():
        A(f"- {k}：`{v}`")
    A("- 期貨選擇權：`TAIFEX Proxy`")
    A(f"- 新聞：台股 Yahoo／國際 Fed＋CNBC＋MarketWatch；{_news_note}")
    A(f"- 美股/亞股/期貨/匯率/ADR/商品：`Yahoo Finance Chart API`；美債：`{y['10Y']['source']}`")
    if _asia_note:
        A(f"- 註記：{_asia_note}")
    if _adr_note:
        A(f"- 註記：{_adr_note}")
    if _quote_note:
        A(f"- 註記：{_quote_note}")
    for n in s["notes"]:
        A(f"- 註記：{n}")
    for n in fx.get("notes", []):
        A(f"- TAIFEX 註記：{n}")
    A("- 本報告僅整理資料，不提供交易判斷。")
    A("")
    A("## 六、期現選方向對照")
    A("")
    A("**規則：** 趨勢偏多／空＝現貨、期貨OI、選擇權日淨三者同向；避險／對沖＝現貨與期選反向；"
      "日內反轉＝日淨與夜淨反向；缺值標示，不推估。選擇權多空為看多看空口徑。")
    A("")
    _foi = fx.get("fut_oi", {})
    _ftr = fx.get("fut_trade", {})
    _otr = fx.get("opt_trade", {})
    def _mx_judge(d):
        vals = [d[k] for k in ("spot", "foi", "oday")]
        if any(v is None for v in vals):
            return "資料不足"
        ss = [1 if v > 0 else (-1 if v < 0 else 0) for v in vals]
        if all(x > 0 for x in ss):
            return "趨勢偏多"
        if all(x < 0 for x in ss):
            return "趨勢偏空"
        if ss[0] != 0 and (ss[0] != ss[1] or ss[0] != ss[2]):
            return "避險／對沖"
        for a, b in (("fday", "fnight"), ("oday", "onight")):
            if d[a] and d[b] and d[a] * d[b] < 0:
                return "日內反轉"
        return "分歧"
    def _mx_combo(d):
        sp, fo, cd, pd = d["spot"], d["foi"], d["calld"], d["putd"]
        if None in (sp, fo, cd, pd):
            return "資料不足"
        if sp > 0 and fo < 0:
            return "強避險"
        if fo < 0 and pd > 0:
            return "對沖避險"
        if fo > 0 and cd > 0:
            return "趨勢偏多"
        if fo < 0 and cd < 0 and pd < 0:
            return "趨勢偏空"
        if fo > 0 and (cd < 0 or pd < 0):
            return "分歧"
        return "分歧"
    _mx_rows = []
    for k_spot, k_fx, zh in (("foreign", "foreign", "外資"),
                             ("trust", "investment_trust", "投信"),
                             ("dealer", "dealer", "自營商")):
        _dd = {"spot": inst.get(k_spot),
               "foi": (_foi.get(k_fx) or {}).get("net"),
               "fday": (_ftr.get(("day", k_fx)) or {}).get("net"),
               "fnight": (_ftr.get(("night", k_fx)) or {}).get("net"),
               "oday": (_otr.get(("day", k_fx)) or {}).get("net"),
               "onight": (_otr.get(("night", k_fx)) or {}).get("net"),
               "calld": (_sp("day", k_fx) or {}).get("c_net"),
               "putd": (_sp("day", k_fx) or {}).get("p_net")}
        _mx_src = _market_combo_source_label(
            _dd["spot"], (_dd["foi"], _dd["fday"], _dd["fnight"],
                          _dd["oday"], _dd["onight"], _dd["calld"], _dd["putd"])
        )
        _mx_rows.append(
            (zh, _f1s(_dd["spot"]), _f2s(_dd["foi"]), _f2s(_dd["fday"]),
             _f2s(_dd["fnight"]), _f2s(_dd["oday"]), _f2s(_dd["onight"]),
             _mx_judge(_dd), _mx_combo(_dd), _mx_src))
    A(_tbl(_mx_rows, ("法人", "現貨買賣超(億)", "期貨OI淨(口)", "期貨日淨", "期貨夜淨",
                      "選擇權日淨", "選擇權夜淨", "判定", "期選組合", "資料來源")))
    return _stamp_real_missing("\n".join(L) + "\n")

def _norm_t0_arg(s: str) -> str:
    """--t0 兼容 YYYYMMDD／YYYY-MM-DD，一律轉 ISO。純函式，可單測。
    （open.py 傳 compact，CI/人工傳 ISO，單一咽喉點收斂。）"""
    import re as _re5
    s = (s or "").strip()
    if _re5.fullmatch(r"\d{8}", s):
        return f"{s[:4]}-{s[4:6]}-{s[6:8]}"
    return s


def _should_protect_existing_data_report(data_report_exists: bool, force_rewrite: bool) -> bool:
    """An existing DATA_REPORT is itself the T0 freeze object.

    A Daily_REPORT may not exist for a T0; its absence must never disable
    protection of an already-published DATA_REPORT. Explicit --force-rewrite
    is the only opt-in to replacing existing values.
    """
    return bool(data_report_exists and not force_rewrite)


def _validate_data_report_text(text: str, t0: str) -> None:
    """Reject incomplete or mismatched reports before they can replace a published file."""
    import re

    expected_name = f"DATA_REPORT_{t0.replace('-', '')}"
    lines = text.splitlines()
    if not lines or lines[0].strip() != f"# {expected_name}":
        raise ValueError("DATA_REPORT 標題或 T0 檔名不符")
    if f"- T0 交易日期：`{t0}`" not in lines:
        raise ValueError("DATA_REPORT 缺少或不符合 T0 交易日期")
    required_sections = (
        "## 一、現貨", "## 二、重要市場", "## 三、期貨",
        "## 四、選擇權", "## 五、資料來源、時間與完整性",
        "## 六、期現選方向對照",
    )
    missing = [section for section in required_sections if section not in lines]
    if missing:
        raise ValueError("DATA_REPORT 缺少必要章節：" + "、".join(missing))
    if "\x00" in text or len(text.strip()) < 1000:
        raise ValueError("DATA_REPORT 內容為空或明顯不完整")
    _validate_market_quote_completeness(text)


def _atomic_write_data_report(out: Path, text: str, t0: str) -> None:
    """Validate a same-directory temporary file, then atomically replace the target."""
    import tempfile

    _validate_data_report_text(text, t0)
    fd, temp_name = tempfile.mkstemp(prefix=f".{out.name}.", suffix=".tmp", dir=out.parent)
    temp_path = Path(temp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        staged_text = temp_path.read_text(encoding="utf-8")
        _validate_data_report_text(staged_text, t0)
        os.replace(temp_path, out)
    except Exception:
        try:
            temp_path.unlink(missing_ok=True)
        except OSError:
            pass
        raise


def validate_data_report_file(path: str | Path) -> None:
    """Workflow-facing validation of a report using its canonical filename T0."""
    report_path = Path(path)
    match = __import__("re").fullmatch(r"DATA_REPORT_(\d{8})\.md", report_path.name)
    if not match:
        raise ValueError(f"非標準 DATA_REPORT 檔名：{report_path.name}")
    raw = match.group(1)
    t0 = f"{raw[:4]}-{raw[4:6]}-{raw[6:]}"
    _validate_data_report_text(report_path.read_text(encoding="utf-8"), t0)


def main() -> None:
    _budget.start()  # deadline from process start, incl. T0 calendar fetch
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default="", help="報告日期 YYYY-MM-DD，預設今天 (Asia/Taipei)")
    ap.add_argument("--t0", default="", help="T0 交易日期 YYYY-MM-DD，預設最近平日")
    ap.add_argument("--session", default="", choices=["日盤", "全日"],
                    help="報告時段；空白=依 t0.resolve 判定（全日查 T0+1，日盤查今天），手動 --t0 時預設全日")
    ap.add_argument("--slot", default="", choices=["morning", "evening", "weekend"],
                    help="排定班別（備援用，釘死盤別/T0 不看牆鐘；需搭配 --date 一起給）")
    ap.add_argument("--force-rewrite", action="store_true",
                    help="同 T0 重抓時強制以本次抓取覆蓋舊檔（人工指定；§16 加註記）")
    args = ap.parse_args()
    today = datetime.now(TAIPEI).date()
    report_date = args.date.strip() or today.isoformat()
    slot = (args.slot or "").strip()
    if slot and not args.date.strip():
        ap.error("--slot 需搭配 --date（排定日期）一起給，不可用今天默認")
    session = args.session.strip()
    if slot:
        from src.t0 import slot_params as _sp
        _q = _sp(slot, report_date)
        t0 = _norm_t0_arg(args.t0) or _q["t0"]
        if not session:
            session = _q["session"]
        print(f"[INFO] slot={slot} sched={report_date} → T0={t0} session={session}")
    elif _norm_t0_arg(args.t0):
        t0 = _norm_t0_arg(args.t0)
        if not session:
            session = "全日"
    else:
        from src.t0 import resolve as _resolve
        _r = _resolve()
        if not _r.get("t0"):
            raise RuntimeError("T0 自動判定未回傳有效交易日，停止產報")
        t0 = _r["t0"]
        if not session:
            session = _r["session"]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out = OUT_DIR / f"DATA_REPORT_{t0.replace('-', '')}.md"
    _t_start = time.perf_counter()
    new_text = build(report_date, t0, session=session, slot=slot)
    if args.force_rewrite:
        new_text = new_text.replace(
            "\n- 未取得欄位 (",
            "\n- 註記：--force-rewrite 明示覆蓋（人工指定）\n- 未取得欄位 (",
            1)
    if out.exists():
        protect = _should_protect_existing_data_report(out.exists(), args.force_rewrite)
        if protect:
            print("[INFO] 同 T0 保護模式：DATA_REPORT 已存在（不依賴 Daily_REPORT 是否存在）")
        else:
            print("[INFO] 同 T0 覆蓋模式：--force-rewrite 明示覆蓋")
        # 年齡門檻 T-1（交易日計，2026-12-10）：T0 之前最近一個台股交易日，
        # 由 src/t0.py 的 TWSE 休市日曆算出（load_closed 已 memoize，resolve／
        # slot_params 走過時不再發新請求）。日曆不可用時 fail-closed：
        # _prev_td=None，T-1 沿用停用，只允 T0。_LAST_CAL_ERROR 是 t0.py
        # 文件化的錯誤通道（load_closed 失敗時設值、成功／命中快取時清空），
        # 呼叫後立即讀取才可靠。
        _prev_td = None
        try:
            from src.t0 import load_closed as _lc, prev_trading_day as _ptd
            import src.t0 as _t0mod
            from datetime import date as _date
            _t0d = _date.fromisoformat(t0)
            _closed = _lc(_t0d.year)
            if not _t0mod._LAST_CAL_ERROR:
                _prev_td = _ptd(_t0d, _closed).isoformat()
        except Exception as e:  # noqa: BLE001
            print(f"[WARN] 前一交易日判定失敗，T-1 沿用停用（只允 T0）：{e}")
            _prev_td = None
        try:
            old_text = out.read_text(encoding="utf-8")
            new_text, _filled = merge_same_t0(
                old_text, new_text, session, protect=protect,
                prev_trading_day=_prev_td)
            new_text = _stamp_real_missing(new_text)
            if _filled:
                print(f"[INFO] 同 T0 保護：沿用前版 {_filled} 格有值")
            if protect and new_text == old_text:
                _validate_data_report_text(old_text, t0)
                print("[SKIP] 同 T0 保護：合併結果與前版完全相同，不寫檔（DATA sha 不變）")
                print(f"[OK] report_path={out}", flush=True)
                return
        except Exception as e:  # noqa: BLE001
            raise RuntimeError(f"同 T0 合併失敗，為保護既有報告而停止寫入：{e}") from e
    _atomic_write_data_report(out, new_text, t0)
    print(f"[TIMING] total={time.perf_counter() - _t_start:.1f}s", flush=True)
    print(f"[OK] wrote {out} (report_date={report_date}, t0={t0}, session={session})")
    print(f"[OK] report_path={out}", flush=True)

if __name__ == "__main__":
    main()

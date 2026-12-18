"""現貨 raw 採集：TWSE OpenAPI + TPEX OpenAPI 直連 (twse-proxy 以外的欄位)。

端點 (皆免 Key)：
- twtazu_od      上市漲跌家數 (整體市場/股票兩列)
- MI_MARGN       上市融資融券 (逐股加總，無日期欄，視為最新)
- TWT96U         借券可借餘額 (TWSEAvailableVolume=上市, GRETAI=上櫃)
- FMTQIK         上市成交 (依 Date=ROC日期 取列)
- tpex_mainborad_highlight  上櫃成交+漲跌 (單列，須驗 Date)
- tpex_mainboard_margin_balance  上櫃融資融券 (依 Date 過濾加總)
- tpex_margin_sbl  上櫃借券 (依 Date 過濾加總)
- 三大法人金額沿用 twse.get_institutional (RWD BFI82U，單位億元)
"""
from __future__ import annotations
import time
import requests
from datetime import datetime
from zoneinfo import ZoneInfo
from src.utils import HEADERS
from src import budget as _budget

TWSE_API = "https://openapi.twse.com.tw/v1"
TPEX_API = "https://www.tpex.org.tw/openapi/v1"
RAW_SOURCE_TIMEOUT = 20
SBL_SOURCE_TIMEOUT = 15
BREADTH_SOURCE_TIMEOUT = 15
# TPEx www endpoints (highlight / st41 / margin sbl) have shown transient
# unresponsiveness windows; give them a bounded retry policy so a brief
# hiccup does not blank all OTC fields. TPEx answers in <1s when healthy,
# so 10s per attempt is already generous. Budget vs the 3-minute cap on
# total daily-data runtime (normal fetch ~1 minute). If TPEx www is down
# outright, the stages stack up sequentially, so every stage is capped:
# - highlight: 3 attempts * 10s + 2s + 5s backoff = 37s worst case.
# - st41 (sequential backup after highlight), sbl (thread pool parallel
#   to the TWSE SBL fetches) and margin (fallback only) get one retry:
#   2 * 10s + 2s = 22s worst case each.
# TPEx OpenAPI (tpex_mainborad_highlight / tpex_margin_sbl) is a second,
# independent-enough path: on 2026-12-12 it answered while every www
# endpoint timed out. It is latest-trading-day only, so callers must
# strictly verify Date == T0 and reject mismatches (historical re-runs).
# OpenAPI stages get the backup budget (22s worst each) and stack as:
# - breadth/turnover: www highlight 37s -> OpenAPI highlight 22s ->
#   st41 22s ONLY when OpenAPI answered with a wrong date (historical
#   re-run); if OpenAPI fetch itself fails, st41 is skipped because a
#   TPEx-wide outage makes another www attempt a poor budget spend.
# - SBL: pool stage (parallel) -> OpenAPI sbl 22s only if S47 missing.
# Worst sequential TPEx timeout stacking: 37 + 22 + 22 (breadth chain,
# date-mismatch path) + 22 (OpenAPI sbl) = 103s; the pure-outage path
# (OpenAPI fetch fails, st41 skipped) is 37 + 22 + 22 = 81s. On top of
# the ~1-minute normal fetch both stay under the 3-minute cap.
# After the bounded attempts, fields stay honest unavailable.
TPEX_WWW_TIMEOUT = 10
TPEX_WWW_RETRIES = 2  # highlight: retries after first attempt (3 total)
TPEX_BACKUP_RETRIES = 1  # st41 / sbl / margin: reduced budget, see above
RETRY_BACKOFF_SECONDS = (2, 5)

def _num(v):
    if v is None:
        return None
    s = str(v).replace(",", "").replace("%", "").replace("－", "-").replace("—", "-").strip()
    if s in {"", "--", "---", "N/A", "null", "None", "除息", "-"}:
        return None
    try:
        return float(s)
    except ValueError:
        return None

def _complete_row_sum(rows: list[dict], field: str):
    """Sum a field only when every eligible source row contains a valid value."""
    if not rows:
        return None
    values = [_num(row.get(field)) for row in rows]
    if any(value is None for value in values):
        return None
    return sum(values)

def _complete_row_delta(rows: list[dict], positive_field: str, negative_field: str):
    """Sum positive minus negative flows only when both fields are complete per row."""
    if not rows:
        return None
    positive = [_num(row.get(positive_field)) for row in rows]
    negative = [_num(row.get(negative_field)) for row in rows]
    if any(value is None for value in positive + negative):
        return None
    return sum(positive) - sum(negative)

def _get_json(url: str, timeout: int = RAW_SOURCE_TIMEOUT, retries: int = 0):
    """Fetch JSON with an opt-in bounded retry for transient exchange failures."""
    last_error = None
    for attempt in range(max(0, retries) + 1):
        try:
            r = requests.get(url, headers={**HEADERS, "accept": "application/json"},
                             timeout=_budget.require(timeout, tier=0, label='spot_raw'))
            r.raise_for_status()
            return r.json()
        except Exception as exc:  # noqa: BLE001
            last_error = exc
            if attempt < max(0, retries):
                print(f"[WARN] raw fetch retry {attempt + 1}/{retries} {url}: {exc}")
                time.sleep(RETRY_BACKOFF_SECONDS[min(attempt, len(RETRY_BACKOFF_SECONDS) - 1)])
    print(f"[WARN] raw fetch failed {url}: {last_error}")
    return None

def _tpex_payload_shape(payload):
    """Return bounded structural diagnostics without dumping a full market payload."""
    if not isinstance(payload, dict):
        return {"type": type(payload).__name__}
    tables = payload.get("tables")
    result = {
        "type": "dict",
        "top_keys": list(payload)[:16],
        "date": payload.get("date"),
        "stat": payload.get("stat"),
        "tables_type": type(tables).__name__,
    }
    if isinstance(tables, list):
        result["tables_count"] = len(tables)
        if tables and isinstance(tables[0], dict):
            table = tables[0]
            result["table0_keys"] = list(table)[:16]
            fields = table.get("fields") or table.get("field") or table.get("columns")
            rows = table.get("data") or table.get("rows") or table.get("aaData")
            result["table0_fields"] = fields[:40] if isinstance(fields, list) else type(fields).__name__
            result["table0_rows_type"] = type(rows).__name__
            result["table0_rows_count"] = len(rows) if isinstance(rows, list) else None
            result["table0_first_row"] = rows[0] if isinstance(rows, list) and rows else None
        elif tables:
            result["table0_type"] = type(tables[0]).__name__
            result["table0_preview"] = str(tables[0])[:500]
    elif isinstance(tables, dict):
        result["tables_keys"] = list(tables)[:20]
    return result

def roc8(iso_date: str) -> str:
    """2026-09-15 -> 1150915。"""
    y, m, d = iso_date.split("-")
    return f"{int(y) - 1911}{m}{d}"

# ---------- 上市漲跌 (備援 twse-proxy) ----------

def listed_breadth_raw(date8: str, timeout: int = BREADTH_SOURCE_TIMEOUT) -> dict:
    out = {"up": None, "down": None, "flat": None, "limit_up": None, "limit_down": None, "date_ok": False}
    j = _get_json(f"{TWSE_API}/exchangeReport/twtazu_od?date={date8}", timeout=timeout, retries=1)
    if not isinstance(j, list):
        return out
    for row in j:
        if row.get("類型") == "股票":
            out = {"up": _num(row.get("上漲")), "down": _num(row.get("下跌")),
                   "flat": _num(row.get("持平")), "limit_up": _num(row.get("漲停")),
                   "limit_down": _num(row.get("跌停")),
                   "date_ok": _roc(row.get("出表日期", "")) == _roc8_from_date8(date8)}
    return out

def _roc(s: str) -> str:
    s = str(s).strip()
    if len(s) == 7 and s[:3].isdigit():
        return f"{int(s[:3]) + 1911:04d}{s[3:]}"
    return s.replace("-", "")

def _roc8_from_date8(date8: str) -> str:
    return f"{int(date8[:4]) - 1911}{date8[4:]}" if len(date8) == 8 else date8

# ---------- 上市融資融券 ----------

def margin_tw() -> dict:
    """合計單位：張。增減 = 買進-賣出。"""
    j = _get_json(f"{TWSE_API}/exchangeReport/MI_MARGN")
    out = {"bal": None, "chg": None, "sbal": None, "schg": None}
    if not isinstance(j, list):
        return out
    fields = ("融資今日餘額", "融資買進", "融資賣出",
              "融券今日餘額", "融券買進", "融券賣出")
    rows = [row for row in j if isinstance(row, dict)
            and any(_num(row.get(field)) is not None for field in fields)]
    if rows:
        out = {
            "bal": _complete_row_sum(rows, "融資今日餘額"),
            "chg": _complete_row_delta(rows, "融資買進", "融資賣出"),
            "sbal": _complete_row_sum(rows, "融券今日餘額"),
            "schg": _complete_row_delta(rows, "融券賣出", "融券買進"),
        }
    return out

# ---------- 借券 ----------

def sbl_tw() -> dict:
    """TWT96U 可借餘額加總。單位：股數 (API 原值)。"""
    j = _get_json(f"{TWSE_API}/SBL/TWT96U")
    out = {"tw": None, "otc": None}
    if not isinstance(j, list):
        return out
    tw = otc = 0.0
    has = False
    for row in j:
        a, b = _num(row.get("TWSEAvailableVolume")), _num(row.get("GRETAIAvailableVolume"))
        if a is not None or b is not None:
            has = True
            tw += a or 0.0
            otc += b or 0.0
    if has:
        out = {"tw": tw, "otc": otc}
    return out


def _sbl_publication_metadata(date_value: str, expected_time: str, now: datetime | None = None, data_available: bool = False) -> dict:
    """Separate scheduled update and observed query time.

    TWSE/TPEX publish no production timestamp for SBL data, so no
    production_time is ever reported; the report renders that field as
    not applicable instead of inventing a timestamp.
    """
    date8 = _twse_date8(date_value)
    result = {"data_date": date8, "expected_time": expected_time, "checked_at": None, "status": "unknown"}
    if date8 is None:
        return result
    taipei = ZoneInfo("Asia/Taipei")
    current = now or datetime.now(taipei)
    if current.tzinfo is None:
        current = current.replace(tzinfo=taipei)
    else:
        current = current.astimezone(taipei)
    result["checked_at"] = current.isoformat(timespec="seconds")
    current_date = current.strftime("%Y%m%d")
    current_time = current.strftime("%H%M")
    schedule_passed = (
        current_date > date8
        or (current_date == date8 and current_time >= expected_time.replace(":", ""))
    )
    if current_date == date8 and not schedule_passed:
        result["status"] = "pending"
    elif data_available and schedule_passed:
        # Historical reports are commonly fetched after their scheduled
        # publication date; availability must not depend on querying on T0.
        result["status"] = "available_after_schedule"
    return result

def _twse_date8(date_value: str) -> str | None:
    """Normalize an ISO (YYYY-MM-DD), AD (YYYYMMDD), or ROC (YYYMMDD) date to YYYYMMDD."""
    value = str(date_value or "").strip().replace("-", "").replace("/", "")
    if len(value) == 8 and value.isdigit():
        return value
    if len(value) == 7 and value.isdigit():
        return f"{int(value[:3]) + 1911:04d}{value[3:]}"
    return None



def _borrowed_short_field_pair(fields):
    """Resolve previous/current borrowed-short balances from unique or grouped labels."""
    names = [str(name).strip().replace(" ", "") for name in fields]
    prev_unique = ("借券賣出前日餘額", "前日借券賣出餘額股數", "借券前日餘額")
    curr_unique = ("借券賣出當日餘額", "本日借券賣出餘額股數", "借券當日餘額")
    prev_idx = next((names.index(name) for name in prev_unique if name in names), None)
    curr_idx = next((names.index(name) for name in curr_unique if name in names), None)
    if prev_idx is not None and curr_idx is not None and prev_idx != curr_idx:
        return prev_idx, curr_idx

    prev_candidates = [i for i, name in enumerate(names) if name == "前日餘額"]
    curr_candidates = [i for i, name in enumerate(names) if name == "當日餘額"]
    marker_names = {"當日還券", "當日調整", "當日調整數額", "借券賣出當日還券", "借券賣出當日調整", "借券賣出當日調整數額"}
    marker_indices = [i for i, name in enumerate(names) if name in marker_names]
    pairs = [
        (p, q) for p in prev_candidates for q in curr_candidates
        if p < q and any(p < marker < q for marker in marker_indices)
    ]
    if not pairs:
        return None, None
    # The borrowed-short section follows the margin section; the pair that
    # encloses the SBL return/adjustment columns is the intended pair.
    return max(pairs, key=lambda pair: (pair[0], pair[1]))


def twse_twt93u_sbl(date_value: str, timeout: int = SBL_SOURCE_TIMEOUT) -> dict:
    """TWT93U 上市借券賣出餘額與當日增減；依 API fields 欄名定位，不使用固定欄位索引。

    回傳 {sale_bal, sale_chg, prev_bal, date_ok}。單位：股數 (API 原值)。
    """
    date8 = _twse_date8(date_value)
    out = {"sale_bal": None, "sale_chg": None, "prev_bal": None, "date_ok": False, "publication": _sbl_publication_metadata(date_value, "23:30")}
    if date8 is None:
        print(f"[WARN] TWT93U invalid requested date: {date_value!r}")
        return out
    url = f"https://www.twse.com.tw/rwd/zh/marginTrading/TWT93U?response=json&date={date8}"
    j = _get_json(url, timeout=timeout, retries=1)
    if not isinstance(j, dict):
        print(f"[WARN] TWT93U invalid response type: {type(j).__name__}")
        return out
    if j.get("stat") != "OK":
        print(f"[WARN] TWT93U stat not OK: {j.get('stat')!r}; date={date8}")
        return out

    actual_date = _twse_date8(j.get("date"))
    if actual_date != date8:
        print(f"[WARN] TWT93U date mismatch: requested={date8} actual={j.get('date')!r}")
        return out
    fields = j.get("fields") or []
    data = j.get("data") or []
    if not fields or not data:
        print(f"[WARN] TWT93U missing fields/data: date={date8}")
        return out

    # API field labels vary slightly between display versions; only accept explicit
    # semantic labels. Never fall back to positional indices.
    normalized = {str(name).strip().replace(" ", ""): i for i, name in enumerate(fields)}
    symbol_idx = next((normalized[name] for name in ("證券代號", "股票代號", "代號") if name in normalized), None)
    name_idx = normalized.get("名稱")
    prev_idx, bal_idx = _borrowed_short_field_pair(fields)
    sell_idx = next((normalized[k] for k in ("當日賣出", "借券賣出當日賣出") if k in normalized), None)
    return_idx = next((normalized[k] for k in ("當日還券", "借券賣出當日還券") if k in normalized), None)
    adjust_idx = next((normalized[k] for k in ("當日調整", "當日調整數額", "借券賣出當日調整", "借券賣出當日調整數額") if k in normalized), None)
    if symbol_idx is None or prev_idx is None or bal_idx is None or sell_idx is None or return_idx is None or adjust_idx is None:
        print(f"[WARN] TWT93U required lending fields absent: fields={fields!r}")
        return out

    # Use the official final "合計" row only. Individual securities are detail rows
    # and must never be summed together with (or instead of) the market aggregate.
    total_row = next((
        row for row in reversed(data)
        if isinstance(row, (list, tuple))
        and max(symbol_idx, prev_idx, sell_idx, return_idx, adjust_idx, bal_idx) < len(row)
        and (
            str(row[symbol_idx] or "").strip() == "合計"
            or (name_idx is not None and str(row[name_idx] or "").strip() == "合計")
        )
    ), None)
    if total_row is None:
        print(f"[WARN] TWT93U official 合計 row absent: date={date8}")
        return out

    prev = _num(total_row[prev_idx])
    sold = _num(total_row[sell_idx])
    returned = _num(total_row[return_idx])
    adjusted = _num(total_row[adjust_idx])
    bal = _num(total_row[bal_idx])
    if any(value is None for value in (prev, sold, returned, adjusted, bal)):
        print(f"[WARN] TWT93U official 合計 row contains invalid values: date={date8} row={total_row!r}")
        return out
    if abs((prev + sold - returned + adjusted) - bal) > 1e-6:
        print(f"[WARN] TWT93U official 合計 row roll-forward mismatch: date={date8}")
        return out

    print(f"[INFO] TWT93U official 合計 row accepted date={date8}")
    return {
        "sale_bal": bal,
        "sale_chg": bal - prev,
        "prev_bal": prev,
        "date_ok": True,
        "publication": _sbl_publication_metadata(date_value, "23:30", data_available=True),
    }

def twse_twt72u_sbl(date_value: str, timeout: int = SBL_SOURCE_TIMEOUT) -> dict:
    """TWT72U（SLBNLB）借券餘額；直接採用「整體市場」合計列。"""
    date8 = _twse_date8(date_value)
    out = {"bal": None, "prev_bal": None, "chg": None, "date_ok": False}
    if date8 is None:
        print(f"[WARN] TWT72U invalid requested date: {date_value!r}")
        return out
    url = (
        "https://www.twse.com.tw/rwd/zh/lending/TWT72U"
        f"?response=json&date={date8}"
    )
    j = _get_json(url, timeout=timeout, retries=1)
    if not isinstance(j, dict) or j.get("stat") != "OK":
        print(f"[WARN] TWT72U stat/type not OK: {j.get('stat') if isinstance(j, dict) else type(j).__name__!r}")
        return out

    actual_date = _twse_date8(j.get("date"))
    if actual_date != date8:
        print(f"[WARN] TWT72U date mismatch: requested={date8} actual={j.get('date')!r}")
        return out
    fields = j.get("fields") or []
    data = j.get("data") or []
    normalized = {str(name).strip().replace(" ", ""): i for i, name in enumerate(fields)}
    symbol_idx = next((normalized[k] for k in ("證券代號", "股票代號", "代號") if k in normalized), None)
    prev_idx = next((normalized[k] for k in ("前日借券餘額(1)股", "昨日借券餘額(股數)") if k in normalized), None)
    borrow_idx = next((normalized[k] for k in ("本日異動股借券(2)", "今日新增借券股數") if k in normalized), None)
    return_idx = next((normalized[k] for k in ("本日異動股還券(3)", "今日還券了結股數") if k in normalized), None)
    bal_idx = next((normalized[k] for k in ("本日借券餘額股(4)=(1)+(2)-(3)", "今日借券餘額(股數)") if k in normalized), None)
    market_idx = normalized.get("市場別")
    if symbol_idx is None or prev_idx is None or borrow_idx is None or return_idx is None or bal_idx is None or market_idx is None or not data:
        print(f"[WARN] TWT72U required fields/data absent: fields={fields!r}")
        return out

    # The official "整體市場" 合計 row is the all-market source of truth.
    # Do not reconstruct it by adding individual securities or market subtotals.
    overall_row = next((
        row for row in reversed(data)
        if isinstance(row, (list, tuple))
        and max(symbol_idx, prev_idx, borrow_idx, return_idx, bal_idx, market_idx) < len(row)
        and str(row[market_idx] or "").strip() == "整體市場"
    ), None)
    if overall_row is None:
        print(f"[WARN] TWT72U 整體市場合計 row absent: date={date8}")
        return out

    total_prev = _num(overall_row[prev_idx])
    borrowed = _num(overall_row[borrow_idx])
    returned = _num(overall_row[return_idx])
    total_bal = _num(overall_row[bal_idx])
    if any(value is None for value in (total_prev, borrowed, returned, total_bal)):
        print(f"[WARN] TWT72U 整體市場合計 row contains invalid values: date={date8}")
        return out
    if abs((total_prev + borrowed - returned) - total_bal) > 1e-6:
        print(f"[WARN] TWT72U 整體市場合計 row roll-forward mismatch: date={date8}")
        return out

    print(f"[INFO] TWT72U official 整體市場合計 row accepted date={date8}")
    return {
        "bal": total_bal,
        "prev_bal": total_prev,
        "chg": total_bal - total_prev,
        "date_ok": True,
    }


# ---------- 上市成交 ----------

def turnover_tw(roc: str) -> float | None:
    """FMTQIK 依 Date 取 TradeValue (元)。"""
    j = _get_json(f"{TWSE_API}/exchangeReport/FMTQIK")
    if not isinstance(j, list):
        return None
    for row in j:
        if str(row.get("Date", "")) == roc:
            return _num(row.get("TradeValue"))
    return None

# ---------- 上櫃 ----------

def _tpex_first_table(payload: dict):
    tables = payload.get("tables") if isinstance(payload, dict) else None
    if not isinstance(tables, list) or not tables or not isinstance(tables[0], dict):
        return None
    return tables[0]


def _tpex_row_value(fields: list, row: list, field_name: str):
    """Read a TPEx table cell by its published field name, never by assumed position."""
    try:
        index = fields.index(field_name)
    except (ValueError, AttributeError):
        return None
    if not isinstance(row, (list, tuple)) or index >= len(row):
        return None
    return row[index]


def tpex_highlight(roc: str) -> dict:
    """Parse TPEx historical highlight_result.php tables schema for an exact ROC date."""
    out = {"row": None, "date_ok": False}
    if len(roc) != 7 or not roc.isdigit():
        print(f"[WARN] TPEx historical highlight invalid ROC date: {roc}")
        return out

    roc_date = f"{roc[:3]}/{roc[3:5]}/{roc[5:7]}"
    url = (
        "https://www.tpex.org.tw/web/stock/aftertrading/market_highlight/"
        f"highlight_result.php?l=zh-tw&o=json&d={roc_date}"
    )
    payload = _get_json(url, timeout=TPEX_WWW_TIMEOUT, retries=TPEX_WWW_RETRIES)
    table = _tpex_first_table(payload)
    actual_date = str(payload.get("date", "")).replace("/", "") if isinstance(payload, dict) else ""
    expected_gregorian = f"{int(roc[:3]) + 1911}{roc[3:]}"
    fields = table.get("fields") if table else None
    rows = table.get("data") if table else None
    print(
        f"[INFO] TPEx historical highlight: requested_roc={roc}, "
        f"expected_gregorian={expected_gregorian}, actual={actual_date or 'missing'}, "
        f"fields={len(fields) if isinstance(fields, list) else 'missing'}, "
        f"rows={len(rows) if isinstance(rows, list) else 'missing'}"
    )
    if actual_date != expected_gregorian or not isinstance(fields, list) or not isinstance(rows, list) or not rows:
        print(
            f"[WARN] TPEx historical highlight date/schema rejected: "
            f"requested_roc={roc}, expected_gregorian={expected_gregorian}, actual={actual_date}"
        )
        return out

    source_row = rows[0]
    mapping = {
        "PriceRiseCompanyNumbers": "上漲家數",
        "PriceDeclineCompanyNumbers": "下跌家數",
        "PriceFlatCompanyNumbers": "平盤家數",
        "LimitUpCompanyNumbers": "漲停家數",
        "LimitDownCompanyNumbers": "跌停家數",
        "DailyTradingValue": "本日總成交值(佰萬元)",
    }
    row = {"Date": actual_date}
    for target, source in mapping.items():
        row[target] = _tpex_row_value(fields, source_row, source)
    missing = [key for key in mapping if _num(row.get(key)) is None]
    if missing:
        print(f"[WARN] TPEx historical highlight fields missing/invalid: {missing}")
        return out
    print(f"[INFO] TPEx historical highlight accepted date={roc}")
    return {"row": row, "date_ok": True}


# OpenAPI highlight row keys are identical to the www highlight mapping
# targets, so both sources feed spot.py through the same row shape.
_TPEX_HIGHLIGHT_FIELDS = (
    "PriceRiseCompanyNumbers",
    "PriceDeclineCompanyNumbers",
    "PriceFlatCompanyNumbers",
    "LimitUpCompanyNumbers",
    "LimitDownCompanyNumbers",
    "DailyTradingValue",
)


def tpex_highlight_openapi(roc: str) -> dict:
    """TPEx OpenAPI 上櫃市場現況備援 (tpex_mainborad_highlight; 官方拼字即 mainborad)。

    OpenAPI 只回最新交易日單列、忽略日期參數，因此嚴格驗證 Date == roc：
    歷史重跑時日期不符必須拒絕，絕不以非 T0 資料充數。
    回傳 {"row", "date_ok", "status"}，row 形狀與 tpex_highlight 相同
    (Date 為西元 YYYYMMDD，DailyTradingValue 單位佰萬元)。status:
    - "ok": row 已接受
    - "date_mismatch": 端點有回應但最新交易日非 roc；呼叫端可再試
      精確日期備援 (st41)
    - "failed": 無可用回應 (逾時/HTTP/格式)；呼叫端不應再燒 TPEx 預算
    """
    out = {"row": None, "date_ok": False, "status": "failed"}
    if len(roc) != 7 or not roc.isdigit():
        print(f"[WARN] TPEx OpenAPI highlight invalid ROC date: {roc}")
        return out

    payload = _get_json(
        f"{TPEX_API}/tpex_mainborad_highlight",
        timeout=TPEX_WWW_TIMEOUT, retries=TPEX_BACKUP_RETRIES,
    )
    if not isinstance(payload, list) or not payload or not isinstance(payload[0], dict):
        print(f"[WARN] TPEx OpenAPI highlight invalid payload type: {type(payload).__name__}")
        return out
    source_row = payload[0]
    actual_roc = str(source_row.get("Date", "")).strip()
    if len(actual_roc) != 7 or not actual_roc.isdigit():
        print(f"[WARN] TPEx OpenAPI highlight malformed Date: {source_row.get('Date')!r}")
        return out
    if actual_roc != roc:
        print(
            f"[WARN] TPEx OpenAPI highlight date mismatch: "
            f"requested_roc={roc}, actual_roc={actual_roc} (latest-day only endpoint)"
        )
        return {"row": None, "date_ok": False, "status": "date_mismatch"}

    row = {"Date": f"{int(roc[:3]) + 1911}{roc[3:]}"}
    for field in _TPEX_HIGHLIGHT_FIELDS:
        row[field] = source_row.get(field)
    missing = [field for field in _TPEX_HIGHLIGHT_FIELDS if _num(row.get(field)) is None]
    if missing:
        print(f"[WARN] TPEx OpenAPI highlight fields missing/invalid: {missing}")
        return out
    print(f"[INFO] TPEx OpenAPI highlight accepted date={roc}")
    return {"row": row, "date_ok": True, "status": "ok"}


def tpex_turnover_st41(roc: str) -> dict:
    """Parse TPEx monthly st41 tables and find the exact date; source amount is thousand NTD."""
    out = {"value": None, "date_ok": False}
    if len(roc) != 7 or not roc.isdigit():
        print(f"[WARN] TPEx st41 invalid ROC date: {roc}")
        return out

    month = f"{roc[:3]}/{roc[3:5]}"
    target = f"{roc[:3]}/{roc[3:5]}/{roc[5:7]}"
    url = (
        "https://www.tpex.org.tw/web/stock/aftertrading/daily_trading_index/"
        f"st41_result.php?l=zh-tw&d={month}&s=0,asc,0&o=json"
    )
    payload = _get_json(url, timeout=TPEX_WWW_TIMEOUT, retries=TPEX_BACKUP_RETRIES)
    table = _tpex_first_table(payload)
    fields = table.get("fields") if table else None
    rows = table.get("data") if table else None
    print(
        f"[INFO] TPEx st41: requested={target}, "
        f"table_date={payload.get('date', 'missing') if isinstance(payload, dict) else 'missing'}, "
        f"fields={len(fields) if isinstance(fields, list) else 'missing'}, "
        f"rows={len(rows) if isinstance(rows, list) else 'missing'}"
    )
    if not isinstance(fields, list) or not isinstance(rows, list):
        print(f"[WARN] TPEx st41 tables schema missing: requested={target}")
        return out

    for source_row in rows:
        row_date = str(_tpex_row_value(fields, source_row, "日期") or "").strip().replace("/", "")
        if row_date != roc:
            continue
        value = _num(_tpex_row_value(fields, source_row, "金額（仟元）"))
        if value is None:
            print(f"[WARN] TPEx st41 amount invalid for exact date={target}")
            return out
        print(f"[INFO] TPEx st41 turnover accepted date={roc}; raw_value_thousand_ntd={value}")
        return {"value": value, "date_ok": True}

    print(f"[WARN] TPEx st41 exact date not found: requested={target}")
    return out

def tpex_margin(roc: str) -> dict:
    out = {"bal": None, "chg": None, "sbal": None, "schg": None, "date_ok": False}
    j = _get_json(f"{TPEX_API}/tpex_mainboard_margin_balance", timeout=TPEX_WWW_TIMEOUT, retries=TPEX_BACKUP_RETRIES)
    if not isinstance(j, list):
        return out
    fields = ("MarginPurchaseBalance", "MarginPurchase", "MarginSales",
              "ShortSaleBalance", "ShortSale", "ShortConvering")
    rows = [row for row in j if isinstance(row, dict)
            and str(row.get("Date", "")) == roc
            and any(_num(row.get(field)) is not None for field in fields)]
    if rows:
        out = {
            "bal": _complete_row_sum(rows, "MarginPurchaseBalance"),
            "chg": _complete_row_delta(rows, "MarginPurchase", "MarginSales"),
            "sbal": _complete_row_sum(rows, "ShortSaleBalance"),
            "schg": _complete_row_delta(rows, "ShortSale", "ShortConvering"),
            "date_ok": True,
        }
    return out

def tpex_sbl(roc: str, timeout: int = TPEX_WWW_TIMEOUT) -> dict:
    """TPEx 官方信用額度總量管制餘額：依 S47 欄名取借券賣出前日／當日餘額。"""
    out = {"bal": None, "sale_bal": None, "sale_chg": None, "date_ok": False, "publication": _sbl_publication_metadata(roc, "22:30")}
    date8 = _twse_date8(roc)
    if date8 is None:
        print(f"[WARN] TPEX margin_sbl invalid requested date: {roc!r}")
        return out
    date_iso = f"{date8[:4]}/{date8[4:6]}/{date8[6:8]}"
    url = f"https://www.tpex.org.tw/www/zh-tw/margin/sbl?response=json&date={date_iso}"
    j = _get_json(url, timeout=timeout, retries=TPEX_BACKUP_RETRIES)
    if not isinstance(j, dict):
        print(f"[WARN] TPEX margin_sbl invalid response type: {type(j).__name__}")
        return out
    tables = j.get("tables") or []
    table = next((t for t in tables if isinstance(t, dict) and isinstance(t.get("fields"), list) and isinstance(t.get("data"), list)), None)
    if table is None:
        print(f"[WARN] TPEX margin_sbl missing tables/fields/data: keys={list(j)[:10]}")
        return out
    actual = _twse_date8(table.get("date") or j.get("date"))
    if actual != date8:
        print(f"[WARN] TPEX margin_sbl date mismatch: requested={date8} actual={table.get('date') or j.get('date')!r}")
        return out
    fields = table["fields"]
    data = table["data"]
    normalized = {str(name).strip().replace(" ", ""): i for i, name in enumerate(fields)}
    symbol_idx = next((normalized[k] for k in ("股票代號", "證券代號", "代號") if k in normalized), None)
    prev_idx, bal_idx = _borrowed_short_field_pair(fields)
    sell_idx = next((normalized[k] for k in ("當日賣出", "借券賣出當日賣出") if k in normalized), None)
    return_idx = next((normalized[k] for k in ("當日還券", "借券賣出當日還券") if k in normalized), None)
    adjust_idx = next((normalized[k] for k in ("當日調整數額", "當日調整", "借券賣出當日調整", "借券賣出當日調整數額") if k in normalized), None)
    if symbol_idx is None or prev_idx is None or bal_idx is None or sell_idx is None or return_idx is None or adjust_idx is None:
        print(f"[WARN] TPEX margin_sbl required S47 fields absent: fields={fields!r}")
        return out
    import re
    total_prev = total_bal = 0.0
    parsed = invalid = 0
    for row in data:
        # A structurally malformed row cannot safely be classified as a non-stock
        # summary row, so reject the market aggregate instead of silently skipping it.
        if not isinstance(row, (list, tuple)) or max(symbol_idx, prev_idx, sell_idx, return_idx, adjust_idx, bal_idx) >= len(row):
            invalid += 1
            continue
        code = str(row[symbol_idx] or "").strip().upper()
        if not re.fullmatch(r"[0-9A-Z]{4,6}", code):
            continue
        prev = _num(row[prev_idx])
        sold = _num(row[sell_idx])
        returned = _num(row[return_idx])
        adjusted = _num(row[adjust_idx])
        bal = _num(row[bal_idx])
        if prev is None or sold is None or returned is None or adjusted is None or bal is None or abs((prev + sold - returned + adjusted) - bal) > 1e-6:
            invalid += 1
            continue
        total_prev += prev
        total_bal += bal
        parsed += 1
    if not parsed or invalid:
        print(f"[WARN] TPEX margin_sbl rejected incomplete stock rows: date={date8} parsed={parsed} total={len(data)} invalid={invalid}")
        return out
    print(f"[INFO] TPEX margin_sbl parsed rows={parsed}/{len(data)} date={date8}")
    return {"bal": None, "sale_bal": total_bal, "sale_chg": total_bal - total_prev, "date_ok": True, "publication": _sbl_publication_metadata(roc, "22:30", data_available=True)}


def tpex_sbl_openapi(roc: str) -> dict:
    """TPEx OpenAPI tpex_margin_sbl 上櫃借券賣出備援 (最新交易日逐股列)。

    回傳形狀與 tpex_sbl 相同，另加 "status" ("ok" / "date_mismatch" /
    "failed"，語意同 tpex_highlight_openapi)。OpenAPI 只回最新交易日，
    嚴格驗證每列 Date == roc；逐股恆等式 前日+賣出-還券+調整=當日餘額
    與完整性規則同 S47：任一股票列畸形或恆等式不符即拒絕整個加總。
    單位：股數 (API 原值)。
    """
    out = {"bal": None, "sale_bal": None, "sale_chg": None, "date_ok": False,
           "status": "failed", "publication": _sbl_publication_metadata(roc, "22:30")}
    if len(roc) != 7 or not roc.isdigit():
        print(f"[WARN] TPEX OpenAPI margin_sbl invalid ROC date: {roc!r}")
        return out

    payload = _get_json(
        f"{TPEX_API}/tpex_margin_sbl",
        timeout=TPEX_WWW_TIMEOUT, retries=TPEX_BACKUP_RETRIES,
    )
    if not isinstance(payload, list) or not payload:
        print(f"[WARN] TPEX OpenAPI margin_sbl invalid payload type: {type(payload).__name__}")
        return out

    dates = [str(row.get("Date", "")).strip() if isinstance(row, dict) else ""
             for row in payload]
    if any(len(d) != 7 or not d.isdigit() for d in dates):
        print("[WARN] TPEX OpenAPI margin_sbl malformed row Date values")
        return out
    if any(d != roc for d in dates):
        print(
            f"[WARN] TPEX OpenAPI margin_sbl date mismatch: "
            f"requested_roc={roc}, actual_roc={sorted(set(dates))} (latest-day only endpoint)"
        )
        return {**out, "status": "date_mismatch"}

    import re
    total_prev = total_bal = 0.0
    parsed = invalid = 0
    for row in payload:
        code = str(row.get("SecuritiesCompanyCode") or "").strip().upper()
        if not re.fullmatch(r"[0-9A-Z]{4,6}", code):
            # Summary/non-stock rows are excluded, same rule as S47.
            continue
        prev = _num(row.get("SecuritiesBorrowingBalancePreviousDay"))
        sold = _num(row.get("SecuritiesBorrowingSale"))
        returned = _num(row.get("SecuritiesBorrowingReturn"))
        adjusted = _num(row.get("SecuritiesBorrowingAdjustment"))
        bal = _num(row.get("SecuritiesBorrowingBalanceOfTheMarketDay"))
        if prev is None or sold is None or returned is None or adjusted is None or bal is None \
                or abs((prev + sold - returned + adjusted) - bal) > 1e-6:
            invalid += 1
            continue
        total_prev += prev
        total_bal += bal
        parsed += 1
    if not parsed or invalid:
        print(f"[WARN] TPEX OpenAPI margin_sbl rejected incomplete stock rows: date={roc} parsed={parsed} total={len(payload)} invalid={invalid}")
        return out
    print(f"[INFO] TPEX OpenAPI margin_sbl parsed rows={parsed}/{len(payload)} date={roc}")
    return {"bal": None, "sale_bal": total_bal, "sale_chg": total_bal - total_prev,
            "date_ok": True, "status": "ok",
            "publication": _sbl_publication_metadata(roc, "22:30", data_available=True)}

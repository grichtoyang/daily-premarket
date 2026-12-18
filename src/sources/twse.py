"""TWSE 證交所：加權指數 (OpenAPI) + 三大法人 (RWD JSON)，免 Key。"""
from __future__ import annotations
from datetime import datetime
import math
import re
from src.utils import fetch_with_retry as _fetch
from src import budget as _budget

MI_INDEX_URL = "https://openapi.twse.com.tw/v1/exchangeReport/MI_INDEX"
BFI82U_URL = "https://www.twse.com.tw/rwd/zh/fund/BFI82U"
TWSE_PROXY = "https://twse-proxy.grichtoyang.workers.dev"

def _normalize_date8(value) -> str:
    """Normalize Gregorian YYYYMMDD/ISO or ROC YYY/MM/DD dates to YYYYMMDD."""
    digits = re.sub(r"\D", "", str(value or ""))
    if len(digits) == 8:
        return digits
    if len(digits) == 7:
        try:
            return f"{int(digits[:3]) + 1911:04d}{digits[3:]}"
        except ValueError:
            return ""
    return ""


def _proxy_institutional(date8: str) -> dict | None:
    """twse-proxy /institutional (V1.1+)。未部署/失敗回 None，由呼叫端走 RWD 備援。"""
    import os
    base = os.getenv("TWSE_PROXY_BASE_URL", TWSE_PROXY).rstrip("/")
    try:
        import requests
        from src.utils import HEADERS
        r = requests.get(f"{base}/institutional", params={"date": date8},
                         headers={**HEADERS, "accept": "application/json"},
                         timeout=_budget.require(20, tier=0, label='twse_institutional'))
        if r.status_code != 200:
            return None
        j = r.json()
        if not isinstance(j, dict) or j.get("ok") is not True:
            return None
        d = j.get("data") or {}
        requested_date = _normalize_date8(date8)
        actual_date = _normalize_date8(j.get("actual_date"))
        required = (d.get("foreign"), d.get("investment_trust"),
                    d.get("dealer"), d.get("total"))
        if (any(value is None for value in required) or not requested_date or not actual_date
                or actual_date != requested_date or j.get("date_mismatch") is True):
            return None
        return {"date": actual_date, "foreign": d.get("foreign"),
                "trust": d.get("investment_trust"), "dealer": d.get("dealer"),
                "total": d.get("total"), "via": "proxy"}
    except Exception as e:  # noqa: BLE001
        print(f"[INFO] twse-proxy institutional 不可用，改 RWD 備援：{e}")
        return None

def get_taiex() -> dict:
    """回傳 {date, close, change_sign, change_pts, pct}，失敗回 {}。"""
    r = _fetch(MI_INDEX_URL)
    if r is None:
        return {}
    try:
        data = r.json()
        # TAIEX 本體 = 發行量加權股價指數
        rows = [d for d in data if d.get("指數") == "發行量加權股價指數"]
        if not rows:
            # 退路：找名稱含加權的第一筆
            rows = [d for d in data if "加權" in str(d.get("指數", ""))]
        if not rows:
            return {}
        rows = sorted(rows, key=lambda x: x.get("日期", ""))
        row = rows[-1]
        return {
            "date": row.get("日期", ""),
            "close": row.get("收盤指數", ""),
            "change_sign": row.get("漲跌", ""),
            "change_pts": row.get("漲跌點數", ""),
            "pct": row.get("漲跌百分比", ""),
            "raw": row,
        }
    except Exception as e:  # noqa: BLE001
        print(f"[WARN] TWSE MI_INDEX parse failed: {e}")
        return {}

def get_institutional(query_date: str = "") -> dict:
    """三大法人買賣超 (億元)。Proxy 優先 (/institutional, V1.1+)，RWD BFI82U 備援。
    query_date 格式 yyyymmdd，空字串=最新。回傳 {date, foreign, trust, dealer, total, via}。"""
    if query_date:
        proxy = _proxy_institutional(query_date)
        if proxy is not None:
            return proxy
    params = {}
    if query_date:
        # BFI82U 日報表使用 dayDate + type=day；date 參數會被忽略，
        # 導致 API 回傳最新日期而非要求的歷史交易日。
        params = {"dayDate": query_date, "type": "day", "response": "json"}
    r = _fetch(BFI82U_URL, params=params or None)
    if r is None:
        return {}
    try:
        j = r.json()
        if j.get("stat") != "OK":
            print(f"[WARN] BFI82U stat={j.get('stat')}")
            return {}
        # fields: 證券商..., data rows: 自營商/投信/外資...
        date = _normalize_date8(j.get("date"))
        requested_date = _normalize_date8(query_date) if query_date else ""
        if query_date and (not date or not requested_date or date != requested_date):
            print(f"[WARN] BFI82U date mismatch: requested={requested_date or query_date}, actual={date or 'missing'}")
            return {}
        # 與 Worker V1.2 /institutional 保持相同口徑：
        # 外資(含外資自營商)、投信、自營商(自行買賣+避險)分別加總；
        # 合計一律由三類法人相加，不採用上游「合計」列。
        foreign = trust = dealer_own = dealer_hedge = None
        for row in j.get("data", []):
            if not isinstance(row, (list, tuple)) or len(row) < 4:
                continue
            name = str(row[0] or "")
            try:
                raw_value = float(str(row[3]).replace(",", ""))
                if not math.isfinite(raw_value):
                    continue
                val_yi = raw_value / 1e8
            except (TypeError, ValueError):
                continue
            if "外資自營商" in name or "外資" in name:
                foreign = val_yi if foreign is None else foreign + val_yi
            elif "投信" in name:
                trust = val_yi if trust is None else trust + val_yi
            elif "自營商" in name and "避險" in name:
                dealer_hedge = val_yi if dealer_hedge is None else dealer_hedge + val_yi
            elif "自營商" in name:
                dealer_own = val_yi if dealer_own is None else dealer_own + val_yi
        dealer = (
            (dealer_own if dealer_own is not None else 0)
            + (dealer_hedge if dealer_hedge is not None else 0)
            if dealer_own is not None or dealer_hedge is not None else None
        )
        if None in (foreign, trust, dealer):
            recognized = {
                "foreign": foreign is not None,
                "trust": trust is not None,
                "dealer_own": dealer_own is not None,
                "dealer_hedge": dealer_hedge is not None,
            }
            row_names = [
                str(row[0] or "") for row in j.get("data", [])
                if isinstance(row, (list, tuple)) and row
            ]
            print(
                "[WARN] BFI82U incomplete institutional categories; "
                f"recognized={recognized}; row_names={row_names!r}; "
                "reject fallback payload"
            )
            return {}
        total = foreign + trust + dealer
        return {"date": date, "foreign": foreign, "trust": trust, "dealer": dealer, "total": total}
    except Exception as e:  # noqa: BLE001
        print(f"[WARN] TWSE BFI82U parse failed: {e}")
        return {}

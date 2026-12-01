"""TAIFEX OpenAPI 官方 (第一優先)：前十大 + P/C 歷史。

https://openapi.taifex.com.tw/v1/ (servers 欄位確認)
注意：官方端點資料落後約一日 (最新 = T-1)，取用時必須標示實際日期。
TypeOfTraders=0 (全部交易人)；999912/666666 為合計列，取指定月份列。
"""
from __future__ import annotations
import csv
import io
import requests
from src.utils import HEADERS

BASE = "https://openapi.taifex.com.tw/v1"
PROXY = "https://taifex.grichtoyang.workers.dev"
_cache: dict = {}

def _proxy_top10(kind: str, t0: str, month: str) -> dict | None:
    """Proxy 優先 (V1.2+)。kind: futures|call|put。失敗回 None，由呼叫端走官方備援。"""
    import os
    base = os.getenv("TAIFEX_PROXY_BASE_URL", PROXY).rstrip("/")
    ep = "futures-top10" if kind == "futures" else "options-top10"
    params = {"date": t0}
    if month:
        params["month"] = month
    if kind != "futures":
        params["type"] = kind
    try:
        r = requests.get(f"{base}/{ep}", params=params,
                         headers={**HEADERS, "accept": "application/json"}, timeout=30)
        if r.status_code != 200:
            return None
        j = r.json()
        if not isinstance(j, dict) or j.get("ok") is not True:
            return None
        d = j.get("data") or {}
        actual_date = _iso(j.get("date") or "")
        expected_date = _iso(t0)
        if not actual_date or actual_date != expected_date:
            print(
                f"[WARN] proxy top10 date mismatch ({kind}): "
                f"requested={expected_date or t0} actual={actual_date or 'unknown'}"
            )
            return None
        if month and str(d.get("month") or "") != str(month):
            print(
                f"[WARN] proxy top10 month mismatch ({kind}): "
                f"requested={month} actual={d.get('month') or 'unknown'}"
            )
            return None
        buy, sell = _num(d.get("buy")), _num(d.get("sell"))
        if buy is None or sell is None:
            return None
        return {"date": actual_date.replace("-", ""),
                "buy": buy, "sell": sell,
                "net": _num(d.get("net")) if d.get("net") is not None else buy - sell,
                "month": d.get("month"), "via": "proxy"}
    except Exception as e:  # noqa: BLE001
        print(f"[INFO] proxy top10 不可用 ({kind})，改官方備援：{e}")
        return None

def _get(path: str, timeout: int = 60):
    if path not in _cache:
        _cache[path] = []
        import time
        for attempt in range(2):
            r = None
            try:
                r = requests.get(BASE + path, headers={**HEADERS, "accept": "application/json"}, timeout=timeout)
                r.raise_for_status()
                try:
                    j = r.json()
                except Exception as json_error:  # noqa: BLE001
                    j = None
                    if path == "/OpenInterestOfLargeTradersOptions":
                        # TAIFEX currently serves this endpoint as CSV with an
                        # application/octet-stream content type on some responses.
                        try:
                            raw_body = getattr(r, "content", None)
                            if isinstance(raw_body, (bytes, bytearray)):
                                try:
                                    csv_text = bytes(raw_body).decode("utf-8-sig")
                                except UnicodeDecodeError:
                                    csv_text = bytes(raw_body).decode("big5")
                            else:
                                csv_text = str(r.text).lstrip("\ufeff")
                            reader = csv.DictReader(io.StringIO(csv_text))
                            aliases = {
                                "日期": "Date",
                                "契約": "Contract",
                                "交易人類別": "TypeOfTraders",
                                "買賣權": "CallPut",
                                "買賣權別": "CallPut",
                                "買權/賣權": "CallPut",
                                "到期月份(週別)": "SettlementMonth",
                                "前十大交易人買方數量": "Top10Buy",
                                "前十大交易人賣方數量": "Top10Sell",
                            }
                            csv_rows = []
                            for row in reader:
                                normalized = {}
                                for key, value in row.items():
                                    if key is None:
                                        continue
                                    header = str(key).strip().lstrip("\ufeff")
                                    cell = value.strip() if isinstance(value, str) else value
                                    normalized[header] = cell
                                    alias = aliases.get(header)
                                    if alias:
                                        normalized[alias] = cell
                                if any(value not in (None, "") for value in normalized.values()):
                                    csv_rows.append(normalized)
                            csv_rows = [
                                row for row in csv_rows
                                if any(value not in (None, "") for value in row.values())
                            ]
                            if csv_rows:
                                _cache[path] = csv_rows
                                print(
                                    "[INFO] taifex official options top10 parsed CSV "
                                    f"rows={len(csv_rows)} content_type={r.headers.get('content-type')}"
                                )
                                break
                        except Exception as csv_error:  # noqa: BLE001
                            print(
                                "[WARN] taifex official options top10 CSV parse failed "
                                f"json_error={json_error} csv_error={csv_error}"
                            )
                if isinstance(j, list) and j:
                    _cache[path] = j
                    break
                if path == "/OpenInterestOfLargeTradersOptions":
                    print(
                        "[WARN] taifex official options top10 empty response "
                        f"try={attempt + 1} http_status={r.status_code} "
                        f"content_type={r.headers.get('content-type')} "
                        f"body_length={len(r.text)}"
                    )
                time.sleep(3)
            except Exception as e:  # noqa: BLE001
                if path == "/OpenInterestOfLargeTradersOptions" and r is not None:
                    preview = " ".join(r.text[:240].split())
                    print(
                        "[WARN] taifex official options top10 response diagnostic "
                        f"try={attempt + 1} http_status={r.status_code} "
                        f"content_type={r.headers.get('content-type')} "
                        f"body_length={len(r.text)} body_preview={preview!r} error={e}"
                    )
                else:
                    print(f"[WARN] taifex official {path} failed (try {attempt + 1}): {e}")
                time.sleep(2 ** (attempt + 1))
    return _cache[path]

def _num(v):
    try:
        return float(str(v).replace(",", "")) if v not in (None, "") else None
    except (ValueError, TypeError):
        return None

def _pick(rows: list, month: str) -> dict:
    """取最新日期列；月份優先指定，無則取當日最大月份 (排除合計列)。"""
    rows = [r for r in rows if r.get("SettlementMonth") not in ("999912", "666666")]
    if not rows:
        return {}
    latest = max(r.get("Date", "") for r in rows)
    cands = [r for r in rows if r.get("Date") == latest]
    for r in cands:
        if r.get("SettlementMonth") == month:
            return r
    return max(cands, key=lambda r: r.get("SettlementMonth", ""))

def top10_fut(month: str, t0: str = "") -> dict:
    """TX 前十大 (TypeOfTraders=0)。Proxy 優先，官方備援。月份無資料時取最新日最大月份。"""
    if t0 and month:
        p = _proxy_top10("futures", t0, month)
        if p is not None:
            b, s = p["buy"], p["sell"]
            return {"date": _iso(p["date"]), "buy": b, "sell": s, "net": p["net"],
                    "month": p["month"], "via": "proxy"}
    out = {"date": None, "buy": None, "sell": None, "net": None, "month": None, "via": "official"}
    rows = [r for r in _get("/OpenInterestOfLargeTradersFutures")
            if r.get("Contract") == "TX" and r.get("TypeOfTraders") == "0"]
    r = _pick(rows, month)
    if not r:
        return out
    b, s = _num(r.get("Top10Buy")), _num(r.get("Top10Sell"))
    return {"date": _iso(r.get("Date", "")), "buy": b, "sell": s,
            "net": (b - s) if b is not None and s is not None else None,
            "month": r.get("SettlementMonth")}

def top10_opt(month: str, callput: str, t0: str = "") -> dict:
    """TXO 買權/賣權前十大。callput: '買權'/'賣權'。Proxy 優先，官方備援。"""
    out = {"date": None, "buy": None, "sell": None, "net": None, "month": None,
           "via": "official", "callput": callput}
    if t0 and month:
        kind = "call" if callput == "買權" else "put"
        p = _proxy_top10(kind, t0, month)
        if p is not None:
            b, s = p["buy"], p["sell"]
            return {"date": _iso(p["date"]), "buy": b, "sell": s, "net": p["net"],
                    "month": p["month"], "via": "proxy", "callput": callput}
    rows = [r for r in _get("/OpenInterestOfLargeTradersOptions")
            if r.get("Contract") == "TXO" and r.get("CallPut") == callput
            and r.get("TypeOfTraders") == "0"]
    r = _pick(rows, month)
    if not r:
        return out
    b, s = _num(r.get("Top10Buy")), _num(r.get("Top10Sell"))
    return {"date": _iso(r.get("Date", "")), "buy": b, "sell": s,
            "net": (b - s) if b is not None and s is not None else None,
            "month": r.get("SettlementMonth"), "via": "official", "callput": callput}

def putcall_history() -> dict:
    """依日期排序的 P/C 歷史。回傳 {rows: [{date, vol_ratio, oi_ratio}], via}。
    Proxy 優先 (2 次重試)，官方備援。"""
    import os
    import time
    base = os.getenv("TAIFEX_PROXY_BASE_URL", PROXY).rstrip("/")
    for attempt in range(2):
        try:
            import requests
            from src.utils import HEADERS
            r = requests.get(f"{base}/put-call-ratio-history",
                             headers={**HEADERS, "accept": "application/json"}, timeout=30)
            if r.status_code == 200:
                j = r.json()
                if isinstance(j, dict) and j.get("ok") is True and isinstance(j.get("data"), list):
                    rows = [{"date": x.get("date"), "vol_ratio": x.get("volume_ratio"),
                             "oi_ratio": x.get("oi_ratio")} for x in j["data"] if x.get("date")]
                    if rows:
                        return {"rows": rows, "via": "proxy"}
            print(f"[INFO] proxy put-call-ratio 未命中 (try {attempt + 1})")
            time.sleep(4)
        except Exception as e:  # noqa: BLE001
            print(f"[INFO] proxy put-call-ratio 不可用 (try {attempt + 1})：{e}")
            time.sleep(4)
    rows = sorted(_get("/PutCallRatio"), key=lambda r: r.get("Date", ""))
    out = []
    for r in rows:
        d = _iso(r.get("Date", ""))
        out.append({"date": d, "vol_ratio": _num(r.get("PutCallVolumeRatio%")),
                    "oi_ratio": _num(r.get("PutCallOIRatio%"))})
    return {"rows": out, "via": "official"}

def _iso(d8: str) -> str:
    d8 = str(d8).strip()
    digits = "".join(ch for ch in d8 if ch.isdigit())
    return f"{digits[:4]}-{digits[4:6]}-{digits[6:8]}" if len(digits) == 8 else d8

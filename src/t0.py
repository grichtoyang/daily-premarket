"""T0 與交易日共用邏輯 (台指期全定義)。

- 日盤收盤：當日 13:45；夜盤 15:00~隔日 05:00，歸屬開盤當日。
- 交易日 = 週一~五 且非 TWSE 休市日 (holidaySchedule：僅「開始交易/最後交易」視為開市)。
- resolve(now)：平日 13:45 前 → 前一交易日/全日；平日 13:45 後 → 今天(若交易日)/日盤；
  週末假日 → 前一交易日/全日＋休市標示。
"""
from __future__ import annotations
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
import requests

TAIPEI = ZoneInfo("Asia/Taipei")
HOL_URL = "https://openapi.twse.com.tw/v1/holidaySchedule/holidaySchedule"
# TWSE 網站 JSON：可指定年份 ?response=json&date={year}0101，回傳該年
# 「{ROC 年} 年市場開休市日期」（data 為 [ISO 日期, 名稱, 說明]）。OpenAPI
# 只能回目前公布的年度、無法指定年份（2026-12-11 實測：不論帶什麼參數都回
# 116 年／2027 年），所以 2026 年必須走這條；它也是靜態備援的核對來源。
HOL_URL_LEGACY = "https://www.twse.com.tw/holidaySchedule/holidaySchedule"
UA = {"User-Agent": "daily-pre-market-analysis/1.0", "accept": "application/json"}

# 靜態備援：2026／2027 休市日（ISO 日期，含落在週末的列示日；週末本來就不
# 開市，列入不影響 is_trading_day）。逐筆對 TWSE 官方公布表核對
# （2026-12-11 以 HOL_URL_LEGACY 抓回 115／116 年完整表；2027 年另與
# OpenAPI 回應逐日比對一致；2026 年 18 個平日休市日亦與證交所來源的次級
# 整理一致）。僅在 API「回應了、但拿不到該年資料」時使用；兩個 API 都連不
# 上（網路故障）時不使用，維持 fail-closed（見 load_closed）。
_FALLBACK_CLOSED: dict[int, frozenset[str]] = {
    2026: frozenset({
        "2026-01-01", "2026-02-12", "2026-02-13", "2026-02-15",
        "2026-02-16", "2026-02-17", "2026-02-18", "2026-02-19",
        "2026-02-20", "2026-02-27", "2026-02-28", "2026-04-03",
        "2026-04-04", "2026-04-05", "2026-04-06", "2026-05-01",
        "2026-06-19", "2026-09-25", "2026-09-28", "2026-10-09",
        "2026-10-10", "2026-10-25", "2026-10-26", "2026-12-25",
    }),
    2027: frozenset({
        "2027-01-01", "2027-02-02", "2027-02-03", "2027-02-04",
        "2027-02-05", "2027-02-06", "2027-02-07", "2027-02-08",
        "2027-02-09", "2027-02-10", "2027-02-28", "2027-03-01",
        "2027-04-04", "2027-04-05", "2027-04-06", "2027-04-30",
        "2027-05-01", "2027-06-09", "2027-09-15", "2027-09-28",
        "2027-10-10", "2027-10-11", "2027-10-25", "2027-12-24",
        "2027-12-25", "2027-12-31",
    }),
}

_LAST_CAL_ERROR: str = ""
# F2（2026-10-19）：load_closed 成功結果 memoize。同一份年度休市日曆在一次抓取中
# 會被重複請求（taifex._next_trading_day 逐年載入 + t0.resolve + slot_params），
# 但失敗不得快取，否則一次網路故障會把該年份永久釘成空日曆（退週末判斷）。
_CLOSED_CACHE: dict[int, set[str]] = {}


def _roc_to_iso(roc: str) -> str:
    roc = str(roc).strip()
    if len(roc) == 7 and roc[:3].isdigit():
        return f"{int(roc[:3]) + 1911:04d}-{roc[3:5]}-{roc[5:7]}"
    return roc


def _closed_from_payload(payload, year: int) -> set[str]:
    """從任一 TWSE 回應形狀抽出該年休市日 ISO set。

    OpenAPI：list[{"Name": ..., "Date": "1160101"}]（民國年 yyyMMdd）；
    網站 JSON：dict{"data": [["2026-01-01", "名稱", "說明"], ...]}（西元 ISO）。
    名稱含「開始交易／最後交易」的列是開市日，跳過；只有落在 `year` 的
    日期才保留。任一形狀都回空集時，呼叫端視為「該來源拿不到該年資料」。"""
    rows: list[tuple[str, str]] = []
    if isinstance(payload, list):
        for row in payload:
            if isinstance(row, dict):
                rows.append((str(row.get("Date", "")), str(row.get("Name", ""))))
    elif isinstance(payload, dict):
        for item in payload.get("data") or []:
            if isinstance(item, (list, tuple)) and len(item) >= 2:
                rows.append((str(item[0]), str(item[1])))
    closed = set()
    for raw_date, name in rows:
        if "開始交易" in name or "最後交易" in name:
            continue
        d = _roc_to_iso(raw_date.strip())
        if len(d) == 10 and d.startswith(str(year)):
            closed.add(d)
    return closed


def load_closed(year: int, timeout: int = 20) -> set[str]:
    """回傳該年休市日 ISO set。

    抓取順序：(1) TWSE 網站 JSON（可指定年份）；(2) OpenAPI（只回目前公布
    的年度，僅採用年份相符的回應）；(3) 靜態備援 _FALLBACK_CLOSED
    （2026／2027，已對官方公布表核對）。靜態備援只在「至少一個 API 回應
    了、但拿不到該年資料」時使用；兩個 API 都連不上時不使用，維持舊行為：
    回空集並設定 _LAST_CAL_ERROR，呼叫端必須檢查錯誤，不得把空集合當成
    全年無休市日。失敗原因記在 _LAST_CAL_ERROR；resolve() 與 slot_params()
    必須 fail-closed 並停止自動判定。
    F2：同 year 命中快取時直接回傳（回傳副本，維持「每次拿到新 set」的舊語意），
    並同樣把 _LAST_CAL_ERROR 清空——否則前一次失敗的錯誤字串會外洩到這次呼叫者。"""
    global _LAST_CAL_ERROR
    if year in _CLOSED_CACHE:
        _LAST_CAL_ERROR = ""
        return set(_CLOSED_CACHE[year])
    errors: list[str] = []
    responded = False
    try:
        r = requests.get(
            f"{HOL_URL_LEGACY}?response=json&date={year}0101",
            headers=UA, timeout=timeout,
        )
        r.raise_for_status()
        payload = r.json()
        responded = True
        closed = _closed_from_payload(payload, year)
        if closed:
            _LAST_CAL_ERROR = ""
            _CLOSED_CACHE[year] = closed
            return set(closed)
        errors.append(f"legacy endpoint returned no {year} rows")
    except Exception as e:  # noqa: BLE001
        errors.append(f"legacy endpoint failed: {e}")
    try:
        r = requests.get(HOL_URL, headers=UA, timeout=timeout)
        r.raise_for_status()
        payload = r.json()
        responded = True
        closed = _closed_from_payload(payload, year)
        if closed:
            _LAST_CAL_ERROR = ""
            _CLOSED_CACHE[year] = closed
            return set(closed)
        errors.append(f"openapi returned no {year} rows")
    except Exception as e:  # noqa: BLE001
        errors.append(f"openapi failed: {e}")
    if responded and year in _FALLBACK_CLOSED:
        closed = set(_FALLBACK_CLOSED[year])
        _LAST_CAL_ERROR = ""
        _CLOSED_CACHE[year] = closed
        return closed
    _LAST_CAL_ERROR = "; ".join(errors)[:160]
    print(f"[ERROR] 休市日曆失敗；呼叫端必須停止交易日自動判定：{_LAST_CAL_ERROR}")
    return set()


def is_trading_day(d: date, closed: set[str] | None = None) -> bool:
    if d.weekday() >= 5:
        return False
    if closed is None:
        return True
    return d.isoformat() not in closed


def is_trading_day_on(iso: str) -> bool:
    """排程器用的一行判定：YYYY-MM-DD 是否為 TWSE 交易日（週一~五且非休市日）。

    例：is_trading_day_on("2026-12-25") -> False（行憲紀念日休市）；
    is_trading_day_on("2026-12-28") -> True。日曆抓不到時 raise RuntimeError
    （fail-closed）；排程器應在無法判定時照常執行（「不確定就跑」是排程任務
    自己的預設，不屬於 t0.py）。"""
    d = date.fromisoformat(iso)
    closed = load_closed(d.year)
    if _LAST_CAL_ERROR:
        raise RuntimeError(f"交易日曆不可用，拒絕自動判定 {iso}：{_LAST_CAL_ERROR}")
    return is_trading_day(d, closed)


def prev_trading_day(d: date, closed: set[str]) -> date:
    while True:
        d -= timedelta(days=1)
        if is_trading_day(d, closed):
            return d


def resolve(now: datetime | None = None) -> dict:
    """回傳 {t0, session(日盤/全日), today_holiday, report_date,
    cal_fail(日曆是否抓失敗), cal_error}。"""
    now = now or datetime.now(TAIPEI)
    today = now.date()
    closed = load_closed(today.year)
    cal_fail = bool(_LAST_CAL_ERROR)
    if cal_fail:
        raise RuntimeError(f"交易日曆不可用，拒絕自動判定 T0：{_LAST_CAL_ERROR}")
    today_open = is_trading_day(today, closed)
    day_closed = now.hour > 13 or (now.hour == 13 and now.minute >= 45)
    if not today_open:
        t0 = prev_trading_day(today, closed)
        return {"t0": t0.isoformat(), "session": "全日", "today_holiday": True,
                "report_date": today.isoformat(), "cal_fail": cal_fail,
                "cal_error": _LAST_CAL_ERROR}
    if day_closed:
        return {"t0": today.isoformat(), "session": "日盤", "today_holiday": False,
                "report_date": today.isoformat(), "cal_fail": cal_fail,
                "cal_error": _LAST_CAL_ERROR}
    t0 = prev_trading_day(today, closed)
    return {"t0": t0.isoformat(), "session": "全日", "today_holiday": False,
            "report_date": today.isoformat(), "cal_fail": cal_fail,
            "cal_error": _LAST_CAL_ERROR}


def slot_params(slot: str, sched_iso: str, closed: set[str] | None = None) -> dict:
    """班別→(T0, session)，純函式：只吃排定日期，不讀牆鐘（備援半夜跑也不會判錯盤別）。
    morning：T0＝排定日前一交易日／全日；evening：排定日開市→T0＝當日／日盤，
      休市→退為前一交易日／全日；weekend：T0＝排定日前一交易日／全日（週六即週五）。
    closed 缺省時載入 sched 年份日曆（與 resolve 同口徑）；測試時傳 set() 即不碰網路。"""
    if slot not in ("morning", "evening", "weekend"):
        raise ValueError(f"unknown slot: {slot}")
    sched = date.fromisoformat(sched_iso)
    if closed is None:
        closed = load_closed(sched.year)
        if _LAST_CAL_ERROR:
            raise RuntimeError(f"交易日曆不可用，拒絕自動判定 slot={slot}：{_LAST_CAL_ERROR}")
    if slot == "evening" and is_trading_day(sched, closed):
        return {"t0": sched.isoformat(), "session": "日盤", "slot": slot}
    t0 = prev_trading_day(sched, closed)
    return {"t0": t0.isoformat(), "session": "全日", "slot": slot}


def daily_filename(t0: str, session: str) -> str:
    return f"Daily_REPORT_{t0.replace('-', '')}_{session}.md"

"""重要市場：Yahoo Finance Chart API (免費免 Key)，API 優先、失敗標 unavailable。

每檔回傳 {price, change, pct, date, retrieved_at, source}。
優先採用帶有交易所時間戳的 meta.regularMarketPrice；只有在 meta 不完整時才退回日K。
"""
from __future__ import annotations
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
import csv
import io
import requests
from src.utils import HEADERS

def _exchange_date(timestamp: int | float, timezone_name: str | None) -> str:
    """Convert Yahoo's UNIX timestamp using the instrument's exchange timezone."""
    try:
        tz = ZoneInfo(timezone_name) if timezone_name else timezone.utc
    except (ZoneInfoNotFoundError, ValueError, TypeError):
        tz = timezone.utc
    return datetime.fromtimestamp(timestamp, tz=tz).strftime("%Y-%m-%d")


_FX_SYMBOLS = {"TWD=X", "JPY=X", "KRW=X"}


def _fx_session_date(timestamp: int | float) -> str:
    """Map FX quote timestamps to the New York 17:00 session date, not Yahoo's vendor timezone date."""
    dt = datetime.fromtimestamp(timestamp, tz=ZoneInfo("America/New_York"))
    session_date = dt.date()
    if dt.weekday() == 5:  # Saturday: FX market is closed; last session was Friday.
        session_date -= timedelta(days=1)
    elif dt.weekday() == 6 and dt.hour < 17:  # Sunday before the weekly reopen.
        session_date -= timedelta(days=2)
    return session_date.isoformat()


def _quote_session_date(symbol: str, timestamp: int | float, timezone_name: str | None) -> str:
    return _fx_session_date(timestamp) if symbol in _FX_SYMBOLS else _exchange_date(timestamp, timezone_name)


GROUPS: dict[str, list[tuple[str, str]]] = {
    "美股指數": [("S&P 500", "^GSPC"), ("Nasdaq Composite", "^IXIC"), ("Nasdaq 100", "^NDX"),
             ("Dow Jones", "^DJI"), ("費城半導體 SOX", "^SOX"), ("VIX", "^VIX")],
    "亞洲主要指數": [("日經225", "^N225"), ("韓國KOSPI", "^KS11"), ("香港恆生", "^HSI"),
                ("上海綜合", "000001.SS"), ("深圳成分", "399001.SZ")],
    "美股指數期貨": [("S&P500期貨", "ES=F"), ("Nasdaq100期貨", "NQ=F"), ("道瓊期貨", "YM=F"),
                ("Russell2000期貨", "RTY=F")],
    "主要匯率": [("USD/TWD", "TWD=X"), ("DXY美元指數", "DX-Y.NYB"), ("USD/JPY", "JPY=X"),
             ("USD/KRW", "KRW=X")],
    "台灣相關ADR": [("台積電ADR", "TSM"), ("聯電ADR", "UMC"), ("日月光ADR", "ASX")],
    "原油黃金Bitcoin": [("WTI原油期貨", "CL=F"), ("黃金期貨", "GC=F"), ("Bitcoin", "BTC-USD")],
}

def quote(sym: str, expected_date: str | None = None) -> dict:
    """Fetch the latest exchange-stamped quote from Yahoo Chart API.

    Prefer meta.regularMarketPrice when its exchange-local timestamp is at least
    as recent as the final daily bar; this avoids silently ignoring a fresher
    quote when the historical bar array is delayed.
    """
    out = {"symbol": sym, "price": None, "change": None, "pct": None, "date": None,
           "retrieved_at": None, "exchange_timezone": None,
           "source": "Yahoo Finance Chart API", "ok": False}
    try:
        r = requests.get(
            f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?interval=1d&range=1mo",
            headers={**HEADERS, "Accept": "application/json"}, timeout=20,
        )
        r.raise_for_status()
        out["retrieved_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
        res = (r.json().get("chart", {}).get("result") or [None])[0]
        if not res:
            return out
        ts = res.get("timestamp") or []
        meta = res.get("meta") or {}
        source_timezone = meta.get("exchangeTimezoneName")
        is_fx = sym in _FX_SYMBOLS
        exchange_timezone = "America/New_York" if is_fx else source_timezone
        out["exchange_timezone"] = exchange_timezone
        closes = ((res.get("indicators") or {}).get("quote") or [{}])[0].get("close") or []
        pts = [(t, c) for t, c in zip(ts, closes) if c is not None]

        meta_price = meta.get("regularMarketPrice")
        meta_time = meta.get("regularMarketTime")
        meta_date = _quote_session_date(sym, meta_time, source_timezone) if meta_time is not None else None
        bar_date = _quote_session_date(sym, pts[-1][0], source_timezone) if pts else None
        meta_is_expected = meta_date == expected_date if expected_date else (
            meta_date is not None and (bar_date is None or meta_date >= bar_date)
        )
        if meta_price is not None and meta_date and meta_is_expected:
            # chartPreviousClose/previousClose may refer to the chart range,
            # not the immediately preceding exchange session. Derive daily
            # change only from the latest daily bar strictly before meta_date.
            previous_points = [
                close for timestamp, close in pts
                if _quote_session_date(sym, timestamp, source_timezone) < meta_date
            ]
            previous = previous_points[-1] if previous_points else None
            out["price"] = meta_price
            out["date"] = meta_date
            if previous not in (None, 0):
                out["change"] = float(meta_price) - float(previous)
                out["pct"] = out["change"] / float(previous) * 100
            out["source"] = "Yahoo Finance Chart API（meta.regularMarketPrice）"
            out["ok"] = out["change"] is not None and out["pct"] is not None
            if out["ok"]:
                return out

        if not pts:
            return out
        last_t, last_c = pts[-1]
        out["price"] = last_c
        out["date"] = _quote_session_date(sym, last_t, source_timezone)
        if len(pts) >= 2:
            prev_c = pts[-2][1]
            out["change"] = last_c - prev_c
            out["pct"] = (last_c - prev_c) / prev_c * 100 if prev_c else None
        out["ok"] = out["change"] is not None and out["pct"] is not None
    except Exception as e:  # noqa: BLE001
        print(f"[WARN] yahoo {sym} failed: {e}")
    return out


def _quote_chart_meta(sym: str, expected_date: str) -> dict | None:
    """Fetch the latest completed expected-session close from Yahoo v8 Chart API.

    Use exchange-local timestamps and daily bars. Never substitute a live quote
    from a newer, still-open session for the last completed session in DATA_REPORT.
    """
    for host in ("query2.finance.yahoo.com", "query1.finance.yahoo.com"):
        try:
            r = requests.get(
                f"https://{host}/v8/finance/chart/{sym}",
                params={"range": "5d", "interval": "1d", "includePrePost": "false"},
                headers={**HEADERS, "Accept": "application/json"},
                timeout=15,
            )
            r.raise_for_status()
            res = (r.json().get("chart", {}).get("result") or [None])[0]
            if not res:
                continue
            meta = res.get("meta") or {}
            timezone_name = meta.get("exchangeTimezoneName")
            if not timezone_name:
                continue
            meta_time = meta.get("regularMarketTime")
            meta_date = _exchange_date(meta_time, timezone_name) if meta_time is not None else None
            meta_price = meta.get("regularMarketPrice")
            timestamps = res.get("timestamp") or []
            closes = ((res.get("indicators") or {}).get("quote") or [{}])[0].get("close") or []
            points = [
                (_exchange_date(ts, timezone_name), float(close))
                for ts, close in zip(timestamps, closes) if close is not None
            ]
            expected_points = [point for point in points if point[0] == expected_date]
            previous_points = [point for point in points if point[0] < expected_date]

            # Ignore chartPreviousClose/previousClose: their reference period
            # can differ from the immediately preceding trading session.
            if (
                meta_date == expected_date and meta_price is not None
                and previous_points and previous_points[-1][1] != 0
            ):
                price = float(meta_price)
                prev = previous_points[-1][1]
                change = price - prev
                return {
                    "symbol": sym, "price": price, "change": change,
                    "pct": change / prev * 100, "date": meta_date,
                    "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "exchange_timezone": timezone_name,
                    "source": f"Yahoo Finance Chart API meta fallback（{host}）",
                    "ok": True,
                }
            if expected_points and previous_points:
                price = expected_points[-1][1]
                previous_close = previous_points[-1][1]
                change = price - previous_close
                return {
                    "symbol": sym, "price": price, "change": change,
                    "pct": change / previous_close * 100 if previous_close else None,
                    "date": expected_date,
                    "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    "exchange_timezone": timezone_name,
                    "source": f"Yahoo Finance Chart API daily-bar fallback（{host}）",
                    "ok": previous_close != 0,
                }
        except Exception as e:  # noqa: BLE001
            print(f"[WARN] yahoo chart-meta fallback {sym} host={host} failed: {e}")
    return None



# Stooq carries four of the five Asia indices; 399001.SZ (Shenzhen Component)
# has no Stooq symbol and is deliberately absent: it is never attempted.
_STOOQ_SYMBOLS = {"^N225": "^NKX", "^KS11": "^KOSPI", "^HSI": "^HSI", "000001.SS": "^SHC"}
_STOOQ_SOURCE_LABEL = "Stooq 備援（日線 CSV）"
# Stooq serves the plain CSV to a real browser. The shared HEADERS carry a
# custom "daily-premarket/1.0" User-Agent, and in run #229 the runner got a
# 2xx response with no usable CSV row for that UA; send a desktop-browser
# User-Agent for Stooq only (Yahoo requests keep the shared HEADERS).
_STOOQ_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
_STOOQ_HEADERS = {"User-Agent": _STOOQ_USER_AGENT, "Accept": "text/csv"}


def _stooq_close(row: dict) -> float | None:
    raw = (row.get("Close") or "").strip()
    if not raw:
        return None
    try:
        return float(raw)
    except ValueError:
        return None


def _log_stooq_unusable(symbol: str, expected_date: str, response, reason: str) -> None:
    """Log what Stooq returned when its CSV cannot be used.

    Run #229 got a 2xx response with no usable row and nothing was logged,
    so the failure was undiagnosable. Record the HTTP status, Content-Type,
    body length in bytes and a short snippet (newlines flattened, at most
    300 chars) so the next failure shows exactly what Stooq returned.
    """
    try:
        status = response.status_code
    except Exception:  # noqa: BLE001
        status = "?"
    try:
        content_type = response.headers.get("Content-Type")
    except Exception:  # noqa: BLE001
        content_type = None
    try:
        raw = response.content
        body_len = len(raw)
        text = raw.decode("utf-8", "replace") if isinstance(raw, (bytes, bytearray)) else str(raw)
    except Exception:  # noqa: BLE001
        text = getattr(response, "text", "") or ""
        body_len = len(str(text).encode("utf-8", "replace"))
    snippet = " ".join(str(text).split())[:300]
    print(
        f"[WARN] stooq fallback unusable {symbol} expected={expected_date} "
        f"reason={reason} status={status} content_type={content_type} "
        f"body_len={body_len} snippet={snippet!r}"
    )


def _quote_stooq(symbol: str, expected_date: str) -> dict | None:
    """Fetch the expected-date close from Stooq's free daily CSV.

    Yahoo stays primary; Stooq only fills the gap when Yahoo has no close
    for the expected date (e.g. Yahoo's 2026-12-10 ^N225/^KS11 bars were
    null). The row is selected by exact Date match; the latest row is never
    used, because Stooq's latest row can be an intraday partial bar while
    the session is still open. Change/pct come from the CSV row immediately
    before the expected-date row. Returns None when the expected-date row is
    absent, the fetch fails, or the CSV is unparseable: the quote is then
    unavailable; a Stooq previous-session row is never substituted. The
    request uses a desktop-browser User-Agent (see _STOOQ_HEADERS); when the
    response cannot be used, the status, content type and a body snippet are
    logged so the failure is diagnosable.
    """
    stooq_symbol = _STOOQ_SYMBOLS.get(symbol)
    if not stooq_symbol:
        return None
    try:
        r = requests.get(
            f"https://stooq.com/q/d/l/?s={stooq_symbol}&i=d",
            headers=_STOOQ_HEADERS, timeout=20,
        )
        r.raise_for_status()
        rows = list(csv.DictReader(io.StringIO(r.text)))
        target_idx = None
        for idx, row in enumerate(rows):
            if (row.get("Date") or "").strip() == expected_date:
                target_idx = idx
                break
        if target_idx is None:
            _log_stooq_unusable(symbol, expected_date, r, "expected-date row not found")
            return None
        if target_idx == 0:
            _log_stooq_unusable(symbol, expected_date, r, "expected-date row is first row (no previous close)")
            return None
        close = _stooq_close(rows[target_idx])
        prev_close = _stooq_close(rows[target_idx - 1])
        if close is None or prev_close in (None, 0):
            _log_stooq_unusable(symbol, expected_date, r, "close or previous close missing")
            return None
        change = close - prev_close
        return {
            "symbol": symbol, "price": close, "change": change,
            "pct": change / prev_close * 100, "date": expected_date,
            "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "source": _STOOQ_SOURCE_LABEL, "ok": True,
        }
    except Exception as e:  # noqa: BLE001
        print(f"[WARN] stooq fallback {symbol} failed: {e}")
        return None


def _refresh_stooq_fallback(market_data: dict, expected_asia: dict[str, str | None]) -> None:
    """Try Stooq daily CSV for Asia quotes Yahoo could not make fresh.

    Runs after the Yahoo chart-meta fallback and before _apply_asia_freshness,
    so a Stooq expected-date close is used as fresh data; when neither source
    has the expected-date close the quote stays unavailable (no lagged
    retention). Symbols without a Stooq mapping (399001.SZ) are never attempted.
    """
    pending: dict[str, str] = {}
    for _, q in market_data.get("亞洲主要指數", []):
        symbol = q.get("symbol")
        expected = expected_asia.get(symbol) if symbol in _STOOQ_SYMBOLS else None
        if expected and (
            q.get("price") is None
            or q.get("date") != expected
            or q.get("change") is None
            or q.get("pct") is None
        ):
            pending[symbol] = expected
    if not pending:
        return

    from concurrent.futures import ThreadPoolExecutor

    started = datetime.now(timezone.utc)
    with ThreadPoolExecutor(max_workers=4) as executor:
        fetched = list(executor.map(
            lambda item: _quote_stooq(item[0], item[1]), pending.items()
        ))
    fallback = dict(zip(pending.keys(), fetched))
    accepted = 0
    for _, q in market_data.get("亞洲主要指數", []):
        symbol = q.get("symbol")
        expected = pending.get(symbol)
        if not expected:
            continue
        candidate = fallback.get(symbol)
        if (
            candidate
            and candidate.get("price") is not None
            and candidate.get("date") == expected
            and candidate.get("change") is not None
            and candidate.get("pct") is not None
        ):
            q.update(candidate)
            q["fallback_used"] = True
            q["stooq_fallback"] = True
            accepted += 1
            print(f"[INFO] stooq fallback accepted {symbol} date={expected}")
        else:
            actual = candidate.get("date") if candidate else "no_quote"
            print(
                f"[WARN] stooq fallback not accepted {symbol} "
                f"expected={expected} actual={actual}"
            )
    elapsed = (datetime.now(timezone.utc) - started).total_seconds()
    print(
        f"[TIMING] source=us_market.stooq_fallback elapsed={elapsed:.2f}s "
        f"requested={len(pending)} accepted={accepted}"
    )


def _apply_asia_freshness(rows: list[tuple], expected_date: str | dict | None,
                          previous_date: dict | None = None) -> list[tuple]:
    """Validate each Asian quote against its own exchange's T0-anchored session.

    A mapping is keyed by Yahoo symbol. A plain date remains supported for older
    callers/tests. Missing quotes or unavailable exchange calendars fail closed.
    Only a quote dated exactly on the expected date is kept. Any other date is
    rejected as stale/unavailable: missing data is preferable to carrying an
    outdated quote, so the previous session's close is never kept, even with a
    lag label (2026-12-11 rule). A quote dated after the expected date is
    rejected (T0 look-ahead is never accepted). previous_date is accepted for
    caller compatibility and logging only; it no longer keeps a quote.
    """
    if expected_date is None:
        return rows
    for name, q in rows:
        symbol = q.get("symbol")
        expected = expected_date.get(symbol) if isinstance(expected_date, dict) else expected_date
        previous = (previous_date or {}).get(symbol) if isinstance(previous_date, dict) else previous_date
        actual_date = q.get("date")
        if q.get("price") is not None and expected and actual_date == expected:
            print(f"[INFO] asia freshness {symbol} date={actual_date} expected={expected} decision=fresh")
            continue
        if q.get("price") is None:
            reason = f"{name}本次未取得報價；該市場最近已收盤交易日 {expected or '無法驗證'}"
        elif not expected:
            reason = f"{name}無法取得交易所最近已收盤交易日，日期驗證失敗"
        elif actual_date and expected and actual_date > expected:
            reason = (f"{name}資料日期 {actual_date} 晚於該市場最近已收盤交易日 {expected}"
                      "（T0 之後行情，已排除）")
        elif actual_date and expected and previous and actual_date == previous:
            reason = (f"{name}資料日期 {actual_date} 為上一交易日收盤，非該市場最近已收盤交易日 {expected}"
                      "（寧可缺失，不沿用過時數據，已排除）")
        else:
            reason = f"{name}資料日期 {actual_date or '缺失'} 與該市場最近已收盤交易日 {expected} 不一致"
        q["stale"] = True
        q["stale_reason"] = reason
        q["price"] = None
        q["change"] = None
        q["pct"] = None
        q["ok"] = False
        q["source"] = f"Yahoo Finance（{reason}，已排除）"
        print(f"[INFO] asia freshness {symbol} date={actual_date} expected={expected} "
              f"previous={previous} decision=stale reason={reason}")
    return rows


def _expected_exchange_session_date(
    calendar_name: str, timezone_name: str, now: datetime | None = None
) -> str:
    """Return the latest fully closed session for one exchange calendar."""
    import pandas as pd
    import pandas_market_calendars as mcal

    now_utc = now or datetime.now(timezone.utc)
    if now_utc.tzinfo is None:
        raise ValueError("now must be timezone-aware")
    now_utc = now_utc.astimezone(timezone.utc)
    local_date = now_utc.astimezone(ZoneInfo(timezone_name)).date()
    calendar = mcal.get_calendar(calendar_name)
    schedule = calendar.schedule(
        start_date=(local_date - timedelta(days=30)).isoformat(),
        end_date=local_date.isoformat(),
    )
    if schedule.empty:
        raise RuntimeError(f"{calendar_name} calendar returned no sessions")
    close_column = "market_close" if "market_close" in schedule.columns else "close"
    closed = schedule[schedule[close_column] <= pd.Timestamp(now_utc)]
    if closed.empty:
        raise RuntimeError(f"No completed {calendar_name} session found in calendar window")
    return closed.index[-1].date().isoformat()


def _expected_exchange_session_on_or_before(calendar_name: str, t0: str) -> str:
    """Return the last exchange session on or before T0.

    T0 itself when it is a trading day; otherwise the most recent prior
    trading day (e.g. JPX 2026-11-20 for T0 2026-11-23, a JPX holiday).
    """
    import pandas as pd
    import pandas_market_calendars as mcal

    t0_date = pd.Timestamp(t0).date()
    calendar = mcal.get_calendar(calendar_name)
    schedule = calendar.schedule(
        start_date=(t0_date - timedelta(days=30)).isoformat(),
        end_date=t0_date.isoformat(),
    )
    if schedule.empty:
        raise RuntimeError(f"{calendar_name} calendar returned no sessions on or before {t0}")
    return schedule.index[-1].date().isoformat()


def _session_before(calendar_name: str, session_date: str) -> str | None:
    """Return the exchange session immediately before session_date, or None."""
    import pandas as pd
    import pandas_market_calendars as mcal

    day = pd.Timestamp(session_date).date()
    calendar = mcal.get_calendar(calendar_name)
    schedule = calendar.schedule(
        start_date=(day - timedelta(days=30)).isoformat(),
        end_date=day.isoformat(),
    )
    if len(schedule.index) < 2:
        return None
    return schedule.index[-2].date().isoformat()


def _expected_asia_session_dates(now: datetime | None = None, t0: str | None = None) -> dict[str, str | None]:
    """Resolve latest completed session independently for each Asian exchange.

    With t0, anchor to T0: each exchange's last session on or before T0, so a
    late run no longer demands data newer than T0. Without t0, keep the legacy
    wall-clock behaviour (latest fully closed session as of now).
    """
    exchanges = {
        "^N225": ("JPX", "Asia/Tokyo"),
        "^KS11": ("XKRX", "Asia/Seoul"),
        "^HSI": ("HKEX", "Asia/Hong_Kong"),
        "000001.SS": ("SSE", "Asia/Shanghai"),
        "399001.SZ": ("SSE", "Asia/Shanghai"),
    }
    result: dict[str, str | None] = {}
    for symbol, (calendar_name, timezone_name) in exchanges.items():
        try:
            if t0 is not None:
                result[symbol] = _expected_exchange_session_on_or_before(calendar_name, t0)
            else:
                result[symbol] = _expected_exchange_session_date(calendar_name, timezone_name, now)
        except Exception as e:  # noqa: BLE001
            print(f"[WARN] {calendar_name} calendar unavailable for {symbol}: {e}")
            result[symbol] = None
    return result


def _previous_asia_session_dates(expected: dict[str, str | None]) -> dict[str, str | None]:
    """Session immediately before each expected date, per exchange calendar."""
    exchanges = {
        "^N225": "JPX",
        "^KS11": "XKRX",
        "^HSI": "HKEX",
        "000001.SS": "SSE",
        "399001.SZ": "SSE",
    }
    result: dict[str, str | None] = {}
    for symbol, calendar_name in exchanges.items():
        exp = expected.get(symbol)
        if not exp:
            result[symbol] = None
            continue
        try:
            result[symbol] = _session_before(calendar_name, exp)
        except Exception as e:  # noqa: BLE001
            print(f"[WARN] {calendar_name} calendar unavailable for previous session of {symbol}: {e}")
            result[symbol] = None
    return result


def _expected_us_session_date(now: datetime | None = None) -> str:
    """Return the latest fully closed NYSE session, including holidays/early closes."""
    return _expected_exchange_session_date("NYSE", "America/New_York", now)


def _apply_adr_freshness(rows: list[tuple], expected_session: str | None) -> list[tuple]:
    """Reject ADR quotes not dated on the latest fully closed US equity session."""
    for name, q in rows:
        actual_date = q.get("date")
        if q.get("price") is None:
            # A missing quote is also authoritative unavailable. Mark it stale so
            # same-T0 merge cannot silently refill an older ADR value.
            if expected_session is None:
                reason = f"{name}本次未取得報價，且無法驗證美國交易日（交易日曆不可用）"
            else:
                reason = f"{name}本次未取得可驗證報價（美國最近已收盤交易日 {expected_session}）"
        elif expected_session and actual_date == expected_session:
            continue
        elif expected_session is None:
            reason = f"{name}無法驗證美國交易日（交易日曆不可用）"
        else:
            reason = f"{name}資料日期 {actual_date or '缺失'} 與美國最近已收盤交易日 {expected_session} 不一致"
        q["stale"] = True
        q["stale_reason"] = reason
        q["price"] = None
        q["change"] = None
        q["pct"] = None
        q["ok"] = False
        q["source"] = f"Yahoo Finance Chart API（{reason}，已排除）"
    return rows



def _refresh_stale_market_quotes(
    market_data: dict,
    expected_asia: dict[str, str | None],
    expected_us_session: str | None,
) -> None:
    """Try Yahoo Quote API v7 before rejecting stale/missing Asia and ADR Chart bars."""
    pending: dict[str, str] = {}
    for group, rows in market_data.items():
        for _, q in rows:
            symbol = q.get("symbol")
            if group == "亞洲主要指數":
                expected = expected_asia.get(symbol)
            elif group == "台灣相關ADR":
                expected = expected_us_session
            else:
                continue
            if expected and (
                q.get("price") is None
                or q.get("date") != expected
                or q.get("change") is None
                or q.get("pct") is None
            ):
                pending[symbol] = expected
    if not pending:
        return

    from concurrent.futures import ThreadPoolExecutor

    started = datetime.now(timezone.utc)
    with ThreadPoolExecutor(max_workers=4) as executor:
        fetched = list(executor.map(
            lambda item: _quote_chart_meta(item[0], item[1]), pending.items()
        ))
    fallback = dict(zip(pending.keys(), fetched))
    accepted = 0
    for group, rows in market_data.items():
        for name, q in rows:
            symbol = q.get("symbol")
            expected = pending.get(symbol)
            if not expected:
                continue
            candidate = fallback.get(symbol)
            if (
                candidate
                and candidate.get("price") is not None
                and candidate.get("date") == expected
                and candidate.get("change") is not None
                and candidate.get("pct") is not None
            ):
                q.update(candidate)
                q["fallback_used"] = True
                accepted += 1
                print(f"[INFO] yahoo chart-meta fallback accepted {symbol} date={expected}")
            else:
                actual = candidate.get("date") if candidate else "no_quote"
                print(
                    f"[WARN] yahoo chart-meta fallback not accepted {symbol} "
                    f"expected={expected} actual={actual}"
                )
    elapsed = (datetime.now(timezone.utc) - started).total_seconds()
    print(
        f"[TIMING] source=us_market.chart_meta_fallback elapsed={elapsed:.2f}s "
        f"requested={len(pending)} accepted={accepted}"
    )


def get_all(expected_date: str | None = None) -> dict:
    """{group: [(name, quote)]}; validate only completed sessions for each exchange.

    expected_date (T0) anchors the Asian expected sessions: each exchange's
    last session on or before T0. Without it, the legacy wall-clock anchor is
    used. ADR freshness stays wall-clock anchored.
    """
    from concurrent.futures import ThreadPoolExecutor
    now_utc = datetime.now(timezone.utc)
    expected_asia = _expected_asia_session_dates(now_utc, t0=expected_date)
    previous_asia = _previous_asia_session_dates(expected_asia)
    print(f"[INFO] asia expected sessions t0={expected_date} expected={expected_asia} previous={previous_asia}")
    try:
        expected_us_session = _expected_us_session_date(now_utc)
    except Exception as e:  # noqa: BLE001
        print(f"[WARN] NYSE calendar unavailable; ADR freshness fails closed: {e}")
        expected_us_session = None

    out: dict = {}
    with ThreadPoolExecutor(max_workers=5) as ex:
        for group, items in GROUPS.items():
            def _fetch_item(item):
                name, symbol = item
                if group == "亞洲主要指數":
                    expected = expected_asia.get(symbol)
                elif group == "台灣相關ADR":
                    expected = expected_us_session
                else:
                    expected = None
                return name, quote(symbol, expected_date=expected)
            out[group] = list(ex.map(_fetch_item, items))

    _refresh_stale_market_quotes(out, expected_asia, expected_us_session)
    _refresh_stooq_fallback(out, expected_asia)
    if "亞洲主要指數" in out:
        out["亞洲主要指數"] = _apply_asia_freshness(out["亞洲主要指數"], expected_asia, previous_asia)
    if "台灣相關ADR" in out:
        out["台灣相關ADR"] = _apply_adr_freshness(out["台灣相關ADR"], expected_us_session)
    return out

def ohlc(sym: str) -> dict:
    """最近一根日K的 open/high/low/close/date。失敗回 ok=False。"""
    out = {"open": None, "high": None, "low": None, "close": None, "date": None,
           "exchange_timezone": None, "ok": False}
    try:
        r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}?interval=1d&range=5d",
                         headers={**HEADERS, "Accept": "application/json"}, timeout=20)
        r.raise_for_status()
        res = (r.json().get("chart", {}).get("result") or [None])[0]
        if not res:
            return out
        ts = res.get("timestamp") or []
        meta = res.get("meta") or {}
        exchange_timezone = meta.get("exchangeTimezoneName")
        q = ((res.get("indicators") or {}).get("quote") or [{}])[0]
        n = len(ts)
        for i in range(n - 1, -1, -1):
            c = (q.get("close") or [None] * n)[i]
            if c is None:
                continue
            out = {"open": (q.get("open") or [None] * n)[i], "high": (q.get("high") or [None] * n)[i],
                   "low": (q.get("low") or [None] * n)[i], "close": c,
                   "date": _exchange_date(ts[i], exchange_timezone),
                   "exchange_timezone": exchange_timezone, "ok": True}
            break
    except Exception as e:  # noqa: BLE001
        print(f"[WARN] yahoo ohlc {sym} failed: {e}")
    return out
# ---- 相容舊介面 (分析層/舊報表用) ----
_LEGACY = {"SP500": "^GSPC", "Nasdaq": "^IXIC", "DOW": "^DJI", "SOX": "^SOX", "VIX": "^VIX",
           "TSM_ADR": "TSM", "US10Y": "^TNX", "DXY": "DX-Y.NYB", "USDTWD": "TWD=X",
           "GOLD": "GC=F", "WTI": "CL=F"}

def get_legacy() -> dict:
    out = {}
    for name, sym in _LEGACY.items():
        q = quote(sym)
        out[name] = {"symbol": sym, "close": q["price"], "pct": q["pct"], "date": q["date"]}
    return out

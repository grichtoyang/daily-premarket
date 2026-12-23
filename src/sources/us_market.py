"""重要市場：Yahoo Finance Chart API (免費免 Key)，API 優先、失敗標 unavailable。

每檔回傳 {price, change, pct, date, retrieved_at, source}。
優先採用帶有交易所時間戳的 meta.regularMarketPrice；只有在 meta 不完整時才退回日K。
"""
from __future__ import annotations
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
import re
import time
import requests
from src.utils import HEADERS
from src import budget as _budget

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

# Bounded retry for the primary Yahoo quote fetch (2026-12-12: same
# treatment as the builder ^TWII fetch). get_all() fetches 25 symbols
# through a 5-worker pool group by group (6/5/4/4/3/3 -> 7 sequential
# waves), so the per-symbol worst case multiplies by 7. Two attempts
# (query1 -> query2) at 8s + 2s backoff = 18s/symbol worst case, below
# the previous single 20s attempt; 7 waves = 126s stage worst case if
# Yahoo hangs on every symbol (vs 140s before), keeping the total run
# inside the 3-minute daily-data cap alongside the ~74s normal run.
# Yahoo normally answers in <1s, so 8s per attempt is already generous.
QUOTE_HOSTS = ("query1.finance.yahoo.com", "query2.finance.yahoo.com")
QUOTE_TIMEOUT_SECONDS = 8
QUOTE_RETRY_BACKOFF_SECONDS = 2


def quote(sym: str, expected_date: str | None = None) -> dict:
    """Fetch the latest exchange-stamped quote from Yahoo Chart API.

    Prefer meta.regularMarketPrice when its exchange-local timestamp is at least
    as recent as the final daily bar; this avoids silently ignoring a fresher
    quote when the historical bar array is delayed.

    Bounded retry across query1/query2 hosts: any attempt that does not
    produce ok=True (transport failure, non-200, empty/stale/insufficient
    payload) is retried once on the other host, whose payload may be fresh.
    """
    result = None
    for attempt, host in enumerate(QUOTE_HOSTS, 1):
        if attempt > 1:
            # #247: never sleep/retry past the domain slice or deadline.
            if _budget.cap(1, tier=0, domain=_budget.MARKET_QUOTES_DOMAIN) is None:
                break
            time.sleep(QUOTE_RETRY_BACKOFF_SECONDS)
        current = _quote_attempt(sym, expected_date, host, attempt)
        if current["ok"]:
            if attempt > 1:
                print(
                    f"[INFO] yahoo {sym} recovered on retry "
                    f"(attempt {attempt}/{len(QUOTE_HOSTS)} {host})"
                )
            return current
        # Keep the more informative not-ok result: a dated payload beats a
        # transport failure, so downstream freshness handling sees the same
        # date information a single attempt would have produced.
        if result is None or current.get("date") is not None:
            result = current
        if attempt < len(QUOTE_HOSTS):
            print(
                f"[WARN] yahoo {sym} not ok (attempt {attempt}/{len(QUOTE_HOSTS)} "
                f"{host}) date={current.get('date')}; retrying"
            )
    return result


def _quote_attempt(sym: str, expected_date: str | None, host: str, attempt: int) -> dict:
    out = {"symbol": sym, "price": None, "change": None, "pct": None, "date": None,
           "retrieved_at": None, "exchange_timezone": None,
           "source": "Yahoo Finance Chart API", "ok": False}
    try:
        r = requests.get(
            f"https://{host}/v8/finance/chart/{sym}?interval=1d&range=1mo",
            headers={**HEADERS, "Accept": "application/json"},
            timeout=_budget.require(QUOTE_TIMEOUT_SECONDS, tier=0, label='us_quote', domain=_budget.MARKET_QUOTES_DOMAIN),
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
        out["ok"] = (
            out["change"] is not None and out["pct"] is not None
            and (expected_date is None or out["date"] == expected_date)
        )
    except Exception as e:  # noqa: BLE001
        print(f"[WARN] yahoo {sym} failed (attempt {attempt}/{len(QUOTE_HOSTS)} {host}): {e}")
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
                timeout=_budget.require(15, tier=0, label='us_chart_meta', domain=_budget.MARKET_QUOTES_DOMAIN),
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



# StockQ (m.stockq.org) carries all five Asia indices; it replaced Stooq,
# which is unusable from GitHub Actions (run #230: Stooq returns a
# JavaScript bot-verification page to non-browser clients even with a
# browser User-Agent). StockQ's mobile detail pages need no key, no login,
# and showed no bot check to the browser or to plain requests (verified
# 2026-12-11). Each page has a history table (Date YYYY/MM/DD, Price,
# Change%, ~20 rows, newest first); the numbers are obfuscated inline in
# the HTML and must be decoded with the site's own routine (see
# _stockq_decode_value). The newest row is intraday: always select the row
# whose date equals the expected date, never the latest row.
_STOCKQ_SYMBOLS = {"^N225": "NKY", "^KS11": "KOSPI", "^HSI": "HSI", "000001.SS": "SHCOMP", "399001.SZ": "SICOM",
                   # US indices (2026-12-23: Yahoo ^DJI meta stuck on prior session
                   # while ^GSPC recovered via chart-meta; StockQ detail pages carry
                   # all six with exact-date history rows, live-verified vs 12/22 closes)
                   "^GSPC": "SPX", "^IXIC": "CCMP", "^NDX": "NDX", "^DJI": "INDU",
                   "^SOX": "SOX", "^VIX": "VIX"}
_STOCKQ_SOURCE_LABEL = "StockQ 備援（指數明細頁）"
# Desktop-browser User-Agent, as for the other non-Yahoo requests; the
# shared HEADERS carry a custom "daily-premarket/1.0" User-Agent.
_STOCKQ_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
_STOCKQ_HEADERS = {"User-Agent": _STOCKQ_USER_AGENT, "Accept": "text/html"}


def _stockq_decode_value(pieces, seed):
    """Decode one obfuscated StockQ number.

    Replicates the inline decoder shipped in the detail pages (the site's
    own m_market_obfuscate.js): five string pieces plus an integer seed;
    a Lehmer PRNG (z = z * 48271 % 2147483647) shuffles the order [0, 1, 2]
    and picks two fake pieces to drop; the three real pieces are joined in
    shuffled order. Python floats are IEEE doubles like JavaScript's, and
    int() truncates toward zero exactly like Math.floor for positives, so
    the decoding matches the browser exactly. Returns the displayed
    string, or None when the payload is malformed.
    """
    try:
        parts = list(pieces)
        if len(parts) != 5:
            return None
        z = int(seed)
        def _random():
            nonlocal z
            z = z * 48271 % 2147483647
            return z / 2147483647
        _random()
        _random()
        order = [0, 1, 2]
        for i in (2, 1):
            j = int(_random() * (i + 1))
            order[i], order[j] = order[j], order[i]
        _random()
        fake1 = int(_random() * 4)
        _random()
        fake2 = int(_random() * 5)
        parts.pop(fake2)
        parts.pop(fake1)
        value = ["", "", ""]
        for k in range(3):
            value[order[k]] = parts[k]
        return "".join(value)
    except (ValueError, TypeError, IndexError):
        return None


_STOCKQ_DECODER_RE = re.compile(
    r"var a=\[([^\]]+)\],z=(\d+);.*?getElementById\('(sqprice_[^']+)'\)",
    re.S,
)
_STOCKQ_ROW_RE = re.compile(r"<tr[^>]*>(.*?)</tr>", re.S | re.I)
_STOCKQ_DATE_RE = re.compile(r"(20\d\d)/(\d\d)/(\d\d)")
_STOCKQ_ID_RE = re.compile(r'id="(sqprice_[^"]+)"')


def _stockq_float(text):
    if text is None:
        return None
    try:
        return float(str(text).replace(",", "").strip())
    except ValueError:
        return None


def _stockq_parse_history(html_text):
    """Parse a StockQ index detail page into [(date, close, change_pct)].

    Dates are the history table's YYYY/MM/DD cells, newest first. Each
    Price/Change% cell holds an empty <span id="sqprice_..."> filled by an
    inline decoder script in the same cell; the script's pieces+seed are
    decoded here. Rows whose values cannot be decoded are kept with None
    so the caller rejects them instead of silently shifting dates.
    """
    decoded = {}
    for match in _STOCKQ_DECODER_RE.finditer(html_text):
        pieces = re.findall(r"'([^']*)'", match.group(1))
        value = _stockq_decode_value(pieces, int(match.group(2)))
        if value is not None:
            decoded[match.group(3)] = value
    rows = []
    for row_match in _STOCKQ_ROW_RE.finditer(html_text):
        row_html = row_match.group(1)
        date_match = _STOCKQ_DATE_RE.search(row_html)
        if not date_match:
            continue
        date_iso = f"{date_match.group(1)}-{date_match.group(2)}-{date_match.group(3)}"
        ids = _STOCKQ_ID_RE.findall(row_html)
        if not ids:
            continue
        close = _stockq_float(decoded.get(ids[0]))
        pct = _stockq_float(decoded.get(ids[1])) if len(ids) > 1 else None
        rows.append((date_iso, close, pct))
    return rows


def _log_stockq_unusable(symbol: str, expected_date: str, response, reason: str) -> None:
    """Log what StockQ returned when its page cannot be used.

    The Stooq lesson (run #229): a 2xx response with no usable row and
    nothing logged is undiagnosable. Record the HTTP status, Content-Type,
    body length in bytes and a short snippet (newlines flattened, at most
    300 chars) so the next failure shows exactly what StockQ returned.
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
        f"[WARN] stockq fallback unusable {symbol} expected={expected_date} "
        f"reason={reason} status={status} content_type={content_type} "
        f"body_len={body_len} snippet={snippet!r}"
    )


def _quote_stockq(symbol: str, expected_date: str) -> dict | None:
    """Fetch the expected-date close from a StockQ index detail page.

    Yahoo stays primary; StockQ only fills the gap when Yahoo has no close
    for the expected date (e.g. Yahoo's 2026-12-10 ^N225/^KS11/^HSI bars
    were null). The row is selected by exact Date match; the newest row is
    never used, because it is an intraday partial bar while the session is
    still open. Change/pct come from the previous row in the table, which
    is the immediately older session because the table is newest-first.
    Returns None when the expected-date row is absent, the fetch fails, or
    the page is unparseable: the quote is then unavailable; a StockQ
    previous-session row is never substituted. The request uses a
    desktop-browser User-Agent (see _STOCKQ_HEADERS); when the response
    cannot be used, the status, content type and a body snippet are logged
    so the failure is diagnosable.
    """
    code = _STOCKQ_SYMBOLS.get(symbol)
    if not code:
        return None
    try:
        r = requests.get(
            f"https://m.stockq.org/index/{code}.php",
            headers=_STOCKQ_HEADERS, timeout=_budget.require(20, tier=0, label='stockq', domain=_budget.MARKET_QUOTES_DOMAIN),
        )
        r.raise_for_status()
        rows = _stockq_parse_history(r.text)
        target_idx = None
        for idx, (date_iso, _close, _pct) in enumerate(rows):
            if date_iso == expected_date:
                target_idx = idx
                break
        if target_idx is None:
            _log_stockq_unusable(symbol, expected_date, r, "expected-date row not found")
            return None
        # The table is newest-first, so the previous session sits right
        # after the target row; the target must not be the last row.
        prev_idx = target_idx + 1
        if prev_idx >= len(rows):
            _log_stockq_unusable(symbol, expected_date, r, "expected-date row is last row (no previous close)")
            return None
        close = rows[target_idx][1]
        prev_close = rows[prev_idx][1]
        if close is None or prev_close in (None, 0):
            _log_stockq_unusable(symbol, expected_date, r, "close or previous close missing")
            return None
        change = close - prev_close
        return {
            "symbol": symbol, "price": close, "change": change,
            "pct": change / prev_close * 100, "date": expected_date,
            "retrieved_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "source": _STOCKQ_SOURCE_LABEL, "ok": True,
        }
    except Exception as e:  # noqa: BLE001
        print(f"[WARN] stockq fallback {symbol} failed: {e}")
        return None


def _refresh_stockq_fallback(market_data: dict, expected_asia: dict[str, str | None],
                             expected_us_session: str | None = None) -> None:
    """Try StockQ detail pages for Asia/US index quotes Yahoo could not make fresh.

    Runs after the Yahoo chart-meta fallback and before _apply_asia_freshness,
    so a StockQ expected-date close is used as fresh data; when neither source
    has the expected-date close the quote stays unavailable (no lagged
    retention). All five Asia and six US indices are covered.
    """
    pending: dict[str, str] = {}
    for group in ("亞洲主要指數", "美股指數"):
        for _, q in market_data.get(group, []):
            symbol = q.get("symbol")
            if symbol not in _STOCKQ_SYMBOLS:
                expected = None
            elif group == "美股指數":
                expected = expected_us_session
            else:
                expected = expected_asia.get(symbol)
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
    with ThreadPoolExecutor(max_workers=5) as executor:
        fetched = list(executor.map(
            lambda item: _quote_stockq(item[0], item[1]), pending.items()
        ))
    fallback = dict(zip(pending.keys(), fetched))
    accepted = 0
    for group in ("亞洲主要指數", "美股指數"):
        for _, q in market_data.get(group, []):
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
                q["stockq_fallback"] = True
                accepted += 1
                print(f"[INFO] stockq fallback accepted {symbol} date={expected}")
            else:
                actual = candidate.get("date") if candidate else "no_quote"
                print(
                    f"[WARN] stockq fallback not accepted {symbol} "
                    f"expected={expected} actual={actual}"
                )
    elapsed = (datetime.now(timezone.utc) - started).total_seconds()
    print(
        f"[TIMING] source=us_market.stockq_fallback elapsed={elapsed:.2f}s "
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


def _apply_session_freshness(rows: list[tuple], expected_session: str | None,
                             market_label: str = "美國") -> list[tuple]:
    """Reject quotes not dated on the expected fully closed US equity session.

    Applies to every NYSE-session group （美股指數 and 台灣相關ADR alike).
    2026-12-23: S&P 500 / Dow Jones carried 2026-12-21 closes in the
    T0=2026-12-22 report and counted as zero missing because only Asia
    and ADR rows had a freshness gate; the US index group had none.
    """
    for name, q in rows:
        actual_date = q.get("date")
        if q.get("price") is None:
            # A missing quote is also authoritative unavailable. Mark it stale so
            # same-T0 merge cannot silently refill an older ADR value.
            if expected_session is None:
                reason = f"{name}本次未取得報價，且無法驗證{market_label}交易日（交易日曆不可用）"
            else:
                reason = f"{name}本次未取得可驗證報價（{market_label}最近已收盤交易日 {expected_session}）"
        elif expected_session and actual_date == expected_session:
            continue
        elif expected_session is None:
            reason = f"{name}無法驗證{market_label}交易日（交易日曆不可用）"
        else:
            reason = f"{name}資料日期 {actual_date or '缺失'} 與{market_label}最近已收盤交易日 {expected_session} 不一致（寧可缺失，不沿用過時數據，已排除）"
        q["stale"] = True
        q["stale_reason"] = reason
        q["price"] = None
        q["change"] = None
        q["pct"] = None
        q["ok"] = False
        q["source"] = f"Yahoo Finance Chart API（{reason}，已排除）"
    return rows


def _apply_adr_freshness(rows: list[tuple], expected_session: str | None) -> list[tuple]:
    """Reject ADR quotes not dated on the latest fully closed US equity session."""
    return _apply_session_freshness(rows, expected_session, "美國")


# Groups quoted around the clock （期貨/FX/商品/BTC): their exchange-local
# date legitimately runs at or after T0 at report time, so the gate is a
# floor, not an exact session. A date before T0 is a stale vendor payload.
CONTINUOUS_GROUPS = ("美股指數期貨", "主要匯率", "原油黃金Bitcoin")
SESSION_GROUPS = ("美股指數", "台灣相關ADR")


def _apply_continuous_freshness(rows: list[tuple], floor_date: str | None) -> list[tuple]:
    """Reject continuous-market quotes dated before T0 (stale payload).

    A missing price is left alone: same-T0 protect merge may still fill it
    from the published report. A present price with an old (or missing)
    date is authoritative stale and must not be carried or counted fresh.
    """
    if floor_date is None:
        return rows
    for name, q in rows:
        if q.get("price") is None:
            continue
        actual_date = q.get("date")
        if actual_date and actual_date >= floor_date:
            continue
        reason = (f"{name}資料日期 {actual_date or '缺失'} 早於 T0 {floor_date}"
                  "（寧可缺失，不沿用過時數據，已排除）")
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
            elif group in SESSION_GROUPS:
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
        # Anchor to T0 like Asia: the US session dated T0 closes before the
        # next Taiwan morning report, and a delayed/historical rerun must
        # not demand a session newer than T0. Without T0, wall clock.
        if expected_date is not None:
            expected_us_session = _expected_exchange_session_on_or_before(
                "NYSE", expected_date)
        else:
            expected_us_session = _expected_us_session_date(now_utc)
    except Exception as e:  # noqa: BLE001
        print(f"[WARN] NYSE calendar unavailable; US session freshness fails closed: {e}")
        expected_us_session = None

    out: dict = {}
    with ThreadPoolExecutor(max_workers=5) as ex:
        for group, items in GROUPS.items():
            def _fetch_item(item):
                name, symbol = item
                if group == "亞洲主要指數":
                    expected = expected_asia.get(symbol)
                elif group in SESSION_GROUPS:
                    expected = expected_us_session
                else:
                    expected = None
                return name, quote(symbol, expected_date=expected)
            out[group] = list(ex.map(_fetch_item, items))

    _refresh_stale_market_quotes(out, expected_asia, expected_us_session)
    _refresh_stockq_fallback(out, expected_asia, expected_us_session)
    if "亞洲主要指數" in out:
        out["亞洲主要指數"] = _apply_asia_freshness(out["亞洲主要指數"], expected_asia, previous_asia)
    for group in SESSION_GROUPS:
        if group in out:
            out[group] = _apply_session_freshness(
                out[group], expected_us_session, "美國")
    for group in CONTINUOUS_GROUPS:
        if group in out:
            out[group] = _apply_continuous_freshness(out[group], expected_date)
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

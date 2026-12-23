#!/usr/bin/env python3
"""
V9 Pro Builder - 17因子 + VIX動態 + RSI/MACD + SQLite真DB + 42個可見區塊全動態 + 6頁 + 機構級圖表
基於 daily-premarket-analysis-v8 (2026-10-28最新版) 升級到 daily-premarket-analysis-v9-pro
母版改成純 React + window.DASHBOARD_DATA，無範例數據，Python 只產 data.json，符合 Output Path Rule: dashboards/ 唯一

Skill: daily-premarket-analysis-v9-pro (參考 v8 pro skill 2026-10-28)
- 17因子：基礎15因子 + RSI 3% + MACD 3% = 17F，VIX動態，基差過大假多 7%->2%
- 方案C：Yahoo ^TWII 3個月 → FinMind 4個月 → SQLite DB 3層備援（歷史深度需≥26日供MACD)，全失敗 weight 0% 15因子運算
- SQLite真DB：v9_pro_history，真勝率10天回測，歷史相似度
- 42個可見區塊全動態 + 20模板輪替 + 權重回測，20句型 day_hash%20避免重複
- 6頁結構：總覽/現貨/重要市場/期貨/選擇權/綜合分析，按 DATA_REPORT 四大類對位
- 每區塊 圖表 + 分析→判斷→操作，機構級 Donut/Lollipop/Gauge/SparklineTable/Candlestick/Butterfly/Mountain/Depth/Ladder/Heatmap/Gauge (Bias半圓儀表仿附圖)
- 防重疊：measureText預留4px，三欄固定寬，數值條外，文字不重疊
- 純 React 母版：templates/v9-pro-react-template.html 31KB，無46096等範例數據
- 產出：dashboards/data-YYYYMMDD.json 34KB + dashboards/v9_pro_history.db
- 今日實測：20261028 加權47035 +2.04% 外資+159.6 Bias55 PCR1.09 CallWall47000 PutWall46700
"""

import pathlib, re, json, argparse, sys, glob, time
from datetime import datetime, timedelta, timezone
import sqlite3, math, tempfile

# ===== 技術指標 3層備援 (方案C) =====
def _t0_iso_date(t0_date):
    if not t0_date:
        return None
    return _normalize_t0_date(str(t0_date).replace('-', ''))


def _history_record_date(record):
    value=record.get('date')
    if value:
        try:
            return datetime.strptime(str(value)[:10], '%Y-%m-%d').strftime('%Y-%m-%d')
        except ValueError:
            return None
    ts=record.get('ts')
    if ts is not None:
        try:
            taipei=timezone(timedelta(hours=8))
            return datetime.fromtimestamp(float(ts), taipei).strftime('%Y-%m-%d')
        except (TypeError, ValueError, OverflowError, OSError):
            return None
    return None


def _filter_history_to_t0(records, t0_date):
    """Keep only dated technical observations on or before the DATA_REPORT T0."""
    t0_iso=_t0_iso_date(t0_date)
    if not t0_iso:
        return list(records or [])
    filtered=[]
    for record in records or []:
        trade_date=_history_record_date(record)
        if trade_date and trade_date<=t0_iso:
            item=dict(record)
            item['date']=trade_date
            filtered.append(item)
    return sorted(filtered, key=lambda item: item['date'])


def _history_matches_t0(records, t0_date):
    """Require the newest technical observation to match the report T0."""
    t0_iso=_t0_iso_date(t0_date)
    return bool(records and t0_iso and _history_record_date(records[-1]) == t0_iso)


def fetch_yahoo_twii_30d(t0_date=None, attempts=3):
    # Bounded retries alternating query1/query2 hosts (same pattern as
    # us_market._quote_chart_meta): Yahoo ^TWII failed outright in both
    # 2026-12-12 Actions builds, and a stale/insufficient payload from one
    # host may be fresh from the other. Worst case 3 attempts x 10s +
    # 2s/5s backoff = 37s, then the FinMind fallback takes over unchanged.
    # Seeding passes attempts=1: for old seed dates the range=3mo window
    # (anchored to today) deterministically holds <14 sessions before T0,
    # so retries can never succeed and only burn ~8s per date before the
    # FinMind fallback (run #824 seed step 10s -> 1m31s).
    import requests
    headers = {"User-Agent": "Mozilla/5.0"}
    hosts = ("query1.finance.yahoo.com", "query2.finance.yahoo.com",
             "query1.finance.yahoo.com")[:max(1, min(3, int(attempts)))]
    backoff = (2, 5)
    for attempt, host in enumerate(hosts, 1):
        try:
            url = f"https://{host}/v8/finance/chart/^TWII?range=3mo&interval=1d"
            resp = requests.get(url, headers=headers, timeout=10)
            if resp.status_code != 200:
                print(f"[V9-17F] Yahoo ^TWII failed {resp.status_code} (attempt {attempt}/{len(hosts)} {host})")
            else:
                data = resp.json()
                result = ((data.get('chart') or {}).get('result') or [{}])[0] or {}
                timestamps = result.get('timestamp', [])
                indicators = result.get('indicators', {}).get('quote', [{}])[0]
                closes = indicators.get('close', [])
                opens = indicators.get('open', []) or []
                highs = indicators.get('high', [])
                lows = indicators.get('low', [])
                volumes = indicators.get('volume', []) or []
                valid = []
                for i in range(len(closes)):
                    if closes[i] is not None:
                        ts=timestamps[i] if i < len(timestamps) else None
                        record={'close': float(closes[i]), 'open': float(opens[i]) if i < len(opens) and opens[i] is not None else None, 'high': float(highs[i]) if highs[i] is not None else None, 'low': float(lows[i]) if lows[i] is not None else None, 'volume': float(volumes[i]) if i < len(volumes) and volumes[i] is not None else None, 'ts': ts}
                        trade_date=_history_record_date(record)
                        if trade_date:
                            record['date']=trade_date
                        valid.append(record)
                valid=_filter_history_to_t0(valid,t0_date)
                if len(valid) < 14:
                    print(f"[V9-17F] Yahoo insufficient {len(valid)}/14 (attempt {attempt}/{len(hosts)} {host})")
                elif t0_date and not _history_matches_t0(valid, t0_date):
                    print(f"[V9-17F] Yahoo stale: latest={valid[-1].get('date') if valid else None}, required T0={_t0_iso_date(t0_date)} (attempt {attempt}/{len(hosts)} {host})")
                else:
                    print(f"[V9-17F] Yahoo fetched {len(valid)} days through T0={_t0_iso_date(t0_date) or 'latest'} (attempt {attempt}/{len(hosts)} {host})")
                    return valid
        except Exception as e:
            print(f"[V9-17F] Yahoo exception: {e} (attempt {attempt}/{len(hosts)} {host})")
        if attempt < len(hosts):
            time.sleep(backoff[attempt - 1])
    return None

def fetch_finmind_twii_history(t0_date=None):
    try:
        import requests
        end = _t0_iso_date(t0_date) or datetime.now(timezone(timedelta(hours=8))).strftime('%Y-%m-%d')
        end_dt=datetime.strptime(end,'%Y-%m-%d')
        # 120 calendar days ≈ 80+ trading sessions: comparable depth to the
        # Yahoo 3mo primary so EMA26/signal9 are converged on fallback days.
        # (The old 30-day window returned ~23 sessions < calc_macd's 26-close
        # minimum, silently disabling the MACD factor whenever Yahoo failed.)
        start = (end_dt - timedelta(days=120)).strftime('%Y-%m-%d')
        url = f"https://api.finmindtrade.com/api/v4/data?dataset=TaiwanStockPrice&data_id=TAIEX&start_date={start}&end_date={end}"
        resp = requests.get(url, timeout=10)
        if resp.status_code != 200:
            print(f"[V9-17F] FinMind failed {resp.status_code}")
            return None
        data = resp.json().get('data', [])
        if len(data) < 14:
            print(f"[V9-17F] FinMind insufficient {len(data)}/14")
            return None
        valid = []
        for d in data:
            try:
                valid.append({'date': str(d.get('date',''))[:10], 'close': float(d['close']), 'open': float(d['open']) if d.get('open') not in (None,'') else None, 'high': float(d['max']) if d.get('max') not in (None,'') else None, 'low': float(d['min']) if d.get('min') not in (None,'') else None, 'volume': float(d['Trading_Volume']) if d.get('Trading_Volume') not in (None,'') else None, 'ts': None})
            except (TypeError, ValueError, KeyError):
                continue
        valid=_filter_history_to_t0(valid,t0_date)[-90:]
        if len(valid) < 14:
            print(f"[V9-17F] FinMind insufficient after T0 filter: {len(valid)}/14")
            return None
        if t0_date and not _history_matches_t0(valid, t0_date):
            print(f"[V9-17F] FinMind stale: latest={valid[-1].get('date') if valid else None}, required T0={_t0_iso_date(t0_date)}")
            return None
        print(f"[V9-17F] FinMind fetched {len(valid)} days through T0={_t0_iso_date(t0_date) or 'latest'}")
        return valid
    except Exception as e:
        print(f"[V9-17F] FinMind exception: {e}")
        return None

def fetch_db_history(t0_date=None):
    try:
        for p in [pathlib.Path("dashboards/v9_pro_history.db"), pathlib.Path("/tmp/dashboards/v9_pro_history.db")]:
            if p.exists():
                conn = sqlite3.connect(str(p))
                t0_iso=_t0_iso_date(t0_date)
                # LIMIT 90 (was 30): use the full stored history so EMA26 is
                # converged for MACD on DB-fallback days, same as other layers.
                if t0_iso:
                    rows = conn.execute("SELECT date,spot_close FROM v9_pro_history WHERE date<=? ORDER BY date DESC LIMIT 90",(t0_iso,)).fetchall()
                else:
                    rows = conn.execute("SELECT date,spot_close FROM v9_pro_history ORDER BY date DESC LIMIT 90").fetchall()
                conn.close()
                if len(rows) >=14:
                    valid = [{'date': r[0], 'close': float(r[1]), 'open': None, 'high': None, 'low': None, 'volume': None, 'ts': None} for r in reversed(rows)]
                    if t0_date and not _history_matches_t0(valid, t0_date):
                        print(f"[V9-17F] DB history stale: latest={valid[-1].get('date') if valid else None}, required T0={t0_iso}")
                        continue
                    print(f"[V9-17F] DB fallback {len(valid)} days from {p}")
                    return valid
        print("[V9-17F] V9 DB not found for fallback")
        return None
    except Exception as e:
        print(f"[V9-17F] V9 DB fallback exception: {e}")
        return None

def calc_rsi(closes, period=14):
    try:
        if len(closes) < period+1: return None
        gains=[]; losses=[]
        for i in range(1,len(closes)):
            diff=closes[i]-closes[i-1]
            if diff>0: gains.append(diff); losses.append(0)
            else: gains.append(0); losses.append(abs(diff))
        avg_gain=sum(gains[:period])/period
        avg_loss=sum(losses[:period])/period
        if avg_loss==0: return 100.0
        for i in range(period,len(gains)):
            avg_gain=(avg_gain*(period-1)+gains[i])/period
            avg_loss=(avg_loss*(period-1)+losses[i])/period
        if avg_loss==0: return 100.0
        rs=avg_gain/avg_loss
        return round(100-(100/(1+rs)),2)
    except: return None

def calc_macd(closes):
    try:
        def ema(data,period):
            k=2/(period+1)
            vals=[data[0]]
            for price in data[1:]: vals.append(price*k+vals[-1]*(1-k))
            return vals
        if len(closes)<26: return None,None,None
        ema12=ema(closes,12); ema26=ema(closes,26)
        dif=[ema12[i]-ema26[i] for i in range(len(closes))]
        signal=ema(dif,9)
        return round(dif[-1],2), round(signal[-1],2), round(dif[-1]-signal[-1],2)
    except: return None,None,None

def calc_kd(highs,lows,closes,period=9):
    try:
        if len(closes)<period: return None,None
        rsvs=[]
        for i in range(period-1,len(closes)):
            ph=max(highs[i-period+1:i+1]); pl=min(lows[i-period+1:i+1])
            rsv=50 if ph==pl else (closes[i]-pl)/(ph-pl)*100
            rsvs.append(rsv)
        k=50; d=50
        for rsv in rsvs:
            k=(2/3)*k+(1/3)*rsv; d=(2/3)*d+(1/3)*k
        return round(k,2), round(d,2)
    except: return None,None

def _calc_volume_ratio(volumes):
    """T0 volume vs the mean of the prior 20 sessions (None when unverifiable).

    Needs >=15 sessions with a positive T0 volume and >=14 positive prior
    sessions. A zero/None T0 volume (e.g. a Yahoo glitch bar) is missing data,
    never a ratio of 0.
    """
    if not volumes or len(volumes) < 15:
        return None
    today = volumes[-1]
    if today is None or today <= 0:
        return None
    prior = [v for v in (volumes[-21:-1] if len(volumes) >= 21 else volumes[:-1]) if v is not None and v > 0]
    if len(prior) < 14:
        return None
    baseline = sum(prior) / len(prior)
    if baseline <= 0:
        return None
    return round(today / baseline, 4)


def fetch_technical_indicators_with_fallback(t0_date=None, yahoo_attempts=3):
    print("[V9-17F] Fetching technical indicators 3-layer fallback...")
    data=None; source="none"
    data=fetch_yahoo_twii_30d(t0_date, attempts=yahoo_attempts)
    if data: source="yahoo"
    else:
        data=fetch_finmind_twii_history(t0_date)
        if data: source="finmind"
        else:
            data=fetch_db_history(t0_date)
            if data: source="db"
    if not data:
        print("[V9-17F] All 3 layers failed, RSI/MACD weight 0% -> 15 factors")
        return {'rsi':None,'macd':None,'macd_signal':None,'macd_hist':None,'k':None,'d':None,'source':'none','closes':[],'opens':[],'dates':[],'latest_date':None,'valid':False,'volumes':[],'volume_ratio':None}
    closes=[d['close'] for d in data]; opens=[d.get('open') for d in data]; highs=[d.get('high') for d in data]; lows=[d.get('low') for d in data]
    volumes=[d.get('volume') for d in data]
    # Volume ratio: T0 session volume vs the mean of the prior 20 sessions.
    volume_ratio=_calc_volume_ratio(volumes)
    rsi=calc_rsi(closes,14); macd,macd_signal,macd_hist=calc_macd(closes)
    ohlc_valid=all(h is not None and l is not None for h,l in zip(highs,lows))
    k,d=calc_kd(highs,lows,closes,9) if ohlc_valid else (None,None)
    print(f"[V9-17F] Tech RSI={rsi} MACD={macd}/{macd_signal} hist={macd_hist} K={k} D={d} source={source}")
    dates=[_history_record_date(item) for item in data]
    latest_date=dates[-1] if dates else None
    return {'rsi':rsi,'macd':macd,'macd_signal':macd_signal,'macd_hist':macd_hist,'k':k,'d':d,'source':source,'closes':closes,'opens':opens,'highs':highs,'lows':lows,'dates':dates,'latest_date':latest_date,'valid':any(v is not None for v in (rsi,macd,macd_hist,k,d)),'validity':{'rsi':rsi is not None,'macd':macd is not None and macd_signal is not None and macd_hist is not None,'kd':k is not None and d is not None},'raw':data,'volumes':volumes,'volume_ratio':volume_ratio}

# ===== SQLite真DB + 歷史相似度 + 無DB回退 =====
def _ensure_history_table(conn, table_name):
    """Create or migrate a history table without hiding non-schema database errors."""
    if table_name != 'v9_pro_history':
        raise ValueError(f"Unsupported history table: {table_name}")
    conn.execute(f"""
        CREATE TABLE IF NOT EXISTS {table_name} (
            date TEXT PRIMARY KEY,
            bias INTEGER,
            spot_close REAL,
            spot_pct REAL,
            foreign_spot REAL,
            foreign_fut INTEGER,
            pcr REAL,
            gex REAL,
            put_wall INTEGER,
            vix REAL,
            rsi REAL,
            macd REAL,
            k REAL,
            d REAL,
            next_day_pct REAL,
            factor_wins TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    required={
        'bias':'INTEGER','spot_close':'REAL','spot_pct':'REAL',
        'foreign_spot':'REAL','foreign_fut':'INTEGER','pcr':'REAL',
        'gex':'REAL','put_wall':'INTEGER','vix':'REAL','rsi':'REAL',
        'macd':'REAL','k':'REAL','d':'REAL','next_day_pct':'REAL',
        'factor_wins':'TEXT',
        'correlation_eligible':'INTEGER',
        'created_at':'TIMESTAMP'
    }
    existing={row[1] for row in conn.execute(f"PRAGMA table_info({table_name})").fetchall()}
    if 'date' not in existing:
        raise sqlite3.DatabaseError(f"{table_name} is missing required primary-key column 'date'")
    for column,sql_type in required.items():
        if column not in existing:
            conn.execute(f"ALTER TABLE {table_name} ADD COLUMN {column} {sql_type}")

def init_db(db_path="dashboards/v9_pro_history.db"):
    """Initialize the V9-only history schema; never return a partial fallback DB."""
    conn=None
    try:
        pathlib.Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        conn=sqlite3.connect(db_path)
        _ensure_history_table(conn,'v9_pro_history')
        # factor_performance was dead schema (created, never written; the
        # optimizer computes live from v9_pro_history). Drop it from DBs
        # created before 2026-12-12 so the file matches the live schema.
        conn.execute("DROP TABLE IF EXISTS factor_performance")
        conn.commit()
        return conn
    except (sqlite3.Error, OSError) as e:
        print(f"[V9-17F] init_db error: {type(e).__name__}: {e}")
        if conn is not None:
            conn.close()
        return None

def get_db_status(db_path="dashboards/v9_pro_history.db"):
    try:
        for p in [pathlib.Path(db_path), pathlib.Path("/tmp/dashboards/v9_pro_history.db")]:
            if p.exists():
                conn=sqlite3.connect(str(p))
                count=conn.execute("SELECT COUNT(*) FROM v9_pro_history").fetchone()[0]
                filled=conn.execute("SELECT COUNT(*) FROM v9_pro_history WHERE next_day_pct IS NOT NULL").fetchone()[0]
                conn.close()
                return {'exists':True,'rows':count,'filled':filled,'mode':'db' if count>=3 else 'no-db-partial','path':str(p)}
        return {'exists':False,'rows':0,'filled':0,'mode':'no-db','path':''}
    except (sqlite3.Error, OSError) as e:
        print(f"[V9-17F] DB status error: {type(e).__name__}: {e}")
        return {'exists':False,'rows':0,'filled':0,'mode':'no-db-error','path':''}

def _normalize_t0_date(t0_date):
    """Validate workflow/report T0 date (YYYYMMDD) and return SQLite ISO date."""
    try:
        return datetime.strptime(str(t0_date), '%Y%m%d').strftime('%Y-%m-%d')
    except (TypeError, ValueError):
        raise ValueError(f"Invalid T0 date {t0_date!r}; expected YYYYMMDD")

def calculate_historical_correlation(db_path="dashboards/v9_pro_history.db", min_samples=30, lookback=60, as_of_date=None):
    """Calculate pairwise Pearson correlations; sample shortage never blocks output."""
    fields = [
        ("大盤漲跌幅", "spot_pct"), ("外資現貨", "foreign_spot"),
        ("外資期貨", "foreign_fut"), ("選擇權 PCR", "pcr"),
        ("VIX", "vix"), ("RSI", "rsi"), ("KD-K", "k"), ("KD-D", "d"),
    ]
    conn = None
    try:
        conn = init_db(db_path)
        if not conn:
            return {"labels": [], "matrix": [], "sample_counts": [], "desc": "歷史資料庫不可用；歷史資料累積中"}
        t0_iso = _t0_iso_date(as_of_date)
        query = ("SELECT " + ",".join(column for _, column in fields) +
                 " FROM v9_pro_history " + ("WHERE date<=? " if t0_iso else "") +
                 "ORDER BY date DESC LIMIT ?")
        params = (t0_iso, max(1, min(60, int(lookback)))) if t0_iso else (max(1, min(60, int(lookback))),)
        rows = conn.execute(query, params).fetchall()
        conn.close()
        conn = None
        samples = []
        for row in reversed(rows):
            values = []
            for value in row:
                try:
                    number = float(value)
                    values.append(number if math.isfinite(number) else None)
                except (TypeError, ValueError, OverflowError):
                    values.append(None)
            samples.append(values)
        # DASHBOARD_UNIT_MAP block 41: a correlation matrix must not be
        # fabricated from fewer than 5 complete samples (all 8 indicators
        # present). Future rows are already excluded by the T0 filter above,
        # so a future-only DB yields 0 complete samples here.
        complete_samples = sum(1 for row in samples if all(value is not None for value in row))
        if complete_samples < 5:
            return {"labels": [], "matrix": [], "sample_counts": [],
                    "computable_pairs": 0,
                    "min_reference_samples": int(min_samples),
                    "desc": f"歷史資料累積中｜目前 {complete_samples}/5 筆完整有效樣本；未達 5 筆不產生相關矩陣"}
        labels = [name for name, _ in fields]
        size = len(fields)
        matrix = [[None for _ in range(size)] for _ in range(size)]
        counts = [[0 for _ in range(size)] for _ in range(size)]
        for i in range(size):
            for j in range(i, size):
                paired = [(row[i], row[j]) for row in samples if row[i] is not None and row[j] is not None]
                n = len(paired)
                counts[i][j] = counts[j][i] = n
                if n < 2:
                    continue
                xs = [pair[0] for pair in paired]
                ys = [pair[1] for pair in paired]
                dx = [value - sum(xs) / n for value in xs]
                dy = [value - sum(ys) / n for value in ys]
                denom = math.sqrt(sum(v*v for v in dx) * sum(v*v for v in dy))
                if denom <= 1e-12:
                    continue
                corr = sum(a*b for a, b in zip(dx, dy)) / denom
                matrix[i][j] = matrix[j][i] = round(max(-1.0, min(1.0, corr)), 4)
        # Summarize every off-diagonal pair, including pairs whose coefficient
        # is undefined because one indicator has zero variance.
        pair_counts = [counts[i][j] for i in range(size) for j in range(i+1, size)]
        min_pair = min(pair_counts) if pair_counts else 0
        max_pair = max(pair_counts) if pair_counts else 0
        computable_pairs = sum(
            1 for i in range(size) for j in range(i+1, size)
            if matrix[i][j] is not None
        )
        if not samples:
            desc = "歷史資料累積中｜目前 0 筆有效觀測；不顯示虛構相關係數"
        elif not pair_counts or max_pair == 0:
            desc = f"歷史資料累積中｜最近 {len(samples)} 筆；目前沒有有效配對樣本"
        else:
            confidence = "參考樣本達 30 筆" if min_pair >= 30 else ("樣本偏少，僅供探索性觀察" if min_pair < 5 else "樣本有限，解讀須保守")
            coefficient_note = (
                f"可計算係數 {computable_pairs}/28 組"
                if computable_pairs else "目前無可計算係數（樣本不足或指標無變異）"
            )
            desc = f"Pearson 相關係數｜最多回看 {len(samples)} 筆｜全部有效配對樣本數 {min_pair}–{max_pair} 筆｜{coefficient_note}｜{confidence}"
        return {"labels": labels, "matrix": matrix, "sample_counts": counts,
                "computable_pairs": computable_pairs,
                "min_reference_samples": int(min_samples), "desc": desc}
    except (sqlite3.Error, OSError, ValueError, TypeError) as e:
        return {"labels": [], "matrix": [], "sample_counts": [],
                "desc": f"相關性資料讀取失敗：{type(e).__name__}；不影響報表產出"}
    finally:
        if conn is not None:
            conn.close()


# ===== TWSE trading-calendar gate for history labels / ingestion =====
# next_day_pct must mean "return to the NEXT TRADING DAY's close". Before
# 2026-12-12 it meant "return to the next available report's close", so
# labels spanning report gaps covered 2/5/8 sessions (2026-11-30 was
# labeled -5.45% over 8 sessions; the true next day was +1.02%) and the
# similarity / win-rate consumers ate those wrong labels. Labeling is now
# adjacency-gated against the src/t0.py TWSE calendar, and seeding skips
# reports dated on confirmed non-trading days.
#
# Calendar-unavailable behavior follows the user's governing rule (honest
# missing over wrong data): labeling is skipped (rows stay NULL) rather
# than writing a possibly-wrong label; ingestion proceeds as before (do
# not silently drop data on an unknown calendar). load_closed failures are
# memoized per process: src.t0 does not cache failures, and re-trying two
# dead endpoints for every seeded row would stall the build. The timeout
# is short because this gate is advisory — a slow calendar means skipped
# labels, never a blocked dashboard.
_CALENDAR_TIMEOUT_SECONDS = 5
_calendar_closed_cache = {}  # year -> set[str] | None (None = unavailable)
# Test/self-test hook: {year: set[str] | None}; a year absent from the dict
# is treated as calendar-unavailable. None (default) = live calendar.
_CALENDAR_CLOSED_OVERRIDE = None

def _trading_calendar_closed(year):
    """Closed-day ISO set for `year`, or None when the calendar is unavailable."""
    if _CALENDAR_CLOSED_OVERRIDE is not None:
        return _CALENDAR_CLOSED_OVERRIDE.get(year)
    if year in _calendar_closed_cache:
        return _calendar_closed_cache[year]
    closed = None
    try:
        _repo_root = str(pathlib.Path(__file__).resolve().parent.parent)
        if _repo_root not in sys.path:
            sys.path.insert(0, _repo_root)
        from src import t0 as _t0
        result = _t0.load_closed(year, timeout=_CALENDAR_TIMEOUT_SECONDS)
        # load_closed returns an empty set on total failure and records the
        # reason in _LAST_CAL_ERROR; the empty set alone must never be read
        # as "no holidays this year".
        if _t0._LAST_CAL_ERROR:
            print(f"[V9-17F] trading calendar {year} unavailable: {_t0._LAST_CAL_ERROR}")
        else:
            closed = set(result)
    except Exception as e:
        print(f"[V9-17F] trading calendar {year} unavailable: {type(e).__name__}: {e}")
    _calendar_closed_cache[year] = closed
    return closed

def _is_trading_day_iso(iso):
    """True/False for a confirmed trading/non-trading day; None if unknown."""
    day = datetime.strptime(iso, '%Y-%m-%d').date()
    if day.weekday() >= 5:
        return False
    closed = _trading_calendar_closed(day.year)
    if closed is None:
        return None
    return iso not in closed

def _prev_trading_day_iso(iso):
    """ISO date of the trading day before `iso`; None if calendar unknown."""
    cursor = datetime.strptime(iso, '%Y-%m-%d').date()
    for _ in range(31):  # longest TWSE closure (Lunar New Year) is ~11 days
        cursor -= timedelta(days=1)
        status = _is_trading_day_iso(cursor.isoformat())
        if status is None:
            return None
        if status:
            return cursor.isoformat()
    return None

def _session_gap(row_iso, label_iso):
    """Trading sessions from row_iso (exclusive) to label_iso (inclusive).

    1 means adjacent. None when the calendar cannot answer.
    """
    cursor = datetime.strptime(row_iso, '%Y-%m-%d').date()
    end = datetime.strptime(label_iso, '%Y-%m-%d').date()
    gap = 0
    while cursor < end:
        cursor += timedelta(days=1)
        status = _is_trading_day_iso(cursor.isoformat())
        if status is None:
            return None
        if status:
            gap += 1
        if gap > 366:
            return None
    return gap

def _next_day_label_gate(row_iso, label_iso):
    """(allowed, reason): may label_iso's close label row_iso's next_day_pct?

    Allowed only when label_iso is the next TWSE trading day after row_iso
    (prev_trading_day(label_iso) == row_iso). Calendar unavailable -> not
    allowed: an honest NULL beats a possibly-wrong label.
    """
    prev = _prev_trading_day_iso(label_iso)
    if prev is None:
        return False, "trading calendar unavailable"
    if prev == row_iso:
        return True, ""
    gap = _session_gap(row_iso, label_iso)
    gap_text = f"{gap} sessions" if gap is not None else "unknown session gap"
    return False, f"not adjacent trading days ({gap_text})"

def _spot_ohlc_value(spot, key):
    """Numeric spot OHLC field, or None when unavailable/unparseable."""
    try:
        value = float((spot or {}).get(key))
    except (TypeError, ValueError):
        return None
    return value if math.isfinite(value) else None

def _suspect_duplicate_spot(candidate_spot, previous_spot):
    """(suspect, evidence): is candidate a stale duplicate of previous?

    A published TWSE calendar cannot list unscheduled no-trade days
    (e.g. weather closures): 2026-10-23 is officially a trading day, yet
    Yahoo/FinMind have no 10/23 bar and its DATA_REPORT carries 10/22's
    close verbatim (46,041.43) with open/high/low unavailable. Such a
    report must not seed into history (it zeroed 10/22's next-day label).

    Rule: spot close exactly equal to the previous kept report's close
    AND (candidate open unavailable OR candidate open/high/low all
    unavailable OR candidate open/high/low all exactly equal to the
    previous report's). Exact-close equality alone is not enough: a
    legit flat-close day has a present, differing open and is kept.
    """
    close = _spot_ohlc_value(candidate_spot, 'close')
    prev_close = _spot_ohlc_value(previous_spot, 'close')
    if close is None or prev_close is None or close != prev_close:
        return False, ""
    ohl = {key: _spot_ohlc_value(candidate_spot, key)
           for key in ('open', 'high', 'low')}
    prev_ohl = {key: _spot_ohlc_value(previous_spot, key)
                for key in ('open', 'high', 'low')}
    if all(value is None for value in ohl.values()):
        reason = "open/high/low all unavailable"
    elif ohl['open'] is None:
        reason = "open unavailable"
    elif all(ohl[key] is not None and ohl[key] == prev_ohl[key]
             for key in ohl):
        reason = "open/high/low all exactly equal to previous report"
    else:
        return False, ""
    evidence = (f"close {close:,.2f} identical to previous report; {reason}; "
                f"candidate O/H/L={ohl['open']}/{ohl['high']}/{ohl['low']}, "
                f"previous O/H/L={prev_ohl['open']}/{prev_ohl['high']}/{prev_ohl['low']}")
    return True, evidence

def save_today_to_db(bias, signals, tech, t0_date, db_path="dashboards/v9_pro_history.db"):
    try:
        date_str=_normalize_t0_date(t0_date)
        # Non-trading-day guard: a report dated on a confirmed TWSE closure
        # (e.g. a duplicate of the prior day) must not become a history row.
        # Calendar unknown (None) proceeds as before; seeding/main log that
        # case, so stay silent here to avoid per-row warning spam.
        if _is_trading_day_iso(date_str) is False:
            print(f"[V9-17F] DB save skipped: {date_str} is not a TWSE trading day")
            return False
        conn=init_db(db_path)
        if not conn: return False
        # T0 report date is authoritative; do not use runner's wall-clock date.
        existing=conn.execute("SELECT date FROM v9_pro_history WHERE date=?", (date_str,)).fetchone()
        if existing:
            print(f"[V9-17F] V9 DB T0 {date_str} already exists, skip")
            conn.close(); return True
        table='v9_pro_history'
        corr_fields = (
            signals.get('spot_pct'), signals.get('foreign'), signals.get('foreign_futures'),
            signals.get('pcr'), signals.get('vix'), tech.get('rsi'), tech.get('k'), tech.get('d')
        )
        try:
            correlation_eligible = int(all(
                value is not None and str(value).strip() != "" and math.isfinite(float(value))
                for value in corr_fields
            ))
        except (TypeError, ValueError, OverflowError):
            correlation_eligible = 0
        conn.execute(f"""
            INSERT INTO {table} (
                date,bias,spot_close,spot_pct,foreign_spot,foreign_fut,pcr,gex,put_wall,vix,rsi,macd,k,d,correlation_eligible
            ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            date_str,bias,signals.get('spot_close'),signals.get('spot_pct'),signals.get('foreign'),
            signals.get('foreign_futures'),signals.get('pcr'),signals.get('gex'),signals.get('put_wall'),
            signals.get('vix'),tech.get('rsi'),tech.get('macd'),tech.get('k'),tech.get('d'),correlation_eligible
        ))
        conn.commit(); conn.close()
        print(f"[V9-17F] DB saved T0 {date_str} bias={bias}")
        return True
    except Exception as e:
        print(f"[V9-17F] DB save error: {e}")
        return False

def update_next_day_pct(t0_date, t0_spot_close, db_path="dashboards/v9_pro_history.db"):
    """Label the latest earlier row with T0's close, adjacency-gated.

    Writes next_day_pct only when T0 is the next TWSE trading day after
    that row; across a report gap (or with the calendar unavailable) the
    row stays NULL instead of receiving a multi-session return mislabeled
    as next-day.
    """
    try:
        t0_iso=_normalize_t0_date(t0_date)
        current_close=float(t0_spot_close)
        if not math.isfinite(current_close) or current_close<=0:
            print("[V9-17F] update_next_day skipped: invalid T0 spot close")
            return False
        conn=init_db(db_path)
        if not conn: return False
        previous=conn.execute(
            "SELECT date,spot_close,next_day_pct FROM v9_pro_history WHERE date<? AND spot_close>0 ORDER BY date DESC LIMIT 1",
            (t0_iso,)
        ).fetchone()
        if not previous:
            conn.close(); return False
        # Only label the immediately latest prior V9 history row. Never skip a
        # previously labeled row and apply today's return to an older date.
        previous_date,previous_close,already_labeled=previous
        table='v9_pro_history'
        if already_labeled is not None:
            print(f"[V9-17F] update_next_day skipped: latest prior row {previous_date} is already labeled")
            conn.close(); return False
        allowed,reason=_next_day_label_gate(previous_date,t0_iso)
        if not allowed:
            print(f"[V9-17F] update_next_day skipped: {previous_date} -> {t0_iso} {reason}; label stays NULL")
            conn.close(); return False
        next_pct=(current_close-float(previous_close))/float(previous_close)*100
        conn.execute(f"UPDATE {table} SET next_day_pct=? WHERE date=?", (next_pct,previous_date))
        conn.commit(); conn.close()
        print(f"[V9-17F] DB updated {previous_date} next={next_pct:.2f}% using T0 {t0_iso}")
        return True
    except Exception as e:
        print(f"[V9-17F] DB update_next_day error: {e}")
        return False

def get_factor_win_rates_from_db(db_path="dashboards/v9_pro_history.db", as_of_date=None):
    """Return conservative, sample-gated historical directional hit rates."""
    try:
        conn=init_db(db_path)
        if not conn: return None
        t0_iso=_t0_iso_date(as_of_date)
        query=("SELECT spot_pct,foreign_spot,foreign_fut,pcr,next_day_pct FROM v9_pro_history "
               "WHERE next_day_pct IS NOT NULL " + ("AND date<? " if t0_iso else "") +
               "ORDER BY date DESC LIMIT 60")
        rows=conn.execute(query,(t0_iso,) if t0_iso else ()).fetchall()
        conn.close()
        wins={k:0 for k in ('spot_trend','foreign_spot','foreign_fut','pcr')}
        totals={k:0 for k in wins}
        for pct,foreign,foreign_fut,pcr,next_pct in rows:
            if next_pct is None: continue
            candidates=[]
            if pct is not None and abs(pct)>=1: candidates.append(('spot_trend',1 if pct>0 else -1))
            if foreign is not None and abs(foreign)>=200: candidates.append(('foreign_spot',1 if foreign>0 else -1))
            if foreign_fut is not None and abs(foreign_fut)>=50000: candidates.append(('foreign_fut',1 if foreign_fut>0 else -1))
            if pcr is not None and pcr<0.8: candidates.append(('pcr',-1))
            actual=1 if next_pct>0 else -1 if next_pct<0 else 0
            for key,predicted in candidates:
                totals[key]+=1
                if actual==predicted: wins[key]+=1
        rates={}
        for key,total in totals.items():
            if total>=8:
                rates[key]=(wins[key]+5.0)/(total+10.0)
        print(f"[V9-17F] SQLite optimizer: {len(rows)} labeled rows; eligible factor rates={rates}")
        return rates or None
    except Exception as e:
        print(f"[V9-17F] DB get win rates non-critical: {e}")
        return None



def find_historical_similarity(current_signals, db_path="dashboards/v9_pro_history.db", top_n=3, as_of_date=None):
    try:
        conn=init_db(db_path)
        if not conn: return None
        t0_iso=_t0_iso_date(as_of_date)
        query=("SELECT date,bias,spot_pct,foreign_spot,pcr,vix,next_day_pct FROM v9_pro_history "
               "WHERE next_day_pct IS NOT NULL " + ("AND date<? " if t0_iso else "") +
               "ORDER BY date DESC LIMIT 30")
        rows=conn.execute(query,(t0_iso,) if t0_iso else ()).fetchall()
        conn.close()
        if len(rows)<3:
            print(f"[V9-17F] Historical insufficient {len(rows)}/3")
            return None
        curr_bias=current_signals.get('bias',50); curr_pct=current_signals.get('spot_pct',0); curr_foreign=current_signals.get('foreign',0); curr_pcr=current_signals.get('pcr',0)
        scored=[]
        for date,bias,pct,foreign,pcr,vix,next_pct in rows:
            bias_diff=abs(bias-curr_bias); pct_diff=abs(pct-curr_pct); foreign_diff=abs(foreign-curr_foreign)/100; pcr_diff=abs(pcr-curr_pcr)*10
            sim=100-(bias_diff*0.5+pct_diff*2+foreign_diff*0.3+pcr_diff)
            scored.append((sim,date,bias,next_pct))
        scored.sort(reverse=True)
        top=scored[:top_n]
        if not top: return None
        avg_next=sum([s[3] for s in top])/len(top) if top else 0
        positive_rate=sum(1 for item in top if item[3]>0)/len(top) if top else 0
        negative_rate=sum(1 for item in top if item[3]<0)/len(top) if top else 0
        print(f"[V9-17F] Historical similarity: {len(rows)} days top{top_n} avg={avg_next:.2f}% up={positive_rate:.0%} down={negative_rate:.0%}")
        for sim,date,bias,next_pct in top[:3]: print(f"  - {date} bias={bias} next={next_pct:.2f}% sim={sim:.0f}")
        return {'avg_next_pct':avg_next,'positive_rate':positive_rate,'negative_rate':negative_rate,'top_days':top,'count':len(rows)}
    except Exception as e:
        print(f"[V9-17F] Historical similarity error: {e}")
        return None

def _parse_breadth_section(report_text, heading):
    """Parse 上漲/下跌/平盤/漲停/跌停家數 from one breadth section only.

    Section-bounded so a listed value can never fall back to the OTC
    section (or vice versa); comma-grouped counts (e.g. 1,009) parse
    correctly. Returns dict with None for unavailable/absent rows, plus
    '_present' set of labels whose row exists.
    """
    labels={'上漲家數':'up','下跌家數':'down','平盤家數':'flat','漲停家數':'limit_up','跌停家數':'limit_down'}
    result={key:None for key in labels.values()}; present=set()
    start=report_text.find(heading)
    if start<0:
        result['_present']=present; return result
    following=re.search(r"(?m)^#{2,4}\s+",report_text[start+len(heading):])
    end=start+len(heading)+following.start() if following else len(report_text)
    section=report_text[start:end]
    for label,key in labels.items():
        m=re.search(rf"\| {label} \| ([0-9][0-9,]*|unavailable) \|",section)
        if not m: continue
        present.add(key)
        if m.group(1)!='unavailable':
            result[key]=int(m.group(1).replace(',',''))
    result['_present']=present
    return result


def validate_data_report_consistency(spot, inst, turnover, tx, options, breadth=None):
    """Return non-blocking warnings for cross-field contradictions in DATA_REPORT."""
    warnings=[]
    def number(value):
        try:
            if value is None or value=="": return None
            result=float(str(value).replace(',','').replace('+','').replace('%','').strip())
            return result if math.isfinite(result) else None
        except (TypeError, ValueError):
            return None
    def check_close(label, actual, expected, tolerance, detail):
        a=number(actual); e=number(expected)
        if a is not None and e is not None and abs(a-e)>tolerance:
            warnings.append(f"{label}: {detail}；差異 {a-e:+.2f}，容許 ±{tolerance:.2f}")
    # Spot and futures OHLC must respect the reported intraday range.
    for label,bar in (("現貨",spot),("台指期日盤",tx.get('day',{}))):
        o,h,l,c=(number(bar.get(k)) for k in ('open' if label=="現貨" else 'o','high' if label=="現貨" else 'h','low' if label=="現貨" else 'l','close' if label=="現貨" else 'c'))
        if None not in (o,h,l,c) and (h<max(o,l,c) or l>min(o,h,c) or h<l):
            warnings.append(f"{label} OHLC 矛盾：O={o:g}, H={h:g}, L={l:g}, C={c:g}")
    # Institutional and turnover totals are independently reported aggregates.
    inst_parts=[number(inst.get(k)) for k in ('foreign','trust','dealer')]
    if all(v is not None for v in inst_parts):
        check_close("三大法人合計",inst.get('all'),sum(inst_parts),0.21,"外資＋投信＋自營商與合計不一致")
    listed_turnover=number(turnover.get('listed')); otc_turnover=number(turnover.get('otc'))
    if listed_turnover is not None and otc_turnover is not None:
        check_close("上市櫃成交金額合計",turnover.get('total'),listed_turnover+otc_turnover,0.21,"上市＋上櫃與合計不一致")
    # Futures basis should reconcile with futures close minus spot close.
    day=tx.get('day',{})
    if all(number(v) is not None for v in (day.get('basis'),day.get('c'),spot.get('close'))):
        check_close("期現基差",day.get('basis'),number(day.get('c'))-number(spot.get('close')),2.01,"台指期收盤－加權指數收盤與申報基差不一致")
    # PCR in this report is Put OI / Call OI; validate only when both denominators exist.
    call_oi=number(options.get('callOi')); put_oi=number(options.get('putOi')); pcr=number(options.get('pcr'))
    if call_oi not in (None,0) and put_oi is not None and pcr is not None:
        check_close("選擇權 PCR",pcr,put_oi/call_oi,0.02,"Put OI／Call OI 與 PCR 不一致")
    # Breadth sanity: up+down+flat should approximate the market's listed
    # company count (listed ~1,070, OTC ~870 in 2026 reports). A sum far
    # outside the band means a section substitution or parse failure
    # (e.g. listed down silently read from the OTC section).
    if breadth:
        for label,part,low,high in (("上市",breadth.get('listed'),900,1200),("上櫃",breadth.get('otc'),700,1000)):
            if not part: continue
            up,down,flat=(number(part.get(k)) for k in ('up','down','flat'))
            if None not in (up,down,flat) and not (low<=up+down+flat<=high):
                warnings.append(f"{label}漲跌家數總和異常：上漲 {up:g}＋下跌 {down:g}＋平盤 {flat:g}＝{up+down+flat:g}，不在合理區間 {low}–{high}，疑似章節誤植或解析失敗")
            limit_up,limit_down=number(part.get('limit_up')),number(part.get('limit_down'))
            if limit_up is not None and up is not None and limit_up>up:
                warnings.append(f"{label}漲停家數 {limit_up:g} 大於上漲家數 {up:g}，家數矛盾")
            if limit_down is not None and down is not None and limit_down>down:
                warnings.append(f"{label}跌停家數 {limit_down:g} 大於下跌家數 {down:g}，家數矛盾")
    return warnings


def parse_markdown_tables(section_text):
    """Parse all Markdown tables in one section, preserving separate tables."""
    tables=[]; rows=[]; in_table=False
    for line in section_text.splitlines():
        stripped=line.strip()
        if stripped.startswith("|"):
            cells=[cell.strip() for cell in stripped.strip("|").split("|")]
            if cells and all(re.fullmatch(r":?-{3,}:?", cell or "") for cell in cells):
                if rows:
                    tables.append(rows)
                rows=[]; in_table=True
            elif in_table:
                rows.append(cells)
        else:
            if in_table and rows:
                tables.append(rows)
            rows=[]; in_table=False
    if rows:
        tables.append(rows)
    return tables


# ===== DATA_REPORT 解析 (FULL) =====
def parse_margin_ratio_provenance(report_text, t0_date):
    """Parse maintenance-ratio value and provenance without conflating estimates with stale data."""
    line=next((x for x in report_text.splitlines() if "融資維持率" in x and x.strip().startswith("|")), "")
    cells=[cell.strip() for cell in line.strip().strip("|").split("|")] if line else []
    ratio=None
    source_cell=cells[3] if len(cells)>=4 else ""
    raw_value=cells[1] if len(cells)>=4 else ""
    if raw_value and raw_value.lower() not in ("unavailable","n/a","--","null"):
        try:
            value=float(raw_value.replace(",",""))
            if math.isfinite(value) and 50.0 < value < 500.0:
                ratio=value
        except (TypeError, ValueError):
            pass
    date_match=re.search(r"(?:DATA|資料日期)\s*[:：]?\s*(\d{4}-\d{2}-\d{2}|\d{8})", source_cell, re.I)
    source_date=date_match.group(1) if date_match else None
    if source_date and len(source_date)==8:
        source_date=f"{source_date[:4]}-{source_date[4:6]}-{source_date[6:]}"
    is_fallback="前值遞補" in source_cell
    if ratio is None:
        status="unavailable"
    elif is_fallback:
        status="previous_report_fallback"
    elif source_date and source_date != t0_date:
        status="estimated_stale"
    else:
        # Live-source rows without an explicit date are emitted only after T0 validation.
        source_date=source_date or t0_date
        status="estimated_t0"
    source_name="unknown"
    if ratio is None and "unavailable" in source_cell.lower():
        source_name="unavailable"
    else:
        for candidate, label in (
            ("twse 上市自建估算", "twse_self_built"),
            ("blave", "blave"),
            ("人工輸入", "manual_input"),
            ("wantgoo", "wantgoo"),
            ("stockintelli", "stockintelli"),
            ("istock", "istock"),
        ):
            if candidate in source_cell.lower():
                source_name=label
                break
    if is_fallback:
        source_name="previous_report"
    return {"ratio":ratio,"status":status,"source":source_name,
            "source_detail":source_cell or None,"source_date":source_date,
            "is_t0":bool(ratio is not None and status=="estimated_t0" and source_date==t0_date)}

def _option_force_number(value):
    """Parse a displayed option-force value without converting missing data to zero."""
    if value is None:
        return None
    raw = str(value).strip().replace(",", "")
    if raw.lower() in {"", "unavailable", "n/a", "--", "—", "null", "none"}:
        return None
    try:
        number = float(raw)
        return number if math.isfinite(number) else None
    except (TypeError, ValueError):
        return None


def build_option_force_analysis(force_rows, volume_rows=None):
    """Build a transparent, deterministic interpretation of TXO directional contract amounts.

    Bullish proxy = bought-call contract amount + sold-put contract amount.
    Bearish proxy = sold-call contract amount + bought-put contract amount.
    This is not net premium cash flow or open interest.
    """
    unavailable = {
        "status": "unavailable",
        "look": "選擇權法人多空力道金額資料不足或欄位不完整，暫停法人方向判讀。",
        "compass": "目前無法確認日盤、夜盤多空力道及法人主導者；不可用缺值代替零值。",
        "target": "先確認 TAIFEX Proxy 原始欄位、資料日期及七欄表格完整性，再恢復方向分析。",
        "method": "多方契約金額＝買 Call＋賣 Put；空方契約金額＝賣 Call＋買 Put。這是方向分類代理值，不等同淨權利金現金流或未平倉 OI；來源「日淨－夜淨」是兩個時段淨額相減，不是日對日變化或持倉變化。"
    }
    if not isinstance(force_rows, list):
        return unavailable

    by_name = {}
    for row in force_rows:
        if isinstance(row, (list, tuple)) and row:
            by_name[str(row[0]).strip()] = row
    names = ("外資", "投信", "自營商")
    total_name = "三大法人合計"
    required_names = (*names, total_name)
    if any(name not in by_name or len(by_name[name]) < 8 for name in required_names):
        return unavailable

    parsed = {}
    for name in required_names:
        row = by_name[name]
        values = [_option_force_number(row[i]) for i in range(1, 8)]
        if any(value is None for value in values):
            return unavailable
        parsed[name] = {
            "day_bull": values[0], "day_bear": values[1], "day_net": values[2],
            "night_bull": values[3], "night_bear": values[4], "night_net": values[5],
            "day_minus_night": values[6]
        }

    # DATA_REPORT values are rounded to two decimals; allow at most two cents
    # of display-rounding difference when checking independently rounded columns.
    tolerance = 0.021
    warnings = []
    for name, item in parsed.items():
        if abs(item["day_net"] - (item["day_bull"] - item["day_bear"])) > tolerance:
            warnings.append(f"{name} 日淨額與多空分項不一致")
        if abs(item["night_net"] - (item["night_bull"] - item["night_bear"])) > tolerance:
            warnings.append(f"{name} 夜淨額與多空分項不一致")
        if abs(item["day_minus_night"] - (item["day_net"] - item["night_net"])) > tolerance:
            warnings.append(f"{name} 日淨－夜淨欄位不一致")

    for session in ("day", "night"):
        if abs(
            parsed[total_name][f"{session}_net"]
            - sum(parsed[name][f"{session}_net"] for name in names)
        ) > tolerance:
            warnings.append(f"三大法人合計 {session} 淨額與分法人加總不一致")

    if warnings:
        result = dict(unavailable)
        result["status"] = "inconsistent"
        result["compass"] = "資料一致性檢查未通過：" + "；".join(warnings) + "。暫停方向結論，先修復來源或報表欄位。"
        result["target"] = "檢查來源原始金額、千元轉億元換算及未四捨五入前的淨額計算；通過後再恢復分析。"
        return result

    def fmt(value, signed=False):
        return f"{value:+.2f}" if signed else f"{value:.2f}"

    def session_leaders(session):
        net_key = f"{session}_net"
        bullish = [(name, parsed[name][net_key]) for name in names if parsed[name][net_key] > 0]
        bearish = [(name, parsed[name][net_key]) for name in names if parsed[name][net_key] < 0]
        strongest_bear = min(bearish, key=lambda item: item[1]) if bearish else None
        strongest_bull = max(bullish, key=lambda item: item[1]) if bullish else None
        return strongest_bear, strongest_bull

    day_total = parsed[total_name]
    day_gross = day_total["day_bull"] + day_total["day_bear"]
    night_gross = day_total["night_bull"] + day_total["night_bear"]
    day_imbalance = day_total["day_net"] / day_gross * 100 if day_gross > 0 else None
    night_imbalance = day_total["night_net"] / night_gross * 100 if night_gross > 0 else None

    day_bear, day_bull = session_leaders("day")
    night_bear, night_bull = session_leaders("night")
    day_lead = (
        f"主要空方為{day_bear[0]}（{fmt(day_bear[1], True)} 億元）" if day_bear
        else "日盤沒有法人呈現負淨額"
    )
    day_offset = (
        f"{day_bull[0]}（{fmt(day_bull[1], True)} 億元）提供最大多方抵銷" if day_bull
        else "日盤沒有法人呈現正淨額抵銷"
    )
    night_lead = (
        f"主要空方為{night_bear[0]}（{fmt(night_bear[1], True)} 億元）" if night_bear
        else "夜盤沒有法人呈現負淨額"
    )
    night_offset = (
        f"{night_bull[0]}（{fmt(night_bull[1], True)} 億元）提供最大多方抵銷" if night_bull
        else "夜盤沒有法人呈現正淨額抵銷"
    )
    day_delta = day_total["day_minus_night"]
    look = (
        f"日盤：{day_lead}；{day_offset}；三大法人淨額 {fmt(day_total['day_net'], True)} 億元。"
        f"夜盤：{night_lead}；{night_offset}；三大法人淨額 {fmt(day_total['night_net'], True)} 億元。"
        f"來源日淨－夜淨差 {fmt(day_delta, True)} 億元（日盤淨額較夜盤低 {fmt(abs(day_delta))} 億元；"
        "此為兩個時段數值相減，不代表日對日變化）。"
    )

    # Compare the amount-based directional proxy with the independent net-volume
    # table from Block A. A mismatch is a useful warning, not a reason to overwrite either source.
    volume_by_name = {}
    if isinstance(volume_rows, list):
        for row in volume_rows:
            if isinstance(row, (list, tuple)) and len(row) >= 7:
                volume_by_name[str(row[0]).strip()] = row
    divergences = []
    concordant = []
    neutral = []
    volume_complete = all(name in volume_by_name for name in names)
    if volume_complete:
        for name in names:
            for session, amount_key, volume_index in (
                ("日盤", "day_net", 3), ("夜盤", "night_net", 6)
            ):
                amount_net = parsed[name][amount_key]
                volume_net = _option_force_number(volume_by_name[name][volume_index])
                if volume_net is None:
                    volume_complete = False
                    continue
                if amount_net * volume_net < 0:
                    divergences.append(
                        f"{name}{session}金額 {fmt(amount_net, True)} 億元、口數 {volume_net:+,.0f} 口方向背離"
                    )
                elif amount_net == 0 or volume_net == 0:
                    neutral.append(f"{name}{session}")
                else:
                    concordant.append(f"{name}{session}")

    def imbalance_text(value):
        return f"{value:+.1f}%" if value is not None else "unavailable"

    direction_text = (
        "日、夜盤淨額均偏空" if day_total["day_net"] < 0 and day_total["night_net"] < 0
        else "日、夜盤淨額均偏多" if day_total["day_net"] > 0 and day_total["night_net"] > 0
        else "日、夜盤淨額方向不同或至少一盤接近平衡"
    )
    if volume_complete:
        volume_summary = f"口數對照：{len(concordant)} 組同向、{len(divergences)} 組背離、{len(neutral)} 組中性"
        if divergences:
            volume_summary += "；" + "；".join(divergences)
    else:
        volume_summary = "口數對照資料不完整，未作方向一致性推論"
    compass = (
        f"{direction_text}，但淨額／多空雙邊金額合計，日盤 {imbalance_text(day_imbalance)}、"
        f"夜盤 {imbalance_text(night_imbalance)}，顯示淨差相對雙邊交易金額有限，不宜解讀為強烈單邊；"
        f"{volume_summary}。"
    )
    target = (
        "後續優先追蹤金額與口數背離是否收斂，以及主要空方法人是否延續；"
        "只有金額、口數方向持續一致，並獲價格與期貨籌碼同步確認，才提高方向判讀權重。"
        "背離未解除前，不單憑本區塊追多或追空。"
    )
    if divergences:
        target = (
            "優先追蹤" + "；".join(divergences) +
            "是否收斂，並觀察主要空方法人是否延續；只有金額、口數方向持續一致，"
            "且獲價格與期貨籌碼同步確認，才提高方向判讀權重。背離未解除前，不單憑本區塊追多或追空。"
        )

    return {
        "status": "available" if volume_complete else "partial",
        "look": look,
        "compass": compass,
        "target": target,
        "method": unavailable["method"],
        "day_imbalance_pct": round(day_imbalance, 2) if day_imbalance is not None else None,
        "night_imbalance_pct": round(night_imbalance, 2) if night_imbalance is not None else None,
        "day_minus_night": day_delta,
        "volume_divergences": divergences,
        "volume_concordant": concordant,
        "volume_neutral": neutral,
        "checks": {"force_rows": len(required_names), "volume_rows_complete": volume_complete, "warnings": warnings}
    }

def _extract_wide_section_table_value(report_text, heading, row_label, column_label, required=False):
    """Read a numeric value from a named column in a Markdown table section."""
    start=report_text.find(heading)
    if start<0:
        if required: raise ValueError(f"[NO-FALLBACK] DATA_REPORT missing section: {heading}")
        return None
    following=re.search(r"(?m)^#{2,3}\s+",report_text[start+len(heading):])
    end=start+len(heading)+following.start() if following else len(report_text)
    lines=report_text[start:end].splitlines()
    header=None; separator_seen=False
    for line in lines:
        stripped=line.strip()
        if not (stripped.startswith("|") and stripped.endswith("|")): continue
        cells=[cell.strip() for cell in stripped.strip("|").split("|")]
        if cells and all(re.fullmatch(r":?-{3,}:?",cell or "") for cell in cells):
            separator_seen=True; continue
        if not separator_seen:
            header=cells; continue
        if cells and cells[0]=="項目" and ("上市" in cells or "兩者合計" in cells):
            header=cells; separator_seen=False; continue
        if not header or len(cells)!=len(header) or row_label not in cells: continue
        if column_label not in header: continue
        raw=cells[header.index(column_label)].replace(",","").strip()
        if raw.lower()=="unavailable": return None
        if re.fullmatch(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)",raw): return float(raw)
        if required: raise ValueError(f"[NO-FALLBACK] DATA_REPORT invalid {row_label}/{column_label}")
        return None
    if required: raise ValueError(f"[NO-FALLBACK] DATA_REPORT missing {row_label}/{column_label}")
    return None


def _extract_section_table_value(report_text, heading, label, required=False, expected_unit=None):
    """Read one numeric field from its own validated Markdown table."""
    start = report_text.find(heading)
    if start < 0:
        if required:
            raise ValueError(f"[NO-FALLBACK] DATA_REPORT missing section: {heading}")
        return None
    following = re.search(r"(?m)^#{2,3}\s+", report_text[start + len(heading):])
    end = start + len(heading) + following.start() if following else len(report_text)
    lines = report_text[start:end].splitlines()
    header = None
    separator_seen = False
    for line in lines:
        stripped = line.strip()
        if not (stripped.startswith("|") and stripped.endswith("|")):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if cells and all(re.fullmatch(r":?-{3,}:?", cell or "") for cell in cells):
            separator_seen = True
            continue
        if not separator_seen:
            header = cells
            continue
        legacy_header = ["項目", "數值", "資料來源"]
        unit_header = ["項目", "數值", "單位", "資料來源"]
        if header not in (legacy_header, unit_header) or len(cells) != len(header):
            continue
        if cells[0] != label:
            continue
        if header == unit_header and expected_unit is not None and cells[2] != expected_unit:
            continue
        raw = cells[1].replace(",", "").strip()
        if raw.lower() == "unavailable":
            return None
        if re.fullmatch(r"[-+]?(?:\d+(?:\.\d*)?|\.\d+)", raw):
            return float(raw)
        if required:
            raise ValueError(f"[NO-FALLBACK] DATA_REPORT missing/invalid {label} in {heading}")
        return None
    if required:
        raise ValueError(f"[NO-FALLBACK] DATA_REPORT missing/invalid table row {label} in {heading}")
    return None


def _apply_asia_freshness_to_report_rows(rows, t0_date):
    """Fail closed on stale Asian-index rows and return explicit quality warnings."""
    warnings = []
    if not t0_date:
        return warnings
    for row in rows or []:
        if len(row) < 6:
            continue
        name = row[0] or "未知指數"
        price = str(row[2] or "").strip().lower()
        actual_date = str(row[5] or "").strip()
        if actual_date and actual_date >= t0_date:
            continue
        if not actual_date and price in {"", "unavailable", "n/a", "--", "null"}:
            continue
        warnings.append(
            f"亞洲指數 {name} 資料日期 {actual_date or '缺失'} 早於或無法核對 T0 {t0_date}"
        )
        # Defense in depth: do not publish a stale close/pct even if the
        # upstream DATA_REPORT freshness guard regresses.
        row[2] = "unavailable"
        if len(row) > 3:
            row[3] = "unavailable"
        if len(row) > 4:
            row[4] = "unavailable"
        if len(row) > 8:
            row[8] = "Yahoo Finance Chart API（資料日期早於或無法核對 T0，已排除）"
    return warnings


def _normalize_news_text(value):
    """Collapse whitespace runs in news text to single spaces.

    Feed titles may contain double spaces / tabs / full-width spaces
    (e.g. 「土洋對作也擋不住  智邦開高走高飆漲停」). Browsers collapse
    ASCII whitespace when rendering, so the raw title never appears
    verbatim in innerText and the browser audit false-fails. Normalizing
    at parse time keeps payload, rendering, and audit in agreement.
    """
    return re.sub(r'\s+', ' ', str(value or '')).strip()


def parse_data_report(report_path):
    text = pathlib.Path(report_path).read_text(encoding='utf-8', errors='ignore')
    def get_value(pattern, default=None, is_float=True, preserve_unavailable=False):
        m=re.search(pattern, text, re.DOTALL)
        if not m: return default
        try:
            v=m.group(1).replace(',','').replace('+','').strip()
            if v.lower()=='unavailable': return 'unavailable' if preserve_unavailable else default
            if is_float: return float(v)
            return v
        except: return default
    def parse_table(heading):
        idx=text.find(heading)
        if idx==-1: return []
        substr=text[idx:idx+8000]
        lines=substr.split('\n')
        rows=[]; in_table=False
        for line in lines:
            if line.strip().startswith('|'):
                if '---' in line: in_table=True; continue
                if in_table:
                    cols=[c.strip() for c in line.split('|')[1:-1]]
                    if len(cols)>=2: rows.append(cols)
            else:
                if in_table and rows: break
        return rows
    def parse_tables(heading):
        idx=text.find(heading)
        if idx==-1: return []
        end=text.find("\n### ",idx+len(heading))
        section=text[idx:end] if end!=-1 else text[idx:]
        return parse_markdown_tables(section)

    def parse_pct(s):
        if s is None: return None
        s=str(s).replace('%','').replace('+','').strip()
        if not s or s.lower() in ('unavailable','n/a','--','null'): return None
        try: return float(s)
        except (TypeError, ValueError): return None
    def must_get(pattern,name):
        v=get_value(pattern,None,preserve_unavailable=True)
        if v == "unavailable": return None
        if v is None or v=="": raise ValueError(f"[NO-FALLBACK] DATA_REPORT missing {name}: {pattern}")
        return v
    def optional_get(pattern):
        return get_value(pattern,None)

    report_date_match=re.search(r"報告日期：`([^`]+)`", text)
    t0_date_match=re.search(r"T0 交易日期：`([^`]+)`", text)
    gen_time_match=re.search(r"資料產出時間：`([^`]+)`", text)
    report_date=report_date_match.group(1) if report_date_match else ""
    t0_date=t0_date_match.group(1) if t0_date_match else ""
    gen_time=gen_time_match.group(1) if gen_time_match else ""

    us_rows=parse_table("### 1. 美股指數"); asia_rows=parse_table("### 2. 亞洲主要指數"); fut_rows=parse_table("### 3. 美股指數期貨")
    asia_freshness_warnings = _apply_asia_freshness_to_report_rows(asia_rows, t0_date)
    yield_rows=parse_table("### 4. 美國國債殖利率"); fx_rows=parse_table("### 5. 主要匯率"); adr_rows=parse_table("### 6. 台灣相關ADR"); comm_rows=parse_table("### 7. 原油黃金Bitcoin")

    def build_arr(rows, pct_index=4):
        parts=[]
        for r in rows:
            if len(r)<3: continue
            pct_col=r[pct_index] if len(r)>pct_index else None
            pct=parse_pct(pct_col)
            close_raw=r[2] if len(r)>2 else None
            try: close_val=float(close_raw.replace(',','')) if close_raw else None
            except (TypeError, ValueError): close_val=None
            parts.append({'l':r[0],'v':pct,'close':close_val,'raw':r})
        return parts
    def build_arr_simple(rows):
        arr=build_arr(rows)
        return [{'l':x['l'],'v':x['v']} for x in arr], arr

    usPct_simple, usPct_full=build_arr_simple(us_rows); asiaPct_simple, asiaPct_full=build_arr_simple(asia_rows)
    futPct_simple, futPct_full=build_arr_simple(fut_rows)
    yield_arr=build_arr(yield_rows, pct_index=3)
    yieldPct_simple=[{'l':x['l'],'v':x['v']} for x in yield_arr]; yieldPct_full=yield_arr
    fxPct_simple, fxPct_full=build_arr_simple(fx_rows); adrPct_simple, adrPct_full=build_arr_simple(adr_rows); commPct_simple, commPct_full=build_arr_simple(comm_rows)

    # 現貨收盤是核心指數值；OHLC 開高低允許來源缺值，保留 None，不以收盤價代填。
    spot_close=must_get(r"加權指數 \| ([0-9,.]+|unavailable) \| 點","加權收盤")
    spot_open=optional_get(r"開盤 \| ([0-9,.]+) \| 點")
    spot_high=optional_get(r"最高 \| ([0-9,.]+) \| 點")
    spot_low=optional_get(r"最低 \| ([0-9,.]+) \| 點")
    spot_diff=must_get(r"漲跌點數 \| ([-\+0-9,.]+|unavailable) \| 點","漲跌點"); spot_pct=optional_get(r"漲跌幅 \| ([-\+0-9,.]+) \| %")
    spot_vol_raw=must_get(r"成交金額 \| ([0-9,.]+|unavailable) \| 億元","成交金額")

    # Breadth is section-bounded: listed values come only from 2.1, OTC
    # only from 2.2; comma-grouped counts (1,009) must parse, and a
    # missing listed value stays missing instead of taking the OTC one.
    listed_breadth=_parse_breadth_section(text,"#### 2.1 上市公司")
    otc_breadth=_parse_breadth_section(text,"#### 2.2 上櫃公司")
    for _key,_label in (('up','上漲家數'),('down','下跌家數')):
        if _key not in listed_breadth['_present']:
            raise ValueError(f"[NO-FALLBACK] DATA_REPORT missing listed {_label} in 2.1 上市公司 section")
    up,down,flat=listed_breadth['up'],listed_breadth['down'],listed_breadth['flat']
    limit_up,limit_down=listed_breadth['limit_up'],listed_breadth['limit_down']
    otc_up,otc_down,otc_flat=otc_breadth['up'],otc_breadth['down'],otc_breadth['flat']
    otc_limit_up,otc_limit_down=otc_breadth['limit_up'],otc_breadth['limit_down']

    foreign_inst=optional_get(r"\| 外資 \| ([-\+0-9,.]+) \| 億元"); trust_inst=optional_get(r"\| 投信 \| ([-\+0-9,.]+) \| 億元")
    dealer_inst=must_get(r"\| 自營商 \| ([-\+0-9,.]+|unavailable) \| 億元","自營商"); all_inst=must_get(r"\| 三大法人合計 \| ([-\+0-9,.]+|unavailable) \| 億元","三大法人")
    margin_finance=get_value(r"\| 融資餘額 \| ([0-9,.]+) \| 億元",None); margin_finance_diff=get_value(r"\| 融資增減 \| ([-\+0-9,.]+) \| 億元",None)
    margin_short=get_value(r"\| 融券餘額 \| ([0-9,]+) \| 張",None)
    margin_provenance=parse_margin_ratio_provenance(text, t0_date)
    margin_ratio=margin_provenance["ratio"]
    margin_ratio_source=margin_provenance["source_detail"] or ""
    margin_ratio_source_date=margin_provenance["source_date"]
    margin_ratio_status=margin_provenance["status"]
    sbl_heading="### 5. 借券資料"
    # Real DATA_REPORTs label the overall borrowed balance "借券餘額"; the
    # wide fixture / older reports use "整體市場借券餘額". Read the real
    # label first so the balance is not left None on current reports.
    sbl_balance=get_value(r"\| 借券餘額 \| ([0-9,]+) \| 張",None)
    if sbl_balance is None:
        sbl_balance=_extract_section_table_value(text,sbl_heading,"整體市場借券餘額",expected_unit="張")
    sbl_sold_listed=_extract_wide_section_table_value(text,sbl_heading,"借券賣出餘額","上市")
    sbl_sold_otc=_extract_wide_section_table_value(text,sbl_heading,"借券賣出餘額","上櫃")
    sbl_sold_balance=_extract_wide_section_table_value(text,sbl_heading,"借券賣出餘額","兩者合計")
    sbl_change_listed=_extract_wide_section_table_value(text,sbl_heading,"借券賣出增減","上市")
    sbl_change_otc=_extract_wide_section_table_value(text,sbl_heading,"借券賣出增減","上櫃")
    sbl_sold_change=_extract_wide_section_table_value(text,sbl_heading,"借券賣出增減","兩者合計")
    # Legacy narrow tables carry a single value per row (no 上市/上櫃/兩者合計
    # columns). Fall back to that single value as the total instead of
    # leaving borrowed_sell / borrowed_sell_diff as None.
    if sbl_sold_balance is None:
        sbl_sold_balance=_extract_section_table_value(text,sbl_heading,"借券賣出餘額",expected_unit="張")
    if sbl_sold_change is None:
        sbl_sold_change=_extract_section_table_value(text,sbl_heading,"借券賣出增減",expected_unit="張")
    sbl_scope_row=re.search(r"\|\s*借券賣出增減\s*\|[^|]*\|[^|]*\|\s*([^|]+)\|",text)
    sbl_scope_source=sbl_scope_row.group(1).strip() if sbl_scope_row else ""
    has_listed_scope=("上市" in sbl_scope_source and ("TWT93U" in sbl_scope_source or "上市" in sbl_scope_source))
    has_otc_scope=("上櫃" in sbl_scope_source and ("S47" in sbl_scope_source or "TPEX" in sbl_scope_source or "上櫃" in sbl_scope_source))
    if sbl_change_listed is not None and sbl_change_otc is not None:
        sbl_sold_change_scope="上市+上櫃"
    elif sbl_change_listed is not None:
        sbl_sold_change_scope="上市（上櫃未取得）"
    elif sbl_change_otc is not None:
        sbl_sold_change_scope="上櫃（上市未取得）"
    elif has_listed_scope and has_otc_scope:
        sbl_sold_change_scope="上市+上櫃"
    elif has_listed_scope:
        sbl_sold_change_scope="上市（上櫃未取得）"
    elif has_otc_scope:
        sbl_sold_change_scope="上櫃（上市未取得）"
    elif re.search(r"借券賣出增減僅上櫃值",text):
        sbl_sold_change_scope="上櫃（上市 TWT93U 未取得）"
    elif re.search(r"借券賣出增減僅上市值",text):
        sbl_sold_change_scope="上市（上櫃 TPEX 未取得）"
    else:
        sbl_sold_change_scope="範圍未註明"
    listed_turnover=optional_get(r"\| 上市成交金額 \| ([0-9,.]+) \| 億元"); otc_turnover=optional_get(r"\| 上櫃成交金額 \| ([0-9,.]+) \| 億元"); total_turnover=optional_get(r"\| 上市櫃成交金額合計 \| ([0-9,.]+) \| 億元")

    day_heading = "### 1．台指期近月日盤行情"
    night_heading = "### 2．台指期近月夜盤行情"
    table_value = lambda heading, label, unit=None, required=False: _extract_section_table_value(
        text, heading, label, required=required, expected_unit=unit)
    fut_day_o=table_value(day_heading, "開盤價", "點", True); fut_day_h=table_value(day_heading, "最高價", "點", True)
    fut_day_l=table_value(day_heading, "最低價", "點", True); fut_day_c=table_value(day_heading, "收盤價", "點", True)
    fut_day_diff=table_value(day_heading, "漲跌點數", "點", True); fut_day_pct=table_value(day_heading, "漲跌幅", "%", True)
    fut_day_vol=table_value(day_heading, "成交量", "口", True)
    fut_night_o=table_value(night_heading, "開盤價", "點"); fut_night_h=table_value(night_heading, "最高價", "點")
    fut_night_l=table_value(night_heading, "最低價", "點"); fut_night_c=table_value(night_heading, "收盤價", "點")
    fut_night_diff=table_value(night_heading, "漲跌點數", "點"); fut_night_pct=table_value(night_heading, "漲跌幅", "%")
    fut_night_vol=table_value(night_heading, "成交量", "口")
    basis=optional_get(r"台指期與加權指數價差 \| ([-\+0-9,.]+) \|"); basis_pct=optional_get(r"價差百分比 \| ([-\+0-9.]+) \|"); night_change=optional_get(r"夜盤價格相對日盤收盤的變化 \| ([-\+0-9,.]+) \|")
    foreign_fut_oi=optional_get(r"外資多空淨 OI \| ([-\+0-9,]+) \|"); trust_fut_oi=must_get(r"投信多空淨 OI \| ([-\+0-9,]+|unavailable) \|","投信OI")
    dealer_fut_oi=must_get(r"自營商多空淨 OI \| ([-\+0-9,]+|unavailable) \|","自營OI"); top10_oi=must_get(r"前十大交易人多空淨 OI \| ([-\+0-9,]+|unavailable) \|","前十大OI")
    institutional_oi_total=calculate_institutional_oi_total([foreign_fut_oi,trust_fut_oi,dealer_fut_oi])
    foreign_day_net=optional_get(r"外資日盤多空淨交易量 \| ([-\+0-9,]+) \|"); foreign_night_net=optional_get(r"外資夜盤多空淨交易量 \| ([-\+0-9,]+) \|")
    contract_month_match=re.search(r"近月契約月份：(\d{6})", text)
    contract_month=contract_month_match.group(1) if contract_month_match else None
    expiry_code_match=re.search(r"\| 到期月份／到期日 \| ([0-9A-Za-z]+) \|", text)
    options_expiry_code=expiry_code_match.group(1) if expiry_code_match else None
    gamma_expiry_match=re.search(r"\| Gamma Wall 來源到期日 \| (\d{4}-\d{2}-\d{2}) \|", text)
    gamma_expiry_date=gamma_expiry_match.group(1) if gamma_expiry_match else None
    call_vol=must_get(r"Call 總成交量 \| ([0-9,]+|unavailable) \|","Call成交"); call_oi=must_get(r"Call 總未平倉量 OI \| ([0-9,]+|unavailable) \|","Call OI")
    put_vol=must_get(r"Put 總成交量 \| ([0-9,]+|unavailable) \|","Put成交"); put_oi=must_get(r"Put 總未平倉量 OI \| ([0-9,]+|unavailable) \|","Put OI")
    pcr=optional_get(r"Put／Call Ratio \| ([0-9.]+) \|")
    # Wall / Gamma / Max Pain 允許端點缺值；None 交由 Dashboard 顯示缺值，不以其他指標代替。
    call_wall=optional_get(r"Call Wall 價位 \| ([0-9,]+) \|")
    put_wall=optional_get(r"Put Wall 價位 \| ([0-9,]+) \|")
    gamma_wall=optional_get(r"Gamma Wall 價位 \| ([0-9,.]+) \|")
    gamma_flip=optional_get(r"Gamma Flip 價位 \| ([0-9,.]+) \|")
    gamma_flip_date_match=re.search(r"\| Gamma Flip 資料日期 \| (\d{4}-\d{2}-\d{2}) \|", text)
    gamma_flip_date=gamma_flip_date_match.group(1) if gamma_flip_date_match else None
    max_pain=optional_get(r"Max Pain 價位 \| ([0-9,]+) \|")
    gex_payload_match=re.search(r"GEX_LEVELS_JSON.*?```json\s*(\{.*?\})\s*```", text, re.S)
    gex_payload={}
    if gex_payload_match:
        try:
            candidate=json.loads(gex_payload_match.group(1))
            if isinstance(candidate,dict) and candidate.get('date')==t0_date and isinstance(candidate.get('levels'),list):
                gex_payload=candidate
        except (json.JSONDecodeError, TypeError):
            gex_payload={}
    gex_levels=gex_payload.get('levels',[])
    gex_status='available' if gex_levels and gex_payload.get('net_gex_1pct') is not None and gex_payload.get('gross_gex_1pct') is not None else 'unavailable'
    # A Proxy Flip recovered from an earlier source date is reference-only.
    # It must never be used as the current T0 formal Flip or a trading-condition input.
    gamma_flip_date=gex_payload.get('flip_date') or gamma_flip_date
    gamma_flip_source=gex_payload.get('flip_source')
    gamma_flip_is_stale=bool(gamma_flip is not None and gamma_flip_date and gamma_flip_date != t0_date)
    gamma_flip_reference=gamma_flip if gamma_flip_is_stale else None
    gamma_flip_reference_date=gamma_flip_date if gamma_flip_is_stale else None
    gamma_flip_reference_source=gamma_flip_source if gamma_flip_is_stale else None
    if gamma_flip_is_stale:
        gamma_flip=None
    formal_wide_flip=gex_payload.get('formal_wide_range_flip') or {}
    formal_wide_diag=gex_payload.get('formal_wide_range_flip_diagnostics') or {}
    extended_flip=(
        formal_wide_flip.get('estimated_underlying')
        if gamma_flip is None and gex_status=='available' and gex_payload.get('gex_date')==t0_date
        and formal_wide_diag.get('found') is True else None
    )
    # Distribution rows are chart input: drop the honest-unavailable
    # placeholder row (chain endpoint down) so empty means unavailable,
    # never a fake strike named "unavailable" (2026-12-17 audit failure).
    def _valid_oi_rows(rows):
        out=[]
        for r in rows or []:
            try:
                strike=float(str(r[1]).replace(",","")); oi=float(str(r[2]).replace(",",""))
            except (TypeError,ValueError,IndexError):
                continue
            if strike>0 and oi>=0: out.append(r)
        return out
    call_oi_table=_valid_oi_rows(parse_table("#### Call OI 分布明細 Top10")); put_oi_table=_valid_oi_rows(parse_table("#### Put OI 分布明細 Top10")); opt_inst_table=parse_table("### 16．選擇權法人日盤、夜盤交易") or parse_table("### 17．選擇權法人日盤、夜盤交易")
    opt_inst_force_table=parse_table("#### 法人多空力道表")
    opt_top10_tables=parse_tables("### 17．選擇權前十大") or parse_tables("### 18．選擇權前十大")
    opt_top10_call=opt_top10_tables[0] if len(opt_top10_tables)>0 else []
    opt_top10_put=opt_top10_tables[1] if len(opt_top10_tables)>1 else []
    consistency_warnings=validate_data_report_consistency(
        {'open':spot_open,'high':spot_high,'low':spot_low,'close':spot_close},
        {'foreign':foreign_inst,'trust':trust_inst,'dealer':dealer_inst,'all':all_inst},
        {'listed':listed_turnover,'otc':otc_turnover,'total':total_turnover},
        {'day':{'o':fut_day_o,'h':fut_day_h,'l':fut_day_l,'c':fut_day_c,'basis':basis}},
        {'callOi':call_oi,'putOi':put_oi,'pcr':pcr},
        breadth={'listed':listed_breadth,'otc':otc_breadth}
    )
    consistency_warnings.extend(asia_freshness_warnings)

    if re.search(r"夜盤價格相對日盤收盤的變化\s*\|",text) and night_change is None:
        consistency_warnings.append("夜盤相對日盤收盤變化存在於 DATA_REPORT，但 Builder 未能解析")
    if re.search(r"整體市場借券餘額\s*\|",text) and sbl_balance is None:
        consistency_warnings.append("整體市場借券餘額存在於 DATA_REPORT，但 Builder 未能解析")
    if re.search(r"借券賣出餘額\s*\|",text) and sbl_sold_balance is None:
        consistency_warnings.append("借券賣出餘額合計存在於 DATA_REPORT，但 Builder 未能解析")
    if re.search(r"借券賣出增減\s*\|",text) and sbl_sold_change is None:
        consistency_warnings.append("借券賣出增減合計存在於 DATA_REPORT，但 Builder 未能解析")

    if sbl_sold_balance is not None and (sbl_sold_listed is None or sbl_sold_otc is None):
        consistency_warnings.append("借券賣出餘額合計存在，但上市／上櫃分項不完整")
    if sbl_sold_change is not None and (sbl_change_listed is None or sbl_change_otc is None):
        consistency_warnings.append("借券賣出增減合計存在，但上市／上櫃分項不完整")
    for label,listed_value,otc_value,total_value in (
        ("借券賣出餘額",sbl_sold_listed,sbl_sold_otc,sbl_sold_balance),
        ("借券賣出增減",sbl_change_listed,sbl_change_otc,sbl_sold_change),
    ):
        if all(value is not None for value in (listed_value,otc_value,total_value)):
            if abs((listed_value+otc_value)-total_value)>0.01:
                consistency_warnings.append(
                    f"{label}上市+上櫃與報告合計不一致：{listed_value}+{otc_value}!={total_value}"
                )

    news_events=[]
    idx=text.find("- 事件1：")
    if idx!=-1:
        substr=text[idx:idx+20000]
        lines=substr.split('\n')
        curr=None
        for line in lines:
            line=line.strip()
            m=re.match(r'- 事件\d+：(.+)', line)
            if m:
                if curr: news_events.append(curr)
                curr={"t": _normalize_news_text(m.group(1)), "s":"", "d":"", "time":"", "link":""}
            elif line.startswith("- 來源：") and curr:
                curr["s"]=_normalize_news_text(line.replace("- 來源：",""))
                time_m=re.search(r"(\d{4}-\d{2}-\d{2}T[^;]+)", curr["s"])
                if time_m: curr["time"]=time_m.group(1)
            elif line.startswith("- 摘要：") and curr: curr["d"]=_normalize_news_text(line.replace("- 摘要：",""))
            elif (line.startswith("- 原文連結：") or line.startswith("- 連結：")) and curr: curr["link"]=re.sub(r"^- (?:原文連結|連結)：","",line).strip()
        if curr: news_events.append(curr)

    # 將報表的合併換月註記依商品分類，避免期貨與選擇權區塊互相顯示錯誤原因。
    rollover_note_line = next((line for line in text.splitlines() if line.startswith("- 換月註記：")), "")
    rollover_note_items = [item.strip() for item in rollover_note_line.split("：", 1)[1].split("；") if item.strip()] if rollover_note_line else []
    futures_rollover_note = "；".join(item for item in rollover_note_items if item.startswith("期貨前十大：")) or None
    options_rollover_note = "；".join(item for item in rollover_note_items if item.startswith(("買權前十大：", "賣權前十大："))) or None

    # 資料新鮮度總燈 inputs: which backup paths ACTUALLY fired, read
    # from the report's own source labels (not header boilerplate that
    # merely describes a backup). Real missing = unavailable cells
    # excluding the "失敗標 unavailable，不推估" explanation lines.
    # Single missing definition (shared with fetch_data.count_real_missing_cells):
    # unavailable cells excluding boilerplate. Prefer the report's stamped
    # 真實缺失 line; historical reports without it use the identical formula.
    _stamped = re.search(r'^- 真實缺失：(\d+) 格', text, re.M)
    _boilerplate = sum(line.count('unavailable') for line in text.splitlines()
                       if '失敗標 unavailable' in line
                       or line.startswith('- 真實缺失：'))
    source_flags = {
        'stockq': 'StockQ 備援' in text,
        'tpex_openapi': ('TPEx OpenAPI tpex_mainborad_highlight' in text
                         or 'TPEx OpenAPI tpex_margin_sbl（上櫃）' in text),
        'top10_prev_report': '前日報告基準' in text,
        'treasury_yieldxml': bool(re.search(r'yield\.xml（[^）]*備援）', text)),
        'real_missing_count': (int(_stamped.group(1)) if _stamped else
                               max(0, text.count('unavailable') - _boilerplate)),
    }

    return {
        'source_flags': source_flags,
        'meta': {'report_date': report_date, 't0_date': t0_date, 'generated_at': gen_time, 'data_quality_warnings': consistency_warnings},
        'usPct_simple': usPct_simple, 'asiaPct_simple': asiaPct_simple, 'futPct_simple': futPct_simple,
        'yieldPct_simple': yieldPct_simple, 'fxPct_simple': fxPct_simple, 'adrPct_simple': adrPct_simple, 'commPct_simple': commPct_simple,
        'usPct_full': usPct_full, 'asiaPct_full': asiaPct_full, 'futPct_full': futPct_full,
        'yieldPct_full': yieldPct_full, 'fxPct_full': fxPct_full, 'adrPct_full': adrPct_full, 'commPct_full': commPct_full,
        'spot': {'close': spot_close, 'open': spot_open, 'high': spot_high, 'low': spot_low, 'diff': spot_diff, 'pct': spot_pct, 'vol': spot_vol_raw, 'up': up, 'down': down, 'flat': flat, 'limit_up': limit_up, 'limit_down': limit_down, 'otc_up': otc_up, 'otc_down': otc_down, 'otc_flat': otc_flat, 'otc_limit_up': otc_limit_up, 'otc_limit_down': otc_limit_down},
        'margin': {'finance': margin_finance, 'finance_diff': margin_finance_diff, 'short': margin_short, 'ratio': margin_ratio, 'ratio_status': margin_ratio_status, 'ratio_source': margin_ratio_source, 'ratio_source_name': margin_provenance["source"], 'ratio_source_date': margin_ratio_source_date, 'ratio_is_t0': margin_provenance["is_t0"], 'sbl': sbl_balance, 'borrowed_sell': sbl_sold_balance, 'borrowed_sell_diff': sbl_sold_change, 'borrowed_sell_diff_scope': sbl_sold_change_scope, 'borrowed_sell_listed': sbl_sold_listed, 'borrowed_sell_otc': sbl_sold_otc, 'borrowed_sell_diff_listed': sbl_change_listed, 'borrowed_sell_diff_otc': sbl_change_otc},
        'turnover': {'listed': listed_turnover, 'otc': otc_turnover, 'total': total_turnover},
        'inst': {'foreign': foreign_inst, 'trust': trust_inst, 'dealer': dealer_inst, 'all': all_inst},
        'tx': {'day': {'o': fut_day_o, 'h': fut_day_h, 'l': fut_day_l, 'c': fut_day_c, 'diff': fut_day_diff, 'pct': fut_day_pct, 'vol': fut_day_vol, 'basis': basis, 'prem': basis_pct}, 'night': {'o': fut_night_o, 'h': fut_night_h, 'l': fut_night_l, 'c': fut_night_c, 'diff': fut_night_diff, 'pct': fut_night_pct, 'vol': fut_night_vol, 'change': night_change}},
        'futures': {'foreign_oi': foreign_fut_oi, 'trust_oi': trust_fut_oi, 'dealer_oi': dealer_fut_oi, 'institutional_oi_total': institutional_oi_total, 'top10': top10_oi, 'top10_change_note': futures_rollover_note, 'foreign_day': foreign_day_net, 'foreign_night': foreign_night_net, 'contract_month': contract_month},
        'options': {'callVol': call_vol, 'callOi': call_oi, 'putVol': put_vol, 'putOi': put_oi, 'pcr': pcr, 'callWall': call_wall, 'putWall': put_wall, 'gammaWall': gamma_wall, 'flip': gamma_flip, 'flipDate': gamma_flip_date if not gamma_flip_is_stale else None, 'flipSource': gamma_flip_source if not gamma_flip_is_stale else None, 'flipStatus': 'stale_proxy' if gamma_flip_is_stale else ('current_day' if gamma_flip is not None and gamma_flip_date==t0_date else 'missing'), 'referenceFlip': gamma_flip_reference, 'referenceFlipDate': gamma_flip_reference_date, 'referenceFlipSource': gamma_flip_reference_source, 'extendedFlip': extended_flip, 'maxPain': max_pain, 'netGex1pct': gex_payload.get('net_gex_1pct'), 'grossGex1pct': gex_payload.get('gross_gex_1pct'), 'gexLevels': gex_levels, 'gexDate': gex_payload.get('date'), 'gexStatus': gex_status, 'callOiDist': call_oi_table, 'putOiDist': put_oi_table, 'instOpt': opt_inst_table, 'instOptForce': opt_inst_force_table, 'instOptForceAnalysis': build_option_force_analysis(opt_inst_force_table, opt_inst_table), 'top10Call': opt_top10_call, 'top10Put': opt_top10_put, 'top10ChangeNote': options_rollover_note, 'expiry_code': options_expiry_code, 'gamma_expiry_date': gamma_expiry_date},
        'news': rank_news_events(news_events),
        'news_status': ('ok' if news_events else
                        'degraded' if '新聞狀態：unavailable（reason=budget' in text
                        else 'upstream_none'),
    }

# ===== V9 17因子 分析器 =====
def _is_10y_yield_label(label):
    """Match the US 10Y yield row across report label spellings.

    The report label is '美國 10 年期殖利率' (space between 10 and 年期),
    so a plain '10年' substring check never matches; 'US 10Y' and
    '美國 10Y 殖利率' must also match. Whitespace is stripped before
    matching. '美國 2 年期殖利率' / '20 年期' / '30 年期' must NOT match:
    after stripping, '10年' occurs only in the 10-year row.
    """
    compact = re.sub(r'\s+', '', str(label or ''))
    return '10Y' in compact.upper() or '10年' in compact


def _interp_score(value, anchors):
    """Piecewise-linear score through (x, score) anchors, clamped outside.

    Replaces cliff-edged band tables (a -83 and a -10 scoring identically)
    with a continuous grade: the score moves smoothly between anchors and
    never exceeds the end anchors. `anchors` must be sorted by x.
    """
    if value is None or not anchors:
        return None
    if value <= anchors[0][0]:
        return float(anchors[0][1])
    if value >= anchors[-1][0]:
        return float(anchors[-1][1])
    for (x0, s0), (x1, s1) in zip(anchors, anchors[1:]):
        if x0 <= value <= x1:
            if x1 == x0:
                return float(s1)
            return float(s0 + (s1 - s0) * (value - x0) / (x1 - x0))
    return float(anchors[-1][1])


# News relevance keywords (step 4): the DATA_REPORT news feed is in feed
# order, so the first item can be a lifestyle piece. Ranking is by keyword
# relevance first, recency second. Market terms score +1 each (capped at 6);
# lifestyle/real-estate terms score -3 each. The list is intentionally
# Taiwan-market first (台股/台積電/半導體/營收/期貨/外資/崩跌…), then
# macro/policy (FOMC/利率/通膨/CPI/關稅…).
NEWS_MARKET_KEYWORDS = (
    '台股', '加權指數', '櫃買', '台積電', '聯發科', '半導體', '晶片', '輝達',
    '黃仁勳', 'NVIDIA', '美股', '費半', '道瓊', '納斯達克', '標普',
    '期貨', '台指期', '外資', '法人', '投信', '自營商', '三大法人',
    '營收', '財報', '業績', '千金股', '權值股', '電子五哥', 'ETF', '0050',
    '崩跌', '重挫', '大跌', '大漲', '漲停', '跌停', '跌破', '開盤', '收盤', '失守',
    '新高', '新低', '央行', '聯準會', 'FOMC', '升息', '降息', '利率', '通膨',
    'CPI', 'PCE', '非農', '就業', '失業', 'GDP', '關稅', '殖利率', '美元',
    '匯率', 'AI', '人工智慧', '記憶體', '台達電', 'Fed', 'inflation',
    'unemployment',
)
NEWS_LIFESTYLE_KEYWORDS = (
    '退休宅', '換屋', '房市', '旅遊', '美食', '健康', '養生', '穿搭', '星座',
    '寵物', '影劇', '娛樂', '棒球', '食譜', '保養', '攻略',
)


# Short English keywords need word boundaries: a bare 'AI' substring would
# match 'said'/'available' in English headlines. 'Fed' uses a leading
# boundary only so it also matches 'Federal'.
NEWS_KEYWORD_PATTERNS = {
    'AI': r'\bai\b',
    'Fed': r'\bfed',
    'CPI': r'\bcpi\b',
    'PCE': r'\bpce\b',
    'GDP': r'\bgdp\b',
    'ETF': r'\betf\b',
}


def _keyword_hit(text, kw):
    pat = NEWS_KEYWORD_PATTERNS.get(kw)
    if pat:
        return re.search(pat, text, re.IGNORECASE) is not None
    return kw.lower() in text


def news_relevance_score(item):
    """Relevance score for one news item (title + summary, case-insensitive)."""
    text = (str(item.get('t') or '') + ' ' + str(item.get('d') or '')).lower()
    market = sum(1 for kw in NEWS_MARKET_KEYWORDS if _keyword_hit(text, kw))
    lifestyle = sum(1 for kw in NEWS_LIFESTYLE_KEYWORDS if _keyword_hit(text, kw))
    return min(6, market) - 3 * lifestyle


def _news_timestamp(item):
    """Best-effort ISO timestamp of a news item, or None when undated."""
    raw = str(item.get('time') or item.get('s') or '')
    m = re.search(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})?', raw)
    if m:
        try:
            return datetime.fromisoformat(m.group(0).replace('Z', '+00:00'))
        except ValueError:
            return None
    m = re.search(r'發布時間：([^；|]+)', raw)
    if m:
        try:
            return datetime.fromisoformat(m.group(1).strip().replace('Z', '+00:00'))
        except ValueError:
            return None
    return None


def rank_news_events(news_events):
    """Order news by relevance (desc), then recency (desc); stable for ties.

    Each item also gains a 'rel' field with its relevance score so the
    ranking is auditable in the emitted data JSON. The original feed order
    is preserved only as the final tiebreak (Python's sort is stable).
    """
    ranked = []
    for idx, item in enumerate(news_events or []):
        ts = _news_timestamp(item)
        ranked.append((idx, {**item, 'rel': news_relevance_score(item)}, ts))
    ranked.sort(key=lambda e: (
        -e[1]['rel'],
        0 if e[2] is not None else 1,
        -(e[2].timestamp() if e[2] is not None else 0.0),
        e[0],
    ))
    return [item for _, item, _ in ranked]


class V9Analyzer:
    def __init__(self, parsed, tech):
        self.parsed=parsed; self.tech=tech; self.signals={}; self.bias_score=50; self.bias_factors=[]; self.weights={}; self._parse_signals()

    def _parse_signals(self):
        p=self.parsed; spot=p.get('spot',{}); inst=p.get('inst',{}); tx=p.get('tx',{})
        options=p.get('options',{}); futures=p.get('futures',{})
        self.signals['spot_close']=spot.get('close'); self.signals['spot_pct']=spot.get('pct')
        self.signals['spot_up']=spot.get('up'); self.signals['spot_down']=spot.get('down')
        self.signals['spot_vol']=spot.get('vol')
        # Volume ratio: prefer the tech-layer ratio (T0 volume vs the prior
        # 20-session mean from Yahoo/FinMind history); fall back to a ratio
        # already present in the report, if any. The DB history layer has no
        # volume, so the factor stays disabled on DB-fallback days.
        tech_ratio=self.tech.get('volume_ratio') if isinstance(self.tech,dict) else None
        self.signals['volume_ratio']=tech_ratio if tech_ratio is not None else spot.get('volume_ratio',p.get('volume_ratio'))
        self.signals['foreign']=inst.get('foreign'); self.signals['trust']=inst.get('trust')
        self.signals['dealer']=inst.get('dealer'); self.signals['all']=inst.get('all')
        day=tx.get('day',{}); night=tx.get('night',{})
        self.signals['tx_basis']=day.get('basis'); self.signals['tx_prem']=day.get('prem')
        self.signals['tx_day_pct']=day.get('pct'); self.signals['tx_night_pct']=night.get('pct')
        self.signals['tx_night_low']=night.get('l'); self.signals['tx_night_high']=night.get('h')
        self.signals['tx_day_low']=day.get('l')
        self.signals['put_wall']=options.get('putWall'); self.signals['call_wall']=options.get('callWall')
        self.signals['gamma_wall']=options.get('gammaWall'); self.signals['flip']=options.get('flip')
        self.signals['max_pain']=options.get('maxPain'); self.signals['pcr']=options.get('pcr')
        self.signals['gex']=options.get('netGex1pct')
        self.signals['gex_gross']=options.get('grossGex1pct')
        us_rows=p.get('usPct_full',[]) or []
        self.signals['us_dict']={x.get('l'):x.get('v') for x in us_rows if isinstance(x,dict)}
        self.signals['sox']=next((x.get('v') for x in us_rows if 'SOX' in str(x.get('l','')).upper()),None)
        self.signals['vix']=next((x.get('close') for x in us_rows if 'VIX' in str(x.get('l','')).upper()),None)
        fx_rows=p.get('fxPct_full',[]) or []
        self.signals['dxy_change']=next((x.get('v') for x in fx_rows if 'DXY' in str(x.get('l','')).upper()),None)
        adr_rows=p.get('adrPct_full',[]) or []
        self.signals['adr_change']=next((x.get('v') for x in adr_rows if 'TSM' in str(x.get('l','')).upper() or '台積電' in str(x.get('l',''))),None)
        yield_rows=p.get('yieldPct_full',[]) or []
        self.signals['yield_10y_change']=next((x.get('v') for x in yield_rows if _is_10y_yield_label(x.get('l'))),None)
        tech=self.tech or {}
        self.signals['rsi']=tech.get('rsi'); self.signals['macd']=tech.get('macd')
        self.signals['macd_hist']=tech.get('macd_hist'); self.signals['k']=tech.get('k')
        self.signals['d']=tech.get('d'); self.signals['tech_valid']=tech.get('valid',False)
        closes=[float(x) for x in (tech.get('closes') or []) if x is not None]
        self.signals['ma_bias_pct']=((closes[-1]/(sum(closes[-20:])/20))-1)*100 if len(closes)>=20 and sum(closes[-20:]) else None
        self.signals['foreign_futures']=futures.get('foreign_oi')

    def _evaluate_factors(self):
        s=self.signals
        def num(value):
            try:
                value=float(value)
                return value if math.isfinite(value) else None
            except (TypeError,ValueError):
                return None
        def add(key,label,raw,score,source,reason):
            raw=num(raw)
            if raw is None or score is None:
                self.factor_details.append({'key':key,'name':label,'raw_value':raw,'score':None,
                    'status':'disabled','reason':reason or '資料缺失或無法驗證','source':source})
            else:
                self.factor_details.append({'key':key,'name':label,'raw_value':raw,
                    'score':max(-1.0,min(1.0,float(score))),'status':'active',
                    'reason':reason or '有效資料','source':source})
        self.factor_details=[]
        v=num(s.get('spot_pct'))
        # Step 4: continuous grade instead of a ±1% dead zone. Anchors keep the
        # old band edges (-3/-2/-1/+1) but a +0.64% day now scores +0.38
        # instead of 0.0; small moves score proportionally, not zero.
        add('spot_trend','現貨趨勢',v,_interp_score(v,[(-3.0,-1.0),(-2.0,-0.8),(-1.0,-0.6),(0.0,0.0),(1.0,0.6)]) if v is not None else None,'DATA_REPORT.spot.pct','依加權指數日漲跌幅連續分級（無 ±1% 死區）')
        v=num(s.get('foreign'))
        # Step 4: continuous grade instead of one band for 0 to -200億.
        # -83億 now scores -0.30 (was -0.2, same as -10億); -10億 -> -0.04,
        # -190億 -> -0.49. Positive side keeps the +0.6 cap.
        add('foreign_spot','外資現貨',v,_interp_score(v,[(-800.0,-1.0),(-500.0,-0.8),(-350.0,-0.7),(-200.0,-0.5),(-100.0,-0.35),(-50.0,-0.2),(0.0,0.0),(50.0,0.2),(100.0,0.35),(200.0,0.6)]) if v is not None else None,'DATA_REPORT.inst.foreign','依外資現貨買賣超金額連續分級')
        v=num(s.get('foreign_futures'))
        add('foreign_fut','外資期貨',v,(-1.0 if v<=-80000 else -0.6 if v<=-50000 else -0.25 if v<0 else 0.5 if v>=50000 else 0.0) if v is not None else None,'DATA_REPORT.futures.foreign_oi','依外資期貨淨未平倉口數分級')
        v=num(s.get('trust'))
        add('trust','投信',v,(0.6 if v>=50 else -0.6 if v<=-50 else 0.0) if v is not None else None,'DATA_REPORT.inst.trust','依投信現貨買賣超金額分級')
        v=num(s.get('tx_basis'))
        add('basis','基差',v,(-0.7 if v<-50 or v>200 else 0.0) if v is not None else None,'DATA_REPORT.tx.day.basis','逆價差或過大正價差視為風險')
        v=num(s.get('tx_night_pct'))
        add('night','夜盤',v,(-1.0 if v<=-1 else -0.6 if v<=-0.5 else -0.25 if v<0 else 0.6 if v>=0.5 else 0.0) if v is not None else None,'DATA_REPORT.tx.night.pct','依夜盤漲跌幅分級')
        v=num(s.get('sox'))
        add('us_sox','美股費半',v,(-1.0 if v<=-5 else -0.5 if v<=-2 else -0.2 if v<0 else 0.6 if v>=2 else 0.0) if v is not None else None,'DATA_REPORT.usPct_full.SOX','依費半日漲跌幅分級')
        v=num(s.get('pcr'))
        add('pcr','PCR',v,(-0.8 if v<0.6 else -0.4 if v<0.8 else 0.0) if v is not None else None,'DATA_REPORT.options.pcr','沿用現行低 PCR 風險規則；其他區間不推定方向')
        v=num(s.get('gex')); gross=num(s.get('gex_gross'))
        # Step 4: GEX directional rule. Positive net GEX means dealers are long
        # gamma (buy dips / sell rallies -> support, mildly bullish); negative
        # net GEX means dealers are short gamma (sell into weakness -> bearish).
        # The score is linear in how one-sided the gamma is (net/gross, in
        # [-1, 1]) times 0.8, so a model estimate can never dominate the Bias.
        # gross is required: without it the ratio has no scale and the factor
        # stays disabled (GEX 正負代表模型曝險方向，不等同市場多空方向).
        if v is None or gross is None or gross <= 0:
            gex_score=None
            gex_reason='GEX 方向化需 net/gross 比率；gross 缺值時不納入 Bias（GEX 正負代表模型曝險方向，不等同市場多空方向）'
        else:
            ratio=max(-1.0,min(1.0,v/gross))
            gex_score=round(0.8*ratio,4)
            gex_reason=f"淨 GEX/總 GEX={ratio:.2f}；正值造市商偏多 gamma（下跌有支撐）、負值偏空 gamma；以單邊程度線性計分、上限 ±0.8"
        add('gex','GEX',v,gex_score,'DATA_REPORT.options.netGex1pct/grossGex1pct',gex_reason)
        close=num(s.get('spot_close')); wall=num(s.get('put_wall'))
        wall_score=(0.5 if close>wall else -0.5 if close<wall else 0.0) if close is not None and wall is not None and wall>0 else None
        add('put_wall','Put Wall',wall,wall_score,'DATA_REPORT.spot.close + DATA_REPORT.options.putWall','現價位於有效 Put Wall 上方／下方；僅作位置方向訊號')
        v=num(s.get('adr_change'))
        add('adr','ADR 表現代理',v,(0.5 if v>=2 else -0.5 if v<=-2 else 0.0) if v is not None else None,'DATA_REPORT.adrPct_full.TSM','使用台積電 ADR 漲跌幅代理，不宣稱為 ADR 溢價')
        v=num(s.get('yield_10y_change'))
        add('yield','美債10Y殖利率變化',v,(-0.5 if v>=0.05 else 0.5 if v<=-0.05 else 0.0) if v is not None else None,'DATA_REPORT.yieldPct_full.10Y','殖利率日變化以百分點表示；上升偏風險、下降偏緩和')
        v=num(s.get('volume_ratio')); pct=num(s.get('spot_pct'))
        volume_score=(0.5 if v>=1.2 and pct>0 else -0.5 if v>=1.2 and pct<0 else 0.0) if v is not None and pct is not None else None
        add('volume','量能',v,volume_score,'Yahoo/FinMind 加權指數成交量（T0 量／前 20 日均量）','T0 成交量相對前 20 日均量；≥1.2 倍且與漲跌同向才確認方向，低量不作方向推定')
        v=num(s.get('ma_bias_pct'))
        add('ma_bias','均線乖離',v,(0.5 if v>0 else -0.5 if v<0 else 0.0) if v is not None else None,'Yahoo/FinMind/SQLite closes SMA20','至少20筆有效收盤價，現價高於／低於SMA20')
        v=num(s.get('vix'))
        add('vix_factor','VIX',v,(-1.0 if v>25 else -0.5 if v>20 else 0.4 if v<15 else 0.0) if v is not None else None,'DATA_REPORT.usPct_full.VIX.close','依 VIX 收盤水準分級')
        v=num(s.get('rsi'))
        add('rsi','RSI',v,(-0.5 if v<20 else -0.3 if v<30 else 0.3 if v>80 else 0.0) if v is not None else None,'Yahoo/FinMind/SQLite RSI14','RSI14 超買超賣分級；缺值不以中性代替')
        v=num(s.get('macd_hist')); macd_level=num(s.get('macd')); close=num(s.get('spot_close'))
        # Step 4: score the MACD LEVEL (normalised by spot close), not the
        # histogram alone. A rising histogram on a deeply negative MACD is
        # decelerating decline, not positive momentum: when the histogram
        # opposes the level, the level score is halved, never flipped.
        # When the level is unavailable, fall back to the legacy histogram
        # rule so older fixtures keep working.
        if macd_level is not None and close:
            macd_pct=macd_level/close*100.0
            level_score=_interp_score(macd_pct,[(-2.0,-1.0),(-1.0,-0.6),(-0.5,-0.3),(0.0,0.0),(0.5,0.3),(1.0,0.6),(2.0,1.0)])
            if v is None:
                macd_score=level_score
            elif level_score == 0.0:
                macd_score=0.3 if v>0 else (-0.3 if v<0 else 0.0)
            elif (v>0) == (level_score>0):
                macd_score=level_score
            else:
                macd_score=round(level_score*0.5,4)
            macd_reason=f"MACD 水位 {macd_level:.0f}（佔收盤 {macd_pct:.2f}%）為主" + (f"、hist {v:.0f} 為動能修正；hist 與水位反向時分數減半、不翻轉" if v is not None else "；hist 缺值，僅以水位計分")
        else:
            macd_score=(-1.0 if v<-50 else -0.5 if v<0 else 0.5 if v>0 else 0.0) if v is not None else None
            macd_reason='MACD 水位缺值，暫以 histogram 正負及強度分級'
        add('macd','MACD',v,macd_score,'Yahoo/FinMind/SQLite MACD（水位＋histogram）',macd_reason)
        return self.factor_details

    def calculate_weights(self, real_win_rates=None):
        base_weights={
            'spot_trend':13,'foreign_spot':12,'foreign_fut':8,'trust':5,'basis':7,
            'night':8,'us_sox':12,'pcr':7,'gex':7,'put_wall':3,'adr':3,'yield':5,
            'volume':3,'ma_bias':3,'vix_factor':2,'rsi':3,'macd':3
        }
        adaptive=dict(base_weights)
        vix=self.signals.get('vix'); basis=self.signals.get('tx_basis')
        if vix is not None:
            if vix>25:
                adaptive['us_sox']+=8; adaptive['spot_trend']-=5
                adaptive['foreign_spot']+=3; adaptive['vix_factor']+=3
            elif vix>20:
                adaptive['us_sox']+=4; adaptive['spot_trend']-=2
            elif vix<15:
                adaptive['us_sox']-=5; adaptive['spot_trend']+=5
        if basis is not None:
            if basis>100: adaptive['basis']=2
            elif basis<-50: adaptive['basis']+=3
        # Step 4: regime adjustments must not let one factor dominate the
        # Bias. Cap any single adaptive weight at 16 points (base max 13 + 3
        # buffer): the VIX>25 tier used to push us_sox 12->20 (19.4%
        # effective, ~25% of the 20261210 Bias move); it now stops at 16
        # (14.7% effective on 20261210). The VIX<15 tier's spot_trend 13->18
        # is capped the same way. Applied here, before the win-rate
        # optimizer, so evidence-based ±2 adjustments can still apply on top.
        adaptive={k:min(v,16) for k,v in adaptive.items()}
        for factor,rate in (real_win_rates or {}).items():
            if factor in adaptive and isinstance(rate,(int,float)):
                if rate>=0.65: adaptive[factor]=min(adaptive[factor]+2,25)
                elif rate<=0.35: adaptive[factor]=max(adaptive[factor]-2,1)
        active={x['key'] for x in self.factor_details if x['status']=='active'}
        eligible={k:max(0.0,float(v)) for k,v in adaptive.items() if k in active}
        total=sum(eligible.values())
        effective={k:(v*100.0/total if total>0 else 0.0) for k,v in eligible.items()}
        self.weights={k:round(effective.get(k,0.0),6) for k in base_weights}
        if total>0:
            last=next(k for k in reversed(list(base_weights)) if k in eligible)
            self.weights[last]=round(self.weights[last]+100.0-sum(self.weights.values()),6)
        base_total=sum(base_weights.values())
        covered=sum(base_weights[k] for k in active)
        active_count=len(active)
        coverage=covered/base_total*100 if base_total else 0.0
        quality='high' if coverage>=85 else 'medium' if coverage>=65 else 'low' if coverage>=40 else 'insufficient'
        self.factor_quality={
            'active_count':active_count,'total_factors':len(base_weights),
            'count_coverage_pct':round(active_count/len(base_weights)*100,1),
            'base_weight_coverage_pct':round(coverage,1),
            'base_weight_total':round(base_total,6),
            'base_weight_unit':'relative_points',
            'weight_normalization':'active_factors_rescaled_to_100_percent',
            'effective_weight_total':round(sum(self.weights.values()),6),
            'confidence':quality,'bias_reliable':quality in ('high','medium'),
            'score_status':'calculated' if active_count else 'no_valid_factors_neutral_fallback',
            'optimizer':'sqlite' if real_win_rates else 'base_dynamic',
            'missing_factors':[x['key'] for x in self.factor_details if x['status']!='active' and x.get('raw_value') is None],
            'disabled_factors':[x['key'] for x in self.factor_details if x['status']!='active' and x.get('raw_value') is not None],
            'inactive_count':sum(1 for x in self.factor_details if x['status']!='active')
        }
        for item in self.factor_details:
            item['base_weight']=base_weights[item['key']]
            item['adaptive_weight']=round(adaptive[item['key']],4)
            item['effective_weight']=self.weights[item['key']]
        return self.weights

    def calculate_bias(self, real_win_rates=None):
        self._evaluate_factors()
        weights=self.calculate_weights(real_win_rates)
        contributions=[]
        for item in self.factor_details:
            if item['status']!='active':
                item['contribution']=0.0
                continue
            contribution=50.0*(weights[item['key']]/100.0)*item['score']
            item['contribution']=round(contribution,4)
            if abs(contribution)>=0.005:
                contributions.append((item['name'],int(round(contribution))))
        total_contribution=sum(x['contribution'] for x in self.factor_details)
        self.bias_score=max(0,min(100,int(round(50.0+total_contribution))))
        self.bias_factors=contributions
        self.bias_reliable=self.factor_quality['bias_reliable']
        return self.bias_score,self.bias_factors,self.weights

    def gen_bias_card(self):
        bias=self.bias_score; factors=self.bias_factors; s=self.signals
        factor_str=" ".join([f"{n}{v:+d}" for n,v in factors[:6]])
        if bias<20: regime="極空"
        elif bias<35: regime="偏空"
        elif bias<50: regime="震盪偏空"
        elif bias<65: regime="震盪"
        elif bias<80: regime="偏多"
        else: regime="極多"
        close=s.get('spot_close') or 0; vix=s.get('vix'); vix_text=f"VIX{vix:.1f}" if vix is not None else "VIX unavailable"; put_wall=s.get('put_wall')
        pct=s.get('spot_pct'); pct_text=f"{pct:+.2f}%" if pct is not None else "漲跌幅 unavailable"
        if bias<35:
            look=f"加權{int(close):,} {pct_text} 外資{s.get('foreign') if s.get('foreign') is not None else 'unavailable'}億 {factor_str} {vix_text}"
            compass=f"{bias}分{regime}，Put Wall {put_wall if put_wall is not None else 'unavailable'}；缺少價位時不推定防線"
            target=f"方向、觸發與失效以總覽操作計畫卡為準；Put Wall {put_wall if put_wall is not None else 'unavailable'} 為階梯觀察位"
        else:
            look=f"加權{int(close):,} {pct_text} {factor_str}"
            compass=f"{bias}分{regime}；Bias 為背景評分，方向判讀以操作計畫卡為準"
            target=f"方向、觸發與失效以總覽操作計畫卡為準；Put Wall {put_wall if put_wall is not None else 'unavailable'} 為階梯觀察位"
        return {'bias':bias,'regime':regime,'factors':factors,'factor_str':factor_str,'look':look,'compass':compass,'target':target}

    def analyze_spot(self):
        s=self.signals; bias=self.bias_score
        def fmt(value, digits=2, signed=False):
            if value is None:
                return "unavailable"
            try:
                number=float(value)
                if not math.isfinite(number):
                    return "unavailable"
                return f"{number:+.{digits}f}" if signed else f"{number:.{digits}f}"
            except (TypeError, ValueError):
                return "unavailable"

        close=fmt(s.get('spot_close'),2)
        pct=fmt(s.get('spot_pct'),2,True)
        up=s.get('spot_up'); down=s.get('spot_down')
        up_text=f"{up:,}" if up is not None else "unavailable"
        down_text=f"{down:,}" if down is not None else "unavailable"
        rsi_text=fmt(s.get('rsi'),2)
        macd_text=fmt(s.get('macd_hist'),4,True)
        put_wall=self.parsed.get('options',{}).get('putWall')
        put_wall_text=fmt(put_wall,2)
        breadth=("全面普跌" if down is not None and down>500 else "分歧") if up is not None and down is not None else "漲跌家數資料不足"
        target=f"觀察 Put Wall {put_wall_text} 支撐" if put_wall is not None else "Put Wall unavailable；缺值不設定支撐位"
        return {
            "look": f"加權{close}點 {pct}% 漲跌{up_text}上{down_text}下，RSI {rsi_text} MACD {macd_text}",
            "compass": f"Bias{bias}分，{up_text}上{down_text}下{breadth}",
            "target": target
        }

    def analyze_us_markets(self):
        us_dict=self.signals.get('us_dict',{})
        sox=next((v for k,v in us_dict.items() if 'SOX' in k),None)
        valid_changes=[v for k,v in us_dict.items() if 'VIX' not in k.upper() and v is not None]
        vix=self.signals.get('vix'); dxy=self.signals.get('dxy_change')
        vix_text=f"VIX {vix:.2f}點" if vix is not None else "VIX unavailable"
        dxy_text=f"DXY {dxy:+.2f}%" if dxy is not None else "DXY unavailable"
        sox_text=f"{sox:+.2f}%" if sox is not None else "SOX unavailable"
        breadth='股票指數全漲' if valid_changes and all(v>0 for v in valid_changes) else ('股票指數全跌' if valid_changes and all(v<0 for v in valid_changes) else '股票指數漲跌互見/資料不足')
        return {"look": f"SOX {sox_text}；{breadth}；{vix_text}；{dxy_text}", "compass": f"費半{sox_text}；{vix_text}；{dxy_text}", "target": "分開觀察股票指數、VIX 波動率與 DXY 美元指數"}

    def analyze_news(self):
        news=self.parsed['news']
        return {"look": f"重大新聞{len(news)}則，首則{news[0]['t'][:30] if news else '無'}", "compass": f"{len(news)}則新聞，聚焦{news[0]['s'][:20] if news else ''}", "target": "關注法人籌碼與新聞共振"}

def build_factor_quality_summary(analyzer):
    """Describe the actual active 17F coverage; never imply all factors are active."""
    details=analyzer.factor_details
    active=[item for item in details if item.get('status')=='active']
    positive=sum(1 for item in active if (item.get('score') or 0)>0)
    negative=sum(1 for item in active if (item.get('score') or 0)<0)
    neutral=len(active)-positive-negative
    total=analyzer.factor_quality.get('total_factors',len(details))
    missing=len(analyzer.factor_quality.get('missing_factors',[]))
    disabled=len(analyzer.factor_quality.get('disabled_factors',[]))
    confidence=analyzer.factor_quality.get('confidence','unknown')
    effective_total=sum(analyzer.weights.values())
    return (
        f"17F有效{len(active)}/{total}；正向{positive}、負向{negative}、"
        f"中性{neutral}、缺值{missing}、有值停用{disabled}；有效權重{effective_total:.1f}%；"
        f"資料完整度{confidence}"
    )


def build_history_status_text(historical, db_status):
    """Distinguish an unavailable DB from an enabled DB with too few labeled rows."""
    if historical:
        return (
            f"歷史相似{historical['count']}天，隔日平均"
            f"{historical['avg_next_pct']:.1f}%；隔日上漲比例{historical['positive_rate']:.0%}、下跌比例{historical['negative_rate']:.0%}"
        )
    mode=db_status.get('mode','no-db')
    if not db_status.get('exists'):
        return f"SQLite不可用（{mode}），未執行歷史相似分析"
    rows=int(db_status.get('rows') or 0)
    filled=int(db_status.get('filled') or 0)
    if filled<3:
        return f"SQLite已啟用；有效歷史樣本{filled}/3（DB共{rows}筆），未啟用歷史相似分析"
    return f"SQLite已啟用；{filled}筆歷史樣本可用，但本次未取得相似分析結果"


def classify_three_market(values):
    """Classify spot/futures/options direction only when all three flows are valid."""
    if len(values) != 3 or any(value is None for value in values):
        return "三市場資料不完整，不能判定一致性"
    nums = [float(value) for value in values]
    if all(value > 0 for value in nums):
        return "三市場一致偏多"
    if all(value < 0 for value in nums):
        return "三市場一致偏空"
    return "三市場方向分歧"

def calculate_institutional_oi_total(values):
    """Return a complete three-institution OI total; never sum a partial snapshot."""
    if len(values) != 3:
        return None
    nums = []
    for value in values:
        try:
            number = float(value)
            if not math.isfinite(number):
                return None
            nums.append(number)
        except (TypeError, ValueError):
            return None
    return sum(nums)


def classify_futures_oi(values):
    """Assess whether the three institutional futures OI snapshot is usable."""
    if len(values) != 3:
        return "期貨淨 OI 欄位不完整，合計停用", False
    nums = []
    for value in values:
        try:
            number = float(value)
            nums.append(number if math.isfinite(number) else None)
        except (TypeError, ValueError):
            nums.append(None)
    if all(value == 0 for value in nums):
        return "三法人淨 OI 全為 0，合計為 0 但視為可疑快照，不納入方向判斷", True
    if any(value is None for value in nums):
        return "期貨淨 OI 有缺值，三法人合計停用；不可將部分數值當完整合計", False
    return "三法人期貨淨 OI 合計有效；仍與日盤交易流量分開解讀", False

def classify_option_sessions(day, night):
    if day is None or night is None:
        return "日夜資料不足"
    if day * night > 0:
        return "日夜同向"
    if day * night < 0:
        return "日夜方向分歧"
    return "至少一盤中性"

def classify_spot_institutions(values):
    """Classify three spot-institution net flows without treating missing data as disagreement."""
    if len(values) != 3 or any(value is None for value in values):
        return "現貨三法人資料不足，不能完整判定方向"
    numeric = [float(value) for value in values]
    if all(value > 0 for value in numeric):
        return "三法人現貨同向買超"
    if all(value < 0 for value in numeric):
        return "三法人現貨同向賣超"
    return "現貨三法人方向分歧"

def build_41_cards(analyzer, parsed, historical, db_status):
    bias=analyzer.bias_score; regime=analyzer.gen_bias_card()['regime']; factors=analyzer.bias_factors; s=analyzer.signals; weights=analyzer.weights
    factor_str=" ".join([f"{n}{v:+d}" for n,v in factors[:6]])
    close=s.get('spot_close'); put_wall=s.get('put_wall'); call_wall=s.get('call_wall')
    pcr=s.get('pcr'); foreign=s.get('foreign'); foreign_fut=s.get('foreign_futures')
    def display(value, digits=2):
        if value is None:
            return "unavailable"
        try:
            number=float(value)
            return f"{number:,.{digits}f}" if math.isfinite(number) else "unavailable"
        except (TypeError,ValueError):
            return "unavailable"
    def direction(value):
        try:
            number=float(value)
            return "偏多" if number>0 else "偏空" if number<0 else "中性"
        except (TypeError,ValueError):
            return "資料不足"
    pcr_text=f"{pcr:.2f}" if pcr is not None else "unavailable"
    put_wall_text=str(put_wall) if put_wall is not None else "unavailable"
    call_wall_text=str(call_wall) if call_wall is not None else "unavailable"
    flip=s.get('flip'); flip_text=str(flip) if flip is not None else "unavailable"
    gex=s.get('gex'); gex_text=str(gex) if gex is not None else "unavailable"
    active_details=[x for x in analyzer.factor_details if x.get('status')=='active']
    negative_count=sum(1 for x in active_details if x.get('score',0)<0)
    positive_count=sum(1 for x in active_details if x.get('score',0)>0)
    disabled_count=17-len(active_details)

    def regime_desc():
        pct=s.get('spot_pct'); foreign_value=s.get('foreign'); pcr_value=s.get('pcr')
        if pct is None or foreign_value is None or pcr_value is None:
            return '資料不足', '趨勢、法人或 PCR 缺值；不推定市場 regime'
        if pct<-1 and foreign_value<-200 and pcr_value<0.8:
            return '空方壓力', '單日跌幅低於 -1%、外資現貨賣超逾 200 億元、OI PCR 低於 0.8；未使用月線條件'
        if pct>1 and foreign_value>200 and pcr_value>1.0:
            return '多方條件', '單日漲幅高於 +1%、外資現貨買超逾 200 億元、OI PCR 高於 1.0；未使用月線條件'
        return '盤整／訊號混合', '未同時符合上述單日漲跌幅、外資現貨與 OI PCR 條件'

    regime_label, regime_d = regime_desc()
    top10=parsed['futures'].get('top10'); foreign_day=parsed['futures'].get('foreign_day')
    opt_inst_rows=parsed.get('options',{}).get('instOpt') or []
    opt_foreign_row=next((row for row in opt_inst_rows if row and str(row[0]).strip()=='外資'),None)
    def signed_table_value(row,index):
        if not row or len(row)<=index: return None
        try:
            value=float(str(row[index]).replace(',','').replace('+','').strip())
            return value if math.isfinite(value) else None
        except (TypeError,ValueError): return None
    option_foreign_day=signed_table_value(opt_foreign_row,3)
    option_foreign_night=signed_table_value(opt_foreign_row,6)
    option_day_dir=direction(option_foreign_day); option_night_dir=direction(option_foreign_night)
    option_session_text=classify_option_sessions(option_foreign_day, option_foreign_night)
    # 三市場解析：分開現貨金額、期貨/選擇權交易流量與 OI 存量，避免跨口徑直接比較。
    spot_inst_values=[parsed.get('inst',{}).get(key) for key in ('foreign','trust','dealer')]
    three_market_values=[foreign,foreign_day,option_foreign_day]
    three_market_text=classify_three_market(three_market_values)
    futures_oi_values=[parsed.get('futures',{}).get(key) for key in ('foreign_oi','trust_oi','dealer_oi')]
    futures_oi_status, futures_oi_all_zero=classify_futures_oi(futures_oi_values)
    opt_trust_row=next((row for row in opt_inst_rows if row and str(row[0]).strip()=='投信'),None)
    opt_dealer_row=next((row for row in opt_inst_rows if row and str(row[0]).strip()=='自營商'),None)
    option_trust_day=signed_table_value(opt_trust_row,3)
    option_dealer_day=signed_table_value(opt_dealer_row,3)
    def signed_text(value, unit, digits=0):
        return "資料不足" if value is None else f"{value:+,.{digits}f}{unit}"
    futures_oi_total=parsed.get('futures',{}).get('institutional_oi_total')
    futures_oi_total_text=signed_text(futures_oi_total,'口') if futures_oi_total is not None else "資料不足（不計算部分合計）"
    three_market_look=(
        f"現貨外資 {signed_text(foreign,'億元',1)}、投信 {signed_text(spot_inst_values[1],'億元',1)}、"
        f"自營商 {signed_text(spot_inst_values[2],'億元',1)}；"
        f"期貨三法人淨 OI 合計 {futures_oi_total_text}；"
        f"期貨外資日盤淨交易 {signed_text(foreign_day,'口')}；"
        f"選擇權外資日盤 {signed_text(option_foreign_day,'口')}／夜盤 {signed_text(option_foreign_night,'口')}"
    )
    three_market_compass=(
        f"{three_market_text}：外資現貨{direction(foreign)}、期貨日盤流量{direction(foreign_day)}、"
        f"選擇權日盤流量{option_day_dir}。{futures_oi_status}。"
        f"選擇權同業別日盤：投信 {signed_text(option_trust_day,'口')}、自營商 {signed_text(option_dealer_day,'口')}。"
        f"現貨與衍生品是不同市場/口徑，不能把金額與口數相加。"
    )
    three_market_target=(
        "下一交易日追蹤證據：期貨法人 OI 是否恢復有效、外資現貨賣超是否收斂、"
        "期貨與選擇權日盤流量是否轉同向；三市場證據只調整計畫判讀權重，"
        "方向與觸發以操作計畫卡為準。"
    )
    spot_inst_text=classify_spot_institutions(spot_inst_values)
    hist_str=build_history_status_text(historical,db_status)
    factor_quality_summary=build_factor_quality_summary(analyzer)

    bias_card=analyzer.gen_bias_card(); spot_card=analyzer.analyze_spot(); us_card=analyzer.analyze_us_markets(); news_card=analyzer.analyze_news()

    basis_text=display(s.get('tx_basis')); night_pct_text=display(s.get('tx_night_pct')); night_low_text=display(s.get('tx_night_low'))
    # 夜盤漲跌幅的基準是「相對前結算」（與夜盤漲跌點數同一口徑），與「相對日盤收盤
    # 的變化」是不同數字；標明基準，避免總覽與期貨分頁的數字看似矛盾。
    futures_look=f"台指基差{basis_text}點；夜盤{night_pct_text}%（相對前結算）；夜低{night_low_text}點；外資期貨淨 OI {display(foreign_fut,0)}口"
    futures_compass=f"夜盤漲跌幅 {night_pct_text}%（相對前結算）；基差 {basis_text}點；{regime_label}"
    futures_target=f"夜盤低點 {night_low_text}點為階梯觀察位（非保證支撐）；觸發與失效以操作計畫卡為準"

    options_look=f"PCR {pcr_text}；GEX 依有效來源資料；Put Wall {put_wall_text}"
    options_compass=(f"PCR{pcr_text}偏低，Put Wall {put_wall_text}為觀察位" if pcr is not None and pcr<0.6 and put_wall is not None else f"選擇權資料 PCR {pcr_text}、Put Wall {put_wall_text}；缺值不推定方向")
    options_target=(f"Put Wall {put_wall} 為階梯觀察位；觸發與失效以操作計畫卡為準" if pcr is not None and pcr<0.6 and put_wall is not None else f"PCR／Put Wall 有效資料不足時不設定價位觀察")

    kpi_look=f"KPI 8宮格：加權{display(close)}點；漲跌幅{display(s.get('spot_pct'))}%；外資{display(foreign)}億元；Bias{bias}分；{regime_label}；{hist_str}"
    kpi_compass=f"{bias}分{regime_label}；{factor_quality_summary}；費半有效權重{weights.get('us_sox',0):.2f}%；{hist_str}"
    kpi_target=f"操作計畫見總覽操作計畫卡（Bias {bias}分）；Put Wall {put_wall_text} 為階梯觀察位；{hist_str}"

    top10_look=f"前十大多空淨 OI {display(top10,0)}口；外資日盤淨交易 {display(foreign_day,0)}口；OI 為存量、日盤淨交易為流量，不直接相減"
    top10_compass=f"前十大淨 OI {direction(top10)}；外資日盤淨交易 {direction(foreign_day)}；分開觀察存量與流量"; top10_target="追蹤前十大多空淨 OI 及其變化；淨 OI 不等同價格支撐／壓力"

    # 主力三市透視：結論與警示句皆依實際三市場方向條件產生。2026-12-10 曾寫死
    # 「期貨流量偏多／單日淨買超」，與當日外資期貨日盤 -2,540 口、選擇權日盤
    # +385 口相反，且與同一句前半的「期貨日盤淨交易偏空」自相矛盾。
    if three_market_text == "三市場方向分歧":
        three_market_conclusion = "三市場方向分歧（跨市場訊號分歧），暫不構成單邊方向共識"
        three_market_follow = "若三市場仍互相背離，維持分歧判讀，等待下一交易日數據確認；"
    elif three_market_text in ("三市場一致偏多", "三市場一致偏空"):
        three_market_conclusion = f"{three_market_text}，構成單邊方向共識"
        three_market_follow = "若三市場轉為背離，改以分歧判讀，等待下一交易日數據確認；"
    else:
        three_market_conclusion = "三市場資料不完整，不能判定一致性"
        three_market_follow = "三市場資料不完整時不預設方向，等待下一交易日數據確認；"
    # 主力意圖解碼：同一組三市場方向（現貨、期貨流量、選擇權流量）決定
    # 「方向分歧／方向一致」的描述。2026-12-10 以前寫死「方向分歧」，三者
    # 同向的日子也會錯寫成分歧。
    if three_market_text == "三市場一致偏多":
        intent_alignment = "外資在現貨、期貨流量、選擇權流量之間呈現方向一致，同向偏多"
        intent_report_label = "流量同向、意圖未明"
    elif three_market_text == "三市場一致偏空":
        intent_alignment = "外資在現貨、期貨流量、選擇權流量之間呈現方向一致，同向偏空"
        intent_report_label = "流量同向、意圖未明"
    elif three_market_text == "三市場方向分歧":
        intent_alignment = "外資在現貨、期貨流量、選擇權流量之間呈現方向分歧"
        intent_report_label = "流量分歧／意圖未明"
    else:
        intent_alignment = "外資在現貨、期貨流量、選擇權流量之間方向未能完整確認（部分流量缺值）"
        intent_report_label = "方向未明"
    if foreign_day is not None and foreign_day > 0:
        three_market_caution = "期貨流量偏多，不能把期貨單一買盤解讀為全面翻多。"
        futures_flow_chase = "不因期貨單日淨買超追多。"
        futures_bull_confirm = "期貨日盤淨買超延續"
        futures_bear_confirm = "期貨流量轉負"
    elif foreign_day is not None and foreign_day < 0:
        three_market_caution = "期貨流量偏空，不能把期貨單一賣盤解讀為全面翻空。"
        futures_flow_chase = "不因期貨單日淨賣超恐慌追空。"
        futures_bull_confirm = "期貨日盤轉為淨買超"
        futures_bear_confirm = "期貨流量持續偏空"
    else:
        three_market_caution = "期貨流量未見方向，不以單一市場流量推定全面方向。"
        futures_flow_chase = "不因期貨單日流量追單。"
        futures_bull_confirm = "期貨日盤轉為淨買超"
        futures_bear_confirm = "期貨流量偏空"
    if option_foreign_day is not None and option_foreign_day > 0:
        option_bull_confirm = "選擇權外資日盤流量持續偏多"
        option_bear_confirm = "選擇權轉為賣壓"
    elif option_foreign_day is not None and option_foreign_day < 0:
        option_bull_confirm = "選擇權外資日盤流量轉正"
        option_bear_confirm = "選擇權賣壓延續"
    else:
        option_bull_confirm = "選擇權外資日盤流量轉正"
        option_bear_confirm = "選擇權賣壓延續"
    if foreign is not None and foreign > 0:
        spot_bull_confirm = "外資現貨買超延續"
        spot_bear_confirm = "現貨轉為賣超"
    else:
        spot_bull_confirm = "外資現貨賣超明顯收斂或轉買"
        spot_bear_confirm = "現貨賣超延續"

    # Phase 2 dedup: one canonical card per analysis; duplicates removed
    # (audit groups A-H + merged conclusion cards). Trade-plan card is the
    # single authoritative plan; card targets are observation evidence only.
    cards={
        'DATA_REPORT 一致性檢查': {
            "look": f"DATA_REPORT 一致性檢查：{len(parsed['meta'].get('data_quality_warnings',[]))} 項警告",
            "compass": "；".join(parsed['meta'].get('data_quality_warnings',[])) if parsed['meta'].get('data_quality_warnings') else "現貨 OHLC、法人合計、成交金額、期現基差、選擇權 PCR 交叉檢查未發現矛盾",
            "target": "警告只標示資料衝突，不自動修改原始數據；請回查 DATA_REPORT 來源"
        },
        'Bias 盤前偏向': bias_card,
        'KPI 8宮格': {"look": kpi_look, "compass": kpi_compass, "target": kpi_target},
        '大盤全景': spot_card,
        '台指期 日夜': {"look": futures_look, "compass": futures_compass, "target": futures_target},
        '選擇權牆': {"look": options_look, "compass": options_compass, "target": options_target},
        '美股連動': us_card,
        '關鍵水位': {"look": f"現價{close}；Put Wall {put_wall_text}；Flip {flip_text}；Regime {regime_label}", "compass": f"只採用當日有效關鍵位；缺失價位不補硬編碼水位", "target": f"Put Wall {put_wall_text} 與 Flip {flip_text} 為階梯觀察位；觸發與失效以操作計畫卡為準，缺值時不設定價位觀察"},
        '資料完整度檢查': {"look": f"17F有效{len(active_details)}/17；正向{positive_count}項、負向{negative_count}項、缺失{disabled_count}項；資料覆蓋{analyzer.factor_quality['base_weight_coverage_pct']}%", "compass": f"有效因子權重已正規化；資料完整度 {analyzer.factor_quality['confidence']}（因子覆蓋意義，非預測信心）；不以缺失因子推定方向", "target": f"Bias {bias}；歷史校準信心見操作計畫卡；資料完整度不足時降低判讀權重"},
        '行事曆': news_card,
        '法人籌碼': {"look": f"外資現貨 {display(foreign)}億元（{direction(foreign)}）；期貨淨 OI {display(foreign_fut,0)}口；投信 {display(parsed['inst'].get('trust'))}億元；自營商 {display(parsed['inst'].get('dealer'))}億元", "compass": f"現貨外資 {direction(foreign)}、投信 {direction(parsed['inst'].get('trust'))}；依實際數值呈現，不預設對作", "target": f"追蹤外資現貨後續變化；Put Wall {put_wall_text}僅為階梯觀察位"},
        '主力三市透視': {
            "look": three_market_look,
            "compass": (
                f"結論：{three_market_conclusion}。現貨外資{direction(foreign)}"
                f"（{signed_text(foreign,'億元',1)}），期貨日盤淨交易{direction(foreign_day)}"
                f"（{signed_text(foreign_day,'口')}），選擇權外資日盤{direction(option_foreign_day)}"
                f"（{signed_text(option_foreign_day,'口')}）；{three_market_caution}"
                f"{futures_oi_status}"
            ),
            "target": (
                f"觀察證據：{futures_flow_chase}後續追蹤{spot_bull_confirm}／{spot_bear_confirm}、"
                f"{option_bull_confirm}、{futures_bull_confirm}等流量變化是否收斂；"
                f"{three_market_follow}期貨 OI 可疑時不作證據。方向與觸發以操作計畫卡為準。"
            )
        },
        '三市一致性': {
            "look": (
                f"外資跨市場方向檢查：現貨 {signed_text(foreign,'億元',1)}；期貨日盤淨交易 {signed_text(foreign_day,'口')}；"
                f"選擇權日盤 {signed_text(option_foreign_day,'口')}、夜盤 {signed_text(option_foreign_night,'口')}。"
                f"期貨 OI {display(foreign_fut,0)}口；{futures_oi_status}"
            ),
            "compass": (
                f"一致性判定：現貨{direction(foreign)}、期貨流量{direction(foreign_day)}、選擇權日盤流量{direction(option_foreign_day)}。"
                f"{three_market_text}。目前不是三市場同向訊號；且期貨 OI {('無效，不能用來確認存量方向' if futures_oi_all_zero else '仍須與前期有效快照比較，單一存量值不代表新增買賣') }。"
            ),
            "target": (
                "追蹤證據：外資現貨與期貨／選擇權日盤流量是否連續同向（偏多或偏空共識）；"
                "任一市場缺值或期貨 OI 快照異常時，標記為『共識未成立』，不以缺值補方向。"
                "共識證據只調整計畫判讀權重，不另設進場標準。"
            )
        },
        '期現選方向對照': {
            "look": (
                f"方向對照（不同單位不可加總）：現貨外資 {signed_text(foreign,'億元',1)}；"
                f"期貨日盤淨交易 {signed_text(foreign_day,'口')}；選擇權外資日盤 {signed_text(option_foreign_day,'口')}、"
                f"夜盤 {signed_text(option_foreign_night,'口')}；PCR（OI 比值）{pcr_text}倍；Put Wall {put_wall_text}。"
            ),
            "compass": (
                f"期貨流量與選擇權日盤流量：{('同向偏多' if foreign_day is not None and option_foreign_day is not None and foreign_day>0 and option_foreign_day>0 else '同向偏空' if foreign_day is not None and option_foreign_day is not None and foreign_day<0 and option_foreign_day<0 else '未形成同向訊號')}。"
                f"PCR 反映 Put／Call 未平倉量相對結構，不等於當日買賣方向；Put Wall 是履約價集中區，不是保證支撐。"
                f"因此現有數據若流量背離，應判為訊號衝突，而非用 PCR 抵銷交易流量。"
            ),
            "target": (
                f"追蹤證據：期貨與選擇權流量是否連續同向、現貨外資賣壓是否收斂；"
                f"Put Wall {put_wall_text} 為階梯觀察位，價格反應的觸發與失效以操作計畫卡為準。"
            )
        },
        '籌碼三市矩陣': {
            "look": (
                f"現貨法人淨買賣（億元）：外資 {signed_text(spot_inst_values[0],'億元',1)}、投信 {signed_text(spot_inst_values[1],'億元',1)}、自營商 {signed_text(spot_inst_values[2],'億元',1)}。"
                f"選擇權日盤淨交易（口）：外資 {signed_text(option_foreign_day,'口')}、投信 {signed_text(option_trust_day,'口')}、自營商 {signed_text(option_dealer_day,'口')}。"
            ),
            "compass": (
                f"現貨三法人：{spot_inst_text}。選擇權三法人流量：外資{direction(option_foreign_day)}、投信{direction(option_trust_day)}、自營商{direction(option_dealer_day)}。"
                f"交叉觀察：投信現貨{direction(spot_inst_values[1])}但選擇權{direction(option_trust_day)}；"
                f"自營商現貨{direction(spot_inst_values[2])}但選擇權{direction(option_dealer_day)}。"
                f"這是不同市場的方向配置差異，口數與億元不可相加，也不能直接視為避險等值。"
            ),
            "target": (
                "下一交易日逐法人追蹤：投信現貨買超是否延續、選擇權賣方／買方流量是否反轉；"
                "自營商若現貨與選擇權持續反向，先視為跨市場配置或避險可能性，未取得部位方向與 Delta 前不判定淨曝險。"
                "外資現貨賣壓與選擇權流量變化只調整籌碼證據權重；方向以操作計畫卡為準。"
            )
        },
        '主力意圖解碼': {
            "look": (
                f"可觀察證據：外資現貨 {signed_text(foreign,'億元',1)}；期貨日盤淨交易 {signed_text(foreign_day,'口')}；"
                f"期貨淨 OI {display(foreign_fut,0)}口（{'可疑快照，不採用' if futures_oi_all_zero else '存量，須與前期比較'}）；"
                f"選擇權日盤 {signed_text(option_foreign_day,'口')}、夜盤 {signed_text(option_foreign_night,'口')}。"
            ),
            "compass": (
                f"證據支持的描述：{intent_alignment}。{futures_oi_status}。"
                "目前沒有足夠資料判斷選擇權交易是買方主動、賣方承接或避險組合，也沒有足夠證據推定主力正在控盤、誘多或出貨。"
            ),
            "target": (
                "意圖判讀的最低追加證據：期貨有效 OI 的連續變化、選擇權逐履約價買賣權 OI 與主動買賣流、"
                "以及現貨法人連續日買賣超。若三類證據連續同向，才提高方向性意圖的可信度；"
                f"在資料未齊前只報告『{intent_report_label}』；意圖判讀不作操作依據。"
            )
        },
        '夜盤劇本': {"look": f"夜盤收盤{parsed['tx']['night']['c']}點；變化{parsed['tx']['night']['change']}點；基差{parsed['tx']['day']['basis']}點", "compass": f"夜盤{parsed['tx']['night']['pct']}%（夜盤劇本重要分析證據，結論與操作計畫對齊）", "target": f"夜盤低{parsed['tx']['night']['l']}為階梯觀察位；方向與觸發以操作計畫卡為準"},
        '台指期 日盤': {"look": f"台指日盤收{parsed['tx']['day']['c']}點；高{parsed['tx']['day']['h']}點；低{parsed['tx']['day']['l']}點；量{parsed['tx']['day']['vol']}口", "compass": f"日盤{parsed['tx']['day']['pct']}% 基差{parsed['tx']['day']['basis']}", "target": f"日盤低{parsed['tx']['day']['l']}為階梯觀察位"},
        '台指期 夜盤': {"look": f"台指夜盤收{parsed['tx']['night']['c']}點；高{parsed['tx']['night']['h']}點；低{parsed['tx']['night']['l']}點；量{parsed['tx']['night']['vol']}口", "compass": f"夜盤{parsed['tx']['night']['pct']}% 變化{parsed['tx']['night']['change']}", "target": f"夜盤低{parsed['tx']['night']['l']}為階梯觀察位"},
        '外資期貨': {"look": f"外資期貨淨 OI {display(foreign_fut,0)}口；日盤淨交易 {display(foreign_day,0)}口；夜盤淨交易 {display(parsed['futures'].get('foreign_night'),0)}口", "compass": f"外資期貨淨 OI {direction(foreign_fut)}" + ("（低於 -80,000 口觀察門檻）" if foreign_fut is not None and foreign_fut<-80000 else ""), "target": "淨 OI 為部位存量，日／夜盤淨交易為流量；分開觀察變化"},
        '前十大與分歧': {"look": top10_look, "compass": top10_compass, "target": top10_target},
        'GEX': {"look": f"Net GEX {display(gex)} NT$／標的價格變動 1%；Gross GEX {display(parsed.get('options',{}).get('grossGex1pct'))}；Put Wall {put_wall_text}", "compass": "GEX 是 Gamma 模型曝險估值；正負不直接等同多空方向，須結合 Gamma regime 與價格位置解讀", "target": "以 Net／Gross GEX、資料日期及模型品質觀察曝險結構，不單獨產生方向訊號"},
        'PCR 結構': {"look": f"當日 PCR {pcr_text}；未提供連續歷史序列時不繪製趨勢", "compass": f"PCR {pcr_text}；不以單日數值直接推定散戶恐慌", "target": "PCR 缺值或缺少歷史序列時不產生趨勢與反向訊號"},
        '外資選擇權分歧': {"look": f"外資選擇權日盤淨交易 {display(option_foreign_day,0)}口（{option_day_dir}）；夜盤 {display(option_foreign_night,0)}口（{option_night_dir}）；{option_session_text}", "compass": f"外資選擇權日盤 {option_day_dir}、夜盤 {option_night_dir}；日夜盤方向分開呈現", "target": "選擇權日夜淨交易是流量口數，不等同 OI 存量或單邊方向保證"},
        '亞洲指數': {"look": f"亞洲市場資料：{parsed['asiaPct_full']}", "compass": "僅呈現有來源的市場數值，不推定同步連動", "target": "依各市場實際變動分別觀察"},
        '美股期貨': {"look": f"美股期貨資料：{parsed['futPct_full']}", "compass": "僅呈現 DATA_REPORT 有效數值", "target": "資料缺值時不推定夜盤方向"},
        '美債殖利率': {"look": f"美債市場資料：{parsed['yieldPct_full']}", "compass": "顯示 DATA_REPORT 原始列值；不以固定門檻推定殖利率曲線", "target": "依當日實際殖利率與期限利差另行判讀"},
        '匯率': {"look": f"匯率市場資料：{parsed['fxPct_full']}", "compass": "以當日來源資料呈現，不由單一匯率推定外資匯出", "target": "搭配外資現貨與期貨部位交叉觀察"},
        '商品': {"look": f"商品市場資料：{parsed['commPct_full']}", "compass": "商品價格與通膨關係需搭配時間序列判讀", "target": "不以缺值或單日變動推定通膨方向"},
    }
    return cards

def _tp_num(value):
    try:
        v=float(value)
    except (TypeError,ValueError):
        return None
    return v if math.isfinite(v) and v>0 else None

def _tp_fmt(value):
    return f"{value:,.0f}" if value is not None else "unavailable"

# Bias bucket -> (direction, label, calibration confidence). Calibration from
# 2026-12-12 offline study (n=45): next-session mean return per bucket.
_TRADE_PLAN_BUCKETS=(
    (30,"strong_short","強空","歷史上 Bias 低於30的日子共10天（n=10），隔天平均 -2.20%（平均跌2.20%），是四組裡方向最明確的；但只有10天，歷史樣本有限"),
    (40,"weak_short","弱空","歷史上 Bias 30–40 的日子共14天（n=14），隔天平均 -0.24%（只小跌），方向訊號弱，所以不追空、等好位置；歷史樣本有限"),
    (50,"neutral","中性等待","歷史上 Bias 40–50 的日子共7天（n=7），隔天平均 -0.04%（幾乎沒方向），接近無訊號，先等待；歷史樣本有限"),
    (None,"long","偏多","歷史上 Bias 50以上的日子共14天（n=14），隔天平均 +0.60%（平均漲0.60%）、上漲機率79%（勝率 79%）；歷史樣本有限"),
)

# Plain-language meaning of each direction bucket, shown on the plan card.
_TRADE_PLAN_DIRECTION_PLAIN={
    "strong_short":"偏空而且力道強：優先找做空機會，但不追價，等反彈到壓力站不穩、或跌破支撐確認再動手。",
    "weak_short":"稍微偏空：方向有但不強，不追空，等反彈到壓力或跌破支撐確認，位置不好就等。",
    "neutral":"看不出方向：今天先不進場，等價格突破壓力或跌破支撐、方向確認了再評估。",
    "long":"偏多：優先找做多機會，等回檔到支撐有撐、或突破壓力站穩再動手，不追高。",
}

def _ladder_oi_share(options, dist_key, strike):
    """OI share (%) of a strike from callOiDist/putOiDist rows, or None."""
    for row in options.get(dist_key) or []:
        try:
            row_strike=float(str(row[1]).replace(',',''))
            share=float(str(row[3]).replace('%',''))
        except (TypeError,ValueError,IndexError):
            continue
        if abs(row_strike-strike)<0.5 and math.isfinite(share):
            return share
    return None

def _ladder_gex_share(options, strike):
    """Gross-GEX share (%) at the exact strike from gexLevels, or None."""
    levels=options.get('gexLevels') or []
    total=_tp_num(options.get('grossGex1pct'))
    if total is None:
        total=sum(_tp_num(r.get('gross_gex_1pct')) or 0 for r in levels) or None
    if not total:
        return None
    for row in levels:
        if isinstance(row,dict) and _tp_num(row.get('strike')) is not None \
                and abs(float(row['strike'])-strike)<0.5:
            gross=_tp_num(row.get('gross_gex_1pct'))
            return gross/total*100 if gross is not None else None
    return None

def _wall_strength(options, dist_keys, strike):
    """Qualitative wall tier from OI/GEX share: >=7% strong, >=3.5% medium.

    Returns (points 1-3, basis text). No share data -> medium (2) with an
    honest basis note; never invented precision.
    """
    shares=[]
    for dist_key in (dist_keys if isinstance(dist_keys,tuple) else (dist_keys,)):
        oi=_ladder_oi_share(options,dist_key,strike)
        if oi is not None:
            shares.append((oi,f"OI佔比{oi:.1f}%"))
    gex=_ladder_gex_share(options,strike)
    if gex is not None:
        shares.append((gex,f"GEX佔比{gex:.1f}%"))
    if not shares:
        return 2,"牆位（無OI/GEX佔比資料）"
    best=max(shares)
    points=3 if best[0]>=7 else (2 if best[0]>=3.5 else 1)
    return points,best[1]

# Kinds whose levels may trigger trade-plan scenarios (structural levels
# from the approved trade-plan design). Pivot/Max Pain/MA/day levels are
# reference evidence in the ladder; they merge into entries and add
# strength but do not by themselves become scenario triggers (Phase 1
# keeps 20261211 scenario selection identical).
_PLAN_TRIGGER_KINDS={'put_wall','call_wall','gamma_wall','flip',
                     'night_high','night_low','prev_high','prev_low','prev_close'}

def _technical_ladder_candidates(tech, anchor):
    """Technical / volume-price ladder candidates (user 2026-12-16).

    The ladder was mostly chip-based （選擇權牆/Max Pain/GEX); these add
    technical families so key-level measurement can compare source
    accuracy. All computed from builder technical history already at
    hand (TWII daily OHLCV, up to ~90 sessions); no new sources, and
    insufficient history means the level is honestly absent.

    Basis: spot (TWII) prices, unadjusted — the same basis the existing
    pivot/MA/prev-day spot levels already use against the futures
    night-close anchor, so measurement stays comparable across sources.

    Every candidate is evidence-only (kind not in _PLAN_TRIGGER_KINDS)
    and starts at strength 弱 (1 point); only the shared 0.5% merge
    with other sources upgrades it. Scenario entry/stop/target
    selection is unchanged until measurement proves accuracy.
    Returns candidate tuples (label, kind, price, prio, points, basis).
    """
    tech=tech or {}
    def series(key):
        return tech.get(key) or []
    closes,opens,highs,lows,volumes,dates=(series(k) for k in
        ('closes','opens','highs','lows','volumes','dates'))
    n=max(len(closes),len(highs),len(lows))
    def at(arr,i):
        v=arr[i] if i<len(arr) else None
        return float(v) if isinstance(v,(int,float)) and math.isfinite(v) and v>0 else None
    rows=[]
    for i in range(n):
        c=at(closes,i)
        if c is None:
            continue
        d=dates[i] if i<len(dates) and isinstance(dates[i],str) else None
        rows.append({'date':d,'open':at(opens,i),'high':at(highs,i),
                     'low':at(lows,i),'close':c,
                     'volume':at(volumes,i)})
    out=[]
    def add(label,kind,price,basis=None):
        if price is not None and math.isfinite(price) and price>0:
            out.append((label,kind,round(price,2),7,1,basis))
    def md(row):
        d=row.get('date') or ''
        return f" {d[5:]}" if len(d)>=10 else ""
    hl=[r for r in rows if r['high'] is not None and r['low'] is not None]
    recent=hl[-60:]
    # 1. Swing highs/lows: fractal 2-left/2-right over last 60 sessions,
    #    nearest two on each side of the anchor.
    swing_hi,swing_lo=[],[]
    for i in range(2,len(recent)-2):
        h,l=recent[i]['high'],recent[i]['low']
        if all(h>recent[j]['high'] for j in (i-2,i-1,i+1,i+2)):
            swing_hi.append(recent[i])
        if all(l<recent[j]['low'] for j in (i-2,i-1,i+1,i+2)):
            swing_lo.append(recent[i])
    for r in sorted((r for r in swing_hi if r['high']>anchor),
                    key=lambda r:r['high'])[:2]:
        add(f"前波高{md(r)}",'swing_high',r['high'])
    for r in sorted((r for r in swing_lo if r['low']<anchor),
                    key=lambda r:-r['low'])[:2]:
        add(f"前波低{md(r)}",'swing_low',r['low'])
    # 2. Fibonacci retracement of the last-60-session major range:
    #    highest high vs lowest low, direction by which came first.
    #    Only levels inside the ±3% main band (1-decimal rule) enter.
    if len(recent)>=10:
        hi_row=max(recent,key=lambda r:r['high'])
        lo_row=min(recent,key=lambda r:r['low'])
        hi,lo=hi_row['high'],lo_row['low']
        if hi>lo:
            down=recent.index(hi_row)<recent.index(lo_row)
            for ratio in (0.382,0.5,0.618):
                price=(lo+ratio*(hi-lo)) if down else (hi-ratio*(hi-lo))
                if abs(round((price-anchor)/anchor*100,1))<=3.0:
                    add(f"Fib {ratio*100:.1f}%",'fib',price,
                        "近60日高低點回檔" if down else "近60日低高點回檔")
            # Fibonacci extension (Phase 1 technical expansion,
            # 2026-12-16): projection beyond the range end in the
            # trend direction (down: below lo; up: above hi). Same
            # 60-session swing as retracement. Evidence-only; NOT yet
            # a scenario target (Phase 3 after measurement proves
            # reach rates). Capped at ±12% of anchor to avoid clutter;
            # outside ±3% they land in far_levels as context.
            for ratio in (1.272,1.618):
                price=(hi-ratio*(hi-lo)) if down else (lo+ratio*(hi-lo))
                if abs((price-anchor)/anchor*100)<=12.0:
                    add(f"Fib擴展{ratio*100:.1f}%",'fib_ext',price,
                        "近60日高低點擴展" if down else "近60日低高點擴展")
    # 3. Bollinger Bands (20,2), population stdev of last 20 closes.
    if len(rows)>=20:
        c20=[r['close'] for r in rows[-20:]]
        mean=sum(c20)/20
        sd=math.sqrt(sum((c-mean)**2 for c in c20)/20)
        add("布林上軌",'bollinger_upper',mean+2*sd)
        add("布林下軌",'bollinger_lower',mean-2*sd)
    # 4. 10MA / 60MA (60MA honestly absent under 60 closes).
    if len(rows)>=10:
        add("10MA",'ma10',sum(r['close'] for r in rows[-10:])/10)
    if len(rows)>=60:
        add("60MA",'ma60',sum(r['close'] for r in rows[-60:])/60)
    # 5. Prior week / prior month high-low (needs dated rows).
    dated=[r for r in hl if r['date'] and len(r['date'])>=10]
    if dated:
        try:
            last=datetime.strptime(dated[-1]['date'][:10],'%Y-%m-%d').date()
        except ValueError:
            last=None
        if last is not None:
            def period_rows(pred):
                sel=[]
                for r in dated:
                    try:
                        d=datetime.strptime(r['date'][:10],'%Y-%m-%d').date()
                    except ValueError:
                        continue
                    if pred(d):
                        sel.append(r)
                return sel
            last_iso=last.isocalendar()[:2]
            prev_week=period_rows(
                lambda d:d.isocalendar()[:2]<last_iso and
                (last-d).days<=14)
            # Keep only the most recent prior ISO week present.
            if prev_week:
                wk=max(datetime.strptime(r['date'][:10],'%Y-%m-%d').date()
                       .isocalendar()[:2] for r in prev_week)
                prev_week=[r for r in prev_week
                           if datetime.strptime(r['date'][:10],'%Y-%m-%d')
                           .date().isocalendar()[:2]==wk]
                add("前週高",'prev_week_high',max(r['high'] for r in prev_week))
                add("前週低",'prev_week_low',min(r['low'] for r in prev_week))
            prev_month=period_rows(
                lambda d:(d.year,d.month)<(last.year,last.month))
            if prev_month:
                ym=max((int(r['date'][:4]),int(r['date'][5:7]))
                       for r in prev_month)
                prev_month=[r for r in prev_month
                            if (int(r['date'][:4]),int(r['date'][5:7]))==ym]
                add("前月高",'prev_month_high',
                    max(r['high'] for r in prev_month))
                add("前月低",'prev_month_low',
                    min(r['low'] for r in prev_month))
    # 6. Unfilled gaps: open beyond prior day's range, zone not yet
    #    traded back through. Level = zone edge nearest the anchor;
    #    nearest unfilled gap on each side. Needs opens (DB fallback
    #    has none -> honestly absent).
    gaps=[]
    for i in range(1,len(rows)):
        prev,cur=rows[i-1],rows[i]
        if cur['open'] is None or prev['high'] is None or prev['low'] is None:
            continue
        if cur['open']>prev['high']:
            zone=(prev['high'],cur['open'])
            filled=any(r['low'] is not None and r['low']<=zone[0]
                       for r in rows[i:])
        elif cur['open']<prev['low']:
            zone=(cur['open'],prev['low'])
            filled=any(r['high'] is not None and r['high']>=zone[1]
                       for r in rows[i:])
        else:
            continue
        if not filled:
            edge=min(zone,key=lambda p:abs(p-anchor))
            gaps.append((edge,cur))
    for side_rows in ([g for g in gaps if g[0]>anchor],
                      [g for g in gaps if g[0]<anchor]):
        if side_rows:
            edge,row=min(side_rows,key=lambda g:abs(g[0]-anchor))
            add(f"跳空缺口{md(row)}",'gap',edge,"未回補缺口近錨點邊")
    # 7. Volume-price from daily OHLCV only (no intraday profile/POC
    #    is fabricated): max-volume day high/low of last 20 sessions
    #    and 20-session volume-weighted average typical price.
    vol_rows=[r for r in rows[-20:]
              if r['volume'] is not None and r['high'] is not None
              and r['low'] is not None]
    if len(vol_rows)>=10:
        peak=max(vol_rows,key=lambda r:r['volume'])
        add(f"爆量日高{md(peak)}",'volume_day_high',peak['high'],
            "近20日最大量日")
        add(f"爆量日低{md(peak)}",'volume_day_low',peak['low'],
            "近20日最大量日")
        total_vol=sum(r['volume'] for r in vol_rows)
        if total_vol>0:
            vwap=sum((r['high']+r['low']+r['close'])/3*r['volume']
                     for r in vol_rows)/total_vol
            add("20日量加權均價",'vwap20',vwap,"日K典型價量加權")
    # 8. Round-number psychological levels: nearest 千點 each side.
    add("整數關卡",'round_number',math.floor(anchor/1000)*1000
        if anchor%1000 else anchor-1000)
    add("整數關卡",'round_number',math.ceil(anchor/1000)*1000
        if anchor%1000 else anchor+1000)
    return out

# ===== Phase 1 technical expansion: TAIFEX tick pipeline (2026-12-16) =====
# Post-market analysis on TX near-month futures (user ruling): the
# official TAIFEX daily tick file (free, ~3MB, published ~16:35-16:53,
# retained 30 trading days) is downloaded at build time for T0,
# filtered to TX near-month outright trades, and reduced to 5-minute
# bars + a volume-profile summary cached in dashboards/ (bot-committed
# like plan_history.json). Raw ticks never enter the repo; only derived
# bars/statistics are published. Download/parse failure degrades to
# honest unavailable — no stale profile is passed off as current, and
# every profile carries its date + contract month label.
TX_TICK_URL = ("https://www.taifex.com.tw/file/taifex/Dailydownload/"
               "DailydownloadCSV/Daily_{y}_{m:02d}_{d:02d}.zip")
TX_5M_CACHE_PATH = "dashboards/tx_5m_cache.json"
TX_TICK_TIMEOUT = 25          # per attempt; probe: 9-19s download
TX_TICK_ATTEMPTS = 2          # T0 file only; backfill days get 1
TX_BACKFILL_DAYS = 30         # TAIFEX retention window
TX_BACKFILL_DEADLINE = 150    # seconds, first-run backfill bound
TX_PROFILE_BUCKET = 10        # points per volume-profile bucket

def _tx_session(time_int):
    """Day 08:45-13:45, night 15:00-05:00 (file spans both)."""
    if 84500 <= time_int <= 134500:
        return 'day'
    if time_int >= 150000 or time_int <= 50000:
        return 'night'
    return None

def _tx_bars(ticks, minutes=5):
    """OHLCV bars from (time_int, price, qty) ticks, time-ordered."""
    bars = {}
    for t, price, qty in sorted(ticks):
        hh, mm = t // 10000, (t // 100) % 100
        bucket = (hh * 60 + mm) // minutes * minutes
        label = f"{bucket // 60:02d}{bucket % 60:02d}"
        bar = bars.get(label)
        if bar is None:
            bars[label] = [label, price, price, price, price, qty]
        else:
            bar[2] = max(bar[2], price); bar[3] = min(bar[3], price)
            bar[4] = price; bar[5] += qty
    return [bars[k] for k in sorted(bars)]

def _tx_volume_profile(day_ticks, night_ticks, bucket=TX_PROFILE_BUCKET):
    """Exact tick volume profile (day session) + day/night VWAP.

    POC = center of the highest-volume 10-point bucket; value area =
    smallest contiguous bucket range around POC holding >=70% of day
    volume (expand toward the larger neighbor). VWAP per session.
    """
    def vwap(ticks):
        vol = sum(q for _, _, q in ticks)
        return (round(sum(p * q for _, p, q in ticks) / vol, 1)
                if vol > 0 else None)
    profile = {'bucket_pts': bucket,
               'day_volume': sum(q for _, _, q in day_ticks),
               'night_volume': sum(q for _, _, q in night_ticks),
               'vwap_day': vwap(day_ticks),
               'vwap_night': vwap(night_ticks),
               # Single full-day VWAP (user ruling 2026-12-19): day+night
               # ticks volume-weighted; None scope handled by helper.
               'vwap_full': vwap(day_ticks + night_ticks)
               if night_ticks else None,
               'poc': None, 'vah': None, 'val': None,
               'night_profile': None}
    def stats(ticks):
        """POC/VA (10pt-exact) + 25pt chart buckets for one session.

        Chart buckets aggregate from ticks, not the 10pt buckets:
        25 is not a multiple of 10, re-bucketing would misalign
        edges by up to 5pt. Display only.
        """
        if not ticks:
            return None
        buckets = {}
        for _, price, qty in ticks:
            b = int(price // bucket) * bucket
            buckets[b] = buckets.get(b, 0) + qty
        poc_bucket = max(buckets, key=lambda b: buckets[b])
        total = sum(buckets.values())
        lo = hi = poc_bucket
        covered = buckets[poc_bucket]
        while covered < 0.70 * total:
            below = buckets.get(lo - bucket, 0)
            above = buckets.get(hi + bucket, 0)
            if below == 0 and above == 0:
                break
            if above >= below:
                hi += bucket; covered += above
            else:
                lo -= bucket; covered += below
        chart = {}
        for _, price, qty in ticks:
            cb = int(price // 25) * 25
            chart[cb] = chart.get(cb, 0) + qty
        return {'poc': poc_bucket + bucket / 2,
                'poc_bucket': [poc_bucket, poc_bucket + bucket],
                'vah': hi + bucket, 'val': lo,
                'poc_volume': buckets[poc_bucket],
                'chart_buckets': [[b, chart[b]] for b in sorted(chart)]}
    day = stats(day_ticks)
    if day:
        profile.update(day)
        profile['chart_bucket_pts'] = 25
    # Previous-night session (tick file D night = D-1 15:00 -> D
    # 05:00): faint chart overlay only, never ladder levels or
    # scenario input. Absent ticks -> None, honestly not drawn.
    profile['night_profile'] = stats(night_ticks)
    return profile

def parse_tx_tick_zip(content, date_iso):
    """Parse one TAIFEX daily tick zip -> near-month bars + profile.

    Near month = outright YYYYMM contract with the largest day-session
    volume (spread contracts like 202612/202701 excluded). Raises
    ValueError on malformed payload; caller degrades to unavailable.
    """
    import csv, io, zipfile
    with zipfile.ZipFile(io.BytesIO(content)) as z:
        names = [n for n in z.namelist() if n.lower().endswith('.csv')]
        if not names:
            raise ValueError('tick zip has no csv')
        raw = z.read(names[0])
    text = raw.decode('big5', errors='replace')
    by_month = {}
    for row in csv.reader(io.StringIO(text)):
        if len(row) < 6 or row[1].strip() != 'TX':
            continue
        month = row[2].strip()
        if not re.fullmatch(r'\d{6}', month):
            continue  # spread contracts and weeklies excluded
        try:
            t = int(row[3]); price = float(row[4]); qty = int(row[5]) // 2
        except ValueError:
            continue
        session = _tx_session(t)
        if session is None or price <= 0 or qty <= 0:
            continue
        by_month.setdefault(month, {'day': [], 'night': []})[session] \
            .append((t, price, qty))
    if not by_month:
        raise ValueError('no TX outright ticks')
    month = max(by_month,
                key=lambda m: (sum(q for _, _, q in by_month[m]['day']), m))
    day_ticks = by_month[month]['day']
    night_ticks = by_month[month]['night']
    if not day_ticks:
        raise ValueError('no TX day-session ticks')
    return {'date': date_iso, 'contract_month': month,
            'day': _tx_bars(day_ticks), 'night': _tx_bars(night_ticks),
            'profile': _tx_volume_profile(day_ticks, night_ticks)}

def _fetch_tx_tick_day(date_iso, attempts=TX_TICK_ATTEMPTS,
                       timeout=TX_TICK_TIMEOUT, getter=None):
    """Download+parse one day. Returns (status, parsed|None).

    status: ok / not_found (404, expired or not yet published) /
    failed (network/parse). Distinct states per fallback design:
    404 backfill days are not retried; T0 failure stays unavailable.
    """
    y, m, d = (int(x) for x in date_iso.split('-'))
    url = TX_TICK_URL.format(y=y, m=m, d=d)
    if getter is None:
        import requests
        getter = lambda u, timeout: requests.get(u, timeout=timeout)
    last = 'failed'
    for attempt in range(attempts):
        try:
            resp = getter(url, timeout=timeout)
            if resp.status_code == 404:
                return 'not_found', None
            if resp.status_code != 200 or not resp.content:
                last = 'failed'
            else:
                return 'ok', parse_tx_tick_zip(resp.content, date_iso)
        except Exception as e:
            print(f"[V9-17F] TX tick {date_iso} attempt "
                  f"{attempt + 1}/{attempts} failed: "
                  f"{type(e).__name__}: {e}")
            last = 'failed'
        if attempt + 1 < attempts:
            time.sleep(2)
    return last, None

def _load_tx_cache(cache_path):
    path = pathlib.Path(cache_path)
    if path.exists():
        try:
            cache = json.loads(path.read_text(encoding='utf-8'))
            if isinstance(cache, dict) and isinstance(cache.get('days'), dict):
                cache.setdefault('unavailable', [])
                return cache
        except Exception as e:
            print(f"[V9-17F] TX 5m cache unreadable, starting fresh: {e}")
    return {'version': 1,
            'source': 'TAIFEX daily tick file, derived 5m bars + profile',
            'days': {}, 'unavailable': []}

def ensure_tx_volume_profile(t0_iso, cache_path=TX_5M_CACHE_PATH,
                             fetcher=None, backfill_days=TX_BACKFILL_DAYS,
                             deadline_s=TX_BACKFILL_DEADLINE):
    """T0 volume profile + 5m-bar cache maintenance (failure-safe).

    T0 is fetched first (2 attempts); missing trading days within the
    30-day retention window backfill in parallel under a deadline
    (first run ~30 files, later runs append one day, idempotent).
    Returns profile dict with status ok/unavailable; never raises.
    """
    started = time.time()
    if not t0_iso:
        return {'status': 'unavailable', 'date': None,
                'note': 'T0 日期不明，量價位階缺席，不推估'}
    try:
        cache = _load_tx_cache(cache_path)
        days = cache['days']
        fetch = fetcher or _fetch_tx_tick_day
        # Trading-day window ending at T0 (calendar unknown -> T0 only).
        window = [t0_iso]
        cursor = t0_iso
        while len(window) < backfill_days:
            prev = _prev_trading_day_iso(cursor)
            if prev is None:
                break
            window.append(prev); cursor = prev
        unavailable = set(cache.get('unavailable') or [])
        missing = [d for d in window
                   if d not in days and d not in unavailable]
        # One-time cache upgrade: T0 profile cached before chart
        # buckets existed, or with a stale display bucket width
        # (50pt before 2026-12-19, now 25pt) -> refetch T0 once;
        # failure keeps the old profile (levels intact, overlay
        # renders at its stored width via chart_bucket_pts).
        t0_entry = days.get(t0_iso)
        t0_profile = (t0_entry or {}).get('profile') or {}
        if t0_entry and (not t0_profile.get('chart_buckets')
                         or t0_profile.get('chart_bucket_pts') != 25
                         or (t0_profile.get('night_volume')
                             and not t0_profile.get('night_profile'))) \
                and t0_iso not in missing:
            missing.insert(0, t0_iso)
        changed = False
        # T0 first, serially, so the profile never waits on backfill.
        if t0_iso in missing:
            status, parsed = fetch(t0_iso)
            missing.remove(t0_iso)
            if status == 'ok':
                days[t0_iso] = parsed; changed = True
            elif status == 'not_found' and t0_iso not in days:
                unavailable.add(t0_iso); changed = True
        # Backfill the rest in parallel, 1 attempt each, deadline-bound.
        if missing:
            from concurrent.futures import (ThreadPoolExecutor,
                                            as_completed, TimeoutError
                                            as FuturesTimeout)
            pool = ThreadPoolExecutor(max_workers=6)
            try:
                futures = {pool.submit(fetch, d, 1): d for d in missing}
                try:
                    for fut in as_completed(
                            futures,
                            timeout=max(1, deadline_s - (time.time() - started))):
                        d = futures[fut]
                        try:
                            status, parsed = fut.result()
                        except Exception:
                            continue
                        if status == 'ok':
                            days[d] = parsed; changed = True
                        elif status == 'not_found':
                            unavailable.add(d); changed = True
                except FuturesTimeout:
                    print("[V9-17F] TX tick backfill deadline reached; "
                          "remaining days retry next build")
            finally:
                pool.shutdown(wait=False, cancel_futures=True)
        if changed:
            # Prune to a bounded history (Phase 2 structure needs
            # months, not years; ~400 days of 5m bars is a few MB).
            for old in sorted(days)[:-400]:
                del days[old]
            cache['unavailable'] = sorted(unavailable)[-60:]
            path = pathlib.Path(cache_path)
            path.parent.mkdir(parents=True, exist_ok=True)
            tmp = path.with_suffix('.tmp')
            tmp.write_text(json.dumps(cache, ensure_ascii=False),
                           encoding='utf-8')
            tmp.replace(path)
        entry = days.get(t0_iso)
        elapsed = round(time.time() - started, 1)
        if not entry:
            return {'status': 'unavailable', 'date': t0_iso,
                    'note': f"前日（{t0_iso}）台指期逐筆資料 unavailable，"
                            "量價位階缺席，不沿用舊資料",
                    'cache_days': len(days), 'elapsed_s': elapsed}
        profile = dict(entry.get('profile') or {})
        profile.update({'status': 'ok', 'date': t0_iso,
                        'contract_month': entry.get('contract_month'),
                        'cache_days': len(days), 'elapsed_s': elapsed})
        print(f"[V9-17F] TX volume profile {t0_iso} "
              f"contract={profile['contract_month']} POC={profile.get('poc')} "
              f"VA={profile.get('val')}-{profile.get('vah')} "
              f"VWAP full={profile.get('vwap_full')} day={profile.get('vwap_day')} "
              f"cache_days={len(days)} elapsed={elapsed}s")
        return profile
    except Exception as e:
        print(f"[V9-17F] TX volume profile unavailable: "
              f"{type(e).__name__}: {e}")
        return {'status': 'unavailable', 'date': t0_iso,
                'note': f"前日（{t0_iso}）台指期逐筆資料 unavailable，"
                        "量價位階缺席，不沿用舊資料"}

# ===== Phase 2 technical expansion: multi-timeframe structure =====
# Post-market evidence from the cached TX 5m bars: 5/15/60-minute
# market structure (swing HH/HL/LH/LL) + Bollinger (20,2) bandwidth /
# %B, day and night sessions separate (user-accepted default).
# Evidence only: never feeds Bias, plan direction, or scenario
# selection. The daily state is archived in plan_history so its
# relation to next-day direction/range can be validated forward;
# no predictive claim until that sample supports it.
MTF_TIMEFRAMES = (5, 15, 60)
MTF_MIN_BARS = 25          # Bollinger(20) + swing confirmation room

def _mtf_chronological(bars, session):
    """Cache bars in true time order.

    Night bars are stored label-sorted (0000..0455 then 1500..2355)
    but the session runs 15:00 -> 05:00, so rotate at 1500.
    """
    bars = [b for b in (bars or [])
            if isinstance(b, (list, tuple)) and len(b) >= 6]
    if session == 'night':
        return ([b for b in bars if str(b[0]) >= '1500']
                + [b for b in bars if str(b[0]) < '1500'])
    return sorted(bars, key=lambda b: str(b[0]))

def _mtf_series(cache, t0_iso, session):
    """Chronological 5m bars for one session, latest contract only.

    Rollover segmentation: bars from older contract months are
    excluded (price jump at settlement would corrupt swings and
    Bollinger); the segment start is reported honestly. Only days
    <= T0 are used — never future bars.
    """
    days = (cache or {}).get('days') or {}
    dates = sorted(d for d in days if t0_iso and d <= t0_iso)
    if not dates:
        return [], None, None
    contract = days[dates[-1]].get('contract_month')
    series, segment_start = [], None
    for date in dates:
        entry = days[date]
        if entry.get('contract_month') != contract:
            series, segment_start = [], None
            continue
        if segment_start is None:
            segment_start = date
        for bar in _mtf_chronological(entry.get(session), session):
            series.append({'date': date, 'label': str(bar[0]),
                           'o': bar[1], 'h': bar[2], 'l': bar[3],
                           'c': bar[4], 'v': bar[5]})
    return series, contract, segment_start

def _mtf_resample(series, minutes):
    """Resample 5m bars to 15/60m within each date+session segment.

    Buckets align to the first bar of each date's session (day
    08:45, night 15:00), so a 60m day bar is 08:45-09:45 etc. and
    bars never merge across dates or sessions.
    """
    if minutes == 5:
        return list(series)
    step = minutes // 5
    out = []
    current_date, group = None, []
    def flush(group):
        if not group:
            return
        out.append({'date': group[0]['date'], 'label': group[0]['label'],
                    'o': group[0]['o'],
                    'h': max(b['h'] for b in group),
                    'l': min(b['l'] for b in group),
                    'c': group[-1]['c'],
                    'v': sum(b['v'] for b in group)})
    for bar in series:
        if bar['date'] != current_date:
            flush(group); group = []; current_date = bar['date']
        group.append(bar)
        if len(group) == step:
            flush(group); group = []
    flush(group)
    return out

def _mtf_swings(bars, wing=2):
    """Confirmed fractal swing highs/lows (2 bars each side)."""
    highs, lows = [], []
    for i in range(wing, len(bars) - wing):
        window = bars[i - wing:i + wing + 1]
        if bars[i]['h'] == max(b['h'] for b in window) and \
                sum(1 for b in window if b['h'] == bars[i]['h']) == 1:
            highs.append({'price': bars[i]['h'], 'date': bars[i]['date'],
                          'label': bars[i]['label'], 'index': i})
        if bars[i]['l'] == min(b['l'] for b in window) and \
                sum(1 for b in window if b['l'] == bars[i]['l']) == 1:
            lows.append({'price': bars[i]['l'], 'date': bars[i]['date'],
                         'label': bars[i]['label'], 'index': i})
    return highs, lows

def _mtf_structure(bars):
    """Classify swing sequence; last close vs last swing = BOS."""
    highs, lows = _mtf_swings(bars)
    if len(highs) < 2 or len(lows) < 2:
        return {'state': 'unavailable', 'label': '結構資料不足',
                'swing_high': highs[-1] if highs else None,
                'swing_low': lows[-1] if lows else None,
                'bos': None}
    hh = highs[-1]['price'] > highs[-2]['price']
    lh = highs[-1]['price'] < highs[-2]['price']
    hl = lows[-1]['price'] > lows[-2]['price']
    ll = lows[-1]['price'] < lows[-2]['price']
    if hh and hl:
        state, label = 'uptrend', '多頭結構（高點墊高、低點墊高）'
    elif lh and ll:
        state, label = 'downtrend', '空頭結構（高點降低、低點降低）'
    elif hh and ll:
        state, label = 'expanding', '盤整擴張（高點墊高、低點降低）'
    elif lh and hl:
        state, label = 'contracting', '盤整收斂（高點降低、低點墊高）'
    else:
        state, label = 'range', '盤整（高低點未分方向）'
    close = bars[-1]['c']
    bos = None
    if close > highs[-1]['price']:
        bos = 'up'
    elif close < lows[-1]['price']:
        bos = 'down'
    return {'state': state, 'label': label,
            'swing_high': {k: highs[-1][k] for k in ('price', 'date', 'label')},
            'swing_low': {k: lows[-1][k] for k in ('price', 'date', 'label')},
            'bos': bos}

def _mtf_bollinger(bars, period=20, mult=2.0):
    """Bollinger(20,2): bandwidth, its percentile in segment, %B."""
    closes = [b['c'] for b in bars]
    if len(closes) < period:
        return None
    widths = []
    for i in range(period - 1, len(closes)):
        window = closes[i - period + 1:i + 1]
        mid = sum(window) / period
        var = sum((x - mid) ** 2 for x in window) / period
        widths.append((4 * mult / 2 * math.sqrt(var)) / mid * 100
                      if mid else 0.0)
    window = closes[-period:]
    mid = sum(window) / period
    sd = math.sqrt(sum((x - mid) ** 2 for x in window) / period)
    upper, lower = mid + mult * sd, mid - mult * sd
    bandwidth = (upper - lower) / mid * 100 if mid else 0.0
    pct = (sum(1 for w in widths if w <= bandwidth) / len(widths) * 100
           if widths else None)
    pct_b = ((closes[-1] - lower) / (upper - lower)
             if upper > lower else 0.5)
    if pct is not None and pct <= 20:
        state = '帶寬收縮（近段低檔，波動壓縮中）'
    elif pct is not None and pct >= 80:
        state = '帶寬擴張（近段高檔，波動放大中）'
    else:
        state = '帶寬中性'
    if pct_b >= 1:
        position = '收盤在上軌之上（沿上軌走強）'
    elif pct_b <= 0:
        position = '收盤在下軌之下（沿下軌走弱）'
    elif pct_b >= 0.8:
        position = '收盤靠近上軌'
    elif pct_b <= 0.2:
        position = '收盤靠近下軌'
    else:
        position = '收盤在通道中段'
    return {'mid': round(mid, 1), 'upper': round(upper, 1),
            'lower': round(lower, 1),
            'bandwidth_pct': round(bandwidth, 2),
            'bandwidth_percentile': round(pct) if pct is not None else None,
            'pct_b': round(pct_b, 2), 'state': state,
            'position': position, 'samples': len(widths)}

MTF_CHART_BARS = 60

def _mtf_chart(bars, period=20, mult=2.0):
    """Last-N bars + Bollinger series + swing markers for mini chart.

    Compact arrays: bars [label,o,h,l,c], bb [upper,mid,lower]|null
    aligned per bar (null until period closes), swings as
    [index_in_window, price, 'H'|'L'] for last two highs/lows.
    """
    window = bars[-MTF_CHART_BARS:]
    offset = len(bars) - len(window)
    closes = [b['c'] for b in bars]
    bb = []
    for i in range(offset, len(bars)):
        if i + 1 < period:
            bb.append(None)
            continue
        w = closes[i - period + 1:i + 1]
        mid = sum(w) / period
        sd = math.sqrt(sum((x - mid) ** 2 for x in w) / period)
        bb.append([round(mid + mult * sd, 1), round(mid, 1),
                   round(mid - mult * sd, 1)])
    highs, lows = _mtf_swings(bars)
    swings = [[s['index'] - offset, s['price'], kind]
              for kind, seq in (('H', highs[-2:]), ('L', lows[-2:]))
              for s in seq if s['index'] >= offset]
    return {
        'bars': [[b['label'], b['o'], b['h'], b['l'], b['c']]
                 for b in window],
        'date_first': window[0]['date'] if window else None,
        'date_last': window[-1]['date'] if window else None,
        'bb': bb,
        'swings': sorted(swings),
    }

def build_mtf_structure(t0_iso, cache_path=TX_5M_CACHE_PATH, cache=None):
    """Multi-timeframe structure evidence card data (failure-safe)."""
    started = time.time()
    try:
        if not t0_iso:
            return {'status': 'unavailable',
                    'note': 'T0 日期不明，多週期結構缺席，不推估'}
        if cache is None:
            cache = _load_tx_cache(cache_path)
        sessions = {}
        for session in ('day', 'night'):
            series, contract, segment_start = _mtf_series(
                cache, t0_iso, session)
            frames = {}
            for minutes in MTF_TIMEFRAMES:
                bars = _mtf_resample(series, minutes)
                if len(bars) < MTF_MIN_BARS:
                    frames[str(minutes)] = {
                        'status': 'unavailable', 'bars': len(bars),
                        'note': f"{minutes}分K 僅 {len(bars)} 根"
                                f"（需 {MTF_MIN_BARS}），樣本不足"}
                    continue
                structure = _mtf_structure(bars)
                frames[str(minutes)] = {
                    'status': 'ok', 'bars': len(bars),
                    'last_close': bars[-1]['c'],
                    'last_date': bars[-1]['date'],
                    'last_label': bars[-1]['label'],
                    'structure': structure,
                    'bollinger': _mtf_bollinger(bars),
                    'chart': _mtf_chart(bars)}
            # Session-date truth (2026-12-18): the TAIFEX tick file
            # dated D contains the night session that ENDS on D 05:00
            # (started D-1 15:00), i.e. the night BEFORE the T0 day
            # session — never the current anchor night (T0 15:00 ->
            # T0+1 05:00), whose tick file is unpublished at build
            # time. Label it as such instead of implying freshness.
            _last = series[-1] if series else None
            sessions[session] = {
                'contract_month': contract,
                'segment_start': segment_start,
                'bars_5m': len(series),
                'frames': frames,
                'label': ('日盤' if session == 'day'
                          else '前一夜盤（T0前晚15:00→T0 05:00）'),
                'last_date': _last['date'] if _last else None,
                'last_label': _last['label'] if _last else None,
                'last_close': _last['c'] if _last else None}
        # Alignment across timeframes (day session is primary).
        states = []
        for minutes in MTF_TIMEFRAMES:
            frame = sessions['day']['frames'][str(minutes)]
            if frame.get('status') == 'ok':
                states.append((minutes,
                               frame['structure']['state'],
                               frame['bollinger']))
        ups = [m for m, s, _ in states if s == 'uptrend']
        downs = [m for m, s, _ in states if s == 'downtrend']
        _avail = [m for m, _, _ in states]
        _missing_tf = [m for m in MTF_TIMEFRAMES if m not in _avail]
        if states and len(ups) == len(states):
            alignment = (f"日盤可用週期（{_avail}分K）同為多頭結構"
                         + (f"，{_missing_tf}分K樣本不足未判讀"
                            if _missing_tf else "（三週期齊全）"))
        elif states and len(downs) == len(states):
            alignment = (f"日盤可用週期（{_avail}分K）同為空頭結構"
                         + (f"，{_missing_tf}分K樣本不足未判讀"
                            if _missing_tf else "（三週期齊全）"))
        elif ups and downs:
            alignment = (f"日盤週期背離：{ups}分K多頭、{downs}分K空頭，"
                         "大小週期方向不一致")
        elif ups:
            alignment = f"日盤 {ups}分K多頭結構，其餘盤整/轉換中"
        elif downs:
            alignment = f"日盤 {downs}分K空頭結構，其餘盤整/轉換中"
        else:
            alignment = '日盤各週期盤整/轉換中，無明確結構方向'
        squeeze = [m for m, _, bb in states
                   if bb and bb.get('bandwidth_percentile') is not None
                   and bb['bandwidth_percentile'] <= 20]
        if squeeze:
            alignment += (f"；{squeeze}分K布林帶寬收縮至近段低檔"
                          "（波動壓縮，方向未定，不預測突破方向）")
        # Ladder evidence levels (2026-12-16 band/star upgrade):
        # 15/30/60m MA20, last swing turn (HH/LH/HL/LL), BOS level,
        # day+night. 30m is ladder-only (card stays 5/15/60).
        ladder_levels = []
        for session in ('day', 'night'):
            series, _c, _seg = _mtf_series(cache, t0_iso, session)
            sess_label = '日盤' if session == 'day' else '前一夜盤'
            for minutes in (15, 30, 60):
                bars = _mtf_resample(series, minutes)
                if len(bars) < 20:
                    continue
                ma20 = sum(b['c'] for b in bars[-20:]) / 20
                ladder_levels.append({
                    'label': f"{minutes}分MA20（{sess_label}）",
                    'kind': 'mtf_ma', 'price': round(ma20, 2),
                    'basis': f"台指期近月{minutes}分K MA20（{sess_label}）"})
                highs, lows = _mtf_swings(bars)
                if len(highs) >= 2:
                    turn = ('HH' if highs[-1]['price'] > highs[-2]['price']
                            else 'LH' if highs[-1]['price'] < highs[-2]['price']
                            else '等高')
                    ladder_levels.append({
                        'label': f"{minutes}分轉折{turn}（{sess_label}）",
                        'kind': 'mtf_swing', 'price': highs[-1]['price'],
                        'basis': f"{minutes}分K最近轉折高 {highs[-1]['date']} {highs[-1]['label']}"})
                if len(lows) >= 2:
                    turn = ('HL' if lows[-1]['price'] > lows[-2]['price']
                            else 'LL' if lows[-1]['price'] < lows[-2]['price']
                            else '等低')
                    ladder_levels.append({
                        'label': f"{minutes}分轉折{turn}（{sess_label}）",
                        'kind': 'mtf_swing', 'price': lows[-1]['price'],
                        'basis': f"{minutes}分K最近轉折低 {lows[-1]['date']} {lows[-1]['label']}"})
                structure = _mtf_structure(bars)
                if structure.get('bos') == 'up' and structure.get('swing_high'):
                    ladder_levels.append({
                        'label': f"{minutes}分結構突破位（{sess_label}）",
                        'kind': 'mtf_bos',
                        'price': structure['swing_high']['price'],
                        'basis': f"{minutes}分K收盤突破前波高"})
                elif structure.get('bos') == 'down' and structure.get('swing_low'):
                    ladder_levels.append({
                        'label': f"{minutes}分結構跌破位（{sess_label}）",
                        'kind': 'mtf_bos',
                        'price': structure['swing_low']['price'],
                        'basis': f"{minutes}分K收盤跌破前波低"})
        elapsed = round(time.time() - started, 3)
        result = {'status': 'ok', 'date': t0_iso, 'sessions': sessions,
                  'ladder_levels': ladder_levels,
                  'alignment': alignment, 'elapsed_s': elapsed,
                  'caveat': ('盤後證據：台指期近月5分K快取計算，'
                             '日盤與前一夜盤（T0前晚15:00→T0 05:00）分開、'
                             '換月分段；當晚夜盤逐筆檔於建置時尚未公布，'
                             '不以舊夜盤冒充當晚；不進Bias、'
                             '不改劇本，預測力前瞻驗證中')}
        print(f"[V9-17F] MTF structure {t0_iso} {alignment} "
              f"elapsed={elapsed}s")
        return result
    except Exception as e:
        print(f"[V9-17F] MTF structure unavailable: "
              f"{type(e).__name__}: {e}")
        return {'status': 'unavailable', 'date': t0_iso,
                'note': '多週期結構 unavailable（快取讀取失敗），不沿用舊判讀'}

def _mtf_archive_state(mtf):
    """Compact daily structure state for plan_history forward checks."""
    if not mtf or mtf.get('status') != 'ok':
        return None
    out = {'alignment': mtf.get('alignment'), 'sessions': {}}
    for session, data in (mtf.get('sessions') or {}).items():
        frames = {}
        for minutes, frame in (data.get('frames') or {}).items():
            if frame.get('status') != 'ok':
                frames[minutes] = {'status': 'unavailable',
                                   'bars': frame.get('bars')}
                continue
            bb = frame.get('bollinger') or {}
            frames[minutes] = {
                'state': frame['structure']['state'],
                'bos': frame['structure'].get('bos'),
                'bandwidth_percentile': bb.get('bandwidth_percentile'),
                'pct_b': bb.get('pct_b'),
                'last_close': frame.get('last_close')}
        out['sessions'][session] = {
            'contract_month': data.get('contract_month'),
            'segment_start': data.get('segment_start'),
            'frames': frames}
    return out

def _profile_vwap(profile):
    """(value, scope) for the single displayed VWAP.

    Full-day (day+night volume-weighted) when night ticks exist;
    honest day-only label when they do not. Old caches without
    vwap_full derive it from session VWAPs x session volumes.
    """
    if not profile:
        return None, None
    full = profile.get('vwap_full')
    if full is not None:
        return full, 'full'
    vd, vn = profile.get('vwap_day'), profile.get('vwap_night')
    vol_d = profile.get('day_volume') or 0
    vol_n = profile.get('night_volume') or 0
    if vd is not None and vn is not None and vol_d > 0 and vol_n > 0:
        return round((vd * vol_d + vn * vol_n) / (vol_d + vol_n), 1), 'full'
    if vd is not None:
        return vd, 'day'
    return None, None

def _volume_profile_candidates(profile, current_contract_month=None):
    """Ladder candidates from prev-day TX volume profile (evidence-only).

    Settlement-next-day: profile contract is the old month while the
    report already rolls to the new month — labelled 舊約 explicitly
    (user-accepted default), never silently mixed.
    """
    if not profile or profile.get('status') != 'ok':
        return []
    month = profile.get('contract_month')
    old = bool(month and current_contract_month
               and str(month) != str(current_contract_month))
    tag = f"（{month}舊約）" if old else ""
    basis = (f"{profile.get('date')} 台指期{month}逐筆"
             f"{'，結算後舊約判讀降權' if old else ''}")
    out = []
    def add(label, kind, price):
        if price is not None and math.isfinite(price) and price > 0:
            out.append((label, kind, round(price, 2), 7, 1, basis))
    add(f"前日最大量價位POC{tag}", 'poc', profile.get('poc'))
    add(f"前日價值區上緣{tag}", 'value_area_high', profile.get('vah'))
    add(f"前日價值區下緣{tag}", 'value_area_low', profile.get('val'))
    vwap_value, vwap_scope = _profile_vwap(profile)
    if vwap_scope == 'full':
        add(f"全日VWAP{tag}", 'vwap_full', vwap_value)
    elif vwap_scope == 'day':
        add(f"日盤VWAP{tag}", 'vwap_day', vwap_value)
    return out

def _confluence_stars(group_count, strength_points):
    stars = (1 if group_count <= 1 else 2 if group_count == 2
             else 3 if group_count <= 4 else 4 if group_count <= 6 else 5)
    if strength_points >= 3 and group_count <= 2:
        stars += 1
    return max(1, min(5, stars))

def build_level_ladder(parsed, tech=None, volume_profile=None, mtf_structure=None):
    """Single key-level ladder (audit integration Phase 1, design 6.1).

    All key levels merged into one ladder anchored at TX night close
    (fallback day close, then spot close, labelled). Coincident levels
    within 0.5% of the anchor merge into one entry keeping every source
    label/price and accumulating strength. Main ladder is the ±3% band
    (judged on pct rounded to 1 decimal, as before); levels outside go
    to far_levels, never silently dropped. Missing inputs degrade
    gracefully; nothing is fabricated.
    """
    spot=parsed.get('spot',{}) or {}; tx=parsed.get('tx',{}) or {}
    night=tx.get('night',{}) or {}; day=tx.get('day',{}) or {}
    options=parsed.get('options',{}) or {}
    anchor=_tp_num(night.get('c')); anchor_label="夜盤收"
    if anchor is None:
        anchor=_tp_num(day.get('c')); anchor_label="日盤收"
    if anchor is None:
        anchor=_tp_num(spot.get('close')); anchor_label="前日收"
    ladder={'anchor':anchor,
            'anchor_label':anchor_label if anchor is not None else None,
            'gap_pts':None,'gap_pct':None,'atr14':None,
            'levels':[],'far_levels':[],'bands':[]}
    # ATR14 from technical history when available (presentation only).
    tech=tech or {}
    closes=[c for c in (tech.get('closes') or []) if isinstance(c,(int,float))]
    highs=[h for h in (tech.get('highs') or []) if isinstance(h,(int,float))]
    lows=[l for l in (tech.get('lows') or []) if isinstance(l,(int,float))]
    n=min(len(closes),len(highs),len(lows))
    if n>=15:
        trs=[max(highs[i]-lows[i],abs(highs[i]-closes[i-1]),abs(lows[i]-closes[i-1]))
             for i in range(n-14,n)]
        ladder['atr14']=round(sum(trs)/14)
    if anchor is None:
        return ladder
    spot_close=_tp_num(spot.get('close'))
    if anchor_label=="夜盤收" and spot_close is not None:
        ladder['gap_pts']=round(anchor-spot_close)
        ladder['gap_pct']=round((anchor-spot_close)/spot_close*100,2)
    pivot=None
    if all(_tp_num(spot.get(k)) is not None for k in ('high','low','close')):
        pivot=round((spot['high']+spot['low']+spot['close'])/3,2)
    ma5=round(sum(closes[-5:])/5,2) if len(closes)>=5 else None
    ma20=round(sum(closes[-20:])/20,2) if len(closes)>=20 else None
    def wall(kind,label,price,dist_key):
        if price is None:
            return None
        points,basis=_wall_strength(options,dist_key,price)
        return (label,kind,price,0,points,basis)
    candidates=[
        wall('put_wall',"Put Wall",_tp_num(options.get('putWall')),'putOiDist'),
        wall('call_wall',"Call Wall",_tp_num(options.get('callWall')),'callOiDist'),
        wall('gamma_wall',"Gamma Wall",_tp_num(options.get('gammaWall')),('callOiDist','putOiDist')),
        ("Gamma Flip",'flip',_tp_num(options.get('flip')),0,2,"Gamma regime分界"),
        ("夜盤高",'night_high',_tp_num(night.get('h')),1,1,None),
        ("夜盤低",'night_low',_tp_num(night.get('l')),1,1,None),
        ("前日高",'prev_high',_tp_num(spot.get('high')),2,1,None),
        ("前日低",'prev_low',_tp_num(spot.get('low')),2,1,None),
        ("前日收",'prev_close',spot_close,2,1,None),
        ("日盤高",'day_high',_tp_num(day.get('h')),3,1,None),
        ("日盤低",'day_low',_tp_num(day.get('l')),3,1,None),
        ("Max Pain",'max_pain',_tp_num(options.get('maxPain')),4,1,None),
        ("P 樞紐",'pivot',pivot,5,1,None),
        ("5MA",'ma5',ma5,6,1,None),
        ("20MA",'ma20',ma20,6,1,None),
    ]
    # Technical / volume-price evidence levels (2026-12-16): merged by
    # the same 0.5% rule, evidence-only, never scenario triggers.
    candidates+=_technical_ladder_candidates(tech,anchor)
    # Prev-day TX volume profile/VWAP (Phase 1): evidence-only 量價.
    candidates+=_volume_profile_candidates(
        volume_profile,
        (parsed.get('futures') or {}).get('contract_month'))
    # Multi-timeframe evidence (15/30/60m MA20 / swing turns / BOS
    # from TX 5m cache; 2026-12-16): evidence-only, never triggers.
    for lvl in (mtf_structure or {}).get('ladder_levels') or []:
        price=_tp_num(lvl.get('price'))
        if price is not None and price>0:
            candidates.append((lvl.get('label'),lvl.get('kind'),price,7,1,
                               lvl.get('basis')))
    merge=anchor*0.005
    entries=[]
    for cand in sorted((c for c in candidates if c and c[2] is not None),
                       key=lambda c:c[3]):
        label,kind,price,prio,points,basis=cand
        target=None
        for entry in entries:
            if abs(price-entry['price'])<=merge and \
                    (target is None or abs(price-entry['price'])<abs(price-target['price'])):
                target=entry
        source={'label':label,'kind':kind,'price':price}
        if target is None:
            entries.append({'price':price,'sources':[source],
                            'base_points':points,'basis':basis})
        else:
            target['sources'].append(source)
            if points>target['base_points']:
                target['base_points']=points; target['basis']=basis
    for entry in sorted(entries,key=lambda e:-e['price']):
        dist=entry['price']-anchor
        points=min(3,entry['base_points']+len(entry['sources'])-1)
        notes=[]
        if entry['basis']:
            notes.append(entry['basis'])
        if len(entry['sources'])>1:
            notes.append(f"{len(entry['sources'])}來源重合")
        groups=sorted({_KEY_LEVEL_SOURCE_GROUPS.get(s['kind'],'其他')
                       for s in entry['sources']})
        # Confluence stars (2026-12-16): objective, measurable.
        # Thresholds on distinct independent evidence groups:
        # 1 group=1 star, 2=2, 3-4=3, 5-6=4, 7+=5; a lone strong
        # wall (<=2 groups, strength points 3) gets +1. Linear
        # addition saturated at 5 for most merged levels (checked on
        # 20261215), so thresholds keep discrimination. Archived
        # with key_levels so touch outcomes can validate stars.
        stars=_confluence_stars(len(groups),points)
        item={'label':"＋".join(s['label'] for s in entry['sources']),
              'price':entry['price'],'sources':entry['sources'],
              'stars':stars,'evidence_groups':groups,
              'evidence_count':len(groups),'strength_points':points,
              'dist_pts':round(dist),'dist_pct':round(dist/anchor*100,2),
              'side':'resistance' if dist>0 else ('support' if dist<0 else 'anchor'),
              'strength':{3:'強',2:'中',1:'弱'}[points],
              'strength_note':"；".join(notes) or None,
              'plan_trigger':any(s['kind'] in _PLAN_TRIGGER_KINDS
                                 for s in entry['sources'])}
        # ±3% band judged on pct rounded to 1 decimal (2026-12-11 night
        # low is -3.005% and belongs in the main ladder).
        if abs(round(dist/anchor*100,1))>3.0:
            item['plan_trigger']=False  # far levels are context, not targets
            ladder['far_levels'].append(item)
        else:
            ladder['levels'].append(item)
    ladder['bands']=_ladder_bands(ladder['levels'],anchor)
    return ladder

def _ladder_bands(levels,anchor):
    """Cluster same-side main levels into price bands (presentation).

    Third-party script comparison (user 2026-12-16): support/resistance
    read as zones, not points. Rule: same side only, adjacent levels
    chain when the price gap <= 0.6% of anchor, total band width
    capped at 1.0% of anchor (no chaining across the whole ladder).
    Underlying levels/measurement unchanged; band stars recompute
    from the union of evidence groups + strongest member strength.
    Anchor-side levels stay single. Sorted high -> low.
    """
    if not anchor:
        return []
    bands=[]
    for side in ('resistance','support','anchor'):
        side_levels=sorted((l for l in levels if l['side']==side),
                           key=lambda l:l['price'])
        clusters=[]
        for lvl in side_levels:
            if clusters and side!='anchor' and \
                    lvl['price']-clusters[-1][-1]['price']<=anchor*0.006 and \
                    lvl['price']-clusters[-1][0]['price']<=anchor*0.010:
                clusters[-1].append(lvl)
            else:
                clusters.append([lvl])
        for members in clusters:
            groups=sorted({g for m in members
                           for g in (m.get('evidence_groups') or [])})
            max_points=max((m.get('strength_points') or 1) for m in members)
            bands.append({
                'side':side,
                'low':min(m['price'] for m in members),
                'high':max(m['price'] for m in members),
                'is_band':len(members)>1,
                'stars':_confluence_stars(len(groups),max_points),
                'evidence_groups':groups,
                'evidence_count':len(groups),
                'plan_trigger':any(m.get('plan_trigger') for m in members),
                'level_prices':[m['price'] for m in members],
                'labels':[m['label'] for m in members],
                'sources':[src for m in members
                           for src in (m.get('sources') or [])],
            })
    return sorted(bands,key=lambda b:-b['high'])

def _night_scenario_consideration(parsed, night, day, anchor, R, S, direction, label):
    """夜盤劇本 as an explicit plan consideration factor.

    Classification mirrors the futures-page night scenario (night candle
    direction x foreign futures night flow). Relation to the Bias-bucket
    plan direction: agree / conflict / diverge / neutral / unavailable.
    Missing inputs are stated, never fabricated.
    """
    def num(v):
        try:
            x=float(v)
        except (TypeError,ValueError):
            return None
        return x if math.isfinite(x) else None
    no,nc=num(night.get('o')),num(night.get('c'))
    nh,nl=num(night.get('h')),num(night.get('l'))
    flow=num((parsed.get('futures') or {}).get('foreign_night'))
    candle=(nc-no) if no is not None and nc is not None else None
    price_dir=None if candle is None else (1 if candle>0 else -1 if candle<0 else 0)
    flow_dir=None if flow is None else (1 if flow>0 else -1 if flow<0 else 0)
    if price_dir is None or flow_dir is None:
        classification='資料不足／等待確認'; relation='unavailable'
    elif price_dir==0 or flow_dir==0:
        classification='中性／訊號未一致'; relation='neutral'
    elif price_dir==flow_dir and price_dir>0:
        classification='偏多條件對齊'
        relation='agree' if direction=='long' else 'conflict' if direction in ('strong_short','weak_short') else 'neutral'
    elif price_dir==flow_dir and price_dir<0:
        classification='偏空條件對齊'
        relation='agree' if direction in ('strong_short','weak_short') else 'conflict' if direction=='long' else 'neutral'
    else:
        classification='價格與籌碼背離'; relation='diverge'
    range_pct=None
    if nh is not None and nl is not None and nh>nl and anchor is not None:
        range_pct=round((anchor-nl)/(nh-nl)*100,1)
    def lvl_text(level,side):
        if not level:
            return f"{side}無階梯觀察位"
        return f"{side} {level['label']} {_tp_fmt(level['price'])}（{level['dist_pts']:+,.0f}點）"
    if relation=='unavailable':
        # No 「夜盤劇本考量：」 prefix here: the template renders that label
        # as a badge; duplicating it in text showed the label twice.
        text='夜盤價格或外資夜盤買賣資料 unavailable，看不出夜盤方向；計畫不因此調整，不推估。'
        effect='無調整（資料不足）'
    else:
        candle_text=(f"夜盤{'收漲' if candle>0 else '收跌' if candle<0 else '收平'}"
                     f" {candle:+,.0f}點" if candle is not None else "夜盤開收 unavailable")
        flow_text=(f"外資夜盤{'偏多買進' if flow>0 else '偏空賣出' if flow<0 else '買賣平衡'}"
                   f" {flow:+,.0f}口" if flow is not None else "外資夜盤流量 unavailable")
        range_text=(f"夜盤收盤在夜盤高低區間的 {range_pct:.0f}% 位置"
                    "（0%是最低、100%是最高）" if range_pct is not None
                    else "夜盤區間位置 unavailable")
        rel_text={'agree':f"夜盤和計畫方向「{label}」同向，互相支持，可以比較放心照主情境等位置",
                  'conflict':f"夜盤和計畫方向「{label}」反向（背離），信心降級：主情境要等價格確認才執行，否則先等待",
                  'diverge':'夜盤價格和外資買賣方向相反，證據互相矛盾，先等兩邊同向再說',
                  'neutral':f"夜盤和計畫方向「{label}」沒有明顯同向或反向，不加分也不扣分"}[relation]
        text=(f"{classification}（{candle_text}、{flow_text}）；"
              f"{range_text}；{lvl_text(R,'上方最近壓力')}、{lvl_text(S,'下方最近支撐')}；{rel_text}。")
        effect={'agree':'信心強化','conflict':'信心降級＋等待確認',
                'diverge':'等待同向','neutral':'無調整（中性）'}[relation]
    return {'classification':classification,'relation':relation,'effect':effect,
            'night_candle_pts':candle,'foreign_night':flow,
            'range_position_pct':range_pct,
            'nearest_resistance':R['label'] if R else None,
            'nearest_support':S['label'] if S else None,
            'text':text}

# ===== Phase 3: multi-day institutional / OI series + settlement =====
# Historical DATA_REPORTs already in the repo are the source; no new fetch.
# Honesty rules: missing days/fields stay gaps (never interpolated/carried),
# suspect-duplicate and confirmed non-trading-day reports are excluded with
# the same discipline as seeding, streaks break across report gaps, and
# implausible historical values (old-report basis blowups, partial-scope
# SBL) are excluded and counted rather than presented as trend.

def _series_num(value):
    try:
        v=float(value)
    except (TypeError,ValueError):
        return None
    return v if math.isfinite(v) else None

def _series_row(parsed):
    inst=parsed.get('inst',{}) or {}; fut=parsed.get('futures',{}) or {}
    margin=parsed.get('margin',{}) or {}; options=parsed.get('options',{}) or {}
    day=(parsed.get('tx',{}) or {}).get('day',{}) or {}
    basis=_series_num(day.get('basis')); prem=_series_num(day.get('prem'))
    basis_excluded=False
    if basis is not None and prem is not None and abs(prem)>3:
        # Old reports contain basis blowups (e.g. +9.54% on 2026-11-23)
        # that cannot be a real TX basis; exclude, never chart as trend.
        basis=None; basis_excluded=True
    sbl_balance=_series_num(margin.get('borrowed_sell'))
    sbl_change=_series_num(margin.get('borrowed_sell_diff'))
    sbl_excluded=False
    if margin.get('borrowed_sell_diff_scope')!="上市+上櫃":
        # Partial-scope SBL (OTC-only early reports) is a different series;
        # mixing scopes fabricates a 500x jump. Keep only full scope.
        if sbl_balance is not None or sbl_change is not None:
            sbl_excluded=True
        sbl_balance=None; sbl_change=None
    return {
        'foreign_spot':_series_num(inst.get('foreign')),
        'trust_spot':_series_num(inst.get('trust')),
        'dealer_spot':_series_num(inst.get('dealer')),
        'inst_all':_series_num(inst.get('all')),
        'foreign_fut_oi':_series_num(fut.get('foreign_oi')),
        'top10_oi':_series_num(fut.get('top10')),
        'margin_finance':_series_num(margin.get('finance')),
        'margin_finance_diff':_series_num(margin.get('finance_diff')),
        'margin_short':_series_num(margin.get('short')),
        'margin_ratio':_series_num(margin.get('ratio')),
        'sbl_sold_balance':sbl_balance,
        'sbl_sold_change':sbl_change,
        'pcr':_series_num(options.get('pcr')),
        'basis':basis,'basis_pct':prem if basis is not None else None,
        '_basis_excluded':basis_excluded,'_sbl_excluded':sbl_excluded,
    }

_SERIES_FIELDS=(
    ('foreign_spot','外資現貨','億元'),('trust_spot','投信','億元'),
    ('dealer_spot','自營商','億元'),('inst_all','三大法人合計','億元'),
    ('foreign_fut_oi','外資期貨淨OI','口'),('top10_oi','前十大淨OI','口'),
    ('margin_finance','融資餘額','億元'),('margin_finance_diff','融資增減','億元'),
    ('margin_short','融券餘額','張'),('margin_ratio','融資維持率','%'),
    ('sbl_sold_balance','借券賣出餘額','張'),('sbl_sold_change','借券賣出增減','張'),
    ('pcr','PCR','倍'),('basis','日盤基差','點'),
)

def _series_streak(rows, field):
    """(sign, length) of same-sign run ending at latest row.

    Breaks on missing/zero values and on report gaps (non-adjacent
    sessions per _session_gap; unknown calendar also breaks, honest).
    """
    if not rows:
        return None,0
    latest=rows[-1].get(field)
    if latest is None or latest==0:
        return None,0
    sign=1 if latest>0 else -1; length=0
    for i in range(len(rows)-1,-1,-1):
        value=rows[i].get(field)
        if value is None or value==0 or (value>0)!=(sign>0):
            break
        if i<len(rows)-1 and _session_gap(rows[i]['date'],rows[i+1]['date'])!=1:
            break
        length+=1
    return sign,length

def _series_cum(rows, field, n):
    """Sum of last n rows; (total, present_count, span_dates) honest gaps."""
    window=rows[-n:]
    values=[r.get(field) for r in window if r.get(field) is not None]
    if not values:
        return None,0,None
    return round(sum(values),1),len(values),(window[0]['date'],window[-1]['date'])

def build_institutional_series(as_of_iso, report_dir="data_reports", window=20,
                               parse_fn=None, current_parsed=None):
    """Multi-day series from committed DATA_REPORTs up to as_of (inclusive)."""
    parse_fn=parse_fn or parse_data_report
    cutoff=_t0_iso_date(as_of_iso)
    result={'window':window,'as_of':cutoff,'rows':[],'facts':[],
            'excluded':{'non_trading_day':[],'suspect_duplicate':[],
                        'implausible_basis':0,'partial_scope_sbl':0},
            'calendar_unknown':False,'note':None}
    if not cutoff:
        result['note']='as_of 日期無效，連續序列 unavailable'
        return result
    paths=[]
    for path in sorted(pathlib.Path(report_dir).glob("DATA_REPORT_*.md")):
        match=re.search(r"DATA_REPORT_(\d{8})\.md$",path.name)
        if not match:
            continue
        report_date=_t0_iso_date(match.group(1))
        if report_date and report_date<=cutoff:
            paths.append((report_date,path))
    kept=[]; previous_kept=None
    for report_date,path in paths:
        status=_is_trading_day_iso(report_date)
        if status is False:
            result['excluded']['non_trading_day'].append(report_date)
            continue
        if status is None:
            result['calendar_unknown']=True
        if current_parsed is not None and report_date==cutoff:
            parsed=current_parsed
        else:
            try:
                parsed=parse_fn(path)
            except Exception:
                continue  # unparseable historical report = honest gap
        spot=parsed.get('spot') or {}
        if previous_kept is not None:
            suspect,_evidence=_suspect_duplicate_spot(spot,previous_kept[1])
            if suspect:
                result['excluded']['suspect_duplicate'].append(report_date)
                continue
        kept.append((report_date,parsed))
        previous_kept=(report_date,spot)
    kept=kept[-max(1,int(window)):]
    rows=[]
    for report_date,parsed in kept:
        row={'date':report_date}
        row.update(_series_row(parsed))
        if row.pop('_basis_excluded'):
            result['excluded']['implausible_basis']+=1
        if row.pop('_sbl_excluded'):
            result['excluded']['partial_scope_sbl']+=1
        rows.append(row)
    # OI day change only across adjacent sessions; gaps stay None.
    for i,row in enumerate(rows):
        change=None
        if i>0 and row.get('foreign_fut_oi') is not None \
                and rows[i-1].get('foreign_fut_oi') is not None \
                and _session_gap(rows[i-1]['date'],row['date'])==1:
            change=row['foreign_fut_oi']-rows[i-1]['foreign_fut_oi']
        row['foreign_fut_oi_change']=change
    result['rows']=rows
    if len(rows)<2:
        result['note']='歷史報告不足，僅單日快照，連續序列 unavailable'
        return result
    # Derived facts, generated from the numbers only.
    facts=[]
    for field,label,unit in _SERIES_FIELDS[:4]:
        sign,length=_series_streak(rows,field)
        cum5,present5,_span=_series_cum(rows,field,5)
        cum10,present10,_span10=_series_cum(rows,field,10)
        if sign is not None and length>=2:
            facts.append(f"{label}連續{length}日{'買超' if sign>0 else '賣超'}")
        if cum5 is not None and present5>=3:
            facts.append(f"{label}近{present5}日累計{cum5:+,.1f}億元")
        if field=='foreign_spot' and cum10 is not None and present10>=5:
            facts.append(f"外資現貨近{present10}日累計{cum10:+,.1f}億元")
    oi_rows=[r for r in rows if r.get('foreign_fut_oi') is not None]
    if oi_rows:
        latest=oi_rows[-1]['foreign_fut_oi']
        change=rows[-1].get('foreign_fut_oi_change')
        text=f"外資期貨淨OI {latest:+,.0f}口"
        if change is not None:
            text+=f"，單日變化{change:+,.0f}口（{'空單回補' if latest<0 and change>0 else '空單增加' if latest<0 and change<0 else '多單增加' if change>0 else '多單減少' if change<0 else '持平'}）"
        facts.append(text)
        sign,length=_series_streak(rows,'foreign_fut_oi_change')
        if sign is not None and length>=2:
            facts.append(f"外資期貨OI連續{length}日{'增加' if sign>0 else '減少'}")
    pcr_values=[r['pcr'] for r in rows[-5:] if r.get('pcr') is not None]
    if rows[-1].get('pcr') is not None and len(pcr_values)>=3:
        facts.append(f"PCR {rows[-1]['pcr']:.2f}，近{len(pcr_values)}日均值{sum(pcr_values)/len(pcr_values):.2f}")
    basis_values=[r['basis'] for r in rows[-5:] if r.get('basis') is not None]
    if rows[-1].get('basis') is not None and len(basis_values)>=3:
        facts.append(f"日盤基差{rows[-1]['basis']:+,.0f}點，近{len(basis_values)}日均值{sum(basis_values)/len(basis_values):+,.0f}點")
    if rows[-1].get('margin_ratio') is not None:
        facts.append(f"融資維持率{rows[-1]['margin_ratio']:.1f}%")
    # Report-gap honesty: missing sessions inside the window.
    gaps=[]
    for i in range(1,len(rows)):
        gap=_session_gap(rows[i-1]['date'],rows[i]['date'])
        if gap is not None and gap>1:
            gaps.append(f"{rows[i-1]['date']}→{rows[i]['date']}缺{gap-1}個交易日報告")
    if gaps:
        facts.append("報告缺口："+"；".join(gaps)+"（累計與連續天數僅計已取得報告）")
    result['facts']=facts
    return result

def _third_wednesday(year, month):
    first=datetime(year,month,1).date()
    offset=(2-first.weekday())%7  # Wednesday == 2
    return first+timedelta(days=offset+14)

def build_settlement_info(parsed, as_of_iso, anchor=None):
    """TX monthly settlement countdown from the report's contract month.

    Settlement = third Wednesday of the contract month, shifted forward
    to the next trading day when it falls on a TWSE closure. Calendar
    unknown -> unadjusted date flagged, trading-day count unavailable.
    Missing contract month -> unavailable, never guessed. The weekly
    options expiry code (e.g. 202612F2) is shown as-is, not decoded.

    Distance semantics: the dashboard is the pre-market plan for the
    session AFTER as_of (T0), so the label is expressed relative to
    that upcoming session. `trading_days` counts sessions after T0 up
    to and including settlement (1 = settlement is the upcoming
    session, status 'next_session', labelled 今日月結算）;
    `sessions_from_next_session` = trading_days - 1. Status 'today'
    means settlement == T0 itself; 'past' settlement before T0.
    """
    fut=parsed.get('futures',{}) or {}; options=parsed.get('options',{}) or {}
    info={'contract_month':fut.get('contract_month'),
          'options_expiry_code':options.get('expiry_code'),
          'gamma_expiry_date':options.get('gamma_expiry_date'),
          'settlement_date':None,'adjusted':False,'calendar_unknown':False,
          'calendar_days':None,'trading_days':None,'status':'unavailable',
          'next_session_date':None,'sessions_from_next_session':None,
          'max_pain':_series_num(options.get('maxPain')),
          'max_pain_dist_pts':None,'max_pain_dist_pct':None,'text':None}
    if anchor is not None and info['max_pain'] is not None:
        info['max_pain_dist_pts']=round(info['max_pain']-anchor)
        info['max_pain_dist_pct']=round((info['max_pain']-anchor)/anchor*100,2)
    month=str(fut.get('contract_month') or '')
    as_of=_t0_iso_date(as_of_iso)
    if not re.fullmatch(r"\d{6}",month) or not as_of:
        info['text']='結算日 unavailable（報告未提供近月契約月份，不推估）'
        return info
    settle=_third_wednesday(int(month[:4]),int(month[4:6]))
    cursor=settle
    for _ in range(15):
        status=_is_trading_day_iso(cursor.isoformat())
        if status is None:
            info['calendar_unknown']=True
            break
        if status:
            break
        cursor+=timedelta(days=1)
    info['adjusted']=cursor!=settle and not info['calendar_unknown']
    settle=cursor
    info['settlement_date']=settle.isoformat()
    as_of_date=datetime.strptime(as_of,'%Y-%m-%d').date()
    info['calendar_days']=(settle-as_of_date).days
    if not info['calendar_unknown']:
        info['next_session_date']=_next_trading_day_iso(as_of)
    if info['calendar_days']<0:
        info['status']='past'
    elif info['calendar_days']==0:
        info['status']='today'
        info['trading_days']=0
    else:
        gap=_session_gap(as_of,settle.isoformat())
        info['trading_days']=gap  # sessions after as_of up to settlement
        if gap is not None:
            info['sessions_from_next_session']=gap-1
        # Settlement on the upcoming (plan) session is settlement day
        # from the reader's pre-market viewpoint, not "1 day away".
        info['status']='next_session' if gap==1 else 'upcoming'
    if info['status']=='next_session':
        parts=[f"台指期{month}今日（{info['settlement_date']}）月結算"]
    else:
        parts=[f"台指期{month}月結算日 {info['settlement_date']}"]
    if info['adjusted']:
        parts.append("（第三週三遇休市順延）")
    if info['calendar_unknown']:
        parts.append("（交易日曆 unavailable，未做休市調整確認）")
    if info['status']=='today':
        parts.append("即T0當日結算")
    elif info['status']=='upcoming':
        if info['trading_days'] is not None:
            nxt=(f"，下一個交易日 {info['next_session_date']}"
                 if info['next_session_date'] else "")
            parts.append(f"距結算{info['trading_days']}個交易日（自T0起算{nxt}）")
        else:
            parts.append(f"距今{info['calendar_days']}個日曆日（交易日數 unavailable）")
    elif info['status']=='past':
        parts.append("已過（近月契約月份可能已換月，留意）")
    if info['max_pain'] is not None and info['max_pain_dist_pts'] is not None:
        parts.append(f"Max Pain {info['max_pain']:,.0f}（距錨點{info['max_pain_dist_pts']:+,.0f}點）")
    if info['options_expiry_code']:
        parts.append(f"選擇權主到期 {info['options_expiry_code']}")
    info['text']="；".join(parts)
    return info

def _opening_zones(plan):
    """開盤情境速查表: opening-price zones derived deterministically
    from the existing trade plan (anchor, nearest resistance/support,
    scenario entry/stop/target). No new direction logic: each row only
    restates which already-defined scenario applies if the day session
    opens in that price zone, so the plan can be scanned in seconds
    before the open. Missing levels omit/merge rows honestly.
    Rows are ordered high price -> low price and partition the price
    axis at the plan's own breakpoints.
    """
    anchor = _tp_num(plan.get('anchor'))
    if anchor is None:
        return []
    direction = plan.get('direction')
    levels = plan.get('levels') or []
    res = [l for l in levels if l.get('side') == 'resistance']
    sup = [l for l in levels if l.get('side') == 'support']
    R = _tp_num(res[-1]['price']) if res else None
    S = _tp_num(sup[0]['price']) if sup else None
    scen = {s.get('type'): s for s in plan.get('scenarios') or []}
    main = scen.get('main') or {}
    trend = scen.get('trend')
    rows = []

    def rng(low, high):
        if low is not None and high is not None:
            return f"{_tp_fmt(low)} 以上、{_tp_fmt(high)} 以下"
        if low is not None:
            return f"{_tp_fmt(low)} 以上"
        if high is not None:
            return f"{_tp_fmt(high)} 以下"
        return "不限價位"

    def add(zone, low, high, action, scenario, tone):
        rows.append({'zone': zone, 'range_text': rng(low, high),
                     'low': low, 'high': high, 'action': action,
                     'scenario': scenario, 'tone': tone})

    if direction in ('strong_short', 'weak_short'):
        stop = _tp_num(main.get('stop'))
        if stop is not None and R is not None and stop > R:
            add('開盤即越主停損區', stop, None,
                f"{plan.get('direction_label')}失效，觀望不追空（失效情境）",
                'invalidation', 'warn')
            add('開在壓力上方', R, stop,
                "主情境前提動搖，先觀望；跌回壓力下方再評估做空，不追空",
                'invalidation', 'warn')
        elif R is not None:
            add('開在壓力上方', R, None,
                f"站穩壓力上方則{plan.get('direction_label')}失效，觀望不追空（失效情境）",
                'invalidation', 'warn')
        if R is not None and R > anchor:
            trend_note = ("順勢情境不執行；" if trend else "")
            rr_note = "（主情境風報比不划算，等更好的位置）" if main.get('rr_flag') else ""
            add('開在錨點上方、壓力下方', anchor, R,
                f"{trend_note}等反彈至壓力 {_tp_fmt(R)} 附近不過再評估主情境做空{rr_note}",
                'main', 'short')
        if S is not None and S < anchor:
            if trend:
                rr_note = (f"參考風報比 {trend['rr']:.2f} 不划算，不划算不做；"
                           if trend.get('rr_flag') else "")
                add('開在錨點下方、支撐上方', S, anchor,
                    f"順勢情境條件成立，以實際開盤價重算風險報酬；{rr_note}"
                    "與主情境擇一，不同時加碼",
                    'trend', 'short')
            else:
                add('開在錨點下方、支撐上方', S, anchor,
                    "方向同向但未到進場位，等反彈主情境或跌破支撐再評估，不追空",
                    'main', 'short')
            bd = scen.get('breakdown') or {}
            if _tp_num(bd.get('target')) is not None:
                add('跳空跌破支撐', None, S,
                    "不追空在地板；跌破情境須站不回支撐才評估，目標見跌破情境",
                    'breakdown', 'warn')
            else:
                add('跳空跌破支撐（主目標）', None, S,
                    "已越過主情境目標，不追空；跌破情境缺目標價位，不硬做",
                    'breakdown', 'warn')
    elif direction == 'long':
        stop = _tp_num(main.get('stop'))
        if S is not None and S < anchor:
            add('開在錨點下方、支撐上方', S, anchor,
                ("順勢情境不執行；" if trend else "")
                + f"等回檔至支撐 {_tp_fmt(S)} 附近有撐再評估主情境做多"
                + ("（主情境風報比不划算，等更好的位置）" if main.get('rr_flag') else ""),
                'main', 'long')
        if R is not None and R > anchor:
            if trend:
                rr_note = (f"參考風報比 {trend['rr']:.2f} 不划算，不划算不做；"
                           if trend.get('rr_flag') else "")
                add('開在錨點上方、壓力下方', anchor, R,
                    f"順勢情境條件成立，以實際開盤價重算風險報酬；{rr_note}"
                    "與主情境擇一，不同時加碼",
                    'trend', 'long')
            else:
                add('開在錨點上方、壓力下方', anchor, R,
                    "方向同向但未到進場位，等回檔主情境或突破壓力再評估，不追高",
                    'main', 'long')
            bo = scen.get('breakout') or {}
            if _tp_num(bo.get('target')) is not None:
                add('跳空突破壓力', R, None,
                    "不追高；突破情境須站穩壓力才評估，目標見突破情境",
                    'breakout', 'warn')
            else:
                add('跳空突破壓力（主目標）', R, None,
                    "已越過主情境目標，不追高；突破情境缺目標價位，不硬做",
                    'breakout', 'warn')
        if stop is not None and S is not None and stop < S:
            add('開在支撐下方', stop, S,
                "主情境前提動搖，先觀望；站回支撐上方再評估做多，不接刀",
                'invalidation', 'warn')
            add('開盤即跌破主停損區', None, stop,
                "偏多失效，觀望不接刀（失效情境）",
                'invalidation', 'warn')
        elif S is not None:
            add('開在支撐下方', None, S,
                "跌破支撐且站不回則偏多失效，觀望不接刀（失效情境）",
                'invalidation', 'warn')
        rows.sort(key=lambda r: (r['low'] is None, -(r['low'] or 0)))
    else:  # neutral wait
        if R is not None:
            add('開在壓力上方', R, None,
                "突破情境：站穩壓力才偏多評估，不預設方向追價",
                'breakout', 'long')
        if R is not None and S is not None:
            add('開在區間內（錨點上方）', anchor, R,
                "中性等待，區間內不進場，等突破或跌破確認方向",
                'wait', 'neutral')
            add('開在區間內（錨點下方）', S, anchor,
                "中性等待，區間內不進場，等突破或跌破確認方向",
                'wait', 'neutral')
        elif R is not None:
            add('開在壓力下方', None, R,
                "中性等待，不進場，等價格接近可辨識支撐／壓力",
                'wait', 'neutral')
        elif S is not None:
            add('開在支撐上方', S, None,
                "中性等待，不進場，等價格接近可辨識支撐／壓力",
                'wait', 'neutral')
        if S is not None:
            add('開在支撐下方', None, S,
                "跌破情境：站不回支撐才偏空評估，不預設方向追價",
                'breakdown', 'short')
    return rows


def build_trade_plan(parsed, analyzer, ladder=None, series=None, settlement=None):
    """Rule-based pre-market trade plan from existing parsed fields only.

    Key levels come from the single level_ladder (Phase 1); scenario
    triggers use ladder entries flagged plan_trigger. Every sentence is
    generated from the day's numbers; missing inputs degrade gracefully
    (fewer levels/scenarios, never fabricated values).
    """
    bias=analyzer.bias_score
    direction=label=confidence=None
    for cap,code,lab,conf in _TRADE_PLAN_BUCKETS:
        if cap is None or bias<cap:
            direction,label,confidence=code,lab,conf
            break
    spot=parsed.get('spot',{}) or {}; tx=parsed.get('tx',{}) or {}
    night=tx.get('night',{}) or {}; day=tx.get('day',{}) or {}
    if ladder is None:
        ladder=build_level_ladder(parsed)
    anchor=ladder.get('anchor'); anchor_label=ladder.get('anchor_label')
    details=[d for d in (analyzer.factor_details or []) if d.get('status')=='active' and d.get('contribution') is not None]
    basis_text=""
    if details:
        top_pos=max(details,key=lambda d:d['contribution'])
        top_neg=min(details,key=lambda d:d['contribution'])
        parts=[]
        if top_neg['contribution']<0:
            parts.append(f"最大負貢獻 {top_neg['name']} {top_neg['contribution']:+.2f}")
        if top_pos['contribution']>0:
            parts.append(f"最大正貢獻 {top_pos['name']} {top_pos['contribution']:+.2f}")
        basis_text=("分數怎麼來的："+"；".join(parts)+"（負貢獻是把分數往下拉、偏空的力量；正貢獻是往上推、偏多的力量）") if parts else ""
    plan={'direction':direction,'direction_label':label,'bias':bias,
          'confidence_text':("歷史校準信心："+confidence) if confidence else confidence,'basis_text':basis_text,
          'direction_plain':_TRADE_PLAN_DIRECTION_PLAIN.get(direction),
          'anchor':anchor,'anchor_label':anchor_label if anchor is not None else None,
          'gap_pts':ladder.get('gap_pts'),'gap_pct':ladder.get('gap_pct'),
          'atr14':ladder.get('atr14'),
          'levels':[],'far_levels':ladder.get('far_levels') or [],
          'scenarios':[],'risks':[],'opening_zones':[]}
    if anchor is None:
        plan['scenarios'].append({'type':'wait','title':'等待','direction':'等待',
            'trigger':'錨點價位缺值（夜盤／日盤／現貨收盤皆 unavailable），不設定操作計畫',
            'entry':None,'stop':None,'target':None,'rr':None,'rr_flag':None,
            'risk_pts':None,'reward_pts':None,'breakeven_win_rate':None,
            'plain_text':'白話：連參考價都沒有，今天不設定計畫，先不進場。'})
        return plan
    # Plan levels are the ladder's structural (plan_trigger) entries;
    # reference entries (pivot/Max Pain/MA/day) stay in level_ladder as
    # evidence and merge into these entries' source labels/strength.
    levels=[dict(l) for l in (ladder.get('levels') or []) if l.get('plan_trigger')]
    plan['levels']=levels
    res=[l for l in levels if l['side']=='resistance']  # nearest last? sorted desc
    sup=[l for l in levels if l['side']=='support']
    R=res[-1] if res else None; R2=res[-2] if len(res)>1 else None
    S=sup[0] if sup else None; S2=sup[1] if len(sup)>1 else None
    def scenario(stype,title,dir_text,trigger,entry,stop,target):
        rr=None; flag=None; risk_pts=reward_pts=breakeven=None
        if entry is not None and stop is not None and target is not None:
            risk=abs(stop-entry); reward=abs(target-entry)
            risk_pts=round(risk); reward_pts=round(reward)
            if risk>0:
                rr=round(reward/risk,2)
                # Breakeven win rate: p*reward=(1-p)*risk -> p=risk/(risk+reward)
                breakeven=round(risk/(risk+reward)*100) if reward>0 else 100
                if rr<1:
                    flag="風報比 <1，不划算"
        if rr is not None:
            plain=(f"白話：在 {_tp_fmt(entry)} {dir_text}，錯了在 {_tp_fmt(stop)} 停損"
                   f"（風險 {risk_pts:,} 點），對了到 {_tp_fmt(target)}"
                   f"（報酬 {reward_pts:,} 點）。冒 {risk_pts:,} 點賺 {reward_pts:,} 點，"
                   f"風報比 {rr:.2f}，這個位置勝率要約 {breakeven}% 以上才不虧"
                   +("，不划算，等更好的位置。" if rr<1 else "。"))
        elif entry is not None:
            missing="、".join(name for name,val in
                              (("停損",stop),("目標",target)) if val is None)
            plain=f"白話：缺{missing}價位，算不出風險和報酬，不硬做。"
        elif stype=='invalidation':
            plain="白話：價格走到這裡，代表原來的方向判斷錯了，先觀望、不要硬凹。"
        else:
            plain="白話：先不進場，等價格到上面說的位置、方向確認了再評估。"
        return {'type':stype,'title':title,'direction':dir_text,'trigger':trigger,
                'entry':entry,'stop':stop,'target':target,'rr':rr,'rr_flag':flag,
                'risk_pts':risk_pts,'reward_pts':reward_pts,
                'breakeven_win_rate':breakeven,'plain_text':plain}
    def px(level):
        return level['price'] if level else None
    def trend_scenario(short):
        """順勢情境 (user 2026-12-16): additional scenario, existing
        main/breakdown/breakout rules unchanged. Replay variant B
        (strong-short-trend-entry-replay-20261216): enter at the day
        open only if the open has not reclaimed the anchor (short:
        open <= anchor; long: open >= anchor), stop at nearest
        resistance/support, target the breakdown/breakout target
        (fallback nearest support/resistance). Shown only on
        strong_short (Bias <30) and long (Bias >=50, the replay's
        symmetric side; existing buckets have no 強多) days.
        Entry price is condition-based, so `entry` carries the anchor
        as the reference entry for pre-market arithmetic only;
        settlement re-prices entry at the actual open.
        """
        stop_lvl=R if short else S
        first_lvl=S if short else R
        target_lvl=(S2 or S) if short else (R2 or R)
        dir_text='做空' if short else '做多'
        anchor_name=f"錨點 {_tp_fmt(anchor)}（{anchor_label or '參考價'}）"
        if short:
            trigger=(f"開盤站不上{anchor_name}就順勢做空（不等反彈）；"
                     "開盤站上錨點不執行這個劇本")
        else:
            trigger=(f"開盤站上{anchor_name}就順勢做多（不等回檔）；"
                     "開盤跌破錨點不執行這個劇本")
        scen=scenario('trend','順勢情境',dir_text,trigger,
                      anchor,px(stop_lvl),px(target_lvl))
        scen['condition']='open_lte_anchor' if short else 'open_gte_anchor'
        scen['entry_is_reference']=True
        wait_word='反彈' if short else '回檔'
        parts=[f"白話：開盤{'站不上' if short else '站上'}{anchor_name}"
               f"就順勢{dir_text}，不等{wait_word}；"
               f"開盤{'站上' if short else '跌破'}錨點就不執行。"]
        if scen['rr'] is not None:
            parts.append(
                f"以錨點當參考進場估算：錯了在 {stop_lvl['label']} "
                f"{_tp_fmt(stop_lvl['price'])} 停損（風險 {scen['risk_pts']:,} 點），"
                f"對了到 {target_lvl['label']} {_tp_fmt(target_lvl['price'])}"
                f"（報酬 {scen['reward_pts']:,} 點）。冒 {scen['risk_pts']:,} 點"
                f"賺 {scen['reward_pts']:,} 點，風報比 {scen['rr']:.2f}，"
                f"這個位置勝率要約 {scen['breakeven_win_rate']}% 以上才不虧"
                +("，不划算。" if scen['rr']<1 else "。"))
            if first_lvl is not None and target_lvl is not first_lvl:
                parts.append(f"路上先看最近{'支撐' if short else '壓力'} "
                             f"{first_lvl['label']} {_tp_fmt(first_lvl['price'])}。")
        else:
            missing="、".join(name for name,val in
                              (("停損",scen['stop']),("目標",scen['target']))
                              if val is None)
            parts.append(f"缺{missing}價位（錨點 ±3% 內無對應階梯位），"
                         "算不出風險和報酬，不硬做。")
        if short:
            parts.append("實際進場是開盤價：開盤跌得離錨點越遠，風險越大、"
                         "報酬越小，開盤後要重算；開盤若已跌破目標，"
                         "不要追空在地板。")
        else:
            parts.append("實際進場是開盤價：開盤漲得離錨點越遠，風險越大、"
                         "報酬越小，開盤後要重算；開盤若已突破目標，"
                         "不要追高。")
        parts.append(f"主情境等{wait_word}、順勢情境不等{wait_word}，"
                     "兩者擇一，不要同時加碼。歷史樣本少，順勢進場"
                     "方向上較好但未證實，先當備案劇本。")
        scen['plain_text']="".join(parts)
        return scen
    # Parallel measured variants (user 2026-12-19: 新增劇本多點彈性,
    # main unchanged). Band-stop: main stop may sit inside a key band;
    # variant moves stop outside the band far edge + buffer
    # max(10pts, 0.1% of anchor). Breakout/breakdown extension: when
    # the second trigger level (R2/S2) is missing, target = nearest
    # evidence level beyond R/S (labelled source). Both archive/settle
    # separately, labelled 量測中未證實, choose-one-not-add-on.
    def band_stop_scenario(main_scen, short):
        if not main_scen or main_scen.get('stop') is None:
            return None
        stop=main_scen['stop']
        band=next((b for b in (ladder.get('bands') or [])
                   if b.get('is_band') and b['low']<=stop<=b['high']),None)
        if band is None:
            return None
        buffer=max(10,round(anchor*0.001))
        new_stop=(band['high']+buffer) if short else (band['low']-buffer)
        if (short and new_stop<=stop) or (not short and new_stop>=stop):
            return None
        scen=scenario('band_stop','帶外停損（量測中）',main_scen['direction'],
            f"同主情境進場，停損改放關鍵帶 { _tp_fmt(band['low'])}–{_tp_fmt(band['high'])} "
            f"外側 {_tp_fmt(new_stop)}（帶緣外加緩衝 {buffer} 點）",
            main_scen['entry'],new_stop,main_scen['target'])
        scen['measuring']=True
        scen['variant_note']=(f"band {band['low']}-{band['high']} "
                              f"buffer {buffer}")
        scen['plain_text']+=("白話：主情境停損落在關鍵帶裡面，容易被帶內震盪掃出；"
            "這個平行劇本把停損放到帶外，風險變大、風報比變差，換取不被掃。"
            "量測中未證實，與主情境擇一，不要同時加碼。")
        return scen
    def extension_scenario(short):
        base_lvl=S if short else R
        second=S2 if short else R2
        if base_lvl is None or second is not None:
            return None
        cands=[l for l in (ladder.get('levels') or [])
               if (l['price']<base_lvl['price'] if short
                   else l['price']>base_lvl['price'])]
        if not cands:
            cands=[l for l in (ladder.get('far_levels') or [])
                   if (l['price']<base_lvl['price'] if short
                       else l['price']>base_lvl['price'])]
        if not cands:
            return None
        tgt=(max(cands,key=lambda l:l['price']) if short
             else min(cands,key=lambda l:l['price']))
        dir_text='做空' if short else '做多'
        title='跌破延伸（量測中）' if short else '突破延伸（量測中）'
        trig=(f"{'跌破' if short else '突破'} {base_lvl['label']} "
              f"{_tp_fmt(base_lvl['price'])} 且{'站不回' if short else '站穩'}；"
              f"目標取最近證據位 {tgt['label']} {_tp_fmt(tgt['price'])}")
        scen=scenario('breakdown_ext' if short else 'breakout_ext',
                      title,dir_text,trig,base_lvl['price'],anchor,
                      tgt['price'])
        scen['measuring']=True
        scen['variant_note']=f"target_source {tgt['label']}"
        scen['plain_text']+=("白話：原本劇本缺第二個目標位，這個平行劇本用圖上最近的"
            "證據位當目標，來源已標示。量測中未證實，與原劇本擇一，不要同時加碼。")
        return scen
    if direction in ("strong_short","weak_short"):
        if R is not None:
            plan['scenarios'].append(scenario(
                'main','主情境','做空',
                f"反彈至 {R['label']} {_tp_fmt(R['price'])} 附近不過（站不穩該價位）",
                R['price'],px(R2),px(S)))
            _bs=band_stop_scenario(plan['scenarios'][-1],short=True)
            if _bs: plan['scenarios'].append(_bs)
        if direction=="strong_short":
            plan['scenarios'].append(trend_scenario(short=True))
        if S is not None:
            plan['scenarios'].append(scenario(
                'breakdown','跌破情境','做空',
                f"跌破 {S['label']} {_tp_fmt(S['price'])} 且站不回",
                S['price'],anchor,px(S2)))
            _ext=extension_scenario(short=True)
            if _ext: plan['scenarios'].append(_ext)
        if R is not None:
            plan['scenarios'].append(scenario(
                'invalidation','失效','觀望',
                f"站穩 {R['label']} {_tp_fmt(R['price'])} 上方 → {label}失效，觀望不追空",
                None,None,None))
        if not plan['scenarios']:
            plan['scenarios'].append(scenario(
                'wait','等待','等待',
                f"錨點 ±3% 內無關鍵位，等待價格接近可辨識支撐／壓力再評估{label}計畫",
                None,None,None))
    elif direction=="long":
        if S is not None:
            plan['scenarios'].append(scenario(
                'main','主情境','做多',
                f"回檔至 {S['label']} {_tp_fmt(S['price'])} 附近有撐（跌不破該價位）",
                S['price'],px(S2),px(R)))
            _bs=band_stop_scenario(plan['scenarios'][-1],short=False)
            if _bs: plan['scenarios'].append(_bs)
        plan['scenarios'].append(trend_scenario(short=False))
        if R is not None:
            plan['scenarios'].append(scenario(
                'breakout','突破情境','做多',
                f"突破 {R['label']} {_tp_fmt(R['price'])} 且站穩",
                R['price'],anchor,px(R2)))
            _ext=extension_scenario(short=False)
            if _ext: plan['scenarios'].append(_ext)
        if S is not None:
            plan['scenarios'].append(scenario(
                'invalidation','失效','觀望',
                f"跌破 {S['label']} {_tp_fmt(S['price'])} 且站不回 → 偏多失效，觀望不接刀",
                None,None,None))
        if not plan['scenarios']:
            plan['scenarios'].append(scenario(
                'wait','等待','等待',
                "錨點 ±3% 內無關鍵位，等待價格接近可辨識支撐／壓力再評估偏多計畫",
                None,None,None))
    else:  # neutral
        wait_parts=[]
        if R is not None:
            wait_parts.append(f"突破 {R['label']} {_tp_fmt(R['price'])} 再偏多評估")
        if S is not None:
            wait_parts.append(f"跌破 {S['label']} {_tp_fmt(S['price'])} 再偏空評估")
        plan['scenarios'].append(scenario(
            'wait','等待','等待',
            "今日無明確機會，等待："+"；".join(wait_parts) if wait_parts else
            "今日無明確機會，錨點 ±3% 內無關鍵位，等待價格接近可辨識支撐／壓力",
            None,None,None))
        if R is not None:
            plan['scenarios'].append(scenario(
                'breakout','突破情境','做多',
                f"突破 {R['label']} {_tp_fmt(R['price'])} 且站穩",
                R['price'],anchor,px(R2)))
            _ext=extension_scenario(short=False)
            if _ext: plan['scenarios'].append(_ext)
        if S is not None:
            plan['scenarios'].append(scenario(
                'breakdown','跌破情境','做空',
                f"跌破 {S['label']} {_tp_fmt(S['price'])} 且站不回",
                S['price'],anchor,px(S2)))
            _ext=extension_scenario(short=True)
            if _ext: plan['scenarios'].append(_ext)
    # 夜盤劇本考量 (important consideration factor, user 2026-12-14):
    # night direction x foreign futures flow classification, range position
    # vs ladder, and explicit effect on the plan. Rule:
    #   agree    -> confidence wording strengthened, main scenario supported
    #   conflict -> confidence downgraded, main scenario requires price
    #               confirmation, wait emphasis, risk note added
    #   diverge  -> price/flow divergence stated, wait-for-alignment note
    #   neutral/unavailable -> stated honestly, no confidence change
    plan['night_scenario']=_night_scenario_consideration(
        parsed, night, day, anchor, R, S, direction, label)
    ns=plan['night_scenario']
    if ns['relation']=='agree':
        plan['confidence_text']=(plan['confidence_text'] or '')+'；夜盤劇本同向支持（夜盤和計畫同一個方向），可以比較放心'
        if plan['scenarios']:
            plan['scenarios'][0]['trigger']+='（夜盤劇本同向支持）'
    elif ns['relation']=='conflict':
        plan['confidence_text']=(plan['confidence_text'] or '')+'；夜盤劇本與計畫方向背離（夜盤走反方向），信心降級：主情境要等價格確認才執行，優先等待'
        if plan['scenarios']:
            plan['scenarios'][0]['trigger']+='（夜盤劇本背離，須確認後才執行，否則等待）'
        plan['risks'].append('夜盤和計畫方向相反（背離），追價容易被反向掃，宜等確認')
    elif ns['relation']=='diverge':
        plan['confidence_text']=(plan['confidence_text'] or '')+'；夜盤價格與流量背離（價格和外資買賣方向相反），方向還沒確認，等待同向'
        plan['risks'].append('夜盤價格和外資買賣方向相反，方向還沒確認')
    trend=next((s for s in plan['scenarios'] if s['type']=='trend'),None)
    if trend is not None:
        if ns['relation']=='agree':
            trend['trigger']+='（夜盤同向，順勢條件較一致）'
        elif ns['relation'] in ('conflict','diverge'):
            trend['trigger']+='（夜盤未同向，順勢劇本更要等開盤確認）'
    # Risk notes from actual numbers only.
    nh,nl=_tp_num(night.get('h')),_tp_num(night.get('l'))
    if nh is not None and nl is not None:
        rng=(nh-nl)/anchor*100
        if rng>=2:
            plan['risks'].append(f"夜盤振幅 {rng:.1f}%（夜盤高低差很大，波動大：停損距離需放大、倉位宜小）")
        else:
            plan['risks'].append(f"夜盤振幅 {rng:.1f}%（夜盤高低差，波動相對平穩）")
    prem=day.get('prem')
    if isinstance(prem,(int,float)) and math.isfinite(prem) and abs(prem)>=0.5:
        plan['risks'].append(
                f"期現基差 {prem:+.2f}%（期貨比現貨{'貴' if prem>0 else '便宜'} "
                f"{abs(prem):.2f}%，兩邊價格不一致，留意往哪邊靠攏）")
    vix=(analyzer.signals or {}).get('vix')
    if isinstance(vix,(int,float)) and math.isfinite(vix) and vix>=25:
        plan['risks'].append(f"VIX {vix:.2f} 高檔（市場恐慌指數偏高，盤勢容易大起大落）")
    if plan.get('atr14'):
        plan['risks'].append(f"ATR14 約 {plan['atr14']:,} 點（最近14天平均一天波動約 {plan['atr14']:,} 點，停損太窄容易被掃出場）")
    # Phase 3 evidence: multi-day series facts + settlement. Evidence only;
    # direction/scenarios above are unchanged (no new instruction logic).
    _facts=list((series or {}).get('facts') or [])
    plan['series_evidence']=([f for f in _facts if f.startswith('外資')]
                             +[f for f in _facts if not f.startswith('外資')])[:4]
    plan['settlement']=settlement
    if settlement and settlement.get('text'):
        trading_days=settlement.get('trading_days')
        if settlement.get('status')=='next_session':
            plan['risks'].append("今日月結算：結算價與 Max Pain 引力主導，方向計畫權重降低")
        elif settlement.get('status')=='today':
            plan['risks'].append("T0當日月結算，下一個交易日換月，留意新契約基差與部位調整")
        elif trading_days is not None and trading_days<=3:
            plan['risks'].append(
                f"距月結算 {settlement['settlement_date']} 僅{trading_days}個交易日，"
                "結算前波動與部位調整風險高")
    # 開盤情境速查表: same scenarios, indexed by opening-price zone.
    plan['opening_zones'] = _opening_zones(plan)
    return plan


def build_data_freshness(parsed, tech, analyzer, volume_profile=None,
                         mtf_structure=None, trade_plan=None):
    """資料新鮮度總燈: aggregate real source/freshness state.

    Tiers (honest, defined here):
      red    有重要缺失 — plan anchor / spot close / institutional /
             options walls+PCR missing, factor coverage <15/17, or
             DATA_REPORT consistency warnings (conflicting data).
      yellow — label states which case it is, never conflating them:
             backup-only with zero real missing reads
             零缺失（部分資料使用備援來源）; real missing cells read
             缺失 N 格 (plus a backup note when a backup also fired);
             evidence-only absence with a zero-missing report reads
             部分證據缺席（報告零缺失）. Backup paths: StockQ / TPEx
             OpenAPI / FinMind-or-DB technicals / Top10 previous-report
             baseline / Treasury yield.xml. Backup data is still
             correct-date data; yellow means "know which source".
      green  全部最新 — primary sources, zero real missing.
    """
    flags = parsed.get('source_flags') or {}
    items = []

    def add(label, status, detail):
        items.append({'label': label, 'status': status, 'detail': detail})

    anchor = (trade_plan or {}).get('anchor')
    if anchor is None:
        add('計畫錨點', 'important_missing', '夜盤／日盤／現貨收盤皆缺，計畫無參考價')
    else:
        add('計畫錨點', 'ok', f"{(trade_plan or {}).get('anchor_label') or '錨點'} {_tp_fmt(anchor)}")
    spot_close = _tp_num((parsed.get('spot') or {}).get('close'))
    add('現貨收盤', 'ok' if spot_close is not None else 'important_missing',
        _tp_fmt(spot_close) if spot_close is not None else 'unavailable')
    _foreign_raw = (parsed.get('inst') or {}).get('foreign')
    foreign = (_foreign_raw if isinstance(_foreign_raw, (int, float))
               and math.isfinite(_foreign_raw) else None)
    add('法人現貨', 'ok' if foreign is not None else 'important_missing',
        '已取得' if foreign is not None else '外資買賣超 unavailable')
    opts = parsed.get('options') or {}
    walls_ok = all(_tp_num(opts.get(k)) is not None
                   for k in ('callWall', 'putWall', 'pcr'))
    add('選擇權牆／PCR', 'ok' if walls_ok else 'important_missing',
        '已取得' if walls_ok else 'Call/Put Wall 或 PCR unavailable')
    fq = getattr(analyzer, 'factor_quality', None) or {}
    active = fq.get('active_count')
    total = fq.get('total_factors') or 17
    if active is not None:
        add('Bias 因子', 'ok' if active >= 15 else 'important_missing',
            f"有效 {active}/{total}"
            + (f"，缺 {', '.join(fq.get('missing_factors') or [])}"
               if fq.get('missing_factors') else ''))
    tech_source = (tech or {}).get('source')
    if tech_source == 'yahoo':
        add('技術歷史', 'ok', f"Yahoo，最新 {(tech or {}).get('latest_date')}")
    elif tech_source in ('finmind', 'db'):
        add('技術歷史', 'backup',
            f"{'FinMind' if tech_source == 'finmind' else '本地DB'} 備援，"
            f"最新 {(tech or {}).get('latest_date')}")
    else:
        add('技術歷史', 'missing', 'Yahoo/FinMind/DB 皆未取得')
    if flags.get('stockq'):
        add('亞洲指數', 'backup', '部分收盤由 StockQ 備援（預期日期已核對）')
    if flags.get('tpex_openapi'):
        add('上櫃資料', 'backup', 'TPEx OpenAPI 備援補齊（日期已核對）')
    if flags.get('top10_prev_report'):
        add('前十大 OI 變化', 'backup', '基準取前日報告官方值（快照缺該資料集）')
    if flags.get('treasury_yieldxml'):
        add('美債殖利率', 'backup', 'Treasury yield.xml 備援')
    margin = parsed.get('margin') or {}
    if margin.get('ratio') is not None and margin.get('ratio_is_t0') is False:
        add('融資維持率', 'missing',
            f"非 T0 值（{margin.get('ratio_source_date') or '日期未標'}）")
    vp = volume_profile or {}
    if vp.get('status') == 'ok':
        add('前日量價', 'ok', f"{vp.get('date')} 台指期{vp.get('contract_month')}逐筆")
    elif volume_profile is not None:
        add('前日量價', 'missing', '逐筆量價 unavailable，量價位階缺席')
    mtf = mtf_structure or {}
    if mtf.get('status') == 'ok':
        add('多週期結構', 'ok', f"{mtf.get('date')} 5分K快取")
    elif mtf_structure is not None:
        add('多週期結構', 'missing', '多週期結構 unavailable')
    real_missing = flags.get('real_missing_count')
    if real_missing:
        add('報告缺失格', 'missing', f"{real_missing} 格 unavailable（不含說明文字）")
    warnings = (parsed.get('meta') or {}).get('data_quality_warnings') or []
    if warnings:
        add('一致性檢查', 'important_missing',
            f"{len(warnings)} 項警告：{warnings[0]}")
    has_important = any(i['status'] == 'important_missing' for i in items)
    has_backup = any(i['status'] == 'backup' for i in items)
    # 'missing' items other than the report-cell count itself (evidence
    # absence: volume profile / MTF / technicals / non-T0 margin).
    has_evidence_missing = any(
        i['status'] == 'missing' and i['label'] != '報告缺失格'
        for i in items)
    backup_note = '部分資料使用備援來源' if has_backup else ''
    if isinstance(real_missing, int) and real_missing > 0:
        level = 'red' if has_important else 'yellow'
        notes = [n for n in ('含重要缺失' if has_important else '',
                             backup_note) if n]
        label = f'缺失 {real_missing} 格' + (
            f"（{'，'.join(notes)}）" if notes else '')
    elif has_important:
        level = 'red'
        label = '有重要缺失' + (f'（{backup_note}）' if backup_note else '')
    elif has_evidence_missing:
        level = 'yellow'
        notes = [n for n in ('報告零缺失' if real_missing == 0 else '',
                             backup_note) if n]
        label = '部分證據缺席' + (f"（{'，'.join(notes)}）" if notes else '')
    elif has_backup:
        level = 'yellow'
        label = ('零缺失（部分資料使用備援來源）' if real_missing == 0
                 else '部分資料使用備援來源')
    else:
        level, label = 'green', '全部最新'
    notable = [f"{i['label']}：{i['detail']}" for i in items
               if i['status'] != 'ok']
    summary = ('全部主來源、零缺失' if level == 'green'
               else '；'.join(notable))
    return {'level': level, 'label': label, 'summary': summary,
            'items': items, 'real_missing_count': real_missing}

# ===== Phase 5: forward plan-vs-actual review loop =====
# Each build archives that day's trade plan to dashboards/plan_history.json
# (bot-committed with the other dashboard artifacts) and settles earlier
# plans against the true next trading session's TX day OHLC. Forward-only:
# no replay backfill is mixed in (Phase 4 replay stays a separate offline
# report). Settlement never fabricates intraday order: stop+target both
# touched in one session is "ambiguous" with conservative/optimistic point
# bounds. Archive failure must never break the dashboard build.
PLAN_HISTORY_PATH = "dashboards/plan_history.json"
_PLAN_REVIEW_CAVEAT = ("前瞻實盤累積中，樣本小；停損與目標同日觸及時先後不可知"
                       "（無盤中路徑），點數以保守～樂觀上下限呈現，不給單一勝率；"
                       "未計交易成本與滑價。")

def _next_trading_day_iso(iso):
    """ISO date of the trading day after `iso`; None if calendar unknown."""
    cursor = datetime.strptime(iso, '%Y-%m-%d').date()
    for _ in range(31):
        cursor += timedelta(days=1)
        status = _is_trading_day_iso(cursor.isoformat())
        if status is None:
            return None
        if status:
            return cursor.isoformat()
    return None

def _archive_key_levels(ladder):
    """Snapshot of the day's main level ladder for touch measurement.

    Forward-only (user 2026-12-16): entries archived before this field
    existed keep key_levels=None (unavailable) and are never
    reconstructed retroactively. Main ±3% ladder only; far levels are
    context and would dilute touch statistics. Max Pain is recorded
    separately because it often merges into another level's sources.
    """
    if not ladder or _tp_num(ladder.get('anchor')) is None:
        return None
    max_pain = None
    for lvl in (ladder.get('levels') or []) + (ladder.get('far_levels') or []):
        for src in lvl.get('sources') or []:
            if src.get('kind') == 'max_pain':
                max_pain = _tp_num(src.get('price'))
    band_by_price = {}
    for band in ladder.get('bands') or []:
        for price in band.get('level_prices') or []:
            band_by_price[price] = band
    return {
        'anchor': ladder.get('anchor'),
        'anchor_label': ladder.get('anchor_label'),
        'max_pain': max_pain,
        'levels': [{'label': l.get('label'), 'price': l.get('price'),
                    'side': l.get('side'), 'strength': l.get('strength'),
                    'stars': l.get('stars'),
                    'evidence_count': l.get('evidence_count'),
                    'evidence_groups': l.get('evidence_groups'),
                    'band_low': (band_by_price.get(l.get('price')) or {}).get('low'),
                    'band_high': (band_by_price.get(l.get('price')) or {}).get('high'),
                    'band_stars': (band_by_price.get(l.get('price')) or {}).get('stars'),
                    'plan_trigger': bool(l.get('plan_trigger')),
                    'sources': [{'label': s.get('label'),
                                 'kind': s.get('kind'),
                                 'price': s.get('price')}
                                for s in (l.get('sources') or [])]}
                   for l in (ladder.get('levels') or [])],
    }

def _plan_archive_entry(plan, t0_iso, ladder=None, mtf=None):
    ns = plan.get('night_scenario') or {}
    return {
        'date': t0_iso,
        'source': 'forward',
        'direction': plan.get('direction'),
        'direction_label': plan.get('direction_label'),
        'bias': plan.get('bias'),
        'anchor': plan.get('anchor'),
        'anchor_label': plan.get('anchor_label'),
        'night_relation': ns.get('relation'),
        'night_classification': ns.get('classification'),
        'levels': [{'label': l.get('label'), 'price': l.get('price'),
                    'side': l.get('side'), 'strength': l.get('strength')}
                   for l in (plan.get('levels') or [])],
        'key_levels': _archive_key_levels(ladder),
        'mtf_structure': _mtf_archive_state(mtf),
        'scenarios': [{'type': s.get('type'), 'title': s.get('title'),
                       'direction': s.get('direction'), 'entry': s.get('entry'),
                       'stop': s.get('stop'), 'target': s.get('target'),
                       'rr': s.get('rr'),
                       # Trend scenario only: entry is the anchor
                       # reference; settlement re-prices at the open
                       # when the open-vs-anchor condition holds.
                       **({'condition': s.get('condition')}
                          if s.get('type') == 'trend' else {}),
                       **({'measuring': True,
                           'variant_note': s.get('variant_note')}
                          if s.get('measuring') else {})}
                      for s in (plan.get('scenarios') or [])],
        'outcome': None,
    }

def _settle_scenario(scenario, ohlc):
    """Settle one scenario against next-session TX day OHLC.

    Returns dict with triggered/status/points bounds. Points are signed
    in the scenario direction; ambiguous (stop and target both touched)
    gives conservative=stop points, optimistic=target points.
    """
    stype = scenario.get('type')
    direction = scenario.get('direction')
    entry = _tp_num(scenario.get('entry'))
    stop = _tp_num(scenario.get('stop'))
    target = _tp_num(scenario.get('target'))
    o, h, l, c = (_tp_num(ohlc.get(k)) for k in ('o', 'h', 'l', 'c'))
    base = {'type': stype, 'triggered': False, 'status': 'not_triggered',
            'points_conservative': 0, 'points_optimistic': 0,
            'gap_through_stop': False}
    if entry is None or h is None or l is None or c is None:
        base['status'] = 'unavailable'
        base['points_conservative'] = None
        base['points_optimistic'] = None
        return base
    short = direction == '做空'
    if stype == 'trend':
        # Condition-based entry (replay variant B): triggered only if
        # the day open has not reclaimed the anchor reference entry;
        # actual entry is the open price. A target already passed at
        # the open (gap through it) is invalid and settles at close,
        # mirroring the replay definition.
        if o is None:
            base['status'] = 'unavailable'
            base['points_conservative'] = None
            base['points_optimistic'] = None
            return base
        if (o > entry) if short else (o < entry):
            return base  # open reclaimed anchor: not triggered
        entry = o
        if target is not None and ((target >= entry) if short
                                   else (target <= entry)):
            target = None
        base['triggered'] = True
        base['entry_actual'] = entry
        def pts(price):
            return round((entry - price) if short else (price - entry), 1)
        stop_hit = stop is not None and (h >= stop if short else l <= stop)
        target_hit = target is not None and (l <= target if short
                                             else h >= target)
        if stop_hit and target_hit:
            base['status'] = 'ambiguous'
            base['points_conservative'] = pts(stop)
            base['points_optimistic'] = pts(target)
        elif stop_hit:
            base['status'] = 'stop'
            base['points_conservative'] = base['points_optimistic'] = pts(stop)
        elif target_hit:
            base['status'] = 'target'
            base['points_conservative'] = base['points_optimistic'] = pts(target)
        else:
            base['status'] = 'close'
            base['points_conservative'] = base['points_optimistic'] = pts(c)
        return base
    if stype in ('breakdown', 'breakdown_ext'):
        triggered = l <= entry
    elif stype in ('breakout', 'breakout_ext'):
        triggered = h >= entry
    elif short:  # main short: rally reaches resistance entry
        triggered = h >= entry
    else:  # main long: pullback reaches support entry
        triggered = l <= entry
    if not triggered:
        return base
    base['triggered'] = True
    def pts(price):
        return round((entry - price) if short else (price - entry), 1)
    stop_hit = stop is not None and (h >= stop if short else l <= stop)
    target_hit = target is not None and (l <= target if short else h >= target)
    if o is not None and stop is not None:
        base['gap_through_stop'] = bool(o >= stop if short else o <= stop)
    if stop_hit and target_hit:
        base['status'] = 'ambiguous'
        base['points_conservative'] = pts(stop)
        base['points_optimistic'] = pts(target)
    elif stop_hit:
        base['status'] = 'stop'
        base['points_conservative'] = base['points_optimistic'] = pts(stop)
    elif target_hit:
        base['status'] = 'target'
        base['points_conservative'] = base['points_optimistic'] = pts(target)
    else:
        base['status'] = 'close'
        base['points_conservative'] = base['points_optimistic'] = pts(c)
    return base

_KEY_LEVEL_PIERCE_PCT = 0.5  # extreme beyond level by >0.5% = 貫穿

def _classify_key_level(level, ohlc):
    """Touch outcome of one archived ladder level vs next-session OHLC.

    Close-based classification (OHLC cannot tell intraday order):
    resistance touched when high>=price, reversed when close<price,
    broken when close>=price; support mirrored. Exact touch counts.
    overshoot_pts is signed beyond the level (negative = never
    reached); close_distance_pts likewise. pierced is an additional
    flag (extreme >0.5% beyond), not a replacement status, so a level
    pierced intraday but recovered by close still counts as reversed
    with the pierce visible. Anchor-side levels are reported but
    excluded from aggregation.
    """
    price = _tp_num(level.get('price'))
    side = level.get('side')
    h, l, c = (_tp_num(ohlc.get(k)) for k in ('h', 'l', 'c'))
    base = {'label': level.get('label'), 'price': price, 'side': side,
            'strength': level.get('strength'),
            'stars': level.get('stars'),
            'band_stars': level.get('band_stars'),
            'plan_trigger': bool(level.get('plan_trigger')),
            'sources': level.get('sources') or [],
            'status': 'unavailable', 'touched': False, 'pierced': False,
            'overshoot_pts': None, 'close_distance_pts': None}
    if price is None or h is None or l is None or c is None:
        return base
    if side == 'resistance':
        overshoot = h - price
        close_dist = c - price
        touched = h >= price
        reversed_ = c < price
    elif side == 'support':
        overshoot = price - l
        close_dist = price - c
        touched = l <= price
        reversed_ = c > price
    else:  # anchor-side level: report close side only
        base['status'] = 'anchor'
        base['touched'] = l <= price <= h
        base['close_distance_pts'] = round(c - price, 1)
        return base
    base['touched'] = bool(touched)
    base['overshoot_pts'] = round(overshoot, 1)
    base['close_distance_pts'] = round(close_dist, 1)
    base['pierced'] = bool(touched and price > 0
                           and overshoot > price * _KEY_LEVEL_PIERCE_PCT / 100)
    if not touched:
        base['status'] = 'untouched'
    elif reversed_:
        base['status'] = 'touched_reversed'
    else:
        base['status'] = 'touched_broken'
    return base

def _settle_plan_entry(entry, session_date, ohlc):
    """Outcome dict for an archived plan settled on `session_date` OHLC."""
    scenarios = [_settle_scenario(s, ohlc)
                 for s in (entry.get('scenarios') or [])
                 if s.get('type') in ('main', 'trend', 'breakdown',
                                      'breakout', 'band_stop',
                                      'breakout_ext', 'breakdown_ext')]
    main = next((s for s in scenarios if s['type'] == 'main'), None)
    trend = next((s for s in scenarios if s['type'] == 'trend'), None)
    anchor = _tp_num(entry.get('anchor'))
    close = _tp_num(ohlc.get('c'))
    direction = entry.get('direction')
    direction_hit = None
    anchor_move = None
    if anchor is not None and close is not None:
        anchor_move = round(close - anchor, 1)
        if direction in ('strong_short', 'weak_short'):
            direction_hit = close < anchor
        elif direction == 'long':
            direction_hit = close > anchor
    return {
        'status': 'settled',
        'session_date': session_date,
        'ohlc': {k: _tp_num(ohlc.get(k)) for k in ('o', 'h', 'l', 'c')},
        'scenarios': scenarios,
        'main_status': main['status'] if main else None,
        'main_triggered': bool(main and main['triggered']),
        'trend_status': trend['status'] if trend else None,
        'trend_triggered': bool(trend and trend['triggered']),
        'trend_points_conservative': (trend['points_conservative']
                                      if trend else None),
        'trend_points_optimistic': (trend['points_optimistic']
                                    if trend else None),
        **{f'{t}_status': (next((x['status'] for x in scenarios
                                  if x['type'] == t), None))
           for t in ('band_stop', 'breakout_ext', 'breakdown_ext')},
        **{f'{t}_triggered': bool(next((x for x in scenarios
                                         if x['type'] == t), None)
                                   and next(x for x in scenarios
                                            if x['type'] == t)['triggered'])
           for t in ('band_stop', 'breakout_ext', 'breakdown_ext')},
        **{f'{t}_points_conservative': (
               next((x['points_conservative'] for x in scenarios
                     if x['type'] == t), None))
           for t in ('band_stop', 'breakout_ext', 'breakdown_ext')},
        **{f'{t}_points_optimistic': (
               next((x['points_optimistic'] for x in scenarios
                     if x['type'] == t), None))
           for t in ('band_stop', 'breakout_ext', 'breakdown_ext')},
        'points_conservative': main['points_conservative'] if main else None,
        'points_optimistic': main['points_optimistic'] if main else None,
        'direction_hit': direction_hit,
        'anchor_move_pts': anchor_move,
        'anchor_close_side': (None if anchor is None or close is None
                              else 'above' if close > anchor
                              else 'below' if close < anchor else 'at'),
        # Key-level touch measurement; pre-2026-12-16 archive entries
        # have no ladder snapshot and stay honestly unavailable.
        'key_levels_status': ('ok' if isinstance(entry.get('key_levels'), dict)
                              else 'unavailable'),
        'key_level_outcomes': (
            [_classify_key_level(l, ohlc)
             for l in entry['key_levels'].get('levels') or []]
            if isinstance(entry.get('key_levels'), dict) else []),
    }

def _plan_review_stats(entries, key):
    """Cumulative stats grouped by entry[key]; settled entries only."""
    groups = {}
    for e in entries:
        outcome = e.get('outcome') or {}
        if outcome.get('status') != 'settled':
            continue
        g = groups.setdefault(e.get(key) or 'unknown', {
            'n_settled': 0, 'n_main': 0, 'n_triggered': 0, 'target': 0,
            'stop': 0, 'ambiguous': 0, 'close': 0, 'not_triggered': 0,
            'direction_hit': 0, 'direction_n': 0,
            '_cons': 0.0, '_opt': 0.0})
        g['n_settled'] += 1
        if outcome.get('direction_hit') is not None:
            g['direction_n'] += 1
            g['direction_hit'] += 1 if outcome['direction_hit'] else 0
        if outcome.get('main_status') is not None:
            g['n_main'] += 1
            status = outcome['main_status']
            if status in ('target', 'stop', 'ambiguous', 'close',
                          'not_triggered'):
                g[status] += 1
            if outcome.get('main_triggered'):
                g['n_triggered'] += 1
            if outcome.get('points_conservative') is not None:
                g['_cons'] += outcome['points_conservative']
                g['_opt'] += outcome['points_optimistic']
    for g in groups.values():
        cons, opt = g.pop('_cons'), g.pop('_opt')
        g['ev_per_settled_day'] = ([round(cons / g['n_main'], 1),
                                    round(opt / g['n_main'], 1)]
                                   if g['n_main'] else None)
        g['ev_per_triggered_day'] = ([round(cons / g['n_triggered'], 1),
                                      round(opt / g['n_triggered'], 1)]
                                     if g['n_triggered'] else None)
    return groups

def _plan_trend_stats(entries):
    """Forward evidence for the trend scenario; settled entries only.

    Counts only days that carried a trend scenario (strong_short/long).
    Expectancy bounds mirror the main-scenario stats; no single
    win-rate headline.
    """
    stats = {'n_settled': 0, 'n_triggered': 0, 'target': 0, 'stop': 0,
              'ambiguous': 0, 'close': 0, 'not_triggered': 0}
    cons = opt = 0.0
    for e in entries:
        outcome = e.get('outcome') or {}
        if outcome.get('status') != 'settled':
            continue
        status = outcome.get('trend_status')
        if status is None:
            continue
        stats['n_settled'] += 1
        if status in ('target', 'stop', 'ambiguous', 'close',
                      'not_triggered'):
            stats[status] += 1
        if outcome.get('trend_triggered'):
            stats['n_triggered'] += 1
        if outcome.get('trend_points_conservative') is not None:
            cons += outcome['trend_points_conservative']
            opt += outcome['trend_points_optimistic']
    stats['ev_per_settled_day'] = (
        [round(cons / stats['n_settled'], 1),
         round(opt / stats['n_settled'], 1)] if stats['n_settled'] else None)
    stats['ev_per_triggered_day'] = (
        [round(cons / stats['n_triggered'], 1),
         round(opt / stats['n_triggered'], 1)]
        if stats['n_triggered'] else None)
    return stats

def _plan_variant_stats(entries, stype):
    """Forward evidence for a parallel measured variant scenario."""
    stats = {'n_settled': 0, 'n_triggered': 0, 'target': 0, 'stop': 0,
             'ambiguous': 0, 'close': 0, 'not_triggered': 0}
    cons = opt = 0.0
    for e in entries:
        outcome = e.get('outcome') or {}
        if outcome.get('status') != 'settled':
            continue
        status = outcome.get(f'{stype}_status')
        if status is None:
            continue
        stats['n_settled'] += 1
        if status in ('target', 'stop', 'ambiguous', 'close',
                      'not_triggered'):
            stats[status] += 1
        if outcome.get(f'{stype}_triggered'):
            stats['n_triggered'] += 1
        if outcome.get(f'{stype}_points_conservative') is not None:
            cons += outcome[f'{stype}_points_conservative']
            opt += outcome[f'{stype}_points_optimistic']
    stats['ev_per_settled_day'] = (
        [round(cons / stats['n_settled'], 1),
         round(opt / stats['n_settled'], 1)] if stats['n_settled'] else None)
    stats['ev_per_triggered_day'] = (
        [round(cons / stats['n_triggered'], 1),
         round(opt / stats['n_triggered'], 1)]
        if stats['n_triggered'] else None)
    return stats

_KEY_LEVEL_SOURCE_GROUPS = {
    'put_wall': '選擇權牆', 'call_wall': '選擇權牆',
    'gamma_wall': '選擇權牆', 'flip': 'Gamma Flip',
    'night_high': '夜盤高/低', 'night_low': '夜盤高/低',
    'day_high': '日盤高/低', 'day_low': '日盤高/低',
    'prev_high': '前日高/低/收', 'prev_low': '前日高/低/收',
    'prev_close': '前日高/低/收', 'max_pain': 'Max Pain',
    'pivot': 'P樞紐', 'ma5': '均線', 'ma20': '均線',
    # Technical / volume-price families (2026-12-16).
    'swing_high': '前波高/低', 'swing_low': '前波高/低',
    'fib': 'Fibonacci', 'bollinger_upper': '布林通道',
    'bollinger_lower': '布林通道', 'ma10': '均線', 'ma60': '均線',
    'prev_week_high': '前週高/低', 'prev_week_low': '前週高/低',
    'prev_month_high': '前月高/低', 'prev_month_low': '前月高/低',
    'gap': '跳空缺口', 'volume_day_high': '量價（爆量日）',
    'volume_day_low': '量價（爆量日）', 'vwap20': '量價（VWAP）',
    'round_number': '整數關卡',
    # Phase 1 technical expansion (2026-12-16): distinct groups so
    # POC/value-area/VWAP and Fib extension accuracy measure separately.
    'fib_ext': 'Fibonacci擴展', 'poc': '量價（POC）',
    'value_area_high': '量價（價值區）', 'value_area_low': '量價（價值區）',
    'vwap_day': '量價（VWAP）', 'vwap_night': '量價（VWAP）',
    'vwap_full': '量價（VWAP）',
    # Multi-timeframe ladder evidence (2026-12-16).
    'mtf_ma': '多週期MA', 'mtf_swing': '多週期轉折',
    'mtf_bos': '多週期結構突破',
}

def _key_level_stats(entries):
    """Touch-outcome aggregation by source group and strength.

    Multi-source levels count once in EACH source group they belong to
    (deduplicated within a group, e.g. Call+Gamma wall = one 選擇權牆
    count), so group totals exceed the level count by design; strength
    counts each level once. Rates are over touched levels only.
    """
    def blank():
        return {'n_levels': 0, 'n_touched': 0, 'untouched': 0,
                'reversed': 0, 'broken': 0, 'pierced': 0,
                '_overshoot': 0.0}
    by_source, by_strength, by_stars, overall = {}, {}, {}, blank()
    n_days = 0
    for e in entries:
        outcome = e.get('outcome') or {}
        if outcome.get('status') != 'settled':
            continue
        outcomes = [o for o in (outcome.get('key_level_outcomes') or [])
                    if o.get('status') in ('untouched', 'touched_reversed',
                                           'touched_broken')]
        if outcome.get('key_levels_status') == 'ok':
            n_days += 1
        for o in outcomes:
            groups = {_KEY_LEVEL_SOURCE_GROUPS.get(s.get('kind'), '其他')
                      for s in (o.get('sources') or [])} or {'其他'}
            targets = [overall,
                       by_strength.setdefault(o.get('strength') or '未知',
                                              blank())]
            if o.get('stars') is not None:
                targets.append(by_stars.setdefault(
                    f"{o['stars']}星", blank()))
            targets += [by_source.setdefault(g, blank()) for g in groups]
            for t in targets:
                t['n_levels'] += 1
                if o['status'] == 'untouched':
                    t['untouched'] += 1
                else:
                    t['n_touched'] += 1
                    t['reversed' if o['status'] == 'touched_reversed'
                      else 'broken'] += 1
                    if o.get('pierced'):
                        t['pierced'] += 1
                    if o.get('overshoot_pts') is not None:
                        t['_overshoot'] += o['overshoot_pts']
    def finish(t):
        over = t.pop('_overshoot')
        t['reversal_rate'] = (round(t['reversed'] / t['n_touched'] * 100, 1)
                              if t['n_touched'] else None)
        t['break_rate'] = (round(t['broken'] / t['n_touched'] * 100, 1)
                           if t['n_touched'] else None)
        t['avg_overshoot_pts'] = (round(over / t['n_touched'], 1)
                                  if t['n_touched'] else None)
        return t
    return {'n_days': n_days, 'overall': finish(overall),
            'by_source': {k: finish(v) for k, v in by_source.items()},
            'by_strength': {k: finish(v) for k, v in by_strength.items()},
            'by_stars': {k: finish(v) for k, v in sorted(by_stars.items())},
            'caveat': ('關鍵位驗證：以次一交易日收盤判定觸及後反轉或突破'
                       '（日K看不出盤中先後）；貫穿指盤中越過關鍵位超過'
                       '0.5%。樣本累積中，觸及次數少時比率不可靠，'
                       '不宣稱精準度。')}

def update_plan_archive(parsed, plan, archive_path=PLAN_HISTORY_PATH,
                        report_dir="data_reports", ladder=None, mtf=None):
    """Archive today's plan, settle prior plans, return review summary.

    Idempotent per T0 date: rebuilding the same date overwrites only that
    date's plan fields and preserves its settled outcome. Settlement uses
    the true next trading session only (calendar adjacency); a missing
    next-session report or unknown calendar leaves the entry pending with
    an honest status. Raises on unexpected errors; caller guards so the
    dashboard build never breaks.
    """
    t0_iso = _t0_iso_date(parsed.get('meta', {}).get('t0_date'))
    path = pathlib.Path(archive_path)
    archive = {'version': 1, 'entries': []}
    archive_note = None
    if path.exists():
        try:
            loaded = json.loads(path.read_text(encoding='utf-8'))
            if isinstance(loaded, dict) and isinstance(
                    loaded.get('entries'), list):
                archive = loaded
            else:
                archive_note = 'plan_history 格式異常，重新建立（舊檔未覆寫前已備份於 git 歷史）'
        except Exception as e:
            archive_note = f'plan_history 讀取失敗（{type(e).__name__}），重新建立'
    entries = [e for e in archive['entries']
               if isinstance(e, dict) and e.get('date')]
    by_date = {e['date']: e for e in entries}

    # Upsert today's plan (preserve any settled outcome for same date).
    if t0_iso and plan and plan.get('direction'):
        fresh = _plan_archive_entry(plan, t0_iso, ladder, mtf=mtf)
        existing = by_date.get(t0_iso)
        if existing and existing.get('outcome'):
            fresh['outcome'] = existing['outcome']
        if existing is not None and 'key_levels' not in existing:
            # Archived before key-level measurement existed: never
            # backfill the ladder retroactively, even on same-day
            # rebuild; the entry settles as unavailable.
            fresh['key_levels'] = None
        elif (existing is not None
              and (existing.get('outcome') or {}).get('status') == 'settled'):
            fresh['key_levels'] = existing.get('key_levels')
        if existing is not None and 'mtf_structure' not in existing:
            fresh['mtf_structure'] = None  # pre-Phase-2 entry, no backfill
        elif (existing is not None
              and (existing.get('outcome') or {}).get('status') == 'settled'):
            fresh['mtf_structure'] = existing.get('mtf_structure')
        by_date[t0_iso] = fresh

    # Settle unsettled entries whose true next session report exists.
    current_day = (parsed.get('tx', {}) or {}).get('day', {}) or {}
    for date_iso in sorted(by_date):
        entry = by_date[date_iso]
        if entry.get('outcome') and entry['outcome'].get('status') == 'settled':
            continue
        if t0_iso and date_iso >= t0_iso:
            continue  # today's/future plan: session not yet happened
        next_iso = _next_trading_day_iso(date_iso)
        if next_iso is None:
            entry['outcome'] = {'status': 'pending',
                                'reason': '交易日曆 unavailable，無法確認次一交易日'}
            continue
        if t0_iso and next_iso == t0_iso:
            ohlc = current_day
        else:
            report_path = pathlib.Path(report_dir) / (
                f"DATA_REPORT_{next_iso.replace('-', '')}.md")
            if not report_path.exists():
                entry['outcome'] = {
                    'status': 'pending',
                    'reason': f'次一交易日 {next_iso} 報告尚未取得'}
                continue
            ohlc = (parse_data_report(report_path).get('tx', {})
                    or {}).get('day', {}) or {}
        if any(_tp_num(ohlc.get(k)) is None for k in ('o', 'h', 'l', 'c')):
            entry['outcome'] = {
                'status': 'pending',
                'reason': f'次一交易日 {next_iso} TX 日盤 OHLC unavailable'}
            continue
        entry['outcome'] = _settle_plan_entry(entry, next_iso, ohlc)

    entries = [by_date[d] for d in sorted(by_date)]
    archive['entries'] = entries
    save_error = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(archive, ensure_ascii=False, indent=2),
                        encoding='utf-8')
    except Exception as e:
        save_error = f'plan_history 寫入失敗（{type(e).__name__}: {e}）'
        print(f"[V9-17F] plan archive save failed, build continues: {e}")

    settled = [e for e in entries
               if (e.get('outcome') or {}).get('status') == 'settled']
    recent = []
    for e in entries[-20:]:
        o = e.get('outcome') or {}
        recent.append({
            'date': e['date'], 'direction_label': e.get('direction_label'),
            'bias': e.get('bias'), 'night_relation': e.get('night_relation'),
            'status': o.get('status') or 'pending',
            'reason': o.get('reason'),
            'session_date': o.get('session_date'),
            'main_status': o.get('main_status'),
            'points_conservative': o.get('points_conservative'),
            'points_optimistic': o.get('points_optimistic'),
            'trend_status': o.get('trend_status'),
            'trend_points_conservative': o.get('trend_points_conservative'),
            'trend_points_optimistic': o.get('trend_points_optimistic'),
            **{f'{t}_status': o.get(f'{t}_status')
               for t in ('band_stop', 'breakout_ext', 'breakdown_ext')},
            **{f'{t}_points_conservative':
               o.get(f'{t}_points_conservative')
               for t in ('band_stop', 'breakout_ext', 'breakdown_ext')},
            **{f'{t}_points_optimistic':
               o.get(f'{t}_points_optimistic')
               for t in ('band_stop', 'breakout_ext', 'breakdown_ext')},
            'direction_hit': o.get('direction_hit'),
            'key_levels_status': o.get('key_levels_status'),
            'key_levels_summary': (
                {'touched': sum(1 for x in o.get('key_level_outcomes') or []
                                if x.get('touched')
                                and x.get('status') != 'anchor'),
                 'reversed': sum(1 for x in o.get('key_level_outcomes') or []
                                 if x.get('status') == 'touched_reversed'),
                 'broken': sum(1 for x in o.get('key_level_outcomes') or []
                               if x.get('status') == 'touched_broken'),
                 'pierced': sum(1 for x in o.get('key_level_outcomes') or []
                                if x.get('pierced'))}
                if o.get('key_levels_status') == 'ok' else None),
        })
    return {
        'status': 'ok' if not save_error else 'save_failed',
        'note': archive_note or save_error,
        'archive_path': str(path),
        'total': len(entries), 'settled': len(settled),
        'pending': len(entries) - len(settled),
        'recent': recent,
        'stats_by_bucket': _plan_review_stats(entries, 'direction'),
        'stats_by_night': _plan_review_stats(entries, 'night_relation'),
        'trend_stats': _plan_trend_stats(entries),
        'band_stop_stats': _plan_variant_stats(entries, 'band_stop'),
        'breakout_ext_stats': _plan_variant_stats(entries, 'breakout_ext'),
        'breakdown_ext_stats': _plan_variant_stats(entries, 'breakdown_ext'),
        'key_level_stats': _key_level_stats(entries),
        'caveat': _PLAN_REVIEW_CAVEAT,
    }

def build_final_json(parsed, tech, analyzer, historical, db_status, args_date_str):
    spot=parsed['spot']; closes=tech.get('closes',[]); spot5=[]; spot5Dates=[]
    raw_history=_filter_history_to_t0(tech.get('raw',[]) or [],parsed.get('meta',{}).get('t0_date'))
    dated_history=[(d.get('date'),d.get('close')) for d in raw_history if d.get('date') and d.get('close') is not None]
    last5=dated_history[-5:]
    spot5=[int(round(c)) for _,c in last5]
    spot5Dates=[datetime.strptime(day,'%Y-%m-%d').strftime("%m/%d") for day,_ in last5]

    bias, factors, weights=analyzer.bias_score, analyzer.bias_factors, analyzer.weights; cards_41=build_41_cards(analyzer, parsed, historical, db_status)

    markets={'us': parsed['usPct_full'], 'asia': parsed['asiaPct_full'], 'usFut': parsed['futPct_full'], 'yields': parsed['yieldPct_full'], 'fx': parsed['fxPct_full'], 'adr': parsed['adrPct_full'], 'commodities': parsed['commPct_full']}
    marketPct={'usPct': parsed['usPct_simple'], 'asiaPct': parsed['asiaPct_simple'], 'futPct': parsed['futPct_simple'], 'yieldPct': parsed['yieldPct_simple'], 'fxPct': parsed['fxPct_simple'], 'adrPct': parsed['adrPct_simple'], 'commPct': parsed['commPct_simple']}

    # Single key-level ladder (Phase 1): every module reads levels from
    # here. Legacy analysis.levels is derived from ladder sources with
    # identical values for older template paths; it is not a second
    # independently computed level set.
    # Phase 1: prev-day TX volume profile from TAIFEX tick file
    # (failure-safe; unavailable -> ladder simply lacks 量價 levels).
    volume_profile=ensure_tx_volume_profile(
        _t0_iso_date(parsed['meta'].get('t0_date')))
    # Phase 2: multi-timeframe structure evidence from the same cache
    # (after profile maintenance so today's bars are present).
    mtf_structure=build_mtf_structure(
        _t0_iso_date(parsed['meta'].get('t0_date')))
    level_ladder=build_level_ladder(parsed, tech,
                                    volume_profile=volume_profile,
                                    mtf_structure=mtf_structure)
    _ladder_sources={}
    for _entry in level_ladder['levels']+level_ladder['far_levels']:
        for _src in _entry['sources']:
            _ladder_sources.setdefault(_src['kind'],_src['price'])
    key_levels=[]
    if 'prev_high' in _ladder_sources:
        key_levels.append({'t':"當日高點", 'v': int(_ladder_sources['prev_high']), 'type':"R"})
    if 'pivot' in _ladder_sources:
        key_levels.append({'t':"P 樞紐", 'v': int(_ladder_sources['pivot']), 'type':"P"})
    if 'prev_low' in _ladder_sources:
        key_levels.append({'t':"當日低點", 'v': int(_ladder_sources['prev_low']), 'type':"S"})
    if 'put_wall' in _ladder_sources:
        key_levels.append({'t':f"Put Wall {int(_ladder_sources['put_wall'])//1000}K", 'v': int(_ladder_sources['put_wall']), 'type':"W"})
    if 'flip' in _ladder_sources:
        key_levels.append({'t':f"Flip {int(_ladder_sources['flip'])//1000}K", 'v': int(_ladder_sources['flip']), 'type':"F"})

    # Phase 3: multi-day series from committed reports (parse ~0.3s for
    # the full archive; window 20 sessions) + settlement countdown.
    institutional_series=build_institutional_series(
        parsed['meta'].get('t0_date'), current_parsed=parsed)
    settlement_info=build_settlement_info(
        parsed, parsed['meta'].get('t0_date'), anchor=level_ladder.get('anchor'))

    trade_plan=build_trade_plan(parsed, analyzer, level_ladder,
                                institutional_series, settlement_info)
    # Phase 5 forward review loop: archive + settle. Failure-safe by
    # contract — the dashboard build must never break on archive I/O.
    try:
        plan_review=update_plan_archive(parsed, trade_plan, ladder=level_ladder,
                                       mtf=mtf_structure)
    except Exception as e:
        print(f"[V9-17F] plan review unavailable, build continues: {e}")
        plan_review={'status':'unavailable',
                     'note':f'計畫覆盤 unavailable（{type(e).__name__}），不影響計畫本身',
                     'total':0,'settled':0,'pending':0,'recent':[],
                     'stats_by_bucket':{},'stats_by_night':{},'key_level_stats':None,
                     'caveat':_PLAN_REVIEW_CAVEAT}

    final={
        'meta': {
            'version': 'v9-pro-17F',
            'skill': 'daily-premarket-analysis-v9-pro',
            'date': parsed['meta']['t0_date'] or args_date_str,
            'report_date': parsed['meta']['report_date'],
            'generated_at': parsed['meta']['generated_at'] or datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'timezone': 'Asia/Taipei',
            'template': 'pure-react + window.DASHBOARD_DATA',
            'no_sample_data': True,
            'factors': f"17F; active={analyzer.factor_quality.get('active_count',0)}/17",
            'db_mode': db_status.get('mode','no-db'),
            'db_rows': db_status.get('rows',0),
            'output_path_rule': 'dashboards/ 唯一',
            'data_quality_warning_count': len(parsed['meta'].get('data_quality_warnings',[])),
            'data_quality_warnings': parsed['meta'].get('data_quality_warnings',[])
        },
        'spot': {
            'close': spot['close'], 'diff': spot['diff'], 'pct': spot['pct'], 'open': spot['open'], 'high': spot['high'], 'low': spot['low'],
            'vol': spot['vol'], 'vol_str': f"{spot['vol']}億", 'up': spot['up'], 'down': spot['down'], 'flat': spot['flat'], 'limit_up': spot['limit_up'], 'limit_down': spot['limit_down'],
            'otc': {'up': spot['otc_up'], 'down': spot['otc_down'], 'flat': spot['otc_flat'], 'limit_up': spot['otc_limit_up'], 'limit_down': spot['otc_limit_down']},
            'spot5': spot5, 'spot5Dates': spot5Dates
        },
        'institutional': {'all': parsed['inst']['all'], 'foreign': parsed['inst']['foreign'], 'trust': parsed['inst']['trust'], 'dealer': parsed['inst']['dealer']},
        'margin': {'finance': parsed['margin']['finance'], 'finance_diff': parsed['margin']['finance_diff'], 'short': parsed['margin']['short'], 'ratio': parsed['margin']['ratio'], 'ratio_status': parsed['margin']['ratio_status'], 'ratio_source': parsed['margin']['ratio_source'], 'ratio_source_name': parsed['margin']['ratio_source_name'], 'ratio_source_date': parsed['margin']['ratio_source_date'], 'ratio_is_t0': parsed['margin']['ratio_is_t0'], 'sbl': parsed['margin']['sbl'], 'borrow': (f"{int(parsed['margin']['sbl']):,}張" if parsed['margin']['sbl'] is not None else "unavailable"), 'borrowedSell': parsed['margin']['borrowed_sell'], 'borrowedSellDiff': parsed['margin']['borrowed_sell_diff'], 'borrowedSellDiffScope': parsed['margin']['borrowed_sell_diff_scope'], 'borrowedSellListed': parsed['margin']['borrowed_sell_listed'], 'borrowedSellOtc': parsed['margin']['borrowed_sell_otc'], 'borrowedSellDiffListed': parsed['margin']['borrowed_sell_diff_listed'], 'borrowedSellDiffOtc': parsed['margin']['borrowed_sell_diff_otc']},
        'turnover': parsed['turnover'],
        'tx': parsed['tx'],
        'futures': parsed['futures'],
        'options': {
            'callVol': parsed['options']['callVol'], 'callOi': parsed['options']['callOi'], 'putVol': parsed['options']['putVol'], 'putOi': parsed['options']['putOi'],
            'pcr': parsed['options']['pcr'], 'callWall': parsed['options']['callWall'], 'putWall': parsed['options']['putWall'], 'gammaWall': parsed['options']['gammaWall'], 'flip': parsed['options']['flip'], 'flipDate': parsed['options']['flipDate'], 'flipSource': parsed['options']['flipSource'], 'flipStatus': parsed['options']['flipStatus'], 'referenceFlip': parsed['options']['referenceFlip'], 'referenceFlipDate': parsed['options']['referenceFlipDate'], 'referenceFlipSource': parsed['options']['referenceFlipSource'], 'extendedFlip': parsed['options']['extendedFlip'], 'maxPain': parsed['options']['maxPain'],
            'netGex1pct': parsed['options']['netGex1pct'], 'grossGex1pct': parsed['options']['grossGex1pct'], 'gexLevels': parsed['options']['gexLevels'], 'gexDate': parsed['options']['gexDate'], 'gexStatus': parsed['options']['gexStatus'],
            'callOiDist': parsed['options']['callOiDist'], 'putOiDist': parsed['options']['putOiDist'], 'instOpt': parsed['options']['instOpt'],
            'instOptForce': parsed['options']['instOptForce'], 'instOptForceAnalysis': parsed['options']['instOptForceAnalysis'], 'top10Call': parsed['options']['top10Call'], 'top10Put': parsed['options']['top10Put'], 'top10ChangeNote': parsed['options'].get('top10ChangeNote'), 'expiryCode': parsed['options'].get('expiry_code'), 'gammaExpiryDate': parsed['options'].get('gamma_expiry_date')
        },
        'markets': markets, 'marketPct': marketPct,
        'technical': {'rsi': tech.get('rsi'), 'macd': tech.get('macd'), 'macd_signal': tech.get('macd_signal'), 'macd_hist': tech.get('macd_hist'), 'k': tech.get('k'), 'd': tech.get('d'), 'source': tech.get('source'), 'valid': tech.get('valid'), 'latest_date': tech.get('latest_date'), 'dates': tech.get('dates',[])[-30:], 'closes': tech.get('closes',[])[-30:], 'highs': tech.get('highs',[])[-30:], 'lows': tech.get('lows',[])[-30:], 'volumes': tech.get('volumes',[])[-30:], 'volume_ratio': tech.get('volume_ratio')},
        'analysis': {
            'bias': bias, 'bias_score': bias, 'factors': factors, 'weights': weights,
            'factor_details': analyzer.factor_details, 'factor_quality': analyzer.factor_quality,
            'regime': analyzer.gen_bias_card()['regime'], 'factor_str': analyzer.gen_bias_card()['factor_str'],
            'look': analyzer.gen_bias_card()['look'], 'compass': analyzer.gen_bias_card()['compass'], 'target': analyzer.gen_bias_card()['target'],
            'trade_plan': trade_plan,
            'data_freshness': build_data_freshness(
                parsed, tech, analyzer, volume_profile, mtf_structure,
                trade_plan),
            'plan_review': plan_review,
            'level_ladder': level_ladder,
            'volume_profile': volume_profile,
            'mtf_structure': mtf_structure,
            'institutional_series': institutional_series,
            'settlement': settlement_info,
            'cards': cards_41,
            'cards_41_count': len(cards_41),  # Legacy alias: internal narrative card count, not visible block count.
            'analysis_card_count': len(cards_41),
            'visible_block_count': len(cards_41),  # Phase 2: honest narrative-card count (was hardcoded 42).
            'correlation': calculate_historical_correlation(as_of_date=parsed['meta']['t0_date']),
            'levels': key_levels,
            'historical': historical,
            'db_status': db_status
        },
        'news': parsed['news'], 'news_status': parsed.get('news_status', 'ok' if parsed['news'] else 'upstream_none'),
        'data_source': f"DATA_REPORT {parsed['meta']['t0_date']} + technical_history={tech.get('source','none')} (T0 filtered) + historical_learning=SQLite {db_status.get('mode','no-db')}"
    }
    return final

def run_17f_self_tests():
    """Fast offline tests; no network calls, report files, or SQLite writes."""
    import traceback
    # Pin the trading calendar offline: history label/ingestion gates must
    # not fetch the TWSE calendar during self-test. 2026-10-26 (Mon) and
    # 2026-12-25 (Fri) are TWSE closures; fixture dates below are trading
    # days adjacent to each other under this calendar.
    global _CALENDAR_CLOSED_OVERRIDE
    _saved_calendar_override=_CALENDAR_CLOSED_OVERRIDE
    _CALENDAR_CLOSED_OVERRIDE={2026: {"2026-10-26", "2026-12-25"}}
    try:
        clean_warnings=validate_data_report_consistency(
            {'open':100,'high':110,'low':90,'close':105},
            {'foreign':10,'trust':5,'dealer':-2,'all':13},
            {'listed':100,'otc':20,'total':120},
            {'day':{'o':100,'h':110,'l':90,'c':105,'basis':0}},
            {'callOi':100,'putOi':50,'pcr':0.5}
        )
        assert clean_warnings==[]
        conflict_warnings=validate_data_report_consistency(
            {'open':100,'high':95,'low':90,'close':105},
            {'foreign':10,'trust':5,'dealer':-2,'all':99},
            {'listed':100,'otc':20,'total':999},
            {'day':{'o':100,'h':110,'l':90,'c':105,'basis':99}},
            {'callOi':100,'putOi':50,'pcr':0.9}
        )
        assert len(conflict_warnings)>=5
        sample_tables=parse_markdown_tables("""### sample
| 項目 | 口數 |
|---|---|
| Call | 10 |

| 項目 | 口數 |
|---|---|
| Put | 20 |
""")
        assert len(sample_tables)==2 and sample_tables[0][0][0]=="Call" and sample_tables[1][0][0]=="Put"
        # T0 freshness and SBL table parser regressions.
        assert _history_matches_t0([{'date':'2026-11-20'},{'date':'2026-11-23'}],'20261123')
        assert not _history_matches_t0([{'date':'2026-11-19'},{'date':'2026-11-20'}],'20261123')
        assert not _history_matches_t0([{'date':'2026-11-23'}],'20261124')
        sbl_fixture="""### 5. 借券資料
| 項目 | 數值 | 單位 | 資料來源 |
|---|---|---|---|
| 整體市場借券餘額 | 34,590,832 | 張 | TWSE |
| 項目 | 上市 | 上櫃 | 兩者合計 | 單位 |
|---|---:|---:|---:|---|
| 借券賣出餘額 | 18,440,868.343 | 2,142,041.563 | 20,582,909.906 | 張 |
| 借券賣出增減 | -51,166.5 | -9,003.564 | -60,170.064 | 張 |
### 6. 市場成交結構
"""
        assert _extract_section_table_value(sbl_fixture,"### 5. 借券資料","整體市場借券餘額",expected_unit="張")==34590832.0
        assert _extract_wide_section_table_value(sbl_fixture,"### 5. 借券資料","借券賣出餘額","兩者合計")==20582909.906
        assert _extract_wide_section_table_value(sbl_fixture,"### 5. 借券資料","借券賣出增減","兩者合計")==-60170.064
        assert _extract_wide_section_table_value(sbl_fixture,"### 5. 借券資料","借券賣出餘額","上市")==18440868.343
        _repo_root = str(pathlib.Path(__file__).resolve().parent.parent)
        if _repo_root not in sys.path:
            sys.path.insert(0, _repo_root)
        from src.sources.us_market import _apply_asia_freshness
        asia_source_fixture=[
            ("日經225",{"price":38600,"change":100,"pct":0.3,"date":"2026-11-23","ok":True}),
            ("香港恆生",{"price":26000,"change":200,"pct":0.8,"date":"2026-11-20","ok":True}),
        ]
        _apply_asia_freshness(asia_source_fixture,"2026-11-23")
        assert asia_source_fixture[0][1]["price"]==38600
        assert asia_source_fixture[1][1]["price"] is None and asia_source_fixture[1][1]["stale"] is True
        asia_fixture=[
            ["香港恆生","^HSI","26000","200","0.8","2026-11-20","","Asia/Hong_Kong","Yahoo Finance Chart API"],
            ["日經225","^N225","38600","","","2026-11-23","","Asia/Tokyo","Yahoo Finance Chart API"],
        ]
        asia_warnings=_apply_asia_freshness_to_report_rows(asia_fixture,"2026-11-23")
        assert len(asia_warnings)==1 and "香港恆生" in asia_warnings[0]
        assert asia_fixture[0][2:5]==["unavailable","unavailable","unavailable"]
        assert asia_fixture[1][2]=="38600"
        night_fixture="| 夜盤價格相對日盤收盤的變化 | +3,253 | 點 |"
        assert re.search(r"夜盤價格相對日盤收盤的變化\s*\|\s*([-+0-9,.]+)\s*\|",night_fixture).group(1)=="+3,253"
        # Institutional futures OI totals require all three finite source values.
        assert calculate_institutional_oi_total([100,-20,5])==85
        assert calculate_institutional_oi_total([0,0,0])==0
        assert calculate_institutional_oi_total([None,0,0]) is None
        assert calculate_institutional_oi_total([100,None,-5]) is None
        assert calculate_institutional_oi_total([100,float("nan"),-5]) is None
        assert "三法人合計停用" in classify_futures_oi([100,None,-5])[0]
        assert "合計為 0" in classify_futures_oi([0,0,0])[0]
        partial_turnover_warnings=validate_data_report_consistency(
            {'open':100,'high':110,'low':90,'close':105},
            {'foreign':10,'trust':5,'dealer':-2,'all':13},
            {'listed':None,'otc':20,'total':120},
            {'day':{'o':100,'h':110,'l':90,'c':105,'basis':0}},
            {'callOi':100,'putOi':50,'pcr':0.5}
        )
        assert partial_turnover_warnings==[]
        mr_self=parse_margin_ratio_provenance("| 融資維持率 | 171.747 | % | TWSE 上市自建估算（資料日期：2026-10-30；估值 1,238 檔） |", "2026-10-30")
        assert mr_self["status"]=="estimated_t0" and mr_self["source"]=="twse_self_built" and mr_self["source_date"]=="2026-10-30" and mr_self["is_t0"] is True
        mr_blave=parse_margin_ratio_provenance("| 融資維持率 | 171.75 | % | Blave 上市市場融資維持率估算（資料日期：2026-10-30） |", "2026-10-30")
        assert mr_blave["status"]=="estimated_t0" and mr_blave["source"]=="blave" and mr_blave["source_date"]=="2026-10-30" and mr_blave["is_t0"] is True
        mr_manual=parse_margin_ratio_provenance("| 融資維持率 | 172.10 | % | 人工輸入（MANUAL_LISTED_MARGIN_RATIO；資料日期：2026-10-30） |", "2026-10-30")
        assert mr_manual["status"]=="estimated_t0" and mr_manual["source"]=="manual_input" and mr_manual["source_date"]=="2026-10-30" and mr_manual["is_t0"] is True
        mr_t0=parse_margin_ratio_provenance("| 融資維持率 | 178.40 | % | stockintelli 大盤融資維持率 (民間估算；官方無每日序列) |", "2026-10-29")
        assert mr_t0["status"]=="estimated_t0" and mr_t0["source"]=="stockintelli" and mr_t0["source_date"]=="2026-10-29" and mr_t0["is_t0"] is True
        mr_prev=parse_margin_ratio_provenance("| 融資維持率 | 178.40 | % | 前值遞補 (DATA 2026-10-29；當日三源皆失敗；民間估算) |", "2026-10-30")
        assert mr_prev["status"]=="previous_report_fallback" and mr_prev["source_date"]=="2026-10-29" and mr_prev["is_t0"] is False
        mr_stale=parse_margin_ratio_provenance("| 融資維持率 | 178.40 | % | wantgoo 大盤融資維持率 (資料日期 2026-10-27；民間估算) |", "2026-10-29")
        assert mr_stale["status"]=="estimated_stale" and mr_stale["source"]=="wantgoo" and mr_stale["source_date"]=="2026-10-27"
        mr_none=parse_margin_ratio_provenance("| 融資維持率 | unavailable | % | unavailable（Blave、同 T0 人工輸入皆不可用） |", "2026-10-29")
        assert mr_none["status"]=="unavailable" and mr_none["ratio"] is None and mr_none["source"]=="unavailable"
        closes=[100.0+i for i in range(25)]
        parsed={
            'spot':{'close':125.0,'pct':1.5,'up':800,'down':300,'vol':5000,'volume_ratio':1.3},
            'inst':{'foreign':350.0,'trust':80.0,'dealer':10.0,'all':440.0},
            'tx':{'day':{'basis':30.0,'prem':0.1,'pct':1.0},'night':{'pct':0.8,'l':124.0,'h':128.0}},
            'options':{'putWall':120.0,'callWall':130.0,'gammaWall':128.0,'flip':122.0,'maxPain':125.0,'pcr':0.9,'netGex1pct':1.2},
            'futures':{'foreign_oi':60000},
            'usPct_full':[{'l':'SOX','v':3.0},{'l':'VIX','v':-1.0,'close':14.0}],
            'adrPct_full':[{'l':'TSM ADR','v':2.5}],
            'yieldPct_full':[{'l':'US 10Y','v':-0.06}]
        }
        tech={'rsi':65.0,'macd':1.0,'macd_hist':2.0,'closes':closes,'valid':True}
        baseline=V9Analyzer(parsed,tech)
        baseline.calculate_bias()
        analyzer=V9Analyzer(parsed,tech)
        bias,_,weights=analyzer.calculate_bias({'spot_trend':0.7})
        assert weights['spot_trend']>baseline.weights['spot_trend']
        assert len(analyzer.factor_details)==17
        assert analyzer.factor_quality['active_count']==16
        assert abs(sum(weights.values())-100.0)<1e-5
        assert 0<=bias<=100
        assert analyzer.factor_quality['base_weight_total']==104
        assert analyzer.factor_quality['base_weight_unit']=='relative_points'
        assert analyzer.factor_quality['weight_normalization']=='active_factors_rescaled_to_100_percent'
        assert abs(analyzer.factor_quality['effective_weight_total']-100.0)<1e-5

        sparse={**parsed,'options':{**parsed['options'],'gex':None},'spot':{**parsed['spot'],'volume_ratio':None},
                'adrPct_full':[],'yieldPct_full':[],'usPct_full':[{'l':'SOX','v':None},{'l':'VIX','v':None,'close':None}]}
        sparse_analyzer=V9Analyzer(sparse,{'rsi':None,'macd_hist':None,'closes':[]})
        sparse_bias,_,sparse_weights=sparse_analyzer.calculate_bias()
        assert sparse_analyzer.factor_quality['active_count']<17
        assert abs(sum(sparse_weights.values())-100.0)<1e-5
        assert 0<=sparse_bias<=100
        full_quality_summary=build_factor_quality_summary(analyzer)
        assert "17F有效16/17" in full_quality_summary
        assert "有效權重100.0%" in full_quality_summary
        assert "17因子共振" not in full_quality_summary
        sparse_quality_summary=build_factor_quality_summary(sparse_analyzer)
        assert f"17F有效{sparse_analyzer.factor_quality['active_count']}/17" in sparse_quality_summary
        assert "缺值" in sparse_quality_summary or "有值停用" in sparse_quality_summary
        db_partial_text=build_history_status_text(None,{'exists':True,'rows':3,'filled':1,'mode':'db'})
        assert "SQLite已啟用" in db_partial_text and "有效歷史樣本1/3" in db_partial_text
        assert "無DB模式" not in db_partial_text
        no_db_text=build_history_status_text(None,{'exists':False,'rows':0,'filled':0,'mode':'no-db'})
        assert "SQLite不可用" in no_db_text

        empty={'spot':{},'inst':{},'tx':{'day':{},'night':{}},'options':{},'futures':{},
               'usPct_full':[],'adrPct_full':[],'yieldPct_full':[]}
        empty_analyzer=V9Analyzer(empty,{})
        empty_bias,_,empty_weights=empty_analyzer.calculate_bias()
        assert empty_bias==50
        assert empty_analyzer.factor_quality['active_count']==0
        assert sum(empty_weights.values())==0
        assert empty_analyzer.factor_quality['confidence']=='insufficient'
        assert empty_analyzer.factor_quality['bias_reliable'] is False
        assert empty_analyzer.factor_quality['score_status']=='no_valid_factors_neutral_fallback'
        empty_spot_card=empty_analyzer.analyze_spot()
        assert "RSI unavailable" in empty_spot_card["look"]
        assert "MACD unavailable" in empty_spot_card["look"]
        assert "Put Wall unavailable" in empty_spot_card["target"]
        assert "None" not in str(empty_spot_card)
        # SQLite date attribution must follow explicit T0, not the runner's current date.
        with tempfile.TemporaryDirectory() as tmp:
            test_db=str(pathlib.Path(tmp)/"t0-test.db")
            assert save_today_to_db(49,{'spot_close':90.0},{},'20261027',test_db)
            assert save_today_to_db(50,{'spot_close':95.0},{},'20261028',test_db)
            assert update_next_day_pct('20261028',95.0,test_db)
            assert update_next_day_pct('20261029',100.0,test_db)
            assert save_today_to_db(51,{'spot_close':100.0},{},'20261029',test_db)
            conn=sqlite3.connect(test_db)
            rows=conn.execute("SELECT date,spot_close,next_day_pct FROM v9_pro_history ORDER BY date").fetchall()
            assert rows[0][0]=='2026-10-27'
            assert abs(rows[0][2]-(95.0-90.0)/90.0*100)<1e-6
            assert rows[1][0]=='2026-10-28'
            assert abs(rows[1][2]-(100.0-95.0)/95.0*100)<1e-6
            # Simulate an already-labeled latest prior row while an older row
            # remains unlabeled. Current T0 must not leapfrog to the older row.
            conn.execute("UPDATE v9_pro_history SET next_day_pct=1.0 WHERE date='2026-10-29'")
            conn.commit(); conn.close()
            assert update_next_day_pct('20261030',110.0,test_db) is False
            conn=sqlite3.connect(test_db)
            after=conn.execute("SELECT date,spot_close,next_day_pct FROM v9_pro_history ORDER BY date").fetchall()
            conn.close()
            assert after[0][0]=='2026-10-27' and after[0][2] is not None
            assert after[1][0]=='2026-10-28' and after[1][2] is not None
            assert after[2][0]=='2026-10-29' and after[2][2]==1.0
        # V9 is the only supported history schema; init_db must not create V8 tables.
        with tempfile.TemporaryDirectory() as tmp:
            v9_db=str(pathlib.Path(tmp)/"v9-only.db")
            v9_conn=init_db(v9_db)
            assert v9_conn is not None
            table_names={row[0] for row in v9_conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()}
            v9_columns={row[1] for row in v9_conn.execute("PRAGMA table_info(v9_pro_history)").fetchall()}
            v9_conn.close()
            required_columns={'date','bias','spot_close','spot_pct','foreign_spot','next_day_pct','factor_wins','created_at'}
            assert 'v9_pro_history' in table_names
            assert 'factor_performance' not in table_names
            assert 'v8_pro_history' not in table_names
            assert required_columns <= v9_columns
        with tempfile.TemporaryDirectory() as tmp:
            invalid_db=str(pathlib.Path(tmp)/"invalid-schema.db")
            conn=sqlite3.connect(invalid_db)
            conn.execute("CREATE TABLE v9_pro_history (bias INTEGER, spot_close REAL)")
            conn.commit(); conn.close()
            assert init_db(invalid_db) is None
        # Correlation is pairwise and advisory: sparse history must never block output.
        # DASHBOARD_UNIT_MAP block 41: fewer than 5 complete samples produce
        # no matrix at all (no fabricated 8x8 placeholder, no 2-point
        # correlation of exactly 1.0). Only complete rows count.
        with tempfile.TemporaryDirectory() as tmp:
            corr_db=str(pathlib.Path(tmp)/"correlation.db")
            corr_conn=init_db(corr_db)
            assert corr_conn is not None
            for day in (1, 2):
                corr_conn.execute(
                    "INSERT INTO v9_pro_history (date,spot_pct,foreign_spot,foreign_fut,pcr,vix,rsi,k,d) VALUES (?,?,?,?,?,?,?,?,?)",
                    (f"2026-10-{day:02d}",day,day*10,day*100,0.5+day/100,15+day,30+day,20+day,25+day)
                )
            corr_conn.commit(); corr_conn.close()
            sparse=calculate_historical_correlation(corr_db)
            assert sparse["matrix"] == [] and sparse["labels"] == []
            assert "2/5" in sparse["desc"] and "累積中" in sparse["desc"]
            empty_db=str(pathlib.Path(tmp)/"empty.db")
            empty=calculate_historical_correlation(empty_db)
            assert empty["matrix"] == [] and empty["labels"] == [] and "0/5" in empty["desc"] and "累積中" in empty["desc"]
            # Five complete rows reach the threshold: a real 8x8 matrix.
            conn=sqlite3.connect(corr_db)
            for day in (3, 4, 5):
                conn.execute(
                    "INSERT INTO v9_pro_history (date,spot_pct,foreign_spot,foreign_fut,pcr,vix,rsi,k,d) VALUES (?,?,?,?,?,?,?,?,?)",
                    (f"2026-10-{day:02d}",day,day*10,day*100,0.5+day/100,15+day,30+day,20+day,25+day)
                )
            conn.commit(); conn.close()
            full=calculate_historical_correlation(corr_db)
            assert len(full["matrix"]) == 8 and all(len(row) == 8 for row in full["matrix"])
            assert full["matrix"][0][1] == 1.0
            assert full["sample_counts"][0][1] == 5
            assert "樣本有限" in full["desc"]
            # An incomplete row only affects pairs involving its present fields.
            conn=sqlite3.connect(corr_db)
            conn.execute("INSERT INTO v9_pro_history (date,spot_pct,foreign_spot) VALUES (?,?,?)",
                         ("2026-10-06",6,60))
            conn.commit(); conn.close()
            pairwise=calculate_historical_correlation(corr_db)
            assert pairwise["sample_counts"][0][1] == 6
            assert pairwise["sample_counts"][0][3] == 5
            assert pairwise["matrix"][0][3] == 1.0
            assert calculate_historical_correlation(corr_db,lookback=500)["sample_counts"][0][1] <= 60
        # P0 hardcoded narratives (2026-12-11): 主力三市透視 compass/target and the
        # 夜盤基準 label must follow the actual three-market signs, not fixed
        # strings. build_41_cards needs the full parsed shape; vary only the
        # three market flows and assert the sentences flip with them.
        import copy as _copy
        def _three_market_parsed(foreign, foreign_day, option_foreign_day):
            return {
                'meta': {'data_quality_warnings': []},
                'spot': {'close': 38880.12, 'pct': 0.64, 'up': 853, 'down': 145,
                         'vol': 6063.7, 'open': 39108.59, 'high': 39600.83, 'low': 38738.29},
                'inst': {'foreign': foreign, 'trust': 18.4, 'dealer': -4.6, 'all': -69.1},
                'tx': {'day': {'o': 39638.0, 'h': 39736.0, 'l': 38668.0, 'c': 38930.0,
                               'diff': 306.0, 'pct': 0.79, 'vol': 61374.0, 'basis': 49.88, 'prem': 0.13},
                       'night': {'o': 39017.0, 'h': 39433.0, 'l': 37650.0, 'c': 37695.0,
                                 'diff': -1273.0, 'pct': -3.27, 'vol': 55421.0, 'change': -1235.0}},
                'options': {'putWall': 37000.0, 'callWall': 42000.0, 'gammaWall': 38100.0,
                            'flip': 37559.28, 'maxPain': 38150.0, 'pcr': 0.39,
                            'netGex1pct': 4454267000.6, 'grossGex1pct': 10782214178.7,
                            'callOi': 72031.0, 'putOi': 28331.0, 'callVol': 145209.0, 'putVol': 122896.0,
                            'instOpt': [['外資', '', '', option_foreign_day, '', '', -3303],
                                        ['投信', '', '', -3014, '', '', 0],
                                        ['自營商', '', '', 1799, '', '', -2910]]},
                'futures': {'foreign_oi': -100001.0, 'trust_oi': 99181.0, 'dealer_oi': -2287.0,
                            'institutional_oi_total': -3107.0, 'top10': 16146.0,
                            'foreign_day': foreign_day, 'foreign_night': 1606.0},
                'usPct_full': [{'l': 'SOX', 'v': -4.69}, {'l': 'VIX', 'v': 26.53, 'close': 26.23}],
                'adrPct_full': [{'l': '台積電 ADR', 'v': -5.03}],
                'yieldPct_full': [{'l': '美國 10 年期殖利率', 'v': -0.01}],
                'fxPct_full': [], 'commPct_full': [], 'asiaPct_full': [], 'futPct_full': [],
                'news': [{'t': '測試新聞標題', 's': '來源摘要文字測試用'}],
            }
        _tech3 = {'rsi': 42.09, 'macd': -1051.45, 'macd_signal': -1165.67,
                  'macd_hist': 114.21, 'k': 28.15, 'd': 44.55,
                  'closes': [100.0 + i for i in range(25)], 'valid': True}
        def _three_market_cards(foreign, foreign_day, option_foreign_day):
            p3 = _three_market_parsed(foreign, foreign_day, option_foreign_day)
            an3 = V9Analyzer(_copy.deepcopy(p3), _tech3)
            an3.calculate_bias()
            return build_41_cards(an3, _copy.deepcopy(p3), None,
                                  {'exists': True, 'rows': 46, 'filled': 1, 'mode': 'db'})
        # 20261210 shape: spot -83, futures day -2,540, options day +385 (分歧).
        neg = _three_market_cards(-83.0, -2540.0, 385.0)
        assert "期貨流量偏空" in neg['主力三市透視']['compass']
        assert "期貨流量偏多" not in neg['主力三市透視']['compass']
        assert "不因期貨單日淨賣超恐慌追空" in neg['主力三市透視']['target']
        assert "淨買超追多" not in neg['主力三市透視']['target']
        assert "三市場方向分歧" in neg['主力三市透視']['compass']
        assert "夜盤-3.27%（相對前結算）" in neg['台指期 日夜']['look']
        assert "夜盤漲跌幅 -3.27%（相對前結算）" in neg['台指期 日夜']['compass']
        # All-positive shape: spot +50, futures day +3,000, options day +500 (一致偏多).
        pos = _three_market_cards(50.0, 3000.0, 500.0)
        assert "期貨流量偏多" in pos['主力三市透視']['compass']
        assert "期貨流量偏空" not in pos['主力三市透視']['compass']
        assert "不因期貨單日淨買超追多" in pos['主力三市透視']['target']
        assert "淨賣超恐慌追空" not in pos['主力三市透視']['target']
        assert "三市場一致偏多" in pos['主力三市透視']['compass']
        # All-negative shape: spot -50, futures day -3,000, options day -500 (一致偏空).
        allneg = _three_market_cards(-50.0, -3000.0, -500.0)
        assert "三市場一致偏空" in allneg['主力三市透視']['compass']
        assert "期貨流量偏空" in allneg['主力三市透視']['compass']
        assert "不因期貨單日淨賣超恐慌追空" in allneg['主力三市透視']['target']
        # Missing futures flow: no direction may be asserted.
        missing = _three_market_cards(-83.0, None, 385.0)
        assert "期貨流量偏多" not in missing['主力三市透視']['compass']
        assert "期貨流量偏空" not in missing['主力三市透視']['compass']
        assert "期貨流量未見方向" in missing['主力三市透視']['compass']
        # Step 3 Item F: 主力意圖解碼 compass must follow the same three-market
        # alignment (it used to hardcode 方向分歧 even when all three agreed).
        assert "方向分歧" in neg['主力意圖解碼']['compass']
        assert "方向一致" not in neg['主力意圖解碼']['compass']
        assert "流量分歧／意圖未明" in neg['主力意圖解碼']['target']
        assert "方向一致，同向偏多" in pos['主力意圖解碼']['compass']
        assert "方向分歧" not in pos['主力意圖解碼']['compass']
        assert "流量同向、意圖未明" in pos['主力意圖解碼']['target']
        assert "方向一致，同向偏空" in allneg['主力意圖解碼']['compass']
        assert "流量同向、意圖未明" in allneg['主力意圖解碼']['target']
        assert "方向未能完整確認" in missing['主力意圖解碼']['compass']
        assert "方向分歧" not in missing['主力意圖解碼']['compass']
        assert "方向未明" in missing['主力意圖解碼']['target']
        # Step 2 Fix B: the US 10Y yield lookup must match the real report
        # label '美國 10 年期殖利率' (space between 10 and 年期) as well as
        # 'US 10Y'; other tenors must not match.
        assert _is_10y_yield_label('美國 10 年期殖利率') is True
        assert _is_10y_yield_label('美國 10Y 殖利率') is True
        assert _is_10y_yield_label('US 10Y') is True
        assert _is_10y_yield_label('美國 2 年期殖利率') is False
        assert _is_10y_yield_label('美國 20 年期殖利率') is False
        assert _is_10y_yield_label('美國 30 年期殖利率') is False
        assert _is_10y_yield_label(None) is False
        # Real 20261210 label shape: the yield factor must be ACTIVE (it was
        # disabled by the label mismatch). -0.01pp is below the ±0.05pp
        # threshold, so score 0.0 and contribution 0.0 — live, but no Bias
        # move from yield today.
        yield_parsed = _three_market_parsed(-83.0, -2540.0, 385.0)
        yield_analyzer = V9Analyzer(_copy.deepcopy(yield_parsed), _tech3)
        yield_analyzer.calculate_bias()
        yield_factor = next(f for f in yield_analyzer.factor_details if f['key'] == 'yield')
        assert yield_factor['status'] == 'active'
        assert yield_factor['raw_value'] == -0.01
        assert yield_factor['score'] == 0.0
        # A report with only the 2Y row leaves the yield factor disabled.
        no10y_parsed = _three_market_parsed(-83.0, -2540.0, 385.0)
        no10y_parsed['yieldPct_full'] = [{'l': '美國 2 年期殖利率', 'v': 0.0}]
        no10y_analyzer = V9Analyzer(_copy.deepcopy(no10y_parsed), _tech3)
        no10y_analyzer.calculate_bias()
        assert next(f for f in no10y_analyzer.factor_details if f['key'] == 'yield')['status'] == 'disabled'
        # A large 10Y move scores: +0.06pp -> -0.5 (risk), -0.06pp -> +0.5.
        up_parsed = _three_market_parsed(-83.0, -2540.0, 385.0)
        up_parsed['yieldPct_full'] = [{'l': '美國 10 年期殖利率', 'v': 0.06}]
        up_analyzer = V9Analyzer(_copy.deepcopy(up_parsed), _tech3)
        up_analyzer.calculate_bias()
        assert next(f for f in up_analyzer.factor_details if f['key'] == 'yield')['score'] == -0.5
        down_parsed = _three_market_parsed(-83.0, -2540.0, 385.0)
        down_parsed['yieldPct_full'] = [{'l': '美國 10 年期殖利率', 'v': -0.06}]
        down_analyzer = V9Analyzer(_copy.deepcopy(down_parsed), _tech3)
        down_analyzer.calculate_bias()
        assert next(f for f in down_analyzer.factor_details if f['key'] == 'yield')['score'] == 0.5
        # Step 2 Fix C: seeding must label next-day returns for adjacent
        # trading-day report pairs, so historical similarity (needs >=3
        # labeled rows) is live instead of filled=1. Fixture dates are
        # Tue-Fri trading days (2026-10-26 Mon is a TWSE closure).
        with tempfile.TemporaryDirectory() as tmp:
            label_db = str(pathlib.Path(tmp) / "label-test.db")
            label_conn = init_db(label_db)
            assert label_conn is not None
            for day, close in (("2026-10-27", 100.0), ("2026-10-28", 102.0),
                               ("2026-10-29", 101.0), ("2026-10-30", 105.0)):
                label_conn.execute(
                    "INSERT INTO v9_pro_history (date,spot_close) VALUES (?,?)", (day, close))
            label_conn.commit(); label_conn.close()
            labeled = label_seeded_next_day_returns(
                {"2026-10-27": 100.0, "2026-10-28": 102.0,
                 "2026-10-29": 101.0, "2026-10-30": 105.0}, label_db)
            assert labeled == 3
            label_conn = sqlite3.connect(label_db)
            label_rows = label_conn.execute(
                "SELECT date,next_day_pct FROM v9_pro_history ORDER BY date").fetchall()
            label_conn.close()
            assert abs(label_rows[0][1] - 2.0) < 1e-6
            assert abs(label_rows[1][1] - (101.0 - 102.0) / 102.0 * 100) < 1e-6
            assert abs(label_rows[2][1] - (105.0 - 101.0) / 101.0 * 100) < 1e-6
            assert label_rows[3][1] is None
        # Guard: seeding the real report set (small lookback, tech fetch
        # stubbed for offline determinism) yields filled >= 3, so the
        # similarity path is live. Lookback 6 (2026-11-24..12-10): the
        # 11-30 -> 12-10 pair spans a report gap and stays NULL under the
        # adjacency gate; the other four pairs are adjacent.
        with tempfile.TemporaryDirectory() as tmp:
            guard_db = str(pathlib.Path(tmp) / "guard-test.db")
            _orig_fetch = fetch_technical_indicators_with_fallback
            try:
                globals()['fetch_technical_indicators_with_fallback'] = lambda t0, **kw: {
                    'rsi': 50.0, 'macd': 0.0, 'macd_hist': 0.0, 'k': 50.0, 'd': 50.0,
                    'closes': [100.0 + i for i in range(25)], 'valid': True}
                seed_correlation_history_for_dashboard(
                    '20261210', db_path=guard_db, lookback=6)
            finally:
                globals()['fetch_technical_indicators_with_fallback'] = _orig_fetch
            guard_status = get_db_status(guard_db)
            assert guard_status['rows'] == 6 and guard_status['filled'] == 4, guard_status
        print("[17F SELF-TEST] PASS: full, sparse, empty-data, normalization, optimizer-before-score, T0-sqlite-date, v9-only-schema, invalid-schema-rejection, data-report-consistency, data-ui-05-correlation, yield-label, seeded-next-day-returns")
        _CALENDAR_CLOSED_OVERRIDE=_saved_calendar_override
        return 0
    except Exception:
        traceback.print_exc()
        _CALENDAR_CLOSED_OVERRIDE=_saved_calendar_override
        return 1

def label_seeded_next_day_returns(closes_by_date, db_path="dashboards/v9_pro_history.db"):
    """Label next_day_pct for seeded rows, adjacency-gated.

    closes_by_date: {ISO date: spot close} for the reports just seeded.
    A row gets (close[next] - close[row]) / close[row] * 100 only when
    'next' (the next report in the set) is the next TWSE trading day after
    the row. Across a report gap the row stays NULL — a multi-session
    return must not be mislabeled as next-day (the pre-2026-12-12
    definition). The latest row has no next report yet and stays NULL
    until a later build labels it via update_next_day_pct, under the same
    gate. Calendar unavailable -> nothing is labeled.
    Returns the number of rows labeled.
    """
    dates = sorted(closes_by_date)
    if len(dates) < 2:
        return 0
    conn = init_db(db_path)
    if not conn:
        return 0
    labeled = 0
    try:
        for current, nxt in zip(dates, dates[1:]):
            try:
                prev_close = float(closes_by_date[current])
                next_close = float(closes_by_date[nxt])
            except (TypeError, ValueError):
                continue
            if not (math.isfinite(prev_close) and math.isfinite(next_close)) or prev_close <= 0:
                continue
            allowed, reason = _next_day_label_gate(current, nxt)
            if not allowed:
                print(f"[CORRELATION SEED] next-day label skipped: {current} -> {nxt} {reason}; label stays NULL")
                continue
            next_pct = (next_close - prev_close) / prev_close * 100
            conn.execute("UPDATE v9_pro_history SET next_day_pct=? WHERE date=?", (next_pct, current))
            labeled += 1
        conn.commit()
    finally:
        conn.close()
    print(f"[CORRELATION SEED] Labeled next-day returns for {labeled} rows (of {len(dates)} seeded)")
    return labeled


def seed_correlation_history_for_dashboard(as_of_date, report_dir="data_reports", db_path="dashboards/v9_pro_history.db", lookback=60):
    """Seed the build-local V9 history DB from committed dated DATA_REPORTs before dashboard generation."""
    cutoff=_t0_iso_date(as_of_date)
    if not cutoff:
        raise ValueError(f"Invalid seed cutoff date: {as_of_date!r}")
    paths=sorted(pathlib.Path(report_dir).glob("DATA_REPORT_*.md"))
    selected=[]
    for path in paths:
        match=re.search(r"DATA_REPORT_(\d{8})\.md$",path.name)
        if not match:
            continue
        report_date=_t0_iso_date(match.group(1))
        if report_date and report_date<=cutoff:
            selected.append((report_date,path))
    # Non-trading-day ingestion guard: a report dated on a confirmed TWSE
    # closure must not become a history row. Filter before the lookback
    # slice so the window counts trading-day reports. Calendar unknown ->
    # keep the report (never silently drop data) and warn once.
    trading_selected=[]
    unknown_calendar=[]
    for report_date,path in selected:
        status=_is_trading_day_iso(report_date)
        if status is False:
            print(f"[CORRELATION SEED] skipped non-trading-day report {path.name} ({report_date})")
        else:
            if status is None:
                unknown_calendar.append(report_date)
            trading_selected.append((report_date,path))
    if unknown_calendar:
        print(f"[CORRELATION SEED] WARNING: trading calendar unavailable; "
              f"kept {len(unknown_calendar)} report(s) without non-trading-day check: {unknown_calendar}")
    # Suspect-duplicate guard (same pre-filter stage, before the lookback
    # slice): an unscheduled no-trade day is still a "trading day" on the
    # published calendar, so the guard above cannot catch its stale-close
    # duplicate report (2026-10-23 carries 10/22's close, O/H/L missing).
    # Compare each candidate against the previous KEPT report; see
    # _suspect_duplicate_spot for the rule (exact close + missing/identical
    # O/H/L; a legit flat-close day with a differing open is kept).
    # Consequence, accepted: with 10/23 skipped, 10/22's next seeded row
    # is 10/27 and the adjacency gate leaves 10/22's label NULL (calendar
    # prev_trading_day(10/27)=10/23) even though the true next-session
    # return was +0.12%. Honest missing beats a gap label; do not relax
    # the gate to accept it.
    parsed_by_date={}
    deduped_selected=[]
    previous_kept=None  # (report_date, spot dict)
    for report_date,path in trading_selected:
        parsed=parse_data_report(path)
        parsed_by_date[report_date]=parsed
        spot=parsed.get("spot") or {}
        if previous_kept is not None:
            suspect,evidence=_suspect_duplicate_spot(spot,previous_kept[1])
            if suspect:
                print(f"[CORRELATION SEED] skipped suspect duplicate report "
                      f"{path.name} ({report_date}, duplicates {previous_kept[0]}): {evidence}")
                continue
        deduped_selected.append((report_date,path))
        previous_kept=(report_date,spot)
    selected=deduped_selected[-max(1,min(60,int(lookback))):]
    if not selected:
        raise FileNotFoundError(f"No dated DATA_REPORTs found in {report_dir} up to {cutoff}")
    closes_by_date = {}
    for report_date,path in selected:
        parsed=parsed_by_date[report_date]
        actual=_t0_iso_date(parsed.get("meta",{}).get("t0_date"))
        if actual!=report_date:
            raise ValueError(f"DATA_REPORT date mismatch: {path} declares {actual}")
        closes_by_date[report_date]=parsed['spot']['close']
        # Single Yahoo attempt when seeding history: old seed dates are
        # deterministically insufficient in the range=3mo window, so
        # retries only delay the FinMind fallback (run #824: +81s).
        tech=fetch_technical_indicators_with_fallback(parsed["meta"]["t0_date"], yahoo_attempts=1)
        analyzer=V9Analyzer(parsed,tech)
        bias,_,_=analyzer.calculate_bias()
        corr_values = {
            "spot_pct": analyzer.signals.get("spot_pct"),
            "foreign_spot": analyzer.signals.get("foreign"),
            "foreign_fut": analyzer.signals.get("foreign_futures"),
            "pcr": analyzer.signals.get("pcr"),
            "vix": analyzer.signals.get("vix"),
            "rsi": tech.get("rsi"), "k": tech.get("k"), "d": tech.get("d")
        }
        print(f"[CORRELATION SEED] {report_date} eligibility fields: {corr_values}")
        # Replace any row created earlier in this same build; the normal daily path may have
        # stored an incomplete row before historical inputs were fully reconstructed.
        seed_conn=init_db(db_path)
        if not seed_conn:
            raise RuntimeError(f"Could not open correlation seed DB for {report_date}")
        seed_conn.execute("DELETE FROM v9_pro_history WHERE date=?", (report_date,))
        seed_conn.commit()
        seed_conn.close()
        if not save_today_to_db(bias,analyzer.signals,tech,report_date.replace("-",""),db_path):
            raise RuntimeError(f"Could not seed correlation history from {path}")
        print(f"[CORRELATION SEED] {report_date}: saved/verified")
    # Seed rows are inserted with next_day_pct NULL; label the
    # trading-day-adjacent pairs now, or filled stays 1 (only the main
    # build's update_next_day_pct labels a single latest prior row) and
    # historical similarity (needs >=3 labeled rows) never activates.
    # Pairs spanning a report gap stay NULL (adjacency gate).
    label_seeded_next_day_returns(closes_by_date, db_path)
    corr=calculate_historical_correlation(db_path,min_samples=30,lookback=lookback,as_of_date=cutoff)
    print(f"[CORRELATION SEED] Dashboard history: {corr['desc']}")
    return corr


def run_historical_correlation_replay(report_dir="data_reports", dates=None):
    """Replay real dated DATA_REPORTs into a temporary V9 DB and verify 0/5 -> 5/5 accumulation."""
    import tempfile
    dates = dates or ["20261027", "20261028", "20261029", "20261030", "20261102"]
    with tempfile.TemporaryDirectory(prefix="v9-correlation-replay-") as tmp:
        db_path=str(pathlib.Path(tmp)/"v9_pro_history.db")
        print("[CORRELATION REPLAY] Temporary DB only; production history is untouched.")
        for date in dates:
            report_path=pathlib.Path(report_dir)/f"DATA_REPORT_{date}.md"
            if not report_path.is_file():
                raise FileNotFoundError(f"Historical DATA_REPORT missing: {report_path}")
            parsed=parse_data_report(report_path)
            report_date=str(parsed.get("meta",{}).get("t0_date") or "").replace("-","")
            if report_date!=date:
                raise ValueError(f"Report date mismatch: requested {date}, report T0={report_date}")
            # Historical replay: same single-attempt rule as seeding.
            tech=fetch_technical_indicators_with_fallback(parsed["meta"]["t0_date"], yahoo_attempts=1)
            analyzer=V9Analyzer(parsed,tech)
            bias,_,_=analyzer.calculate_bias()
            if not save_today_to_db(bias,analyzer.signals,tech,date,db_path):
                raise RuntimeError(f"Could not save historical sample {date}")
            conn=sqlite3.connect(db_path)
            row=conn.execute(
                "SELECT correlation_eligible FROM v9_pro_history WHERE date=?",
                (datetime.strptime(date,"%Y%m%d").strftime("%Y-%m-%d"),)
            ).fetchone()
            eligible_count=conn.execute(
                "SELECT COUNT(*) FROM v9_pro_history WHERE correlation_eligible=1"
            ).fetchone()[0]
            conn.close()
            expected_count=dates.index(date)+1
            if not row or row[0]!=1 or eligible_count!=expected_count:
                raise AssertionError(f"Historical sample accumulation mismatch on {date}: eligible={row[0] if row else 'missing'}, cumulative={eligible_count}, expected={expected_count}")
            corr=calculate_historical_correlation(db_path,min_samples=5,as_of_date=date)
            print(f"[CORRELATION REPLAY] {date}: eligible={row[0]}; cumulative={eligible_count}/5; {corr['desc']}")
        conn=sqlite3.connect(db_path)
        final_count=conn.execute(
            "SELECT COUNT(*) FROM v9_pro_history WHERE correlation_eligible=1"
        ).fetchone()[0]
        dates_saved=conn.execute(
            "SELECT date FROM v9_pro_history WHERE correlation_eligible=1 ORDER BY date"
        ).fetchall()
        conn.close()
        final=calculate_historical_correlation(db_path,min_samples=5,as_of_date=dates[-1])
        matrix=final.get("matrix") or []
        if final_count!=5 or not matrix or len(final.get("labels",[]))<2:
            raise AssertionError(
                f"Historical correlation replay failed: {final_count}/5 eligible samples; {final.get('desc')}"
            )
        if len(matrix)!=len(final["labels"]) or any(len(row)!=len(final["labels"]) for row in matrix):
            raise AssertionError("Correlation matrix dimensions do not match labels")
        if any(value is None or not math.isfinite(float(value)) for row in matrix for value in row):
            raise AssertionError("Correlation matrix contains null or non-finite values")
        for i in range(len(matrix)):
            if abs(matrix[i][i]-1.0)>1e-4:
                raise AssertionError(f"Correlation diagonal is not 1.0 at index {i}")
            for j in range(len(matrix)):
                if abs(matrix[i][j]-matrix[j][i])>1e-4:
                    raise AssertionError(f"Correlation matrix is not symmetric at ({i},{j})")
        print(f"[CORRELATION REPLAY] PASS: {final_count}/5 real dated reports; dates={[x[0] for x in dates_saved]}; finite symmetric matrix={len(final['labels'])}x{len(final['labels'])}")
    return 0

def main():
    parser=argparse.ArgumentParser(description="V9 Pro Builder 17F + SQLite + 41 cards + data.json only - Skill daily-premarket-analysis-v9-pro")
    parser.add_argument('--data_report', default=None, help="path to DATA_REPORT md")
    parser.add_argument('--out', default="dashboards/data-20261027.json", help="output data.json path - must be dashboards/")
    parser.add_argument('--date', default=None, help="YYYYMMDD")
    parser.add_argument('--golden', default='templates/v9-pro-react-template.html', help="golden template path (for reference, v9 no longer injects)")
    parser.add_argument('--self-test', action='store_true', help="run fast offline 17F scoring tests and exit")
    parser.add_argument('--history-replay', action='store_true', help="replay five real historical DATA_REPORTs and verify correlation accumulation in a temporary DB")
    parser.add_argument('--seed-correlation-history', action='store_true', help="seed build-local SQLite correlation history from dated DATA_REPORTs")
    args=parser.parse_args()
    if args.self_test:
        return run_17f_self_tests()
    if args.history_replay:
        return run_historical_correlation_replay()
    if args.seed_correlation_history:
        if not args.date:
            raise ValueError('--seed-correlation-history requires --date YYYYMMDD')
        _seed_t0=time.time()
        corr=seed_correlation_history_for_dashboard(args.date)
        print(f"[V9-TIMING] correlation_seed={time.time()-_seed_t0:.1f}s")
        return 0
    date_str=args.date.strip() if args.date else ""
    if date_str and (len(date_str)!=8 or not date_str.isdigit()):
        raise ValueError(f"Invalid --date {date_str!r}; expected YYYYMMDD")
    if date_str:
        _normalize_t0_date(date_str)

    # Output Path Rule check
    out_path=pathlib.Path(args.out)
    if "dashboards" not in str(out_path):
        print(f"[V9-17F] WARNING: Output Path Rule says dashboards/ 唯一, but out={out_path}, auto-correct to dashboards/")
        out_path=pathlib.Path(f"dashboards/{out_path.name}")

    # find report
    report_path=None
    if args.data_report and pathlib.Path(args.data_report).exists():
        report_path=pathlib.Path(args.data_report)
    else:
        candidates=[]
        for loc in ["", "dashboards/", "data/", "reports/", "data_reports/", "/mnt/data/"]:
            candidates.append(pathlib.Path(f"{loc}DATA_REPORT_{date_str}.md"))
        all_reports=glob.glob("DATA_REPORT_*.md") + glob.glob("dashboards/DATA_REPORT_*.md") + glob.glob("data_reports/DATA_REPORT_*.md") + glob.glob("/mnt/data/*.md")
        all_reports_sorted=sorted(all_reports, reverse=True)
        for r in all_reports_sorted:
            p=pathlib.Path(r)
            if p not in candidates: candidates.append(p)
        for c in candidates:
            if c.exists(): report_path=c; print(f"[V9-17F] Auto-found DATA_REPORT: {c}"); break

    if not report_path or not report_path.exists():
        print(f"ERROR: DATA_REPORT not found")
        for p in pathlib.Path("/mnt/data").glob("*.md"):
            if "DATA_REPORT" in p.name.upper() or "data_report" in p.name.lower():
                report_path=p; print(f"[V9-17F] Using fallback {p}"); break
        if not report_path or not report_path.exists(): return 1

    # Segment timing (2026-12-23): V9 runtime crept 1m35s->2m17s;
    # name the slow segment in the log instead of eyeballing steps.
    _timing=[('start',time.time())]
    def _mark(name):
        _timing.append((name,time.time()))
    parsed=parse_data_report(report_path)
    _mark('parse_report')
    report_t0=str(parsed.get('meta',{}).get('t0_date') or '').replace('-','')
    if not report_t0 or len(report_t0)!=8 or not report_t0.isdigit():
        raise ValueError(f"DATA_REPORT has invalid or missing T0 date: {parsed.get('meta',{}).get('t0_date')!r}")
    if date_str and date_str!=report_t0:
        raise ValueError(f"--date {date_str} does not match DATA_REPORT T0 {report_t0}")
    date_str=report_t0
    print(f"[V9-17F] Parsed {report_path}: T0={date_str}, spot {parsed['spot']['close']} {parsed['spot']['pct']}% foreign {parsed['inst']['foreign']}")
    data_warnings=parsed.get('meta',{}).get('data_quality_warnings',[])
    print(f"[V9-17F] DATA_REPORT consistency: {len(data_warnings)} warning(s)")
    for warning in data_warnings:
        print(f"[V9-17F] DATA_REPORT WARNING: {warning}")

    tech=fetch_technical_indicators_with_fallback(parsed['meta']['t0_date'])
    _mark('tech_fetch')
    required_tech_date=_t0_iso_date(parsed['meta']['t0_date'])
    if tech.get('latest_date') != required_tech_date:
        warning=f"技術指標序列未達 T0：latest={tech.get('latest_date') or 'unavailable'}，required={required_tech_date}；RSI/MACD/KD 停用"
        parsed['meta'].setdefault('data_quality_warnings',[]).append(warning)
        tech.update({'rsi':None,'macd':None,'macd_signal':None,'macd_hist':None,'k':None,'d':None,'valid':False,'validity':{'rsi':False,'macd':False,'kd':False}})
        print(f"[V9-17F] DATA QUALITY WARNING: {warning}")

    # SQLite flow: all history attribution follows the requested T0 report date.
    try: update_next_day_pct(date_str, parsed['spot']['close'])
    except Exception as e: print(f"[V9-17F] update_next_day non-critical: {e}")

    analyzer=V9Analyzer(parsed, tech)
    db_status=get_db_status()
    print(f"[V9-17F] DB status: {db_status}")

    real_win_rates=None
    try:
        real_win_rates=get_factor_win_rates_from_db(as_of_date=date_str)
    except Exception as e:
        print(f"[V9-17F] SQLite optimizer unavailable; use base/dynamic weights: {e}")
    bias,factors,weights=analyzer.calculate_bias(real_win_rates)
    _mark('analyzer_bias')
    print(f"[V9-17F] 17F active={analyzer.factor_quality['active_count']}/17 count_coverage={analyzer.factor_quality['count_coverage_pct']}% base_weight_coverage={analyzer.factor_quality['base_weight_coverage_pct']}% effective_weight_total={sum(weights.values()):.6f}")

    historical=None
    try:
        save_today_to_db(bias, analyzer.signals, tech, date_str)
        analyzer.signals['bias']=bias
        historical=find_historical_similarity(analyzer.signals, as_of_date=date_str)
        if historical and historical['avg_next_pct']<-1.0:
            print(f"[V9-17F] Historical bearish observation avg {historical['avg_next_pct']:.2f}%")
    except Exception as e:
        print(f"[V9-17F] DB history non-critical; continue dashboard build: {e}")
        historical=None

    _mark('db_history')
    final=build_final_json(parsed, tech, analyzer, historical, db_status, date_str)
    _mark('build_final_json')

    corr_check=final.get('analysis',{}).get('correlation',{})
    print(f"[CORRELATION DASHBOARD OUTPUT] {corr_check.get('desc')} labels={len(corr_check.get('labels',[]))} matrix_rows={len(corr_check.get('matrix',[]))}")

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(final, ensure_ascii=False, indent=2), encoding='utf-8')
    print(f"[V9-17F] Wrote {out_path} size {out_path.stat().st_size} bias {final['analysis']['bias']} analysis_cards {final['analysis']['analysis_card_count']} visible_blocks {final['analysis']['visible_block_count']} db_mode {db_status.get('mode')}")
    _mark('write_json')
    _segs=' '.join(f"{_timing[i+1][0]}={_timing[i+1][1]-_timing[i][1]:.1f}s"
                   for i in range(len(_timing)-1))
    print(f"[V9-TIMING] {_segs} total={_timing[-1][1]-_timing[0][1]:.1f}s")
    print(f"[V9-17F] CHECK OK: 17-Factor + VIX Dynamic + RSI/MACD + SQLite真DB + 42個可見區塊全動態 + data.json only + pure React template")
    return 0

if __name__=="__main__":
    sys.exit(main())

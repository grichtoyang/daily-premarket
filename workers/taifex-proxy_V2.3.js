
/*
 * ============================================================
 * TAIFEX Proxy V2.3 — bundle optional fut_oi_day/opt_split_day/tx_day_ohlc
 * (V2.2 expiry pairing by contract code retained)
 * ============================================================
 *
 * STATUS:
 *   Deploy candidate V2.0 (prepared 2026-12-18, NOT yet deployed).
 *   Production baseline remains V1.9 until the operator manually deploys V2.0
 *   and /health reports V2.0. V1.9 file is retained unchanged for rollback.
 *   Repository changes after the deployed V1.8 baseline are maintenance changes and
 *   must be reviewed and manually deployed by the operator; do not infer deployment
 *   status from a repository commit alone.
 *
 * PURPOSE:
 *   Single production data gateway for the Daily Pre-market
 *   Analysis project.
 *
 * FUNCTIONAL SCOPE:
 *   1. Health
 *   2. TX futures price / after-hours price
 *   3. TX institutional flow / after-hours flow
 *   4. TX institutional OI / OI history
 *   5. TXO options chain
 *   6. TXO options delta
 *   7. TXO institutional / after-hours institutional data
 *   8. TXO options after-hours data
 *   9. Call Wall / Put Wall / Max Pain
 *  10. Black-Scholes Gamma / GEX model outputs where source data is sufficient
 *  11. Chain-Delta contract normalization and quality metrics
 *  12. Fail-safe status: usable / partial / unavailable
 *  13. Compact market-structure output for downstream analysis
 *  14. Explicit TAIEX spot/index dependency for Black-Scholes GEX
 *
 * IMPORTANT:
 *   GEX / Gamma Wall / Gamma Flip are derived model outputs, NOT
 *   TAIFEX-published official GEX fields. The model uses TAIFEX
 *   settlement, OI, strike, expiry and Delta for validation, with
 *   Black-Scholes implied volatility and a documented signed-GEX
 *   convention. Dealer-side positioning is not directly observable
 *   from aggregate OI, so outputs remain "TAIFEX-derived GEX".
 *
 * VERSION POLICY:
 *   V1.8 is maintained as a separate versioned file. Preserve V1.7
 *   unchanged for rollback. Do not silently alter existing semantics
 *   or field meanings outside the explicitly documented V1.8 fix.
 *
 * V1.8 ADDITIVE (2026-11-25):
 *   + Validate TXO Chain primary rows with parseTXOOptionChain before
 *     accepting the web source; parse-empty primary responses now invoke
 *     the existing date-validated OpenAPI fallback.
 *   + Preserve primary parse failure context for fallback diagnostics.
 *
 * V1.2 ADDITIVE (2026-09-18):
 *   + /futures-top10?date=YYYY-MM-DD[&month=YYYYMM]
 *   + /options-top10?date=YYYY-MM-DD&type=call|put[&month=YYYYMM]
 *   Both proxy TAIFEX OpenAPI Large-Traders OI with date validation.
 *
 * V1.3 ADDITIVE (2026-09-18):
 *   + /futures-night-ohlc?date=YYYY-MM-DD[&month=YYYYMM]
 *   + /put-call-ratio-history (PutCallRatio history rows)
 *
 * V1.4 ADDITIVE (2026-09-18):
 *   + scheduled daily snapshot (cron + KV SNAPSHOTS binding)
 *   + /snapshots/bundle?date=YYYY-MM-DD (exact or latest<=date)
 *   + /snapshots/write-now[?key=] (manual trigger for testing/backfill)
 *   Snapshot covers: top10fut/opt, chain, fut/opt day positions, walls.
 *
 * V1.5 ADDITIVE (2026-11-03):
 *   + /options-gamma-levels failure diagnostics: error_code, stage, detail
 *   + Distinguish TXO Chain, Delta, TAIEX spot and GEX calculation failures.
 *   + Preserve successful response fields and existing calculation semantics.
 *
 * V1.6 ADDITIVE (2026-11-18):
 *   + Bound all TXO Chain fetch paths with a shared 25-second deadline.
 *   + Primary TAIFEX POST timeout 12 seconds; OpenAPI fallback timeout 8 seconds.
 *   + Bound snapshot retries to two attempts with a 3-second backoff.
 *   + Standardize TXO Chain upstream and parse failure diagnostics.
 *
 * V1.9 ADDITIVE (2026-12-17): full-dataset snapshot catch-up.
 *   + Pending marker is created when ANY expected dataset is missing
 *     (top10fut/top10opt/chain/fut_trade_day/fut_trade_night/opt_pos_day/
 *     walls), not only chain/walls. The half-hour cron refetches only the
 *     missing datasets and merges them into the same-date bundle.
 *   + Bounded retries: max 4 no-progress attempts, backoff 30/60/60 min;
 *     an attempt that fills at least one dataset resets the counter
 *     (fills are monotonic, so this cannot loop forever).
 *   + Yesterday's pending is also retried, but only date-verifiable
 *     datasets (top10fut/top10opt/chain/walls/fut_trade_day);
 *     dateless fut_trade_night/opt_pos_day are never backfilled with
 *     next-day content.
 *   + Regression guard generalized: any valid dataset already in KV is
 *     preserved when a recollection misses it; collected_at is never
 *     rewritten by recovery (per-dataset times go to bundle.recovery).
 *   + Bundle schema/coverage/collection_status contract unchanged.
 *
 * V2.0 ADDITIVE (2026-12-18): GEX detail in snapshot bundle.
 *   + Evening collection computes the full GEX detail (same model as
 *     /options-gamma-levels) and stores it as bundle.data.gex with its
 *     content date; Python reads snapshot GEX first and the live gamma
 *     endpoint only fills gaps. This removes the last morning SPOF:
 *     GEX previously existed only as a live computation, so a sick
 *     upstream at 08:30 blanked it even with a complete bundle.
 *   + Bundle schema additive: new "gex" dataset joins the expected
 *     list (8 datasets); catch-up covers it like any other dataset.
 *     GEX inputs are dated (chain/delta/TAIEX close for the bundle
 *     date), so cross-day catch-up may refetch it with strict date
 *     identity. Old bundles without gex stay readable (partial).
 *
 * V2.3 ADDITIVE (2026-12-25): optional bundle datasets fut_oi_day +
 * opt_split_day, collected in the evening from the same dated TAIFEX
 * pages as fut_trade_day (futContractsDate OI columns) and
 * callsAndPutsDate. NOT in SNAPSHOT_EXPECTED_DATASETS: coverage stays
 * 8/8, old bundles stay valid, Python seeds from them when present.
 * Rationale: 2026-12-25 holiday morning, institutional endpoints 502
 * while bundle was 8/8, blanking OI + day Call/Put split (~86 cells).
 * Coverage audit same day added tx_day_ohlc (TX day-session OHLC/
 * regular volume; evening page date must equal bundle date, night
 * partial volume never stored as day total). Optional datasets are
 * preserved across recollection like expected ones.
 *
 * V2.2 ADDITIVE (2026-12-19): holiday-shifted expiry pairing.
 *   + Chain/Delta common-expiry pairing keys on the contract code
 *     (contract_month, e.g. 202612F4), not code+expiry-date. When a
 *     holiday shifts settlement (202612F4: chain labels 2026-12-25,
 *     Delta official expiry 2026-12-28), the old exact code+date rule
 *     excluded the nearest expiry and Gamma/GEX silently used a farther
 *     weekly. Expiry date is now Delta-authoritative; chain rows are
 *     filtered by contract code. Diagnostics keep both source dates.
 *   + Selection is earliest future common expiry by Delta expiry date
 *     (same-day expiries still skipped: no positive time to expiry).
 *
 * V1.7 ADDITIVE (2026-11-20):
 *   + Apply a shared deadline to compact Chain, Delta and TWSE fetches.
 *   + Run independent Delta and TWSE fetches concurrently.
 *   + Emit compact per-stage timing and outcome diagnostics.
 * ============================================================
 */

const TAIFEX = "https://www.taifex.com.tw";

const TWSE_OPENAPI = "https://openapi.twse.com.tw/v1";

const TAIFEX_OPENAPI = "https://openapi.taifex.com.tw/v1";


/**
 * Production underlying resolver for TXO GEX.
 *
 * Priority:
 *   1) TAIEX spot/index value from an existing normalized TAIFEX response.
 *   2) Explicit TAIEX/TAIEX_INDEX fields found in the supplied source rows.
 *
 * Never substitute TX futures for TAIEX spot: the two are different
 * underlyings and doing so would silently distort Black-Scholes Gamma.
 */
function resolveTaiExUnderlying(rows) {
  const candidates = [];

  for (const r of Array.isArray(rows) ? rows : []) {
    const keys = Object.keys(r || {});
    for (const k of keys) {
      const n = String(k).toLowerCase().replace(/[^a-z0-9]/g, "");
      if (
        n === "taiex" ||
        n === "taiexindex" ||
        n === "taiexspot" ||
        n === "indexvalue" ||
        n === "indexprice"
      ) {
        const v = Number(r[k]);
        if (Number.isFinite(v) && v > 0) candidates.push(v);
      }
    }
  }

  if (!candidates.length) return null;

  // Use the first valid normalized spot value. Do not infer from TX futures.
  return candidates[0];
}


/* ============================================================
 * TAIFEX OpenAPI Fallback Layer — V1.1
 *
 * Primary source remains the existing TAIFEX web endpoints.
 * OpenAPI is used only when the primary source is unavailable,
 * malformed, or empty.  OpenAPI is latest-trading-day data for
 * the daily market feeds, so every fallback response is date-
 * checked before it is accepted.
 *
 * IMPORTANT:
 *   OpenAPI does NOT publish official GEX.  For GEX fallback,
 *   OpenAPI supplies the raw TXO chain + Delta inputs and the
 *   existing Black-Scholes GEX engine remains unchanged.
 * ============================================================ */

function apiDigits(value) {
  return String(value ?? "").replace(/\D/g, "");
}

function apiDateISO(value) {
  const d = apiDigits(value);
  if (d.length === 8) {
    return `${d.slice(0,4)}-${d.slice(4,6)}-${d.slice(6,8)}`;
  }
  return null;
}

function apiValue(row, keys) {
  for (const k of keys) {
    if (row && Object.prototype.hasOwnProperty.call(row, k)) {
      return row[k];
    }
  }
  return null;
}


function parseTAIFEXCSV(text) {
  const source = String(text ?? "").replace(/^\uFEFF/, "");
  const matrix = [];
  let row = [];
  let field = "";
  let quoted = false;
  for (let i = 0; i < source.length; i++) {
    const ch = source[i];
    if (quoted) {
      if (ch === '"' && source[i + 1] === '"') { field += '"'; i++; }
      else if (ch === '"') quoted = false;
      else field += ch;
    } else if (ch === '"' && field.length === 0) quoted = true;
    else if (ch === ",") { row.push(field); field = ""; }
    else if (ch === "\n") {
      row.push(field.replace(/\r$/, ""));
      if (row.some(value => value.trim() !== "")) matrix.push(row);
      row = []; field = "";
    } else field += ch;
  }
  if (quoted) throw new Error("TAIFEX CSV has an unterminated quoted field");
  if (field.length || row.length) {
    row.push(field.replace(/\r$/, ""));
    if (row.some(value => value.trim() !== "")) matrix.push(row);
  }
  if (matrix.length < 2) throw new Error("TAIFEX CSV has no data rows");

  const headers = matrix[0].map((value, index) =>
    String(value ?? "").trim().replace(/^\uFEFF/, "") || ("column_" + (index + 1))
  );
  if (!headers.includes("契約") || !headers.includes("交易人類別")) {
    throw new Error("TAIFEX CSV header does not match large-trader schema");
  }
  const aliases = {
    "日期": "Date",
    "契約": "Contract",
    "商品名稱(契約名稱)": "ProductName",
    "到期月份(週別)": ["ContractMonth(Week)", "SettlementMonth"],
    "交易人類別": "TypeOfTraders",
    "買賣權": "CallPut",
    "買權/賣權": "CallPut",
    "買賣權別": "CallPut",
    "前五大交易人買方數量": "Top5BuyVolume",
    "前五大交易人賣方數量": "Top5SellVolume",
    "前十大交易人買方數量": ["Top10BuyVolume", "Top10Buy"],
    "前十大交易人賣方數量": ["Top10SellVolume", "Top10Sell"],
    "全市場未沖銷部位數": "TotalMarketOpenInterest",
  };
  const rows = matrix.slice(1).map(values => {
    const record = {};
    headers.forEach((header, index) => {
      const value = String(values[index] ?? "").trim();
      record[header] = value;
      const alias = aliases[header];
      if (Array.isArray(alias)) {
        for (const name of alias) record[name] = value;
      } else if (alias) {
        record[alias] = value;
      }
    });
    return record;
  }).filter(record => Object.values(record).some(value => value !== ""));
  return { headers, rows };
}


const GEX_UPSTREAM_TIMEOUT_MS = 12000;
const TXO_CHAIN_PRIMARY_TIMEOUT_MS = 45000; // V2.1: measured primary POST 24.5s (2026-12-18 evening); 12s was structurally too short
const TXO_CHAIN_OPENAPI_TIMEOUT_MS = 30000; // V2.1: OpenAPI 3.7MB, 5.5-6s healthy, evening slower; 8s marginal
const TXO_CHAIN_TOTAL_DEADLINE_MS = 80000;

function gexFetchOptions(options = {}) {
  if (!Number.isFinite(options.deadlineAt)) return {};
  const remaining = options.deadlineAt - Date.now();
  if (remaining <= 0) throw new Error("GEX upstream deadline exceeded");
  const timeoutMs = Number.isFinite(options.timeoutMs)
    ? options.timeoutMs
    : GEX_UPSTREAM_TIMEOUT_MS;
  return { signal: AbortSignal.timeout(Math.min(timeoutMs, remaining)) };
}

async function fetchTAIFEXOpenAPI(path, options = {}) {
  const source_url = `${TAIFEX_OPENAPI}${path}`;

  try {
    const requestControl = Number.isFinite(options.deadlineAt)
      ? gexFetchOptions(options)
      : { signal: AbortSignal.timeout(
          Number.isFinite(options.timeoutMs) ? options.timeoutMs : 15000
        ) };
    const response = await fetch(source_url, {
      headers: {
        "User-Agent":
          "Mozilla/5.0 (compatible; TAIFEX-Proxy/V1.1-OpenAPI-Fallback)",
        "Accept": "application/json,text/plain,*/*"
      },
      ...requestControl
    });

    const text = await response.text();

    if (!response.ok) {
      return {
        found: false,
        response,
        source_url,
        rows: [],
        reason: `TAIFEX OpenAPI HTTP ${response.status}`
      };
    }

    const contentType = response.headers.get("content-type") || null;
    let rows = [];
    let sourceFormat = "json";
    let jsonParseError = null;
    try {
      const payload = JSON.parse(text);
      rows = Array.isArray(payload)
        ? payload
        : payload && Array.isArray(payload.data)
          ? payload.data
          : [];
    } catch (parseError) {
      jsonParseError = parseError?.message || String(parseError);
      try {
        const csv = parseTAIFEXCSV(text);
        rows = csv.rows;
        sourceFormat = "csv";
      } catch (csvError) {
        const bodyPreview = text
          .slice(0, 300)
          .replace(/[\x00-\x1F\x7F]/g, " ")
          .replace(/\s+/g, " ")
          .trim();
        return {
          found: false,
          response,
          source_url,
          rows: [],
          reason: "TAIFEX OpenAPI response is neither valid JSON nor supported CSV",
          diagnostics: {
            content_type: contentType,
            body_length: text.length,
            body_preview: bodyPreview,
            parse_error: jsonParseError,
            csv_error: csvError?.message || String(csvError)
          }
        };
      }
    }
    return {
      found: rows.length > 0,
      response,
      source_url,
      rows,
      source_format: sourceFormat,
      reason: rows.length ? null : "TAIFEX OpenAPI returned no rows"
    };
  } catch (error) {
    return {
      found: false,
      response: new Response(null, { status: 599 }),
      source_url,
      rows: [],
      reason: `TAIFEX OpenAPI fetch failed: ${error?.message || String(error)}`
    };
  }
}

function openApiFuturesRows(apiRows, requestedISO = null) {
  const normalizedDate = apiRows.length
    ? apiDateISO(apiValue(apiRows[0], ["Date", "date"]))
    : null;

  if (requestedISO && normalizedDate && normalizedDate !== requestedISO) {
    return { found: false, date: normalizedDate, rows: [], reason: `OpenAPI date ${normalizedDate} != requested ${requestedISO}` };
  }

  const groups = new Map();
  for (const r of apiRows) {
    if (apiValue(r, ["Contract", "contract"]) !== "TX") continue;
    const session = String(apiValue(r, ["TradingSession", "tradingSession"]) ?? "");
    const month = apiValue(r, ["ContractMonth(Week)", "ContractMonth", "contractMonth"]);
    const key = `${month}|${session}`;
    const row = [
      "TX",
      month,
      apiValue(r, ["Open", "open"]),
      apiValue(r, ["High", "high"]),
      apiValue(r, ["Low", "low"]),
      apiValue(r, ["Last", "Close", "close"]),
      apiValue(r, ["Change", "change"]),
      apiValue(r, ["%", "Change%", "changePercent"]),
      apiValue(r, ["Volume", "volume"]),
      apiValue(r, ["SettlementPrice", "settlementPrice"]),
      apiValue(r, ["OpenInterest", "openInterest"]),
      apiValue(r, ["BestBid", "bestBid"]),
      apiValue(r, ["BestAsk", "bestAsk"]),
      apiValue(r, ["HistoricalHigh", "historicalHigh"]),
      apiValue(r, ["HistoricalLow", "historicalLow"]),
      session
    ];
    groups.set(key, row);
  }

  const regular = new Map();
  const after = new Map();
  for (const row of groups.values()) {
    const month = row[1];
    const session = row[15];
    if (session === "一般" || /regular/i.test(session)) regular.set(month, row);
    if (session === "盤後" || /after/i.test(session)) after.set(month, row);
  }

  const rows = [];
  const months = new Set([...regular.keys(), ...after.keys()]);
  for (const month of months) {
    const d = regular.get(month) || [];
    const a = after.get(month) || [];
    rows.push([
      "TX",
      month,
      d[2] ?? a[2], d[3] ?? a[3], d[4] ?? a[4], d[5] ?? a[5],
      d[6] ?? a[6], d[7] ?? a[7],
      a[8] ?? null,
      d[8] ?? null,
      (Number(d[8]) || 0) + (Number(a[8]) || 0),
      d[9] ?? null,
      d[10] ?? a[10] ?? null,
      d[11] ?? a[11] ?? null,
      d[12] ?? a[12] ?? null,
      d[13] ?? a[13] ?? null,
      d[14] ?? a[14] ?? null
    ]);
  }

  return { found: rows.length > 0, date: normalizedDate, rows };
}

function inferTXOExpiry(contractMonth, requestedISO) {
  const s = String(contractMonth ?? "");
  const m = s.match(/^(\d{4})(\d{2})(?:W(\d+)|F(\d+))?$/i);
  if (!m) return null;

  const y = Number(m[1]);
  const mo = Number(m[2]);
  const week = m[3] ? Number(m[3]) : null;
  const fridayWeek = m[4] ? Number(m[4]) : null;

  const weekday = d => d.getUTCDay();
  const nthWeekday = (year, month, wd, n) => {
    const first = new Date(Date.UTC(year, month - 1, 1));
    const offset = (wd - weekday(first) + 7) % 7;
    return new Date(Date.UTC(year, month - 1, 1 + offset + (n - 1) * 7));
  };

  if (week) return nthWeekday(y, mo, 3, week).toISOString().slice(0,10);
  if (fridayWeek) return nthWeekday(y, mo, 5, fridayWeek).toISOString().slice(0,10);

  // TAIFEX monthly index options settle on the third Wednesday.
  return nthWeekday(y, mo, 3, 3).toISOString().slice(0,10);
}

function openApiOptionRows(apiRows, requestedISO = null) {
  const dates = [...new Set(apiRows.map(r => apiDateISO(apiValue(r, ["Date", "date"]))).filter(Boolean))];
  const date = dates.includes(requestedISO) ? requestedISO : (dates[0] || null);
  if (requestedISO && !dates.includes(requestedISO)) {
    return {
      found: false,
      date,
      available_dates: dates,
      rows: [],
      reason: `OpenAPI date ${date || "unknown"} does not contain requested ${requestedISO}`
    };
  }

  const txo = apiRows.filter(r =>
    apiValue(r, ["Contract", "contract", "ContractCode", "contract_code"]) === "TXO"
  );

  const merged = new Map();
  for (const r of txo) {
    const month = apiValue(r, ["ContractMonth(Week)", "ContractMonth", "contractMonth"]);
    const strike = nullableNumber(apiValue(r, ["StrikePrice", "Strike", "strike"]));
    const cpRaw = String(apiValue(r, ["CallPut", "Call_Put", "callPut", "call_put"]) ?? "");
    const type = /Call|買權/i.test(cpRaw) ? "Call" : /Put|賣權/i.test(cpRaw) ? "Put" : null;
    if (!month || strike === null || !type) continue;

    const session = String(apiValue(r, ["TradingSession", "tradingSession"]) ?? "");
    const key = `${month}|${strike}|${type}`;
    const item = merged.get(key) || {
      contract_month: month,
      expiry: inferTXOExpiry(month, requestedISO || date),
      type,
      strike,
      regular: null,
      after: null
    };

    const v = {
      open: apiValue(r, ["Open", "open"]),
      high: apiValue(r, ["High", "high"]),
      low: apiValue(r, ["Low", "low"]),
      last: apiValue(r, ["Close", "Last", "close", "last"]),
      settlement: apiValue(r, ["SettlementPrice", "settlementPrice"]),
      change: apiValue(r, ["Change", "change"]),
      change_percent: apiValue(r, ["%", "Change%", "changePercent"]),
      volume: apiValue(r, ["Volume", "volume"]),
      oi: apiValue(r, ["OpenInterest", "openInterest"]),
      bid: apiValue(r, ["BestBid", "bestBid"]),
      ask: apiValue(r, ["BestAsk", "bestAsk"]),
      hh: apiValue(r, ["HistoricalHigh", "historicalHigh"]),
      ll: apiValue(r, ["HistoricalLow", "historicalLow"])
    };

    if (session === "一般" || /regular/i.test(session)) item.regular = v;
    else if (session === "盤後" || /after/i.test(session)) item.after = v;
    else item.regular = item.regular || v;
    merged.set(key, item);
  }

  const rows = [];
  for (const x of merged.values()) {
    const r = x.regular || {};
    const a = x.after || {};
    rows.push([
      "TXO", x.contract_month, x.expiry, x.strike, x.type,
      r.open ?? a.open ?? "-", r.high ?? a.high ?? "-", r.low ?? a.low ?? "-",
      r.last ?? a.last ?? "-", r.settlement ?? "-", r.change ?? a.change ?? "-",
      r.change_percent ?? a.change_percent ?? "-",
      a.volume ?? "-", r.volume ?? "-", (Number(r.volume)||0)+(Number(a.volume)||0),
      r.oi ?? "-", r.bid ?? a.bid ?? "-", r.ask ?? a.ask ?? "-",
      r.hh ?? a.hh ?? "-", r.ll ?? a.ll ?? "-"
    ]);
  }

  return { found: rows.length > 0, date, rows };
}

async function fetchOpenAPIChainForDate(requestedISO, options = {}) {
  const result = await fetchTAIFEXOpenAPI("/DailyMarketReportOpt", options);
  if (!result.found) return result;
  return openApiOptionRows(result.rows, requestedISO);
}

async function fetchOpenAPIFuturesForDate(requestedISO = null) {
  const result = await fetchTAIFEXOpenAPI("/DailyMarketReportFut");
  if (!result.found) return result;
  return openApiFuturesRows(result.rows, requestedISO);
}

async function fetchOpenAPIInstitutionalFutures(options = {}) {
  const requestOptions = {
    deadlineAt: Number.isFinite(options.deadlineAt) ? options.deadlineAt : Date.now() + 8000,
    timeoutMs: Number.isFinite(options.timeoutMs) ? options.timeoutMs : 8000
  };
  const result = await fetchTAIFEXOpenAPI(
    "/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate",
    requestOptions
  );
  if (!result.found) return result;
  const tx = result.rows.filter(r =>
    apiValue(r, ["ContractCode", "contractCode"]) === "臺股期貨"
  );
  const dates = [...new Set(tx.map(r => apiDateISO(apiValue(r, ["Date", "date"]))))];
  if (!tx.length || dates.length !== 1 || !dates[0]) {
    return { found: false, date: null, rows: [],
      reason: "OpenAPI institutional rows have missing or inconsistent dates" };
  }
  const fields = [
    ["TradingVolume(Long)"], ["TradingValue(Long)(Thousands)"],
    ["TradingVolume(Short)"], ["TradingValue(Short)(Thousands)"],
    ["TradingVolume(Net)"], ["TradingValue(Net)(Thousands)"]
  ];
  const rows = [];
  const seen = new Set();
  for (const r of tx) {
    const institution = String(apiValue(r, ["Item", "item"]) ?? "").trim();
    if (!["外資", "投信", "自營商"].includes(institution)) continue;
    if (seen.has(institution)) {
      return { found: false, date: dates[0], rows: [],
        reason: "OpenAPI institutional data contains a duplicate major-institution row" };
    }
    const values = fields.map(keys => {
      const raw = apiValue(r, keys);
      return raw === null || raw === undefined || String(raw).trim() === "" ? null : number(raw);
    });
    if (values.some(value => value === null || !Number.isFinite(value))) continue;
    seen.add(institution);
    rows.push(["臺股期貨", institution, ...values]);
  }
  const complete = ["外資", "投信", "自營商"].every(name => seen.has(name));
  return { found: complete, date: dates[0], rows: complete ? rows : [],
    reason: complete ? null : "OpenAPI institutional data is missing a valid major-institution row" };
}


async function fetchOpenAPIInstitutionalOptionsRows() {
  const result = await fetchTAIFEXOpenAPI(
    "/MarketDataOfMajorInstitutionalTradersDetailsOfOptionsContractsBytheDate"
  );
  if (!result.found) return result;

  const date = apiDateISO(apiValue(result.rows[0], ["Date", "date"]));
  const txo = result.rows.filter(r =>
    apiValue(r, ["ContractCode", "contractCode"]) === "臺指選擇權"
  );

  const rows = [];
  for (const r of txo) {
    rows.push([
      "臺指選擇權",
      apiValue(r, ["Item", "item"]),
      apiValue(r, ["TradingVolume(Long)"]),
      apiValue(r, ["TradingValue(Long)(Thousands)"]),
      apiValue(r, ["TradingVolume(Short)"]),
      apiValue(r, ["TradingValue(Short)(Thousands)"]),
      apiValue(r, ["TradingVolume(Net)"]),
      apiValue(r, ["TradingValue(Net)(Thousands)"])
    ]);
  }

  return { found: rows.length > 0, date, rows };
}

async function fetchOpenAPIInstitutionalOptions() {
  return fetchOpenAPIInstitutionalOptionsRows();
}

function json(data, status = 200) {
  return new Response(JSON.stringify(data, null, 2), {
    status,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": "no-store",
      "access-control-allow-origin": "*"
    }
  });
}

function cleanText(html) {
  return html
    .replace(/<br\s*\/?>/gi, " ")
    .replace(/<[^>]*>/g, " ")
    .replace(/&nbsp;/gi, " ")
    .replace(/&amp;/gi, "&")
    .replace(/&lt;/gi, "<")
    .replace(/&gt;/gi, ">")
    .replace(/&#39;/gi, "'")
    .replace(/&quot;/gi, '"')
    .replace(/\s+/g, " ")
    .trim();
}

function number(value) {
  if (value === undefined || value === null) return null;

  const s = String(value)
    .replace(/,/g, "")
    .replace(/\s/g, "");

  if (!s || s === "-" || s === "--") return 0;

  const n = Number(s);
  return Number.isFinite(n) ? n : null;
}

function summarizeTXORawRows(rows) {
  const columns = {}, firstCells = {}, optionTypes = {};
  let txo = 0, calls = 0, puts = 0, invalidStrike = 0;
  const samples = [];
  for (const row of Array.isArray(rows) ? rows : []) {
    if (!Array.isArray(row)) continue;
    const len = String(row.length); columns[len] = (columns[len] || 0) + 1;
    const first = String(row[0] ?? '').trim().toUpperCase() || '(empty)';
    firstCells[first] = (firstCells[first] || 0) + 1;
    if (first !== 'TXO') continue;
    txo++; const cp = String(row[4] ?? '').trim() || '(empty)';
    optionTypes[cp] = (optionTypes[cp] || 0) + 1;
    if (/^(call|c|買權)$/i.test(cp) || cp.includes('買權')) calls++;
    else if (/^(put|p|賣權)$/i.test(cp) || cp.includes('賣權')) puts++;
    const strike = nullableNumber(row[3]); if (strike === null || strike <= 0) invalidStrike++;
    if (samples.length < 3) samples.push(row.slice(0,20).map(v => String(v ?? '').slice(0,80)));
  }
  return { extracted_rows: Array.isArray(rows) ? rows.length : 0, column_distribution: columns, first_cell_distribution: firstCells, txo_rows: txo, call_rows: calls, put_rows: puts, option_type_distribution: optionTypes, invalid_strike_rows: invalidStrike, sample_rows: samples };
}

function parseRows(html) {
  const rows = [];
  const trRegex = /<tr\b[^>]*>([\s\S]*?)<\/tr>/gi;

  let match;

  while ((match = trRegex.exec(html)) !== null) {
    const cells = [];
    const cellRegex =
      /<(td|th)\b[^>]*>([\s\S]*?)<\/\1>/gi;

    let cell;

    while ((cell = cellRegex.exec(match[1])) !== null) {
      cells.push(cleanText(cell[2]));
    }

    if (cells.length) {
      rows.push(cells);
    }
  }

  return rows;
}


function parseOptionsTop10WebRows(html, requestedMonth = null) {
  const dateMatch = String(html).match(/\b(20\d{2})\/(\d{1,2})\/(\d{1,2})\b/);
  const date = pageDataDate(html) || (dateMatch
    ? `${dateMatch[1]}-${dateMatch[2].padStart(2, "0")}-${dateMatch[3].padStart(2, "0")}`
    : null);
  const rows = parseRows(html);
  let product = null;
  let callPut = null;
  const candidates = [];

  const numeric = value => {
    const match = String(value ?? "").replace(/,/g, "").match(/-?\d+(?:\.\d+)?/);
    if (!match) return null;
    const valueNumber = Number(match[0]);
    return Number.isFinite(valueNumber) ? valueNumber : null;
  };

  for (const row of rows) {
    const firstCell = String(row[0] ?? "").trim();
    if (firstCell && !/^20\d{2}$/.test(firstCell) &&
        !/^(0?[1-9]|1[0-2])$/.test(firstCell)) {
      if (/臺指/.test(firstCell)) product = "TXO";
      else product = null;
    }
    if (row.some(cell => /買權/.test(String(cell)))) callPut = "買權";
    else if (row.some(cell => /賣權/.test(String(cell)))) callPut = "賣權";

    if (product !== "TXO" || !callPut) continue;

    let month = null;
    let dataStart = -1;
    for (let i = 0; i < row.length - 1; i++) {
      const year = String(row[i] ?? "").trim();
      const monthText = String(row[i + 1] ?? "").trim();
      if (/^20\d{2}$/.test(year) && /^(0?[1-9]|1[0-2])$/.test(monthText)) {
        month = year + monthText.padStart(2, "0");
        dataStart = i + 2;
        break;
      }
    }
    if (!month) {
      for (let i = 0; i < row.length; i++) {
        const match = String(row[i] ?? "").trim().match(/^(20\d{2})\s+(0?[1-9]|1[0-2])$/);
        if (match) {
          month = match[1] + match[2].padStart(2, "0");
          dataStart = i + 1;
          break;
        }
      }
    }
    if (!month || dataStart < 0 || row.length < dataStart + 7) continue;

    // Table columns after contract/month:
    // Top5 buy, %, Top10 buy, %, Top5 sell, %, Top10 sell, %, total OI.
    const buy = numeric(row[dataStart + 2]);
    const sell = numeric(row[dataStart + 6]);
    if (buy === null || sell === null) continue;
    candidates.push({
      Contract: "TXO",
      CallPut: callPut,
      TypeOfTraders: "0",
      SettlementMonth: month,
      Date: date ? date.replace(/-/g, "") : null,
      Top10Buy: buy,
      Top10Sell: sell
    });
  }

  const usable = candidates.filter(row => row.Date && row.SettlementMonth);
  const months = [...new Set(usable.map(row => row.SettlementMonth))].sort();
  const selectedMonth = requestedMonth && months.includes(String(requestedMonth))
    ? String(requestedMonth)
    : months[months.length - 1];
  const selected = usable.filter(row => row.SettlementMonth === selectedMonth);
  const hasCall = selected.some(row => row.CallPut === "買權");
  const hasPut = selected.some(row => row.CallPut === "賣權");
  return {
    found: Boolean(date && hasCall && hasPut),
    date,
    rows: selected,
    source_format: "taifex_html_table",
    reason: date && hasCall && hasPut ? null : "TAIFEX options top10 HTML table missing date/call/put month rows",
    diagnostics: {
      html_row_count: rows.length,
      candidate_count: candidates.length,
      available_months: months,
      selected_month: selectedMonth,
      call_rows: selected.filter(row => row.CallPut === "買權").length,
      put_rows: selected.filter(row => row.CallPut === "賣權").length
    }
  };
}

async function fetchOptionsTop10Rows(requestedMonth = null, requestedDate = null) {
  const api = await fetchTAIFEXOpenAPI("/OpenInterestOfLargeTradersOptions");
  const apiRows = (api.rows || []).filter(row =>
    row && row.Contract === "TXO" && String(row.TypeOfTraders) === "0" &&
    (row.CallPut === "買權" || row.CallPut === "賣權") &&
    row.SettlementMonth !== "999912" && row.SettlementMonth !== "666666"
  );
  const apiDates = [...new Set(apiRows.map(row => apiDateISO(row.Date || row.date)).filter(Boolean))].sort();
  const selectedDate = requestedDate
    ? (apiDates.includes(requestedDate) ? requestedDate : null)
    : (apiDates[apiDates.length - 1] || null);
  const datedRows = selectedDate
    ? apiRows.filter(row => apiDateISO(row.Date || row.date) === selectedDate)
    : [];
  const usableSideRows = side => datedRows.filter(row =>
    row.CallPut === side &&
    nullableNumber(row.Top10Buy) !== null &&
    nullableNumber(row.Top10Sell) !== null
  );
  const callMonths = new Set(usableSideRows("買權").map(row => String(row.SettlementMonth)));
  const putMonths = new Set(usableSideRows("賣權").map(row => String(row.SettlementMonth)));
  const commonMonths = [...callMonths].filter(month => putMonths.has(month)).sort();
  const selectedMonth = requestedMonth
    ? (commonMonths.includes(String(requestedMonth)) ? String(requestedMonth) : null)
    : (commonMonths[commonMonths.length - 1] || null);
  const apiMonthRows = selectedMonth
    ? datedRows.filter(row => String(row.SettlementMonth) === selectedMonth)
    : [];
  const apiHasBothSides = ["買權", "賣權"].every(side =>
    apiMonthRows.some(row => row.CallPut === side &&
      nullableNumber(row.Top10Buy) !== null &&
      nullableNumber(row.Top10Sell) !== null)
  );
  if (api.found && selectedDate && selectedMonth && apiHasBothSides) {
    return {
      found: true,
      rows: apiMonthRows,
      date: selectedDate,
      source_format: api.source_format || "json",
      source: "openapi",
      diagnostics: {
        api_found: true,
        api_http_status: api.response?.status ?? null,
        api_content_type: api.diagnostics?.content_type ?? null,
        api_body_length: api.diagnostics?.body_length ?? null,
        api_parse_error: api.diagnostics?.parse_error ?? null,
        api_row_count: api.rows.length,
        txo_type0_row_count: apiRows.length,
        call_rows: apiRows.filter(row => row.CallPut === "買權").length,
        put_rows: apiRows.filter(row => row.CallPut === "賣權").length
      }
    };
  }

  let web = { found: false, rows: [], reason: "HTML fallback not attempted" };
  try {
    const response = await fetch(`${TAIFEX}/cht/3/largeTraderOptQryTbl`, {
      headers: {
        "User-Agent": "Mozilla/5.0 (compatible; TAIFEX-Proxy/V1.8)",
        "Accept": "text/html,application/xhtml+xml,*/*"
      },
      signal: AbortSignal.timeout(8000)
    });
    const html = await response.text();
    if (response.ok) {
      web = parseOptionsTop10WebRows(html, requestedMonth);
      if (requestedDate && web.date !== requestedDate) {
        web.found = false;
        web.reason = `TAIFEX HTML table date ${web.date || "unknown"} != requested ${requestedDate}`;
      }
    } else {
      web.reason = `TAIFEX HTML table HTTP ${response.status}`;
    }
  } catch (error) {
    web.reason = `TAIFEX HTML table fetch failed: ${error?.message || String(error)}`;
  }

  if (web.found) {
    return {
      ...web,
      source: "taifex_html_table",
      diagnostics: {
        api_found: Boolean(api.found),
        api_reason: api.reason || null,
        api_http_status: api.response?.status ?? null,
        api_content_type: api.diagnostics?.content_type ?? null,
        api_body_length: api.diagnostics?.body_length ?? null,
        api_body_preview: api.diagnostics?.body_preview ?? null,
        api_parse_error: api.diagnostics?.parse_error ?? null,
        api_row_count: api.rows?.length ?? 0,
        html: web.diagnostics
      }
    };
  }
  return {
    found: false,
    rows: [],
    date: web.date || (apiDates.length === 1 ? apiDates[0] : null),
    reason: web.reason || api.reason || "TAIFEX options top10 unavailable",
    diagnostics: {
      api_found: Boolean(api.found),
      api_reason: api.reason || null,
      api_http_status: api.response?.status ?? null,
      api_content_type: api.diagnostics?.content_type ?? null,
      api_body_length: api.diagnostics?.body_length ?? null,
      api_body_preview: api.diagnostics?.body_preview ?? null,
      api_parse_error: api.diagnostics?.parse_error ?? null,
      api_row_count: api.rows?.length ?? 0,
      html: web.diagnostics || null,
      html_reason: web.reason || null
    }
  };
}


async function fetchOpenAPIDeltaForDate(requestedISO, requestContext = null) {
  const load = async () => {
    const result = await fetchTAIFEXOpenAPI("/DailyOptionsDelta", requestContext || {});
    if (!result.found) return result;

    const dates = [...new Set(result.rows.map(r =>
      apiDateISO(apiValue(r, ["Date", "date"]))
    ).filter(Boolean))];
    const date = dates.includes(requestedISO) ? requestedISO : (dates[0] || null);

    if (requestedISO && !dates.includes(requestedISO)) {
      return {
        found: false,
        date,
        available_dates: dates,
        rows: [],
        reason: `OpenAPI Delta date ${date || "unknown"} does not contain requested ${requestedISO}`
      };
    }

    const rows = [];
    for (const r of result.rows) {
      const contract = apiValue(r, ["Contract", "ContractCode", "contract"]);
      if (contract && contract !== "TXO") continue;

      const month = apiValue(r, ["ContractMonth(Week)", "ContractMonth", "contractMonth"]);
      const expiryRaw = apiValue(r, ["ContractExpiryDate", "ExpiryDate", "contract_expiry_date"]);
      const expiry = expiryRaw ? apiDateISO(expiryRaw) : inferTXOExpiry(month, requestedISO || date);
      const strike = nullableNumber(apiValue(r, ["StrikePrice", "Strike", "strike"]));
      const cpRaw = String(apiValue(r, ["CallPut", "Call_Put", "callPut", "call_put"]) ?? "");
      const type = /Call|買權/i.test(cpRaw) ? "call" : /Put|賣權/i.test(cpRaw) ? "put" : null;
      const delta = nullableNumber(apiValue(r, ["Delta", "delta"]));
      if (!month || !expiry || strike === null || !type || delta === null) continue;

      rows.push({
        contract: "TXO",
        contract_month: month,
        contract_expiry_date: expiry,
        strike,
        type,
        delta
      });
    }

    return {
      found: rows.length > 0,
      date,
      rows,
      source_url: result.source_url,
      reason: rows.length ? null : "OpenAPI Delta returned no usable TXO rows"
    };
  };

  if (!requestContext) return load();
  if (!requestContext.deltaOpenApiPromise) {
    const startedAt = Date.now();
    requestContext.deltaOpenApiPromise = load().finally(() => {
      requestContext.deltaOpenApiDurationMs = Date.now() - startedAt;
    });
  }
  return requestContext.deltaOpenApiPromise;
}

function fallbackResponseFromRows(rows, status = 200) {
  const html = `<table><tbody>${rows.map(row =>
    `<tr>${row.map(cell => `<td>${String(cell ?? "")}</td>`).join("")}</tr>`
  ).join("")}</tbody></table>`;
  return new Response(html, { status });
}

async function fetchTXOChainForDateWithDeadline(taifexDate, options = {}) {
  const body = new URLSearchParams({
    queryType: "2",
    marketCode: "0",
    dateaddcnt: "",
    commodity_id: "TXO",
    commodity_id2: "",
    queryDate: taifexDate,
    MarketCode: "0",
    commodity_idt: "TXO",
    commodity_id2t: "",
    commodity_id2t2: ""
  }).toString();

  const localDeadlineAt = Date.now() + TXO_CHAIN_TOTAL_DEADLINE_MS;
  const deadlineAt = Number.isFinite(options.deadlineAt)
    ? Math.min(localDeadlineAt, options.deadlineAt)
    : localDeadlineAt;
  return fetchTAIFEXPost("/cht/3/optDailyMarketReport", body, {
    deadlineAt,
    timeoutMs: TXO_CHAIN_PRIMARY_TIMEOUT_MS,
    fallbackTimeoutMs: TXO_CHAIN_OPENAPI_TIMEOUT_MS
  });
}

function txoChainErrorCode(primaryError, fallbackError) {
  const timedOut = value => /timeout|deadline exceeded|aborted/i.test(String(value || ""));
  if (timedOut(primaryError) && timedOut(fallbackError)) return "TXO_CHAIN_BOTH_SOURCES_TIMEOUT";
  if (timedOut(primaryError)) return "TXO_CHAIN_PRIMARY_TIMEOUT";
  if (timedOut(fallbackError)) return "TXO_CHAIN_OPENAPI_TIMEOUT";
  return "TXO_CHAIN_SOURCES_UNAVAILABLE";
}

async function fetchTAIFEXPost(path, body, options = {}) {
  let primaryDiagnostics = { source: `${TAIFEX}${path}`, http_status: null, content_type: null, html_length: 0, extracted_rows: 0, column_distribution: {}, first_cell_distribution: {}, txo_rows: 0, call_rows: 0, put_rows: 0, option_type_distribution: {}, invalid_strike_rows: 0, sample_rows: [] };

  const primaryStartedAt = Date.now();
  let primaryPhase = "fetch_headers";
  let primaryFetchHeadersMs = null;
  let primaryReadBodyMs = null;
  let fallbackDurationMs = null;
  let fallbackReturnedDate = null;
  let primaryError = null;
  let fallbackError = null;

  try {
    const response = await fetch(`${TAIFEX}${path}`, {
      method: "POST",
      headers: {
        "User-Agent":
          "Mozilla/5.0 (compatible; TAIFEX-Proxy/V1.0-Production)",
        "Accept":
          "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language":
          "zh-TW,zh;q=0.9,en;q=0.8",
        "Content-Type":
          "application/x-www-form-urlencoded"
      },
      body,
      ...gexFetchOptions(options)
    });
    primaryFetchHeadersMs = Date.now() - primaryStartedAt;
    primaryPhase = "read_body";
    const bodyStartedAt = Date.now();
    const html = await response.text();
    primaryReadBodyMs = Date.now() - bodyStartedAt;
    primaryPhase = "parse_body";
    const rows = parseRows(html);
    primaryDiagnostics = { source: `${TAIFEX}${path}`, http_status: response.status, content_type: response.headers.get('content-type'), html_length: html.length, phase: primaryPhase, fetch_headers_ms: primaryFetchHeadersMs, read_body_ms: primaryReadBodyMs, total_ms: Date.now() - primaryStartedAt, ...summarizeTXORawRows(rows) };

    if (response.ok && rows.length) {
      // A non-empty HTML table is not sufficient: validate TXO contracts
      // before accepting Primary, so parse-empty responses reach OpenAPI.
      if (path === "/cht/3/optDailyMarketReport") {
        const params = new URLSearchParams(body);
        if (params.get("commodity_id") === "TXO") {
          const parsedPrimary = parseTXOOptionChain(rows);
          if (!parsedPrimary.found) {
            primaryError = `TXO primary parse empty: raw_rows=${rows.length}, parsed_contracts=0, diagnostics=${JSON.stringify(parsedPrimary.diagnostics)}`;
          } else {
            return {
              response, html, rows,
              source: "taifex_web",
              fallback: false,
              source_url: `${TAIFEX}${path}`,
              primary_parse: { raw_rows: rows.length, parsed_contracts: parsedPrimary.data.length, ...parsedPrimary.diagnostics },
              primary_error: null,
              primary_diagnostics: primaryDiagnostics,
              fallback_duration_ms: 0,
              fallback_error: null,
              diagnostic_class: "PRIMARY_SUCCESS",
              fallback_diagnostics: { attempted: false, source: null, requested_date: null, returned_date: null, returned_rows: 0, parsed_contracts: 0, duration_ms: 0, error: null }
            };
          }
        } else {
          return { response, html, rows, source: "taifex_web", fallback: false, source_url: `${TAIFEX}${path}` };
        }
      } else {
        return { response, html, rows, source: "taifex_web", fallback: false, source_url: `${TAIFEX}${path}` };
      }
    } else {
      primaryError = `TAIFEX primary HTTP ${response.status} / rows ${rows.length}`;
    }
  } catch (error) {
    primaryError = error?.message || String(error);
    primaryDiagnostics = { ...primaryDiagnostics, phase: primaryPhase, fetch_headers_ms: primaryFetchHeadersMs, read_body_ms: primaryReadBodyMs, total_ms: Date.now() - primaryStartedAt, error: primaryError };
  }

  /* OpenAPI fallback: current/latest TXO chain only. */
  if (path === "/cht/3/optDailyMarketReport") {
    const params = new URLSearchParams(body);
    const commodity = params.get("commodity_id");
    const requested = params.get("queryDate");
    if (commodity === "TXO" && requested) {
      const requestedISO = queryDateToISO(requested);
      const fallbackOptions = {
        ...options,
        timeoutMs: Number.isFinite(options.fallbackTimeoutMs)
          ? options.fallbackTimeoutMs
          : options.timeoutMs
      };
      const fallbackStartedAt = Date.now();
      let fb;
      try {
        fb = await fetchOpenAPIChainForDate(requestedISO, fallbackOptions);
      } catch (error) {
        fallbackError = error?.message || String(error);
      } finally {
        fallbackDurationMs = Date.now() - fallbackStartedAt;
      }
      fallbackReturnedDate = fb?.date || null;
      if (fb?.found) {
        return {
          response: fallbackResponseFromRows(fb.rows),
          html: `<openapi-fallback>${JSON.stringify(fb.rows)}</openapi-fallback>`,
          rows: fb.rows,
          source: "taifex_openapi",
          fallback: true,
          source_url: "https://openapi.taifex.com.tw/v1/DailyMarketReportOpt",
          requested_date: requestedISO,
          primary_error: primaryError,
          primary_diagnostics: { ...primaryDiagnostics, phase: primaryPhase, fetch_headers_ms: primaryFetchHeadersMs, read_body_ms: primaryReadBodyMs, total_ms: Date.now() - primaryStartedAt },
          fallback_duration_ms: fallbackDurationMs,
          fallback_error: null,
          diagnostic_class: "PRIMARY_FAILED_FALLBACK_SUCCESS",
          fallback_diagnostics: { attempted: true, source: 'taifex_openapi', requested_date: requestedISO, returned_date: fallbackReturnedDate, returned_rows: fb.rows.length, parsed_contracts: fb.rows.length, duration_ms: fallbackDurationMs, error: null }
        };
      }
      if (!fallbackError) fallbackError = fb?.reason || "TAIFEX OpenAPI fallback returned no valid rows";
    }
  }

  /* OpenAPI fallback for Delta. */
  if (path === "/cht/3/optDailyDeltaExcel") {
    const params = new URLSearchParams(body);
    const raw = params.get("queryDate") || params.get("date");
    const requestedISO = raw && raw.length === 8
      ? `${raw.slice(0,4)}-${raw.slice(4,6)}-${raw.slice(6,8)}`
      : raw;
    const fallbackContext = options.deltaFallbackContext || options;
    const fb = await fetchOpenAPIDeltaForDate(requestedISO, fallbackContext);
    if (fb.found) {
      return {
        response: fallbackResponseFromRows(fb.rows),
        html: `<openapi-fallback>${JSON.stringify(fb.rows)}</openapi-fallback>`,
        rows: fb.rows,
        source: "taifex_openapi",
        fallback: true,
        source_url: "https://openapi.taifex.com.tw/v1/DailyOptionsDelta",
        requested_date: requestedISO,
        primary_error: primaryError
      };
    }
  }

  return {
    response: new Response(null, { status: 502 }),
    html: "",
    rows: [],
    source: "taifex_web",
    fallback: false,
    source_url: `${TAIFEX}${path}`,
    primary_error: primaryError,
    fallback_error: fallbackError,
    primary_diagnostics: { ...primaryDiagnostics, phase: primaryPhase, fetch_headers_ms: primaryFetchHeadersMs, read_body_ms: primaryReadBodyMs, total_ms: Date.now() - primaryStartedAt },
    fallback_duration_ms: fallbackDurationMs,
    diagnostic_class: /does not contain requested/i.test(String(fallbackError || "")) && /timeout|deadline exceeded|aborted/i.test(String(primaryError || ""))
      ? "PRIMARY_TIMEOUT_FALLBACK_DATE_MISMATCH"
      : /timeout|deadline exceeded|aborted/i.test(String(primaryError || ""))
        ? (/timeout|deadline exceeded|aborted/i.test(String(fallbackError || "")) ? "BOTH_SOURCES_TIMEOUT" : fallbackError ? "PRIMARY_TIMEOUT_FALLBACK_FAILED" : "PRIMARY_TIMEOUT_FALLBACK_NOT_COMPLETED")
        : (primaryError ? (fallbackError ? "BOTH_SOURCES_FAILED" : "PRIMARY_FAILED_FALLBACK_NOT_COMPLETED") : "SOURCES_UNAVAILABLE"),
    fallback_diagnostics: { attempted: path === '/cht/3/optDailyMarketReport', source: path === '/cht/3/optDailyMarketReport' ? 'taifex_openapi' : null, requested_date: path === '/cht/3/optDailyMarketReport' ? queryDateToISO(new URLSearchParams(body).get('queryDate')) : null, returned_date: fallbackReturnedDate, returned_rows: 0, parsed_contracts: 0, duration_ms: fallbackDurationMs, error: fallbackError },
    error_code: path === "/cht/3/optDailyMarketReport"
      ? txoChainErrorCode(primaryError, fallbackError)
      : "TAIFEX_UPSTREAM_UNAVAILABLE"
  };
}

async function fetchTAIFEX(path) {
  let primaryError = null;
  const endpointPath = String(path).split("?")[0];
  const isDayInstitutional = endpointPath === "/cht/3/futContractsDate";
  const institutionalDeadlineAt = Date.now() + 22000;
  try {
    const requestOptions = {
      method: "GET",
      headers: {
        "User-Agent":
          "Mozilla/5.0 (compatible; TAIFEX-Proxy/V1.0-Production)",
        "Accept":
          "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language":
          "zh-TW,zh;q=0.9,en;q=0.8"
      },
      signal: AbortSignal.timeout(isDayInstitutional ? 12000 : 15000)
    };
    const response = await fetch(`${TAIFEX}${path}`, requestOptions);

    const html = await response.text();
    const rows = parseRows(html);

    if (response.ok && rows.length) {
      if (isDayInstitutional &&
          (!parseFuturesInstitutional(rows).found || !pageDataDate(html))) {
        primaryError = "TAIFEX primary institutional response is incomplete or has no verifiable source date";
      } else {
        return {
          response, html, rows,
          date: isDayInstitutional ? pageDataDate(html) : null,
          source: "taifex_web", fallback: false,
          source_url: `${TAIFEX}${path}`
        };
      }
    } else {
      primaryError = `TAIFEX primary HTTP ${response.status} / rows ${rows.length}`;
    }
  } catch (error) {
    primaryError = error?.message || String(error);
  }

  /* Futures daily market / after-hours fallback. */
  if (path.includes("/futDailyMarketExcel")) {
    const fb = await fetchOpenAPIFuturesForDate();
    if (fb.found) {
      return {
        response: fallbackResponseFromRows(fb.rows),
        html: `<openapi-fallback>${JSON.stringify(fb.rows)}</openapi-fallback>`,
        rows: fb.rows,
        source: "taifex_openapi",
        fallback: true,
        source_url: "https://openapi.taifex.com.tw/v1/DailyMarketReportFut",
        primary_error: primaryError
      };
    }
  }

  /* Futures institutional current-day fallback. */
  if (endpointPath === "/cht/3/futContractsDate" || endpointPath === "/cht/3/futContractsDateAh") {
    if (endpointPath.endsWith("Date")) {
      const fb = await fetchOpenAPIInstitutionalFutures({
        deadlineAt: institutionalDeadlineAt, timeoutMs: 8000
      });
      if (fb.found) {
        return {
          response: fallbackResponseFromRows(fb.rows),
          html: `<openapi-fallback>${JSON.stringify(fb.rows)}</openapi-fallback>`,
          rows: fb.rows,
          date: fb.date,
          source: "taifex_openapi",
          fallback: true,
          source_url: "https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate",
          primary_error: primaryError
        };
      }
    }
  }

  return {
    response: new Response(null, { status: 502 }),
    html: "",
    rows: [],
    source: "taifex_web",
    fallback: false,
    source_url: `${TAIFEX}${path}`,
    primary_error: primaryError
  };
}

function institutionCode(name) {
  if (name === "自營商") return "dealer";
  if (name === "投信") return "investment_trust";
  if (name === "外資") return "foreign";
  if (name === "陸資") return "china_capital";
  return null;
}

/* =========================
   TX 三大法人
========================= */

function parseFuturesInstitutional(rows) {

  const txIndex = rows.findIndex(row =>
    row.includes("臺股期貨")
  );

  if (txIndex < 0) {
    return {
      found: false,
      data: []
    };
  }

  const data = [];
  const required = new Set(["foreign", "investment_trust", "dealer"]);
  const seen = new Set();
  let duplicateInstitution = false;
  for (let i = txIndex; i < rows.length; i++) {
    const row = rows[i];
    if (i > txIndex) {
      const product = row.find(x => String(x ?? "").includes("期貨") && String(x) !== "臺股期貨");
      if (product && !["自營商", "投信", "外資", "陸資"].includes(product)) break;
    }
    const idx = row.findIndex(x => institutionCode(x));
    if (idx < 0) continue;
    const institution = institutionCode(row[idx]);
    if (!required.has(institution)) continue;
    if (seen.has(institution)) {
      duplicateInstitution = true;
      continue;
    }
    const values = row.slice(idx + 1, idx + 7).map(value =>
      value === null || value === undefined || String(value).trim() === "" ? null : number(value)
    );
    if (values.length !== 6 || values.some(value => value === null || !Number.isFinite(value))) continue;
    seen.add(institution);
    data.push({
      institution, long_volume: values[0], long_amount: values[1],
      short_volume: values[2], short_amount: values[3],
      net_volume: values[4], net_amount: values[5]
    });
  }
  return { found: !duplicateInstitution && data.length === 3 &&
    [...required].every(name => seen.has(name)), data };
}

/* =========================
   TXO 三大法人
========================= */


/* =========================
   TX 三大法人 OI（指定日期）
========================= */

function parseFuturesInstitutionalOI(rows) {

  const txIndex = rows.findIndex(row =>
    row.includes("臺股期貨")
  );

  if (txIndex < 0) {
    return {
      found: false,
      data: []
    };
  }

  const required = new Set(["foreign", "investment_trust", "dealer"]);
  const seen = new Set();
  const data = [];
  let duplicateInstitution = false;

  for (let i = txIndex; i < rows.length; i++) {
    const row = rows[i];
    if (i > txIndex) {
      const product = row.find(x => String(x ?? "").includes("期貨"));
      if (product && !["自營商", "投信", "外資", "陸資"].includes(product)) break;
    }
    const idx = row.findIndex(x => institutionCode(x));
    if (idx < 0) continue;
    const institution = institutionCode(row[idx]);
    if (!required.has(institution)) continue;
    if (seen.has(institution)) {
      duplicateInstitution = true;
      continue;
    }
    const v = row.slice(idx + 1);
    if (v.length < 12) continue;
    const values = v.slice(6, 12).map(nullableNumber);
    if (values.length !== 6 || values.some(value => value === null || !Number.isFinite(value))) continue;
    seen.add(institution);
    data.push({
      institution,
      long_oi: values[0],
      long_oi_amount: values[1],
      short_oi: values[2],
      short_oi_amount: values[3],
      net_oi: values[4],
      net_oi_amount: values[5]
    });
  }
  return {
    found: !duplicateInstitution && data.length === 3 &&
      [...required].every(name => seen.has(name)),
    data
  };
}

function normalizeQueryDate(value) {

  if (!value) {
    return today();
  }

  const m =
    String(value).match(
      /^(\d{4})-(\d{2})-(\d{2})$/
    );

  if (!m) {
    return null;
  }

  return `${m[1]}/${m[2]}/${m[3]}`;
}

function queryDateToISO(value) {

  const m =
    String(value).match(
      /^(\d{4})\/(\d{2})\/(\d{2})$/
    );

  if (!m) {
    return null;
  }

  return `${m[1]}-${m[2]}-${m[3]}`;
}

function parseOptionsInstitutional(rows) {

  const index = rows.findIndex(row =>
    row.includes("臺指選擇權")
  );

  if (index < 0) {
    return {
      found: false,
      data: []
    };
  }

  const required = new Set(["foreign", "investment_trust", "dealer"]);
  const seen = new Set();
  const data = [];
  let duplicateInstitution = false;

  for (let i = index; i < rows.length; i++) {
    const row = rows[i];
    const product = row.find(x => String(x ?? "").includes("選擇權"));
    if (i > index && product && !["自營商", "投信", "外資", "陸資"].includes(product)) break;
    const idx = row.findIndex(x => institutionCode(x));
    if (idx < 0) continue;
    const institution = institutionCode(row[idx]);
    if (!required.has(institution)) continue;
    if (seen.has(institution)) {
      duplicateInstitution = true;
      continue;
    }
    const values = row.slice(idx + 1, idx + 7).map(nullableNumber);
    if (values.length !== 6 || values.some(value => value === null || !Number.isFinite(value))) continue;
    seen.add(institution);
    data.push({
      institution,
      long_volume: values[0],
      long_amount: values[1],
      short_volume: values[2],
      short_amount: values[3],
      net_volume: values[4],
      net_amount: values[5]
    });
  }
  return {
    found: !duplicateInstitution && data.length === 3 &&
      [...required].every(name => seen.has(name)),
    data
  };
}

/* =========================
   TX 行情
========================= */

function parseTXMarket(rows) {

  const data = [];

  for (const row of rows) {

    if (!row.includes("TX")) continue;

    const idx = row.indexOf("TX");

    if (idx < 0) continue;

    const v = row.slice(idx + 1);

    if (v.length < 12) continue;

    data.push({
      contract_month: v[0],
      open: number(v[1]),
      high: number(v[2]),
      low: number(v[3]),
      close: number(v[4]),
      change: number(
        String(v[5] || "")
          .replace(/[▲▼+]/g, "")
      ),
      change_percent: String(v[6] || "")
        .replace(/[▲▼%+]/g, ""),
      after_hours_volume: number(v[7]),
      regular_volume: number(v[8]),
      total_volume: number(v[9]),
      settlement_price: number(v[10]),
      open_interest: number(v[11]),
      best_bid: number(v[12]),
      best_ask: number(v[13]),
      historical_high: number(v[14]),
      historical_low: number(v[15])
    });
  }

  return data;
}

function nullableNumber(value) {

  if (
    value === undefined ||
    value === null
  ) {
    return null;
  }

  const s = String(value)
    .replace(/,/g, "")
    .replace(/\s/g, "")
    .replace(/[▲▼]/g, "")
    .replace(/%/g, "");

  if (!s || s === "-" || s === "--") {
    return null;
  }

  const n = Number(s);

  return Number.isFinite(n) ? n : null;
}

/* =========================
   TXO 完整 Option Chain
========================= */

function normalizeTXOOptionType(value) {
  const s = String(value ?? "").trim().toLowerCase();
  if (s === "call" || s === "c" || s.includes("買權")) return "call";
  if (s === "put" || s === "p" || s.includes("賣權")) return "put";
  return null;
}

function parseTXOOptionChain(rows) {
  const data = [];
  const diagnostics = {
    input_rows: Array.isArray(rows) ? rows.length : 0,
    parsed_18_column: 0,
    parsed_20_column: 0,
    skipped_non_txo: 0,
    skipped_unsupported_columns: 0,
    skipped_invalid_type: 0,
    skipped_invalid_strike: 0
  };

  for (const row of Array.isArray(rows) ? rows : []) {
    if (!Array.isArray(row) || String(row[0] ?? "").trim().toUpperCase() !== "TXO") {
      diagnostics.skipped_non_txo++;
      continue;
    }

    // TAIFEX web table has appeared in two valid layouts:
    // 18 columns: volume, OI, bid, ask, historical high/low.
    // 20 columns: after-hours volume, regular volume, total volume,
    //             OI, bid, ask, historical high/low.
    // Do not guess the meaning of a 19-column or shorter row.
    const layout = row.length === 18 ? "18" : row.length === 20 ? "20" : null;
    if (!layout) {
      diagnostics.skipped_unsupported_columns++;
      continue;
    }

    const optionType = normalizeTXOOptionType(row[4]);
    if (!optionType) {
      diagnostics.skipped_invalid_type++;
      continue;
    }

    const strike = nullableNumber(row[3]);
    if (strike === null || strike <= 0) {
      diagnostics.skipped_invalid_strike++;
      continue;
    }

    const common = {
      contract: "TXO",
      contract_month: String(row[1] ?? "").trim(),
      contract_expiry_date: String(row[2] ?? "").trim(),
      strike,
      type: optionType,
      open: nullableNumber(row[5]),
      high: nullableNumber(row[6]),
      low: nullableNumber(row[7]),
      last: nullableNumber(row[8]),
      settlement: nullableNumber(row[9]),
      change: nullableNumber(row[10]),
      change_percent: nullableNumber(row[11])
    };

    if (layout === "18") {
      // The 18-column web layout exposes one volume field only.
      // Preserve it as total_volume; never fabricate day/night splits.
      data.push({
        ...common,
        after_hours_volume: null,
        regular_volume: null,
        total_volume: nullableNumber(row[12]),
        open_interest: nullableNumber(row[13]),
        best_bid: nullableNumber(row[14]),
        best_ask: nullableNumber(row[15]),
        historical_high: nullableNumber(row[16]),
        historical_low: nullableNumber(row[17])
      });
      diagnostics.parsed_18_column++;
    } else {
      // Keep the established 20-column mapping unchanged.
      data.push({
        ...common,
        after_hours_volume: nullableNumber(row[12]),
        regular_volume: nullableNumber(row[13]),
        total_volume: nullableNumber(row[14]),
        open_interest: nullableNumber(row[15]),
        best_bid: nullableNumber(row[16]),
        best_ask: nullableNumber(row[17]),
        historical_high: nullableNumber(row[18]),
        historical_low: nullableNumber(row[19])
      });
      diagnostics.parsed_20_column++;
    }
  }

  return {
    found: data.length > 0,
    data,
    diagnostics
  };
}

function parseAnchors(html) {

  const links = [];
  const regex =
    /<a\b[^>]*href\s*=\s*["']([^"']+)["'][^>]*>([\s\S]*?)<\/a>/gi;

  let match;

  while ((match = regex.exec(html)) !== null) {

    links.push({
      href: match[1],
      text: cleanText(match[2])
    });
  }

  return links;
}

async function fetchTAIFEXText(url, options = {}) {

  const response = await fetch(url, {
    headers: {
      "User-Agent":
        "Mozilla/5.0 (compatible; TAIFEX-Proxy/V1.0 — Production)",
      "Accept":
        "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
      "Accept-Language":
        "zh-TW,zh;q=0.9,en;q=0.8"
    },
    ...gexFetchOptions(options)
  });

  return {
    response,
    text: await response.text()
  };
}


async function fetchTAIEXCloseForDate(requestedISO, options = {}) {
  const requestedDigits =
    String(requestedISO ?? "").replace(/\D/g, "");

  if (!/^\d{8}$/.test(requestedDigits)) {
    return {
      found: false,
      reason: `Invalid TAIEX query date: ${requestedISO}`
    };
  }

  const sourceUrl =
    `https://www.twse.com.tw/rwd/zh/afterTrading/FMTQIK?date=${requestedDigits}&response=json`;

  let response;

  try {
    response = await fetch(sourceUrl, {
      headers: {
        "User-Agent":
          "Mozilla/5.0 (compatible; TAIFEX-Proxy/V1.0 — Production)",
        "Accept":
          "application/json,text/plain,*/*"
      },
      ...gexFetchOptions(options)
    });
  } catch (error) {
    return {
      found: false,
      reason:
        `TWSE FMTQIK fetch failed: ${error?.message || String(error)}`,
      source_url: sourceUrl
    };
  }

  if (!response.ok) {
    return {
      found: false,
      reason:
        `TWSE FMTQIK HTTP ${response.status}`,
      source_url: sourceUrl
    };
  }

  let payload;

  try {
    payload = await response.json();
  } catch (error) {
    return {
      found: false,
      reason:
        "TWSE FMTQIK response is not valid JSON",
      source_url: sourceUrl
    };
  }

  /*
   * Normalize both known TWSE OpenAPI shapes:
   *   [{...}, {...}]
   *   { fields: [...], data: [[...], [...]] }
   */
  let rows = [];

  if (Array.isArray(payload)) {
    rows = payload;
  } else if (
    payload &&
    Array.isArray(payload.fields) &&
    Array.isArray(payload.data)
  ) {
    rows = payload.data.map(values => {
      const row = {};
      payload.fields.forEach((field, index) => {
        row[field] =
          Array.isArray(values)
            ? values[index]
            : null;
      });
      return row;
    });
  }

  if (!rows.length) {
    return {
      found: false,
      reason: "TWSE FMTQIK returned no rows",
      source_url: sourceUrl
    };
  }

  const digits = value =>
    String(value ?? "").replace(/\D/g, "");


  const normalizeDate = value => {
    const raw = digits(value);

    if (!raw) return "";

    if (raw === requestedDigits) return raw;

    // ROC 1150902 -> Gregorian 20260902
    if (raw.length === 7) {
      return (
        `${Number(raw.slice(0, 3)) + 1911}` +
        raw.slice(3)
      );
    }

    return raw;
  };

  const dateKeys = [
    "Date",
    "date",
    "日期",
    "交易日期"
  ];

  const taiexKeys = [
    "TAIEX",
    "taiex",
    "發行量加權股價指數",
    "發行量加權指數",
    "TAIEX指數",
    "Index",
    "index"
  ];

  const getField = (row, keys) => {
    for (const key of keys) {
      if (
        row &&
        Object.prototype.hasOwnProperty.call(row, key)
      ) {
        return row[key];
      }
    }
    return null;
  };

  const row =
    rows.find(item => {
      const rawDate =
        getField(item, dateKeys);

      if (
        rawDate === null ||
        rawDate === undefined ||
        rawDate === ""
      ) {
        return false;
      }

      return (
        normalizeDate(rawDate) ===
        requestedDigits
      );
    }) || null;

  if (!row) {
    return {
      found: false,
      reason:
        `TAIEX close for ${requestedISO} not found in TWSE FMTQIK`,
      source_url: sourceUrl,
      available_dates:
        rows
          .map(item =>
            getField(item, dateKeys)
          )
          .filter(
            value =>
              value !== null &&
              value !== undefined
          )
          .slice(0, 20)
    };
  }

  const close =
    nullableNumber(
      getField(row, taiexKeys)
    );

  if (
    close === null ||
    close <= 0
  ) {
    return {
      found: false,
      reason:
        "TAIEX close is missing or invalid",
      source_url: sourceUrl,
      available_fields:
        Object.keys(row)
    };
  }

  return {
    found: true,
    date: requestedISO,
    close,
    source: "TWSE FMTQIK",
    source_url: sourceUrl
  };
}

function normalCdf(x) {
  const sign = x < 0 ? -1 : 1;
  const z = Math.abs(x);
  const p = 0.2316419;
  const b1 = 0.319381530;
  const b2 = -0.356563782;
  const b3 = 1.781477937;
  const b4 = -1.821255978;
  const b5 = 1.330274429;
  const q = 1 / (1 + p * z);
  const poly =
    ((((b5 * q + b4) * q + b3) * q + b2) * q + b1) * q;
  const pdf =
    Math.exp(-0.5 * z * z) /
    Math.sqrt(2 * Math.PI);
  const cdf = 1 - pdf * poly;
  return sign > 0 ? cdf : 1 - cdf;
}

function normalPdf(x) {
  return (
    Math.exp(-0.5 * x * x) /
    Math.sqrt(2 * Math.PI)
  );
}

function bsPrice(type, S, K, T, sigma, r = 0) {
  if (
    S <= 0 ||
    K <= 0 ||
    T <= 0 ||
    sigma <= 0
  ) return null;

  const sqrtT = Math.sqrt(T);
  const d1 =
    (
      Math.log(S / K) +
      (r + 0.5 * sigma * sigma) * T
    ) /
    (sigma * sqrtT);
  const d2 = d1 - sigma * sqrtT;

  if (type === "call") {
    return (
      S * normalCdf(d1) -
      K * Math.exp(-r * T) * normalCdf(d2)
    );
  }

  return (
    K * Math.exp(-r * T) * normalCdf(-d2) -
    S * normalCdf(-d1)
  );
}

function impliedVolatilityFromPrice(
  type,
  price,
  S,
  K,
  T,
  r = 0
) {
  if (
    !Number.isFinite(price) ||
    price <= 0
  ) return null;

  const intrinsic =
    type === "call"
      ? Math.max(0, S - K)
      : Math.max(0, K - S);

  if (price + 1e-8 < intrinsic) return null;

  let lo = 0.0001;
  let hi = 5.0;

  const upper =
    bsPrice(type, S, K, T, hi, r);

  if (
    upper === null ||
    upper < price
  ) return null;

  for (let i = 0; i < 80; i++) {
    const mid = (lo + hi) / 2;
    const value =
      bsPrice(type, S, K, T, mid, r);

    if (value === null) return null;

    if (value > price) hi = mid;
    else lo = mid;
  }

  return (lo + hi) / 2;
}

function bsGamma(S, K, T, sigma, r = 0) {
  if (
    S <= 0 ||
    K <= 0 ||
    T <= 0 ||
    sigma <= 0
  ) return null;

  const d1 =
    (
      Math.log(S / K) +
      (r + 0.5 * sigma * sigma) * T
    ) /
    (sigma * Math.sqrt(T));

  return (
    normalPdf(d1) /
    (S * sigma * Math.sqrt(T))
  );
}

function daysToExpiry(expiry, requestedISO) {
  return (
    new Date(`${expiry}T00:00:00Z`).getTime() -
    new Date(`${requestedISO}T00:00:00Z`).getTime()
  ) / 86400000;
}

function dealerGexSign(type) {
  /*
   * Signed GEX convention used by this model:
   *   Call = positive
   *   Put  = negative
   *
   * This is a market-positioning convention, NOT a claim that
   * TAIFEX publishes dealer-side option positions. Therefore
   * every output is explicitly labeled "derived GEX".
   */
  return type === "call" ? 1 : -1;
}

function parseTXODeltaRowsWithDiagnostics(rows) {
  const data = [];
  const perExpiry = new Map();
  const diagnostics = {
    input_rows: Array.isArray(rows) ? rows.length : 0,
    array_rows: 0, object_rows: 0, short_rows: 0, non_txo_rows: 0,
    txo_rows: 0, invalid_contract_month: 0, invalid_expiry: 0,
    unknown_option_type_rows: 0, invalid_strike_rows: 0,
    invalid_delta_rows: 0, parsed_rows: 0, per_expiry: []
  };
  const bumpExpiry = (month, expiry, field) => {
    if (!month || !expiry) return;
    const key = `${month}|${expiry}`;
    const item = perExpiry.get(key) || {
      contract_month: month, expiry, raw_txo_rows: 0,
      recognized_type_rows: 0, valid_strike_rows: 0,
      valid_delta_rows: 0, parsed_rows: 0
    };
    item[field] += 1;
    perExpiry.set(key, item);
  };

  for (const row of (Array.isArray(rows) ? rows : [])) {
    let contract, month, expiryRaw, typeRaw, strikeRaw, deltaRaw;
    if (Array.isArray(row)) {
      diagnostics.array_rows += 1;
      if (row.length < 7) { diagnostics.short_rows += 1; continue; }
      contract = row[0]; month = row[3]; expiryRaw = row[4];
      typeRaw = row[2]; strikeRaw = row[5]; deltaRaw = row[6];
    } else if (row && typeof row === "object") {
      // OpenAPI fallback returns normalized objects, not HTML table arrays.
      diagnostics.object_rows += 1;
      contract = row.contract ?? "TXO"; month = row.contract_month;
      expiryRaw = row.contract_expiry_date; typeRaw = row.type;
      strikeRaw = row.strike; deltaRaw = row.delta;
    } else { diagnostics.short_rows += 1; continue; }

    if (contract !== "TXO") { diagnostics.non_txo_rows += 1; continue; }
    diagnostics.txo_rows += 1;
    const expiry = isoCompactDate(expiryRaw);
    if (!month) diagnostics.invalid_contract_month += 1;
    if (!expiry) diagnostics.invalid_expiry += 1;
    bumpExpiry(month, expiry, "raw_txo_rows");

    const optionType =
      typeRaw === "Call" || typeRaw === "買權" || typeRaw === "call" ? "call" :
      typeRaw === "Put" || typeRaw === "賣權" || typeRaw === "put" ? "put" : null;
    if (!optionType) { diagnostics.unknown_option_type_rows += 1; continue; }
    bumpExpiry(month, expiry, "recognized_type_rows");

    const strike = nullableNumber(strikeRaw);
    if (strike === null) { diagnostics.invalid_strike_rows += 1; continue; }
    bumpExpiry(month, expiry, "valid_strike_rows");

    const delta = nullableNumber(deltaRaw);
    if (delta === null) { diagnostics.invalid_delta_rows += 1; continue; }
    bumpExpiry(month, expiry, "valid_delta_rows");

    if (!month || !expiry) continue;
    data.push({ contract: "TXO", contract_month: month,
      contract_expiry_date: expiry, strike, type: optionType, delta });
    bumpExpiry(month, expiry, "parsed_rows");
  }

  diagnostics.parsed_rows = data.length;
  diagnostics.per_expiry = [...perExpiry.values()].sort((a, b) =>
    a.expiry.localeCompare(b.expiry) ||
    String(a.contract_month).localeCompare(String(b.contract_month))
  );
  return { data, diagnostics };
}

function parseTXODeltaRows(rows) {
  return parseTXODeltaRowsWithDiagnostics(rows).data;
}

function parseCsvFields(line) {
  const fields = [];
  let value = "";
  let quoted = false;
  for (let i = 0; i < line.length; i++) {
    const ch = line[i];
    if (ch === '"') {
      if (quoted && line[i + 1] === '"') { value += '"'; i++; }
      else quoted = !quoted;
    } else if (ch === "," && !quoted) {
      fields.push(value); value = "";
    } else {
      value += ch;
    }
  }
  fields.push(value);
  return fields;
}

function parseTAIFEXDeltaCsv(text, requestedISO) {
  const lines = String(text ?? "").replace(/^\uFEFF/, "").split(/\r?\n/).filter(line => line.trim());
  const metadata = parseCsvFields(lines[0] || "");
  const publishedAt = metadata[4] || "";
  const dateMatch = publishedAt.match(/^(\d{4})\/(\d{2})\/(\d{2})/);
  const sourceDate = dateMatch ? `${dateMatch[1]}-${dateMatch[2]}-${dateMatch[3]}` : null;
  const diagnostics = {
    requested_date: requestedISO, source_date: sourceDate,
    published_at: publishedAt, input_lines: lines.length,
    txo_rows: 0, parsed_rows: 0, invalid_rows: 0,
    call_rows: 0, put_rows: 0
  };
  if (!sourceDate || sourceDate !== requestedISO) {
    return { found: false, rows: [], diagnostics,
      reason: `TAIFEX Delta CSV date mismatch: expected ${requestedISO}, got ${sourceDate || "unknown"}` };
  }

  const rows = [];
  for (const line of lines.slice(2)) {
    const fields = parseCsvFields(line);
    if (fields.length < 6) { diagnostics.invalid_rows++; continue; }
    const [commodityRaw, typeRaw, monthRaw, strikeRaw, deltaRaw, expiryRaw] = fields;
    if (String(commodityRaw).trim() !== "TXO") continue;
    diagnostics.txo_rows++;
    const typeText = String(typeRaw).trim();
    const type = typeText === "買權" || typeText.toLowerCase() === "call" ? "call" :
      typeText === "賣權" || typeText.toLowerCase() === "put" ? "put" : null;
    const contractMonth = String(monthRaw).trim();
    const expiry = isoCompactDate(String(expiryRaw).trim());
    const strike = nullableNumber(String(strikeRaw).trim());
    const delta = nullableNumber(String(deltaRaw).trim());
    if (!type || !contractMonth || !expiry || strike === null || delta === null) {
      diagnostics.invalid_rows++;
      continue;
    }
    rows.push({
      contract: "TXO", contract_month: contractMonth,
      contract_expiry_date: expiry, strike, type, delta
    });
    if (type === "call") diagnostics.call_rows++;
    else diagnostics.put_rows++;
  }
  diagnostics.parsed_rows = rows.length;
  return {
    found: rows.length > 0,
    rows,
    raw_rows: diagnostics.txo_rows,
    diagnostics,
    reason: rows.length ? null : "TAIFEX Delta CSV contains no valid TXO rows"
  };
}

async function fetchTXODeltaForDate(requestedISO, options = {}) {
  const requestContext = {
    deadlineAt: options.deadlineAt,
    deltaOpenApiPromise: null,
    deltaOpenApiDurationMs: null
  };
  const compact = String(requestedISO ?? "").replace(/-/g, "");
  const sourceUrl = `${TAIFEX}/file/taifex/Dailydownload/delta/chinese/Delta_${compact}.csv`;
  const attempts = [];
  const csvStartedAt = Date.now();
  let csvStatus = null;
  let csvError = null;

  try {
    const response = await fetch(sourceUrl, {
      headers: {
        "User-Agent": "Mozilla/5.0 (compatible; TAIFEX-Proxy/V1.0-Production)",
        "Accept": "text/csv,text/plain,*/*"
      },
      ...gexFetchOptions(requestContext)
    });
    csvStatus = response.status;
    if (response.ok) {
      const bytes = await response.arrayBuffer();
      const text = new TextDecoder("big5").decode(bytes);
      const parsed = parseTAIFEXDeltaCsv(text, requestedISO);
      attempts.push({
        source: "taifex_csv", duration_ms: Date.now() - csvStartedAt,
        http_status: csvStatus, bytes: bytes.byteLength,
        parser: parsed.diagnostics, accepted_txo_rows: parsed.rows.length
      });
      if (parsed.found) {
        return {
          found: true, source_url: sourceUrl, raw_rows: parsed.raw_rows,
          rows: parsed.rows,
          diagnostics: {
            requested_date: requestedISO, source: "taifex_csv",
            fallback_used: false, csv_duration_ms: Date.now() - csvStartedAt,
            attempts, parser: parsed.diagnostics,
            final_rows: parsed.rows.length
          }
        };
      }
      csvError = parsed.reason;
    } else {
      csvError = `TAIFEX Delta CSV HTTP ${response.status}`;
      attempts.push({
        source: "taifex_csv", duration_ms: Date.now() - csvStartedAt,
        http_status: csvStatus, error: csvError
      });
    }
  } catch (error) {
    csvError = error?.message || String(error);
    attempts.push({
      source: "taifex_csv", duration_ms: Date.now() - csvStartedAt,
      http_status: csvStatus, error: csvError
    });
  }

  const fallbackStartedAt = Date.now();
  const fallback = await fetchOpenAPIDeltaForDate(requestedISO, requestContext);
  const parsedFallback = parseTXODeltaRowsWithDiagnostics(fallback.rows || []);
  const fallbackRows = parsedFallback.data.filter(row =>
    row.contract_month && String(row.contract_month).startsWith("202")
  );
  return {
    ...fallback,
    found: Boolean(fallback.found && fallbackRows.length),
    raw_rows: (fallback.rows || []).length,
    rows: fallbackRows,
    diagnostics: {
      requested_date: requestedISO, source: "taifex_openapi",
      fallback_used: true, fallback_reason: csvError,
      csv_duration_ms: Date.now() - csvStartedAt,
      openapi_fallback_duration_ms: Date.now() - fallbackStartedAt,
      openapi_fetch_duration_ms: requestContext.deltaOpenApiDurationMs,
      attempts, parser: parsedFallback.diagnostics,
      final_rows: fallbackRows.length,
      per_expiry_rows: parsedFallback.diagnostics.per_expiry
    }
  };
}

function buildGammaProxy(
  chain,
  deltaRows
) {

  const primary =
    choosePrimaryTXOExpiry(
      chain,
      today()
    );

  /*
   * Gamma is estimated from the slope of TAIFEX's
   * published Delta by strike. This is intentionally
   * called a Gamma Proxy, not theoretical Gamma.
   */
  const deltaMap =
    new Map();

  for (const row of deltaRows) {

    deltaMap.set(
      `${row.contract_month}|${row.contract_expiry_date}|${row.type}|${row.strike}`,
      row.delta
    );
  }

  const expiry =
    choosePrimaryTXOExpiry(
      chain,
      today()
    );

  if (!expiry) {
    return {
      found: false,
      reason:
        "No primary TXO expiry"
    };
  }

  const filtered =
    chain.filter(row =>
      row.contract_month ===
        expiry.contract_month &&
      isoCompactDate(
        row.contract_expiry_date
      ) === expiry.expiry
    );

  const strikes =
    [...new Set(
      filtered.map(row => row.strike)
    )].sort(
      (a, b) => a - b
    );

  const deltaFor =
    (type, strike) =>
      deltaMap.get(
        `${expiry.contract_month}|${expiry.expiry}|${type}|${strike}`
      );

  const levels = [];

  for (const strike of strikes) {

    const parts = [];

    for (const type of ["call", "put"]) {

      const left =
        deltaFor(
          type,
          strike - 50
        );

      const right =
        deltaFor(
          type,
          strike + 50
        );

      if (
        left === undefined ||
        right === undefined
      ) {
        continue;
      }

      const slope =
        (right - left) / 100;

      /*
       * Call delta decreases as strike rises.
       * Put delta increases as strike rises.
       * Both therefore map to positive gamma proxy
       * through the appropriate sign.
       */
      const gammaProxy =
        type === "call"
          ? -slope
          : slope;

      if (
        Number.isFinite(gammaProxy) &&
        gammaProxy > 0
      ) {
        parts.push({
          type,
          gamma_proxy:
            gammaProxy
        });
      }
    }

    if (!parts.length) continue;

    const gammaProxy =
      parts.reduce(
        (sum, x) =>
          sum + x.gamma_proxy,
        0
      ) / parts.length;

    const rowsAtStrike =
      filtered.filter(
        row =>
          row.strike === strike &&
          Number(row.open_interest) > 0
      );

    let signedGEX = 0;

    for (const row of rowsAtStrike) {

      /*
       * OI-based GEX convention:
       * Call = positive
       * Put  = negative
       *
       * This is a positioning assumption and is
       * therefore explicitly labelled as a proxy.
       */
      const sign =
        row.type === "call"
          ? 1
          : -1;

      signedGEX +=
        sign *
        row.open_interest *
        gammaProxy;
    }

    levels.push({
      strike,
      gamma_proxy:
        gammaProxy,
      signed_gex_proxy:
        signedGEX
    });
  }

  if (!levels.length) {
    return {
      found: false,
      reason:
        "No overlapping TAIFEX Delta and TXO chain strikes"
    };
  }

  const gammaWall =
    [...levels].sort(
      (a, b) =>
        Math.abs(b.signed_gex_proxy) -
          Math.abs(a.signed_gex_proxy) ||
        a.strike - b.strike
    )[0];

  let cumulative = 0;
  let previous = null;
  let gammaFlip = null;

  for (const level of levels) {

    cumulative +=
      level.signed_gex_proxy;

    level.cumulative_gex_proxy =
      cumulative;

    if (
      previous &&
      (
        previous.cumulative_gex_proxy === 0 ||
        cumulative === 0 ||
        (
          previous.cumulative_gex_proxy < 0 &&
          cumulative > 0
        ) ||
        (
          previous.cumulative_gex_proxy > 0 &&
          cumulative < 0
        )
      )
    ) {

      const x1 =
        previous.strike;

      const x2 =
        level.strike;

      const y1 =
        previous.cumulative_gex_proxy;

      const y2 =
        cumulative;

      const ratio =
        y2 === y1
          ? 0
          : -y1 / (y2 - y1);

      gammaFlip =
        x1 +
        (x2 - x1) *
        Math.max(
          0,
          Math.min(1, ratio)
        );

      break;
    }

    previous = level;
  }

  return {

    found: true,

    primary_expiry: {
      contract_month:
        expiry.contract_month,
      expiry:
        expiry.expiry
    },

    gamma_wall: {
      strike:
        gammaWall.strike,
      signed_gex_proxy:
        gammaWall.signed_gex_proxy,
      gamma_proxy:
        gammaWall.gamma_proxy
    },

    gamma_flip:
      gammaFlip,

    methodology: {
      delta_source:
        "TAIFEX Daily Delta",
      gamma_method:
        "central Delta slope across 100-point strike span",
      gex_method:
        "OI × Gamma Proxy; Call positive / Put negative",
      caveat:
        "Gamma Wall and Gamma Flip are positioning proxies, not dealer-confirmed GEX"
    },

    levels
  };
}

/* =========================
   TXO Key Levels
   Call Wall / Put Wall / Max Pain
========================= */

function isoCompactDate(value) {

  if (!value) return null;

  const s = String(value).replace(/[^0-9]/g, "");

  if (s.length !== 8) return null;

  return `${s.slice(0, 4)}-${s.slice(4, 6)}-${s.slice(6, 8)}`;
}

function choosePrimaryTXOExpiry(data, requestedISO) {

  const requested =
    new Date(`${requestedISO}T00:00:00Z`);

  const expiryMap = new Map();

  for (const row of data) {

    const expiry =
      isoCompactDate(
        row.contract_expiry_date
      );

    if (!expiry) continue;

    const expiryDate =
      new Date(`${expiry}T00:00:00Z`);

    if (
      expiryDate >= requested
    ) {
      expiryMap.set(
        `${row.contract_month}|${expiry}`,
        {
          contract_month:
            row.contract_month,
          expiry
        }
      );
    }
  }

  const candidates =
    [...expiryMap.values()]
      .sort(
        (a, b) =>
          new Date(`${a.expiry}T00:00:00Z`) -
          new Date(`${b.expiry}T00:00:00Z`)
      );

  return candidates[0] || null;
}

function calculateTXOKeyLevels(
  data,
  requestedISO
) {

  const primary =
    choosePrimaryTXOExpiry(
      data,
      requestedISO
    );

  if (!primary) {
    return {
      found: false,
      reason:
        "No valid TXO expiry on or after requested date"
    };
  }

  const chain =
    data.filter(row =>
      row.contract_month ===
        primary.contract_month &&
      isoCompactDate(
        row.contract_expiry_date
      ) === primary.expiry
    );

  const calls =
    chain
      .filter(
        row =>
          row.type === "call" &&
          Number(row.open_interest) > 0
      );

  const puts =
    chain
      .filter(
        row =>
          row.type === "put" &&
          Number(row.open_interest) > 0
      );

  if (!calls.length || !puts.length) {
    return {
      found: false,
      reason:
        "Primary expiry does not contain both Call and Put OI"
    };
  }

  const callWall =
    [...calls].sort(
      (a, b) =>
        b.open_interest - a.open_interest ||
        a.strike - b.strike
    )[0];

  const putWall =
    [...puts].sort(
      (a, b) =>
        b.open_interest - a.open_interest ||
        a.strike - b.strike
    )[0];

  const strikes =
    [...new Set(
      chain.map(row => row.strike)
    )].sort(
      (a, b) => a - b
    );

  /*
   * Max Pain:
   * For each candidate settlement strike S,
   * calculate total intrinsic loss:
   *
   * Call: OI × max(0, S - K)
   * Put : OI × max(0, K - S)
   *
   * The strike with the minimum total pain
   * is Max Pain.
   */
  const painTable =
    strikes.map(S => {

      let callPain = 0;
      let putPain = 0;

      for (const row of calls) {

        callPain +=
          row.open_interest *
          Math.max(
            0,
            S - row.strike
          );
      }

      for (const row of puts) {

        putPain +=
          row.open_interest *
          Math.max(
            0,
            row.strike - S
          );
      }

      return {
        strike: S,
        call_pain: callPain,
        put_pain: putPain,
        total_pain:
          callPain + putPain
      };
    });

  const maxPain =
    [...painTable].sort(
      (a, b) =>
        a.total_pain - b.total_pain ||
        a.strike - b.strike
    )[0];

  return {

    found: true,

    primary_expiry: {
      contract_month:
        primary.contract_month,
      expiry:
        primary.expiry
    },

    call_wall: {
      strike:
        callWall.strike,
      open_interest:
        callWall.open_interest
    },

    put_wall: {
      strike:
        putWall.strike,
      open_interest:
        putWall.open_interest
    },

    max_pain: {
      strike:
        maxPain.strike,
      total_pain:
        maxPain.total_pain,
      call_pain:
        maxPain.call_pain,
      put_pain:
        maxPain.put_pain
    },

    chain_stats: {
      rows:
        chain.length,
      call_rows:
        calls.length,
      put_rows:
        puts.length,
      strike_count:
        strikes.length
    }
  };
}


/* =========================
   V5.0 Unified TXO Production Engine
========================= */

function expiryKey(row) {
  const expiry = isoCompactDate(row.contract_expiry_date);
  if (!expiry) return null;
  return `${row.contract_month}|${expiry}`;
}

function uniqueExpiries(rows, requestedISO) {
  const requested = new Date(`${requestedISO}T00:00:00Z`);
  const map = new Map();

  for (const row of rows) {
    const expiry = isoCompactDate(row.contract_expiry_date);
    if (!expiry) continue;

    const d = new Date(`${expiry}T00:00:00Z`);
    if (d < requested) continue;

    const key = `${row.contract_month}|${expiry}`;
    map.set(key, {
      contract_month: row.contract_month,
      expiry
    });
  }

  return [...map.values()].sort((a, b) =>
    new Date(`${a.expiry}T00:00:00Z`) -
    new Date(`${b.expiry}T00:00:00Z`)
  );
}

function buildExpirySelectionDiagnostics(chain, deltaRows, requestedISO) {
  const chainExpiries = uniqueExpiries(chain, requestedISO);
  const deltaExpiries = uniqueExpiries(deltaRows, requestedISO);
  // V2.2: pair by contract code (contract_month) as the primary key.
  // Holiday-shifted settlements make the two sources label the same
  // contract with different expiry dates (202612F4: chain 2026-12-25,
  // Delta official 2026-12-28); requiring code+date equality excluded
  // the nearest expiry. Delta's expiry date is authoritative.
  // Pairing uses unfiltered lists: the chain-side label date may already
  // be past while the official Delta expiry is still future.
  const allChain = uniqueExpiries(chain, "0000-01-01");
  const allDelta = uniqueExpiries(deltaRows, "0000-01-01");
  const chainByMonth = new Map();
  for (const item of allChain) {
    if (!chainByMonth.has(item.contract_month)) {
      chainByMonth.set(item.contract_month, item);
    }
  }
  const chainByDate = new Map();
  for (const item of allChain) {
    const matches = chainByDate.get(item.expiry) || [];
    matches.push(item);
    chainByDate.set(item.expiry, matches);
  }

  const common = new Map();
  const pairedChainMonths = new Set();
  for (const deltaExpiry of allDelta) {
    const sameCode = chainByMonth.get(deltaExpiry.contract_month);
    if (sameCode) {
      pairedChainMonths.add(sameCode.contract_month);
      common.set(`${sameCode.contract_month}|${deltaExpiry.expiry}`, {
        contract_month: sameCode.contract_month,
        expiry: deltaExpiry.expiry,
        chain_expiry: sameCode.expiry,
        delta_expiry: deltaExpiry.expiry,
        delta_contract_month: deltaExpiry.contract_month,
        match_type: sameCode.expiry === deltaExpiry.expiry
          ? "exact_contract_month_and_expiry"
          : "contract_month_match_delta_expiry_authoritative"
      });
      continue;
    }
    // Label-mismatch fallback: codes differ but the expiry date is
    // unique on the chain side (pre-V2.2 behaviour, kept for safety).
    const sameDate = (chainByDate.get(deltaExpiry.expiry) || [])
      .filter(item => !pairedChainMonths.has(item.contract_month));
    if (sameDate.length === 1) {
      const match = sameDate[0];
      pairedChainMonths.add(match.contract_month);
      common.set(`${match.contract_month}|${deltaExpiry.expiry}`, {
        contract_month: match.contract_month,
        expiry: deltaExpiry.expiry,
        chain_expiry: match.expiry,
        delta_expiry: deltaExpiry.expiry,
        delta_contract_month: deltaExpiry.contract_month,
        match_type: "unique_expiry_date_label_mismatch"
      });
    }
  }

  const commonExpiries = [...common.values()]
    .filter(item => item.expiry >= requestedISO)
    .sort((a, b) =>
      a.expiry.localeCompare(b.expiry) ||
      String(a.contract_month ?? "").localeCompare(String(b.contract_month ?? ""))
    );
  const perExpiryCounts = new Map();
  for (const [rows, side] of [[chain, "chain_rows"], [deltaRows, "delta_rows"]]) {
    for (const row of rows) {
      const expiry = isoCompactDate(row.contract_expiry_date);
      if (!expiry) continue;
      const key = `${row.contract_month}|${expiry}`;
      const item = perExpiryCounts.get(key) || {
        contract_month: row.contract_month, expiry, chain_rows: 0, delta_rows: 0
      };
      item[side] += 1;
      perExpiryCounts.set(key, item);
    }
  }

  const sameDay = commonExpiries.filter(item => item.expiry === requestedISO);
  const future = commonExpiries.filter(item => item.expiry > requestedISO);
  const futureExact = future.filter(item => item.match_type === "exact_contract_month_and_expiry");
  const futureDateFallback = future.filter(item => item.match_type !== "exact_contract_month_and_expiry");
  return {
    requested_date: requestedISO,
    chain_expiries: chainExpiries,
    delta_expiries: deltaExpiries,
    common_expiries: commonExpiries,
    same_day_common_expiries: sameDay,
    future_common_expiries: future,
    future_exact_common_expiries: futureExact,
    future_date_fallback_common_expiries: futureDateFallback,
    per_expiry_row_counts: [...perExpiryCounts.values()].sort((a, b) =>
      a.expiry.localeCompare(b.expiry) || String(a.contract_month ?? "").localeCompare(String(b.contract_month ?? ""))
    )
  };
}

function findCommonExpiryWithDiagnostics(chain, deltaRows, requestedISO) {
  const diagnostics = buildExpirySelectionDiagnostics(chain, deltaRows, requestedISO);
  // V2.2: earliest future common expiry by Delta-authoritative expiry
  // date; same-day expiries are skipped (no positive time to expiry).
  const selected = diagnostics.future_common_expiries[0] || null;
  return {
    selected: selected ? {
      contract_month: selected.contract_month,
      expiry: selected.expiry,
      chain_expiry: selected.chain_expiry,
      delta_contract_month: selected.delta_contract_month
    } : null,
    diagnostics: {
      ...diagnostics,
      selected,
      selection_reason: selected
        ? (selected.match_type === "exact_contract_month_and_expiry"
            ? "earliest_future_exact_common_expiry"
            : "earliest_future_contract_month_match_delta_expiry_authoritative")
        : (diagnostics.same_day_common_expiries.length
            ? "same_day_common_expiry_rejected_no_positive_time_to_expiry"
            : "no_future_common_chain_delta_expiry")
    }
  };
}

function findCommonExpiry(chain, deltaRows, requestedISO) {
  return findCommonExpiryWithDiagnostics(chain, deltaRows, requestedISO).selected;
}

function filterExpiry(rows, expiry, allowLabelMismatch = false) {
  if (!expiry) return [];

  // V2.2: contract code is the identity. Chain rows of a holiday-shifted
  // contract carry the pre-shift label date, so filtering by expiry date
  // would drop them; filter by contract_month instead. The date match is
  // kept only for the label-mismatch fallback (codes differ, date unique),
  // where allowLabelMismatch is set by the Delta-side caller.
  return rows.filter(row => {
    if (expiry.contract_month && row.contract_month === expiry.contract_month) {
      return true;
    }
    if (expiry.delta_contract_month &&
        row.contract_month === expiry.delta_contract_month) {
      return true;
    }
    if (allowLabelMismatch) {
      return isoCompactDate(row.contract_expiry_date) === expiry.expiry;
    }
    return false;
  });
}

function calculateKeyLevelsForExpiry(chain, expiry) {
  const rows = filterExpiry(chain, expiry, false);

  const calls = rows.filter(
    r => r.type === "call" && Number(r.open_interest) > 0
  );
  const puts = rows.filter(
    r => r.type === "put" && Number(r.open_interest) > 0
  );

  if (!calls.length || !puts.length) {
    return {
      found: false,
      reason: "Primary chain expiry does not contain both Call and Put OI"
    };
  }

  const callWall = [...calls].sort(
    (a, b) =>
      b.open_interest - a.open_interest ||
      a.strike - b.strike
  )[0];

  const putWall = [...puts].sort(
    (a, b) =>
      b.open_interest - a.open_interest ||
      a.strike - b.strike
  )[0];

  const strikes = [...new Set(rows.map(r => r.strike))].sort((a, b) => a - b);

  const painTable = strikes.map(S => {
    let callPain = 0;
    let putPain = 0;

    for (const r of calls) {
      callPain += r.open_interest * Math.max(0, S - r.strike);
    }
    for (const r of puts) {
      putPain += r.open_interest * Math.max(0, r.strike - S);
    }

    return {
      strike: S,
      call_pain: callPain,
      put_pain: putPain,
      total_pain: callPain + putPain
    };
  });

  const maxPain = [...painTable].sort(
    (a, b) =>
      a.total_pain - b.total_pain ||
      a.strike - b.strike
  )[0];

  return {
    found: true,
    call_wall: {
      strike: callWall.strike,
      open_interest: callWall.open_interest
    },
    put_wall: {
      strike: putWall.strike,
      open_interest: putWall.open_interest
    },
    max_pain: {
      strike: maxPain.strike,
      total_pain: maxPain.total_pain,
      call_pain: maxPain.call_pain,
      put_pain: maxPain.put_pain
    },
    chain_stats: {
      rows: rows.length,
      call_rows: calls.length,
      put_rows: puts.length,
      strike_count: strikes.length
    }
  };
}


function findGammaFlipBracket(previousS, previousGex, currentS, currentGex) {
  if (
    !Number.isFinite(previousGex) ||
    !Number.isFinite(currentGex)
  ) {
    return null;
  }

  if (previousGex === 0) {
    return {
      lower_underlying: previousS,
      upper_underlying: previousS,
      estimated_underlying: previousS,
      lower_net_gex_1pct: previousGex,
      upper_net_gex_1pct: previousGex
    };
  }

  if (currentGex === 0) {
    return {
      lower_underlying: currentS,
      upper_underlying: currentS,
      estimated_underlying: currentS,
      lower_net_gex_1pct: currentGex,
      upper_net_gex_1pct: currentGex
    };
  }

  if (
    (previousGex < 0 && currentGex > 0) ||
    (previousGex > 0 && currentGex < 0)
  ) {
    const estimated =
      previousS +
      (-previousGex * (currentS - previousS)) /
      (currentGex - previousGex);

    return {
      lower_underlying: previousS,
      upper_underlying: currentS,
      estimated_underlying: estimated,
      lower_net_gex_1pct: previousGex,
      upper_net_gex_1pct: currentGex
    };
  }

  return null;
}

function summarizeExpiryOi(rows, type) {
  const contracts = rows.filter(row => row.type === type);
  let total = 0;
  let invalidRows = 0;

  for (const row of contracts) {
    const rawOi = row.open_interest;
    if (
      rawOi === null ||
      rawOi === undefined ||
      rawOi === "" ||
      typeof rawOi === "boolean"
    ) {
      invalidRows += 1;
      continue;
    }

    const oi = Number(rawOi);
    if (!Number.isFinite(oi) || oi < 0) {
      invalidRows += 1;
      continue;
    }
    total += oi;
  }

  return {
    rows: contracts.length,
    valid_rows: contracts.length - invalidRows,
    invalid_rows: invalidRows,
    total: invalidRows === 0 ? total : null
  };
}

function scanGammaFlipRange(
  totalGexAt,
  lower,
  upper,
  step,
  referenceUnderlying = (lower + upper) / 2
) {
  let previousS = lower;
  let previousGex = totalGexAt(previousS);
  const crossings = [];
  const diagnostics = {
    search_lower_underlying: lower,
    search_upper_underlying: upper,
    reference_underlying: referenceUnderlying,
    step,
    evaluations: 1,
    start_net_gex_1pct: previousGex,
    end_net_gex_1pct: previousGex,
    min_net_gex_1pct: Number.isFinite(previousGex) ? previousGex : null,
    max_net_gex_1pct: Number.isFinite(previousGex) ? previousGex : null,
    zero_crossings: 0,
    found: false
  };

  for (let S = lower + step; S <= upper + step / 2; S += step) {
    const currentGex = totalGexAt(S);
    diagnostics.evaluations += 1;
    diagnostics.end_net_gex_1pct = currentGex;

    if (Number.isFinite(currentGex)) {
      diagnostics.min_net_gex_1pct = diagnostics.min_net_gex_1pct === null
        ? currentGex : Math.min(diagnostics.min_net_gex_1pct, currentGex);
      diagnostics.max_net_gex_1pct = diagnostics.max_net_gex_1pct === null
        ? currentGex : Math.max(diagnostics.max_net_gex_1pct, currentGex);
    }

    const crossing = findGammaFlipBracket(previousS, previousGex, S, currentGex);
    if (crossing && !crossings.some(
      item => Math.abs(item.estimated_underlying - crossing.estimated_underlying) < 1e-8
    )) {
      crossings.push(crossing);
    }

    previousS = S;
    previousGex = currentGex;
  }

  crossings.sort(
    (a, b) =>
      Math.abs(a.estimated_underlying - referenceUnderlying) -
      Math.abs(b.estimated_underlying - referenceUnderlying)
  );
  const gammaFlip = crossings[0] || null;
  diagnostics.zero_crossings = crossings.length;
  diagnostics.found = crossings.length > 0;
  diagnostics.selected_crossing_distance = gammaFlip
    ? Math.abs(gammaFlip.estimated_underlying - referenceUnderlying)
    : null;

  return { gamma_flip: gammaFlip, diagnostics };
}

function buildGammaForCommonExpiry(
  chain,
  deltaRows,
  expiry,
  underlyingPrice,
  requestedISO
) {

  const chainRows =
    filterExpiry(chain, expiry, false);

  const deltaRowsForExpiry =
    filterExpiry(deltaRows, expiry, true);

  const expiryMetadata = {
    contract_month: expiry.contract_month ?? null,
    expiry_date: expiry.expiry ?? null,
    call_oi: summarizeExpiryOi(chainRows, "call"),
    put_oi: summarizeExpiryOi(chainRows, "put")
  };

  const chainKeys =
    new Set(
      chainRows.map(
        r => `${r.strike}|${r.type}`
      )
    );

  const deltaKeys =
    new Set(
      deltaRowsForExpiry
        .filter(
          r => Number.isFinite(Number(r.delta))
        )
        .map(
          r => `${r.strike}|${r.type}`
        )
    );

  let matched = 0;
  for (const key of chainKeys) {
    if (deltaKeys.has(key)) matched++;
  }

  if (!matched) {
    return {
      found: false,
      ...expiryMetadata,
      reason: "No overlapping Chain/Delta strike keys",
      chain_rows: chainRows.length,
      delta_rows: deltaRowsForExpiry.length,
      matched_strikes: 0
    };
  }

  if (
    !Number.isFinite(underlyingPrice) ||
    underlyingPrice <= 0
  ) {
    return {
      found: false,
      ...expiryMetadata,
      reason: "Underlying TAIEX spot/index price unavailable; TX futures price is not substituted",
      chain_rows: chainRows.length,
      delta_rows: deltaRowsForExpiry.length,
      matched_strikes: matched
    };
  }

  const days =
    daysToExpiry(expiry.expiry, requestedISO);

  if (!Number.isFinite(days) || days <= 0) {
    return {
      found: false,
      ...expiryMetadata,
      reason: "Gamma expiry is not in the future",
      chain_rows: chainRows.length,
      delta_rows: deltaRowsForExpiry.length,
      matched_strikes: matched
    };
  }

  const T = days / 365;
  const modeled = [];

  /*
   * GEX Diagnostic Counters
   * -----------------------
   * These counters are observability only. They do not alter
   * the existing GEX mathematics or production thresholds.
   */
  const gammaDiagnostics = {
    chain_rows: chainRows.length,
    delta_rows: deltaRowsForExpiry.length,
    matched_strike_keys: matched,
    positive_oi_settlement_eligible: 0,
    invalid_oi: 0,
    invalid_settlement: 0,
    below_intrinsic: 0,
    iv_failed: 0,
    iv_out_of_range: 0,
    gamma_failed: 0,
    modeled_contracts: 0
  };

  for (const r of chainRows) {

    const oi = Number(r.open_interest);
    const settlement = Number(r.settlement);

    if (!Number.isFinite(oi) || oi <= 0) {
      gammaDiagnostics.invalid_oi++;
      continue;
    }

    if (!Number.isFinite(settlement) || settlement <= 0) {
      gammaDiagnostics.invalid_settlement++;
      continue;
    }

    /*
     * Eligible means positive OI + positive settlement +
     * matching Chain/Delta key. Keep this explicit so the
     * diagnostic denominator can be reconciled with the
     * modeled-contract count.
     */
    if (deltaKeys.has(`${r.strike}|${r.type}`)) {
      gammaDiagnostics.positive_oi_settlement_eligible++;
    }

    const intrinsic =
      r.type === "call"
        ? Math.max(0, underlyingPrice - r.strike)
        : Math.max(0, r.strike - underlyingPrice);

    if (settlement + 1e-8 < intrinsic) {
      gammaDiagnostics.below_intrinsic++;
      continue;
    }

    const iv =
      impliedVolatilityFromPrice(
        r.type,
        settlement,
        underlyingPrice,
        r.strike,
        T,
        0
      );

    if (!Number.isFinite(iv)) {
      gammaDiagnostics.iv_failed++;
      continue;
    }

    if (iv <= 0 || iv > 5) {
      gammaDiagnostics.iv_out_of_range++;
      continue;
    }

    const gamma =
      bsGamma(
        underlyingPrice,
        r.strike,
        T,
        iv,
        0
      );

    if (!Number.isFinite(gamma) || gamma <= 0) {
      gammaDiagnostics.gamma_failed++;
      continue;
    }

    const gex1pct =
      gamma *
      oi *
      50 *
      underlyingPrice *
      underlyingPrice *
      0.01;

    gammaDiagnostics.modeled_contracts++;

    modeled.push({
      strike: r.strike,
      type: r.type,
      open_interest: oi,
      settlement,
      implied_volatility: iv,
      gamma,
      signed_gex_1pct:
        gex1pct *
        dealerGexSign(r.type)
    });
  }

  /*
   * Production quality gate:
   * GEX is considered usable only when a meaningful portion of
   * matched positive-OI contracts can be modeled from settlement.
   * This prevents a tiny surviving subset from producing a
   * misleading "usable" GEX result.
   */
  const matchedPositiveOiRows =
    chainRows.filter(r =>
      Number(r.open_interest) > 0 &&
      deltaKeys.has(`${r.strike}|${r.type}`) &&
      Number(r.settlement) > 0
    ).length;

  const modelCoverage =
    matchedPositiveOiRows > 0
      ? modeled.length / matchedPositiveOiRows
      : 0;

  const minimumCoverage = 0.50;

  if (
    !modeled.length ||
    modelCoverage < minimumCoverage
  ) {
    return {
      found: false,
      ...expiryMetadata,
      reason:
        !modeled.length
          ? "No valid option IV/Gamma could be modeled from settlement prices"
          : "GEX model coverage below production threshold",
      chain_rows: chainRows.length,
      delta_rows: deltaRowsForExpiry.length,
      matched_strikes: matched,
      modeled_contracts: modeled.length,
      eligible_contracts: matchedPositiveOiRows,
      model_coverage: modelCoverage,
      minimum_model_coverage: minimumCoverage,
      gamma_diagnostics: {
        ...gammaDiagnostics,
        modeled_contracts: modeled.length
      }
    };
  }

  const byStrike = new Map();

  for (const r of modeled) {
    const item =
      byStrike.get(r.strike) || {
        strike: r.strike,
        call_gex_1pct: 0,
        put_gex_1pct: 0,
        net_gex_1pct: 0,
        gross_gex_1pct: 0,
        call_oi: 0,
        put_oi: 0
      };

    if (r.type === "call") {
      item.call_gex_1pct += r.signed_gex_1pct;
      item.call_oi += r.open_interest;
    } else {
      item.put_gex_1pct += r.signed_gex_1pct;
      item.put_oi += r.open_interest;
    }

    item.net_gex_1pct =
      item.call_gex_1pct +
      item.put_gex_1pct;

    item.gross_gex_1pct =
      Math.abs(item.call_gex_1pct) +
      Math.abs(item.put_gex_1pct);

    byStrike.set(r.strike, item);
  }

  const levels =
    [...byStrike.values()]
      .sort((a, b) => a.strike - b.strike);

  const gammaWall =
    [...levels].sort(
      (a, b) =>
        Math.abs(b.net_gex_1pct) -
        Math.abs(a.net_gex_1pct) ||
        a.strike - b.strike
    )[0];

  const netGexCurrent =
    levels.reduce(
      (sum, x) =>
        sum + x.net_gex_1pct,
      0
    );

  const grossGexCurrent =
    levels.reduce(
      (sum, x) =>
        sum + x.gross_gex_1pct,
      0
    );

  const loS =
    underlyingPrice * 0.90;

  const hiS =
    underlyingPrice * 1.10;

  const step =
    Math.max(
      10,
      Math.round(
        underlyingPrice * 0.00025
      )
    );

  function totalGexAt(S) {
    let total = 0;

    for (const r of modeled) {
      const gamma =
        bsGamma(
          S,
          r.strike,
          T,
          r.implied_volatility,
          0
        );

      if (!Number.isFinite(gamma)) continue;

      total +=
        gamma *
        r.open_interest *
        50 *
        S *
        S *
        0.01 *
        dealerGexSign(r.type);
    }

    return total;
  }

  let previousS = loS;
  let previousGex = totalGexAt(previousS);
  let gammaFlip = null;
  const gammaFlipDiagnostics = {
    search_lower_underlying: loS,
    search_upper_underlying: hiS,
    step: step,
    evaluations: 1,
    start_net_gex_1pct: previousGex,
    end_net_gex_1pct: previousGex,
    min_net_gex_1pct: Number.isFinite(previousGex) ? previousGex : null,
    max_net_gex_1pct: Number.isFinite(previousGex) ? previousGex : null,
    zero_crossings: 0,
    found: false
  };

  for (
    let S = loS + step;
    S <= hiS + step / 2;
    S += step
  ) {

    const currentGex =
      totalGexAt(S);
    gammaFlipDiagnostics.evaluations += 1;
    gammaFlipDiagnostics.end_net_gex_1pct = currentGex;

    if (Number.isFinite(currentGex)) {
      gammaFlipDiagnostics.min_net_gex_1pct =
        gammaFlipDiagnostics.min_net_gex_1pct === null
          ? currentGex
          : Math.min(gammaFlipDiagnostics.min_net_gex_1pct, currentGex);
      gammaFlipDiagnostics.max_net_gex_1pct =
        gammaFlipDiagnostics.max_net_gex_1pct === null
          ? currentGex
          : Math.max(gammaFlipDiagnostics.max_net_gex_1pct, currentGex);
    }

    const crossing = findGammaFlipBracket(
      previousS,
      previousGex,
      S,
      currentGex
    );

    if (crossing) {
      gammaFlip = crossing;
      gammaFlipDiagnostics.zero_crossings += 1;
      gammaFlipDiagnostics.found = true;
      break;
    }

    previousS = S;
    previousGex = currentGex;
  }

  // Diagnostic only: the formal production Flip remains the existing +/-10% scan.
  const wideRange = scanGammaFlipRange(
    totalGexAt,
    underlyingPrice * 0.85,
    underlyingPrice * 1.15,
    step,
    underlyingPrice
  );

  return {
    found: true,
    model:
      "Black-Scholes Gamma using TAIFEX settlement-implied volatility",
    dealer_sign_convention:
      "calls positive / puts negative; customer-long dealer-short assumption",
    underlying_price: underlyingPrice,
    time_to_expiry_days: days,

    /*
     * Source metadata from the SAME Chain/Delta universe
     * actually used by this Gamma calculation.
     * These are diagnostic counters, not additional inputs
     * and do not alter the GEX mathematics.
     */
    chain_rows: chainRows.length,
    delta_rows: deltaRowsForExpiry.length,
    matched_strikes: matched,
    ...expiryMetadata,

    option_contracts_modeled: modeled.length,
    eligible_contracts: matchedPositiveOiRows,
    model_coverage: modelCoverage,
    gamma_diagnostics: {
      ...gammaDiagnostics,
      modeled_contracts: modeled.length
    },
    model_quality:
      modelCoverage >= minimumCoverage
        ? "usable"
        : "insufficient",
    gamma_wall: {
      strike: gammaWall.strike,
      net_gex_1pct: gammaWall.net_gex_1pct,
      gross_gex_1pct: gammaWall.gross_gex_1pct
    },
    gamma_flip: gammaFlip,
    gamma_flip_diagnostics: gammaFlipDiagnostics,
    gamma_flip_wide_range: wideRange.gamma_flip,
    gamma_flip_wide_range_diagnostics: wideRange.diagnostics,
    net_gex_1pct: netGexCurrent,
    gross_gex_1pct: grossGexCurrent,
    levels
  };
}

function buildDataQuality(chain, deltaRows, requestedISO, commonExpiry) {
  const chainExpiries = uniqueExpiries(chain, requestedISO);
  const deltaExpiries = uniqueExpiries(deltaRows, requestedISO);

  const deltaKeySet = new Set(
    deltaRows.map(r =>
      `${r.contract_month}|${r.type}|${r.strike}`
    )
  );

  let matched = 0;
  let unmatchedChain = 0;

  for (const r of chain) {
    const key =
      `${r.contract_month}|${r.type}|${r.strike}`;
    if (deltaKeySet.has(key)) matched++;
    else unmatchedChain++;
  }

  return {
    chain_contracts: chain.length,
    delta_rows: deltaRows.length,
    chain_expiry_count: chainExpiries.length,
    delta_expiry_count: deltaExpiries.length,
    matched_contract_keys: matched,
    unmatched_chain_contracts: unmatchedChain,
    common_expiry: commonExpiry || null,
    status:
      commonExpiry && matched > 0
        ? "usable"
        : "insufficient_overlap"
  };
}

async function fetchTXOChainForDate(taifexDate, options = {}) {
  // All Worker TXO Chain consumers share one bounded primary + OpenAPI path.
  const result = await fetchTXOChainForDateWithDeadline(taifexDate, options);

  if (!result.response.ok) {
    return {
      found: false,
      reason: `TAIFEX option chain HTTP ${result.response.status}`,
      raw_rows: 0,
      rows: [],
      error_code: result.error_code || "TXO_CHAIN_SOURCES_UNAVAILABLE",
      diagnostics: {
        primary_error: result.primary_error || null,
        primary_phase: result.primary_diagnostics?.phase || null,
        primary_fetch_headers_ms: result.primary_diagnostics?.fetch_headers_ms ?? null,
        primary_read_body_ms: result.primary_diagnostics?.read_body_ms ?? null,
        primary_total_ms: result.primary_diagnostics?.total_ms ?? null,
        primary_http_status: result.primary_diagnostics?.http_status ?? null,
        primary_content_type: result.primary_diagnostics?.content_type ?? null,
        primary_body_length: result.primary_diagnostics?.html_length ?? null,
        primary_raw_rows: result.primary_diagnostics?.extracted_rows ?? null,
        fallback_attempted: Boolean(result.fallback_diagnostics?.attempted),
        fallback_requested_date: result.fallback_diagnostics?.requested_date || null,
        fallback_returned_date: result.fallback_diagnostics?.returned_date || null,
        fallback_returned_rows: result.fallback_diagnostics?.returned_rows ?? 0,
        fallback_parsed_contracts: result.fallback_diagnostics?.parsed_contracts ?? 0,
        fallback_error: result.fallback_error || result.fallback_diagnostics?.error || null,
        fallback_duration_ms: result.fallback_duration_ms ?? result.fallback_diagnostics?.duration_ms ?? null,
        diagnostic_class: result.diagnostic_class || null
      }
    };
  }

  const parsed = parseTXOOptionChain(result.rows);

  return {
    found: parsed.found,
    raw_rows: result.rows.length,
    rows: parsed.data,
    error_code: parsed.found ? null : "TXO_CHAIN_PARSE_EMPTY",
    source: result.source || null,
    fallback: Boolean(result.fallback),
    source_url: result.source_url || null,
    diagnostics: {
      diagnostic_class: result.diagnostic_class || (result.fallback ? "PRIMARY_FAILED_FALLBACK_SUCCESS" : "PRIMARY_SUCCESS"),
      final_source: result.source || null,
      primary_error: result.primary_error || null,
      primary_phase: result.primary_diagnostics?.phase || null,
      primary_fetch_headers_ms: result.primary_diagnostics?.fetch_headers_ms ?? null,
      primary_read_body_ms: result.primary_diagnostics?.read_body_ms ?? null,
      primary_total_ms: result.primary_diagnostics?.total_ms ?? null,
      primary_http_status: result.primary_diagnostics?.http_status ?? null,
      primary_content_type: result.primary_diagnostics?.content_type ?? null,
      primary_body_length: result.primary_diagnostics?.html_length ?? null,
      primary_raw_rows: result.primary_diagnostics?.extracted_rows ?? null,
      fallback_attempted: Boolean(result.fallback_diagnostics?.attempted),
      fallback_requested_date: result.fallback_diagnostics?.requested_date || result.requested_date || null,
      fallback_returned_date: result.fallback_diagnostics?.returned_date || null,
      fallback_returned_rows: result.fallback_diagnostics?.returned_rows ?? 0,
      fallback_parsed_contracts: result.fallback_diagnostics?.parsed_contracts ?? 0,
      fallback_duration_ms: result.fallback_duration_ms ?? result.fallback_diagnostics?.duration_ms ?? 0,
      fallback_error: result.fallback_error || null,
      parser: parsed.diagnostics
    }
  };
}

function today() {
  return new Date().toISOString().slice(0, 10);
}

/* 台北曆日（抓取日；today() 是 UTC，半夜前後會差一天，資料標籤一律用這個）。 */
function taipeiToday() {
  return new Intl.DateTimeFormat("en-CA", {
    timeZone: "Asia/Taipei", year: "numeric", month: "2-digit", day: "2-digit"
  }).format(new Date());
}

/* TAIFEX 網站頁內實際資料日期（查詢表單預設值 queryDate input 優先，
   其次紅字日期段；ROC 與 ISO 皆吃）。抓不到回 null。
   背景：無參數頁面永遠回最新已發布，舊程式一律標 today()，
   假日後就變成舊值貼新標籤（2026-10-12 教訓）。 */
function pageDataDate(html) {
  if (!html) return null;
  let m = html.match(/name="queryDate"[^>]*value=['"](\d{4}\/\d{2}\/\d{2}|\d{3}\/\d{2}\/\d{2})['"]/);
  if (!m) m = html.match(/日期[:：]?\s*(\d{4}\/\d{2}\/\d{2}|\d{3}\/\d{2}\/\d{2})/);
  if (!m) return null;
  const p = m[1].split("/");
  if (p[0].length === 3) return `${Number(p[0]) + 1911}-${p[1]}-${p[2]}`;
  return `${p[0]}-${p[1]}-${p[2]}`;
}

async function institutionalEndpoint(
  path,
  dataset,
  market,
  session,
  parser,
  requestedDate = null
) {

  try {
    const normalizedRequestedDate = requestedDate
      ? normalizeQueryDate(requestedDate)
      : null;
    if (requestedDate && !normalizedRequestedDate) {
      return json({ ok: false, error: "Invalid date. Use YYYY-MM-DD." }, 400);
    }
    const requestPath = normalizedRequestedDate
      ? `${path}?doQuery=1&queryType=1&queryDate=${encodeURIComponent(normalizedRequestedDate)}`
      : path;
    let result =
      await fetchTAIFEX(requestPath);

    if (!result.response.ok) {
      if (path === "/cht/3/optContractsDate") {
        const fb = await fetchOpenAPIInstitutionalOptions();
        if (fb.found) {
          result = {
            response: fallbackResponseFromRows(fb.rows),
            html: `<openapi-fallback>${JSON.stringify(fb.rows)}</openapi-fallback>`,
            rows: fb.rows,
            source: "taifex_openapi",
            fallback: true,
            source_url: "https://openapi.taifex.com.tw/v1/MarketDataOfMajorInstitutionalTradersDetailsOfOptionsContractsBytheDate"
          };
        }
      }
    }

    if (!result.response.ok) {

      return json({
        ok: false,
        source: "TAIFEX",
        status: result.response.status,
        error: "TAIFEX request failed"
      }, 502);
    }

    const parsed = parser(result.rows);
    const isDayInstitutional = path === "/cht/3/futContractsDate";
    if (isDayInstitutional && parsed.found !== true) {
      return json({
        ok: false, source: "TAIFEX", dataset,
        error: "Futures institutional data is incomplete: require one valid row for each major institution",
        error_code: "FUTURES_INSTITUTIONAL_INCOMPLETE",
        parser: { version: "4.2", found: false, row_count: result.rows.length }
      }, 502);
    }
    const _pgd = pageDataDate(result.html);
    const _sourceDate = result.date || _pgd;
    const _date = _sourceDate || (isDayInstitutional ? null : taipeiToday());
    const _expectedDate = normalizedRequestedDate
      ? queryDateToISO(normalizedRequestedDate)
      : null;
    if (_expectedDate && _date !== _expectedDate) {
      return json({
        ok: false, source: "TAIFEX", dataset,
        error: `TAIFEX source date ${_date || "unknown"} != requested ${_expectedDate}`,
        error_code: "TAIFEX_DATE_MISMATCH",
        requested_date: _expectedDate,
        returned_date: _date,
        date_source: result.date ? "openapi" : _pgd ? "page" : "missing"
      }, 502);
    }
    return json({
      ok: true, source: "TAIFEX", dataset, market, session,
      date: _date,
      date_source: result.date ? "openapi" : _pgd ? "page" : _date ? "fetch-day" : "missing",
      data: parsed.data,
      parser: { version: isDayInstitutional ? "4.2" : "4.1",
        found: parsed.found, row_count: result.rows.length }
    });

  } catch (error) {

    return json({
      ok: false,
      source: "TAIFEX",
      error: String(error)
    }, 500);
  }
}

/* =========================
   Worker
========================= */

/* =========================
   V1.4 module-level snapshot collector (used by scheduled + endpoints).
========================= */

function validateSnapshotChain(rows) {
  const data = Array.isArray(rows) ? rows : [];
  const calls = data.filter(row => row && row.type === "call");
  const puts = data.filter(row => row && row.type === "put");
  const keys = new Set();
  const expiryGroups = new Map();
  let oiPresent = 0;

  for (const row of data) {
    const month = String(row.contract_month ?? "").trim();
    const expiry = isoCompactDate(row.contract_expiry_date);
    const strike = nullableNumber(row.strike);
    const type = row.type;
    if (!month || !expiry || strike === null || !["call", "put"].includes(type)) {
      continue;
    }
    const key = `${month}|${expiry}|${type}|${strike}`;
    keys.add(key);
    const expiryKey = `${month}|${expiry}`;
    if (!expiryGroups.has(expiryKey)) {
      expiryGroups.set(expiryKey, { call: new Set(), put: new Set() });
    }
    expiryGroups.get(expiryKey)[type].add(strike);
    if (nullableNumber(row.open_interest) !== null) oiPresent++;
  }

  const duplicateCount = data.length - keys.size;
  const mismatchedExpiries = [];
  for (const [expiry, sides] of expiryGroups.entries()) {
    if (sides.call.size !== sides.put.size ||
        [...sides.call].some(strike => !sides.put.has(strike))) {
      mismatchedExpiries.push(expiry);
    }
  }
  const oiCoverage = data.length ? oiPresent / data.length : 0;
  const checks = {
    row_count: data.length,
    call_count: calls.length,
    put_count: puts.length,
    unique_contracts: keys.size,
    duplicate_contracts: duplicateCount,
    expiry_groups: expiryGroups.size,
    mismatched_expiries: mismatchedExpiries,
    open_interest_coverage: oiCoverage
  };
  const found =
    data.length >= 100 &&
    calls.length >= 30 &&
    puts.length >= 30 &&
    duplicateCount === 0 &&
    expiryGroups.size > 0 &&
    mismatchedExpiries.length === 0 &&
    oiCoverage >= 0.95;

  return {
    found,
    checks,
    reason: found ? null : "Snapshot Chain failed minimum row, side, uniqueness, expiry-pair, or OI coverage validation"
  };
}

function snapshotWallsAreValid(walls) {
  return Boolean(
    walls && typeof walls === "object" &&
    Number.isFinite(nullableNumber(walls.call_wall?.strike)) &&
    Number.isFinite(nullableNumber(walls.put_wall?.strike)) &&
    Number.isFinite(nullableNumber(walls.max_pain?.strike)) &&
    walls.primary_expiry &&
    String(walls.primary_expiry.contract_month || "").trim() &&
    apiDateISO(walls.primary_expiry.expiry)
  );
}

function snapshotHasChainAndWalls(bundle) {
  if (!bundle || !Array.isArray(bundle.data?.chain) ||
      !snapshotWallsAreValid(bundle.data?.walls)) return false;
  return validateSnapshotChain(bundle.data.chain).found;
}

const SNAPSHOT_EXPECTED_DATASETS = [
  "top10fut", "top10opt", "chain",
  "fut_trade_day", "fut_trade_night", "opt_pos_day", "walls", "gex"
];
// Datasets whose upstream source carries no content date: refetching them
// on a later calendar day would silently store next-day content under the
// pending date, so cross-day catch-up must never touch them.
const SNAPSHOT_DATELESS_DATASETS = ["fut_trade_night", "opt_pos_day"];
const SNAPSHOT_OPTIONAL_DATASETS = ["fut_oi_day", "opt_split_day", "tx_day_ohlc"];
const SNAPSHOT_MAX_RETRIES = 4;

function snapshotDatasetAvailable(key, value) {
  if (key === "top10fut") {
    return Array.isArray(value) && rowsHaveSingleDate(value) &&
      value.every(row => row?.Contract === "TX" &&
        String(row.TypeOfTraders) === "0" &&
        nullableNumber(row.Top10Buy) !== null &&
        nullableNumber(row.Top10Sell) !== null);
  }
  if (key === "top10opt") {
    return Array.isArray(value) && rowsHaveSingleDate(value) &&
      value.every(row => row && row.Contract === "TXO" &&
        String(row.TypeOfTraders) === "0" &&
        ["買權", "賣權"].includes(row.CallPut) &&
        nullableNumber(row.Top10Buy) !== null &&
        nullableNumber(row.Top10Sell) !== null) &&
      ["買權", "賣權"].every(side => value.some(row => row.CallPut === side));
  }
  if (key === "chain") return validateSnapshotChain(value).found;
  if (key === "walls") return snapshotWallsAreValid(value);
  if (key === "gex") return snapshotGexIsValid(value);
  return Array.isArray(value) && value.length > 0;
}

function snapshotMissingDatasets(bundle) {
  const data = bundle?.data || {};
  return SNAPSHOT_EXPECTED_DATASETS.filter(key => {
    if (!snapshotDatasetAvailable(key, data[key])) return true;
    // Strict date identity: a GEX computed for another date never
    // satisfies this bundle, however valid its shape.
    if (key === "gex" && bundle?.date && data.gex.date !== bundle.date) {
      return true;
    }
    return false;
  });
}

// Which missing datasets a catch-up attempt may refetch. Same-day: all.
// Cross-day: only date-verifiable ones (walls derive from the dated chain).
function snapshotRetryPlan(missing, sameDay) {
  return missing.filter(key =>
    sameDay || !SNAPSHOT_DATELESS_DATASETS.includes(key));
}

// Pending state after one catch-up attempt that did not complete the
// bundle. Progress (fewer missing datasets) resets the no-progress
// counter; fills are monotonic so total attempts stay bounded.
function snapshotPendingAfterAttempt(pending, missingAfter, madeProgress, nowMs) {
  const retryCount = madeProgress ? 0 : Number(pending.retry_count || 0) + 1;
  if (retryCount >= SNAPSHOT_MAX_RETRIES) {
    return { status: "exhausted", retry_count: retryCount, next_retry_at: null,
             missing: missingAfter };
  }
  const waitMinutes = [30, 60, 60][Math.max(retryCount, 1) - 1];
  return {
    status: "pending",
    retry_count: retryCount,
    next_retry_at: new Date(nowMs + waitMinutes * 60 * 1000).toISOString(),
    missing: missingAfter
  };
}

// Best-effort KV regression guard. KV has no atomic compare-and-swap, so a
// concurrent write can still land after this final read; do not describe this
// as a lock or as full concurrency serialization. Any valid dataset already
// stored for this date is preserved when the new collection misses it.
function preserveSnapshotDatasetsFromLatest(bundle, latestRaw) {
  if (!latestRaw) return { bundle, action: "no_existing_bundle" };
  let latest;
  try {
    latest = JSON.parse(latestRaw);
  } catch (_) {
    return { bundle, action: "latest_bundle_invalid" };
  }
  if (!latest || latest.date !== bundle.date || !latest.data) {
    return { bundle, action: "latest_bundle_date_or_schema_mismatch" };
  }
  updateSnapshotBundleCoverage(latest);
  const latestComplete = latest.coverage.complete === true;
  bundle.data = bundle.data || {};
  const preserved = [];
  for (const key of [...SNAPSHOT_EXPECTED_DATASETS,
                     ...SNAPSHOT_OPTIONAL_DATASETS]) {
    const have = SNAPSHOT_OPTIONAL_DATASETS.includes(key)
      ? Boolean(bundle.data[key]) : snapshotDatasetAvailable(key, bundle.data[key]);
    const had = SNAPSHOT_OPTIONAL_DATASETS.includes(key)
      ? Boolean(latest.data[key]) : snapshotDatasetAvailable(key, latest.data[key]);
    if (!have && had) {
      bundle.data[key] = latest.data[key];
      preserved.push(key);
    }
  }
  if (preserved.includes("chain")) {
    if (latest.chain_recovered_at) bundle.chain_recovered_at = latest.chain_recovered_at;
    if (latest.chain_recovery_validation) {
      bundle.chain_recovery_validation = latest.chain_recovery_validation;
    }
  }
  if (latest.recovery && typeof latest.recovery === "object") {
    bundle.recovery = { ...latest.recovery, ...(bundle.recovery || {}) };
  }
  updateSnapshotBundleCoverage(bundle);
  if (latestComplete && bundle.collection_status !== "complete") {
    return { bundle: null, action: "skipped_complete_regression" };
  }
  return {
    bundle,
    action: preserved.length ? "preserved_existing_datasets" : "no_merge_needed",
    preserved
  };
}

function rowsHaveSingleDate(rows) {
  if (!Array.isArray(rows) || !rows.length) return false;
  const dates = rows.map(row => apiDateISO(row?.Date || row?.date));
  return dates.every(Boolean) && new Set(dates).size === 1;
}

function updateSnapshotBundleCoverage(bundle) {
  const missingDatasets = snapshotMissingDatasets(bundle);
  const availableDatasets = SNAPSHOT_EXPECTED_DATASETS.filter(
    key => !missingDatasets.includes(key));
  bundle.coverage = {
    expected: SNAPSHOT_EXPECTED_DATASETS,
    available: availableDatasets,
    missing: missingDatasets,
    complete: missingDatasets.length === 0
  };
  bundle.collection_status = bundle.coverage.complete ? "complete" : "partial";
  return bundle.coverage;
}

async function collectSnapshotTop10Fut(bundle) {
  try {
    const f = await fetchTAIFEXOpenAPI(
      "/OpenInterestOfLargeTradersFutures"
    );
    const txRows = f.rows.filter(r => r && r.Contract === "TX");
    const type0Rows = txRows.filter(r =>
      String(r.TypeOfTraders) === "0"
    );
    const top10Dates = [...new Set(type0Rows
      .map(row => apiDateISO(row.Date || row.date))
      .filter(Boolean))].sort();
    const selectedTop10Date = top10Dates[top10Dates.length - 1] || null;
    const selectedTop10Rows = selectedTop10Date
      ? type0Rows.filter(row => apiDateISO(row.Date || row.date) === selectedTop10Date)
      : [];

    bundle.diagnostics.top10fut = {
      endpoint: "/OpenInterestOfLargeTradersFutures",
      found: Boolean(f.found && selectedTop10Rows.length),
      source_format: f.source_format ?? null,
      http_status: f.response?.status ?? null,
      reason: f.reason || (!selectedTop10Rows.length ? "No dated TX TypeOfTraders=0 rows" : null),
      raw_row_count: f.rows.length,
      sample_keys: f.rows.length ? Object.keys(f.rows[0]).slice(0, 30) : [],
      tx_row_count: txRows.length,
      type0_row_count: type0Rows.length,
      selected_row_count: selectedTop10Rows.length,
      date: selectedTop10Date,
      available_dates: top10Dates,
      error: null,
      content_type: f.diagnostics?.content_type ?? null,
      body_length: f.diagnostics?.body_length ?? null,
      body_preview: f.diagnostics?.body_preview ?? null,
      parse_error: f.diagnostics?.parse_error ?? null
    };

    if (selectedTop10Rows.length) {
      bundle.data.top10fut = selectedTop10Rows;
    }
  } catch (error) {
    bundle.diagnostics.top10fut = {
      endpoint: "/OpenInterestOfLargeTradersFutures",
      found: false,
      error: error?.message || String(error)
    };
    /* keep partial bundle */
  }
}

async function collectSnapshotTop10Opt(bundle) {
  try {
    const o = await fetchOptionsTop10Rows();
    bundle.diagnostics.top10opt = {
      endpoint: "/OpenInterestOfLargeTradersOptions",
      found: Boolean(o.found),
      source: o.source || null,
      source_format: o.source_format || null,
      date: o.date || null,
      row_count: Array.isArray(o.rows) ? o.rows.length : 0,
      call_rows: (o.rows || []).filter(r => r.CallPut === "買權").length,
      put_rows: (o.rows || []).filter(r => r.CallPut === "賣權").length,
      reason: o.reason || null,
      ...(o.diagnostics || {})
    };
    if (o.found) bundle.data.top10opt = o.rows;
  } catch (error) {
    bundle.diagnostics.top10opt = {
      endpoint: "/OpenInterestOfLargeTradersOptions",
      found: false,
      error: error?.message || String(error)
    };
  }
}

/* 每日快照只做 1 次 Chain 請求；失敗後交由半小時 Cron 分批補抓，避免單次 Cron 累積 CPU。 */
async function collectSnapshotChain(bundle, taipeiISO, taifexSlash) {
  try {
    let c = { found: false };
    const maxAttempts = 1;
    for (let attempt = 1; attempt <= maxAttempts && !c.found; attempt++) {
      try {
        c = await fetchTXOChainForDate(taifexSlash);
        if (c.found) {
          c.validation = validateSnapshotChain(c.rows);
          if (!c.validation.found) {
            c.found = false;
            c.reason = c.validation.reason;
          }
        }
      } catch (error) {
        c = { found: false, reason: error?.message || String(error) };
      }
      console.log(JSON.stringify({
        event: "snapshot_chain_attempt",
        date: taipeiISO,
        attempt,
        max_attempts: maxAttempts,
        found: Boolean(c.found),
        chain_rows: Array.isArray(c.rows) ? c.rows.length : 0,
        error_code: c.error_code || null,
        reason: c.reason || null,
        validation: c.validation?.checks || null,
        ...(c.diagnostics || {})
      }));
      if (!c.found && attempt < maxAttempts) {
        await new Promise(r => setTimeout(r, 3000));
      }
    }
    bundle.diagnostics.chain = {
      found: Boolean(c.found),
      attempts: c.found ? undefined : maxAttempts,
      row_count: Array.isArray(c.rows) ? c.rows.length : 0,
      reason: c.reason || null,
      error_code: c.error_code || null,
      validation: c.validation?.checks || null,
      upstream: c.diagnostics || null
    };
    if (c.found) bundle.data.chain = c.rows;
    else console.log(JSON.stringify({
      event: "snapshot_chain_exhausted",
      date: taipeiISO,
      attempts: maxAttempts,
      error_code: c.error_code || null,
      reason: c.reason || null,
      validation: c.validation?.checks || null
    }));
  } catch (error) {
    bundle.diagnostics.chain = {
      found: false,
      reason: error?.message || String(error)
    };
    console.log(JSON.stringify({
      event: "snapshot_chain_collector_error",
      date: taipeiISO,
      error: error?.message || String(error)
    }));
  }
}

const SNAPSHOT_INSTITUTIONAL_PATHS = [
  ["fut_trade_day", "/cht/3/futContractsDate", () => parseFuturesInstitutional],
  ["fut_trade_night", "/cht/3/futContractsDateAh", () => parseFuturesInstitutional],
  ["opt_pos_day", "/cht/3/optContractsDate", () => parseOptionsInstitutional]
];


// V2.3: TXO day Call/Put institutional split parser (same row logic as
// /options-day-call-put handler), for evening bundle collection.
function parseOptionsCallPut(rows) {
  const call = [], put = [];
  let currentType = null, inTXO = false;
  for (const row of rows || []) {
    if (row.includes("臺指選擇權")) inTXO = true;
    else if (row.some(x => typeof x === "string" && x.includes("選擇權") && !x.includes("臺指"))
             && (row.includes("買權") || row.includes("賣權"))) inTXO = false;
    if (row.includes("買權")) currentType = "call";
    if (row.includes("賣權")) currentType = "put";
    if (!inTXO || !currentType) continue;
    if (row.some(x => typeof x === "string" && x.includes("小計"))) continue;
    const idx = row.findIndex(x => x === "自營商" || x === "投信" || x === "外資");
    if (idx < 0) continue;
    const institution = institutionCode(row[idx]);
    if (!institution) continue;
    const v = row.slice(idx + 1);
    const item = { institution, long_volume: number(v[0]), long_amount: number(v[1]),
      short_volume: number(v[2]), short_amount: number(v[3]),
      net_volume: number(v[4]), net_amount: number(v[5]) };
    if ([item.long_volume, item.short_volume, item.net_volume]
        .some(x => x === null || !Number.isFinite(x))) continue;
    (currentType === "call" ? call : put).push(item);
  }
  const okSide = a => a.length === 3 &&
    ["foreign", "investment_trust", "dealer"].every(k => a.some(r => r.institution === k));
  return { found: okSide(call) && okSide(put), data: { call, put } };
}

async function collectSnapshotInstitutional(bundle, taipeiISO, keys) {
  for (const [key, path, parserOf] of SNAPSHOT_INSTITUTIONAL_PATHS) {
    if (!keys.includes(key)) continue;
    try {
      const r = await fetchTAIFEX(path);
      const sourceDateMatches = key !== "fut_trade_day" || r.date === taipeiISO;
      let found = false;
      if (r.response.ok && sourceDateMatches) {
        const parsed = parserOf()(r.rows);
        if (parsed.found) {
          bundle.data[key] = parsed.data;
          found = true;
          // V2.3 optional: OI columns live on the same futContractsDate page.
          if (key === "fut_trade_day") {
            const oi = parseFuturesInstitutionalOI(r.rows);
            if (oi.found) bundle.data.fut_oi_day = oi.data;
            bundle.diagnostics.fut_oi_day = { found: oi.found, optional: true,
              source_date: r.date || null };
          }
        }
      }
      bundle.diagnostics[key] = {
        found,
        http_status: r.response?.status ?? null,
        source_date: r.date || null,
        reason: found ? null
          : !r.response.ok ? "upstream_http_error"
          : !sourceDateMatches ? "source_date_mismatch"
          : "parse_incomplete"
      };
    } catch (error) {
      bundle.diagnostics[key] = {
        found: false,
        error: error?.message || String(error)
      };
      /* keep partial bundle */
    }
  }
  // V2.3 optional: day Call/Put split via dated callsAndPutsDate query.
  if (keys.includes("opt_pos_day") && !bundle.data.opt_split_day) {
    try {
      const q = encodeURIComponent(taipeiISO.replace(/-/g, "/"));
      const r = await fetchTAIFEX(
        `/cht/3/callsAndPutsDate?doQuery=1&queryType=1&queryDate=${q}`);
      const srcDate = pageDataDate(r.html);
      const parsed = (r.response.ok && srcDate === taipeiISO)
        ? parseOptionsCallPut(r.rows) : { found: false };
      if (parsed.found) bundle.data.opt_split_day = parsed.data;
      bundle.diagnostics.opt_split_day = { found: Boolean(parsed.found),
        optional: true, http_status: r.response?.status ?? null,
        source_date: srcDate || null };
    } catch (error) {
      bundle.diagnostics.opt_split_day = { found: false, optional: true,
        error: error?.message || String(error) };
    }
  }
}

function snapshotGexIsValid(gex) {
  return Boolean(
    gex && typeof gex === "object" && gex.found === true &&
    apiDateISO(gex.date) &&
    Array.isArray(gex.levels) && gex.levels.length > 0 &&
    gex.levels.every(row => row &&
      Number.isFinite(nullableNumber(row.strike)) &&
      Number(row.strike) > 0 &&
      Number.isFinite(nullableNumber(row.net_gex_1pct)) &&
      Number.isFinite(nullableNumber(row.gross_gex_1pct))) &&
    Number.isFinite(nullableNumber(gex.net_gex_1pct)) &&
    Number.isFinite(nullableNumber(gex.gross_gex_1pct)) &&
    Number.isFinite(nullableNumber(gex.gamma_wall?.strike))
  );
}

// V2.0: compute GEX detail at evening collection and store it in the
// bundle. Reuses the chain already collected into this bundle when
// present (no second chain fetch); otherwise fetches the dated chain.
// Delta and TAIEX close are fetched for the bundle date only, so the
// stored GEX carries strict date identity and cross-day catch-up is
// safe. Bounded by a 45s deadline; failure leaves the dataset missing
// for catch-up, never a partial/fabricated GEX.
async function collectSnapshotGex(bundle, taipeiISO) {
  const startedAt = Date.now();
  const options = { deadlineAt: startedAt + 120000 };
  try {
    let chainRows = null;
    if (Array.isArray(bundle.data.chain)) {
      const parsed = parseTXOOptionChain(bundle.data.chain);
      if (parsed.found) chainRows = parsed.data;
    }
    if (!chainRows) {
      const slash = taipeiISO.replace(/-/g, "/");
      const chainResult = await fetchTXOChainForDateWithDeadline(slash, options);
      if (!chainResult.response.ok) {
        bundle.diagnostics.gex = { found: false, stage: "chain_fetch",
          error_code: chainResult.error_code || "TXO_CHAIN_SOURCES_UNAVAILABLE" };
        return;
      }
      const parsed = parseTXOOptionChain(chainResult.rows);
      if (!parsed.found) {
        bundle.diagnostics.gex = { found: false, stage: "chain_parse",
          error_code: "TXO_CHAIN_PARSE_FAILED" };
        return;
      }
      chainRows = parsed.data;
    }
    const [deltaResult, taiexResult] = await Promise.all([
      fetchTXODeltaForDate(taipeiISO, options),
      fetchTAIEXCloseForDate(taipeiISO, options)
    ]);
    if (!deltaResult.found) {
      bundle.diagnostics.gex = { found: false, stage: "delta_fetch",
        error_code: "TXO_DELTA_FETCH_FAILED",
        reason: deltaResult.reason || null };
      return;
    }
    const expirySelection = findCommonExpiryWithDiagnostics(
      chainRows, deltaResult.rows, taipeiISO);
    const gammaExpiry = expirySelection.selected;
    const gamma = gammaExpiry && taiexResult.found
      ? buildGammaForCommonExpiry(chainRows, deltaResult.rows,
          gammaExpiry, taiexResult.close, taipeiISO)
      : { found: false,
          reason: !gammaExpiry
            ? "No future common Chain/Delta expiry"
            : (taiexResult.reason || "TAIEX underlying price unavailable") };
    gamma.expiry_selection_diagnostics = expirySelection.diagnostics;
    if (gamma.found) {
      gamma.date = taipeiISO;
      gamma.source = "snapshot_evening_collection";
      if (snapshotGexIsValid(gamma)) {
        bundle.data.gex = gamma;
        bundle.diagnostics.gex = { found: true, date: taipeiISO,
          modeled_contracts: gamma.option_contracts_modeled ?? null,
          duration_ms: Date.now() - startedAt };
        return;
      }
      bundle.diagnostics.gex = { found: false, stage: "gex_validation",
        reason: "computed GEX failed bundle identity validation" };
      return;
    }
    bundle.diagnostics.gex = { found: false, stage: "gex_calculation",
      reason: gamma.reason || null,
      duration_ms: Date.now() - startedAt };
  } catch (error) {
    bundle.diagnostics.gex = { found: false,
      error: error?.message || String(error) };
  }
}

function deriveSnapshotWalls(bundle, taipeiISO) {
  try {
    if (bundle.data.chain && !snapshotWallsAreValid(bundle.data.walls)) {
      const kl = calculateTXOKeyLevels(
        bundle.data.chain,
        taipeiISO
      );
      if (kl.found) {
        bundle.data.walls = {
          call_wall: kl.call_wall,
          put_wall: kl.put_wall,
          max_pain: kl.max_pain,
          primary_expiry: kl.primary_expiry
        };
      }
    }
  } catch (_) { /* keep partial bundle */ }
}


// V2.3 coverage audit: TX day-session OHLC. Evening collection runs
// during the night session; the futDailyMarketExcel page then carries
// the attributed next-day date in some fields, so require the page
// data date to equal the bundle date and store regular_volume only
// (total_volume would include partial night volume). Python seeds
// futures-price from this only when live endpoint fails/is absent
// via snapshot-first seed; strict shape validated Python-side.
async function collectSnapshotTxDay(bundle, taipeiISO) {
  if (bundle.data.tx_day_ohlc) return;
  try {
    const r = await fetchTAIFEX("/cht/3/futDailyMarketExcel?commodity_id=TX");
    const srcDate = pageDataDate(r.html);
    const rows = (r.response.ok && srcDate === taipeiISO)
      ? parseTXMarket(r.rows).filter(x =>
          x.contract_month && [x.open, x.high, x.low, x.close,
            x.regular_volume].every(v => Number.isFinite(v)))
      : [];
    if (rows.length) {
      bundle.data.tx_day_ohlc = { date: taipeiISO, rows };
    }
    bundle.diagnostics.tx_day_ohlc = { found: rows.length > 0,
      optional: true, http_status: r.response?.status ?? null,
      source_date: srcDate || null };
  } catch (error) {
    bundle.diagnostics.tx_day_ohlc = { found: false, optional: true,
      error: error?.message || String(error) };
  }
}

// Collect only the listed datasets into bundle.data (diagnostics updated).
// walls are derived from the chain already in the bundle when present.
async function collectSnapshotDatasets(bundle, taipeiISO, keys) {
  const slash = taipeiISO.replace(/-/g, "/");
  if (keys.includes("top10fut")) await collectSnapshotTop10Fut(bundle);
  if (keys.includes("top10opt")) await collectSnapshotTop10Opt(bundle);
  if (keys.includes("chain")) await collectSnapshotChain(bundle, taipeiISO, slash);
  const institutionalKeys = keys.filter(key =>
    SNAPSHOT_INSTITUTIONAL_PATHS.some(([k]) => k === key));
  if (institutionalKeys.length) {
    await collectSnapshotInstitutional(bundle, taipeiISO, institutionalKeys);
  }
  if (keys.includes("walls") || keys.includes("chain")) {
    deriveSnapshotWalls(bundle, taipeiISO);
  }
  if (keys.includes("gex")) await collectSnapshotGex(bundle, taipeiISO);
  await collectSnapshotTxDay(bundle, taipeiISO);
}

async function createSnapshotPending(env, date, missing, reason) {
  const pendingKey = `snapshot-pending:${date}`;
  const now = Date.now();
  // Preserve an existing marker's retry progress; daily collection must
  // not reset the bounded-retry counter.
  let existing = null;
  try {
    const raw = await env.SNAPSHOTS.get(pendingKey);
    if (raw) existing = JSON.parse(raw);
  } catch (_) { existing = null; }
  if (existing && existing.date === date && existing.status === "pending" &&
      Number.isInteger(Number(existing.retry_count))) {
    existing.missing = missing;
    existing.updated_at = new Date(now).toISOString();
    existing.last_error = reason || existing.last_error || "snapshot_incomplete";
    await env.SNAPSHOTS.put(pendingKey, JSON.stringify(existing));
    return existing;
  }
  const pending = {
    date,
    status: "pending",
    retry_count: 0,
    max_retries: SNAPSHOT_MAX_RETRIES,
    missing,
    next_retry_at: new Date(now + 30 * 60 * 1000).toISOString(),
    created_at: new Date(now).toISOString(),
    updated_at: new Date(now).toISOString(),
    last_error: reason || "snapshot_incomplete"
  };
  await env.SNAPSHOTS.put(pendingKey, JSON.stringify(pending));
  return pending;
}

async function retryPendingSnapshot(env, date, todayISO) {
  const pendingKey = `snapshot-pending:${date}`;
  const snapshotKey = `snapshot:${date}`;
  const raw = await env.SNAPSHOTS.get(pendingKey);
  if (!raw) return;

  let pending;
  try {
    pending = JSON.parse(raw);
  } catch (error) {
    const invalidMarker = {
      date,
      status: "manual_review",
      retry_count: SNAPSHOT_MAX_RETRIES,
      max_retries: SNAPSHOT_MAX_RETRIES,
      next_retry_at: null,
      updated_at: new Date().toISOString(),
      last_error: "pending_marker_invalid_json"
    };
    await env.SNAPSHOTS.put(pendingKey, JSON.stringify(invalidMarker));
    console.log(JSON.stringify({
      event: "snapshot_pending_invalid",
      date,
      error: error?.message || String(error)
    }));
    return;
  }

  const retryCountValue = Number(pending.retry_count);
  const dueAt = Date.parse(pending.next_retry_at || "");
  if (pending.date !== date || pending.status !== "pending") {
    console.log(JSON.stringify({
      event: "snapshot_pending_state_skipped",
      date,
      marker_date: pending.date || null,
      status: pending.status || null
    }));
    return;
  }
  if (!Number.isInteger(retryCountValue) || retryCountValue < 0 ||
      retryCountValue >= SNAPSHOT_MAX_RETRIES || !Number.isFinite(dueAt)) {
    pending.status = "manual_review";
    pending.retry_count = SNAPSHOT_MAX_RETRIES;
    pending.next_retry_at = null;
    pending.updated_at = new Date().toISOString();
    pending.last_error = "pending_marker_state_invalid_or_exhausted";
    await env.SNAPSHOTS.put(pendingKey, JSON.stringify(pending));
    console.log(JSON.stringify({
      event: "snapshot_pending_state_invalid",
      date,
      retry_count: pending.retry_count,
      next_retry_at: pending.next_retry_at
    }));
    return;
  }

  const now = Date.now();
  if (now + 5 * 60 * 1000 < dueAt) {
    console.log(JSON.stringify({
      event: "snapshot_pending_not_due",
      date,
      next_retry_at: pending.next_retry_at
    }));
    return;
  }

  const snapshotRaw = await env.SNAPSHOTS.get(snapshotKey);
  if (!snapshotRaw) {
    pending.status = "manual_review";
    pending.last_error = "snapshot_bundle_missing";
    pending.next_retry_at = null;
    pending.updated_at = new Date(now).toISOString();
    await env.SNAPSHOTS.put(pendingKey, JSON.stringify(pending));
    console.log(JSON.stringify({ event: "snapshot_pending_bundle_missing", date }));
    return;
  }

  let bundle;
  try {
    bundle = JSON.parse(snapshotRaw);
  } catch (error) {
    pending.status = "manual_review";
    pending.last_error = "snapshot_bundle_invalid";
    pending.next_retry_at = null;
    pending.updated_at = new Date(now).toISOString();
    await env.SNAPSHOTS.put(pendingKey, JSON.stringify(pending));
    console.log(JSON.stringify({
      event: "snapshot_pending_bundle_invalid",
      date,
      error: error?.message || String(error)
    }));
    return;
  }
  if (!bundle || bundle.date !== date || !bundle.data) {
    pending.status = "manual_review";
    pending.last_error = "snapshot_bundle_date_or_schema_mismatch";
    pending.next_retry_at = null;
    pending.updated_at = new Date(now).toISOString();
    await env.SNAPSHOTS.put(pendingKey, JSON.stringify(pending));
    console.log(JSON.stringify({
      event: "snapshot_pending_bundle_mismatch", date
    }));
    return;
  }

  updateSnapshotBundleCoverage(bundle);
  const missingBefore = bundle.coverage.missing;
  if (!missingBefore.length) {
    await env.SNAPSHOTS.delete(pendingKey);
    console.log(JSON.stringify({
      event: "snapshot_pending_already_complete",
      date,
      collection_status: bundle.collection_status
    }));
    return;
  }

  const sameDay = date === todayISO;
  const plan = snapshotRetryPlan(missingBefore, sameDay);
  if (!plan.length) {
    // Only dateless datasets remain and the date has rolled over:
    // refetching would store next-day content under this date.
    pending.status = "manual_review";
    pending.missing = missingBefore;
    pending.last_error = "dateless_datasets_unrecoverable_after_date_rollover";
    pending.next_retry_at = null;
    pending.updated_at = new Date(now).toISOString();
    await env.SNAPSHOTS.put(pendingKey, JSON.stringify(pending));
    console.log(JSON.stringify({
      event: "snapshot_pending_dateless_unrecoverable",
      date,
      missing: missingBefore
    }));
    return;
  }

  // Collect into a scratch bundle; seed the existing chain so walls can
  // be derived without refetching it. collected_at of the stored bundle
  // is never rewritten (Python trust_pos depends on it); per-dataset
  // recovery times are recorded additively in bundle.recovery.
  const scratch = { date, data: {}, diagnostics: {} };
  if (plan.includes("walls") && !plan.includes("chain") &&
      snapshotDatasetAvailable("chain", bundle.data.chain)) {
    scratch.data.chain = bundle.data.chain;
  }
  await collectSnapshotDatasets(scratch, date, plan);

  // KV has no compare-and-swap. Re-read immediately before the patch so
  // a concurrent daily collection is not overwritten with this retry's
  // older copy of unrelated datasets. This narrows, but cannot eliminate,
  // the final read/write race inherent to KV.
  const latestRaw = await env.SNAPSHOTS.get(snapshotKey);
  if (!latestRaw) {
    console.log(JSON.stringify({
      event: "snapshot_pending_recovery_write_skipped",
      date,
      reason: "snapshot_bundle_disappeared"
    }));
    return;
  }
  let latestBundle;
  try {
    latestBundle = JSON.parse(latestRaw);
  } catch (error) {
    console.log(JSON.stringify({
      event: "snapshot_pending_recovery_write_skipped",
      date,
      reason: "latest_snapshot_invalid_json"
    }));
    return;
  }
  if (!latestBundle || latestBundle.date !== date || !latestBundle.data) {
    console.log(JSON.stringify({
      event: "snapshot_pending_recovery_write_skipped",
      date,
      reason: "latest_snapshot_date_or_schema_mismatch"
    }));
    return;
  }

  const recoveredAt = new Date().toISOString();
  const filled = [];
  for (const key of plan) {
    if (!snapshotDatasetAvailable(key, latestBundle.data[key]) &&
        snapshotDatasetAvailable(key, scratch.data[key])) {
      latestBundle.data[key] = scratch.data[key];
      filled.push(key);
    }
  }
  if (filled.includes("chain")) {
    latestBundle.chain_recovered_at = recoveredAt;
    latestBundle.chain_recovery_validation =
      scratch.diagnostics.chain?.validation || null;
  }
  if (filled.length) {
    latestBundle.recovery = { ...(latestBundle.recovery || {}) };
    for (const key of filled) latestBundle.recovery[key] = recoveredAt;
  }
  latestBundle.diagnostics = {
    ...(latestBundle.diagnostics || {}),
    ...scratch.diagnostics
  };
  updateSnapshotBundleCoverage(latestBundle);
  await env.SNAPSHOTS.put(snapshotKey, JSON.stringify(latestBundle));

  const missingAfter = latestBundle.coverage.missing;
  if (!missingAfter.length) {
    await env.SNAPSHOTS.delete(pendingKey);
    console.log(JSON.stringify({
      event: "snapshot_pending_recovered",
      date,
      filled,
      collection_status: latestBundle.collection_status,
      coverage: latestBundle.coverage
    }));
    return;
  }

  const madeProgress = missingAfter.length < missingBefore.length;
  const next = snapshotPendingAfterAttempt(
    pending, missingAfter, madeProgress, Date.now());
  pending.status = next.status;
  pending.retry_count = next.retry_count;
  pending.next_retry_at = next.next_retry_at;
  pending.missing = missingAfter;
  pending.last_error = "snapshot_datasets_still_missing:" + missingAfter.join(",");
  pending.updated_at = new Date().toISOString();
  await env.SNAPSHOTS.put(pendingKey, JSON.stringify(pending));
  console.log(JSON.stringify({
    event: "snapshot_pending_retry_incomplete",
    date,
    filled,
    missing: missingAfter,
    retry_count: pending.retry_count,
    max_retries: SNAPSHOT_MAX_RETRIES,
    status: pending.status,
    next_retry_at: pending.next_retry_at
  }));
}

async function collectSnapshotBundle(taipeiISO, taifexSlash) {
  const bundle = {
    version: "1.4",
    date: taipeiISO,
    collected_at: new Date().toISOString(),
    data: {},
    diagnostics: {}
  };
  await collectSnapshotDatasets(
    bundle, taipeiISO, SNAPSHOT_EXPECTED_DATASETS);
  updateSnapshotBundleCoverage(bundle);
  return bundle;
}

function taipeiTodayISO(when = null) {
  const t = when ? new Date(when) : new Date();
  const tp = new Date(t.getTime() + 8 * 3600 * 1000);
  return tp.toISOString().slice(0, 10);
}

export default {

  /* Daily snapshot + pending catch-up Crons. Requires SNAPSHOTS KV. */
  async scheduled(event, env) {
    try {
      const nowTaipei = new Date(Date.now() + 8 * 3600 * 1000);
      const wd = nowTaipei.getUTCDay();
      if (wd === 0 || wd === 6) return;
      if (!env || !env.SNAPSHOTS) {
        throw new Error("SNAPSHOTS KV binding is missing");
      }

      const iso = nowTaipei.toISOString().slice(0, 10);
      if (event?.cron === "*/30 * * * *") {
        await retryPendingSnapshot(env, iso, iso);
        // Yesterday's pending gets one more bounded chance for
        // date-verifiable datasets only (see snapshotRetryPlan).
        const yesterday = new Date(nowTaipei.getTime() - 24 * 3600 * 1000)
          .toISOString().slice(0, 10);
        await retryPendingSnapshot(env, yesterday, iso);
        return;
      }

      const slash = iso.replace(/-/g, "/");
      let bundle = await collectSnapshotBundle(iso, slash);
      const snapshotKey = `snapshot:${iso}`;
      const pendingKey = `snapshot-pending:${iso}`;
      let previousStatus = "missing";
      const existingRaw = await env.SNAPSHOTS.get(snapshotKey);
      if (existingRaw) {
        try {
          previousStatus = JSON.parse(existingRaw).collection_status || "unknown";
        } catch (error) {
          previousStatus = "invalid";
          console.log(JSON.stringify({
            event: "snapshot_existing_kv_invalid",
            date: iso,
            key: snapshotKey,
            error: error?.message || String(error)
          }));
        }
      }

      let kvWrite = "written";
      const latestRaw = await env.SNAPSHOTS.get(snapshotKey);
      const guarded = preserveSnapshotDatasetsFromLatest(bundle, latestRaw);
      if (guarded.bundle) {
        bundle = guarded.bundle;
        kvWrite = guarded.action === "no_existing_bundle" ||
          guarded.action === "no_merge_needed"
          ? "written" : guarded.action;
        await env.SNAPSHOTS.put(snapshotKey, JSON.stringify(bundle));
      } else {
        // Existing complete bundle wins; never regress it.
        kvWrite = guarded.action;
        bundle = JSON.parse(latestRaw);
        updateSnapshotBundleCoverage(bundle);
      }

      const missing = bundle.coverage?.missing || snapshotMissingDatasets(bundle);
      let pendingCreated = false;
      if (!missing.length) {
        try {
          await env.SNAPSHOTS.delete(pendingKey);
        } catch (error) {
          console.log(JSON.stringify({
            event: "snapshot_pending_cleanup_failed",
            date: iso,
            error: error?.message || String(error)
          }));
        }
      } else {
        await createSnapshotPending(
          env, iso, missing,
          "snapshot_datasets_missing:" + missing.join(","));
        pendingCreated = true;
      }

      console.log(JSON.stringify({
        event: "snapshot_cron_result",
        date: iso,
        collection_status: bundle.collection_status || "unknown",
        coverage: bundle.coverage || null,
        kv_write: kvWrite,
        previous_status: previousStatus,
        pending_created: pendingCreated
      }));
    } catch (error) {
      console.log(JSON.stringify({
        event: "snapshot_cron_failed",
        cron: event?.cron || null,
        error: error?.message || String(error)
      }));
      throw error;
    }
  },

  async fetch(request, env) {

    const url = new URL(request.url);

    if (request.method !== "GET") {
      return json({
        ok: false,
        error: "GET only"
      }, 405);
    }

    /* HEALTH */

    if (url.pathname === "/health") {

      return json({
        ok: true,
        service: "taifex-proxy",
        taifex: true,
        version: "V2.3 — bundle optional fut_oi_day/opt_split_day/tx_day_ohlc"
      });
    }

    /* TX 夜盤三大法人 */

    if (
      url.pathname ===
      "/futures-institutional-after-hours"
    ) {

      return institutionalEndpoint(
        "/cht/3/futContractsDateAh",
        "futures_institutional_after_hours",
        "TX",
        "after_hours",
        parseFuturesInstitutional
      );
    }

    /* TX 日盤三大法人 */

    if (
      url.pathname ===
      "/futures-institutional"
    ) {

      return institutionalEndpoint(
        "/cht/3/futContractsDate",
        "futures_institutional",
        "TX",
        "regular",
        parseFuturesInstitutional,
        url.searchParams.get("date")
      );
    }

    /* TX 行情 */

    if (
      url.pathname ===
      "/futures-price"
    ) {

      try {

        const result =
          await fetchTAIFEX(
            "/cht/3/futDailyMarketExcel?commodity_id=TX"
          );

        if (!result.response.ok) {

          return json({
            ok: false,
            source: "TAIFEX",
            status: result.response.status,
            error: "TAIFEX request failed"
          }, 502);
        }

        const data =
          parseTXMarket(result.rows);

        const _pgd = pageDataDate(result.html);

        return json({
          ok: true,
          source: "TAIFEX",
          dataset: "futures_market",
          market: "TX",
          date: _pgd || taipeiToday(),
          date_source: _pgd ? "page" : "fetch-day",
          data,
          parser: {
            version: "4.1",
            row_count: result.rows.length,
            contracts: data.length
          }
        });

      } catch (error) {

        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    /* TX 夜盤行情 */

    if (
      url.pathname ===
      "/futures-price-after-hours"
    ) {

      try {

        const result =
          await fetchTAIFEX(
            "/cht/3/futDailyMarketExcel?commodity_id=TX"
          );

        if (!result.response.ok) {

          return json({
            ok: false,
            source: "TAIFEX",
            status: result.response.status,
            error: "TAIFEX request failed"
          }, 502);
        }

        const data =
          parseTXMarket(result.rows);

        const _pgd = pageDataDate(result.html);

        return json({
          ok: true,
          source: "TAIFEX",
          dataset: "futures_market_after_hours",
          market: "TX",
          session: "after_hours",
          date: _pgd || taipeiToday(),
          date_source: _pgd ? "page" : "fetch-day",

          data: data.map(x => ({
            contract_month:
              x.contract_month,
            after_hours_volume:
              x.after_hours_volume,
            settlement_price:
              x.settlement_price,
            open_interest:
              x.open_interest
          })),

          parser: {
            version: "4.1",
            row_count: result.rows.length,
            contracts: data.length
          }
        });

      } catch (error) {

        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    /* TX 三大法人 OI（指定日期） */

    if (
      url.pathname ===
      "/futures-institutional-oi"
    ) {

      try {

        const requestedDate =
          url.searchParams.get("date");

        const taifexDate =
          normalizeQueryDate(requestedDate);

        if (!taifexDate) {

          return json({
            ok: false,
            error:
              "Invalid date. Use YYYY-MM-DD."
          }, 400);
        }

        const query =
          encodeURIComponent(taifexDate);

        const path =
          `/cht/3/futContractsDate?doQuery=1&queryType=1&queryDate=${query}`;

        const result =
          await fetchTAIFEX(path);

        if (!result.response.ok) {

          return json({
            ok: false,
            source: "TAIFEX",
            status: result.response.status,
            error: "TAIFEX request failed"
          }, 502);
        }

        const parsed =
          parseFuturesInstitutionalOI(
            result.rows
          );
        const actualDate = pageDataDate(result.html);
        const expectedDate = queryDateToISO(taifexDate);
        if (!parsed.found || actualDate !== expectedDate) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "futures_institutional_oi",
            error: `TAIFEX OI source date ${actualDate || "unknown"} != requested ${expectedDate}, or rows incomplete`,
            error_code: "FUTURES_INSTITUTIONAL_OI_DATE_OR_DATA_INVALID",
            requested_date: expectedDate,
            returned_date: actualDate
          }, 502);
        }

        return json({
          ok: true,
          source: "TAIFEX",
          dataset: "futures_institutional_oi",
          market: "TX",
          session: "regular",
          date: actualDate,
          data: parsed.data,
          parser: {
            version: "4.2",
            found: parsed.found,
            row_count: result.rows.length
          }
        });

      } catch (error) {

        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    /* TX 三大法人 OI History：T0～T-5 */

    if (
      url.pathname ===
      "/futures-institutional-oi-history"
    ) {

      try {

        const requestedDate =
          url.searchParams.get("date");

        const taifexStartDate =
          normalizeQueryDate(requestedDate);

        if (!taifexStartDate) {

          return json({
            ok: false,
            error:
              "Invalid date. Use YYYY-MM-DD."
          }, 400);
        }

        const startISO =
          queryDateToISO(taifexStartDate);

        const requestedDays = Number(url.searchParams.get("days") || 6);
        const historyTarget = Number.isFinite(requestedDays)
          ? Math.min(6, Math.max(2, Math.floor(requestedDays)))
          : 6;
        const history = [];
        let cursor = new Date(
          `${startISO}T00:00:00Z`
        );

        /*
         * Search backwards by calendar day and retain
         * only dates for which TAIFEX returns complete
         * TX institutional OI data.
         *
         * Safety limit: 30 calendar days, enough to
         * cover weekends and ordinary market holidays.
         */
        for (
          let attempt = 0;
          attempt < 30 && history.length < historyTarget;
          attempt++
        ) {

          const yyyy =
            cursor.getUTCFullYear();

          const mm =
            String(
              cursor.getUTCMonth() + 1
            ).padStart(2, "0");

          const dd =
            String(
              cursor.getUTCDate()
            ).padStart(2, "0");

          const isoDate =
            `${yyyy}-${mm}-${dd}`;

          const taifexDate =
            `${yyyy}/${mm}/${dd}`;

          const query =
            encodeURIComponent(taifexDate);

          const path =
            `/cht/3/futContractsDate?doQuery=1&queryType=1&queryDate=${query}`;

          try {

            const result =
              await fetchTAIFEX(path);

            if (attempt === 0 && !result.response.ok) {
              return json({
                ok: false,
                source: "TAIFEX",
                dataset: "futures_institutional_oi_history",
                market: "TX",
                session: "regular",
                requested_date: startISO,
                returned_date: null,
                error: "TAIFEX failed to return the requested T0 institutional OI data",
                error_code: "FUTURES_INSTITUTIONAL_OI_T0_MISSING",
                upstream_status: result.response.status
              }, 502);
            }

            if (result.response.ok) {
              const parsed =
                parseFuturesInstitutionalOI(
                  result.rows
                );

              const actualDate = result.date || pageDataDate(result.html);
              if (attempt === 0 && (!parsed.found || actualDate !== startISO)) {
                return json({
                  ok: false,
                  source: "TAIFEX",
                  dataset: "futures_institutional_oi_history",
                  market: "TX",
                  session: "regular",
                  requested_date: startISO,
                  returned_date: actualDate || null,
                  error: "TAIFEX did not return verified T0 institutional OI data",
                  error_code: "FUTURES_INSTITUTIONAL_OI_T0_MISSING"
                }, 502);
              }
              if (parsed.found && actualDate === isoDate) {
                history.push({
                  label:
                    history.length === 0
                      ? "T0"
                      : `T-${history.length}`,
                  date: actualDate,
                  data: parsed.data
                });
              }
            }

          } catch (error) {
            if (attempt === 0) {
              return json({
                ok: false,
                source: "TAIFEX",
                dataset: "futures_institutional_oi_history",
                market: "TX",
                session: "regular",
                requested_date: startISO,
                returned_date: null,
                error: "TAIFEX request for T0 institutional OI failed",
                error_code: "FUTURES_INSTITUTIONAL_OI_T0_MISSING",
                detail: error?.message || String(error)
              }, 502);
            }
            /* Skip an invalid/non-trading historical date. */
          }

          cursor.setUTCDate(
            cursor.getUTCDate() - 1
          );
        }

        return json({
          ok:
            history.length === historyTarget,
          source: "TAIFEX",
          dataset:
            "futures_institutional_oi_history",
          market: "TX",
          session: "regular",
          requested_date: startISO,
          count: history.length,
          data: history,
          parser: {
            version: "4.3",
            found:
              history.length === historyTarget,
            trading_days_found:
              history.length,
            requested_trading_days: historyTarget,
            search_limit_days: 30
          }
        }, history.length === historyTarget ? 200 : 502);

      } catch (error) {

        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    /* TXO 完整 Option Chain */

    if (
      url.pathname ===
      "/futures-options-chain"
    ) {

      try {

        const requestedDate =
          url.searchParams.get("date");

        const taifexDate =
          normalizeQueryDate(requestedDate);

        if (!taifexDate) {

          return json({
            ok: false,
            error:
              "Invalid date. Use YYYY-MM-DD."
          }, 400);
        }

        const queryDate =
          taifexDate;

        const result =
          await fetchTXOChainForDateWithDeadline(taifexDate);

        if (!result.response.ok) {

          return json({
            ok: false,
            source: "TAIFEX",
            status:
              result.response.status,
            error:
              "TXO Chain sources unavailable",
            error_code: result.error_code || "TXO_CHAIN_SOURCES_UNAVAILABLE",
            diagnostics: {
              primary_error: result.primary_error || null,
              fallback_error: result.fallback_error || null,
              primary: result.primary_diagnostics || null,
              fallback: result.fallback_diagnostics || null
            }
          }, 502);
        }

        const parsed =
          parseTXOOptionChain(
            result.rows
          );

        const data =
          parsed.data;

        const callCount =
          data.filter(
            x => x.type === "call"
          ).length;

        const putCount =
          data.filter(
            x => x.type === "put"
          ).length;

        return json({

          ok:
            parsed.found,

          source: "TAIFEX",

          dataset:
            "options_chain",

          market: "TXO",

          session: "regular",

          date:
            queryDateToISO(taifexDate),

          data,

          parser: {

            version: "V1.8 — dual-layout TXO parser",

            found:
              parsed.found,

            row_count:
              result.rows.length,

            contracts:
              data.length,

            call_count:
              callCount,

            put_count:
              putCount,

            ...parsed.diagnostics
          },

          error_code:
            parsed.found ? null : "TXO_CHAIN_PARSE_FAILED",

          diagnostics: {
            primary_error: result.primary_error || null,
            fallback_error: result.fallback_error || null,
            primary: result.primary_diagnostics || null,
            fallback: result.fallback_diagnostics || { attempted: Boolean(result.fallback), source: result.fallback ? result.source : null, requested_date: result.requested_date || null, returned_rows: result.fallback ? result.rows.length : 0, parsed_contracts: result.fallback ? data.length : 0 },
            ...(parsed.found ? {} : {
              parse_reason: "No valid TXO option-chain contracts parsed",
              input_rows: result.rows.length,
              parsed_contracts: data.length
            }),
            parser: parsed.diagnostics
          }

        }, parsed.found ? 200 : 502);

      } catch (error) {

        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    /* TXO Daily Delta */

    if (
      url.pathname ===
      "/options-delta"
    ) {

      try {

        const requestedDate =
          url.searchParams.get("date") ||
          today();

        const taifexDate =
          normalizeQueryDate(requestedDate);

        if (!taifexDate) {

          return json({
            ok: false,
            error:
              "Invalid date. Use YYYY-MM-DD."
          }, 400);
        }

        const queryDate =
          queryDateToISO(taifexDate);

        const result =
          await fetchTXODeltaForDate(
            queryDate
          );

        return json({

          ok:
            result.found,

          source: "TAIFEX",

          dataset:
            "options_daily_delta",

          market: "TXO",

          date:
            queryDate,

          data:
            result.rows,

          parser: {

            version: "V1.0 — Production",

            found:
              result.found,

            raw_rows:
              result.raw_rows,

            delta_rows:
              result.rows.length,

            diagnostics:
              result.diagnostics || null,

            source_url:
              result.source_url ||
              null
          }

        }, result.found ? 200 : 502);

      } catch (error) {

        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    /* V1.0 — Production Compact TXO Market Structure
       Production endpoint: compact analysis only. */

    if (
      url.pathname ===
      "/options-market-structure-compact"
    ) {

      try {

        const requestedDate =
          url.searchParams.get("date") ||
          today();

        const taifexDate =
          normalizeQueryDate(requestedDate);

        if (!taifexDate) {
          return json({
            ok: false,
            error: "Invalid date. Use YYYY-MM-DD."
          }, 400);
        }

        const queryDate =
          queryDateToISO(taifexDate);

        /*
         * V1.7: one shared 75-second deadline for compact analysis.
         * Chain retains its own 25-second cap; Delta and TWSE then run
         * concurrently under the remaining shared budget.
         */
        const compactStartedAt = Date.now();
        const compactDeadlineAt = compactStartedAt + 75000;
        const compactOptions = { deadlineAt: compactDeadlineAt };

        /* -------------------------
           1. Fetch bounded TXO Chain
        ------------------------- */
        let stageStartedAt = Date.now();
        const chainResult = await fetchTXOChainForDate(taifexDate, compactOptions);
        const chainDurationMs = Date.now() - stageStartedAt;
        console.log(JSON.stringify({
          event: "compact_stage_timing", date: queryDate,
          stage: "chain_fetch", duration_ms: chainDurationMs,
          found: Boolean(chainResult.found)
        }));

        if (!chainResult.found) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "options_market_structure",
            market: "TXO",
            date: queryDate,
            error:
              chainResult.reason ||
              "TXO chain not found",
            error_code: chainResult.error_code || "TXO_CHAIN_UNAVAILABLE",
            diagnostics: chainResult.diagnostics || null
          }, 502);
        }

        /*
         * Delta and TAIEX are independent after Chain is available.
         * Run concurrently so a slow Delta request does not serialize
         * the TWSE request. Both receive the same endpoint deadline.
         */
        stageStartedAt = Date.now();
        const [deltaSettled, taiexSettled] = await Promise.allSettled([
          fetchTXODeltaForDate(queryDate, compactOptions),
          fetchTAIEXCloseForDate(queryDate, compactOptions)
        ]);
        // Preserve a successful independent result if the other task throws
        // unexpectedly (for example, malformed upstream payload handling).
        const deltaResult = deltaSettled.status === "fulfilled"
          ? deltaSettled.value
          : {
              found: false,
              reason: `Delta fetch threw: ${deltaSettled.reason?.message || String(deltaSettled.reason)}`,
              rows: [],
              diagnostics: { unexpected_error: true }
            };
        const taiexResult = taiexSettled.status === "fulfilled"
          ? taiexSettled.value
          : {
              found: false,
              reason: `TAIEX fetch threw: ${taiexSettled.reason?.message || String(taiexSettled.reason)}`,
              close: null,
              diagnostics: { unexpected_error: true }
            };
        const parallelFetchMs = Date.now() - stageStartedAt;
        console.log(JSON.stringify({
          event: "compact_stage_timing", date: queryDate,
          stage: "delta_taiex_parallel", duration_ms: parallelFetchMs,
          delta_found: Boolean(deltaResult.found),
          taiex_found: Boolean(taiexResult.found),
          delta_diagnostics: deltaResult.diagnostics || null,
          taiex_reason: taiexResult.reason || null
        }));

        const chainExpiries =
          uniqueExpiries(
            chainResult.rows,
            queryDate
          );

        /*
         * Primary expiry is the first still-valid expiry in
         * the Chain. Key levels are calculated only from this
         * expiry.
         */
        const primaryExpiry =
          chainExpiries[0] || null;

        const keyLevels =
          primaryExpiry
            ? calculateKeyLevelsForExpiry(
                chainResult.rows,
                primaryExpiry
              )
            : {
                found: false,
                reason: "No valid TXO expiry in chain"
              };

        /* -------------------------
           3. Find common Gamma expiry
        ------------------------- */

        let gammaExpiry = null;
        let expirySelection = null;

        let gamma = {
          status: "unavailable",
          reason:
            deltaResult.found
              ? "No future common Chain/Delta expiry with positive time to expiry"
              : (
                  deltaResult.reason ||
                  "TAIFEX Delta unavailable"
                )
        };

        if (deltaResult.found) {
          expirySelection = findCommonExpiryWithDiagnostics(
            chainResult.rows,
            deltaResult.rows,
            queryDate
          );
          gammaExpiry = expirySelection.selected;

          if (gammaExpiry) {

            const gammaRaw =
              taiexResult.found
                ? buildGammaForCommonExpiry(
                    chainResult.rows,
                    deltaResult.rows,
                    gammaExpiry,
                    taiexResult.close,
                    queryDate
                  )
                : {
                    found: false,
                    reason:
                      taiexResult.reason ||
                      "TAIEX underlying price unavailable",
                    chain_rows:
                      filterExpiry(
                        chainResult.rows,
                        gammaExpiry,
                        false
                      ).length,
                    delta_rows:
                      filterExpiry(
                        deltaResult.rows,
                        gammaExpiry,
                        true
                      ).length,
                    matched_strikes:
                      0
                  };

            if (
              gammaRaw.found &&
              gammaRaw.matched_strikes > 0
            ) {

              gamma = {

                status: "usable",

                gamma_wall:
                  gammaRaw.gamma_wall || null,

                net_gex_1pct:
                  gammaRaw.net_gex_1pct ??
                  null,

                gross_gex_1pct:
                  gammaRaw.gross_gex_1pct ??
                  null,

                underlying_price:
                  gammaRaw.underlying_price ??
                  taiexResult.close ??
                  null,

                model:
                  gammaRaw.model ??
                  null,

                dealer_sign_convention:
                  gammaRaw.dealer_sign_convention ??
                  null,

                chain_rows:
                  gammaRaw.chain_rows,

                delta_rows:
                  gammaRaw.delta_rows,

                matched_strikes:
                  gammaRaw.matched_strikes,

                contract_month:
                  gammaRaw.contract_month ?? null,

                expiry_date:
                  gammaRaw.expiry_date ?? null,

                call_oi:
                  gammaRaw.call_oi ?? null,

                put_oi:
                  gammaRaw.put_oi ?? null,

                gamma_diagnostics:
                  gammaRaw.gamma_diagnostics ||
                  null,

                gamma_flip:
                  gammaRaw.gamma_flip || null,

                gamma_flip_diagnostics:
                  gammaRaw.gamma_flip_diagnostics || null,

                gamma_flip_wide_range:
                  gammaRaw.gamma_flip_wide_range || null,

                gamma_flip_wide_range_diagnostics:
                  gammaRaw.gamma_flip_wide_range_diagnostics || null
              };

            } else {

              gamma = {
                status: "unavailable",
                reason:
                  gammaRaw.reason ||
                  "Insufficient Chain/Delta overlap",
                chain_rows:
                  gammaRaw.chain_rows || 0,
                delta_rows:
                  gammaRaw.delta_rows || 0,
                matched_strikes:
                  gammaRaw.matched_strikes || 0,

                contract_month:
                  gammaRaw.contract_month ?? null,

                expiry_date:
                  gammaRaw.expiry_date ?? null,

                call_oi:
                  gammaRaw.call_oi ?? null,

                put_oi:
                  gammaRaw.put_oi ?? null,

                gamma_diagnostics:
                  gammaRaw.gamma_diagnostics ||
                  null,

                gamma_flip:
                  gammaRaw.gamma_flip || null,

                gamma_flip_diagnostics:
                  gammaRaw.gamma_flip_diagnostics || null,

                gamma_flip_wide_range:
                  gammaRaw.gamma_flip_wide_range || null,

                gamma_flip_wide_range_diagnostics:
                  gammaRaw.gamma_flip_wide_range_diagnostics || null
              };
            }
          } else {
            gamma.reason = expirySelection.diagnostics.selection_reason;
          }
          gamma.expiry_selection_diagnostics = expirySelection.diagnostics;
        }

        /* -------------------------
           4. Gamma-specific quality
        ------------------------- */

        let gammaChainRows = 0;
        let gammaDeltaRows = 0;
        let matchedStrikeKeys = 0;
        let unmatchedStrikeKeys = 0;

        if (gammaExpiry) {

          const c =
            filterExpiry(
              chainResult.rows,
              gammaExpiry,
              false
            );

          const d =
            filterExpiry(
              deltaResult.rows,
              gammaExpiry,
              true
            );

          gammaChainRows = c.length;
          gammaDeltaRows = d.length;

          const chainKeys =
            new Set(
              c.map(r =>
                `${r.strike}|${r.type}`
              )
            );

          const deltaKeys =
            new Set(
              d.map(r =>
                `${r.strike}|${r.type}`
              )
            );

          for (const key of chainKeys) {
            if (deltaKeys.has(key)) {
              matchedStrikeKeys++;
            } else {
              unmatchedStrikeKeys++;
            }
          }
        }

        const overallStatus =
          keyLevels.found
            ? (
                gamma.status === "usable"
                  ? "usable"
                  : "partial"
              )
            : "unavailable";

        return json({

          ok:
            keyLevels.found,

          source: "TAIFEX",

          dataset:
            "options_market_structure",

          market: "TXO",

          session: "regular",

          date: queryDate,

          data: {

            primary_expiry:
              primaryExpiry,

            call_wall:
              keyLevels.call_wall || null,

            put_wall:
              keyLevels.put_wall || null,

            max_pain:
              keyLevels.max_pain || null,

            gamma: {

              expiry:
                gammaExpiry,

              status:
                gamma.status,

              gamma_wall_proxy:
                gamma.gamma_wall?.strike ??
                null,

              gamma_flip_proxy:
                gamma.gamma_flip?.estimated_underlying ??
                null,

              contract_month:
                gamma.contract_month ?? null,

              expiry_date:
                gamma.expiry_date ?? null,

              call_oi:
                gamma.call_oi ?? null,

              put_oi:
                gamma.put_oi ?? null,

              gamma_flip_diagnostics:
                gamma.gamma_flip_diagnostics || null,

              gamma_flip_wide_range:
                gamma.gamma_flip_wide_range || null,

              gamma_flip_wide_range_diagnostics:
                gamma.gamma_flip_wide_range_diagnostics || null,

              expiry_selection_diagnostics:
                gamma.expiry_selection_diagnostics || null,

              net_gex_proxy:
                gamma.net_gex_1pct ??
                null
            },

            data_quality: {

              status:
                overallStatus,

              chain_rows:
                chainResult.rows.length,

              delta_rows:
                deltaResult.rows.length,

              delta_fetch_diagnostics:
                deltaResult.diagnostics || null,

              gamma_chain_rows:
                gammaChainRows,

              gamma_delta_rows:
                gammaDeltaRows,

              matched_strike_keys:
                matchedStrikeKeys,

              unmatched_strike_keys:
                unmatchedStrikeKeys,

              gamma_contracts_modeled:
                gamma.gamma_diagnostics?.modeled_contracts ??
                0,

              gamma_diagnostics:
                gamma.gamma_diagnostics ||
                null,

              underlying_price:
                gamma.underlying_price ??
                taiexResult.close ??
                null,

              primary_expiry:
                primaryExpiry,

              gamma_expiry:
                gammaExpiry
            }
          },

          parser: {

            version:
              "V1.0 — Production",

            engine:
              "Unified TXO Chain + TAIFEX Delta + Settlement-Implied-Volatility Black-Scholes GEX",

            raw_arrays:
              false,

            fail_safe:
              true
          }

        }, keyLevels.found ? 200 : 502);

      } catch (error) {

        return json({

          ok: false,

          source: "TAIFEX",

          dataset:
            "options_market_structure",

          error:
            String(error)

        }, 500);
      }
    }

    /* V1.0 — Production Unified TXO Market Structure */

    if (
      url.pathname ===
      "/options-market-structure"
    ) {

      try {

        const requestedDate =
          url.searchParams.get("date") ||
          today();

        const taifexDate =
          normalizeQueryDate(requestedDate);

        if (!taifexDate) {
          return json({
            ok: false,
            error: "Invalid date. Use YYYY-MM-DD."
          }, 400);
        }

        const queryDate =
          queryDateToISO(taifexDate);

        const chainResult =
          await fetchTXOChainForDate(
            taifexDate
          );

        if (!chainResult.found) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "options_market_structure",
            market: "TXO",
            date: queryDate,
            error: chainResult.reason || "TXO chain not found",
            error_code: chainResult.error_code || "TXO_CHAIN_UNAVAILABLE",
            diagnostics: chainResult.diagnostics || null
          }, 502);
        }

        const deltaResult =
          await fetchTXODeltaForDate(
            queryDate
          );

        const taiexResult =
          await fetchTAIEXCloseForDate(
            queryDate
          );

        /*
         * Chain key levels use the nearest still-valid chain expiry.
         * Gamma deliberately uses the nearest expiry shared by both
         * Chain and Delta. This prevents an expired weekly chain from
         * being incorrectly paired with the next available Delta file.
         */
        const chainExpiries =
          uniqueExpiries(
            chainResult.rows,
            queryDate
          );

        const primaryChainExpiry =
          chainExpiries[0] || null;

        const keyLevels =
          primaryChainExpiry
            ? calculateKeyLevelsForExpiry(
                chainResult.rows,
                primaryChainExpiry
              )
            : {
                found: false,
                reason: "No valid TXO chain expiry"
              };

        let gamma = {
          found: false,
          reason: deltaResult.found
            ? "No future common Chain/Delta expiry with positive time to expiry"
            : (deltaResult.reason || "TAIFEX Delta not found")
        };

        let commonExpiry = null;

        if (deltaResult.found) {
          const expirySelection =
            findCommonExpiryWithDiagnostics(
              chainResult.rows,
              deltaResult.rows,
              queryDate
            );
          commonExpiry = expirySelection.selected;

          if (commonExpiry) {
            gamma =
              taiexResult.found
                ? buildGammaForCommonExpiry(
                    chainResult.rows,
                    deltaResult.rows,
                    commonExpiry,
                    taiexResult.close,
                    queryDate
                  )
                : {
                    found: false,
                    reason:
                      taiexResult.reason ||
                      "TAIEX underlying price unavailable",
                    chain_rows:
                      filterExpiry(
                        chainResult.rows,
                        commonExpiry,
                        false
                      ).length,
                    delta_rows:
                      filterExpiry(
                        deltaResult.rows,
                        commonExpiry,
                        true
                      ).length,
                    matched_strikes:
                      0
                  };
          } else {
            gamma.reason = expirySelection.diagnostics.selection_reason;
          }
          gamma.expiry_selection_diagnostics = expirySelection.diagnostics;
        }

        const quality =
          buildDataQuality(
            chainResult.rows,
            deltaResult.rows,
            queryDate,
            commonExpiry
          );

        return json({

          ok:
            keyLevels.found,

          source: "TAIFEX",

          dataset:
            "options_market_structure",

          market: "TXO",

          session: "regular",

          date:
            queryDate,

          data: {

            primary_chain_expiry:
              primaryChainExpiry,

            key_levels:
              keyLevels,

            gamma_expiry:
              commonExpiry,

            gamma:
              gamma.found
                ? {
                    status:
                      (gamma.option_contracts_modeled ?? 0) > 0
                        ? "usable"
                        : "unavailable",
                    reason:
                      (gamma.option_contracts_modeled ?? 0) > 0
                        ? null
                        : (
                            gamma.reason ||
                            "No valid option IV/Gamma could be modeled from settlement prices"
                          ),
                    gamma_wall:
                      gamma.gamma_wall || null,
                    gamma_flip:
                      gamma.gamma_flip || null,
                    gamma_flip_diagnostics:
                      gamma.gamma_flip_diagnostics || null,
                    gamma_flip_wide_range:
                      gamma.gamma_flip_wide_range || null,
                    gamma_flip_wide_range_diagnostics:
                      gamma.gamma_flip_wide_range_diagnostics || null,
                    expiry_selection_diagnostics:
                      gamma.expiry_selection_diagnostics || null,
                    net_gex_1pct:
                      gamma.net_gex_1pct ?? null,
                    gross_gex_1pct:
                      gamma.gross_gex_1pct ?? null,
                    underlying_price:
                      gamma.underlying_price ??
                      taiexResult.close ??
                      null,
                    model:
                      gamma.model ?? null,
                    dealer_sign_convention:
                      gamma.dealer_sign_convention ??
                      null,
                    chain_rows:
                      gamma.chain_rows ?? 0,
                    delta_rows:
                      gamma.delta_rows ?? 0,
                    matched_strikes:
                      gamma.matched_strikes ?? 0,
                    option_contracts_modeled:
                      gamma.option_contracts_modeled ?? 0,
                    gamma_diagnostics:
                      gamma.gamma_diagnostics || null
                  }
                : {
                    status: "unavailable",
                    reason:
                      gamma.reason ||
                      "Gamma unavailable",
                    chain_rows:
                      gamma.chain_rows ?? 0,
                    delta_rows:
                      gamma.delta_rows ?? 0,
                    matched_strikes:
                      gamma.matched_strikes ?? 0,
                    option_contracts_modeled:
                      gamma.option_contracts_modeled ?? 0,
                    gamma_diagnostics:
                      gamma.gamma_diagnostics || null,
                    expiry_selection_diagnostics:
                      gamma.expiry_selection_diagnostics || null
                  },

            data_quality:
              {
                ...quality,
                underlying_price:
                  taiexResult.found
                    ? taiexResult.close
                    : null,
                taiex_status:
                  taiexResult.found
                    ? "usable"
                    : "unavailable"
              }
          },

          parser: {

            version: "V1.0 — Production",

            chain_raw_rows:
              chainResult.raw_rows,

            chain_contracts:
              chainResult.rows.length,

            delta_found:
              deltaResult.found,

            delta_rows:
              deltaResult.rows.length,

            engine:
              "Unified TXO Chain + TAIFEX Delta + Settlement-Implied-Volatility Black-Scholes GEX"
          }

        }, keyLevels.found ? 200 : 502);

      } catch (error) {

        return json({
          ok: false,
          source: "TAIFEX",
          dataset: "options_market_structure",
          error: String(error)
        }, 500);
      }
    }

    /* TXO Gamma Wall / Gamma Flip */

    if (
      url.pathname ===
      "/options-gamma-levels"
    ) {

      try {

        const requestedDate =
          url.searchParams.get("date") ||
          today();

        const taifexDate =
          normalizeQueryDate(requestedDate);

        if (!taifexDate) {

          return json({
            ok: false,
            error:
              "Invalid date. Use YYYY-MM-DD."
          }, 400);
        }

        const queryDate =
          queryDateToISO(taifexDate);
        const gexStartedAt = Date.now();
        const gexRequestOptions = { deadlineAt: gexStartedAt + 32000 };

        let stageStartedAt = Date.now();
        const chainResult =
          await fetchTXOChainForDateWithDeadline(
            taifexDate,
            gexRequestOptions
          );
        const chainFetchMs = Date.now() - stageStartedAt;
        console.log(JSON.stringify({ event: "gex_stage_timing", date: queryDate, stage: "chain_fetch", duration_ms: chainFetchMs, source: chainResult.source || null, fallback: Boolean(chainResult.fallback), http_status: chainResult.response.status }));

        if (!chainResult.response.ok) {

          return json({
            ok: false,
            source: "TAIFEX",
            status:
              chainResult.response.status,
            error_code: chainResult.error_code || "TXO_CHAIN_SOURCES_UNAVAILABLE",
            stage: "chain_fetch",
            error:
              "TAIFEX option chain request failed",
            detail: chainResult.primary_error || `HTTP ${chainResult.response.status}`,
            diagnostics: {
              primary_error: chainResult.primary_error || null,
              fallback_error: chainResult.fallback_error || null
            }
          }, 502);
        }

        stageStartedAt = Date.now();
        const parsedChain =
          parseTXOOptionChain(
            chainResult.rows
          );
        const chainParseMs = Date.now() - stageStartedAt;
        console.log(JSON.stringify({ event: "gex_stage_timing", date: queryDate, stage: "chain_parse", duration_ms: chainParseMs, rows: parsedChain.data.length }));

        if (!parsedChain.found) {

          return json({
            ok: false,
            source: "TAIFEX",
            dataset:
              "options_gamma_levels",
            market: "TXO",
            date: queryDate,
            error_code: "TXO_CHAIN_PARSE_FAILED",
            stage: "chain_parse",
            error:
              "TXO option chain not found",
            detail: "No usable TXO option-chain rows",
            diagnostics: {
              primary_error: chainResult.primary_error || null,
              fallback_error: chainResult.fallback_error || null,
              input_rows: chainResult.rows.length,
              parsed_contracts: parsedChain.data.length
            }
          }, 502);
        }

        stageStartedAt = Date.now();
        const deltaResult =
          await fetchTXODeltaForDate(
            queryDate,
            gexRequestOptions
          );
        const deltaFetchMs = Date.now() - stageStartedAt;
        console.log(JSON.stringify({ event: "gex_stage_timing", date: queryDate, stage: "delta_fetch", duration_ms: deltaFetchMs, index_duration_ms: deltaResult.diagnostics?.index_duration_ms ?? null, index_error: deltaResult.diagnostics?.index_error ?? null, openapi_fallback_duration_ms: deltaResult.diagnostics?.openapi_fallback_duration_ms ?? null, openapi_fetch_duration_ms: deltaResult.diagnostics?.openapi_fetch_duration_ms ?? null, attempts: deltaResult.diagnostics?.attempts?.map(x => ({ attempt: x.attempt, duration_ms: x.duration_ms ?? null, source: x.source, fallback: x.fallback, http_status: x.http_status })) ?? [] }));

        if (!deltaResult.found) {

          return json({
            ok: false,
            source: "TAIFEX",
            dataset:
              "options_gamma_levels",
            market: "TXO",
            date: queryDate,
            error_code: "TXO_DELTA_FETCH_FAILED",
            stage: "delta_fetch",
            error:
              "TAIFEX Daily Delta not found",
            detail:
              deltaResult.reason ||
              "No usable TXO Delta rows"
          }, 502);
        }

        stageStartedAt = Date.now();
        const taiexResult =
          await fetchTAIEXCloseForDate(
            queryDate,
            gexRequestOptions
          );
        const taiexFetchMs = Date.now() - stageStartedAt;
        console.log(JSON.stringify({ event: "gex_stage_timing", date: queryDate, stage: "taiex_fetch", duration_ms: taiexFetchMs, found: taiexResult.found }));

        stageStartedAt = Date.now();
        const expirySelection =
          findCommonExpiryWithDiagnostics(
            parsedChain.data,
            deltaResult.rows,
            queryDate
          );
        const gammaExpiry = expirySelection.selected;

        const gamma =
          gammaExpiry && taiexResult.found
            ? buildGammaForCommonExpiry(
                parsedChain.data,
                deltaResult.rows,
                gammaExpiry,
                taiexResult.close,
                queryDate
              )
            : {
                found: false,
                reason:
                  !gammaExpiry
                    ? (expirySelection.diagnostics.same_day_common_expiries.length
                        ? "Only same-day common expiry exists; GEX requires positive time to expiry"
                        : "No future common Chain/Delta expiry")
                    : (
                        taiexResult.reason ||
                        "TAIEX underlying price unavailable"
                      ),
                error_code: !gammaExpiry
                  ? "GEX_NO_FUTURE_COMMON_EXPIRY"
                  : "TAIEX_SPOT_UNAVAILABLE",
                stage: !gammaExpiry
                  ? "gex_expiry_selection"
                  : "taiex_underlying",
                detail: !gammaExpiry
                  ? expirySelection.diagnostics.selection_reason
                  : (taiexResult.reason || "TAIEX underlying price unavailable")
              };
        gamma.expiry_selection_diagnostics = expirySelection.diagnostics;
        const gexCalculationMs = Date.now() - stageStartedAt;
        console.log(JSON.stringify({ event: "gex_stage_timing", date: queryDate, stage: "gex_calculation", duration_ms: gexCalculationMs, total_duration_ms: Date.now() - gexStartedAt, found: gamma.found, modeled_contracts: gamma.option_contracts_modeled ?? 0 }));

        return json({

          ok:
            gamma.found,

          source: "TAIFEX",

          dataset:
            "options_gamma_levels",

          market: "TXO",

          session: "regular",

          date:
            queryDate,

          data:
            gamma,

          ...(gamma.found ? {} : {
            error_code: gamma.error_code || "GEX_CALCULATION_UNAVAILABLE",
            stage: gamma.stage || "gex_calculation",
            detail: gamma.detail || gamma.reason || "GEX calculation unavailable"
          }),

          parser: {

            version: "V1.5 — Production",

            chain_contracts:
              parsedChain.data.length,

            delta_rows:
              deltaResult.rows.length,

            calculation:
              "Unified Chain + Delta + TAIEX Spot + Settlement-Implied-Volatility Black-Scholes GEX"
          }

        }, gamma.found ? 200 : 502);

      } catch (error) {

        return json({
          ok: false,
          source: "TAIFEX",
          error_code: "GEX_INTERNAL_ERROR",
          stage: "gex_calculation",
          error: "GEX calculation failed",
          detail: String(error)
        }, 500);
      }
    }

    /* TXO Call Wall / Put Wall / Max Pain */

    if (
      url.pathname ===
      "/options-key-levels"
    ) {

      try {

        const requestedDate =
          url.searchParams.get("date");

        const taifexDate =
          normalizeQueryDate(requestedDate);

        if (!taifexDate) {

          return json({
            ok: false,
            error:
              "Invalid date. Use YYYY-MM-DD."
          }, 400);
        }

        const queryDate =
          queryDateToISO(taifexDate);

        const result =
          await fetchTXOChainForDateWithDeadline(taifexDate);

        if (!result.response.ok) {

          return json({
            ok: false,
            source: "TAIFEX",
            status:
              result.response.status,
            error:
              "TXO Chain sources unavailable",
            error_code: result.error_code || "TXO_CHAIN_SOURCES_UNAVAILABLE",
            diagnostics: {
              primary_error: result.primary_error || null,
              fallback_error: result.fallback_error || null
            }
          }, 502);
        }

        const parsed =
          parseTXOOptionChain(
            result.rows
          );

        if (!parsed.found) {

          return json({
            ok: false,
            source: "TAIFEX",
            dataset:
              "options_key_levels",
            market: "TXO",
            date: queryDate,
            error:
              "TXO option chain not found",
            error_code: "TXO_CHAIN_PARSE_FAILED",
            diagnostics: {
              primary_error: result.primary_error || null,
              fallback_error: result.fallback_error || null,
              parse_reason: "No valid TXO option-chain contracts parsed",
              input_rows: result.rows.length,
              parsed_contracts: parsed.data.length
            }
          }, 502);
        }

        const levels =
          calculateTXOKeyLevels(
            parsed.data,
            queryDate
          );

        return json({

          ok:
            levels.found,

          source: "TAIFEX",

          dataset:
            "options_key_levels",

          market: "TXO",

          session: "regular",

          date:
            queryDate,

          data:
            levels,

          parser: {

            version: "V1.0 — Production",

            chain_rows:
              result.rows.length,

            chain_contracts:
              parsed.data.length,

            calculation:
              "OI-based Call Wall / Put Wall / intrinsic-value Max Pain"
          },

          error_code: levels.found ? null : "TXO_KEY_LEVELS_NOT_FOUND",
          diagnostics: {
            primary_error: result.primary_error || null,
            fallback_error: result.fallback_error || null
          }

        }, levels.found ? 200 : 502);

      } catch (error) {

        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error),
          error_code: "TXO_KEY_LEVELS_INTERNAL_ERROR",
          diagnostics: { detail: String(error).slice(0, 400) }
        }, 500);
      }
    }

    /* TXO 日盤法人 */

    if (
      url.pathname ===
      "/options-institutional"
    ) {

      return institutionalEndpoint(
        "/cht/3/optContractsDate",
        "options_institutional",
        "TXO",
        "regular",
        parseOptionsInstitutional
      );
    }

    /* TXO 夜盤法人 */

    if (
      url.pathname ===
      "/options-institutional-after-hours"
    ) {

      return institutionalEndpoint(
        "/cht/3/optContractsDateAh",
        "options_institutional_after_hours",
        "TXO",
        "after_hours",
        parseOptionsInstitutional
      );
    }

    /* =========================
       TXO 夜盤 Call / Put
    ========================= */

    if (
      url.pathname ===
      "/options-after-hours"
    ) {

      try {

        const result =
          await fetchTAIFEX(
            "/cht/3/callsAndPutsDateAh"
          );

        if (!result.response.ok) {

          return json({
            ok: false,
            source: "TAIFEX",
            status: result.response.status,
            error: "TAIFEX request failed"
          }, 502);
        }

        const rows = result.rows;

        const call = [];
        const put = [];

        let currentType = null;

        for (const row of rows) {

          /*
           * 注意：
           * 「賣權」與「自營商」可能
           * 出現在同一列。
           *
           * 因此不能在偵測權別後 continue。
           */

          if (row.includes("買權")) {
            currentType = "call";
          }

          if (row.includes("賣權")) {
            currentType = "put";
          }

          const idx = row.findIndex(x =>
            x === "自營商" ||
            x === "投信" ||
            x === "外資"
          );

          if (idx < 0 || !currentType) {
            continue;
          }

          const institution =
            institutionCode(row[idx]);

          if (!institution) {
            continue;
          }

          const v =
            row.slice(idx + 1);

          /*
           * v:
           * [買方口數,
           *  買方契約金額,
           *  賣方口數,
           *  賣方契約金額,
           *  買賣差額口數,
           *  買賣差額金額]
           */

          const item = {

            institution,

            long_volume:
              number(v[0]),

            long_amount:
              number(v[1]),

            short_volume:
              number(v[2]),

            short_amount:
              number(v[3]),

            net_volume:
              number(v[4]),

            net_amount:
              number(v[5])
          };

          if (currentType === "call") {
            call.push(item);
          }

          if (currentType === "put") {
            put.push(item);
          }
        }

        const found =
          call.length === 3 &&
          put.length === 3;

        return json({

          ok: true,

          source: "TAIFEX",

          dataset:
            "options_calls_puts_after_hours",

          market: "TXO",

          session: "after_hours",

          date: pageDataDate(result.html) || taipeiToday(),

          date_source: pageDataDate(result.html) ? "page" : "fetch-day",

          data: {
            call,
            put
          },

          parser: {
            version: "4.1",
            found,
            call_count: call.length,
            put_count: put.length,
            row_count: rows.length
          }

        });

      } catch (error) {

        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    /* =========================
       TXO 日盤 Call / Put（與夜盤同結構；只取臺指選擇權節，跳過電子與小計列）
    ========================= */

    if (
      url.pathname ===
      "/options-day-call-put"
    ) {

      try {

        const requestedDate = url.searchParams.get("date");
        const normalizedRequestedDate = requestedDate
          ? normalizeQueryDate(requestedDate)
          : null;
        if (requestedDate && !normalizedRequestedDate) {
          return json({ ok: false, error: "Invalid date. Use YYYY-MM-DD." }, 400);
        }
        const requestPath = normalizedRequestedDate
          ? `/cht/3/callsAndPutsDate?doQuery=1&queryType=1&queryDate=${encodeURIComponent(normalizedRequestedDate)}`
          : "/cht/3/callsAndPutsDate";
        const result =
          await fetchTAIFEX(requestPath);

        if (!result.response.ok) {

          return json({
            ok: false,
            source: "TAIFEX",
            status: result.response.status,
            error: "TAIFEX request failed"
          }, 502);
        }

        const rows = result.rows;

        const call = [];
        const put = [];

        let currentType = null;
        let inTXO = false;

        for (const row of rows) {

          if (row.includes("臺指選擇權")) {
            inTXO = true;
          } else if (row.some(x =>
            typeof x === "string" &&
            x.includes("選擇權") &&
            !x.includes("臺指")) &&
            (row.includes("買權") || row.includes("賣權"))) {
            inTXO = false;
          }

          if (row.includes("買權")) {
            currentType = "call";
          }

          if (row.includes("賣權")) {
            currentType = "put";
          }

          if (!inTXO) {
            continue;
          }

          if (row.some(x => typeof x === "string" && x.includes("小計"))) {
            continue;
          }

          const idx = row.findIndex(x =>
            x === "自營商" ||
            x === "投信" ||
            x === "外資"
          );

          if (idx < 0 || !currentType) {
            continue;
          }

          const institution =
            institutionCode(row[idx]);

          if (!institution) {
            continue;
          }

          const v =
            row.slice(idx + 1);

          /*
           * v:
           * [買方口數,
           *  買方契約金額,
           *  賣方口數,
           *  賣方契約金額,
           *  買賣差額口數,
           *  買賣差額金額]
           */

          const item = {

            institution,

            long_volume:
              number(v[0]),

            long_amount:
              number(v[1]),

            short_volume:
              number(v[2]),

            short_amount:
              number(v[3]),

            net_volume:
              number(v[4]),

            net_amount:
              number(v[5])
          };

          if (currentType === "call") {
            call.push(item);
          }

          if (currentType === "put") {
            put.push(item);
          }
        }

        const actualDate = pageDataDate(result.html);
        const expectedDate = normalizedRequestedDate
          ? queryDateToISO(normalizedRequestedDate)
          : null;
        if (expectedDate && actualDate !== expectedDate) {
          return json({
            ok: false, source: "TAIFEX", dataset: "options_calls_puts_day",
            error: `TAIFEX source date ${actualDate || "unknown"} != requested ${expectedDate}`,
            error_code: "TAIFEX_DATE_MISMATCH",
            requested_date: expectedDate,
            returned_date: actualDate
          }, 502);
        }
        const found =
          call.length === 3 &&
          put.length === 3;
        if (!found) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "options_calls_puts_day",
            error: "TAIFEX day Call/Put data is incomplete",
            error_code: "OPTIONS_DAY_CALL_PUT_INCOMPLETE",
            date: actualDate || null,
            parser: {
              version: "4.2",
              found: false,
              call_count: call.length,
              put_count: put.length,
              row_count: rows.length
            }
          }, 502);
        }

        return json({

          ok: true,

          source: "TAIFEX",

          dataset:
            "options_calls_puts_day",

          market: "TXO",

          session: "regular",

          date: actualDate || taipeiToday(),

          date_source: actualDate ? "page" : "fetch-day",

          data: {
            call,
            put
          },

          parser: {
            version: "4.1",
            found,
            call_count: call.length,
            put_count: put.length,
            row_count: rows.length
          }

        });

      } catch (error) {

        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    /* 診斷 */

    if (
      url.pathname ===
      "/debug-taifex"
    ) {

      try {

        const result =
          await fetchTAIFEX(
            "/cht/3/futContractsDateAh"
          );

        return json({

          ok: true,

          source: "TAIFEX",

          http_status:
            result.response.status,

          html_length:
            result.html.length,

          row_count:
            result.rows.length,

          rows:
            result.rows.map(
              (row, index) => ({
                index,
                cells: row
              })
            )

        });

      } catch (error) {

        return json({
          ok: false,
          error: String(error)
        }, 500);
      }
    }

    /* =========================
       V1.2 ADDITIVE — Top10 Large-Traders OI (TAIFEX OpenAPI passthrough)
       Proxy primary per project policy; OpenAPI is upstream here.
       Official data lags ~1 trading day; actual date always returned.
    ========================= */

    function pickTop10Row(rows, requestedMonth) {
      const usable = rows.filter(r =>
        r && r.SettlementMonth !== "999912" && r.SettlementMonth !== "666666"
      );
      if (!usable.length) return { row: null, date: null, month: null };
      const dates = [...new Set(usable.map(r =>
        apiDateISO(r.Date || r.date)
      ).filter(Boolean))].sort();
      const latest = dates[dates.length - 1];
      const day = usable.filter(r =>
        apiDateISO(r.Date || r.date) === latest
      );
      const months = [...new Set(day.map(r =>
        String(r.SettlementMonth || "")
      ))].filter(Boolean).sort();
      const month = months.includes(requestedMonth)
        ? requestedMonth
        : months[months.length - 1];
      return {
        row: day.find(r =>
          String(r.SettlementMonth) === month
        ) || null,
        date: latest,
        month
      };
    }

    if (url.pathname === "/futures-top10") {
      try {
        const requestedDate = url.searchParams.get("date");
        const requestedMonth = url.searchParams.get("month");
        const api = await fetchTAIFEXOpenAPI(
          "/OpenInterestOfLargeTradersFutures"
        );
        if (!api.found) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "futures_top10",
            market: "TX",
            error: api.reason || "TAIFEX OpenAPI unavailable",
            source_url: api.source_url
          }, 502);
        }
        const tx = api.rows.filter(r =>
          r.Contract === "TX" && String(r.TypeOfTraders) === "0" &&
          (!requestedDate || apiDateISO(r.Date || r.date) === requestedDate)
        );
        const picked = pickTop10Row(tx, requestedMonth);
        if (requestedDate && picked.date !== requestedDate) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "futures_top10",
            market: "TX",
            requested_date: requestedDate,
            actual_date: picked.date || null,
            error: `TAIFEX futures Top10 date ${picked.date || "unknown"} != requested ${requestedDate}`
          }, 502);
        }
        if (requestedMonth && picked.month !== requestedMonth) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "futures_top10",
            market: "TX",
            requested_month: requestedMonth,
            actual_month: picked.month || null,
            error: `TAIFEX futures Top10 month ${picked.month || "unknown"} != requested ${requestedMonth}`
          }, 502);
        }
        if (!picked.row) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "futures_top10",
            market: "TX",
            error: "No TX Top10 row"
          }, 502);
        }
        const buy = nullableNumber(picked.row.Top10Buy);
        const sell = nullableNumber(picked.row.Top10Sell);
        return json({
          ok: true,
          source: "TAIFEX",
          dataset: "futures_top10",
          market: "TX",
          date: picked.date,
          requested_date: requestedDate,
          source: api.source || "openapi",
          data: {
            buy,
            sell,
            net: buy !== null && sell !== null ? buy - sell : null,
            month: picked.month,
            trader_type: "0"
          },
          parser: { version: "1.2", endpoint: "futures-top10" }
        });
      } catch (error) {
        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    if (url.pathname === "/options-top10") {
      try {
        const requestedDate = url.searchParams.get("date");
        const requestedMonth = url.searchParams.get("month");
        const typeParam =
          String(url.searchParams.get("type") || "call").toLowerCase();
        const want = typeParam.startsWith("put") ? "賣權" : "買權";
        const api = await fetchOptionsTop10Rows(requestedMonth, requestedDate);
        if (!api.found) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "options_top10",
            market: "TXO",
            error: api.reason || "TAIFEX OpenAPI unavailable",
            source_url: api.source_url
          }, 502);
        }
        const txo = api.rows.filter(r =>
          r.Contract === "TXO" &&
          r.CallPut === want &&
          String(r.TypeOfTraders) === "0"
        );
        const picked = pickTop10Row(txo, requestedMonth);
        if ((requestedDate && picked.date !== requestedDate) ||
            (requestedMonth && picked.month !== requestedMonth)) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "options_top10",
            market: "TXO",
            requested_date: requestedDate,
            actual_date: picked.date || null,
            requested_month: requestedMonth,
            actual_month: picked.month || null,
            error: "TAIFEX options Top10 date or contract month mismatch"
          }, 502);
        }
        if (!picked.row) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "options_top10",
            market: "TXO",
            error: "No TXO Top10 row"
          }, 502);
        }
        const buy = nullableNumber(picked.row.Top10Buy);
        const sell = nullableNumber(picked.row.Top10Sell);
        return json({
          ok: true,
          source: api.source || "TAIFEX",
          dataset: "options_top10",
          market: "TXO",
          date: picked.date,
          requested_date: requestedDate,
          data: {
            buy,
            sell,
            net: buy !== null && sell !== null ? buy - sell : null,
            month: picked.month,
            call_put: want,
            trader_type: "0"
          },
          parser: { version: "1.2", endpoint: "options-top10" }
        });
      } catch (error) {
        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    /* =========================
       V1.3 ADDITIVE — Night OHLC + P/C history (TAIFEX OpenAPI passthrough)
       Proxy primary per project policy. Official data lags ~1 trading day;
       actual date always returned. Existing endpoints untouched.
    ========================= */

    if (url.pathname === "/futures-night-ohlc") {
      try {
        const requestedDate = url.searchParams.get("date");
        const requestedMonth = url.searchParams.get("month");

        /* ── 1️⃣ Primary: TAIFEX website. queryDate= page date (site ignores `date=`).
           marketCode=1 → 其他交易時段 (夜盤). Client passes T0+1 for 全日, T0 for 日盤.
           GET first; if page returns no TX rows (no session cookie), retry via POST form. ── */
        let found = false;
        let target = requestedDate;
        let row = null;
        let months = [];

        const parseTx = (html) => {
          const rows = parseRows(html);
          const txRows = rows.filter(r => r[0] === "TX" && r[1] && /^\d{6}$/.test(r[1]));
          months = [...new Set(txRows.map(r => r[1]))].sort();
          const m = months.includes(requestedMonth) ? requestedMonth : months[months.length - 1];
          return txRows.find(r => r[1] === m) || null;
        };

        if (requestedDate) {
          const pageUrl = `${TAIFEX}/cht/3/futDailyMarketReport`;
          const qs = `queryDate=${requestedDate.replace(/-/g, "/")}&marketCode=1&MarketCode=1&commodity_id=TX`;
          const baseHeaders = {
            "User-Agent": "Mozilla/5.0 (compatible; TAIFEX-Proxy/V1.4)",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "zh-TW,zh;q=0.9,en;q=0.8",
            "Referer": `${pageUrl}`
          };
          try {
            let resp = await fetch(`${pageUrl}?${qs}`, { headers: baseHeaders });
            if (resp.ok) {
              row = parseTx(await resp.text());
            }
            if (!row) {
              // Cookie-less GET sometimes returns default page — retry as POST form
              resp = await fetch(pageUrl, {
                method: "POST",
                headers: {
                  ...baseHeaders,
                  "Content-Type": "application/x-www-form-urlencoded"
                },
                body: qs
              });
              if (resp.ok) row = parseTx(await resp.text());
            }
            if (row) {
              found = true;
              target = requestedDate;
            }
          } catch (_) { /* fall through to OpenAPI */ }
        }

        /* ── 2️⃣ Fallback: OpenAPI (stale but better than nothing) ── */
        if (!found) {
          const api = await fetchTAIFEXOpenAPI("/DailyMarketReportFut");
          if (api.found) {
            const night = api.rows.filter(r =>
              r.Contract === "TX" && String(r.TradingSession) === "盤後"
            );
            if (night.length) {
              const dates = [...new Set(night.map(r => apiDateISO(r.Date)).filter(Boolean))].sort();
              target = (requestedDate && dates.includes(requestedDate))
                ? requestedDate : dates[dates.length - 1];
              const day = night.filter(r => apiDateISO(r.Date) === target);
              months = [...new Set(day.map(r => String(r["ContractMonth(Week)"] || "")))].filter(Boolean).sort();
              const m = months.includes(requestedMonth) ? requestedMonth : months[months.length - 1];
              row = day.find(r => String(r["ContractMonth(Week)"]) === m);
              if (row) {
                found = true;
                // remap OpenAPI fields to website column order
                row = {
                  0: "TX", 1: m,
                  2: String(row.Open ?? ""), 3: String(row.High ?? ""),
                  4: String(row.Low ?? ""), 5: String(row.Last ?? ""),
                  6: String(row.Change ?? ""), 7: String(row["%"] ?? ""),
                  8: String(row.Volume ?? ""), 9: String(row.SettlementPrice ?? ""),
                  10: String(row.OpenInterest ?? ""),
                  11: String(row.BestBid ?? ""), 12: String(row.BestAsk ?? ""),
                  13: String(row.HistoricalHigh ?? ""), 14: String(row.HistoricalLow ?? "")
                };
              }
            }
          }
        }

        if (!found || !row) {
          return json({
            ok: false, source: "TAIFEX", dataset: "futures_night_ohlc",
            market: "TX", error: "No TX after-hours row"
          }, 502);
        }

        return json({
          ok: true, source: "TAIFEX", dataset: "futures_night_ohlc",
          market: "TX", session: "after_hours",
          date: target, requested_date: requestedDate,
          data: {
            open: nullableNumber(row[2]), high: nullableNumber(row[3]),
            low: nullableNumber(row[4]), close: nullableNumber(row[5]),
            change: nullableNumber(String(row[6] || "").replace(/[▲▼]/g, "")),
            change_percent: nullableNumber(String(row[7] || "").replace(/[▲▼]/g, "")),
            volume: nullableNumber(row[8]),
            settlement_price: nullableNumber(row[9]),
            month: months.includes(requestedMonth) ? requestedMonth : months[months.length - 1]
          },
          parser: { version: "1.4", endpoint: "futures-night-ohlc" }
        });
      } catch (error) {
        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    if (url.pathname === "/put-call-ratio-history") {
      try {
        const api = await fetchTAIFEXOpenAPI("/PutCallRatio");
        if (!api.found) {
          return json({
            ok: false,
            source: "TAIFEX",
            dataset: "put_call_ratio_history",
            market: "TXO",
            error: api.reason || "TAIFEX OpenAPI unavailable",
            source_url: api.source_url
          }, 502);
        }
        const rows = api.rows.map(r => ({
          date: apiDateISO(r.Date),
          put_volume: nullableNumber(r.PutVolume),
          call_volume: nullableNumber(r.CallVolume),
          volume_ratio: nullableNumber(r["PutCallVolumeRatio%"]),
          put_oi: nullableNumber(r.PutOI),
          call_oi: nullableNumber(r.CallOI),
          oi_ratio: nullableNumber(r["PutCallOIRatio%"])
        })).filter(r => r.date).sort((a, b) =>
          a.date < b.date ? -1 : 1
        );
        return json({
          ok: true,
          source: "TAIFEX",
          dataset: "put_call_ratio_history",
          market: "TXO",
          date: rows.length ? rows[rows.length - 1].date : null,
          count: rows.length,
          data: rows,
          parser: { version: "1.3", endpoint: "put-call-ratio-history" }
        });
      } catch (error) {
        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    /* =========================
       V1.4 ADDITIVE — Daily snapshots (KV SNAPSHOTS binding)
       Covers every history-dependent input: top10, chain, day
       positions, walls. scheduled() collects daily after close;
       /snapshots/write-now triggers manually (optional key).
       (collectSnapshotBundle / taipeiTodayISO live at module level.)
    ========================= */

    if (url.pathname === "/snapshots/bundle") {
      try {
        const requested = url.searchParams.get("date");
        if (!env || !env.SNAPSHOTS) {
          return json({
            ok: false,
            error: "KV SNAPSHOTS not bound"
          }, 500);
        }
        let actual = requested;
        let raw = actual
          ? await env.SNAPSHOTS.get(`snapshot:${actual}`)
          : null;
        if (!raw) {
          const list = await env.SNAPSHOTS.list({
            prefix: "snapshot:"
          });
          const dates = list.keys
            .map(k => k.name.replace("snapshot:", ""))
            .filter(d => !requested || d <= requested)
            .sort();
          if (!dates.length) {
            return json({
              ok: false,
              error: "No snapshot available"
            }, 502);
          }
          actual = dates[dates.length - 1];
          raw = await env.SNAPSHOTS.get(`snapshot:${actual}`);
        }
        const storedBundle = JSON.parse(raw);
        return json({
          ok: true,
          source: "TAIFEX",
          dataset: "snapshot_bundle",
          date: actual,
          requested_date: requested,
          collection_status: storedBundle.collection_status || "unknown",
          coverage: storedBundle.coverage || null,
          data: storedBundle,
          parser: { version: "1.4", endpoint: "snapshots-bundle" }
        });
      } catch (error) {
        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    if (url.pathname === "/snapshots/write-now") {
      try {
        const key = url.searchParams.get("key");
        if (!env || typeof env.SNAPSHOT_KEY !== "string" || !env.SNAPSHOT_KEY.trim()) {
          return json({
            ok: false,
            error: "SNAPSHOT_KEY secret is not configured"
          }, 503);
        }
        if (key !== env.SNAPSHOT_KEY) {
          return json({ ok: false, error: "Forbidden" }, 403);
        }
        if (!env || !env.SNAPSHOTS) {
          return json({
            ok: false,
            error: "KV SNAPSHOTS not bound"
          }, 500);
        }
        const iso =
          url.searchParams.get("date") || taipeiTodayISO();
        const slash = iso.replace(/-/g, "/");
        let bundle = await collectSnapshotBundle(iso, slash);
        const snapshotKey = `snapshot:${iso}`;
        let kvWrite = "written";
        const existingRaw = await env.SNAPSHOTS.get(snapshotKey);
        if (existingRaw) {
          try {
            const existing = JSON.parse(existingRaw);
            updateSnapshotBundleCoverage(existing);
            const existingMissing = existing.coverage.missing;
            const newMissing = snapshotMissingDatasets(bundle);
            // Skip only if the new bundle would lose datasets the
            // existing bundle has and merging cannot restore them
            // (preserveSnapshotDatasetsFromLatest merges first).
            if (existingMissing.length === 0 && newMissing.length > 0) {
              kvWrite = "skipped_incomplete_regression";
            }
          } catch (error) {
            console.log(JSON.stringify({
              event: "snapshot_write_now_existing_invalid",
              date: iso,
              error: error?.message || String(error)
            }));
          }
        }
        if (kvWrite === "written") {
          const latestRaw = await env.SNAPSHOTS.get(snapshotKey);
          const guarded = preserveSnapshotDatasetsFromLatest(bundle, latestRaw);
          if (guarded.bundle) {
            bundle = guarded.bundle;
            kvWrite = "written";
            await env.SNAPSHOTS.put(snapshotKey, JSON.stringify(bundle));
          } else {
            kvWrite = guarded.action;
          }
        }
        const sizes = {};
        for (const k of Object.keys(bundle.data)) {
          const v = bundle.data[k];
          sizes[k] = Array.isArray(v) ? v.length : typeof v;
        }
        return json({
          ok: kvWrite === "written",
          source: "TAIFEX",
          dataset: "snapshot_write",
          date: iso,
          kv_write: kvWrite,
          collection_status: bundle.collection_status || "unknown",
          dataset_coverage: bundle.coverage || null,
          sizes,
          parser: { version: "1.4", endpoint: "snapshots-write-now" }
        }, kvWrite === "written" ? 200 : 409);
      } catch (error) {
        return json({
          ok: false,
          source: "TAIFEX",
          error: String(error)
        }, 500);
      }
    }

    /* 未知 endpoint */

    return json({

      ok: false,

      error: "Not found",

      endpoints: [
        "/health",
        "/futures-institutional-after-hours",
        "/futures-institutional",
        "/futures-price",
        "/futures-price-after-hours",
        "/futures-institutional-oi?date=YYYY-MM-DD",
        "/futures-institutional-oi-history?date=YYYY-MM-DD",
        "/futures-options-chain?date=YYYY-MM-DD",
        "/options-delta?date=YYYY-MM-DD",
        "/options-key-levels?date=YYYY-MM-DD",
        "/options-gamma-levels?date=YYYY-MM-DD",
        "/options-market-structure?date=YYYY-MM-DD",
        "/options-market-structure-compact?date=YYYY-MM-DD",
        "/options-institutional",
        "/options-institutional-after-hours",
        "/options-after-hours",
        "/options-day-call-put",
        "/futures-top10?date=YYYY-MM-DD",
        "/options-top10?date=YYYY-MM-DD",
        "/futures-night-ohlc?date=YYYY-MM-DD",
        "/put-call-ratio-history",
        "/snapshots/bundle?date=YYYY-MM-DD",
        "/snapshots/write-now",
        "/debug-taifex"
      ]

    }, 404);
  }
};
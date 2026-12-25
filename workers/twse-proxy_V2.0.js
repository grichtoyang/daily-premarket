
// ==================================================
// V2.0 evening snapshot (user-approved 2026-12-25)
// Cron: 45 15 * * 1-5 (UTC) = 23:45 Asia/Taipei Mon-Fri,
// after TPEx SBL 22:30 / TWSE SBL 23:30 publication.
// KV binding: TWSE_SNAPSHOTS. Key: twse-snapshot:YYYY-MM-DD.
// Datasets: index_ohlc / margin / sbl, each strict-dated.
// Monotonic merge: a later partial run never erases a dataset.
// ==================================================
const SNAP_KEY = (d) => `twse-snapshot:${d}`;
const _n = (v) => { const x = Number(String(v ?? "").replace(/,/g, "").trim()); return Number.isFinite(x) ? x : null; };
async function _getJson(url) {
  const r = await fetch(url, {headers: {"User-Agent": "Mozilla/5.0", "Accept": "application/json"}});
  if (!r.ok) throw new Error(`${url} HTTP ${r.status}`);
  return r.json();
}
async function collectIndexOhlc(iso) {
  const j = await _getJson(`https://api.finmindtrade.com/api/v4/data?dataset=TaiwanStockPrice&data_id=TAIEX&start_date=${iso}&end_date=${iso}`);
  const row = (j.data || []).find((r) => r.date === iso);
  if (!row) return null;
  const open=_n(row.open), high=_n(row.max), low=_n(row.min), close=_n(row.close);
  if ([open,high,low,close].some((v)=>v===null)) return null;
  return {date: iso, open, high, low, close, change: _n(row.spread),
          pct: close && _n(row.spread)!==null ? _n(row.spread)/(close-_n(row.spread))*100 : null};
}
async function collectMarginMarket(url, mmdd) {
  const r = await fetch(url, {headers: {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}});
  if (!r.ok) return null;
  const html = await r.text();
  for (const tr of html.match(/<tr[^>]*>[\s\S]*?<\/tr>/g) || []) {
    const cells = [...tr.matchAll(/<td[^>]*>([\s\S]*?)<\/td>/g)]
      .map((m) => m[1].replace(/<[^>]+>/g, "").trim());
    if (cells.length >= 5 && cells[0] === mmdd) {
      const v = cells.slice(1,5).map(_n);
      if (v[0] === null) return null;
      return {fin_yi: v[0], fin_chg_yi: v[1], short_bal: v[2], short_chg: v[3]};
    }
  }
  return null;
}
async function collectMargin(iso) {
  const mmdd = `${iso.slice(5,7)}/${iso.slice(8,10)}`;
  const [listed, otc] = await Promise.all([
    collectMarginMarket("https://histock.tw/stock/three.aspx?m=mg", mmdd),
    collectMarginMarket("https://histock.tw/stock/three.aspx?m=mg&no=TWOI", mmdd)]);
  if (!listed && !otc) return null;
  return {date: iso, listed, otc};
}
function _pairIdx(fields) {
  const names = fields.map((f)=>String(f).replace(/\s/g,""));
  const prev = names.findIndex((n)=>["借券賣出前日餘額","前日借券賣出餘額股數","借券前日餘額","前日餘額"].includes(n));
  const curr = names.findIndex((n)=>["借券賣出當日餘額","本日借券賣出餘額股數","借券當日餘額","當日餘額"].includes(n));
  return [prev, curr];
}
async function collectSbl(iso) {
  const d8 = iso.replace(/-/g, "");
  const roc = `${Number(iso.slice(0,4))-1911}${iso.slice(5,7)}${iso.slice(8,10)}`;
  const out = {date: iso, bal_shares: null, listed_sale_bal_shares: null,
    listed_sale_chg_shares: null, otc_sale_bal_shares: null, otc_sale_chg_shares: null};
  try { // TWT72U overall-market row
    const j = await _getJson(`https://www.twse.com.tw/rwd/zh/lending/TWT72U?response=json&date=${d8}`);
    if (String(j.date||"").replace(/-/g,"") === d8) {
      const f = (j.fields||[]).map((x)=>String(x).replace(/\s/g,""));
      const mi = f.indexOf("市場別");
      const bi = f.findIndex((n)=>n.startsWith("本日借券餘額")||n==="今日借券餘額(股數)");
      const row = (j.data||[]).find((r)=>String(r[mi]).trim()==="整體市場");
      if (row && bi>=0) out.bal_shares = _n(row[bi]);
    }
  } catch (e) { /* dataset stays null, missing[] records it */ }
  try { // TWT93U official total row
    const j = await _getJson(`https://www.twse.com.tw/rwd/zh/marginTrading/TWT93U?response=json&date=${d8}`);
    if (String(j.date||"").replace(/-/g,"") === d8) {
      const [pi, bi] = _pairIdx(j.fields||[]);
      const row = [...(j.data||[])].reverse().find((r)=>r.some((c)=>String(c).trim()==="合計"));
      if (row && pi>=0 && bi>=0) {
        out.listed_sale_bal_shares = _n(row[bi]);
        const prev = _n(row[pi]);
        out.listed_sale_chg_shares = (out.listed_sale_bal_shares!==null && prev!==null)
          ? out.listed_sale_bal_shares - prev : null;
      }
    }
  } catch (e) {}
  try { // TPEx OpenAPI tpex_margin_sbl, strict Date==roc, identity-checked sum
    const rows = await _getJson("https://www.tpex.org.tw/openapi/v1/tpex_margin_sbl");
    if (Array.isArray(rows) && rows.length && rows.every((r)=>String(r.Date)===roc)) {
      let prev=0, bal=0, parsed=0, invalid=0;
      for (const r of rows) {
        if (!/^[0-9A-Z]{4,6}$/.test(String(r.SecuritiesCompanyCode||"").trim().toUpperCase())) continue;
        const p=_n(r.SecuritiesBorrowingBalancePreviousDay), s=_n(r.SecuritiesBorrowingSale),
              ret=_n(r.SecuritiesBorrowingReturn), adj=_n(r.SecuritiesBorrowingAdjustment),
              b=_n(r.SecuritiesBorrowingBalanceOfTheMarketDay);
        if ([p,s,ret,adj,b].some((v)=>v===null) || Math.abs(p+s-ret+adj-b)>1e-6) { invalid++; continue; }
        prev+=p; bal+=b; parsed++;
      }
      if (parsed && !invalid) {
        out.otc_sale_bal_shares = bal;
        out.otc_sale_chg_shares = bal - prev;
      }
    }
  } catch (e) {}
  return Object.values(out).some((v)=>typeof v==="number") ? out : null;
}
async function collectTwseSnapshot(env, iso) {
  const [index_ohlc, margin, sbl] = await Promise.all([
    collectIndexOhlc(iso).catch(()=>null),
    collectMargin(iso).catch(()=>null),
    collectSbl(iso).catch(()=>null)]);
  const fresh = {index_ohlc, margin, sbl};
  let existing = null;
  try { existing = JSON.parse(await env.TWSE_SNAPSHOTS.get(SNAP_KEY(iso)) || "null"); } catch (e) {}
  const data = {};
  for (const k of Object.keys(fresh))
    data[k] = fresh[k] || (existing && existing.data && existing.data[k]) || null;
  const missing = Object.keys(data).filter((k)=>!data[k]);
  const bundle = {ok: missing.length===0, date: iso, collected_at: new Date().toISOString(),
                  complete: missing.length===0, missing, data};
  await env.TWSE_SNAPSHOTS.put(SNAP_KEY(iso), JSON.stringify(bundle),
                               {expirationTtl: 60*60*24*120});
  return bundle;
}
function taipeiISO(now = new Date()) {
  return new Intl.DateTimeFormat("en-CA", {timeZone: "Asia/Taipei",
    year: "numeric", month: "2-digit", day: "2-digit"}).format(now);
}

export default {
  async fetch(request, env) {
    try {
      const url = new URL(request.url);
      if (url.pathname === "/health") {
        return new Response(JSON.stringify({ok: true, service: "twse-proxy",
          version: "V2.0 — evening snapshot margin/index/SBL"}),
          {headers: {"content-type": "application/json; charset=UTF-8"}});
      }
      if (url.pathname === "/snapshots/bundle") {
        const d = url.searchParams.get("date") || "";
        if (!/^\d{4}-\d{2}-\d{2}$/.test(d) || !env.TWSE_SNAPSHOTS)
          return new Response(JSON.stringify({ok: false, error: "bad date or KV unbound"}),
            {status: 400, headers: {"content-type": "application/json; charset=UTF-8"}});
        const raw = await env.TWSE_SNAPSHOTS.get(SNAP_KEY(d));
        if (!raw) return new Response(JSON.stringify({ok: false, date: d, error: "not found"}),
          {status: 404, headers: {"content-type": "application/json; charset=UTF-8"}});
        return new Response(raw, {headers: {"content-type": "application/json; charset=UTF-8",
          "cache-control": "no-store"}});
      }

      // ==================================================
      // TWSE Proxy V1.2 (V1.1 + upstream date validation)
      //
      // 已驗證 Endpoint（V1.0 原樣，未動）：
      //   IND → TAIEX
      //   MS  → 大盤統計 + 漲跌家數
      //
      // V1.1 新增：
      //   /institutional?date=YYYYMMDD → 三大法人 (RWD BFI82U 金額口徑)
      //
      // 不包含：
      //   T86
      // ==================================================

      // --------------------------------------------------
      // 1. 日期
      //
      // 使用：
      // ?date=20260909
      //
      // 若沒有指定日期，使用目前日期
      // --------------------------------------------------

      let date = url.searchParams.get("date");

      if (!date) {
        const now = new Date();

        date =
          now.getUTCFullYear().toString() +
          String(now.getUTCMonth() + 1).padStart(2, "0") +
          String(now.getUTCDate()).padStart(2, "0");
      }

      // --------------------------------------------------
      // 日期格式驗證
      // --------------------------------------------------

      if (!/^\d{8}$/.test(date)) {
        return new Response(
          JSON.stringify(
            {
              ok: false,
              error: "Invalid date format. Use YYYYMMDD.",
              example: "?date=20260909"
            },
            null,
            2
          ),
          {
            status: 400,
            headers: {
              "content-type": "application/json; charset=UTF-8"
            }
          }
        );
      }

      const formattedDate =
        `${date.slice(0, 4)}-${date.slice(4, 6)}-${date.slice(6, 8)}`;

      // ==================================================
      // TWSE Proxy V1.2 ADDITIVE (2026-11-05)
      // + /institutional?date=YYYYMMDD (三大法人，RWD BFI82U 金額口徑)
      // 預設路由 (IND/MS) 以下完全未動。
      // ==================================================

      // --------------------------------------------------
      // 1b. /institutional（加法路由；預設流程不受影響）
      // --------------------------------------------------

      if (url.pathname === "/institutional") {
        const bfiUrl =
          `https://www.twse.com.tw/rwd/zh/fund/BFI82U?date=${date}&response=json`;

        const bfiResponse = await fetch(bfiUrl, {
          method: "GET",
          headers: {
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json"
          }
        });

        const bfiText = await bfiResponse.text();

        if (!bfiResponse.ok) {
          return new Response(
            JSON.stringify(
              {
                ok: false,
                source: "TWSE",
                proxy: "twse-proxy",
                version: "2.0.0",
                endpoint: "BFI82U",
                date: formattedDate,
                status: bfiResponse.status,
                body: bfiText.slice(0, 500)
              },
              null,
              2
            ),
            {
              status: 502,
              headers: {
                "content-type": "application/json; charset=UTF-8"
              }
            }
          );
        }

        let bfiData;
        try {
          bfiData = JSON.parse(bfiText);
        } catch (error) {
          return new Response(
            JSON.stringify(
              {
                ok: false,
                source: "TWSE",
                proxy: "twse-proxy",
                version: "2.0.0",
                endpoint: "BFI82U",
                date: formattedDate,
                error: "BFI82U JSON parse failed",
                detail: error.message
              },
              null,
              2
            ),
            {
              status: 502,
              headers: {
                "content-type": "application/json; charset=UTF-8"
              }
            }
          );
        }

        // 金額單位：元 → 億元
        const toYi = (v) => {
          if (v === undefined || v === null) return null;
          const n = Number(String(v).replace(/,/g, ""));
          return Number.isFinite(n) ? n / 1e8 : null;
        };

        let foreign = null;
        let trust = null;
        let dealerOwn = null;
        let dealerHedge = null;

        for (const row of bfiData.data || []) {
          if (!Array.isArray(row) || row.length < 4) continue;
          const name = String(row[0] || "");
          const net = toYi(row[3]);
          if (net === null) continue;
          if (name.includes("外資自營商")) {
            foreign = (foreign ?? 0) + net; // 與外資及陸資合併
          } else if (name.includes("外資")) {
            foreign = (foreign ?? 0) + net;
          } else if (name.includes("投信")) {
            trust = (trust ?? 0) + net;
          } else if (name.includes("自營商") && name.includes("避險")) {
            dealerHedge = (dealerHedge ?? 0) + net;
          } else if (name.includes("自營商")) {
            dealerOwn = (dealerOwn ?? 0) + net;
          }
        }

        const dealer =
          dealerOwn !== null || dealerHedge !== null
            ? (dealerOwn ?? 0) + (dealerHedge ?? 0)
            : null;
        const total =
          foreign !== null && trust !== null && dealer !== null
            ? foreign + trust + dealer
            : null;

        // RWD 會忽略 date 參數回傳最新；如實回報實際日期
        const actualDate = String(bfiData.date || "");
        const requestedCompact = date;
        const actualCompact = actualDate.replace(/-/g, "");

        return new Response(
          JSON.stringify(
            {
              ok:
                foreign !== null &&
                trust !== null &&
                dealer !== null,
              source: "TWSE",
              proxy: "twse-proxy",
              version: "2.0.0",
              endpoint: "BFI82U",
              date: formattedDate,
              actual_date: actualDate,
              date_mismatch:
                actualCompact !== requestedCompact,
              unit: "億元 (新台幣億元)",
              data: {
                foreign,
                investment_trust: trust,
                dealer,
                total
              }
            },
            null,
            2
          ),
          {
            status: 200,
            headers: {
              "content-type":
                "application/json; charset=UTF-8",
              "cache-control":
                "no-store"
            }
          }
        );
      }

      // ==================================================
      // 2. 取得 IND（以下預設流程 V1.0 原樣，未動）
      // ==================================================

      const indUrl =
        `https://www.twse.com.tw/exchangeReport/MI_INDEX?response=json&date=${date}&type=IND`;

      const indResponse = await fetch(indUrl, {
        method: "GET",
        headers: {
          "User-Agent": "Mozilla/5.0",
          "Accept": "application/json"
        }
      });

      const indText = await indResponse.text();

      if (!indResponse.ok) {
        return new Response(
          JSON.stringify(
            {
              ok: false,
              source: "TWSE",
              endpoint: "IND",
              date: formattedDate,
              status: indResponse.status,
              body: indText
            },
            null,
            2
          ),
          {
            status: 502,
            headers: {
              "content-type": "application/json; charset=UTF-8"
            }
          }
        );
      }

      // ==================================================
      // 3. 解析 IND
      // ==================================================

      let indData;

      try {
        indData = JSON.parse(indText);
      } catch (error) {
        return new Response(
          JSON.stringify(
            {
              ok: false,
              source: "TWSE",
              endpoint: "IND",
              date: formattedDate,
              error: "IND JSON parse failed",
              detail: error.message
            },
            null,
            2
          ),
          {
            status: 502,
            headers: {
              "content-type": "application/json; charset=UTF-8"
            }
          }
        );
      }

      // 驗證 IND 上游實際日期；不可用請求日期冒充資料日期
      const indActualDate = String(indData.date || "");
      const compactDate = (value) => value.replace(/[^0-9]/g, "");
      const indDateValid = compactDate(indActualDate) === date;
      if (!indDateValid) {
        return new Response(JSON.stringify({
          ok: false, source: "TWSE", proxy: "twse-proxy", version: "2.0.0",
          endpoint: "IND", date: formattedDate, actual_date: indActualDate || null,
          date_mismatch: true, error: "IND upstream date missing or mismatched"
        }, null, 2), {
          status: 502, headers: { "content-type": "application/json; charset=UTF-8", "cache-control": "no-store" }
        });
      }

      // ==================================================
      // 4. 取得 MS
      // ==================================================

      const msUrl =
        `https://www.twse.com.tw/exchangeReport/MI_INDEX?response=json&date=${date}&type=MS`;

      const msResponse = await fetch(msUrl, {
        method: "GET",
        headers: {
          "User-Agent": "Mozilla/5.0",
          "Accept": "application/json"
        }
      });

      const msText = await msResponse.text();

      if (!msResponse.ok) {
        return new Response(
          JSON.stringify(
            {
              ok: false,
              source: "TWSE",
              endpoint: "MS",
              date: formattedDate,
              status: msResponse.status,
              body: msText
            },
            null,
            2
          ),
          {
            status: 502,
            headers: {
              "content-type": "application/json; charset=UTF-8"
            }
          }
        );
      }

      // ==================================================
      // 5. 解析 MS
      // ==================================================

      let msData;

      try {
        msData = JSON.parse(msText);
      } catch (error) {
        return new Response(
          JSON.stringify(
            {
              ok: false,
              source: "TWSE",
              endpoint: "MS",
              date: formattedDate,
              error: "MS JSON parse failed",
              detail: error.message
            },
            null,
            2
          ),
          {
            status: 502,
            headers: {
              "content-type": "application/json; charset=UTF-8"
            }
          }
        );
      }

      // 驗證 MS 上游實際日期；不符時只停用 MS 衍生欄位
      const msActualDate = String(msData.date || "");
      const msDateValid = compactDate(msActualDate) === date;

      // ==================================================
      // 6. 擷取 TAIEX
      // ==================================================

      let taiex = null;

      for (const table of indData.tables || []) {
        if (!Array.isArray(table.data)) continue;

        for (const row of table.data) {
          if (row[0] === "發行量加權股價指數") {
            taiex = {
              name: row[0],
              close: row[1],
              direction: row[2],
              change: row[3],
              change_percent: row[4],
              note: row[5] || ""
            };

            break;
          }
        }

        if (taiex) break;
      }

      // ==================================================
      // 7. 擷取大盤統計資訊
      // ==================================================

      let marketStatistics = null;

      for (const table of (msDateValid ? msData.tables || [] : [])) {
        if (!Array.isArray(table.data)) continue;

        if (
          typeof table.title === "string" &&
          table.title.includes("大盤統計資訊")
        ) {
          marketStatistics = table;
          break;
        }
      }

      // ==================================================
      // 8. 擷取漲跌證券數
      // ==================================================

      let advanceDecline = null;

      for (const table of msData.tables || []) {
        if (!Array.isArray(table.data)) continue;

        if (
          typeof table.title === "string" &&
          table.title.includes("漲跌證券數合計")
        ) {
          advanceDecline = table;
          break;
        }
      }

      // ==================================================
      // 9. 建立正式標準化 JSON
      // ==================================================

      const result = {
        ok: indDateValid && !!taiex,

        source: "TWSE",

        proxy: "twse-proxy",

        version: "2.0.0",

        date: formattedDate,

        endpoints: {
          IND: {
            status: indResponse.status,
            fetch_ok: indResponse.ok,
            actual_date: indActualDate,
            date_valid: indDateValid
          },

          MS: {
            status: msResponse.status,
            fetch_ok: msResponse.ok,
            actual_date: msActualDate || null,
            date_valid: msDateValid
          }
        },

        data: {
          taiex: taiex,

          market_statistics: msDateValid ? marketStatistics : null,

          advance_decline: msDateValid ? advanceDecline : null
        }
      };

      // ==================================================
      // 10. 回傳
      // ==================================================

      return new Response(
        JSON.stringify(result, null, 2),
        {
          status: 200,
          headers: {
            "content-type":
              "application/json; charset=UTF-8",

            "cache-control":
              "no-store"
          }
        }
      );

    } catch (error) {

      // ==================================================
      // Error Handler
      // ==================================================

      return new Response(
        JSON.stringify(
          {
            ok: false,

            source: "TWSE",

            proxy: "twse-proxy",

            version: "2.0.0",

            error: error.message
          },
          null,
          2
        ),
        {
          status: 500,
          headers: {
            "content-type":
              "application/json; charset=UTF-8"
          }
        }
      );
    }
  },
  async scheduled(event, env, ctx) {
    ctx.waitUntil(collectTwseSnapshot(env, taipeiISO()));
  }
};

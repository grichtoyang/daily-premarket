import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
const source = readFileSync(new URL("../workers/taifex-proxy_V1.8.js", import.meta.url), "utf8").replace(/\r\n/g, "\n");
function section(start, end) {
  const i = source.indexOf(start);
  assert.notEqual(i, -1, "missing " + start);
  const j = source.indexOf(end, i + start.length);
  assert.notEqual(j, -1, "missing end " + end);
  return source.slice(i, j);
}
assert.match(section("async function fetchTAIFEX(path)", "function institutionCode"), /AbortSignal\.timeout\(isDayInstitutional\s*\?\s*12000\s*:\s*15000\)/);
assert.match(section("async function fetchTAIFEX(path)", "function institutionCode"), /deadlineAt: institutionalDeadlineAt/);
assert.match(section("async function fetchTAIFEX(path)", "function institutionCode"), /!pageDataDate\(html\)/);
assert.match(section("async function fetchOpenAPIInstitutionalFutures", "async function fetchOpenAPIInstitutionalOptionsRows"), /timeoutMs: Number\.isFinite\(options\.timeoutMs\) \? options\.timeoutMs : 8000/);
assert.match(section("async function fetchOpenAPIInstitutionalFutures", "async function fetchOpenAPIInstitutionalOptionsRows"), /dates\.length !== 1/);
assert.match(section("function parseFuturesInstitutional", "function parseFuturesInstitutionalOI"), /seen\.has\(institution\)/);
assert.match(section("function parseFuturesInstitutional", "function parseFuturesInstitutionalOI"), /investment_trust/);
assert.match(section("async function institutionalEndpoint", "/* =========================\n   Worker"), /parsed\.found !== true/);
assert.match(source, /date: fb\.date/);
assert.match(source, /sourceDateMatches = key !== "fut_trade_day" \|\| r\.date === taipeiISO/);

const parserStart = source.indexOf("function parseFuturesInstitutional(rows)");
const parserEnd = source.indexOf("function parseFuturesInstitutionalOI(rows)", parserStart);
assert.notEqual(parserStart, -1);
assert.notEqual(parserEnd, -1);
const parserSource = source.slice(parserStart, parserEnd);
const institutionCode = name => ({
  "外資": "foreign", "投信": "investment_trust", "自營商": "dealer",
  "陸資": "china_capital"
})[name] || null;
const parseNumber = value => {
  if (value === null || value === undefined) return null;
  const s = String(value).replace(/,/g, "").trim();
  if (!s || s === "-" || s === "--") return 0;
  const n = Number(s);
  return Number.isFinite(n) ? n : null;
};
const parseFuturesInstitutional = new Function(
  "institutionCode", "number", parserSource + "; return parseFuturesInstitutional;"
)(institutionCode, parseNumber);
const completeRows = [
  ["臺股期貨", "外資", 1, 2, 3, 4, 5, 6],
  ["臺股期貨", "投信", 1, 2, 3, 4, 5, 6],
  ["臺股期貨", "自營商", 1, 2, 3, 4, 5, 6]
];
assert.equal(parseFuturesInstitutional(completeRows).found, true);
assert.equal(parseFuturesInstitutional(completeRows.slice(0, 2)).found, false);
assert.equal(parseFuturesInstitutional([
  completeRows[0], completeRows[1], completeRows[1]
]).found, false);
assert.equal(parseFuturesInstitutional([
  ...completeRows, completeRows[0]
]).found, false);
assert.equal(parseFuturesInstitutional([
  completeRows[0], completeRows[1], ["臺股期貨", "自營商", 1, null, 3, 4, 5, 6]
]).found, false);
assert.equal(parseFuturesInstitutional([
  completeRows[0], completeRows[1], ["臺股期貨", "自營商", 1, "", 3, 4, 5, 6]
]).found, false);


const fallbackStart = source.indexOf("async function fetchOpenAPIInstitutionalFutures(options = {})");
const fallbackEnd = source.indexOf("async function fetchOpenAPIInstitutionalOptionsRows", fallbackStart);
const fallbackSource = source.slice(fallbackStart, fallbackEnd);
const apiValue = (row, keys) => {
  for (const key of keys) if (row && Object.prototype.hasOwnProperty.call(row, key)) return row[key];
  return null;
};
const apiDateISO = value => {
  const digits = String(value ?? "").replace(/\D/g, "");
  return digits.length === 8 ? digits.slice(0, 4) + "-" + digits.slice(4, 6) + "-" + digits.slice(6, 8) : null;
};
const apiRows = ["外資", "投信", "自營商"].map(Item => ({
  ContractCode: "臺股期貨", Date: "20261127", Item,
  "TradingVolume(Long)": 1, "TradingValue(Long)(Thousands)": 2,
  "TradingVolume(Short)": 3, "TradingValue(Short)(Thousands)": 4,
  "TradingVolume(Net)": 5, "TradingValue(Net)(Thousands)": 6
}));
const makeFallback = rows => new Function(
  "fetchTAIFEXOpenAPI", "apiValue", "apiDateISO", "number",
  fallbackSource + "; return fetchOpenAPIInstitutionalFutures;"
)(
  async () => ({ found: true, rows }), apiValue, apiDateISO,
  value => value === null || value === undefined ? null : Number(value)
);
const fallbackGood = await makeFallback(apiRows)();
assert.equal(fallbackGood.found, true);
assert.equal(fallbackGood.date, "2026-11-27");
assert.equal(fallbackGood.rows.length, 3);
const fallbackStaleMix = await makeFallback([
  apiRows[0], apiRows[1], { ...apiRows[2], Date: "20261126" }
])();
assert.equal(fallbackStaleMix.found, false);
const fallbackMissingCategory = await makeFallback(apiRows.slice(0, 2))();
assert.equal(fallbackMissingCategory.found, false);
const fallbackDuplicate = await makeFallback([...apiRows, apiRows[0]])();
assert.equal(fallbackDuplicate.found, false);
const fallbackBlankField = await makeFallback([
  apiRows[0], apiRows[1], { ...apiRows[2], "TradingValue(Long)(Thousands)": "" }
])();
assert.equal(fallbackBlankField.found, false);


// Integration-level Worker.fetch tests with mocked upstream responses.
const originalFetch = globalThis.fetch;
async function callInstitutional(mockFetch) {
  globalThis.fetch = mockFetch;
  try {
    const moduleUrl = "data:text/javascript;base64," +
      Buffer.from(source, "utf8").toString("base64");
    const imported = await import(moduleUrl);
    const response = await imported.default.fetch(
      new Request("https://worker.test/futures-institutional"), {}
    );
    return { status: response.status, body: await response.json() };
  } finally {
    globalThis.fetch = originalFetch;
  }
}
function institutionalApiRows(date = "20261127", names = ["外資", "投信", "自營商"]) {
  return names.map(Item => ({
    ContractCode: "臺股期貨", Date: date, Item,
    "TradingVolume(Long)": 1, "TradingValue(Long)(Thousands)": 2,
    "TradingVolume(Short)": 3, "TradingValue(Short)(Thousands)": 4,
    "TradingVolume(Net)": 5, "TradingValue(Net)(Thousands)": 6
  }));
}

const openApiPath = "MarketDataOfMajorInstitutionalTradersDetailsOfFuturesContractsBytheDate";

let primaryCalls = 0, fallbackCalls = 0, primarySignal = null;
const fallbackSuccess = await callInstitutional(async (url, options = {}) => {
  if (String(url).includes(openApiPath)) {
    fallbackCalls++;
    return new Response(JSON.stringify(institutionalApiRows()), {
      status: 200, headers: { "content-type": "application/json" }
    });
  }
  primaryCalls++;
  primarySignal = options.signal;
  throw new Error("simulated primary timeout");
});
assert.equal(primaryCalls, 1);
assert.equal(fallbackCalls, 1);
assert.ok(primarySignal, "primary request must have an abort signal");
assert.equal(fallbackSuccess.status, 200);
assert.equal(fallbackSuccess.body.ok, true);
assert.equal(fallbackSuccess.body.date, "2026-11-27");
assert.equal(fallbackSuccess.body.date_source, "openapi");

const fallbackFailure = await callInstitutional(async (url) => {
  if (String(url).includes(openApiPath)) throw new Error("simulated OpenAPI timeout");
  throw new Error("simulated primary timeout");
});
assert.equal(fallbackFailure.status, 502);
assert.equal(fallbackFailure.body.ok, false);

let incompletePrimaryCalls = 0;
const incompletePrimaryFallback = await callInstitutional(async (url) => {
  if (String(url).includes(openApiPath)) {
    return new Response(JSON.stringify(institutionalApiRows()), {
      status: 200, headers: { "content-type": "application/json" }
    });
  }
  incompletePrimaryCalls++;
  return new Response(
    "<table><tr><td>臺股期貨</td><td>外資</td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td></tr></table>",
    { status: 200, headers: { "content-type": "text/html" } }
  );
});
assert.equal(incompletePrimaryCalls, 1);
assert.equal(incompletePrimaryFallback.status, 200);
assert.equal(incompletePrimaryFallback.body.ok, true);
assert.equal(incompletePrimaryFallback.body.date_source, "openapi");

const staleFallback = await callInstitutional(async (url) => {
  if (String(url).includes(openApiPath)) {
    return new Response(JSON.stringify(institutionalApiRows("20261126")), {
      status: 200, headers: { "content-type": "application/json" }
    });
  }
  throw new Error("simulated primary timeout");
});
assert.equal(staleFallback.status, 200);
assert.equal(staleFallback.body.date, "2026-11-26");
assert.equal(staleFallback.body.date_source, "openapi");

assert.match(source, /sourceDateMatches\s*=\s*key\s*!==\s*"fut_trade_day"\s*\|\|\s*r\.date\s*===\s*taipeiISO/);


// Scheduled handler + KV integration: upstream failures may still yield a
// persisted partial bundle. Verify KV persistence is not mistaken for data completeness.
const scheduledModuleUrl = "data:text/javascript;base64," +
  Buffer.from(source, "utf8").toString("base64");
const scheduledWorker = (await import(scheduledModuleUrl)).default;
const scheduledOriginalFetch = globalThis.fetch;
const scheduledOriginalSetTimeout = globalThis.setTimeout;
const kvWrites = [];
const waitUntilPromises = [];
globalThis.fetch = async () => { throw new Error("simulated upstream unavailable"); };
globalThis.setTimeout = callback => { callback(); return 0; };
try {
  await scheduledWorker.scheduled(
    {},
    {
      SNAPSHOTS: {
        async get(key) {
          return null;
        },
        async put(key, value) {
          kvWrites.push({ key, value });
        },
        async delete(key) {
          return;
        }
      }
    },
    {
      waitUntil(promise) {
        waitUntilPromises.push(promise);
      }
    }
  );
  await Promise.all(waitUntilPromises);
} finally {
  globalThis.fetch = scheduledOriginalFetch;
  globalThis.setTimeout = scheduledOriginalSetTimeout;
}
assert.equal(kvWrites.length, 2, "scheduled handler should write the snapshot and pending recovery marker");
assert.match(kvWrites[0].key, /^snapshot:\d{4}-\d{2}-\d{2}$/);
assert.match(kvWrites[1].key, /^snapshot-pending:\d{4}-\d{2}-\d{2}$/);
assert.equal(JSON.parse(kvWrites[1].value).status, "pending");
const persistedBundle = JSON.parse(kvWrites[0].value);
assert.equal(persistedBundle.date, kvWrites[0].key.slice("snapshot:".length));
assert.equal(persistedBundle.collection_status, "partial");
assert.equal(persistedBundle.coverage.complete, false);
assert.deepEqual(persistedBundle.coverage.available, []);
assert.deepEqual(persistedBundle.coverage.missing, [
  "top10fut", "top10opt", "chain", "fut_trade_day",
  "fut_trade_night", "opt_pos_day", "walls"
]);

const snapshotReadResponse = await scheduledWorker.fetch(
  new Request("https://worker.test/snapshots/bundle?date=" + persistedBundle.date),
  { SNAPSHOTS: { async get(key) {
      assert.equal(key, kvWrites[0].key);
      return kvWrites[0].value;
    } } }
);
const snapshotReadBody = await snapshotReadResponse.json();
assert.equal(snapshotReadBody.ok, true, "KV retrieval can succeed for a partial bundle");
assert.equal(snapshotReadBody.collection_status, "partial");
assert.equal(snapshotReadBody.coverage.complete, false);
assert.equal(snapshotReadBody.data.collection_status, "partial");
assert.equal(
  Object.prototype.hasOwnProperty.call(persistedBundle.data, "fut_trade_day"),
  false,
  "failed/stale daily institutional data must not be written into the snapshot"
);
assert.equal(
  Object.prototype.hasOwnProperty.call(persistedBundle.data, "fut_trade_night"),
  false
);
assert.ok(
  Object.keys(persistedBundle.data).length < 6,
  "simulated upstream failure should produce an explicitly partial data bundle"
);


// KV write rejection must be logged with date/key and remain visible to the runtime.
const kvFailurePromises = [];
const kvFailureLogs = [];
const originalConsoleLog = console.log;
globalThis.fetch = async () => { throw new Error("simulated upstream unavailable"); };
console.log = (...args) => kvFailureLogs.push(args.join(" "));
try {
  await scheduledWorker.scheduled(
    {},
    {
      SNAPSHOTS: {
        async get(key) {
          return null;
        },
        async put() {
          throw new Error("simulated KV write failure");
        }
      }
    },
    {
      waitUntil(promise) {
        kvFailurePromises.push(promise);
      }
    }
  );
  assert.equal(kvFailurePromises.length, 1);
  await assert.rejects(
    Promise.all(kvFailurePromises),
    /simulated KV write failure/
  );
  const kvFailureEvent = kvFailureLogs
    .map(line => { try { return JSON.parse(line); } catch { return null; } })
    .find(event => event?.event === "snapshot_kv_write_failed");
  assert.ok(kvFailureEvent, "KV write failure must emit a structured diagnostic");
  assert.match(kvFailureEvent.date, /^\d{4}-\d{2}-\d{2}$/);
  assert.match(kvFailureEvent.key, /^snapshot:\d{4}-\d{2}-\d{2}$/);
  assert.equal(kvFailureEvent.error, "simulated KV write failure");
} finally {
  globalThis.fetch = scheduledOriginalFetch;
  globalThis.setTimeout = scheduledOriginalSetTimeout;
  console.log = originalConsoleLog;
}


assert.match(source, /function parseOptionsTop10WebRows/);
assert.match(source, /fetchOptionsTop10Rows\(requestedMonth, requestedDate\)/);
assert.match(source, /bundle\.diagnostics\.top10opt/);
assert.match(source, /key === "top10opt"/);

const optionsTop10Html = `
<div>日期：2026/11/30</div>
<table>
<tr><td>臺指</td><td>買權</td><td>週契約</td><td>100</td><td>50%</td><td>200</td><td>60%</td><td>300</td><td>70%</td><td>400</td><td>80%</td><td>500</td></tr>
<tr><td>2026</td><td>12</td><td>110</td><td>51%</td><td>2100</td><td>61%</td><td>310</td><td>71%</td><td>1900</td><td>81%</td><td>510</td></tr>
<tr><td>所有</td><td>契約</td><td>120</td><td>52%</td><td>220</td><td>62%</td><td>320</td><td>72%</td><td>420</td><td>82%</td><td>520</td></tr>
<tr><td>臺指</td><td>賣權</td><td>週契約</td><td>100</td><td>50%</td><td>200</td><td>60%</td><td>300</td><td>70%</td><td>400</td><td>80%</td><td>500</td></tr>
<tr><td>2026</td><td>12</td><td>110</td><td>51%</td><td>1700</td><td>61%</td><td>310</td><td>71%</td><td>2300</td><td>81%</td><td>510</td></tr>
</table>`;

const optionsModuleUrl = "data:text/javascript;base64," +
  Buffer.from(source, "utf8").toString("base64");
const optionsWorker = (await import(optionsModuleUrl)).default;
const originalOptionsFetch = globalThis.fetch;
globalThis.fetch = async url => {
  if (String(url).includes("/OpenInterestOfLargeTradersOptions")) {
    return new Response("", {
      status: 200, headers: { "content-type": "application/json" }
    });
  }
  if (String(url).includes("/cht/3/largeTraderOptQryTbl")) {
    return new Response(optionsTop10Html, {
      status: 200, headers: { "content-type": "text/html" }
    });
  }
  throw new Error("unexpected upstream request: " + String(url));
};
try {
  const response = await optionsWorker.fetch(
    new Request("https://worker.test/options-top10?date=2026-11-30&type=call&month=202612"),
    {}
  );
  const body = await response.json();
  assert.equal(response.status, 200);
  assert.equal(body.ok, true);
  assert.equal(body.source, "taifex_html_table");
  assert.equal(body.date, "2026-11-30");
  assert.equal(body.data.buy, 2100);
  assert.equal(body.data.sell, 1900);
  assert.equal(body.data.net, 200);
} finally {
  globalThis.fetch = originalOptionsFetch;
}

console.log("PASS: V1.8 institutional timeout/fallback/date/completeness scheduled/KV success and failure integration");

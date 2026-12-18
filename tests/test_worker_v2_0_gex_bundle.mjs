import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const source = readFileSync(
  new URL("../workers/taifex-proxy_V2.0.js", import.meta.url), "utf8"
).replace(/\r\n/g, "\n");

function extract(start, end) {
  const i = source.indexOf(start);
  assert.notEqual(i, -1, "missing " + start);
  const j = source.indexOf(end, i + start.length);
  assert.notEqual(j, -1, "missing end " + end);
  return source.slice(i, j);
}
const helpers = new Function(
  extract("const SNAPSHOT_EXPECTED_DATASETS",
          "// Best-effort KV regression guard.") +
  "; return { SNAPSHOT_EXPECTED_DATASETS, SNAPSHOT_DATELESS_DATASETS," +
  " snapshotRetryPlan };"
)();
const { SNAPSHOT_EXPECTED_DATASETS, snapshotRetryPlan } = helpers;

// gex joins the expected datasets (8); catch-up covers it same-day and
// cross-day (dated inputs, strict date identity — not dateless).
assert.deepEqual(SNAPSHOT_EXPECTED_DATASETS, [
  "top10fut", "top10opt", "chain",
  "fut_trade_day", "fut_trade_night", "opt_pos_day", "walls", "gex"
]);
assert.deepEqual(snapshotRetryPlan(["gex"], true), ["gex"]);
assert.deepEqual(snapshotRetryPlan(["gex"], false), ["gex"]);

// GEX bundle validator: shape + finite identity fields.
const validator = new Function(
  "nullableNumber", "apiDateISO",
  extract("function snapshotGexIsValid", "// V2.0: compute GEX") +
  "; return snapshotGexIsValid;"
)(
  v => (v === null || v === undefined || v === "" ? null
        : Number.isFinite(Number(v)) ? Number(v) : null),
  v => (/^\d{4}-\d{2}-\d{2}$/.test(String(v || "")) ? String(v) : null)
);
const goodGex = {
  found: true, date: "2026-12-17",
  levels: [{ strike: 36000, net_gex_1pct: 1.5, gross_gex_1pct: 2.5 }],
  net_gex_1pct: 1.5, gross_gex_1pct: 2.5,
  gamma_wall: { strike: 36000 }
};
assert.equal(validator(goodGex), true);
assert.equal(validator({ ...goodGex, found: false }), false);
assert.equal(validator({ ...goodGex, levels: [] }), false);
assert.equal(validator({ ...goodGex, net_gex_1pct: NaN }), false);
assert.equal(validator({ ...goodGex, date: null }), false);
assert.equal(validator(null), false);

// Collector wiring + strict date identity in missing computation.
assert.match(source, /if \(keys\.includes\("gex"\)\) await collectSnapshotGex/);
assert.match(source, /data\.gex\.date !== bundle\.date/);
assert.match(source, /gamma\.date = taipeiISO/);
assert.match(source, /deadlineAt: startedAt \+ 45000/);

// ---- integration: scheduled handler with mocked fetch + KV ----
const worker = (await import(
  "data:text/javascript;base64," +
  Buffer.from(source, "utf8").toString("base64"))).default;
const originalFetch = globalThis.fetch;
const originalSetTimeout = globalThis.setTimeout;
globalThis.setTimeout = callback => { callback(); return 0; };

function taipeiISO(offsetDays = 0) {
  const tp = new Date(Date.now() + 8 * 3600 * 1000 + offsetDays * 86400000);
  return tp.toISOString().slice(0, 10);
}
function makeKV(seed = {}) {
  const store = new Map(Object.entries(seed));
  return {
    store,
    async get(key) { return store.has(key) ? store.get(key) : null; },
    async put(key, value) { store.set(key, value); },
    async delete(key) { store.delete(key); }
  };
}
function validChain() {
  const rows = [];
  for (let i = 0; i < 60; i++) {
    const strike = 30000 + i * 100;
    for (const type of ["call", "put"]) {
      rows.push({ contract_month: "202701", contract_expiry_date: "20270120",
                  strike, type, open_interest: 100 + i });
    }
  }
  return rows;
}
function completeBundle(date, gexDate = date) {
  return {
    version: "1.4", date, collected_at: date + "T10:00:00.000Z",
    diagnostics: {},
    data: {
      top10fut: [{ Contract: "TX", TypeOfTraders: "0",
                   Date: date.replace(/-/g, ""), Top10Buy: 10, Top10Sell: 5 }],
      top10opt: ["買權", "賣權"].map(CallPut => ({
        Contract: "TXO", TypeOfTraders: "0", CallPut,
        Date: date.replace(/-/g, ""), Top10Buy: 10, Top10Sell: 5 })),
      chain: validChain(),
      fut_trade_day: [{ institution: "foreign" }],
      fut_trade_night: [{ institution: "foreign" }],
      opt_pos_day: [{ institution: "foreign" }],
      walls: { call_wall: { strike: 36000 }, put_wall: { strike: 34000 },
               max_pain: { strike: 35000 },
               primary_expiry: { contract_month: "202701", expiry: "2027-01-20" } },
      gex: { ...goodGex, date: gexDate }
    }
  };
}
function duePending(date) {
  return JSON.stringify({
    date, status: "pending", retry_count: 0, max_retries: 4, missing: [],
    next_retry_at: new Date(Date.now() - 60000).toISOString(),
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(), last_error: "test"
  });
}

try {
  const health = await (await worker.fetch(
    new Request("https://worker.test/health"), {})).json();
  assert.match(health.version, /^V2\.0/);

  // All upstream down: pending covers all 8 datasets incl. gex.
  const today = taipeiISO();
  let kv = makeKV();
  globalThis.fetch = async () => { throw new Error("upstream down"); };
  await worker.scheduled({ cron: "0 10 * * 2-6" }, { SNAPSHOTS: kv });
  const pendingA = JSON.parse(kv.store.get(`snapshot-pending:${today}`));
  assert.deepEqual(pendingA.missing, SNAPSHOT_EXPECTED_DATASETS);

  // Complete bundle incl. gex: recollection failure must not regress it.
  kv = makeKV({ [`snapshot:${today}`]: JSON.stringify(completeBundle(today)) });
  await worker.scheduled({ cron: "0 10 * * 2-6" }, { SNAPSHOTS: kv });
  const bundleB = JSON.parse(kv.store.get(`snapshot:${today}`));
  assert.equal(bundleB.collection_status, "complete");
  assert.equal(kv.store.has(`snapshot-pending:${today}`), false);

  // Wrong-date gex never satisfies the bundle: catch-up keeps it missing.
  kv = makeKV({
    [`snapshot:${today}`]:
      JSON.stringify(completeBundle(today, taipeiISO(-1))),
    [`snapshot-pending:${today}`]: duePending(today)
  });
  await worker.scheduled({ cron: "*/30 * * * *" }, { SNAPSHOTS: kv });
  const pendingC = JSON.parse(kv.store.get(`snapshot-pending:${today}`));
  assert.deepEqual(pendingC.missing, ["gex"]);
} finally {
  globalThis.fetch = originalFetch;
  globalThis.setTimeout = originalSetTimeout;
}

console.log("PASS: V2.0 GEX-in-bundle datasets/validator/catch-up");

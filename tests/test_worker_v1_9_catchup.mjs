import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const source = readFileSync(
  new URL("../workers/taifex-proxy_V1.9.js", import.meta.url), "utf8"
).replace(/\r\n/g, "\n");

// ---- pure decision helpers, extracted from the shipped source ----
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
  " SNAPSHOT_MAX_RETRIES, snapshotRetryPlan, snapshotPendingAfterAttempt };"
)();
const { SNAPSHOT_EXPECTED_DATASETS, SNAPSHOT_MAX_RETRIES,
        snapshotRetryPlan, snapshotPendingAfterAttempt } = helpers;

assert.deepEqual(SNAPSHOT_EXPECTED_DATASETS, [
  "top10fut", "top10opt", "chain",
  "fut_trade_day", "fut_trade_night", "opt_pos_day", "walls"
]);
// Every single missing dataset schedules a same-day catch-up fetch.
for (const key of SNAPSHOT_EXPECTED_DATASETS) {
  assert.deepEqual(snapshotRetryPlan([key], true), [key],
    `same-day plan must include ${key}`);
}
// Cross-day: dateless datasets are never backfilled with next-day content;
// date-verifiable ones (incl. walls via dated chain) still are.
assert.deepEqual(
  snapshotRetryPlan([...SNAPSHOT_EXPECTED_DATASETS], false),
  ["top10fut", "top10opt", "chain", "fut_trade_day", "walls"]);
assert.deepEqual(snapshotRetryPlan(["fut_trade_night"], false), []);
assert.deepEqual(snapshotRetryPlan(["opt_pos_day"], false), []);

// Retry budget: backoff 30/60/60, exhausted at cap, progress resets.
const now = Date.parse("2026-12-17T10:00:00Z");
let step = snapshotPendingAfterAttempt(
  { retry_count: 0 }, ["top10fut"], false, now);
assert.equal(step.status, "pending");
assert.equal(step.retry_count, 1);
assert.equal(Date.parse(step.next_retry_at) - now, 30 * 60 * 1000);
step = snapshotPendingAfterAttempt({ retry_count: 1 }, ["top10fut"], false, now);
assert.equal(Date.parse(step.next_retry_at) - now, 60 * 60 * 1000);
step = snapshotPendingAfterAttempt(
  { retry_count: SNAPSHOT_MAX_RETRIES - 1 }, ["top10fut"], false, now);
assert.equal(step.status, "exhausted");
assert.equal(step.next_retry_at, null);
step = snapshotPendingAfterAttempt(
  { retry_count: SNAPSHOT_MAX_RETRIES - 1 }, ["top10fut"], true, now);
assert.equal(step.status, "pending");
assert.equal(step.retry_count, 0);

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
      rows.push({
        contract_month: "202701",
        contract_expiry_date: "20270120",
        strike, type, open_interest: 100 + i
      });
    }
  }
  return rows;
}
function completeBundle(date, omit = []) {
  const data = {
    top10fut: [{ Contract: "TX", TypeOfTraders: "0", Date: date.replace(/-/g, ""),
                  Top10Buy: 10, Top10Sell: 5 }],
    top10opt: ["買權", "賣權"].map(CallPut => ({
      Contract: "TXO", TypeOfTraders: "0", CallPut,
      Date: date.replace(/-/g, ""), Top10Buy: 10, Top10Sell: 5 })),
    chain: validChain(),
    fut_trade_day: [{ institution: "foreign" }],
    fut_trade_night: [{ institution: "foreign" }],
    opt_pos_day: [{ institution: "foreign" }],
    walls: {
      call_wall: { strike: 36000 }, put_wall: { strike: 34000 },
      max_pain: { strike: 35000 },
      primary_expiry: { contract_month: "202701", expiry: "2027-01-20" }
    }
  };
  for (const key of omit) delete data[key];
  return {
    version: "1.4", date,
    collected_at: date + "T10:00:00.000Z",
    data, diagnostics: {}
  };
}
function duePending(date, retryCount = 0) {
  return JSON.stringify({
    date, status: "pending", retry_count: retryCount, max_retries: 4,
    missing: [], next_retry_at: new Date(Date.now() - 60000).toISOString(),
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(), last_error: "test"
  });
}

try {
  // Health reports V1.9.
  const health = await (await worker.fetch(
    new Request("https://worker.test/health"), {})).json();
  assert.match(health.version, /^V1\.9/);

  // A. Daily collection, every upstream down: pending covers ALL datasets.
  const today = taipeiISO();
  let kv = makeKV();
  globalThis.fetch = async () => { throw new Error("upstream down"); };
  await worker.scheduled({ cron: "0 10 * * 2-6" }, { SNAPSHOTS: kv });
  const bundleA = JSON.parse(kv.store.get(`snapshot:${today}`));
  assert.equal(bundleA.collection_status, "partial");
  assert.deepEqual(bundleA.coverage.missing, SNAPSHOT_EXPECTED_DATASETS);
  const pendingA = JSON.parse(kv.store.get(`snapshot-pending:${today}`));
  assert.equal(pendingA.status, "pending");
  assert.deepEqual(pendingA.missing, SNAPSHOT_EXPECTED_DATASETS);

  // B. Catch-up: only top10fut missing (chain/walls present — the old
  // code never retried this). Mocked OpenAPI success fills it, pending
  // cleared, bundle complete, collected_at untouched.
  kv = makeKV({
    [`snapshot:${today}`]: JSON.stringify(completeBundle(today, ["top10fut"])),
    [`snapshot-pending:${today}`]: duePending(today)
  });
  globalThis.fetch = async url => {
    if (String(url).includes("/OpenInterestOfLargeTradersFutures")) {
      return new Response(JSON.stringify([{
        Contract: "TX", TypeOfTraders: "0",
        Date: today.replace(/-/g, ""), Top10Buy: 123, Top10Sell: 45
      }]), { status: 200, headers: { "content-type": "application/json" } });
    }
    throw new Error("unexpected fetch " + url);
  };
  await worker.scheduled({ cron: "*/30 * * * *" }, { SNAPSHOTS: kv });
  const bundleB = JSON.parse(kv.store.get(`snapshot:${today}`));
  assert.equal(bundleB.collection_status, "complete");
  assert.equal(bundleB.data.top10fut[0].Top10Buy, 123);
  assert.equal(bundleB.collected_at, today + "T10:00:00.000Z");
  assert.ok(bundleB.recovery.top10fut, "recovery time recorded");
  assert.equal(kv.store.has(`snapshot-pending:${today}`), false);

  // C. No-progress attempts exhaust at the cap.
  kv = makeKV({
    [`snapshot:${today}`]: JSON.stringify(completeBundle(today, ["top10fut"])),
    [`snapshot-pending:${today}`]: duePending(today, SNAPSHOT_MAX_RETRIES - 1)
  });
  globalThis.fetch = async () => { throw new Error("still down"); };
  await worker.scheduled({ cron: "*/30 * * * *" }, { SNAPSHOTS: kv });
  const pendingC = JSON.parse(kv.store.get(`snapshot-pending:${today}`));
  assert.equal(pendingC.status, "exhausted");
  assert.equal(pendingC.next_retry_at, null);
  assert.deepEqual(pendingC.missing, ["top10fut"]);

  // D. Cross-day: yesterday's bundle missing only a dateless dataset is
  // NOT backfilled with today's content; marker goes to manual_review.
  const yesterday = taipeiISO(-1);
  kv = makeKV({
    [`snapshot:${yesterday}`]:
      JSON.stringify(completeBundle(yesterday, ["fut_trade_night"])),
    [`snapshot-pending:${yesterday}`]: duePending(yesterday)
  });
  let fetchCalls = 0;
  globalThis.fetch = async () => { fetchCalls++; throw new Error("down"); };
  await worker.scheduled({ cron: "*/30 * * * *" }, { SNAPSHOTS: kv });
  const pendingD = JSON.parse(kv.store.get(`snapshot-pending:${yesterday}`));
  assert.equal(pendingD.status, "manual_review");
  assert.match(pendingD.last_error, /dateless/);
  assert.equal(fetchCalls, 0, "dateless dataset must not be refetched cross-day");

  // E. Complete bundle: daily recollection failure must not regress it,
  // and no pending is created.
  kv = makeKV({
    [`snapshot:${today}`]: JSON.stringify(completeBundle(today))
  });
  globalThis.fetch = async () => { throw new Error("upstream down"); };
  await worker.scheduled({ cron: "0 10 * * 2-6" }, { SNAPSHOTS: kv });
  const bundleE = JSON.parse(kv.store.get(`snapshot:${today}`));
  assert.equal(bundleE.collection_status, "complete");
  assert.equal(kv.store.has(`snapshot-pending:${today}`), false);
} finally {
  globalThis.fetch = originalFetch;
  globalThis.setTimeout = originalSetTimeout;
}

console.log("PASS: V1.9 full-dataset catch-up decision/retry/integration");

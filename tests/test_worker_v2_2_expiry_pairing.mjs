import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const source = readFileSync(
  new URL("../workers/taifex-proxy_V2.2.js", import.meta.url), "utf8"
).replace(/\r\n/g, "\n");

function extract(start, end) {
  const i = source.indexOf(start);
  assert.notEqual(i, -1, "missing " + start);
  const j = source.indexOf(end, i + start.length);
  assert.notEqual(j, -1, "missing end " + end);
  return source.slice(i, j);
}

const helpers = new Function(
  extract("function isoCompactDate", "function choosePrimaryTXOExpiry") +
  extract("function expiryKey", "function calculateKeyLevelsForExpiry") +
  "; return { buildExpirySelectionDiagnostics, findCommonExpiryWithDiagnostics, filterExpiry };"
)();
const { findCommonExpiryWithDiagnostics, filterExpiry } = helpers;

const row = (month, expiry, strike = 39000, type = "call") => ({
  contract_month: month, contract_expiry_date: expiry, strike, type,
  open_interest: 100, delta: 0.5
});

// Holiday-shifted weekly: 202612F4 chain labels 2026-12-25 (holiday),
// Delta official expiry 2026-12-28. W4 settles 12-23, W5 on 12-30.
const chain = [
  row("202612W4", "2026-12-23"), row("202612W4", "2026-12-23", 39000, "put"),
  row("202612F4", "2026-12-25"), row("202612F4", "2026-12-25", 39000, "put"),
  row("202612W5", "2026-12-30"), row("202612W5", "2026-12-30", 39000, "put"),
  row("202701", "2027-01-20"), row("202701", "2027-01-20", 39000, "put")
];
const delta = [
  row("202612W4", "2026-12-23"), row("202612W4", "2026-12-23", 39000, "put"),
  row("202612F4", "2026-12-28"), row("202612F4", "2026-12-28", 39000, "put"),
  row("202612W5", "2026-12-30"), row("202612W5", "2026-12-30", 39000, "put"),
  row("202701", "2027-01-20"), row("202701", "2027-01-20", 39000, "put")
];

// 12-21..12-23 reports: W4 nearest future (12-23 same-day skipped on 12-23).
assert.equal(findCommonExpiryWithDiagnostics(chain, delta, "2026-12-21").selected.contract_month, "202612W4");
assert.equal(findCommonExpiryWithDiagnostics(chain, delta, "2026-12-23").selected.contract_month, "202612F4");

// 12-24 report (T0=12-23): F4 selected, Delta date authoritative.
const sel24 = findCommonExpiryWithDiagnostics(chain, delta, "2026-12-24");
assert.equal(sel24.selected.contract_month, "202612F4");
assert.equal(sel24.selected.expiry, "2026-12-28");
assert.equal(sel24.selected.chain_expiry, "2026-12-25");
assert.equal(sel24.diagnostics.selection_reason,
  "earliest_future_contract_month_match_delta_expiry_authoritative");
// Chain rows (labelled 12-25) and Delta rows (12-28) both filter in by code.
assert.equal(filterExpiry(chain, sel24.selected, false).length, 2);
assert.equal(filterExpiry(delta, sel24.selected, true).length, 2);

// 12-28: F4 is same-day official expiry -> skipped, W5 next.
assert.equal(findCommonExpiryWithDiagnostics(chain, delta, "2026-12-28").selected.contract_month, "202612W5");
// 12-29: W5. 12-30: monthly.
assert.equal(findCommonExpiryWithDiagnostics(chain, delta, "2026-12-29").selected.contract_month, "202612W5");
assert.equal(findCommonExpiryWithDiagnostics(chain, delta, "2026-12-30").selected.contract_month, "202701");

// Same class, farther out: 202709 chain 2027-09-15 vs Delta 2027-09-16.
const chain2 = [row("202709", "2027-09-15"), row("202710", "2027-10-20")];
const delta2 = [row("202709", "2027-09-16"), row("202710", "2027-10-20")];
const sel2 = findCommonExpiryWithDiagnostics(chain2, delta2, "2027-09-10");
assert.equal(sel2.selected.contract_month, "202709");
assert.equal(sel2.selected.expiry, "2027-09-16");

// Normal exact pairing unchanged.
const selExact = findCommonExpiryWithDiagnostics(
  [row("202701", "2027-01-20")], [row("202701", "2027-01-20")], "2026-12-21");
assert.equal(selExact.selected.contract_month, "202701");
assert.equal(selExact.diagnostics.selection_reason, "earliest_future_exact_common_expiry");

// Label-mismatch fallback retained (codes differ, unique date).
const selLabel = findCommonExpiryWithDiagnostics(
  [row("202701W3", "2027-01-20")], [row("202701", "2027-01-20")], "2026-12-21");
assert.equal(selLabel.selected.contract_month, "202701W3");
assert.equal(filterExpiry([row("202701", "2027-01-20")], selLabel.selected, true).length, 1);

// No common code/date -> honest null.
assert.equal(findCommonExpiryWithDiagnostics(
  [row("202701", "2027-01-20")], [row("202702", "2027-02-17")], "2026-12-21").selected, null);

assert.match(source, /V2\.2 — expiry pairing by contract code/);
console.log("test_worker_v2_2_expiry_pairing OK");

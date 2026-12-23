// Audit severity tiers (user-approved 2026-12-23, option A).
//
// BLOCK  — data/content defects: missing sections or labels that mean
//          data is not shown, wrong/absent values, page errors, tab
//          render failure. Publish stops; yesterday's dashboard must
//          not silently stand in for today's plan.
// WARN   — pure visual defects: chart label overlap, horizontal
//          overflow, card/grid layout deviations. Publish proceeds
//          (a stale plan misleads trading far more than a 14x7px
//          label overlap, V9 #875), the warning is recorded in the
//          audit report, the Actions log (::warning::) and the
//          dashboard freshness-lamp note, and fixed afterwards.
//
// The audit script calls warn() for WARN-tier checks and keeps
// throwing for BLOCK-tier checks. This module holds the pure
// helpers so both tiers are unit-testable without a browser.

export function makeWarner(warnings) {
  return (message) => {
    warnings.push(message);
    console.log(`::warning::AUDIT visual warning (publish proceeds): ${message}`);
  };
}

export function auditStatus({ fatal, pageErrors, warnings }) {
  if (fatal || (pageErrors && pageErrors.length)) return "FAIL";
  if (warnings && warnings.length) return "PASS_WITH_WARNINGS";
  return "PASS";
}

// Append visual warnings to the freshness lamp note of a dashboard
// data object (mutates and returns it). Lamp level/label describe
// DATA state and are deliberately unchanged: a visual defect must
// not recolour the data lamp or alter the missing count.
export function applyVisualWarningsToLamp(dataObj, warnings) {
  if (!warnings || !warnings.length) return dataObj;
  const lamp = dataObj?.analysis?.data_freshness;
  if (!lamp) return dataObj;
  const first = warnings[0];
  const note = `版面警告 ${warnings.length} 項（視覺瑕疵，不影響資料，待修）：${first}` +
    (warnings.length > 1 ? `；另 ${warnings.length - 1} 項見 audit report` : "");
  lamp.summary = lamp.summary ? `${lamp.summary}；${note}` : note;
  lamp.items = Array.isArray(lamp.items) ? lamp.items : [];
  lamp.items.push({
    label: "版面警告",
    status: "visual_warning",
    detail: warnings.join(" | "),
  });
  lamp.visual_warnings = warnings.slice();
  return dataObj;
}

// Re-inject a patched data object into a built dashboard HTML file
// (the workflow injects window.DASHBOARD_DATA before the audit
// runs). Returns the new HTML, or null when no injection is found.
export function reinjectDashboardData(html, dataObj) {
  const marker = "<script>window.DASHBOARD_DATA=";
  const start = html.indexOf(marker);
  if (start < 0) return null;
  const end = html.indexOf(";</script>", start);
  if (end < 0) return null;
  const data = JSON.stringify(dataObj).replaceAll("</", "<\\/");
  return html.slice(0, start) + marker + data + html.slice(end);
}

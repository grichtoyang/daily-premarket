"""Audit severity tiers (user-approved A, 2026-12-23).

Data/content defects block publish; pure visual defects (label
overlap, overflow, layout) warn only, publish proceeds, warning
recorded in audit report + lamp note. V9 #875 blocked a whole day
on a 14x7px label overlap while data was zero-missing.
"""
import json
import pathlib
import shutil
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
AUDIT = (ROOT / "tests/browser_dashboard_audit.mjs").read_text(encoding="utf-8")
TIERS = ROOT / "tests/audit_tiers.mjs"


class TestTierClassification(unittest.TestCase):
    def test_visual_checks_warn_not_throw(self):
        for marker in ("chart text overlap", "horizontal overflow",
                       "card is not full width", "column(s) at",
                       "chart wider than viewport",
                       "one full-width column", "one-column synthesis",
                       "glossary layout"):
            self.assertIn(marker, AUDIT)
            for line in AUDIT.splitlines():
                if marker in line:
                    self.assertNotIn("throw", line, marker)
        self.assertIn("warn(`${viewport.name} / ${tab.label}: chart text overlap", AUDIT)
        self.assertIn("warn(`${viewport.name} / ${tab.label}: horizontal overflow", AUDIT)

    def test_data_checks_still_block(self):
        # Missing data/sections/labels and page errors must still throw.
        for marker in ("volume profile VA labels missing",
                       "chip labels missing",
                       "news cards do not display",
                       "missing sections",
                       "invisible chart canvas",
                       "no visible chart canvas",
                       "Browser page or console errors",
                       "glossary missing/incomplete",
                       "measuring variant cards not labelled"):
            self.assertIn(marker, AUDIT, marker)
            self.assertTrue(
                any(marker in line and "throw" in line
                    for line in AUDIT.splitlines()), marker)

    def test_warning_recorded_in_report_and_lamp(self):
        self.assertIn("warnings,", AUDIT)  # report.json field
        self.assertIn("applyVisualWarningsToLamp", AUDIT)
        self.assertIn("reinjectDashboardData", AUDIT)
        self.assertIn("[AUDIT-TIMING]", AUDIT)


@unittest.skipUnless(shutil.which("node"), "node required")
class TestTierSimulation(unittest.TestCase):
    def run_node(self, script):
        out = subprocess.run(
            ["node", "--input-type=module", "-e", script],
            cwd=ROOT, capture_output=True, text=True, timeout=60)
        self.assertEqual(out.returncode, 0, out.stderr)
        return json.loads(out.stdout.strip().splitlines()[-1])

    def test_both_tiers_and_lamp_patch(self):
        result = self.run_node("""
import { makeWarner, auditStatus, applyVisualWarningsToLamp,
         reinjectDashboardData } from "./tests/audit_tiers.mjs";
// WARN tier: visual defect warns, status passes with warnings.
const warnings = [];
const warn = makeWarner(warnings);
warn('mobile / 選擇權: chart text overlap: canvas#32 "Put OI" x "現價" (14x7px)');
const warnStatus = auditStatus({ fatal: null, pageErrors: [], warnings });
// BLOCK tier: fatal/page errors fail even with warnings present.
const blockStatus = auditStatus({ fatal: new Error("missing sections"),
                                  pageErrors: [], warnings });
const cleanStatus = auditStatus({ fatal: null, pageErrors: [], warnings: [] });
// Lamp note: summary/items gain the warning; data state untouched.
const data = { analysis: { data_freshness: {
  level: "yellow", label: "零缺失（部分資料使用備援來源）",
  summary: "美債殖利率：Treasury yield.xml 備援",
  items: [], real_missing_count: 0 } } };
applyVisualWarningsToLamp(data, warnings);
const lamp = data.analysis.data_freshness;
// HTML re-injection round-trips the patched object.
const html = "<head><script>window.DASHBOARD_DATA={\\"old\\":1};</script></head>";
const patched = reinjectDashboardData(html, data);
const reinjected = JSON.parse(
  patched.match(/window\\.DASHBOARD_DATA=(.*);<\\/script>/)[1]);
console.log(JSON.stringify({ warnStatus, blockStatus, cleanStatus,
  level: lamp.level, label: lamp.label,
  missing: lamp.real_missing_count,
  summaryHasWarning: lamp.summary.includes("版面警告 1 項"),
  itemStatus: lamp.items.at(-1).status,
  reinjectedSummary: reinjected.analysis.data_freshness.summary
    .includes("Put OI") }));
""")
        self.assertEqual(result["warnStatus"], "PASS_WITH_WARNINGS")
        self.assertEqual(result["blockStatus"], "FAIL")
        self.assertEqual(result["cleanStatus"], "PASS")
        self.assertEqual(result["level"], "yellow")
        self.assertEqual(result["label"], "零缺失（部分資料使用備援來源）")
        self.assertEqual(result["missing"], 0)
        self.assertTrue(result["summaryHasWarning"])
        self.assertEqual(result["itemStatus"], "visual_warning")
        self.assertTrue(result["reinjectedSummary"])

    def test_no_warnings_no_lamp_change(self):
        result = self.run_node("""
import { applyVisualWarningsToLamp } from "./tests/audit_tiers.mjs";
const data = { analysis: { data_freshness: {
  level: "green", label: "全部最新", summary: "", items: [],
  real_missing_count: 0 } } };
applyVisualWarningsToLamp(data, []);
console.log(JSON.stringify(data.analysis.data_freshness));
""")
        self.assertEqual(result["summary"], "")
        self.assertEqual(result["items"], [])


class TestBuilderTiming(unittest.TestCase):
    def test_segment_timing_output(self):
        builder = (ROOT / "scripts/v9_pro_builder.py").read_text(encoding="utf-8")
        self.assertIn("[V9-TIMING]", builder)
        for seg in ("parse_report", "tech_fetch", "analyzer_bias",
                    "db_history", "build_final_json", "write_json",
                    "correlation_seed"):
            self.assertIn(seg, builder)


if __name__ == "__main__":
    unittest.main()

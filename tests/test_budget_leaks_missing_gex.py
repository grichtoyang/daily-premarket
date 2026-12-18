"""Stage-3 follow-up: budget leaks, missing口徑, GEX carryover."""
import os
import pathlib
import time
import unittest
from unittest.mock import patch

from src import budget
from src.fetch_data import (_stamp_real_missing, count_real_missing_cells,
                            merge_same_t0)

ROOT = pathlib.Path(__file__).resolve().parent.parent


class BudgetAccountingTests(unittest.TestCase):
    def tearDown(self):
        budget.reset()
        os.environ.pop(budget.JOB_START_ENV, None)

    def test_job_cap_math(self):
        # 180 job cap = checkout 10 + process 150 + render 10 + commit 10.
        self.assertEqual(
            budget.CHECKOUT_RESERVE_S + budget.TOTAL_BUDGET_S
            + budget.RENDER_RESERVE_S + budget.COMMIT_RESERVE_S,
            budget.JOB_CAP_S)
        self.assertEqual(budget.JOB_CAP_S, 180)

    def test_elapsed_overhead_subtracted(self):
        os.environ[budget.JOB_START_ENV] = str(time.time() - 40)
        budget.start()
        # 180 - checkout10 - elapsed40 - render10 - commit10 = 110.
        self.assertAlmostEqual(budget.remaining(), 110, delta=2)

    def test_require_degrades_instead_of_leaking(self):
        budget.start(30)
        budget._deadline = time.monotonic() + 2
        with self.assertRaises(budget.BudgetDegraded):
            budget.require(25, tier=2, label="news")
        self.assertIn("news", budget.degraded())

    def test_no_or3_leaks_in_src(self):
        for path in (ROOT / "src").rglob("*.py"):
            if path.name == "budget.py":
                continue
            text = path.read_text(encoding="utf-8")
            self.assertNotRegex(text, r"\.cap\([^)]*\)\s*or\s*3",
                                f"{path} has or-3 leak")


class MissingDefinitionTests(unittest.TestCase):
    TEXT = ("**資料來源：** `Yahoo` (失敗標 unavailable，不推估)\n"
            "| A | unavailable | unavailable |\n"
            "- 未取得欄位 (1)：options.pos_change\n")

    def test_cell_count_excludes_boilerplate(self):
        self.assertEqual(count_real_missing_cells(self.TEXT), 2)

    def test_stamp_and_builder_agree(self):
        stamped = _stamp_real_missing(self.TEXT)
        self.assertIn("- 真實缺失：2 格", stamped)
        # Restamping is idempotent and does not count its own line.
        self.assertEqual(_stamp_real_missing(stamped), stamped)
        from scripts.v9_pro_builder import parse_data_report
        report = (ROOT / "data_reports" / "DATA_REPORT_20261217.md")
        if report.exists():
            text = _stamp_real_missing(report.read_text(encoding="utf-8"))
            import tempfile
            with tempfile.TemporaryDirectory() as tmp:
                stamped_path = pathlib.Path(tmp) / "DATA_REPORT_20261217.md"
                stamped_path.write_text(text, encoding="utf-8")
                parsed = parse_data_report(str(stamped_path))
            self.assertEqual(parsed["source_flags"]["real_missing_count"],
                             count_real_missing_cells(text))


def _report(gex_value, gex_src):
    return f"""# DATA_REPORT_20261217

- T0 交易日期：`2026-12-17`

## 四、選擇權

### 14A．GEX 整體曝險與履約價分布

| 項目 | 數值 | 資料來源 |
|---|---|---|
| Net GEX（標的變動 1%） | {gex_value} | {gex_src} |
| Gross GEX（標的變動 1%） | {gex_value} | {gex_src} |
| 履約價資料筆數 | {gex_value} | 資料日期：2026-12-17 |

- GEX 明細 unavailable；不以 Wall／Flip proxy 代替。
- 未取得欄位 (0)：無
"""


class GexCarryoverTests(unittest.TestCase):
    def test_old_gex_never_carried_into_unavailable_run(self):
        old = _report("1,000 NT$", "TAIFEX Gamma model")
        new = _report("unavailable", "端點未提供")
        merged, filled = merge_same_t0(old, new)
        self.assertNotIn("1,000", merged)
        self.assertNotIn("沿用前版", merged)
        self.assertIn("| Net GEX（標的變動 1%） | unavailable |", merged)

    def test_new_gex_not_frozen_by_old(self):
        old = _report("1,000 NT$", "TAIFEX Gamma model")
        new = _report("2,000 NT$", "TAIFEX Gamma model")
        merged, _ = merge_same_t0(old, new)
        self.assertIn("2,000", merged)
        self.assertNotIn("1,000", merged)


if __name__ == "__main__":
    unittest.main()

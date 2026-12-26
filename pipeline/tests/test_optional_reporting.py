import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.optional_reporting import atomic_report_file, optional_report
from scripts import service_admin_pipeline_core as admin, support_worker_pipeline as support


class OptionalReportingTest(unittest.TestCase):
    def test_failed_report_keeps_prior_complete_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.csv"
            path.write_text("old complete report")
            def broken_export():
                with atomic_report_file(path, encoding="utf-8") as output:
                    output.write("partial report")
                    raise OSError("fixture failure")
            with contextlib.redirect_stdout(io.StringIO()) as log:
                self.assertFalse(optional_report("fixture", broken_export))
            self.assertIn("::warning", log.getvalue())
            self.assertEqual(path.read_text(), "old complete report")
            self.assertEqual(list(Path(tmp).iterdir()), [path])
            with atomic_report_file(path, encoding="utf-8") as output:
                output.write("new complete report")
            self.assertEqual(path.read_text(), "new complete report")

    def test_diagnostic_write_failures_do_not_prevent_inventory_or_review(self):
        for module in (admin, support):
            with self.subTest(selector=module.__name__), tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                outputs = {"Test Region": [{"job_id": "one", "source": "JobG8", "title": "Accounts Assistant"}]}
                with patch.multiple(
                    module,
                    OUTPUT_DIR=root / "output",
                    REPORTS_DAILY_DIR=root / "reports",
                    OUTPUT_FILES={"Test Region": "jobs.json"},
                    DECISION_REPORT_PATH=root / "reports" / "decision.csv",
                    MANUAL_DIR=root / "manual",
                    MANUAL_REVIEW_MD_PATH=root / "manual" / "review.md",
                    MANUAL_REVIEW_CSV_PATH=root / "manual" / "review.csv",
                ), patch.object(module, "anchor_sort_and_select", return_value=(outputs, {})), patch.object(
                    module, "atomic_report_file", side_effect=OSError("diagnostic path unavailable")
                ), patch.object(module, "write_manual_review_markdown") as review_md, patch.object(
                    module, "write_manual_review_csv"
                ) as review_csv, contextlib.redirect_stdout(io.StringIO()) as log:
                    module.write_outputs(outputs, [], 1)
                    self.assertTrue((root / "output" / "jobs.json").is_file())
                    review_md.assert_called_once()
                    review_csv.assert_called_once()
                    self.assertEqual(log.getvalue().count("::warning title=Optional report failed"), 3)
                    # A real mandatory review write failure must still be fatal.
                    review_md.side_effect = OSError("mandatory review unavailable")
                    with self.assertRaises(OSError):
                        module.write_outputs(outputs, [], 1)

if __name__ == "__main__":
    unittest.main()

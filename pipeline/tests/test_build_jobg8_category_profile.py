from __future__ import annotations

import csv
import json
from pathlib import Path
import tempfile
import unittest

import pandas as pd

from scripts.build_jobg8_category_profile import build_profile


class JobG8CategoryProfileTests(unittest.TestCase):
    def test_builds_same_feed_supplier_and_published_counts(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            input_path = root / "jobg8.xlsx"
            coverage_path = root / "coverage.csv"
            output_dir = root / "published"
            output_path = root / "profile.csv"
            output_dir.mkdir()

            pd.DataFrame(
                [
                    {"/Job/DisplayReference": "1", "/Job/Classification": "Administration"},
                    {"/Job/DisplayReference": "2", "/Job/Classification": "Administration"},
                    {"/Job/DisplayReference": "3", "/Job/Classification": "Sales"},
                ]
            ).to_excel(input_path, index=False)
            coverage_path.write_text(
                "feed_date,region,family,selected_count\n2026-09-02,London,service_admin,2\n",
                encoding="utf-8",
            )
            (output_dir / "jobs.json").write_text(
                json.dumps(
                    [
                        {"job_id": "1", "source": "JobG8"},
                        {"job_id": "3", "source": "JobG8"},
                        {"job_id": "external", "source": "NHS Jobs"},
                    ]
                ),
                encoding="utf-8",
            )

            build_profile(input_path, output_path, coverage_path, [output_dir])
            with output_path.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))

        self.assertEqual({row["feed_date"] for row in rows}, {"2026-09-02"})
        self.assertEqual({row["total_jobs"] for row in rows}, {"3"})
        self.assertEqual({row["published_jobg8_jobs"] for row in rows}, {"2"})
        by_category = {row["jobg8_category"]: row for row in rows}
        self.assertEqual(by_category["Administration"]["count"], "2")
        self.assertEqual(by_category["Administration"]["published_count"], "1")
        self.assertEqual(by_category["Sales"]["published_count"], "1")

    def test_category_profile_refresh_is_independent_of_publication(self) -> None:
        repo_root = Path(__file__).resolve().parents[2]
        workflows = repo_root / ".github/workflows"
        apply = (workflows / "apply-jobg8-review-decisions.yml").read_text(encoding="utf-8")
        self.assertNotIn("build_jobg8_category_profile", apply)
        self.assertNotIn("jobg8-feed-category-profile.csv", apply)

        overview = (workflows / "build-daily-region-overview.yml").read_text(encoding="utf-8")
        refresh = overview.index("Refresh final reviewed JobG8 category profile after deployment")
        self.assertLess(overview.index("Check out the exact deployed source commit"), refresh)
        step = overview[refresh:overview.index("Set up Node for the public inventory generator", refresh)]
        self.assertIn("continue-on-error: true", step)
        self.assertIn("jobg8_parallel_reports.py restore", step)
        self.assertIn("--output \"$RUNNER_TEMP/final-category-profile.csv\"", step)
        self.assertIn("pipeline/reports-daily/jobg8-feed-category-profile.csv", step)

    def test_overview_rebuild_uses_verified_production_deployment(self) -> None:
        repo_root = Path(__file__).resolve().parents[2]
        workflow = (
            repo_root / ".github/workflows/build-daily-region-overview.yml"
        ).read_text(encoding="utf-8")

        # The overview is now manually dispatched with a successful deployment
        # run ID; it no longer listens directly for a workflow_run event.
        self.assertIn("deployment_run_id:", workflow)
        self.assertIn(
            "description: Successful Deploy Ontap production after publish run ID",
            workflow,
        )
        self.assertIn(
            'run.get("name") != "Deploy Ontap production after publish"',
            workflow,
        )
        self.assertIn(
            'run.get("headBranch") != "main" or run.get("conclusion") != "success"',
            workflow,
        )
        self.assertIn("name: Download verified production SHA", workflow)
        self.assertIn("name: Check out the exact deployed source commit", workflow)


if __name__ == "__main__":
    unittest.main()

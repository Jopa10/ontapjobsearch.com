from __future__ import annotations

import csv
import json
import tempfile
import unittest
from pathlib import Path

from pipeline.scripts.live_job_source_counter import (
    build_reports,
    canonical_source,
    collect_live_inventory,
    collect_published_inventory,
    collect_live_jobs,
)


def _job(
    job_id: str,
    *,
    source: str = "JobG8",
    title: str = "Administrator",
    location: str = "Leeds",
    region: str = "West Yorkshire",
    category: str = "Admin/Service",
    apply_url: str | None = None,
    closing_date: str | None = None,
    closing_datetime: str | None = None,
) -> dict[str, str]:
    row = {
        "job_id": job_id,
        "title": title,
        "location": location,
        "region": region,
        "category": category,
        "apply_url": apply_url or f"https://example.com/jobs/{job_id}",
        "source": source,
    }
    if closing_date is not None:
        row["closing_date"] = closing_date
    if closing_datetime is not None:
        row["closing_datetime"] = closing_datetime
    return row


class LiveJobSourceCounterTests(unittest.TestCase):
    def test_source_aliases_are_normalised_without_guessing_unknown_values(self) -> None:
        self.assertEqual(canonical_source("jobg8"), "JobG8")
        self.assertEqual(canonical_source("North East Jobs"), "NEJobs")
        self.assertEqual(canonical_source("VONNE Jobs"), "VONNE")
        self.assertEqual(canonical_source("Future Provider"), "Future Provider")
        self.assertEqual(canonical_source(""), "Unknown")

    def test_counts_only_job_arrays_and_deduplicates_published_rows(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            app = root / "app"
            reports = root / "pipeline" / "reports-daily"
            (app / "north-east").mkdir(parents=True)
            (app / "west-yorkshire").mkdir(parents=True)

            (app / "north-east" / "admin.json").write_text(
                json.dumps(
                    [
                        _job("jobg8-1"),
                        _job(
                            "nejobs-1",
                            source="North East Jobs",
                            location="Durham",
                            region="North East",
                        ),
                        _job(
                            "vonne-1",
                            source="VONNE",
                            location="Newcastle",
                            region="North East",
                        ),
                    ]
                ),
                encoding="utf-8",
            )
            (app / "west-yorkshire" / "admin.json").write_text(
                json.dumps(
                    [
                        _job("jobg8-1"),
                        _job(
                            "duplicate-url-new-id",
                            apply_url="https://example.com/jobs/jobg8-1?utm_source=copy",
                        ),
                        _job("jobg8-2", location="Bradford"),
                    ]
                ),
                encoding="utf-8",
            )
            (app / "not-jobs.json").write_text(
                json.dumps([{"name": "not a vacancy"}]),
                encoding="utf-8",
            )

            result = build_reports(app, reports, "2026-08-01")

            self.assertEqual(result.total_live_jobs, 4)
            self.assertEqual(result.jobg8_jobs, 2)
            self.assertEqual(result.external_jobs, 2)
            self.assertEqual(result.source_counts["NEJobs"], 1)
            self.assertEqual(result.source_counts["VONNE"], 1)
            self.assertEqual(result.job_json_files, 2)
            self.assertEqual(result.duplicate_rows_ignored, 2)
            inventory = collect_live_inventory(app)
            self.assertEqual(len(inventory.placements), 6)
            self.assertEqual(inventory.jobs_with_repeated_rows, 1)
            self.assertEqual(
                [placement.canonical_job_id for placement in inventory.placements].count("jobg8-1"),
                3,
            )
            self.assertTrue(result.daily_report_path.exists())
            self.assertTrue(result.history_path.exists())

    def test_expired_rows_are_not_counted_as_live(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            app = root / "app"
            reports = root / "pipeline" / "reports-daily"
            app.mkdir(parents=True)
            (app / "jobs.json").write_text(
                json.dumps(
                    [
                        _job("jobg8-1"),
                        _job("vonne-expired", source="VONNE", closing_date="2026-08-11"),
                        _job("vonne-live", source="VONNE", closing_date="2026-08-16"),
                        _job("nejobs-bad-date", source="NEJobs", closing_date="not-a-date"),
                    ]
                ),
                encoding="utf-8",
            )

            result = build_reports(app, reports, "2026-08-12")

            self.assertEqual(result.total_live_jobs, 3)
            self.assertEqual(result.jobg8_jobs, 1)
            self.assertEqual(result.external_jobs, 2)
            self.assertEqual(result.source_counts["VONNE"], 1)
            self.assertEqual(result.source_counts["NEJobs"], 1)

    def test_history_has_one_row_per_day_and_replaces_same_day(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            app = root / "app"
            reports = root / "pipeline" / "reports-daily"
            app.mkdir(parents=True)
            live_file = app / "jobs.json"

            live_file.write_text(
                json.dumps([_job("jobg8-1"), _job("nejobs-1", source="NEJobs")]),
                encoding="utf-8",
            )
            build_reports(app, reports, "2026-08-01")

            live_file.write_text(
                json.dumps(
                    [
                        _job("jobg8-1"),
                        _job("jobg8-2"),
                        _job("nejobs-1", source="NEJobs"),
                    ]
                ),
                encoding="utf-8",
            )
            build_reports(app, reports, "2026-08-01")
            build_reports(app, reports, "2026-08-02")

            with (reports / "live-job-source-history.csv").open(
                encoding="utf-8", newline=""
            ) as handle:
                rows = list(csv.DictReader(handle))

            self.assertEqual(
                [row["report_date"] for row in rows],
                ["2026-08-01", "2026-08-02"],
            )
            self.assertEqual(rows[0]["total_live_jobs"], "3")
            self.assertEqual(rows[0]["jobg8_jobs"], "2")
            self.assertEqual(rows[0]["external_jobs"], "1")
            self.assertEqual(rows[0]["nejobs_jobs"], "1")

    def test_canonical_report_excludes_city_only_and_alias_records(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            app = root / "app"
            reports = root / "reports"
            generated = root / "generated"
            app.mkdir()
            generated.mkdir()
            city = app / "_city-pages" / "leeds"
            city.mkdir(parents=True)
            current = [_job("canonical"), _job("alias"), _job("partner", source="NHS Jobs")]
            (app / "jobs.json").write_text(json.dumps(current), encoding="utf-8")
            (city / "jobs.json").write_text(json.dumps([_job("stale")]), encoding="utf-8")
            (generated / "published-jobs.json").write_text(
                json.dumps([current[0], current[2]]), encoding="utf-8",
            )
            (generated / "published-job-canonical-ids.json").write_text(
                json.dumps({"alias": "canonical"}), encoding="utf-8",
            )
            inventory = collect_published_inventory(app)
            self.assertEqual({job.job_id for job in inventory.jobs}, {"canonical", "partner"})
            self.assertEqual(len(inventory.placements), 3)
            result = build_reports(app, reports, "2026-12-16", canonical=True)
            self.assertEqual(result.total_live_jobs, 2)
            self.assertEqual(result.jobg8_jobs, 1)
            self.assertEqual(result.source_counts["NHS Jobs"], 1)
            self.assertEqual(result.duplicate_rows_ignored, 1)

    def test_canonical_report_refuses_missing_source_placement(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "app").mkdir()
            (root / "generated").mkdir()
            (root / "generated/published-jobs.json").write_text(json.dumps([_job("missing")]))
            (root / "generated/published-job-canonical-ids.json").write_text("{}")
            with self.assertRaisesRegex(RuntimeError, "lack source placements"):
                collect_published_inventory(root / "app")

    def test_reports_follow_city_refresh_and_use_one_canonical_inventory(self) -> None:
        workflows = Path(__file__).resolve().parents[1] / ".github/workflows"
        publisher = (workflows / "publish-verified-pages.yml").read_text()
        reporter = (workflows / "verified-publication-analytical-reports.yml").read_text()
        ordered = [
            "name: Derive and publish city pages",
            "name: Enforce permanent active city pages",
            "name: Enforce JobG8 Accountant exclusion after city-page build",
            "name: Generate the same canonical website inventory",
            "name: Commit complete verified publication package",
        ]
        positions = [publisher.index(label) for label in ordered]
        self.assertEqual(positions, sorted(positions))
        self.assertNotIn("Build private live-job source report", publisher)
        self.assertNotIn("Build daily newly-published job ledger", publisher)
        ordered_reports = [
            "Resolve verified deployed inventory",
            "Generate canonical inventory from the exact deployed package",
            "Build private live-job source report",
            "Build daily newly-published job ledger",
            "Save complete source counts and ledger",
        ]
        positions = [reporter.index(label) for label in ordered_reports]
        self.assertEqual(positions, sorted(positions))
        self.assertEqual(reporter.count("--canonical | tee"), 2)
        self.assertNotIn("git add -A -- generated", publisher + reporter)
        self.assertIn("verified-production-sha", reporter)
        self.assertIn("git checkout --detach", reporter)

    def test_conflicting_sources_for_same_job_id_stop_the_report(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            app = Path(temp) / "app"
            app.mkdir()
            (app / "one.json").write_text(
                json.dumps([_job("same-id", source="JobG8")]),
                encoding="utf-8",
            )
            (app / "two.json").write_text(
                json.dumps([_job("same-id", source="NEJobs")]),
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "Conflicting sources"):
                collect_live_jobs(app)


if __name__ == "__main__":
    unittest.main()

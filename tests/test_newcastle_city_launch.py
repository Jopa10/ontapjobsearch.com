import csv
import json
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def review_rows() -> list[dict[str, str]]:
    review_path = (
        REPO_ROOT
        / "pipeline/reviews/city-pages/newcastle-service-administrator-review.csv"
    )
    with review_path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def published_job_id(review_job_id: str) -> str:
    return review_job_id.removeprefix("jobg8-")


class NewcastleCityLaunchTests(unittest.TestCase):
    def test_register_marks_newcastle_as_explicitly_active(self) -> None:
        register = json.loads(
            (REPO_ROOT / "pipeline/city_pages/city-page-register.json").read_text(
                encoding="utf-8"
            )
        )
        matches = [
            city
            for city in register
            if city.get("city_key") == "newcastle-service-administrator"
        ]
        self.assertEqual(len(matches), 1)
        city = matches[0]
        self.assertEqual(city["mode"], "publish")
        self.assertEqual(city["minimum_live_jobs"], 6)
        self.assertEqual(city["launch_minimum_live_jobs"], 6)
        self.assertEqual(city["lifecycle_state"], "active")
        self.assertEqual(city["retention_policy"], "permanent")
        self.assertEqual(city["route"], "/newcastle/service-administrator-jobs")
        self.assertEqual(
            city["output_json"],
            "app/_city-pages/newcastle/service-administrator-jobs.json",
        )

    def test_live_output_matches_current_review_choices(self) -> None:
        city_jobs = json.loads(
            (
                REPO_ROOT
                / "app/_city-pages/newcastle/service-administrator-jobs.json"
            ).read_text(encoding="utf-8")
        )
        city_ids = {job["job_id"] for job in city_jobs}
        included_ids = {
            published_job_id(row["job_id"])
            for row in review_rows()
            if row["effective_decision"] == "include"
        }

        self.assertGreaterEqual(len(city_jobs), 6)
        parent_jobs = json.loads(
            (
                REPO_ROOT / "app/north-east/service-administrator-jobs.json"
            ).read_text(encoding="utf-8")
        )
        parent_ids = {job["job_id"] for job in parent_jobs}

        # Reviewed Service Admin selections remain exact. The city page may also
        # contain separately governed office-family supplements.
        self.assertEqual(city_ids & parent_ids, included_ids & parent_ids)
        self.assertTrue(included_ids.issubset(city_ids))
        self.assertGreater(len(city_ids - parent_ids), 0)
        self.assertTrue(all(job.get("apply_url") for job in city_jobs))

    def test_unresolved_review_rows_are_not_published(self) -> None:
        rows = review_rows()
        counts = {decision: 0 for decision in ("include", "review", "exclude")}
        for row in rows:
            counts[row["effective_decision"]] += 1

        city_jobs = json.loads(
            (
                REPO_ROOT
                / "app/_city-pages/newcastle/service-administrator-jobs.json"
            ).read_text(encoding="utf-8")
        )
        city_ids = {job["job_id"] for job in city_jobs}
        unresolved_ids = {
            published_job_id(row["job_id"])
            for row in rows
            if row["effective_decision"] == "review"
        }

        self.assertLessEqual(counts["include"], len(city_jobs))
        self.assertGreater(counts["exclude"], 0)
        self.assertTrue(unresolved_ids.isdisjoint(city_ids))

    def test_route_and_sitemap_use_persistent_active_city_data_gate(self) -> None:
        route_source = (
            REPO_ROOT / "app/newcastle/service-administrator-jobs/page.tsx"
        ).read_text(encoding="utf-8")
        self.assertIn("isCityPageActive", route_source)
        self.assertIn("notFound()", route_source)
        self.assertIn("newcastleServiceAdministratorPage", route_source)

        city_data_source = (REPO_ROOT / "lib/city-page-data.ts").read_text(
            encoding="utf-8"
        )
        self.assertIn("launchMinimumJobs: 6", city_data_source)
        self.assertIn("minimumJobs: 0", city_data_source)
        self.assertIn("active: true", city_data_source)
        self.assertIn("cityPageDefinitions", city_data_source)

        sitemap_source = (REPO_ROOT / "lib/sitemap-inventory.ts").read_text(encoding="utf-8")
        self.assertIn("cityPageDefinitions", sitemap_source)
        self.assertIn("isCityPageActive", sitemap_source)
        self.assertIn("definition.route", sitemap_source)

    def test_derived_city_json_is_not_added_to_job_detail_catalogue(self) -> None:
        source = (REPO_ROOT / "lib/published-jobs-source.ts").read_text(encoding="utf-8")
        self.assertIn('DERIVED_CITY_DATA_DIRECTORY = "_city-pages"', source)
        self.assertIn("entry.name === DERIVED_CITY_DATA_DIRECTORY", source)


if __name__ == "__main__":
    unittest.main()

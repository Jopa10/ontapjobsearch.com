import sys
import tempfile
import unittest
from pathlib import Path

PIPELINE_DIR = Path(__file__).resolve().parents[1] / "pipeline"
SCRIPTS_DIR = PIPELINE_DIR / "scripts"
if str(PIPELINE_DIR) not in sys.path:
    sys.path.insert(0, str(PIPELINE_DIR))
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from slice_catalog import dynamic_data_path, dynamic_route, output_filename
from slice_registry import candidate_slices, load_slice_register, live_slices


class SliceRegistryTests(unittest.TestCase):
    def test_live_gwent_uses_the_same_detail_rollups_as_the_overview(self):
        from scripts import service_admin_pipeline_live_config as admin_config

        for lookup_cluster in ("Wales South -gwent", "Monmouthshire"):
            self.assertEqual(
                admin_config.core._clean_cluster(lookup_cluster),
                "Wales South - Gwent",
            )

    def test_24_september_owner_approved_region_slices_are_live_and_routable(self):
        approved = {
            ("Greater Manchester - North", "finance_accounts"): "/job-search/greater-manchester-north/finance-accounts-jobs",
            ("Scotland Central - Fife", "admin_service"): "/job-search/fife/service-administrator-jobs",
            ("Bristol & Bath", "legal_assistant_paralegal"): "/job-search/bristol-bath/paralegal-jobs",
            ("Staffordshire", "marketing"): "/job-search/staffordshire/marketing-jobs",
        }
        live = live_slices()
        self.assertTrue(set(approved).issubset(live))
        for (region, category), route in approved.items():
            self.assertEqual(dynamic_route(region, category), route)

    def test_14_december_owner_approved_expansion(self):
        import json

        approved = {
            ("Northern Ireland - West", "admin_service"): "/job-search/northern-ireland-west/service-administrator-jobs",
            ("Lincolnshire", "customer_sales"): "/job-search/lincolnshire/customer-sales-jobs",
            ("Yorkshire - South", "customer_sales"): "/job-search/south-yorkshire/customer-sales-jobs",
            ("Northamptonshire", "hr_recruitment"): "/job-search/northamptonshire/hr-recruitment-jobs",
            ("Scotland West - Glasgow", "hr_recruitment"): "/job-search/glasgow/hr-recruitment-jobs",
        }
        self.assertTrue(set(approved).issubset(live_slices()))
        for pair, route in approved.items():
            self.assertEqual(dynamic_route(*pair), route)
        expected = {
            "Mansfield": "Nottinghamshire",
            "Aberdeen": "North Scotland",
            "Camberley": "Surrey",
            "Rochdale": "Greater Manchester - North",
            "Oldbury": "West Midlands - Black Country",
            "Penwortham": "Lancashire - Central",
            "Telford": "Shropshire",
        }
        rows = json.loads((PIPELINE_DIR / "city_pages" / "broad-city-page-register.json").read_text(encoding="utf-8"))
        self.assertEqual(len({row["route"] for row in rows}), len(rows))
        by_name = {row["display_name"]: row for row in rows}
        for name, region in expected.items():
            self.assertEqual(by_name[name]["region"], region)
            self.assertEqual(by_name[name]["route"], f"/{name.lower()}/jobs")
            self.assertEqual(by_name[name]["lifecycle_state"], "active")

    def test_register_has_unique_valid_region_category_rows(self):
        records = load_slice_register()
        pairs = {(row.region, row.category) for row in records}
        self.assertEqual(len(pairs), len(records))
        self.assertGreater(len(records), 60)
        self.assertEqual(
            sum(row.status in {"LIVE", "CANDIDATE", "RETIRED"} for row in records),
            len(records),
        )

    def test_live_rows_include_new_white_collar_admin_support_and_sales_slices(self):
        live = live_slices()
        expected = {
            ("London", "customer_service_contact_centre"),
            ("London", "hr_recruitment"),
            ("London", "support_worker"),
            ("Hampshire", "customer_service_contact_centre"),
            ("Greater Manchester - Manchester & Salford", "admin_service"),
            ("Bristol & Bath", "admin_service"),
            ("Devon", "finance_accounts"),
            ("Surrey", "support_worker"),
            ("London", "customer_sales"),
            ("Yorkshire - West", "customer_sales"),
            ("Greater Manchester - Manchester & Salford", "customer_sales"),
        }
        self.assertTrue(expected.issubset(live))
        self.assertIn(("Yorkshire - North", "admin_service"), live)

    def test_immediate_live_service_admin_set_from_22_august_owner_rule(self):
        live = live_slices()
        approved = {
            "Leicestershire",
            "Cheshire - Warrington & Halton",
            "Cornwall",
            "Suffolk",
            "Derbyshire",
            "Cheshire - East",
            "Lincolnshire",
            "Merseyside - Liverpool",
            "Shropshire",
            "Greater Manchester - Wigan & Bolton",
            "West Midlands - Black Country",
        }
        self.assertTrue({(region, "admin_service") for region in approved}.issubset(live))
        for region in approved:
            self.assertTrue(output_filename(region, "admin_service").endswith("-admin-service.json"))
            self.assertTrue(dynamic_route(region, "admin_service").endswith("/service-administrator-jobs"))

    def test_five_owner_approved_service_admin_markets_from_26_august_are_live(self):
        approved = {
            "Cheshire - West": "cheshire-west",
            "Northern Ireland - East": "northern-ireland-east",
            "Scotland Central - Edinburgh & Lothians": "edinburgh-lothians",
            "Scotland West - Glasgow": "glasgow",
            "Worcestershire": "worcestershire",
        }
        live = live_slices()
        self.assertTrue(
            {(region, "admin_service") for region in approved}.issubset(live)
        )
        self.assertNotIn(
            ("Northern Ireland - East", "admin_service"), candidate_slices()
        )
        for region, slug in approved.items():
            self.assertEqual(
                output_filename(region, "admin_service"),
                f"{slug}-admin-service.json",
            )
            self.assertEqual(
                dynamic_route(region, "admin_service"),
                f"/job-search/{slug}/service-administrator-jobs",
            )

    def test_customer_sales_live_set_matches_owner_approved_regions(self):
        sales_regions = {
            region for region, category in live_slices() if category == "customer_sales"
        }
        self.assertEqual(
            sales_regions,
            {
                "Lincolnshire",
                "Yorkshire - South",
                "Shropshire",
                "Staffordshire",
                "Cheshire - East",
                "Gloucestershire",
                "Leicestershire",
                "Norfolk",
                "London",
                "Yorkshire - West",
                "Greater Manchester - Manchester & Salford",
                "North East",
                "Berkshire",
                "Bristol & Bath",
                "Devon",
                "Hertfordshire",
                "Hampshire",
                "Kent",
                "North Scotland",
                "Scotland West - Glasgow",
                "Surrey",
                "Sussex",
                "Essex",
                "Derbyshire",
                "Dorset",
                "Cambridgeshire",                "Dorset",
                "Cambridgeshire",
                "Nottinghamshire",
                "West Midlands - Coventry & Warwickshire",
                "Worcestershire",
                "Northamptonshire",
                "Oxfordshire",
                "Bedfordshire",
                "Somerset",
                "Suffolk",
            },
        )

    def test_customer_service_live_slices_publish_from_one_current_job(self):
        from scripts import registered_category_pipeline as customer_service

        customer_service_regions = {
            region
            for region, category in live_slices()
            if category == "customer_service_contact_centre"
        }
        self.assertEqual(
            customer_service_regions,
            {
                "Dorset",
                "Buckinghamshire",
                "Hampshire",
                "London",
                "North East",
                "Staffordshire",
                "Surrey",
                "Hertfordshire",
                "Kent",
                "Greater Manchester - Manchester & Salford",
                "Sussex",
                "Yorkshire - West",
                "West Midlands - Coventry & Warwickshire",
            },
        )
        self.assertEqual(customer_service.LIVE_PUBLISH_FLOOR, 1)
        for region in customer_service_regions:
            self.assertTrue(
                output_filename(region, "customer_service_contact_centre").endswith(
                    "-customer-service.json"
                )
            )
            self.assertTrue(
                dynamic_data_path(region, "customer_service_contact_centre")
                .as_posix()
                .endswith("/customer-service-jobs.json")
            )

    def test_marketing_live_set_matches_owner_approved_regions(self):
        marketing_regions = {
            region for region, category in live_slices() if category == "marketing"
        }
        self.assertEqual(
            marketing_regions,
            {
                "Derbyshire",
                "Suffolk",
                "Yorkshire - South",
                "Dorset",
                "Leicestershire",
                "London",                "Yorkshire - South",
                "London",
                "Surrey",
                "Berkshire",
                "Bristol & Bath",
                "Buckinghamshire",
                "Cambridgeshire",
                "Cheshire - West",
                "Essex",
                "Gloucestershire",
                "Greater Manchester - Manchester & Salford",
                "Greater Manchester - South",
                "Hertfordshire",
                "Kent",
                "West Midlands - Birmingham & Solihull",
                "Merseyside - Liverpool",
                "North East",
                "Northern Ireland - East",
                "Oxfordshire",
                "Norfolk",
                "Staffordshire",
                "Shropshire",
                "Hampshire",
                "Yorkshire - North",
                "Yorkshire - West",
                "Nottinghamshire",
                "Cheshire - Warrington & Halton",
                "Sussex",
                "West Midlands - Coventry & Warwickshire",
                "Northamptonshire",
                "Scotland West - Glasgow",
            },
        )
        self.assertIn(("Kent", "marketing"), live_slices())

    def test_27_august_support_worker_approvals_are_live(self):
        approved = {"Kent", "Oxfordshire"}
        self.assertTrue(
            {(region, "support_worker") for region in approved}.issubset(live_slices())
        )
        self.assertEqual(
            dynamic_route("Kent", "support_worker"),
            "/job-search/kent/support-worker",
        )
        self.assertEqual(
            dynamic_route("Oxfordshire", "support_worker"),
            "/job-search/oxfordshire/support-worker",
        )

    def test_finance_accounts_live_set_matches_owner_approved_regions(self):
        finance_regions = {
            region for region, category in live_slices() if category == "finance_accounts"
        }
        self.assertEqual(
            finance_regions,
            {
                "West Midlands - Black Country",
                "Yorkshire - North",
                "Gloucestershire",
                "North East",
                "Bristol & Bath",
                "Cheshire - Warrington & Halton",
                "Northern Ireland - East",
                "London",
                "Shropshire",
                "Yorkshire - West",
                "Devon",
                "Berkshire",
                "Buckinghamshire",
                "Cambridgeshire",
                "Cheshire - East",
                "Cheshire - West",
                "Dorset",
                "Bedfordshire",
                "Essex",                "Dorset",
                "Essex",
                "Hampshire",
                "Hertfordshire",
                "Kent",
                "Lancashire - East",
                "Leicestershire",
                "Greater Manchester - Manchester & Salford",
                "Greater Manchester - North",
                "Greater Manchester - South",
                "Greater Manchester - Wigan & Bolton",
                "Norfolk",
                "Northamptonshire",
                "Lancashire - Central",
                "Merseyside - Wirral",
                "Scotland Central - Edinburgh & Lothians",
                "Scotland West - Glasgow",
                "Nottinghamshire",
                "Oxfordshire",
                "Suffolk",
                "Surrey",
                "Sussex",
                "Wales South - Cardiff & Vale",
                "West Midlands - Birmingham & Solihull",
                "West Midlands - Coventry & Warwickshire",
                "Wiltshire",
                "Yorkshire - South",
                "Somerset",
                "Yorkshire - East",
                "Staffordshire",
                "Lincolnshire",
                "Worcestershire",
                "Merseyside - Liverpool",
                "Cornwall",
                "Derbyshire",
                "Herefordshire",
            },
        )
        self.assertNotIn(("London", "finance_accounts"), candidate_slices())

    def test_hr_recruitment_live_set_matches_owner_approved_regions(self):
        hr_regions = {
            region for region, category in live_slices() if category == "hr_recruitment"
        }
        self.assertEqual(
            hr_regions,
            {
                "Northamptonshire",
                "Scotland West - Glasgow",
                "Oxfordshire",
                "Leicestershire",
                "Suffolk",
                "London",
                "Yorkshire - West",
                "Berkshire",
                "Greater Manchester - Manchester & Salford",
                "Nottinghamshire",
                "Sussex",
                "West Midlands - Birmingham & Solihull",
                "West Midlands - Coventry & Warwickshire",
                "Northern Ireland - East",
                "Gloucestershire",
                "Hampshire",
                "Buckinghamshire",
                "West Midlands - Black Country",
                "Essex",                "Hampshire",
                "Essex",
                "North East",
                "Staffordshire",
                "Surrey",
            },
        )
        reserves = {"Bristol & Bath"}
        self.assertTrue(
            {(region, "hr_recruitment") for region in reserves}.issubset(candidate_slices())
        )
        self.assertTrue(
            {(region, "hr_recruitment") for region in reserves}.isdisjoint(live_slices())
        )

    def test_close_and_deferred_slices_are_candidates_not_live(self):
        candidates = candidate_slices()
        expected = {
            ("Somerset", "support_worker"),
        }
        self.assertTrue(expected.issubset(candidates))
        self.assertTrue(expected.isdisjoint(live_slices()))
        self.assertNotIn(("London", "support_worker"), candidates)
        self.assertNotIn(("Surrey", "support_worker"), candidates)
        self.assertIn(("Buckinghamshire", "admin_service"), live_slices())

    def test_london_support_worker_live_config(self):
        from scripts import support_worker_pipeline_live_config as support_config

        self.assertIn("London", support_config.core.OUTPUT_FILES)
        self.assertEqual(
            support_config.core.OUTPUT_FILES["London"],
            "london-support-worker.json",
        )
        self.assertEqual(
            support_config.core.PUBLISH_THRESHOLDS["London"], 6
        )
        self.assertEqual(support_config.core.REGION_MAP["london"], "London")

    def test_catalog_generates_stable_paths(self):
        self.assertEqual(
            output_filename("Greater Manchester - Manchester & Salford", "admin_service"),
            "manchester-salford-admin-service.json",
        )
        self.assertEqual(
            output_filename("London", "finance_accounts"),
            "london-finance-accounts.json",
        )
        self.assertEqual(
            dynamic_route("London", "finance_accounts"),
            "/job-search/london/finance-accounts-jobs",
        )
        self.assertEqual(
            dynamic_data_path("London", "finance_accounts"),
            Path("app/_city-pages/configured-slices/london/finance-accounts-jobs.json"),
        )
        self.assertEqual(
            output_filename("London", "support_worker"),
            "london-support-worker.json",
        )
        self.assertEqual(
            dynamic_route("London", "support_worker"),
            "/job-search/london/support-worker",
        )
        self.assertEqual(
            dynamic_data_path("London", "support_worker"),
            Path("app/_city-pages/configured-slices/london/support-worker.json"),
        )
        self.assertEqual(
            output_filename("Yorkshire - West", "customer_sales"),
            "west-yorkshire-customer-sales.json",
        )
        self.assertEqual(
            dynamic_route("Greater Manchester - Manchester & Salford", "customer_sales"),
            "/job-search/manchester-salford/customer-sales-jobs",
        )
        self.assertEqual(
            dynamic_data_path("London", "customer_sales"),
            Path("app/_city-pages/configured-slices/london/customer-sales-jobs.json"),
        )
        self.assertEqual(
            output_filename("London", "marketing"),
            "london-marketing.json",
        )
        self.assertEqual(
            dynamic_route("West Midlands - Birmingham & Solihull", "marketing"),
            "/job-search/birmingham-solihull/marketing-jobs",
        )
        self.assertEqual(
            dynamic_data_path("Surrey", "marketing"),
            Path("app/_city-pages/configured-slices/surrey/marketing-jobs.json"),
        )
        self.assertEqual(
            dynamic_route("Merseyside - Liverpool", "admin_service"),
            "/job-search/merseyside-liverpool/service-administrator-jobs",
        )
        self.assertEqual(
            dynamic_route("West Midlands - Black Country", "admin_service"),
            "/job-search/black-country/service-administrator-jobs",
        )

    def test_invalid_status_stops(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "register.csv"
            path.write_text(
                "region,category,status\nNorth East,admin_service,MAYBE\n",
                encoding="utf-8",
            )
            with self.assertRaises(SystemExit):
                load_slice_register(path)

    def test_unknown_region_stops(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "register.csv"
            path.write_text(
                "region,category,status\nAtlantis,admin_service,LIVE\n",
                encoding="utf-8",
            )
            with self.assertRaises(SystemExit):
                load_slice_register(path)


if __name__ == "__main__":
    unittest.main()

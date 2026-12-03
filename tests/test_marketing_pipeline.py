import sys
import unittest
from pathlib import Path

PIPELINE_DIR = Path(__file__).resolve().parents[1] / "pipeline"
if str(PIPELINE_DIR) not in sys.path:
    sys.path.insert(0, str(PIPELINE_DIR))

from scripts.marketing_pipeline import _based_in_conflict, classify


class MarketingPipelineTests(unittest.TestCase):
    def test_practical_marketing_title_is_in(self):
        keep, reason = classify(
            "Marketing Executive",
            "Plan and deliver digital marketing campaigns, email marketing and website content.",
            "annum",
            "30000",
            "35000",
        )
        self.assertTrue(keep, reason)

    def test_contextual_paid_media_title_needs_delivery_evidence(self):
        keep, reason = classify(
            "Paid Media Specialist",
            "Manage Google Ads, Meta Ads and paid social campaigns for agency clients.",
            "annum",
            "30000",
            "35000",
        )
        self.assertTrue(keep, reason)
        keep, reason = classify(
            "Paid Media Specialist",
            "Provide general commercial support and maintain spreadsheets.",
            "annum",
            "30000",
            "35000",
        )
        self.assertFalse(keep)
        self.assertIn("lacks substantive", reason)

    def test_mixed_title_requires_marketing_delivery(self):
        keep, reason = classify(
            "Sales and Marketing Coordinator",
            "Coordinate marketing campaigns, create social media content and report campaign performance.",
            "annum",
            "28000",
            "32000",
        )
        self.assertTrue(keep, reason)
        keep, reason = classify(
            "Sales and Marketing Coordinator",
            "Support the sales team, manage orders and update the CRM.",
            "annum",
            "28000",
            "32000",
        )
        self.assertFalse(keep)

    def test_description_only_day_rate_over_ceiling_is_out(self):
        keep, reason = classify(
            "Communications Officer",
            "Internal communications contract paying £250 per day.",
            "",
            "",
            "",
        )
        self.assertFalse(keep)
        self.assertIn("salary", reason)

    def test_training_course_advert_is_out(self):
        keep, reason = classify(
            "Social Media Manager Trainee",
            "Start our social media training course; course fees apply before placement.",
            "",
            "",
            "",
        )
        self.assertFalse(keep)
        self.assertIn("training-course", reason)

    def test_owner_followup_occupational_exclusions_override_marketing_context(self):
        titles = (
            "Digital Skills / ICT Teacher",
            "Digital Helpdesk",
            "Ecommerce Warehouse Operative",
            "E-Commerce Warehouse Team Leader",
            "C# .NET Developer C# MVC Ecommerce",
            ".NET Developer - Ecommerce",
            "Python Developer - Digital Marketing",
            "JavaScript Developer - Ecommerce",
            "C++ Developer - Digital",
            "Senior Manager - CRM & Relationship Intelligence",
            "Head of External Affairs",
            "Interim Head of Tenant & Community Engagement",
        )
        for title in titles:
            with self.subTest(title=title):
                self.assertEqual(
                    (False, "specialist/senior title boundary"),
                    classify(title, "Deliver digital marketing campaigns and ecommerce content.", "", "", ""),
                )

    def test_owner_followup_keeps_legitimate_adjacent_marketing(self):
        for title in (
            "Ecommerce Executive",
            "Digital Marketing Executive",
            "CRM Campaign Manager",
            "Marketing Manager",
            "Trainee Digital Marketing Manager No experience needed (Ref: 6901)",
            "Marketing Executive - Python experience desirable",
        ):
            with self.subTest(title=title):
                keep, reason = classify(
                    title, "Deliver digital marketing campaigns and ecommerce content.",
                    "Annual", 28000, 32000,
                )
                self.assertTrue(keep, reason)

    def test_owner_followup_daily_salary_examples(self):
        for title, low, high in (
            ("C# .NET Developer C# MVC Ecommerce", 500, 630),
            ("Interim Head of Tenant & Community Engagement", 400, 500),
        ):
            with self.subTest(title=title):
                self.assertEqual(
                    (False, "salary maximum over £50k"),
                    classify(title, "Digital marketing campaigns.", "Daily", low, high),
                )

    def test_clear_based_in_market_conflict_is_withheld(self):
        lookup = [("derbyshire", "Derbyshire"), ("manchester", "Greater Manchester - Manchester & Salford")]
        reason = _based_in_conflict(
            "Manchester hybrid. Join a growing digital agency based in Derbyshire.",
            "Greater Manchester - Manchester & Salford",
            lookup,
        )
        self.assertIsNotNone(reason)
        self.assertIn("Derbyshire", reason)


if __name__ == "__main__":
    unittest.main()

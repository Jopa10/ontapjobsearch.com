import unittest

from scripts.description_led_early_career import description_led_reason as check


class DescriptionLedEarlyCareerTests(unittest.TestCase):
    admin = "Diary management, office supplies, record keeping and travel arrangements."
    finance = "Bank reconciliations, processing invoices, maintaining financial records and month-end reporting."
    legal = "Legal research, drafting legal documents, case preparation and supporting solicitors."
    marketing = "Content creation, marketing campaigns, market research and event coordination."

    def test_all_families(self):
        for title, description, family in [
            ("Junior PA", self.admin, "admin_service"),
            ("Treasury Assistant", "Ideal for a recent graduate. " + self.finance, "finance_accounts"),
            ("Law Graduate - Corporate Governance", self.legal, "legal_assistant_paralegal"),
            ("Business Development Coordinator", "Entry level role. " + self.marketing, "marketing"),
        ]:
            with self.subTest(family=family):
                self.assertTrue(check(title, description, family))

    def test_safeguards(self):
        for title, desc, family in [
            ("Treasury Assistant", self.finance, "finance_accounts"),
            ("Senior Graduate Finance Assistant", self.finance, "finance_accounts"),
            ("Junior Accountant", self.finance + " ACA qualified essential.", "finance_accounts"),
            ("Graduate Finance Assistant", self.finance + " Minimum of three years experience.", "finance_accounts"),
            ("Graduate Driving Instructor", self.admin, "admin_service"),
            ("Junior Customer Service Advisor", self.admin, "admin_service"),
            ("Graduate Marketing Assistant", self.marketing + " Candidate-funded.", "marketing"),
            ("Graduate Marketing Assistant", "Only social media platforms.", "marketing"),
            ("Graduate Solicitor", self.legal, "legal_assistant_paralegal"),
            ("Junior Legal Cashier", self.legal, "legal_assistant_paralegal"),
            ("Graduate Finance Assistant", self.admin, "admin_service"),
        ]:
            with self.subTest(title=title):
                self.assertFalse(check(title, desc, family))

    def test_study_support_is_not_completed_qualification(self):
        self.assertTrue(check("Graduate Finance Assistant", self.finance + " Working towards ACA.", "finance_accounts"))


if __name__ == "__main__":
    unittest.main()

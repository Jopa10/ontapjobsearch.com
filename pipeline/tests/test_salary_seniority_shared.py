"""Supplier parity and non-regression for the salary-backed rank-only exception."""
import unittest
import json
from pathlib import Path

from scripts import service_admin_pipeline_core as admin
from scripts import finance_accounts_pipeline as finance
from scripts import marketing_pipeline as marketing
from scripts import legal_assistant_pipeline as legal
from scripts.pipeline_refinement import assess_salary
from scripts.shared_selection_policy import salary_allows_seniority_evaluation
from whatjobs.quality_gate import title_hold, eligibility_hold, C
import pandas as pd

FINANCE = "Process supplier invoices, maintain accounts payable and perform bank reconciliations and payment runs."
MARKETING = "Deliver digital marketing campaigns, content creation and social media campaigns."
LEGAL = "Prepare legal documents and support the legal assistant team with correspondence."
ADMIN = "Maintain office records, organise appointments and respond to enquiries."

def row(title, description, lo="30000", hi="35000", period="annual"):
    return {C["job_id"]: title, C["title"]: title, C["description"]: description,
            C["salary_min"]: lo, C["salary_max"]: hi, C["salary_period"]: period,
            C["salary_additional"]: "", C["employment_type"]: "Permanent",
            C["area"]: "Leeds", C["location"]: "Leeds", C["advertiser_name"]: "Example",
            C["advertiser_type"]: "Direct employer", C["apply_url"]: "https://example.org/apply"}

class SalarySeniorityTests(unittest.TestCase):
    def pay(self, title, lo, hi, region="North East", period="annual"):
        a = assess_salary(salary_min=lo, salary_max=hi, salary_period=period,
                          salary_text="", region=region, thresholds=admin.SALARY_THRESHOLDS,
                          family="admin_service")
        return salary_allows_seniority_evaluation(title, a)

    def test_regional_range_and_credibility(self):
        for args, want in [
            (("Senior Administrator", 37000, 49000), True),
            (("Senior Administrator", 38000, 41000), False),
            (("Senior Administrator", 41000, 49000, "London"), True),
            (("Senior Administrator", 30000, 51000), False),
            (("Senior Administrator", "", ""), False),
            (("Senior Administrator", 30, 35, "London", ""), False),
            (("Senior Administrator", 16, 20, "North East", "hourly"), True),
            (("Administrator", 30000, 32000), False),
        ]:
            with self.subTest(args=args):
                self.assertEqual(self.pay(*args), want)

    def test_admin_actual_selector_and_whatjobs_gate(self):
        fixtures = [
            row("Senior Administrator", ADMIN),
            row("Office Manager", ADMIN),
            row("Senior Receptionist", ADMIN),
            row("Senior IT Support Administrator", ADMIN),
            row("Senior Administrator French-speaking", ADMIN),
            row("Senior Administrator", ADMIN, "", ""),
            row("Senior Administrator", ADMIN, "51000", "52000"),
        ]
        for i,r in enumerate(fixtures):
            r[C["job_id"]] = str(i)
        outputs, reports = admin._process_batch(pd.DataFrame(fixtures),
            {"leeds": "Yorkshire - West"}, {}, {}, set(), {})
        selected = {r["job_id"] for r in outputs["Yorkshire - West"] if not r["_review_required"]}
        self.assertEqual(selected, {"0", "1", "2"})
        for i,r in enumerate(fixtures):
            self.assertEqual(not title_hold(r[C["title"]], r[C["description"]], r, "Yorkshire - West"), i < 3)
        # A title with rank but no suitable occupation passes only the gate.
        self.assertFalse(title_hold("Manager", ADMIN, row("Manager", ADMIN), "North East"))
        self.assertEqual(admin.classify_title("Manager", salary_seniority=True)[0], "OUT_OF_SCOPE")

    def test_finance_normal_rules_and_suitability(self):
        for title,desc,lo,hi,want in [
            ("Senior Bookkeeper", FINANCE, 30000, 35000, True),
            ("Payroll Manager", FINANCE, 30000, 35000, True),
            ("Senior Bookkeeper", FINANCE, "", "", False),
            ("Senior Bookkeeper", FINANCE, 38000, 40000, False),
            ("Senior Bookkeeper", FINANCE, 29000, 46000, True),
            ("Senior Bookkeeper", FINANCE, 29000, 50000, True),
            ("Senior Bookkeeper", FINANCE, 29000, 50001, False),
            ("Senior Bookkeeper", FINANCE+" ACCA is essential.", 30000, 35000, False),
            ("Senior Tax Manager", FINANCE, 30000, 35000, False),
            ("Finance Manager", "Develop a corporate financial strategy.", 30000, 35000, False),
        ]:
            with self.subTest(title=title, lo=lo, hi=hi):
                actual,_ = finance.classify(title,desc,"annual",lo,hi,region="North East")
                self.assertEqual(actual,want)
                if want:
                    self.assertFalse(eligibility_hold(row(title,desc,str(lo),str(hi)), "North East", "finance_accounts", desc, f"£{lo} - £{hi} per year", []))

    def test_legal_rank_only_not_departments_or_lawyers(self):
        cfg=json.loads((Path(__file__).resolve().parents[1]/"config/family_discovery/legal_assistant_paralegal.json").read_text())
        self.assertTrue(legal._include("Paralegal Team Leader", LEGAL, "annual", 30000,35000,cfg,region="North East")[0])
        self.assertFalse(legal._include("Paralegal Team Leader", LEGAL, "annual", "", "",cfg,region="North East")[0])
        self.assertFalse(legal._include("Senior Solicitor", LEGAL, "annual", 30000,35000,cfg,region="North East")[0])
        self.assertFalse(legal._include("Paralegal Team Leader", "Head of legal department. "+LEGAL, "annual",30000,35000,cfg,region="North East")[0])
        self.assertFalse(title_hold("Paralegal Team Leader", LEGAL, row("Paralegal Team Leader",LEGAL), "North East"))

    def test_marketing_keeps_nonmarketing_and_training_exclusions(self):
        self.assertTrue(marketing.classify("Senior Brand Marketing Manager", MARKETING, "annual",30000,35000,region="North East")[0])
        self.assertFalse(marketing.classify("Senior Brand Marketing Manager", MARKETING,"annual","","",region="North East")[0])
        self.assertFalse(marketing.classify("Marketing Technology Manager", MARKETING,"annual",30000,35000,region="North East")[0])
        self.assertFalse(marketing.classify("Senior Brand Marketing Manager", MARKETING+" Training course fees apply.","annual",30000,35000,region="North East")[0])
        self.assertFalse(title_hold("Senior Brand Marketing Manager",MARKETING,row("Senior Brand Marketing Manager",MARKETING),"North East"))

    def test_core_salary_ceiling_and_shared_final_gate(self):
        from scripts.shared_selection_policy import family_salary_hold, CORE_HARD_SALARY_MAX_GBP
        from whatjobs.quality_gate import salary_hold
        self.assertEqual(CORE_HARD_SALARY_MAX_GBP, 50000)
        self.assertEqual(admin.SERVICE_ADMIN_HARD_SALARY_MAX_GBP, 50000)
        cases = [
            ("Accounts Assistant", FINANCE, finance.CATEGORY, finance.classify),
            ("Marketing Assistant", MARKETING, marketing.CATEGORY, marketing.classify),
            ("Paralegal", LEGAL, legal.CATEGORY, lambda t,d,p,lo,hi,**kw: legal._include(t,d,p,lo,hi,json.loads((Path(__file__).resolve().parents[1]/"config/family_discovery/legal_assistant_paralegal.json").read_text()),**kw)),
        ]
        for title, desc, category, classifier in cases:
            for lo,hi,expected in [(37000,47000,True),(37000,50000,True),(37000,50001,False)]:
                with self.subTest(title=title, lo=lo, hi=hi):
                    self.assertEqual(classifier(title,desc,"annual",lo,hi,region="North East")[0],expected)
                    r=row(title,desc,str(lo),str(hi))
                    text=f"£{lo} - £{hi} per year"
                    self.assertEqual(not salary_hold(r,"North East",category,text),expected)
                    self.assertEqual(salary_hold(r,"North East",category,text),family_salary_hold(r,"North East",category,text))
            r=row(title,desc,"43000","48000")
            self.assertTrue(family_salary_hold(r,"North East",category,"£43,000 - £48,000 per year"))
        # Description-only salary must obey the common hard ceiling.
        self.assertFalse(finance.classify("Payroll Administrator",FINANCE+" Salary £51,000 per annum.","","","",region="North East")[0])

    def test_salary_backed_operational_payroll_bookkeeping_variants(self):
        duties = "Process payroll, maintain payroll records and reconcile PAYE, RTI and bank reconciliations."
        for title,lo,hi in [
            ("Payroll Advisor",32000,33000),
            ("Payroll HR Officer",37000,47000),
            ("Payroll & Bookkeeping Specialist",32000,35000),
            ("Bookkeeping Team Leader",36000,38000),
        ]:
            with self.subTest(title=title):
                self.assertTrue(finance.classify(title,duties,"annual",lo,hi,region="North East")[0])
                self.assertFalse(finance.classify(title,"Lead strategy and manage projects.","annual",lo,hi,region="North East")[0])
                self.assertFalse(finance.classify(title,duties+" ACCA is essential.","annual",lo,hi,region="North East")[0])
                self.assertFalse(finance.classify(title,duties,"annual",lo,51000,region="North East")[0])

    def test_supplier_quality_not_relaxed(self):
        title="Senior Administrator"
        for desc in [ADMIN+" Training course fees apply.",ADMIN+" xdjnayx",ADMIN+" French is essential."]:
            self.assertTrue(eligibility_hold(row(title,desc), "North East","admin_service",desc,"£30,000 - £35,000 per year",[]))

    def test_rank_only_register_not_specialist(self):
        title="Senior Administrator"
        reg={title.casefold():{"classification":"HARD_PASS","review_status":"STABLE","reason":"hard pass title pattern: senior"}}
        self.assertEqual(admin.classify_title(title,reg,salary_seniority=True)[0],"HIGH_CONFIDENCE")
        reg[title.casefold()].update(review_status="AGREED_EXCLUDE",reason="owner explicitly excluded duties")
        self.assertEqual(admin.classify_title(title,reg,salary_seniority=True)[0],"HARD_PASS")

if __name__ == "__main__":
    unittest.main()

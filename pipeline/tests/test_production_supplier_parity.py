"""Regression checks for the production supplier-neutral eligibility path."""
import ast
import unittest
from pathlib import Path
from scripts import service_admin_pipeline_core as admin
from scripts import finance_accounts_pipeline as finance
from scripts import marketing_pipeline as marketing
from scripts import legal_assistant_pipeline as legal
from scripts.shared_family_selection import family_candidate_decision, non_vacancy_hold, strip_feed_junk
from whatjobs.compose_trial import validate
from datetime import date

C = admin.COL
ROOT = Path(__file__).resolve().parents[1]
DUTIES = "Process payroll records, reconcile bank reconciliations and supplier invoices, maintain accounts payable and process payment runs."

def row(title, description=DUTIES, lo="30000", hi="35000"):
    return {C["job_id"]:"fixture", C["title"]:title, C["description"]:description,
            C["salary_min"]:lo,C["salary_max"]:hi,C["salary_period"]:"annual",
            C["salary_additional"]:"",C["employment_type"]:"Full time",C["advertiser_name"]:"Example",
            C["area"]:"Leeds",C["location"]:"Leeds",C["apply_url"]:"https://example.com/apply"}

class ProductionParity(unittest.TestCase):
    def test_both_paths_call_common_decision_and_no_trial_title_gate(self):
        for name in ("finance_accounts_pipeline.py","marketing_pipeline.py","legal_assistant_pipeline.py"):
            src = (ROOT/"scripts"/name).read_text()
            tree = ast.parse(src)
            calls = {n.func.id for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name)}
            self.assertIn("family_candidate_decision",calls)
        src = (ROOT/"whatjobs"/"select_trial.py").read_text()
        tree = ast.parse(src)
        calls = {n.func.id for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name)}
        self.assertIn("family_candidate_decision",calls)
        self.assertNotIn("title_hold",calls)
        self.assertNotIn("eligibility_hold",calls)
        self.assertIn("publication_scope_unavailable",src)
        self.assertIn("selection_scopes",src)
    def test_finance_rank_and_salary_policy(self):
        for title,lo,hi,want in [
            ("Accounts Assistant","30000","35000",True),
            ("Senior Bookkeeper","30000","35000",True),
            ("Senior Bookkeeper","","",False),
            ("Senior Bookkeeper","30000","51000",False),
            ("Payroll Administrator","","",True),
        ]:
            for supplier in ("JobG8","WhatJobs"):
                r=row(title,lo=lo,hi=hi)
                r["source"]=supplier
                got,why=family_candidate_decision(r,"North East",finance.CATEGORY,finance.classify,finance._load_config())
                self.assertEqual(got,want,(supplier,title,why))

    def test_early_career_finance_in_both_suppliers(self):
        training = "Support financial reporting and bank reconciliations. Full study support provided."
        cases = [
            ("Trainee Accountant", training, "24500", "24500", True),
            ("Graduate Accountant", training, "26000", "29000", True),
            ("Junior Management Accountant", training, "", "", True),
            ("Junior Commercial Management Accountant", training, "35000", "40000", True),
            ("Junior Finance Analyst", "Support revenue reporting and forecasting.", "35000", "36000", True),
            ("Dealer Finance Operations Graduate", "Produce payment reconciliations and financial reports.", "", "", True),
            ("Chartered Accountancy Pathway Trainee Programme 2027", "Fully funded professional qualification.", "26412", "26412", True),
            ("Assistant Financial Accountant", training, "30000", "40000", True),
            ("BMW Assistant Accountant", training, "", "", True),
            ("Junior Accounts Assistant (Progression to Chartered Accountant)", training, "25000", "26000", True),
            ("Finance Apprentice", training, "20000", "22000", True),
            ("Audit Trainee", training, "22000", "25000", True),
            ("Tax Trainee", training, "22000", "25000", True),
            ("Trainee Accountant", training + " Must be studying towards ACCA.", "24500", "24500", True),
            ("Trainee Accountant", training + " CIMA is essential.", "24500", "24500", False),
            ("Trainee Accountant", training + " Must be studying towards ACCA. ACA is essential.", "24500", "24500", False),
            ("Trainee Accountant", training + " Training course fees apply.", "24500", "24500", False),
            ("Junior Management Accountant", training, "29000", "50000", True),
            ("Junior Management Accountant", training, "29000", "50001", False),
            ("Junior Finance Analyst", training, "43000", "48000", False),
            ("Junior Finance Analyst", "Sell software subscriptions.", "25000", "30000", False),
            ("Graduate Finance Broker", training, "22000", "25000", False),
            ("Junior Account Manager", training, "22000", "25000", False),
            ("Graduate Financial Recruitment Consultant", training, "22000", "25000", False),
            ("Senior Tax Manager", training, "22000", "25000", False),
            ("Financial Analyst", training, "22000", "25000", False),
            ("Qualified Accountant", training, "22000", "25000", False),
        ]
        for title, desc, lo, hi, expected in cases:
            for supplier in ("JobG8", "WhatJobs"):
                with self.subTest(title=title, supplier=supplier, lo=lo, hi=hi):
                    r = row(title, desc, lo, hi)
                    r["source"] = supplier
                    got, why = family_candidate_decision(
                        r, "North East", finance.CATEGORY, finance.classify, finance._load_config())
                    self.assertEqual(got, expected, why)

    def test_qualification_geography_and_salary_review_stay_binding(self):
        r=row("Accounts Assistant",DUTIES+" ACCA is essential.")
        self.assertFalse(family_candidate_decision(r,"North East",finance.CATEGORY,finance.classify,finance._load_config())[0])
        r=row("Accounts Assistant")
        self.assertEqual(family_candidate_decision(r,"North East",finance.CATEGORY,finance.classify,finance._load_config(),conflict_check=lambda *a: True)[1],"location_conflict")
        self.assertEqual(family_candidate_decision(r,"North East",finance.CATEGORY,finance.classify,finance._load_config(),salary_review_ids={"fixture"})[1],"salary_review_hold")
    def test_marketing_and_legal_use_the_actual_classifiers(self):
        for module,classifier,title,description in [
            (marketing,marketing.classify,"Marketing Assistant","Deliver digital marketing campaigns and content creation."),
            (legal,legal._include,"Paralegal","Prepare legal documents and support the legal team."),
        ]:
            for supplier in ("JobG8","WhatJobs"):
                r=row(title,description); r["source"]=supplier
                self.assertTrue(family_candidate_decision(r,"North East",module.CATEGORY,classifier,__import__('json').loads((ROOT/'config'/'family_discovery'/('legal_assistant_paralegal.json' if module is legal else 'marketing.json')).read_text()))[0])
    def test_nonvacancy_and_markers(self):
        self.assertEqual(non_vacancy_hold("Trainee Administrator","Training course fees apply.","Example"),"candidate_funded_training_programme")
        self.assertEqual(non_vacancy_hold("Administrator","Take part in studies","AFG Inc"),"research_participation_advertiser")
        self.assertFalse(non_vacancy_hold("Marketing Assistant","Paid employer-funded apprenticeship; no training fees apply.","Example"))
        self.assertEqual(strip_feed_junk("Maintain records. xdjnayx"),"Maintain records. ")
        self.assertNotIn("xdjnayx",admin.clean_description("Maintain records. xdjnayx"))
    def test_missing_date_is_not_fabricated(self):
        r=dict(provider_id="fixture",source="WhatJobs",title="Accounts Assistant",company="Example",location="Leeds",region="Yorkshire - West",category="Finance",description=DUTIES,apply_url="https://example.org/job",posted_date="",posted_date_basis="",selection_approved=True,salary_hold=False)
        validate(r,{("Yorkshire - West","Finance")},date(2026,12,20))
        with self.assertRaises(ValueError):
            validate({**r,"posted_date":"2026-12-01","posted_date_basis":"source"},{("Yorkshire - West","Finance")},date(2026,12,20))
if __name__=="__main__":
    unittest.main()

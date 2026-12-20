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

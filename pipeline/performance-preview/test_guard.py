import copy
import unittest
from guard import evaluate, receipt

class GuardTest(unittest.TestCase):
    def setUp(self):
        self.rows = {"admin/a.json": [{"job_id": "selected", "source": "JobG8"}]}
        self.r = receipt("2026-12-11", "a"*64, "123", "b"*64, self.rows)
        self.plan = {"review_date": "2026-12-11", "unresolved_policy": "withhold", "actions": 0,
                     "selected": 0, "excluded": 0, "quarantined": 0, "unapplied": 0,
                     "quarantined_jobs": [], "unapplied_jobs": [], "isolated_sources": [],
                     "review_items": 1, "withheld": 1, "withheld_jobs": [{"source": "jobg8", "source_job_id": "held"}],
                     "publish": [{"source": "jobg8", "workflow": "apply-jobg8-review-decisions.yml"}]}
    def check(self, current=None, plan=None, rows=None):
        return evaluate(self.r, self.r if current is None else current,
                        self.plan if plan is None else plan, self.rows if rows is None else rows)[0]
    def test_unchanged(self):
        self.assertTrue(self.check())
    def test_changed_receipt(self):
        for key,value in {"date":"2026-12-12", "archive_sha":"c"*64, "source_run":"456", "tree_digest":"d"*64,
                          "output_digest":"e"*64, "scope_count":2}.items():
            with self.subTest(key=key):
                self.assertFalse(self.check(current={**self.r,key:value}))
    def test_missing_evidence(self):
        for key in self.r:
            with self.subTest(key=key):
                c=self.r.copy(); del c[key]; self.assertFalse(self.check(current=c))
    def test_review_mutation(self):
        for key,value in {"actions":1, "selected":1, "excluded":1, "quarantined":1, "unapplied":1,
                          "unresolved_policy":"quarantine", "isolated_sources":["jobg8"], "withheld":0,
                          "review_date":"2026-12-12", "publish":[], "review_items":2}.items():
            with self.subTest(key=key):
                self.assertFalse(self.check(plan={**self.plan,key:value}))
    def test_withheld_present(self):
        p=copy.deepcopy(self.plan); p["withheld_jobs"][0]["source_job_id"]="selected"
        self.assertFalse(self.check(plan=p))
    def test_other_source_held(self):
        p=copy.deepcopy(self.plan); p["withheld_jobs"][0]["source"]="nhs"
        self.assertFalse(self.check(plan=p))
    def test_payload_mutation(self):
        self.assertFalse(self.check(rows={"admin/a.json":[{"job_id":"different","source":"JobG8"}]}))
    def test_missing_plan(self):
        self.assertFalse(self.check(plan={}))
if __name__ == "__main__":
    unittest.main()

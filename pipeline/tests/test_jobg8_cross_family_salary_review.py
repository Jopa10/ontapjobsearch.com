import csv
from pathlib import Path
import tempfile
import unittest
from scripts.jobg8_cross_family_salary_review import salary_review_holds

FIELDS = ("job_id","salary_review_status","selector_outcome","selection_status","manual_override","manual_select")
class SalaryReviewTests(unittest.TestCase):
    def evaluate(self, *rows):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"report.csv"
            with p.open("w", newline="", encoding="utf-8") as f:
                writer=csv.DictWriter(f,fieldnames=FIELDS)
                writer.writeheader()
                for row in rows:
                    writer.writerow(dict(zip(FIELDS,row)))
            return salary_review_holds(p)
    def test_unresolved_salary_review_is_binding(self):
        self.assertEqual(self.evaluate(("a","review","DAILY_REVIEW","POSSIBLE_SELECTION","",""),("b","review","DAILY_REVIEW","NOT_SELECTED","","")),{"a","b"})
    def test_approval_and_non_salary_review_unchanged(self):
        self.assertEqual(self.evaluate(("a","review","DAILY_REVIEW","SELECTED","","1"),("b","review","INCLUDE_AUTOMATIC","SELECTED","FORCE_INCLUDE",""),("c","ok","DAILY_REVIEW","POSSIBLE_SELECTION","",""),("d","missing","DAILY_REVIEW","POSSIBLE_SELECTION","","")),set())
    def test_approval_not_selected_remains_held(self):
        self.assertEqual(self.evaluate(("a","review","DAILY_REVIEW","POSSIBLE_SELECTION","","1")),{"a"})
    def test_dropped_unrelated_title_not_new_salary_rule(self):
        self.assertEqual(self.evaluate(("a","review","EXCLUDE_AUTOMATIC","","","")),set())
    def test_explicit_exclusion_and_duplicate_id_fail_closed(self):
        self.assertEqual(self.evaluate(("a","review","EXCLUDE_AUTOMATIC","","FORCE_EXCLUDE",""),("b","review","DAILY_REVIEW","POSSIBLE_SELECTION","",""),("b","review","DAILY_REVIEW","SELECTED","","1")),{"a","b"})
    def test_missing_schema_fails(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"report.csv";p.write_text("job_id\na\n")
            with self.assertRaises(RuntimeError): salary_review_holds(p)
    def test_all_family_calls_receive_same_gate(self):
        root=Path(__file__).parents[1]/"scripts"
        wrapper=(root/"service_admin_pipeline_live_config.py").read_text()
        for n in ("registered_categories","finance_accounts","hr_recruitment","customer_sales","legal_assistant","marketing"):
            self.assertIn(f"run_live_{n}(salary_holds=holds)",wrapper)
        for n in ("registered_category_pipeline","finance_accounts_pipeline","hr_recruitment_pipeline","customer_sales_pipeline","legal_assistant_pipeline","marketing_pipeline"):
            self.assertIn("in salary_holds:",(root/f"{n}.py").read_text())
if __name__=="__main__":
    unittest.main()

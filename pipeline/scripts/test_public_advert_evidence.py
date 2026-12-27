import json
import unittest
from public_advert_evidence import public_evidence, render_html, payload
from vacancy_metadata_pilot import evidence

class PublicEvidenceTests(unittest.TestCase):
    def test_exact_excerpts(self):
        desc = "AAT qualification desirable.\nMonday-Friday\n2 years of experience required."
        fields = public_evidence(desc, evidence)
        self.assertIn("qualification", fields)
        self.assertIn("work_arrangement", fields)
        self.assertTrue(all(q in desc for rows in fields.values() for q in rows))
        self.assertEqual(payload(fields)["interpretation"], "unverified_excerpts_not_eligibility")
    def test_never_relabel_or_invent(self):
        def extractor(_):
            return {"qualification": [{"evidence":"Invented", "status":"required"}],
                    "employer": [{"evidence":"AAT desirable"}],
                    "work_arrangement":[{"evidence":"AAT desirable"}]}
        self.assertEqual(public_evidence("AAT desirable",extractor),{"work_arrangement":["AAT desirable"]})
    def test_private_and_failure(self):
        desc="AAT required contact x@example.com"
        self.assertEqual(public_evidence(desc, lambda _: {"qualification":[{"evidence":desc}]}),{})
        self.assertEqual(public_evidence("AAT", lambda _: 1/0),{})
    def test_html_escape(self):
        desc="AAT required </script><script>alert(1)</script>"
        fields={"qualification":[desc]}
        result=render_html(fields)
        self.assertIn("&lt;/script&gt;", result)
        self.assertNotIn("<script>alert(1)", result)
        blob=result.split('id="ontap-advert-evidence">')[1].split("</script>")[0]
        self.assertEqual(json.loads(blob),payload(fields))
        self.assertEqual(render_html({}),"")
if __name__ == "__main__":
    unittest.main()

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
    def test_untimed_experience_and_status(self):
        desc = ("Previous experience in finance or accounts.\n"
                "SAP or Sage experience would be beneficial but is not essential.\n"
                "Ideally studying towards AAT Level 3.\n"
                "AAT study support, including study materials.\n"
                "Hybrid working of one day from home per week, subject to onboarding.")
        fields = public_evidence(desc, evidence, include_criteria_status=True)
        result = payload(fields)
        self.assertEqual(set(result["fields"]), {"experience", "qualification", "work_arrangement"})
        self.assertEqual(result["criteria_status"], {
            "experience": ["unspecified", "not_essential"], "qualification": ["preferred"]})
        self.assertEqual(len(result["fields"]["qualification"]), 1)
        self.assertTrue(all(q in desc for rows in result["fields"].values() for q in rows))
        self.assertIn("subject to onboarding", result["fields"]["work_arrangement"][0])
        blob = render_html(fields).split('id="ontap-advert-evidence">')[1].split("</script>")[0]
        self.assertEqual(json.loads(blob), result)

    def test_explicit_criteria_and_no_inference(self):
        desc = ("No previous experience required.\n"
                "AAT is essential.\n"
                "No formal qualifications required.\n"
                "Previous payroll experience is desirable.\n"
                "We have extensive experience.\n"
                "Deliver a strong customer experience.\n"
                "Salary depending on experience.")
        result = payload(public_evidence(desc, evidence, True))
        self.assertEqual(result["criteria_status"]["experience"], ["not_essential", "preferred"])
        self.assertEqual(result["criteria_status"]["qualification"], ["required", "not_essential"])

    def test_specific_work_patterns_not_crowded_out(self):
        desc = ("Permanent position.\nTemporary role.\nFull-time position.\n"
                "Hybrid working available.\nFully remote opportunity.\nPart-time opportunity.")
        fields = public_evidence(desc, evidence)
        self.assertEqual(fields["work_arrangement"], [
            "Hybrid working available.", "Fully remote opportunity.", "Part-time opportunity."])

    def test_graduate_alternative_entry_route(self):
        degree = "- An expected or obtained 1st or 2:1 degree"
        alternative = "- Or a minimum 12 months of relevant experience with a Top 50 accountancy practice and an AAT Level 3 qualification"
        policy = ("We maintain an Equal Opportunities Policy, ensuring that recruitment and employment decisions are "
                  "based solely on the skills and experience required for our professional services - regardless of "
                  "ethnicity, race, sexual orientation, disability, or any other protected characteristic.")
        desc = degree + "\n" + alternative + "\n" + policy
        result = payload(public_evidence(desc, evidence, True))
        self.assertEqual(result["fields"]["qualification"], [degree, alternative])
        self.assertEqual(result["fields"]["experience"], [alternative])
        self.assertEqual(result["criteria_status"], {
            "qualification": ["conditional_or_conflict", "conditional_or_conflict"],
            "experience": ["conditional_or_conflict"]})

    def test_generic_policy_does_not_consume_experience_slots(self):
        policy = ("All hiring decisions are based only on qualifications and experience required, "
                  "irrespective of age or disability.")
        requirements = ["Previous payroll experience is desirable.", "A minimum of 2 years of finance experience is required.",
                        "Experience with Sage is preferred."]
        result = payload(public_evidence("\n".join([policy] + requirements), evidence, True))
        self.assertEqual(result["fields"]["experience"], requirements)
        self.assertEqual(result["criteria_status"]["experience"], ["preferred", "required", "preferred"])

    def test_policy_marker_does_not_remove_genuine_requirements(self):
        for quote in ("As an equal opportunities employer, we require previous payroll experience.",
                      "Equal opportunities recruitment: hiring decisions are based on skills and experience required, "
                      "regardless of age; at least 2 years of finance experience required.",
                      "Previous experience supporting equal opportunities policies is desirable."):
            result = payload(public_evidence(quote, evidence, True))
            self.assertEqual(result["fields"]["experience"], [quote])

    def test_alternative_markers_not_general_or(self):
        for quote in ("Or at least 2 years of relevant experience.",
                      "• Alternatively, a minimum of 2 years of finance experience."):
            result = payload(public_evidence(quote, evidence, True))
            self.assertEqual(result["criteria_status"]["experience"], ["conditional_or_conflict"])
        for quote in ("A minimum of 2 or 3 years of relevant experience is required.",
                      "At least 2 years of finance experience required."):
            result = payload(public_evidence(quote, evidence, True))
            self.assertEqual(result["criteria_status"]["experience"], ["required"])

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

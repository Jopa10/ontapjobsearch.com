import unittest
from vacancy_metadata_pilot import evidence
class EvidenceTests(unittest.TestCase):
    def test_required_preferred_distinct(self):
        out=evidence('<p>Qualifications Required</p><li>Current RN License</li><p>Preferred</p><li>ACLS Certification</li>')
        self.assertEqual([x['status'] for x in out['qualification']],['required','preferred'])
    def test_conditional(self):
        self.assertEqual(evidence('<p>Active CPR Certification may be required</p>')['qualification'][0]['status'],'conditional_or_conflict')
    def test_facility_not_employer(self):
        out=evidence('<p>UMC Surgical Hospital - El Paso, Texas</p>')
        self.assertEqual(out['facility_mention'][0]['status'],'mention_only')
        self.assertNotIn('employer',out)
        self.assertNotIn('datePosted',out)
    def test_do_not_infer_from_other_person(self):
        self.assertNotIn('work_arrangement',evidence('Delegating work to a part-time assistant.'))
    def test_alternative_arrangements_preserved(self):
        out=evidence('Hours: Full-time or part-time considered')
        self.assertIn('or part-time',out['work_arrangement'][0]['evidence'])
    def test_or_qualification_preserved(self):
        out=evidence('Board-certified or board-eligible physician')
        self.assertEqual(out['qualification'][0]['evidence'],'Board-certified or board-eligible physician')
    def test_mixed_status(self):
        self.assertEqual(evidence('RN license required, ACLS preferred')['qualification'][0]['status'],'conditional_or_conflict')
    def test_generic_facility_not_named(self):
        for line in ('Facility Type: Acute Care Hospital','Work Setting: Short Term Acute Care Hospital','150 Top Places to Work by Becker’s Hospital Review'):
            self.assertNotIn('facility_mention',evidence(line))
    def test_training_and_headings_not_requirements(self):
        for line in ('Certification:', 'Paid Fellowship for inexperienced candidates','Licensing & Certification: DEA, state licensing and board certification costs covered'):
            self.assertNotIn('qualification',evidence(line))
    def test_generic_requirement_not_mandatory(self):
        self.assertEqual(evidence('While specific requirements may vary, most locum NP positions prefer candidates with at least one year of experience')['experience'][0]['status'],'conditional_or_conflict')
    def test_optional_fellowship_training_not_requirement(self):
        self.assertNotIn('qualification', evidence('Fellowship programs offered to hone in on new skills.'))
    def test_nursing_program_qualification(self):
        self.assertEqual(evidence('Graduate from Specialty Training Program-Nursing (Required)')['qualification'][0]['status'],'required')
    def test_multiple_credentials_with_preference(self):
        self.assertEqual(evidence('Active RN license, national board certification (ACNP preferred), and active state license.')['qualification'][0]['status'],'conditional_or_conflict')
    def test_conditional_credential_alternatives(self):
        self.assertEqual(evidence('CPR certification upon hire or obtain during orientation.')['qualification'][0]['status'],'conditional_or_conflict')
    def test_qualification_heading_not_evidence(self):
        self.assertNotIn('qualification',evidence('Education, Experience, and Licensure Requirements'))
if __name__=='__main__':unittest.main()

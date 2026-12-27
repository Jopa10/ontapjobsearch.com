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
    def test_long_paragraph_preserves_sentence_and_required_specialty(self):
        text=("We describe a very busy clinic and its many interesting responsibilities. "*8+
              "An active state license and at least 1.5 years of dermatology experience are required.")
        out=evidence(text)
        self.assertEqual(out['experience'][0]['status'],'required')
        self.assertIn('1.5 years of dermatology experience',out['experience'][0]['evidence'])
    def test_year_range_specialty_and_or_alternatives(self):
        for line in ('Minimum 2-3 years of pediatric clinical experience',
                     '1+ year of cardiac surgery, critical care, or surgical experience preferred',
                     'Two (2) years of NP / PA experience'):
            self.assertIn('experience',evidence(line))
    def test_supplier_company_history_not_candidate_experience(self):
        self.assertNotIn('experience',evidence('Agency has 30 years of experience supporting hospitals.'))
    def test_role_contract_formats(self):
        for line in ('Type: Full-time and permanent','This is a full-time, permanent role.',
                     'Location: Fully remote, with travel as required','London 3:2 Hybrid',
                     'This is a 6 months contract with a possible extension or go permanent.'):
            self.assertIn('work_arrangement',evidence(line))
    def test_tentative_work_not_stated(self):
        for line in ('Hours: Monday to Friday (TBC)','Contract: Temporary to Permanent',
                     'Working pattern: Hybrid is not available'):
            self.assertEqual(evidence(line)['work_arrangement'][0]['status'],'conditional')
    def test_mixed_experience_preference_not_credential_preference(self):
        out=evidence('Current RN license and three years of experience, preferably in cardiology.')
        self.assertEqual(out['qualification'][0]['status'],'conditional_or_conflict')
    def test_named_facility_only_mention(self):
        self.assertEqual(evidence('Example Center for Rehabilitation and Healthcare is a 100-bed facility.')['facility_mention'][0]['status'],'mention_only')
        self.assertNotIn('employer',evidence('Example Center for Rehabilitation and Healthcare is a 100-bed facility.'))
    def test_ignored_script_text(self):
        self.assertFalse(evidence('<script>RN license required</script><style>Part-time</style>'))
    def test_non_candidate_credentials(self):
        for line in ('High degree of accuracy in administration',
                     'Understanding of customer certifications and payment reconciliations',
                     'Provide care under the direction of licensed nursing staff',
                     'The health system has 500 licensed beds'):
            self.assertNotIn('qualification', evidence(line))
        self.assertIn('qualification', evidence('NVQ Level 3 in Administration or equivalent experience.'))
        self.assertIn('qualification', evidence('A relevant accountancy qualification, or be working towards one'))
    def test_generic_facility_types(self):
        for line in ('Work Environment: Dermatology Clinic / Outpatient Practice',
                     'Administration Private Hospital Permanent Part-time 12hrs'):
            self.assertNotIn('facility_mention', evidence(line))
        self.assertIn('facility_mention', evidence('Location: Mercy Hospital Southeast, Cape Girardeau, MO'))
    def test_role_duration_without_experience_keyword(self):
        for line in ('Required: 1 year as a Registered Nurse.',
                     "Preferably someone who has done women's health for at least one year.",
                     'Our client is looking for a candidate with 1-2 years minimum within practice.'):
            self.assertIn('experience', evidence(line))
        self.assertNotIn('experience', evidence("With over 25 years' experience, we are dedicated to matching talented professionals."))
    def test_extended_work_arrangements(self):
        for line in ('Working hours are 8:30am to 5:00pm, Monday to Friday',
                     'This is a fixed-term maternity cover contract.',
                     'Seeking full-time Certified Registered Nurse Anesthetists.',
                     'CRNA Opening Beverly, MAFull TimePermanent Position',
                     'Status: Full-Time - 36 hours/week',
                     'Anticipated Schedule: 3x12 Nights',
                     'We are recruiting on a permanent basis.',
                     'Full Time12 hour shifts Day Shift'):
            self.assertIn('work_arrangement', evidence(line))
    def test_glued_qualification_text(self):
        line = 'Qualifications:Graduate of accredited CRNA programCurrent CRNA certificationEligible for Massachusetts licensureStrong clinical and communication skillsCompensation & Benefits:' + ' more detail' * 20
        result = evidence(line)
        self.assertTrue(any('Current CRNA certification' in z['evidence'] for z in result['qualification']))
    def test_work_status_for_not_conditional(self):
        self.assertEqual(evidence('Seeking full-time staff for our practice')['work_arrangement'][0]['status'],'stated')
    def test_no_salary_or_employer_inference(self):
        r=evidence('Status: Full Time. Salary available on request.')
        self.assertNotIn('employer',r)
        self.assertNotIn('salary',r)
    def test_more_credential_vocabulary(self):
        for line in ('CIPD Level 3 desirable', 'A Levels or equivalent', 'Graduate of an accredited nursing program', 'Current ATLS and NRP certification required'):
            self.assertIn('qualification', evidence(line))
    def test_required_heading_is_not_evidence(self):
        r=evidence('<p>Required Certifications &amp; Licensure</p><p>Current state license</p>')
        self.assertEqual(len(r['qualification']),1)
        self.assertEqual(r['qualification'][0]['status'],'required')
    def test_glued_requirements_and_schedule(self):
        text='Assignment DetailsStart dates to be confirmedRequirementsBoard Certified or Board Eligible in CardiologyFellowship-trained in CardiologyActive Illinois medical license required at submissionCurrent ACLS and BLS certifications required' + ' other information'*20
        r=evidence(text)
        self.assertTrue(any('Active Illinois medical license' in z['evidence'] for z in r['qualification']))
        self.assertTrue(any('Current ACLS and BLS certifications' in z['evidence'] for z in r['qualification']))
    def test_named_correctional_facility(self):
        self.assertIn('facility_mention', evidence('Openings for registered nurses at Summit County Jail in Akron.'))
        self.assertNotIn('facility_mention', evidence("Physician needed remotely for a Men's Clinic in South Carolina."))
    def test_locum_and_explicit_schedule(self):
        for line in ('Locum CRNA Southeast Montana', 'Our physician panel is comprised of independent contract reviewers (1099) compensated on a per-case basis.', 'Flexibility in scheduling - work as much or as little as you like!'):
            self.assertIn('work_arrangement',evidence(line))
    def test_conditional_credential_not_required(self):
        self.assertEqual(evidence('Current RN license or ability to obtain')['qualification'][0]['status'],'conditional_or_conflict')
    def test_expanded_explicit_role_patterns(self):
        for line in ('Opportunity: Permanent', 'Your hours: 37 hours per week', 'Seeking a Psychiatrist for full-time W2 opportunity',
                     'Schedule: Weekend 24-hr call', 'M-F, 9a-5p', 'Hybrid work is available after your probation period',
                     'Flexible working arrangements', 'Temporary contract.'):
            self.assertIn('work_arrangement', evidence(line))
    def test_work_pattern_not_benefit_boilerplate(self):
        self.assertNotIn('work_arrangement', evidence('Employees on a permanent or fixed-term contract are gifted an extra day of leave.'))
    def test_role_specific_qualification_not_training_support(self):
        self.assertIn('qualification', evidence('A relevant Paralegal qualification or accreditation would be advantageous.'))
        self.assertNotIn('qualification', evidence('Award-winning learning and development offering and support to obtain professional qualifications.'))
    def test_specific_experience_formats(self):
        for line in ('At least 3 years B2B marketing experience.', 'Must have 8 years+ experience within internal communications.', 'Preferred Experience: 1+ years', 'If you have 2+ years in marketing, apply today.'):
            self.assertIn('experience', evidence(line))
    def test_standalone_weekdays_and_shift_times(self):
        for line in ('Monday through Friday', 'Monday-Friday', 'Sun, Mon, Thurs, Fri',
                     '7pm-7am', '7am - 7pm, 7pm - 7am', 'Monday - Friday (37.5 hours)',
                     '4 days per week', '4 10-hour shifts'):
            self.assertIn('work_arrangement', evidence(line), line)
    def test_contracted_and_locum_patterns(self):
        for line in ('This is a full-time direct hire opportunity.',
                     'We are recruiting on a fulltime permanent basis.',
                     'An initial 6-month contract.',
                     '45 bed facility has an ongoing need for a Locum CRNA.',
                     'Critical Care NP Locums Job in Idaho',
                     'Part-Time Nurse Practitioner / Physician Assistant Opportunity',
                     'Permanent European Freight Coordinator position based in Dartford.',
                     'Permanent Flexible Schedule Specialty: Open'):
            self.assertIn('work_arrangement', evidence(line), line)
    def test_hybrid_and_remote_explicit(self):
        for line in ('Hybrid Policy: 5 days in office', 'Manchester, five days in the office with sensible flexibility',
                     'Setting: Remote', '100% REMOTE GENERAL RADIOLOGY', 'Flexible working within an office-based Leeds role.'):
            self.assertIn('work_arrangement', evidence(line), line)
    def test_schedule_not_benefit_assumption_or_ambiguous_number_range(self):
        for line in ('Annual total cash compensation for this role assumes full-time employment (40 weekly hours) at full productivity.',
                     'Candidates must be eligible to work in the UK full time without restriction.',
                     '3-5', '10-12', 'Part-time employees receive paid holidays.'):
            self.assertNotIn('work_arrangement', evidence(line), line)
if __name__=='__main__':unittest.main()

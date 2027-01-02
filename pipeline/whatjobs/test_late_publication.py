import unittest
from whatjobs.late_publication import eligible


class LatePublicationTests(unittest.TestCase):
    def test_exact_once_and_no_replacement(self):
        day = "2027-01-02"
        receipt = {"date":day, "records":[{"publicId":"whatjobs-good","scopes":["scope"]}]}
        base = {"scope":[{"job_id":"jobg8-1","source":"JobG8"}]}
        self.assertTrue(eligible(receipt,base,day)[0])
        published = {"scope":[*base["scope"],{"job_id":"whatjobs-good","source":"WhatJobs"}]}
        self.assertFalse(eligible(receipt,published,day)[0])
        other = {"scope":[*base["scope"],{"job_id":"whatjobs-other","source":"WhatJobs"}]}
        self.assertFalse(eligible(receipt,other,day)[0])
        self.assertFalse(eligible({**receipt,"recoveryRunId":"123"},base,day)[0])
        self.assertFalse(eligible({**receipt,"date":"2027-01-01"},base,day)[0])
        self.assertFalse(eligible({**receipt,"records":[]},base,day)[0])

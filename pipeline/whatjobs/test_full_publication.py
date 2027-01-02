import unittest
from whatjobs.selection_scope import publication_prefix
from whatjobs.trial_policy import parse_publication_limit, within_publication_limit


class FullPublicationTests(unittest.TestCase):
    def test_full_selection_retains_all_identities_and_scope_placements(self):
        rows = [{"job_id":str(i),"region":"A"} for i in range(2000)]
        rows += [{"job_id":"0","region":"B"},{"job_id":"1999","region":"B"}]
        self.assertEqual(publication_prefix(rows,parse_publication_limit("FULL")),rows)
        self.assertEqual(len(publication_prefix(rows,parse_publication_limit("500"))),501)
        self.assertTrue(within_publication_limit(2000,"FULL"))
        self.assertFalse(within_publication_limit(2000,750))

    def test_typo_never_means_unlimited(self):
        for unsafe in ("", "full", "0", "-1", "100000", "None"):
            with self.assertRaises(ValueError):
                parse_publication_limit(unsafe)

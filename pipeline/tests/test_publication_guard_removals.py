import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.publication_guard_removals import reconcile_primary, verified_guard_removals


class GuardRemovalTest(unittest.TestCase):
    def test_exact_and_verified_removal(self):
        p={'finance:London':['a','b','c'], 'admin:London':['d']}
        self.assertEqual(reconcile_primary(p,p,{}), {})
        actual={'finance:London':['a','c'], 'admin:London':['d']}
        self.assertEqual(reconcile_primary(p,actual,{'finance:London':['b']}),{'finance:London':['b']})
        for invalid,proof in (
            (actual,{}),
            ({'finance:London':['a','c','x'],'admin:London':['d']},{'finance:London':['b']}),
            ({'finance:London':['c','a'],'admin:London':['d']},{'finance:London':['b']}),
            ({'finance:London':['a','c']},{'finance:London':['b']}),
        ):
            with self.assertRaises(AssertionError):
                reconcile_primary(p,invalid,proof)

    def test_proof_requires_absent_selected_jobg8_and_actual_guard(self):
        with tempfile.TemporaryDirectory() as tmp:
            file=Path(tmp)/'selected.json'
            file.write_text(json.dumps([
                {'job_id':'a','source':'JobG8','reject':True},
                {'job_id':'b','source':'JobG8','reject':False},
                {'job_id':'c','source':'WhatJobs','reject':True},
                {'job_id':'d','source':'JobG8','reject':True},
            ]))
            with patch('scripts.jobg8_title_policy.is_jobg8_accountant_title',side_effect=lambda r:r['reject']):
                self.assertEqual(verified_guard_removals(file,{'d'}),['a'])
                self.assertEqual(verified_guard_removals(file.with_name('absent.json'),set()),[])

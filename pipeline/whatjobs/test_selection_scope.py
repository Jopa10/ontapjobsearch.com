import unittest
from whatjobs.selection_scope import live_scope_entries, publication_prefix, region_aliases

class SelectionParityTests(unittest.TestCase):
    def test_empty_live_scope_is_assessed(self):
        entries=[{'scope':'finance_accounts:Yorkshire - North','jobg8_ids':[]},{'scope':'finance_accounts:Other','jobg8_ids':['x']}]
        register={('Yorkshire - North','finance_accounts'):'LIVE',('Other','finance_accounts'):'CANDIDATE'}
        self.assertEqual(list(live_scope_entries(entries,register,('finance_accounts',))),entries[:1])
    def test_cap_after_full_selection_preserves_overlap(self):
        rows=[{'job_id':'a','region':'X'},{'job_id':'a','region':'Y'},{'job_id':'b','region':'X'}]
        self.assertEqual(publication_prefix(rows,1),rows[:2])
        self.assertEqual(publication_prefix(rows,0),[])
        self.assertEqual(publication_prefix(rows,2),rows)
    def test_aliases_are_unambiguous_and_registered(self):
        aliases=region_aliases({'Yorkshire - West':{},'Sussex':{},'Hertfordshire':{}})
        self.assertEqual(aliases['west yorkshire'],'Yorkshire - West')
        self.assertEqual(aliases['west sussex'],'Sussex')
        self.assertEqual(aliases['st albans'],'Hertfordshire')
        self.assertNotIn('greater manchester',aliases)
        self.assertNotIn('north yorkshire',aliases)
    def test_duplicate_primary_scope_fails_closed(self):
        entry={'scope':'finance_accounts:X','jobg8_ids':[]}
        with self.assertRaises(ValueError):
            list(live_scope_entries([entry,entry],{('X','finance_accounts'):'LIVE'},('finance_accounts',)))
if __name__=='__main__': unittest.main()

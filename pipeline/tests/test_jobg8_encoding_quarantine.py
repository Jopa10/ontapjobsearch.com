import csv
import json
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from openpyxl import Workbook, load_workbook
from scripts import jobg8_encoding_quarantine as q
from scripts.jobg8_encoding_quarantine_verify import verify
from scripts.jobg8_xml_adapter import _stamp_workbook_core_timestamp

class QuarantineTests(unittest.TestCase):
    def test_unrecoverable_company_isolated_across_duplicate_rows(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp)
            source=root/"jobg8.xlsx"
            raw=root/"raw.xlsx"
            audit=root/"audit.csv"
            stamp=datetime(2026,12,13,7,30)
            book=Workbook()
            fields=["job_id",*q.FIELDS]
            book.active.append([q.core.COL[f] for f in fields])
            for i in range(200):
                company="Good company"
                if i==0:
                    company="Broken â€"
                if i==2:
                    company="Office 🏢 â€‹ Ltd"
                row={ "job_id": "108457584" if i<2 else str(i),
                      "advertiser_name":company, "title":"Office Administrator"}
                book.active.append([row.get(f,"") for f in fields])
            book.save(source)
            _stamp_workbook_core_timestamp(source,stamp)
            original=source.read_bytes()
            self.assertEqual(q.quarantine(source,raw,audit),2)
            self.assertEqual(raw.read_bytes(),original)
            with audit.open() as f:
                self.assertEqual(list(csv.DictReader(f)),[{"job_id":"108457584","fields":"advertiser_name","decision":"WITHHELD_ENCODING"}])
            filtered=load_workbook(source,read_only=True)
            try:
                self.assertEqual(filtered.properties.modified,stamp)
                rows=list(filtered.active.values)
                self.assertEqual(len(rows),199)
                self.assertNotIn("108457584",{r[0] for r in rows[1:]})
                self.assertIn("2",{r[0] for r in rows[1:]})
            finally:
                filtered.close()
            outputs=root/"outputs"; outputs.mkdir()
            (outputs/"test.json").write_text(json.dumps([{"source":"JobG8","job_id":"2"}]))
            verify(audit,[outputs])
            (outputs/"test.json").write_text(json.dumps([{"source":"JobG8","job_id":"108457584"}]))
            with self.assertRaises(ValueError):
                verify(audit,[outputs])

    def test_valid_and_repairable_text_not_quarantined(self):
        self.assertEqual(q.affected_fields({q.core.COL["advertiser_name"]:"Café 🏢 â€‹"}),[])
        self.assertEqual(q.affected_fields({q.core.COL["advertiser_name"]:"Company â€"}),["advertiser_name"])

if __name__=="__main__":
    unittest.main()

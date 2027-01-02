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

    def test_final_output_isolates_identity_across_scopes(self):
        from unittest.mock import patch
        bad = {"job_id": "bad", "company": "Broken �"}
        good = {"job_id": "good", "company": "Clean"}
        duplicate = {"job_id": "bad", "company": "Clean"}
        reports = [{"job_id": x, "decision": "INCLUDED"} for x in ("bad", "good")]
        with patch.object(q.core, "clean_for_json", side_effect=lambda item: item):
            result = q.core.quarantine_output_encoding(
                {"a": [bad, good], "b": [duplicate, good]}, reports, 5000)
            self.assertEqual(result, {"a": [good], "b": [good]})
            self.assertEqual(reports[0]["decision"], "DROPPED")
            self.assertEqual(reports[1]["decision"], "INCLUDED")
            with self.assertRaisesRegex(ValueError, "Systemic"):
                q.core.quarantine_output_encoding(
                    {"a": [bad, {**bad, "job_id": "bad2"}]}, [], 100)

    def test_more_than_100_bad_ids_below_one_percent(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "jobg8.xlsx"
            book = Workbook()
            fields = ["job_id", *q.FIELDS]
            book.active.append([q.core.COL[f] for f in fields])
            for i in range(10200):
                row = {"job_id": str(i), "title": "Office Administrator",
                       "advertiser_name": "Broken �" if i < 101 else "Good"}
                book.active.append([row.get(f, "") for f in fields])
            book.save(source)
            self.assertEqual(q.quarantine(source, root/"raw.xlsx", root/"audit.csv"), 101)

    def test_valid_and_repairable_text_not_quarantined(self):
        self.assertEqual(q.affected_fields({q.core.COL["advertiser_name"]:"Café 🏢 â€‹"}),[])
        self.assertEqual(q.affected_fields({q.core.COL["advertiser_name"]:"Company â€"}),["advertiser_name"])

if __name__=="__main__":
    unittest.main()

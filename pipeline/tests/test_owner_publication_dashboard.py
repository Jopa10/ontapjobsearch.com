import base64
from datetime import date
from pathlib import Path
import tempfile
import unittest
from pypdf import PdfReader
from scripts.owner_publication_dashboard import parse_report, render
from scripts.send_owner_publication_dashboard import payload, RECIPIENT, SENDER

DAY=date(2026,12,22)
SHA="a"*40
REPORT=f"""# Ontap daily regional overview

Production source commit: `{SHA}`
Generated: 2026-12-22T08:20:47+00:00

## SITEWIDE RECONCILIATION
| Unique live jobs | 7 |
| Unique JobG8 jobs | 5 |
| Unique non-JobG8 jobs | 2 |

### Provider breakdown

| Provider | Unique live jobs | Jobs on 2+ slices | Extra slice placements |
|---|---:|---:|---:|
| JobG8 | 5 | 1 | 1 |
| WhatJobs | 1 | 1 | 1 |
| NHS Jobs | 1 | 0 | 0 |

## JOBG8 FEED RECEIVED
**JobG8 jobs received: 47,943** (feed date: 2026-12-22)

## PAGES
| Detail | City | Chesterfield | All roles | /chesterfield/jobs | 1 | | Yes |
| Detail | City | Altrincham | admin and office jobs | /altrincham/service-administrator-jobs | 1 | 4 | Yes |
| Detail | City | Redditch | All roles | /redditch/jobs | 1 | | Yes |

## LIVE
| Region | Service admin | Support worker | Sales advisor | Paralegal | Marketing | Finance / Accounts | HR / Recruitment | CS / Contact centre |
| Cheshire | 4 | | | | | CHECK | | |

## HEADLINE
| Live slice placements | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
"""
COUNTS={"total":7,"broad":{"/chesterfield/jobs":3,"/redditch/jobs":0},
        "dedicated":{"/altrincham/service-administrator-jobs":4},"occupations":[{"name":"Accounts Assistant","london":False,"count":1}],"london":[]}

WHATJOBS={"date":str(DAY),"raw_count":27855,"distinct_count":27000,"qualified_count":12,"within_cap_count":10}

class DashboardTest(unittest.TestCase):
    def test_feed_sizes_are_current_and_keep_published_totals(self):
        d=parse_report(REPORT,COUNTS,DAY,SHA,WHATJOBS)
        self.assertEqual((d["jobg8_feed"],d["whatjobs_feed"]),(47943,27855))
        self.assertEqual((d["jobg8"],d["whatjobs"]),(5,1))
        stale=REPORT.replace("feed date: 2026-12-22","feed date: 2026-12-21")
        d=parse_report(stale,COUNTS,DAY,SHA,{**WHATJOBS,"date":"2026-12-21"})
        self.assertIsNone(d["jobg8_feed"])
        self.assertIsNone(d["whatjobs_feed"])
        for invalid in (None, [], {**WHATJOBS,"raw_count":0},{**WHATJOBS,"within_cap_count":0}):
            self.assertIsNone(parse_report(REPORT,COUNTS,DAY,SHA,invalid)["whatjobs_feed"])
        missing=REPORT.replace("**JobG8 jobs received: 47,943** (feed date: 2026-12-22)","")
        self.assertIsNone(parse_report(missing,COUNTS,DAY,SHA)["jobg8_feed"])

    def test_distinguishes_page_absent_empty_and_broad(self):
        d=parse_report(REPORT,COUNTS,DAY,SHA)
        cities=dict(d["cities"])
        self.assertEqual(cities["Chesterfield"],[None,None,None,None,3])
        self.assertEqual(cities["Altrincham"],[4,None,None,None,None])
        self.assertEqual(cities["Redditch"],[None,None,None,None,0])
        self.assertEqual(d["regions"][0][1],[4,"CHECK",None,None])
    def test_provider_counts_are_exclusive_and_reconcile(self):
        d=parse_report(REPORT,COUNTS,DAY,SHA)
        self.assertEqual((d['total'],d['jobg8'],d['whatjobs'],d['other']),(7,5,1,1))
        no_whatjobs=REPORT.replace('| WhatJobs | 1 | 1 | 1 |\n','').replace('| NHS Jobs | 1 |','| NHS Jobs | 2 |')
        d=parse_report(no_whatjobs,COUNTS,DAY,SHA)
        self.assertEqual((d['whatjobs'],d['other']),(0,2))
        for invalid in (REPORT.replace('### Provider breakdown','### Missing breakdown'),
                        REPORT.replace('| WhatJobs | 1 |','| WhatJobs | 3 |'),
                        REPORT.replace('| WhatJobs | 1 | 1 | 1 |','| NHS Jobs | 1 | 1 | 1 |'),
                        REPORT.replace('| JobG8 | 5 |','| JobG8 | 4 |').replace('| NHS Jobs | 1 |','| NHS Jobs | 2 |')):
            with self.assertRaises(ValueError):parse_report(invalid,COUNTS,DAY,SHA)
    def test_fail_closed(self):
        for report,counts,day,sha in [(REPORT,COUNTS,DAY,"b"*40),(REPORT,COUNTS,date(2026,12,21),SHA),
            (REPORT,{**COUNTS,"total":8},DAY,SHA),(REPORT,{**COUNTS,"broad":{}},DAY,SHA)]:
            with self.assertRaises(ValueError):parse_report(report,counts,day,sha)
    def test_pdf_and_private_payload(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"Ontap-Daily-Publication-Overview-2026-12-22.pdf"
            render(parse_report(REPORT,COUNTS,DAY,SHA,WHATJOBS),path)
            pdf=PdfReader(path)
            self.assertEqual(len(pdf.pages),1)
            self.assertAlmostEqual(float(pdf.pages[0].mediabox.width),841.89,places=1)
            self.assertAlmostEqual(float(pdf.pages[0].mediabox.height),595.28,places=1)
            content=pdf.pages[0].extract_text()
            self.assertIn("Chesterfield",content)
            self.assertIn("WhatJobs",content)
            self.assertEqual(content.count("Feed size:"),2)
            self.assertIn("47,943",content)
            self.assertIn("27,855",content)
            self.assertIn("Other sources",content)
            self.assertIn("core-family regions",content)
            self.assertIn("cities / towns",content)
            body=payload(path,DAY)
            self.assertEqual(RECIPIENT,"john@ontapcreative.co.uk")
            self.assertEqual(SENDER,"jobs@ontapjobsearch.com")
            self.assertEqual(body["sender"]["email"],"jobs@ontapjobsearch.com")
            self.assertEqual(body["to"],[{"email":"john@ontapcreative.co.uk"}])
            self.assertNotIn("cc",body)
            self.assertNotIn("bcc",body)
            self.assertEqual(base64.b64decode(body["attachment"][0]["content"]),path.read_bytes())
            self.assertEqual(body["headers"],payload(path,DAY)["headers"])
if __name__=="__main__":unittest.main()

import json
from pathlib import Path
import tempfile
import unittest
from scripts import jobg8_parallel_reports as r

class ReportHandoffTest(unittest.TestCase):
    def setUp(self):
        self.receipt={"date":"2026-12-11","source_sha":"a"*40,"run_id":"123","attempt":"1","archive_sha":"b"*64,"archive_ok":True}
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        self.src=self.root/"source";self.src.mkdir()
        self.dst=self.root/"destination";self.dst.mkdir()
        self.art=self.root/"artifact"
        for name in r.FILES["coverage"]:
            (self.src/name).write_text("fixture:"+name)
        r.package("coverage",self.receipt,self.src,self.art)
    def test_same_run_exact_reports(self):
        r.accept("coverage",self.receipt,self.art,self.dst)
        for name in r.FILES["coverage"]:
            self.assertEqual((self.src/name).read_bytes(),(self.dst/name).read_bytes())
    def test_source_identity(self):
        r.validate(self.receipt,"2026-12-11","a"*40,"123","1")
        for changed in ({"run_id":"124"},{"attempt":"2"},{"source_sha":"c"*40},{"date":"2026-12-12"}):
            with self.assertRaises(ValueError):
                r.validate({**self.receipt,**changed},"2026-12-11","a"*40,"123","1")
    def test_reject_changed_archive(self):
        with self.assertRaises(ValueError):
            r.accept("coverage",{**self.receipt,"archive_sha":"c"*64},self.art,self.dst)
        self.assertEqual(list(self.dst.iterdir()),[])
    def test_reject_tampered_payload(self):
        (self.art/r.FILES["coverage"][1]).write_text("tampered")
        with self.assertRaises(ValueError):
            r.accept("coverage",self.receipt,self.art,self.dst)
        self.assertEqual(list(self.dst.iterdir()),[])
    def test_reject_unexpected_raw_file(self):
        (self.art/"jobg8.xlsx").write_text("unexpected")
        with self.assertRaises(ValueError):
            r.accept("coverage",self.receipt,self.art,self.dst)
        self.assertEqual(list(self.dst.iterdir()),[])
    def test_missing_report(self):
        (self.art/r.FILES["coverage"][0]).unlink()
        with self.assertRaises(ValueError):
            r.accept("coverage",self.receipt,self.art,self.dst)
    def test_workflow_preserves_publication_gate_and_private_transport(self):
        path=Path(__file__).parents[2]/".github/workflows/run-full-jobg8-daily-process.yml"
        s=path.read_text()
        self.assertIn("if: github.ref == 'refs/heads/main'",s)
        self.assertIn("group: jobg8-daily",s)
        reporting=path.with_name("jobg8-independent-analytical-reports.yml").read_text()
        self.assertNotIn("jobg8_parallel_reports.py restore",s)
        self.assertIn("jobg8_parallel_reports.py restore",reporting)
        self.assertIn("workflow_run:",reporting)
        self.assertIn("path: ${{ runner.temp }}/report-source/receipt.json",s)
        self.assertNotIn("path: ${{ runner.temp }}/jobg8.zip",s)
        self.assertNotIn("path: pipeline/input",s)
        self.assertNotIn("Collect and verify independent reports",s)
        self.assertNotIn("build_jobg8_category_profile",s)
        self.assertIn("build_jobg8_category_profile",reporting)
        self.assertLess(s.index("Push JobG8 commits safely"),s.index("Capture committed selection SHA for independent reporting"))
        self.assertIn("needs.run-full-jobg8-daily-process.result == 'success'",s)
if __name__=="__main__":
    unittest.main()

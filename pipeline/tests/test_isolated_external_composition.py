import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import subprocess

from scripts import isolated_external_composition as c


class SupplierIsolationTests(unittest.TestCase):
    def test_partial_supplier_failure_restores_exact_primary_and_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            output = root / "output"
            output.mkdir()
            path = output / "scope.json"
            original = b'[{"job_id":"job-1","source":"JobG8"}]'
            path.write_bytes(original)
            review = root / "review.csv"
            review.write_bytes(b"approved")
            def broken(*args, **kwargs):
                path.write_text("[]")
                review.write_bytes(b"partial")
                (output / "new.json").write_text("[]")
                raise subprocess.CalledProcessError(1, "fake")
            with patch.object(c, "OUTPUT", output), patch.object(c, "NHS_REVIEW", (review,)), patch.object(c.subprocess, "run", side_effect=broken):
                self.assertFalse(c.run_stage("nhs"))
            self.assertEqual(path.read_bytes(), original)
            self.assertEqual(review.read_bytes(), b"approved")
            self.assertFalse((output / "new.json").exists())

    def test_successful_supplier_cannot_remove_primary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "scope.json"
            original = b'[{"job_id":"job-1","source":"JobG8"}]'
            path.write_bytes(original)
            with patch.object(c, "OUTPUT", root), patch.object(c.subprocess, "run", side_effect=lambda *a, **kw: path.write_text("[]")):
                self.assertFalse(c.run_stage("teaching"))
            self.assertEqual(path.read_bytes(), original)

    def test_valid_source_output_is_retained(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "scope.json"
            rows = [{"job_id":"job-1","source":"JobG8"}]
            path.write_text(json.dumps(rows))
            new = [{"job_id":"tv-1","source":"Teaching Vacancies"}, *rows]
            with patch.object(c, "OUTPUT", root), patch.object(c.subprocess, "run", side_effect=lambda *a, **kw: path.write_text(json.dumps(new))):
                self.assertTrue(c.run_stage("teaching"))
            self.assertEqual(json.loads(path.read_text()), new)

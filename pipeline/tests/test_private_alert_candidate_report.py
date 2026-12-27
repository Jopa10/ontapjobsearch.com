import csv
import json
import tempfile
import unittest
from pathlib import Path

from scripts.private_alert_candidate_report import prepare_candidates
from scripts.published_job_daily_ledger import update_ledger, LedgerError


class PrivateAlertCandidateTests(unittest.TestCase):
    def test_matches_canonical_report_without_today_report_or_mutating_history(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            app, generated, previous = root / "app", root / "generated", root / "deployed-reports"
            app.mkdir()
            generated.mkdir()

            def job(job_id):
                return dict(job_id=job_id, title="Finance Assistant", location="Leeds",
                            region="Yorkshire - West", category="Finance / Accounts",
                            source="JobG8", apply_url="https://www.jobg8.com/Traffic.aspx?x")

            def inventory(canonical, raw, aliases):
                (app / "jobs.json").write_text(json.dumps([job(x) for x in raw]))
                (generated / "published-jobs.json").write_text(json.dumps([job(x) for x in canonical]))
                (generated / "published-job-canonical-ids.json").write_text(json.dumps(aliases))

            inventory(["known"], ["known"], {})
            history, _, _, _ = update_ledger(app, previous, "2026-12-26", canonical=True)
            original = history.read_bytes()
            inventory(["known", "new"], ["known", "new", "alias", "stale"], {"alias": "new"})
            self.assertFalse((previous / "newly-published-jobs-2026-12-27.csv").exists())
            actual = prepare_candidates(app, history, root / "private", "2026-12-27")
            self.assertEqual(history.read_bytes(), original)
            self.assertFalse((previous / "newly-published-jobs-2026-12-27.csv").exists())
            report_dir = root / "standard"
            report_dir.mkdir()
            (report_dir / history.name).write_bytes(original)
            _, expected, _, _ = update_ledger(app, report_dir, "2026-12-27", canonical=True)
            self.assertEqual(actual.read_bytes(), expected.read_bytes())
            with actual.open(newline="") as handle:
                self.assertEqual([row["job_id"] for row in csv.DictReader(handle)], ["new"])

    def test_missing_or_empty_history_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            history = root / "history.csv"
            with self.assertRaisesRegex(LedgerError, "history is missing"):
                prepare_candidates(root / "app", history, root / "private", "2026-12-27")
            history.write_text("job_id\n")
            with self.assertRaisesRegex(LedgerError, "history is empty"):
                prepare_candidates(root / "app", history, root / "private", "2026-12-27")
            self.assertFalse((root / "private").exists())


if __name__ == "__main__":
    unittest.main()

import os
import json
import tempfile
import subprocess
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import jobg8_fast_path_evidence as e
from jobg8_fast_path_guard import evaluate,receipt,state,REPORT_ONLY,NHS_REVIEW_EXPORT

class EvidenceTests(unittest.TestCase):
    def state(self, *rows):
        return {"schema_version":1,"completed_cycles":{"2026-12-11":{str(i):{"run_id":r,"completed_at":t} for i,(r,t) in enumerate(rows)}}}
    def test_latest_eligible_cycle(self):
        self.assertEqual("20",e.latest_cycle(self.state(("10","2026-12-11T08:00:00+00:00"),("20","2026-12-11T09:00:00+00:00")),"2026-12-11"))
    def test_premature_or_missing_cycle_fails(self):
        for state in (self.state(),self.state(("10","2026-12-11T02:00:00+00:00")),self.state(("10","2026-12-10T09:00:00+00:00"))):
            with self.assertRaises(ValueError):e.latest_cycle(state,"2026-12-11")
    def test_latest_recovery(self):
        s=self.state(("10","2026-12-11T08:00:00+00:00"))
        s["recovery_runs"]={"20":{"date":"2026-12-11","run_id":"20","completed_at":"2026-12-11T09:00:00+00:00"}}
        self.assertEqual("20",e.latest_cycle(s,"2026-12-11"))
    def test_run_identity(self):
        valid={"id":20,"head_branch":"main","path":e.WORKFLOW,"status":"completed","conclusion":"success","event":"workflow_dispatch","run_attempt":2}
        self.assertEqual("2",e.verify_run(valid,"20"))
        for k,v in {"id":21,"head_branch":"preview","path":"other.yml","status":"in_progress","conclusion":"failure","event":"push","run_attempt":0}.items():
            with self.subTest(k=k),self.assertRaises(ValueError):e.verify_run({**valid,k:v},"20")
    def test_manual_mode_cannot_fast_path(self):
        with patch.object(e,"command",side_effect=AssertionError("must not access external evidence")):
            self.assertFalse(e.audit(Path("."),Path("missing"),"2026-12-11","quarantine")[0])
    def test_snapshot_audit_needs_no_archive_but_requires_exact_state_and_no_actions(self):
        from datetime import datetime
        today=datetime.now(e.LONDON).date().isoformat()
        rows={"admin/a.json":[{"job_id":"1","source":"JobG8"}], "support/s.json":[]}
        expected=receipt(today,"a"*64,"20","b"*64,rows)
        plan={"review_date":today,"unresolved_policy":"withhold","actions":0,"selected":0,
              "excluded":0,"quarantined":0,"unapplied":0,"quarantined_jobs":[],
              "unapplied_jobs":[],"isolated_sources":[],"withheld_jobs":[],"withheld":0,
              "review_items":0,"publish":[{"source":"jobg8","workflow":"apply-jobg8-review-decisions.yml"}]}
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            state_path=root/e.CYCLE_STATE
            state_path.parent.mkdir(parents=True)
            state_path.write_text("{}")
            def cmd(*args,cwd=None):
                if args[:2]==("gh","api"):
                    return json.dumps({"id":20,"head_branch":"main","path":e.WORKFLOW,"status":"completed","conclusion":"success","event":"schedule","run_attempt":1})
                if args[:3]==("gh","run","download"):
                    (Path(args[-1])/"receipt.json").write_text(json.dumps(expected))
                elif "apply" in args:
                    Path(args[-1]).write_text(json.dumps(plan))
                return ""
            with patch.dict(os.environ,{"GITHUB_REPOSITORY":"test/fixture"}), patch.object(e,"latest_cycle",return_value="20"), patch.object(e,"command",side_effect=cmd), patch.object(e,"inventory",return_value=rows), patch.object(e,"state",return_value="b"*64), patch.object(e,"archive_hash",side_effect=AssertionError("archive must not be read")):
                self.assertTrue(e.audit(root,None,today,"withhold")[0])
                plan["actions"]=1
                self.assertFalse(e.audit(root,None,today,"withhold")[0])
                plan["actions"]=0
                expected["tree_digest"]="c"*64
                self.assertFalse(e.audit(root,None,today,"withhold")[0])
                self.assertFalse(e.audit(root,None,today,"quarantine")[0])

    def test_fingerprints_ignore_only_known_supplier_reports(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            def git(*args):
                subprocess.run(["git","-C",d,*args],check=True,capture_output=True)
            git("init","-q")
            git("config","user.email","test@example.com")
            git("config","user.name","Test")
            def commit(path, text):
                target=root/path
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_text(text)
                git("add","--",path)
                git("commit","-qm",path)
            commit("pipeline/scripts/selection.py","original")
            strict=state(root)
            relaxed=state(root,recompose_external=True)
            for path in REPORT_ONLY:
                commit(path,"report changed")
                self.assertEqual(strict,state(root))
                self.assertEqual(relaxed,state(root,recompose_external=True))
            commit(NHS_REVIEW_EXPORT,"NHS review refreshed")
            self.assertNotEqual(strict,state(root))
            self.assertEqual(relaxed,state(root,recompose_external=True))
            for path in ("pipeline/reviews/external/nhs-jobs-decisions.csv",
                         "pipeline/reviews/jobg8/service-admin-review.md",
                         "pipeline/reports-daily/jobg8-encoding-quarantine.csv",
                         "pipeline/output-admin-service/scope.json",
                         "pipeline/scripts/selection.py"):
                before=state(root,recompose_external=True)
                commit(path,"changed input")
                self.assertNotEqual(before,state(root,recompose_external=True))
            (root/"uncommitted.txt").write_text("unsafe")
            with self.assertRaises(ValueError):
                state(root,recompose_external=True)

    def test_nhs_export_reuse_needs_exact_archive_and_full_external_recomposition(self):
        from datetime import datetime
        today=datetime.now(e.LONDON).date().isoformat()
        rows={"admin/a.json":[{"job_id":"1","source":"JobG8"}],"support/s.json":[]}
        expected=receipt(today,"a"*64,"20","b"*64,rows)
        expected["recompose_tree_digest"]="c"*64
        plan={"review_date":today,"unresolved_policy":"withhold","actions":0,"selected":0,
              "excluded":0,"quarantined":0,"unapplied":0,"quarantined_jobs":[],
              "unapplied_jobs":[],"isolated_sources":[],"withheld_jobs":[],"withheld":0,
              "review_items":0,"publish":[{"source":"jobg8","workflow":"apply-jobg8-review-decisions.yml"}]}
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            state_path=root/e.CYCLE_STATE
            state_path.parent.mkdir(parents=True)
            state_path.write_text("{}")
            def cmd(*args,cwd=None):
                if args[:2]==("gh","api"):
                    return json.dumps({"id":20,"head_branch":"main","path":e.WORKFLOW,"status":"completed","conclusion":"success","event":"schedule","run_attempt":1})
                if args[:3]==("gh","run","download"):
                    (Path(args[-1])/"receipt.json").write_text(json.dumps(expected))
                elif "apply" in args:
                    Path(args[-1]).write_text(json.dumps(plan))
                return ""
            def fingerprint(root,*,recompose_external=False):
                return "c"*64 if recompose_external else "d"*64
            with patch.dict(os.environ,{"GITHUB_REPOSITORY":"test/fixture"}), patch.object(e,"latest_cycle",return_value="20"), patch.object(e,"command",side_effect=cmd), patch.object(e,"inventory",return_value=rows), patch.object(e,"state",side_effect=fingerprint), patch.object(e,"archive_hash",return_value="a"*64) as archive:
                self.assertFalse(e.audit(root,None,today,"withhold")[0])
                self.assertTrue(e.audit(root,root/"archive",today,"withhold")[0])
                archive.return_value="f"*64
                self.assertFalse(e.audit(root,root/"archive",today,"withhold")[0])
                archive.return_value="a"*64
                plan["actions"]=1
                self.assertFalse(e.audit(root,root/"archive",today,"withhold")[0])
                plan["actions"]=0
                expected["recompose_tree_digest"]="e"*64
                self.assertFalse(e.audit(root,root/"archive",today,"withhold")[0])

    def test_prepare_strips_only_external_rows_and_preserves_order(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            admin=root/"pipeline/output-admin-service"
            support=root/"pipeline/output-support-worker"
            admin.mkdir(parents=True); support.mkdir(parents=True)
            rows=[{"job_id":"2","source":"JobG8"},{"job_id":"3","source":"NHS Jobs"},{"job_id":"1","source":"JobG8"}]
            (admin/"a.json").write_text(json.dumps(rows))
            (support/"s.json").write_text(json.dumps([rows[0]]))
            metadata={"2":{},"1":{}}
            with patch("enrich_job_metadata.read_feed"), patch("enrich_job_metadata.metadata_by_job_id",return_value=metadata):
                self.assertTrue(e.prepare(root,root/"feed.xlsx")[0])
            self.assertEqual(json.loads((admin/"a.json").read_text()),[rows[0],rows[2]])
            self.assertEqual(json.loads((support/"s.json").read_text()),[rows[0]])
    def test_prepare_falls_back_without_writing_on_invalid_inventory(self):
        for bad in ({"job_id":"9","source":"unexpected"},{"job_id":"9","source":"NHS Jobs"}):
            with self.subTest(bad=bad), tempfile.TemporaryDirectory() as directory:
                root=Path(directory)
                admin=root/"pipeline/output-admin-service"
                support=root/"pipeline/output-support-worker"
                admin.mkdir(parents=True); support.mkdir(parents=True)
                rows=[{"job_id":"1","source":"JobG8"},{"job_id":"3","source":"NHS Jobs"}]
                (admin/"a.json").write_text(json.dumps(rows))
                (admin/"z.json").write_text(json.dumps([bad]))
                (support/"s.json").write_text(json.dumps([rows[0]]))
                before=(admin/"a.json").read_bytes()
                with patch("enrich_job_metadata.read_feed"), patch("enrich_job_metadata.metadata_by_job_id",return_value={"1":{}}):
                    self.assertFalse(e.prepare(root,root/"feed.xlsx")[0])
                self.assertEqual((admin/"a.json").read_bytes(),before)
    def test_prepare_rejects_conflicts_and_metadata_changes(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            admin=root/"pipeline/output-admin-service"
            support=root/"pipeline/output-support-worker"
            admin.mkdir(parents=True); support.mkdir(parents=True)
            rows=[{"job_id":"1","source":"JobG8"},{"job_id":"3","source":"NHS Jobs"}]
            (admin/"a.json").write_text(json.dumps(rows))
            (support/"s.json").write_text(json.dumps([rows[0]]))
            before=(admin/"a.json").read_bytes()
            def conflict(frame,*,conflicted_job_ids):
                conflicted_job_ids.add("1")
                return {}
            with patch("enrich_job_metadata.read_feed"), patch("enrich_job_metadata.metadata_by_job_id",side_effect=conflict):
                self.assertFalse(e.prepare(root,root/"feed.xlsx")[0])
            with patch("enrich_job_metadata.read_feed"), patch("enrich_job_metadata.metadata_by_job_id",return_value={"1":{"advertiser_name":"changed"}}):
                self.assertFalse(e.prepare(root,root/"feed.xlsx")[0])
            self.assertEqual((admin/"a.json").read_bytes(),before)
    def test_workflow_keeps_full_rebuild_and_deploy_guard(self):
        root=Path(__file__).parents[2]/".github/workflows"
        apply=(root/"apply-jobg8-review-decisions.yml").read_text()
        self.assertIn("Audit guarded no-op eligibility",apply)
        self.assertLess(apply.index("Verify unchanged current first-pass snapshot before AWS"),apply.index("Configure AWS credentials"))
        self.assertIn("steps.snapshot-audit.outputs.eligible != 'true'",apply)
        self.assertIn("Prepare guarded JobG8 reuse",apply)
        self.assertEqual(apply.count("steps.prepare-reuse.outputs.eligible != 'true'"),2)
        self.assertIn("steps.fast-path-audit.outputs.eligible == 'true'",apply)
        self.assertLess(apply.index("Snapshot last approved NHS state"),apply.index("Prepare guarded JobG8 reuse"))
        self.assertLess(apply.index("Prepare guarded JobG8 reuse"),apply.index("Reattach approved external-source vacancies"))
        self.assertIn("python -m scripts.isolated_external_composition nhs",apply)
        self.assertIn("--fallback-output-dir",apply)
        for step in ("Run service-admin pipeline","Run support-worker pipeline","Reattach approved external-source vacancies"):
            self.assertIn(step,apply)
        self.assertNotIn("build_jobg8_category_profile",apply)
        overview=(root/"build-daily-region-overview.yml").read_text()
        self.assertIn("Refresh final reviewed JobG8 category profile after deployment",overview)
        self.assertIn("build_jobg8_category_profile.py",overview)
        self.assertIn("ref: ${{ steps.deployed.outputs.sha }}",overview)
        self.assertIn("continue-on-error: true",overview.split("Refresh final reviewed JobG8 category profile after deployment",1)[1].split("run: |",1)[0])
        daily=(root/"run-full-jobg8-daily-process.yml").read_text()
        for flow in (apply,daily):
            refresh=flow.split("name: Refresh JobG8 exclusion list",1)[1].split("run:",1)[0]
            self.assertIn("continue-on-error: true",refresh)
        self.assertLess(daily.index("Capture first selection receipt"),daily.index("Push JobG8 commits safely"))
        self.assertLess(daily.index("Push JobG8 commits safely"),daily.index("Upload metadata-only first selection receipt"))
        self.assertIn("path: ${{ runner.temp }}/fast-path-receipt/receipt.json",daily)
        publish=(root/"apply-publish-ontap-daily-review.yml").read_text()
        self.assertLess(publish.index('dispatch_one "production deployment"'),publish.index('gh workflow run send-private-cpc-job-alerts.yml'))
if __name__=="__main__":
    unittest.main()

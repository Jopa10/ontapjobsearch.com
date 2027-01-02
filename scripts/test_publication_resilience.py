"""Read-only regression invariants for the publication/reporting boundary."""
import pathlib
import re
import subprocess
import unittest
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / ".github/workflows"

def workflow(name):
    return yaml.safe_load((WORKFLOWS / name).read_text())

def steps(name, job):
    return workflow(name)["jobs"][job]["steps"]

def by_name(rows, name):
    return next(s for s in rows if s.get("name") == name)

class PublicationResilience(unittest.TestCase):
    def test_jobg8_independent_analytics(self):
        core=workflow("run-full-jobg8-daily-process.yml")
        self.assertNotIn("independent-reports", core["jobs"])
        rows=core["jobs"]["run-full-jobg8-daily-process"]["steps"]
        commands="\n".join(s.get("run","") for s in rows)
        for analytics in ("report_jobg8_potential_duplicates","assess_daily_family_coverage","build_jobg8_category_profile","jobg8_parallel_reports.py collect"):
            self.assertNotIn(analytics,commands)
        for essential in ("Validate JobG8 feed health","Commit JobG8 daily output","Push JobG8 commits safely"):
            self.assertFalse(by_name(rows,essential).get("continue-on-error",False))
        self.assertTrue(by_name(rows,"Upload committed selection identity for independent reporting")["continue-on-error"])
        self.assertIn("Restore exact private feed", [s.get("name") for s in steps("jobg8-independent-analytical-reports.yml","reports")])

    def test_atomic_verified_pages_and_exact_sha_handoff(self):
        rows=steps("publish-verified-pages.yml","publish-verified-pages")
        commits=[s for s in rows if "git commit -m" in s.get("run","")]
        self.assertEqual(len(commits),1)
        self.assertIn("app/_city-pages",commits[0]["run"])
        self.assertIn("config/job-page-status.ts",commits[0]["run"])
        self.assertNotIn("pipeline/reports-daily/",commits[0]["run"])
        self.assertIn("git rebase origin/main",commits[0]["run"])
        self.assertFalse(commits[0].get("continue-on-error",False))
        self.assertEqual(by_name(rows,"Upload immutable verified page package identity")["with"]["name"],"verified-pages-sha")
        for name in ("Build private live-job source report","Build daily newly-published job ledger","Record city opportunity pipeline history"):
            self.assertNotIn(name,[s.get("name") for s in rows])
            by_name(steps("verified-publication-analytical-reports.yml","reports"),name)
        orchestrator=(WORKFLOWS/"apply-publish-ontap-daily-review.yml").read_text()
        self.assertIn('expected_sha=$verified_pages_sha',orchestrator)
        self.assertLess(orchestrator.index('dispatch_one "production deployment"'),orchestrator.index("gh workflow run verified-publication-analytical-reports.yml"))
        self.assertIn("if ! wait_for_dispatched_run verified-publication-analytical-reports.yml",orchestrator)

    def test_fallback_requires_authorization_and_sha_not_neon_dependencies(self):
        rows=steps("publish-production-from-neon.yml","publish-production-from-neon")
        for name in ("Install Neon harness dependencies","Install publisher build dependency","Test verified guard removal reconciliation"):
            self.assertTrue(by_name(rows,name)["continue-on-error"])
        source=by_name(rows,"Prepare a reference from the already-published GitHub inventories")
        for dep in ("neon_deps","python_deps","neon_tests"):
            self.assertIn(f"steps.{dep}.outcome == 'success'",source["if"])
        fallback=by_name(rows,"Deploy the committed GitHub-file build if Neon publish did not verify")
        for dep in ("authorized","expected","node","python"):
            self.assertIn(f"steps.{dep}.outcome == 'success'",fallback["if"])
        self.assertNotIn("neon_deps",fallback["if"])
        self.assertIn('git reset --hard "$EXPECTED_SHA"',fallback["run"])
        self.assertIn('if [ "$live_sha" = "$EXPECTED_SHA" ]',fallback["run"])

    def test_review_email_does_not_gate_publication(self):
        rows=steps("ontap-daily-review.yml","build-review")
        names=[s.get("name") for s in rows]
        self.assertLess(names.index("Start automatic publish after verified morning cycle"),names.index("Email daily review"))
        self.assertTrue(by_name(rows,"Email daily review")["continue-on-error"])
        self.assertIn("always()",by_name(rows,"Start automatic publish after verified morning cycle")["if"])
        self.assertIn("steps.cycle.outcome == 'success'",by_name(rows,"Start automatic publish after verified morning cycle")["if"])
        orchestrator=(WORKFLOWS/"apply-publish-ontap-daily-review.yml").read_text()
        self.assertNotIn("Commit reconciled master review",orchestrator)
        self.assertIn('--input "$RUNNER_TEMP/reconciled-master-review.md"',orchestrator)
        self.assertLess(orchestrator.index("gh workflow run google-indexing-api.yml"),orchestrator.index("if ! wait_for_dispatched_run verified-publication-analytical-reports.yml"))

    def test_report_consumers_require_same_cycle(self):
        w=(WORKFLOWS/"build-daily-region-overview.yml").read_text()
        helper=(ROOT/"pipeline/scripts/verify_overview_production.py").read_text()
        self.assertIn("expected=latest_cycle",w)
        self.assertIn('--wait-analytics "$date" "$expected"',w)
        self.assertIn("receipt.get('date') == date and receipt.get('run_id') == run_id",helper)
        self.assertIn('git show "$report_revision:$path"',w)
        self.assertIn("jobg8-analytical-source.json",w)
        self.assertIn('jobg8-analytical-source.json',helper)
        self.assertIn('timeout-minutes: 12',w)
        owner=workflow("build-daily-region-overview.yml")["jobs"]["owner-publication-dashboard"]
        self.assertEqual(owner["needs"],"build-overview")
        self.assertTrue(owner["continue-on-error"])
        self.assertIn("github.event_name == 'schedule'",owner["if"])
        gate=by_name(owner["steps"],"Verify current morning receipt and reserve only unsent dates")["run"]
        self.assertIn("verified-production-sha",gate)
        self.assertIn("needs_rebuild(sha, report)",gate)
        self.assertIn('if [ "$prior" != 0 ]',gate)

    def test_shell_syntax(self):
        relevant=["run-full-jobg8-daily-process.yml","jobg8-independent-analytical-reports.yml","publish-verified-pages.yml","verified-publication-analytical-reports.yml","publish-production-from-neon.yml","deploy-vercel-after-publish.yml","ontap-daily-review.yml","apply-publish-ontap-daily-review.yml","build-daily-region-overview.yml"]
        for name in relevant:
            for job in workflow(name)["jobs"].values():
                for step in job.get("steps",[]):
                    if "run" not in step: continue
                    script=re.sub(r"\$\{\{.*?\}\}","placeholder",step["run"],flags=re.S)
                    result=subprocess.run(["bash","-n"],input=script,text=True,capture_output=True)
                    self.assertEqual(result.returncode,0,(name,step.get("name"),result.stderr))

if __name__=="__main__":
    unittest.main()

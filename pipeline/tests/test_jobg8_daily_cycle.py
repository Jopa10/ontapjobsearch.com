import json
import subprocess
import sys
from pathlib import Path
import tempfile
import unittest
from datetime import datetime
from zoneinfo import ZoneInfo

from scripts import jobg8_daily_cycle as cycle


class JobG8DailyCycleTests(unittest.TestCase):
    def test_scheduled_runs_resolve_from_their_cron_expression(self):
        now = datetime(2026, 9, 1, 15, 0, tzinfo=ZoneInfo("Europe/London"))
        self.assertEqual(cycle.resolve_cycle("schedule", "45 7 * * *", "auto", now), "morning")
        self.assertEqual(cycle.resolve_cycle("schedule", "30 7 * * *", "auto", now), "morning")
        self.assertEqual(cycle.resolve_cycle("schedule", "30 15 * * *", "auto", now), "evening")

    def test_external_request_uses_its_explicit_cycle(self):
        now = datetime(2026, 9, 1, 8, 35, tzinfo=ZoneInfo("Europe/London"))
        self.assertEqual(cycle.resolve_cycle("workflow_dispatch", "", "morning", now), "morning")
        self.assertEqual(cycle.resolve_cycle("workflow_dispatch", "", "evening", now), "evening")
        self.assertEqual(cycle.resolve_cycle("workflow_dispatch", "", "changeover", now), "changeover")

    def test_completed_cycle_is_skipped_and_next_cycle_is_not(self):
        now = datetime(2026, 9, 1, 8, 35, tzinfo=ZoneInfo("Europe/London"))
        state = {"schema_version": 1, "completed_cycles": {}}
        cycle.mark_completed(state, "2026-09-01", "morning", "123", now)
        self.assertTrue(cycle.completed(state, "2026-09-01", "morning"))
        self.assertFalse(cycle.completed(state, "2026-09-01", "evening"))
        cycle.mark_completed(state, "2026-09-01", "changeover", "456", now)
        self.assertTrue(cycle.completed(state, "2026-09-01", "evening"))
        self.assertTrue(cycle.completed(state, "2026-09-01", "morning"))

    def test_marker_state_is_small_and_valid_json(self):
        state = {"schema_version": 1, "completed_cycles": {}}
        for day in ("2026-08-30", "2026-08-31", "2026-09-01"):
            cycle.mark_completed(
                state, day, "morning", "123", datetime.fromisoformat(f"{day}T08:35:00+01:00")
            )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            cycle.write_state(path, state)
            self.assertEqual(json.loads(path.read_text())["completed_cycles"].keys(), {"2026-08-31", "2026-09-01"})



    def test_manual_recoveries_require_reason_and_preserve_normal_cycles(self):
        script = Path(cycle.__file__).resolve()
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            state = {"schema_version": 1, "completed_cycles": {}}
            now = datetime.fromisoformat("2026-09-01T10:00:00+01:00")
            cycle.mark_completed(state, "2026-09-01", "morning", "morning-run", now)
            cycle.mark_completed(state, "2026-09-01", "changeover", "changeover-run", now)
            cycle.write_state(path, state)
            base = [sys.executable, str(script), "check", "--event-name", "workflow_dispatch",
                    "--requested-cycle", "recovery", "--state", str(path),
                    "--now", now.isoformat(), "--actor", "owner"]
            missing = subprocess.run(base + ["--run-id", "1"], capture_output=True, text=True)
            self.assertNotEqual(missing.returncode, 0)
            for run_id in ("1", "2", "3"):
                args = base + ["--run-id", run_id, "--recovery-reason", "Generate new LIVE slices"]
                check = subprocess.run(args, capture_output=True, text=True, check=True)
                self.assertIn("should_run=true", check.stdout)
                args[2] = "mark"
                subprocess.run(args, capture_output=True, text=True, check=True)
                args[2] = "check"
                retry = subprocess.run(args, capture_output=True, text=True, check=True)
                self.assertIn("should_run=false", retry.stdout)
            saved = json.loads(path.read_text())
            self.assertEqual(saved["completed_cycles"], state["completed_cycles"])
            self.assertEqual(set(saved["recovery_runs"]), {"1", "2", "3"})
            self.assertEqual(saved["recovery_runs"]["3"]["actor"], "owner")
            self.assertEqual(saved["recovery_runs"]["3"]["reason"], "Generate new LIVE slices")
            self.assertTrue(cycle.completed(saved, "2026-09-01", "evening"))

    def test_recovery_cannot_be_requested_by_other_events(self):
        now = datetime.fromisoformat("2026-09-01T10:00:00+01:00")
        with self.assertRaises(ValueError):
            cycle.resolve_cycle("push", "", "recovery", now)
        self.assertEqual(cycle.resolve_cycle("schedule", "30 7 * * *", "recovery", now), "morning")

    def test_uk_clock_guards_winter_summer_and_backup(self):
        for stamp, allowed in [
            ("2026-12-11T00:29:03+00:00", False),
            ("2026-12-11T07:29:59+00:00", False),
            ("2026-12-11T07:30:00+00:00", True),
            ("2026-12-11T07:31:00+00:00", True),
            ("2026-07-11T06:29:59+00:00", False),
            ("2026-07-11T06:30:00+00:00", True),
        ]:
            self.assertEqual(cycle.morning_time_allowed(cycle.london_now(stamp)), allowed, stamp)

    def test_premature_check_and_marker_do_not_poison_backup(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            args = [sys.executable, str(Path(cycle.__file__).resolve()), "check",
                    "--event-name", "schedule", "--schedule", "30 7 * * *",
                    "--state", str(path), "--run-id", "early",
                    "--now", "2026-12-11T00:29:03+00:00"]
            early = subprocess.run(args, capture_output=True, text=True, check=True)
            self.assertIn("should_run=false", early.stdout)
            args[2] = "mark"
            self.assertNotEqual(subprocess.run(args, capture_output=True).returncode, 0)
            self.assertFalse(path.exists())
            state = {"schema_version": 1, "completed_cycles": {}}
            cycle.mark_completed(state, "2026-12-11", "morning", "old", cycle.london_now("2026-12-11T01:35:00+00:00"))
            cycle.write_state(path, state)
            backup = [sys.executable, str(Path(cycle.__file__).resolve()), "check",
                      "--event-name", "workflow_dispatch", "--requested-cycle", "morning",
                      "--state", str(path), "--now", "2026-12-11T07:31:00+00:00"]
            self.assertIn("should_run=true", subprocess.run(backup, capture_output=True, text=True, check=True).stdout)
            cycle.mark_completed(state, "2026-12-11", "morning", "valid", cycle.london_now("2026-12-11T08:35:00+00:00"))
            cycle.write_state(path, state)
            self.assertIn("should_run=false", subprocess.run(backup, capture_output=True, text=True, check=True).stdout)

    def test_alerts_reject_overnight_receipt_even_after_cutoff(self):
        run = {"name": "Deploy Ontap production after publish", "headBranch": "main",
               "status": "completed", "conclusion": "success", "createdAt": "2026-12-11T02:21:51Z"}
        now = cycle.london_now("2026-12-11T09:00:00+00:00")
        self.assertFalse(cycle.eligible_deployment(run, now))
        run["createdAt"] = "2026-12-10T08:00:00Z"
        self.assertFalse(cycle.eligible_deployment(run, now))
        run["createdAt"] = "2026-12-11T08:00:00Z"
        self.assertTrue(cycle.eligible_deployment(run, now))
        run["conclusion"] = "failure"
        self.assertFalse(cycle.eligible_deployment(run, now))
        run.update(conclusion="success", createdAt="2026-07-11T06:30:00Z")
        self.assertTrue(cycle.eligible_deployment(run, cycle.london_now("2026-07-11T07:00:00Z")))
        run["createdAt"] = "2026-07-11T06:29:59Z"
        self.assertFalse(cycle.eligible_deployment(run, cycle.london_now("2026-07-11T07:00:00Z")))

    def test_external_primary_and_github_backup_boundary(self):
        for utc_start in ("2026-12-11T07:", "2026-07-11T06:"):
            for minute, primary, backup in (("29:59", False, False),
                                             ("30:00", True, False),
                                             ("44:59", True, False),
                                             ("45:00", True, True)):
                now = cycle.london_now(utc_start + minute + "+00:00")
                self.assertEqual(cycle.cycle_time_allowed("workflow_dispatch", "morning", now), primary)
                self.assertEqual(cycle.cycle_time_allowed("schedule", "morning", now), backup)

    def test_backup_runs_only_if_primary_incomplete(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "state.json"
            args = [sys.executable, str(Path(cycle.__file__).resolve()), "check",
                    "--event-name", "schedule", "--schedule", "45 7 * * *",
                    "--state", str(path), "--now", "2026-12-12T07:45:00+00:00"]
            result = subprocess.run(args, capture_output=True, text=True, check=True)
            self.assertIn("should_run=true", result.stdout)
            state = {"schema_version": 1, "completed_cycles": {}}
            cycle.mark_completed(state, "2026-12-12", "morning", "external-primary",
                                 cycle.london_now("2026-12-12T07:44:00+00:00"))
            cycle.write_state(path, state)
            result = subprocess.run(args, capture_output=True, text=True, check=True)
            self.assertIn("should_run=false", result.stdout)

    def test_only_latest_valid_recovery_can_gate_publication(self):
        day = "2026-12-19"
        now = cycle.london_now(day + "T14:00:00+00:00")
        state = {"schema_version": 1, "completed_cycles": {}, "recovery_runs": {}}
        cycle.mark_completed(state, day, "morning", "100", cycle.london_now(day + "T08:00:00+00:00"))
        self.assertEqual(cycle.latest_recovery_run(state, now), "")
        state["recovery_runs"]["101"] = {"date": day, "run_id": "101", "actor": "owner", "reason": "Correct selection", "completed_at": day + "T12:00:00+00:00"}
        self.assertEqual(cycle.latest_recovery_run(state, now), "101")
        cycle.mark_completed(state, day, "evening", "102", cycle.london_now(day + "T13:00:00+00:00"))
        self.assertEqual(cycle.latest_recovery_run(state, now), "")
        self.assertEqual(cycle.latest_recovery_run(state, cycle.london_now("2026-12-20T08:00:00+00:00")), "")

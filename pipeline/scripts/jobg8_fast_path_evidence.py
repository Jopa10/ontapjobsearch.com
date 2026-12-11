"""Production fast-path evidence collection, audit-only until integration verified.

The full selection remains mandatory. Capture only checksums and identifiers,
never raw feed bytes or unpublished vacancy content in GitHub artifacts.
"""
from __future__ import annotations

import argparse
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
from zoneinfo import ZoneInfo

from jobg8_fast_path_guard import evaluate, inventory, receipt, state

LONDON = ZoneInfo("Europe/London")
CYCLE_STATE = "pipeline/reports-daily/jobg8-daily-cycle-state.json"
WORKFLOW = ".github/workflows/run-full-jobg8-daily-process.yml"

def archive_hash(path: Path) -> str:
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()

def latest_cycle(cycle_state: dict, date: str) -> str:
    if cycle_state.get("schema_version") != 1:
        raise ValueError("unrecognised cycle state")
    rows = list(cycle_state["completed_cycles"].get(date, {}).values())
    rows += [r for r in cycle_state.get("recovery_runs", {}).values() if r["date"] == date]
    valid = []
    for row in rows:
        at = datetime.fromisoformat(row["completed_at"])
        if at.tzinfo is None:
            raise ValueError("cycle completion has no timezone")
        local = at.astimezone(LONDON)
        if local.date().isoformat() != date or (local.hour, local.minute) < (7, 30):
            raise ValueError("cycle completion not eligible")
        run_id = str(row["run_id"])
        if not re.fullmatch(r"[0-9]+", run_id):
            raise ValueError("invalid run ID")
        valid.append((local, run_id))
    if not valid:
        raise ValueError("no eligible completed cycle")
    if len({run for stamp, run in valid if stamp == max(valid)[0]}) != 1:
        raise ValueError("ambiguous latest cycle")
    return max(valid)[1]

def verify_run(run: dict, run_id: str) -> str:
    if (
        str(run.get("id")) != run_id or run.get("head_branch") != "main"
        or run.get("path") != WORKFLOW or run.get("status") != "completed"
        or run.get("conclusion") != "success"
        or run.get("event") not in {"workflow_dispatch", "schedule"}
    ):
        raise ValueError("source run is not a successful main daily selection")
    attempt = str(run.get("run_attempt"))
    if not re.fullmatch(r"[1-9][0-9]*", attempt):
        raise ValueError("invalid run attempt")
    return attempt

def command(*args: str, cwd: Path | None = None) -> str:
    p = subprocess.run(args, cwd=cwd, check=True, capture_output=True, text=True, timeout=120)
    return p.stdout

def capture(root: Path, archive: Path, date: str, target: Path) -> None:
    # This is a fresh local worktree at the exact committed first-pass state,
    # before any rebase. Uncommitted generated reports cannot enter the receipt.
    if latest_cycle(json.loads((root/CYCLE_STATE).read_text()), date) != os.environ["GITHUB_RUN_ID"]:
        raise ValueError("first snapshot does not belong to the current completed cycle")
    rows = inventory(root)
    result = receipt(date, archive_hash(archive), os.environ["GITHUB_RUN_ID"], state(root), rows)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, sort_keys=True) + "\n")

def audit(root: Path, archive: Path, date: str, policy: str) -> tuple[bool, str]:
    if policy != "withhold":
        return False, "manual or untrusted review mode"
    if date != datetime.now(LONDON).date().isoformat():
        return False, "review date is not today in the UK"
    run_id = latest_cycle(json.loads((root/CYCLE_STATE).read_text()), date)
    run = json.loads(command("gh", "api", f"repos/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{run_id}", cwd=root))
    attempt = verify_run(run, run_id)
    with tempfile.TemporaryDirectory(prefix="jobg8-fast-path-") as temp:
        folder = Path(temp)
        command("gh", "run", "download", run_id, "--name",
                f"jobg8-fast-path-receipt-{attempt}", "--dir", str(folder), cwd=root)
        if {p.name for p in folder.iterdir()} != {"receipt.json"}:
            return False, "unexpected receipt artifact content"
        expected = json.loads((folder/"receipt.json").read_text())
        plan_path = folder/"plan.json"
        # Read the live master plan, not a caller-provided claim of zero edits.
        command("python", "-m", "review_hub.master_review", "apply",
                "--require-complete", "--unresolved-policy", "withhold",
                "--plan", str(plan_path), cwd=root/"pipeline")
        rows = inventory(root)
        current = receipt(date, archive_hash(archive), run_id, state(root), rows)
        return evaluate(expected, current, json.loads(plan_path.read_text()), rows)

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("capture", "audit"))
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--date", required=True)
    p.add_argument("--target", type=Path)
    p.add_argument("--policy", default="quarantine")
    a = p.parse_args()
    try:
        if a.mode == "capture":
            capture(a.root.resolve(), a.archive, a.date, a.target)
            print("Captured first selection metadata-only receipt")
        else:
            eligible, reason = audit(a.root.resolve(), a.archive, a.date, a.policy)
            print(f"Fast path audit: eligible={str(eligible).lower()}; {reason}")
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError) as e:
        if a.mode == "capture":
            raise SystemExit("First selection receipt unavailable; full review rebuild required")
        print(f"Fast path audit: eligible=false; evidence unavailable ({type(e).__name__})")
    if a.mode == "audit":
        # Intentional release gate: do not skip until the full combined replay
        # and external-source recomposition are independently verified.
        print("Audit-only: executing original full review rebuild")

if __name__ == "__main__":
    main()

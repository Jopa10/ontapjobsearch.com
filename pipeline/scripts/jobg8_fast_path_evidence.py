"""Production fast-path evidence collection and guarded JobG8 reuse.

Capture only checksums and identifiers,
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
import shutil
import subprocess
import tempfile
from zoneinfo import ZoneInfo

from jobg8_fast_path_guard import MASTER, evaluate, inventory, receipt, state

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
    # This second fingerprint is valid only for archive-backed reuse, which
    # strips external inventory and mandatorily recomposes it before commit.
    result["recompose_tree_digest"] = state(root, recompose_external=True)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(result, sort_keys=True) + "\n")

def audit(root: Path, archive: Path | None, date: str, policy: str) -> tuple[bool, str]:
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
        recompose_digest = expected.pop("recompose_tree_digest", None)
        recompose = archive is not None and recompose_digest is not None
        if recompose:
            expected["tree_digest"] = recompose_digest
        plan_path = folder/"plan.json"
        # Read the live master plan, not a caller-provided claim of zero edits.
        # Both modes use current source reports, preserving existing human
        # edits via the same fingerprint reconciliation as the orchestrator.
        master = folder / "review.md"
        if (root / MASTER).is_file():
            shutil.copy2(root / MASTER, master)
        command("python", "-m", "review_hub.master_review", "build",
                "--output", str(master), cwd=root/"pipeline")
        args = ["--input", str(master)]
        command("python", "-m", "review_hub.master_review", "apply",
                *args, "--require-complete", "--unresolved-policy", "withhold",
                "--plan", str(plan_path), cwd=root/"pipeline")
        rows = inventory(root)
        # The snapshot-only path trusts the checksum produced by the successful
        # exact latest first-pass run, not a new download or arbitrary caller.
        source_hash = archive_hash(archive) if archive is not None else expected["archive_sha"]
        current_tree = state(root, recompose_external=True) if recompose else state(root)
        current = receipt(date, source_hash, run_id, current_tree, rows)
        return evaluate(expected, current, json.loads(plan_path.read_text()), rows)

def prepare(root: Path, workbook: Path) -> tuple[bool, str]:
    """Remove only known external rows before normal recomposition.

    Validate all files before modifying any. An I/O failure during writing
    aborts the review job, so a partial preparation cannot be committed.
    """
    from enrich_job_metadata import read_feed, metadata_by_job_id, enrich_rows

    try:
        conflicts: set[str] = set()
        metadata = metadata_by_job_id(read_feed(workbook), conflicted_job_ids=conflicts)
        if conflicts:
            return False, "conflicting feed metadata requires full selection"
        rows = inventory(root)
        changes = []
        allowed = {"JobG8", "NEJobs", "VONNE", "Teaching Vacancies", "NHS Jobs"}
        for key, payload in rows.items():
            group, name = key.split("/", 1)
            if any(r["source"] not in allowed for r in payload):
                return False, "unknown source requires full selection"
            if group != "admin" and any(r["source"] != "JobG8" for r in payload):
                return False, "unexpected external support-worker source"
            base = [r for r in payload if r["source"] == "JobG8"]
            if payload and not base:
                return False, "external-only scope requires full selection"
            enriched, changed, missing = enrich_rows(base, metadata)
            if changed or missing or enriched != base:
                return False, "JobG8 metadata is not identical to validated feed"
            if base != payload:
                changes.append((root/"pipeline"/"output-admin-service"/name, base))
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, AttributeError):
        return False, "could not verify reusable inventory"
    # Each individual replacement is atomic; any write error is fatal.
    for target, base in changes:
        with tempfile.NamedTemporaryFile(mode="w",encoding="utf-8",dir=target.parent,delete=False) as handle:
            temp = Path(handle.name)
            try:
                json.dump(base,handle,ensure_ascii=False,indent=2)
                handle.write("\n")
                handle.flush()
                os.fsync(handle.fileno())
            except BaseException:
                temp.unlink(missing_ok=True)
                raise
        try:
            temp.replace(target)
        finally:
            temp.unlink(missing_ok=True)
    return True, "unchanged JobG8 inventory prepared; normal external composition remains mandatory"


def emit_eligibility(eligible: bool) -> None:
    if os.environ.get("GITHUB_OUTPUT"):
        with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as handle:
            handle.write(f"eligible={str(eligible).lower()}\n")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("capture", "audit", "audit-snapshot", "prepare"))
    p.add_argument("--root", type=Path, default=Path("."))
    p.add_argument("--archive", type=Path)
    p.add_argument("--date")
    p.add_argument("--workbook", type=Path)
    p.add_argument("--target", type=Path)
    p.add_argument("--policy", default="quarantine")
    a = p.parse_args()
    if a.mode == "prepare":
        if a.workbook is None:
            p.error("--workbook required")
        eligible, reason = prepare(a.root.resolve(), a.workbook)
        print(f"Fast path preparation: eligible={str(eligible).lower()}; {reason}")
        emit_eligibility(eligible)
        return
    if a.date is None or (a.mode != "audit-snapshot" and a.archive is None):
        p.error("--date and, except for snapshot audit, --archive required")
    try:
        if a.mode == "capture":
            capture(a.root.resolve(), a.archive, a.date, a.target)
            print("Captured first selection metadata-only receipt")
        else:
            eligible, reason = audit(a.root.resolve(), None if a.mode == "audit-snapshot" else a.archive, a.date, a.policy)
            print(f"Fast path audit: eligible={str(eligible).lower()}; {reason}")
            emit_eligibility(eligible)
    except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.SubprocessError) as e:
        if a.mode == "capture":
            raise SystemExit("First selection receipt unavailable; full review rebuild required")
        print(f"Fast path audit: eligible=false; evidence unavailable ({type(e).__name__})")
        emit_eligibility(False)

if __name__ == "__main__":
    main()

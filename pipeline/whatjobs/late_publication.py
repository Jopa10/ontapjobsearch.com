"""Conservative eligibility for supplementing an already verified same-day site."""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
import subprocess
from zoneinfo import ZoneInfo
import os
import re


def eligible(receipt, scopes, today):
    """A late receipt cannot replace a previously published supplier cohort."""
    if receipt.get("date") != today or receipt.get("recoveryRunId"):
        return False, "not an ordinary current-day receipt"
    records = receipt.get("records")
    if not isinstance(records, list) or not records:
        return False, "no additional vacancies"
    existing = {scope: {row["job_id"] for row in rows if row["source"] == "WhatJobs"} for scope, rows in scopes.items()}
    intended = {scope: set() for scope in scopes}
    for record in records:
        for scope in record["scopes"]:
            if scope not in intended:
                return False, "unknown scope"
            intended[scope].add(record["publicId"])
    if existing == intended:
        return False, "already published exact WhatJobs identities"
    if any(existing.values()):
        return False, "a different WhatJobs cohort is already published"
    return True, "current primary has no WhatJobs cohort"


def command(*args):
    return subprocess.check_output(args, text=True).strip()


def main():
    import argparse
    from scripts.jobg8_daily_cycle import DEFAULT_STATE_PATH, load_state, london_now, latest_recovery_run
    from scripts.verify_overview_production import resolve
    from whatjobs.apply_trial import read, check_package, ROOT, configured
    from scripts.publication_guard_removals import verified_guard_removals
    from whatjobs.trial_policy import parse_publication_limit

    p = argparse.ArgumentParser()
    p.add_argument("--receipt", type=Path, required=True)
    p.add_argument("--limit", type=parse_publication_limit, required=True)
    p.add_argument("--deployment-receipt", type=Path, required=True)
    p.add_argument("--deployment-created", required=True)
    args = p.parse_args()
    now = datetime.now(ZoneInfo("Europe/London"))
    day = now.date().isoformat()
    state = load_state(DEFAULT_STATE_PATH)
    cycles = list(state["completed_cycles"].get(day, {}).values())
    if not cycles or latest_recovery_run(state, london_now()):
        print("Late stage skipped: no ordinary current daily cycle or manual recovery owns it")
        return
    latest = max(datetime.fromisoformat(row["completed_at"]) for row in cycles)
    deployed = datetime.fromisoformat(args.deployment_created.replace("Z","+00:00"))
    if deployed.astimezone(now.tzinfo).date() != now.date() or deployed < latest:
        print("Late stage skipped: no verified deployment after latest current cycle")
        return
    # The receipt must still correspond to the currently live version.
    live = resolve(args.deployment_receipt)
    assert re.fullmatch(r"[0-9a-f]{40}", live)
    changed = command("git", "diff", "--name-only", live, "HEAD").splitlines()
    allowed = ("pipeline/reports/", "pipeline/reports-daily/", "pipeline/reviews/daily/")
    if any(not name.startswith(allowed) for name in changed):
        print("Late stage skipped: primary publication or code changed since verified deployment")
        return
    receipt = json.loads(args.receipt.read_text())
    mappings = {f"{m.category}:{m.region}": m for m in configured.core.MAPPINGS}
    scopes = {scope: read(ROOT / m.destination) for scope, m in mappings.items()}
    ok, reason = eligible(receipt, scopes, day)
    if not ok:
        print("Late stage skipped:", reason)
        return
    primary = {s["scope"]: s["jobg8_ids"] for s in receipt["primaryScopes"]}
    removals = {}
    for scope, m in mappings.items():
        ids = {r["job_id"] for r in scopes[scope] if r["source"] == "JobG8"}
        if set(primary.get(scope, ())) - ids:
            removals[scope] = verified_guard_removals(ROOT / m.source, ids)
    check_package(receipt, scopes, today=now.date(), limit=args.limit, verified_removals=removals)
    with open(os.environ["GITHUB_OUTPUT"], "a") as handle:
        handle.write("eligible=true\n")
        handle.write(f"live_sha={live}\n")
    print("Late stage eligible: exact current primary, fresh verified deployment, no incumbent WhatJobs")


if __name__ == "__main__":
    main()

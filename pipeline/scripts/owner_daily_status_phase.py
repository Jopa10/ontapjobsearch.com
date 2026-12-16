"""Decide whether a daily status checkpoint is eligible in actual UK time."""
from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


def checkpoint(event: str, schedule: str, trigger: str, now: datetime) -> tuple[bool, bool]:
    """Return (skip, require_publish); never trust the cron label alone."""
    local = now.astimezone(ZoneInfo("Europe/London"))
    hhmm = local.hour * 100 + local.minute
    if event == "schedule":
        if schedule == "15 9 * * *":
            return hhmm < 915, hhmm >= 1215
        if schedule == "15 12 * * *":
            return hhmm < 1215, hhmm >= 1215
        # Unknown scheduled checks must not assert premature publication.
        return True, False
    if event == "workflow_run":
        if trigger == "Deploy Ontap production after publish":
            return False, True
        return hhmm < 730, hhmm >= 1215
    return False, hhmm >= 1215


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--event-name", required=True)
    parser.add_argument("--event-schedule", default="")
    parser.add_argument("--trigger-workflow", default="")
    parser.add_argument("--github-output", type=Path, required=True)
    args = parser.parse_args()
    now = datetime.now(ZoneInfo("Europe/London"))
    skip, require_publish = checkpoint(
        args.event_name, args.event_schedule, args.trigger_workflow, now,
    )
    if skip:
        print(f"::notice::Premature status checkpoint skipped (UK time {now:%H:%M}).")
    with args.github_output.open("a", encoding="utf-8") as output:
        output.write(f"skip={str(skip).lower()}\n")
        output.write(f"require_publish={str(require_publish).lower()}\n")


if __name__ == "__main__":
    main()

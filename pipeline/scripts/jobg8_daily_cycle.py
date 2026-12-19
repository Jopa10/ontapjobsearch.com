"""Resolve and persist idempotent JobG8 refresh cycles per UK day."""
from __future__ import annotations

import argparse
import json
from datetime import datetime, time
from pathlib import Path
from zoneinfo import ZoneInfo


LONDON = ZoneInfo("Europe/London")
CYCLES = {"morning", "evening", "changeover"}
# Retain the former cron label for delayed events created before the change.
SCHEDULE_CYCLES = {"45 7 * * *": "morning", "30 7 * * *": "morning", "30 15 * * *": "evening"}
DEFAULT_STATE_PATH = Path("pipeline/reports-daily/jobg8-daily-cycle-state.json")


def london_now(value: str | None = None) -> datetime:
    if value:
        parsed = datetime.fromisoformat(value)
        if parsed.tzinfo is None:
            raise ValueError("--now must include a timezone offset")
        return parsed.astimezone(LONDON)
    return datetime.now(LONDON)


def resolve_cycle(event_name: str, schedule: str, requested_cycle: str, now: datetime) -> str:
    if event_name == "schedule":
        try:
            return SCHEDULE_CYCLES[schedule]
        except KeyError as error:
            raise ValueError(f"unknown JobG8 schedule: {schedule!r}") from error
    if requested_cycle == "recovery" and event_name == "workflow_dispatch":
        return "recovery"
    if requested_cycle in CYCLES:
        return requested_cycle
    if requested_cycle != "auto":
        raise ValueError(f"unknown requested cycle: {requested_cycle!r}")
    return "morning" if now.hour < 12 else "evening"


def morning_time_allowed(now: datetime) -> bool:
    """A schedule label alone cannot establish that the UK day is ready."""
    return now.astimezone(LONDON).time() >= time(7, 30)


def cycle_time_allowed(event_name: str, cycle: str, now: datetime) -> bool:
    if event_name == "schedule" and cycle == "morning":
        return now.astimezone(LONDON).time() >= time(7, 45)
    return morning_time_allowed(now)


def valid_morning_marker(state: dict, date: str) -> bool:
    marker = state["completed_cycles"].get(date, {}).get("morning")
    if not marker:
        return False
    at = london_now(marker["completed_at"])
    return at.date().isoformat() == date and morning_time_allowed(at)


def eligible_deployment(run: dict, now: datetime) -> bool:
    """An overnight receipt remains ineligible even when checked later."""
    now = now.astimezone(LONDON)
    created = london_now(run["createdAt"].replace("Z", "+00:00"))
    return (
        run.get("name") == "Deploy Ontap production after publish"
        and run.get("headBranch") == "main"
        and run.get("status") == "completed"
        and run.get("conclusion") == "success"
        and created.date() == now.date()
        and morning_time_allowed(created)
        and morning_time_allowed(now)
        and created <= now
    )


def load_state(path: Path) -> dict:
    if not path.exists():
        return {"schema_version": 1, "completed_cycles": {}}
    raw = json.loads(path.read_text(encoding="utf-8"))
    if raw.get("schema_version") != 1 or not isinstance(raw.get("completed_cycles"), dict):
        raise ValueError(f"invalid JobG8 daily cycle state: {path}")
    return raw


def completed(state: dict, date: str, cycle: str) -> bool:
    day_cycles = state["completed_cycles"].get(date, {})
    # A successful same-day expanded-feed changeover replaces the evening retry.
    if cycle == "evening" and "changeover" in day_cycles:
        return True
    if cycle == "morning":
        return valid_morning_marker(state, date)
    return cycle in day_cycles


def mark_completed(state: dict, date: str, cycle: str, run_id: str, at: datetime) -> dict:
    state["completed_cycles"].setdefault(date, {})[cycle] = {
        "completed_at": at.isoformat(),
        "run_id": str(run_id),
    }
    # The marker only coordinates the current operational period; retain two days
    # for auditability without growing the normal daily commit indefinitely.
    state["completed_cycles"] = dict(sorted(state["completed_cycles"].items())[-2:])
    return state


def latest_recovery_run(state: dict, now: datetime) -> str:
    """Only the latest completed cycle on this UK date can authorise recovery publication."""
    now = now.astimezone(LONDON)
    day = now.date().isoformat()
    candidates = []
    for marker in state["completed_cycles"].get(day, {}).values():
        at = london_now(marker["completed_at"])
        if at.date().isoformat() == day and morning_time_allowed(at):
            candidates.append((at, False, marker))
    for marker in state.get("recovery_runs", {}).values():
        if marker["date"] != day:
            continue
        at = london_now(marker["completed_at"])
        if at.date().isoformat() == day and morning_time_allowed(at):
            candidates.append((at, True, marker))
    if not candidates:
        return ""
    _, recovery, marker = max(candidates, key=lambda row: (row[0], row[1], str(row[2]["run_id"])))
    if not recovery:
        return ""
    run_id = str(marker["run_id"])
    if not run_id.isdigit() or not marker.get("reason") or not marker.get("actor"):
        raise ValueError("Invalid completed recovery marker")
    return run_id


def write_state(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=("check", "mark"))
    parser.add_argument("--event-name", required=True)
    parser.add_argument("--schedule", default="")
    parser.add_argument("--requested-cycle", default="auto")
    parser.add_argument("--state", type=Path, default=DEFAULT_STATE_PATH)
    parser.add_argument("--run-id", default="")
    parser.add_argument("--recovery-reason", default="")
    parser.add_argument("--actor", default="")
    parser.add_argument("--now", help="ISO-8601 timestamp with offset; test use only")
    parser.add_argument("--github-output", type=Path)
    args = parser.parse_args()

    now = london_now(args.now)
    cycle = resolve_cycle(args.event_name, args.schedule, args.requested_cycle, now)
    date = now.date().isoformat()
    state = load_state(args.state)
    should_run = not completed(state, date, cycle)
    if cycle == "recovery":
        reason = args.recovery_reason.strip()
        if not reason or not args.run_id:
            parser.error("manual recovery requires --recovery-reason and --run-id")
        recoveries = state.setdefault("recovery_runs", {})
        should_run = args.run_id not in recoveries
        print(f"Manual recovery requested by {args.actor}: {reason}")

    if not cycle_time_allowed(args.event_name, cycle, now):
        print(f"UK time safeguard: {cycle} not permitted at {now.isoformat()}")
        if args.command == "mark":
            raise SystemExit("Cannot mark a premature cycle complete")
        should_run = False

    if args.command == "mark":
        if not args.run_id:
            raise ValueError("--run-id is required when marking a completed cycle")
        if cycle == "recovery":
            recoveries[args.run_id] = {
                "date": date, "completed_at": now.isoformat(),
                "run_id": args.run_id, "reason": reason, "actor": args.actor,
            }
            write_state(args.state, state)
        else:
            write_state(args.state, mark_completed(state, date, cycle, args.run_id, now))
        should_run = False

    lines = [f"cycle={cycle}", f"date={date}", f"should_run={'true' if should_run else 'false'}"]
    if args.github_output:
        with args.github_output.open("a", encoding="utf-8") as handle:
            handle.write("\n".join(lines) + "\n")
    else:
        print("\n".join(lines))


if __name__ == "__main__":
    main()


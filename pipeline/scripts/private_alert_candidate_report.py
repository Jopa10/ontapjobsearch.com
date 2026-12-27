"""Build the private alert candidate list without depending on daily reporting."""
from __future__ import annotations

import argparse
import csv
import shutil
from pathlib import Path

from scripts.published_job_daily_ledger import update_ledger, LedgerError


def prepare_candidates(app_dir: Path, history: Path, reports_dir: Path, report_date: str) -> Path:
    """Re-use first-seen history from the verified deployed SHA in private scratch.

    The canonical inventory must have been generated from the same SHA. Never
    persist the scratch ledger or initialise a fresh first-seen baseline.
    """
    if not history.is_file() or not history.stat().st_size:
        raise LedgerError("Verified deployed first-seen history is missing")
    with history.open(encoding="utf-8", newline="") as handle:
        if not any(row.get("job_id", "").strip() for row in csv.DictReader(handle)):
            raise LedgerError("Verified deployed first-seen history is empty")
    reports_dir.mkdir(parents=True, exist_ok=True)
    local_history = reports_dir / "published-job-first-seen-history.csv"
    if local_history.resolve() == history.resolve():
        raise LedgerError("Private alert ledger must be isolated from the deployed history")
    shutil.copyfile(history, local_history)
    _, daily, baseline, rows = update_ledger(app_dir, reports_dir, report_date, canonical=True)
    if baseline:
        raise LedgerError("Private alert cannot establish a new baseline")
    print(f"Verified private candidate list: {len(rows)} first-seen rows; historical ledger unchanged.")
    return daily


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--app-dir", required=True, type=Path)
    parser.add_argument("--history", required=True, type=Path)
    parser.add_argument("--reports-dir", required=True, type=Path)
    parser.add_argument("--date", required=True)
    args = parser.parse_args()
    prepare_candidates(args.app_dir, args.history, args.reports_dir, args.date)

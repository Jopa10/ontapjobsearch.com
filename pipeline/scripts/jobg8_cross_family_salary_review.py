"""Carry current office salary-review decisions into overlapping family slices.

Do not alter the owner-approved family-specific occupational boundaries or hard
ceilings. A vacancy already assessed as needing salary review cannot become
automatic merely because another selector also recognises it. Only a genuinely
selected explicit approval can release that hold. Never remember an unresolved
salary review as a permanent exclusion.
"""
from __future__ import annotations

import csv
from pathlib import Path

def salary_review_holds(path: Path) -> frozenset[str]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {"job_id", "salary_review_status", "selector_outcome",
                    "selection_status", "manual_override", "manual_select"}
        if not required.issubset(reader.fieldnames or []):
            raise RuntimeError("Current JobG8 decision report lacks salary review fields")
        held = set()
        for row in reader:
            job_id = (row["job_id"] or "").strip()
            if not job_id or row["salary_review_status"] != "review":
                continue
            approval = (
                row["selection_status"] == "SELECTED"
                and (row["manual_override"] == "FORCE_INCLUDE"
                     or row["manual_select"].strip().upper() in {"1","SELECT","YES","TRUE","Y"})
            )
            if not approval and (
                row["selector_outcome"] == "DAILY_REVIEW"
                or row["selection_status"] == "POSSIBLE_SELECTION"
                or row["manual_override"] == "FORCE_EXCLUDE"
            ):
                held.add(job_id)
        return frozenset(held)

def permitted(job_id: str, holds: frozenset[str]) -> bool:
    return job_id not in holds

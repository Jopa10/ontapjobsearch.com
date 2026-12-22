"""Validate legacy JobG8 Accountant exclusions against the shared Finance policy."""

from __future__ import annotations

import re
from typing import Any


ACCOUNTANT_ROLE_TITLE_RE = re.compile(
    r"\baccountants?\b|\baccounts?\s+(?:senior|semi[-\s]?senior)\b",
    re.IGNORECASE,
)


def is_jobg8_accountant_title(job: dict[str, Any]) -> bool:
    """Whether a JobG8 Accountant row remains outside the approved Finance boundary.

    Other suppliers already use the same Finance classifier at selection.
    Missing source values retain their legacy JobG8 interpretation. Do not
    rely on a stored selection annotation or introduce a second title list.
    """
    source = job.get("source", "JobG8")
    source = source.strip().casefold() if isinstance(source, str) else ""
    if source != "jobg8":
        return False
    title = job.get("title", "")
    title = " ".join(title.split()) if isinstance(title, str) else ""
    if not ACCOUNTANT_ROLE_TITLE_RE.search(title):
        return False

    # The publication CLI also runs as a direct script. Import the same
    # package modules used by both supplier selectors in either entry mode.
    if not __package__:
        import sys
        from pathlib import Path
        pipeline_root = str(Path(__file__).resolve().parents[1])
        if pipeline_root not in sys.path:
            sys.path.insert(0, pipeline_root)
    from scripts.finance_accounts_pipeline import classify
    from scripts.pipeline_refinement import assess_salary, load_salary_thresholds
    from scripts.shared_family_selection import non_vacancy_hold
    from scripts.shared_selection_policy import family_salary_hold
    from scripts.service_admin_pipeline_core import COL, normalise_salary_period
    import pandas as pd

    description = str(job.get("description") or "")
    region = str(job.get("region") or "")
    salary_text = str(job.get("salary_text") or "")
    advertiser = str(job.get("advertiser_name") or job.get("company") or "")
    if non_vacancy_hold(title, description, advertiser):
        return True
    # Older published rows may only retain the advertised salary wording.
    # Use structured endpoints only together with their retained period.
    period = job.get("salary_period") or ""
    row = pd.Series({
        COL["title"]: title, COL["description"]: description,
        COL["employment_type"]: job.get("employment_type") or job.get("work_pattern") or "",
        COL["salary_period"]: period,
        COL["salary_min"]: (job.get("salary_min") or "") if period else "",
        COL["salary_max"]: (job.get("salary_max") or "") if period else "",
    })
    pay = assess_salary(
        salary_min=row[COL["salary_min"]], salary_max=row[COL["salary_max"]],
        salary_period=normalise_salary_period(row), salary_text=salary_text,
        region=region, thresholds=load_salary_thresholds(), family="admin_service",
    )
    if pay.corrupt or pay.status == "unassessed":
        return True
    approved, _ = classify(title, description, "annual",
                           pay.annual_lower_gbp, pay.annual_upper_gbp, region=region)
    if not approved:
        return True
    return bool(family_salary_hold(row, region, "finance_accounts", salary_text))

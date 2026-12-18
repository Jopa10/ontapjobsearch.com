"""Hard title exclusions shared by JobG8 selection and publication guards."""

from __future__ import annotations

import re
from typing import Any


ACCOUNTANT_ROLE_TITLE_RE = re.compile(
    r"\baccountants?\b|\baccounts?\s+(?:senior|semi[-\s]?senior)\b",
    re.IGNORECASE,
)


def is_jobg8_accountant_title(job: dict[str, Any]) -> bool:
    """Whether a JobG8 row has an owner-excluded Accountant title.

    Missing source values are treated as JobG8, matching the legacy output
    convention used by the pipeline. Other providers remain unaffected.
    """
    source = job.get("source", "JobG8")
    source = source.strip().casefold() if isinstance(source, str) else ""
    if source != "jobg8":
        return False
    title = job.get("title", "")
    title = " ".join(title.casefold().split()) if isinstance(title, str) else ""
    if not ACCOUNTANT_ROLE_TITLE_RE.search(title):
        return False
    try:
        from .shared_selection_policy import operational_title_family, salary_backed_title
        from .pipeline_refinement import assess_salary, load_salary_thresholds
    except ImportError:
        from shared_selection_policy import operational_title_family, salary_backed_title
        from pipeline_refinement import assess_salary, load_salary_thresholds
    if operational_title_family(title) == "finance_accounts":
        # Published records retain the advertised salary wording. Never use an
        # unverified selector annotation as permission to bypass this guard.
        pay = assess_salary(salary_min="", salary_max="", salary_period="",
            salary_text=job.get("salary_text",""), region=job.get("region",""),
            thresholds=load_salary_thresholds(), family="admin_service")
        if not pay.corrupt and salary_backed_title(title,pay.annual_lower_gbp,pay.annual_upper_gbp,max(40000,pay.review_threshold_gbp)):
            return False
    return True

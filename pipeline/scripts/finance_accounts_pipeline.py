"""Generate owner-approved LIVE Accounts & Finance Operations slices.

The frozen boundary covers practical transactional office-finance work below
£50,000: accounts/finance support, AP/AR, ledgers, credit control,
bookkeeping, billing/invoicing and payroll operations. Qualified accountancy,
senior/managerial work, advisers, analysts, specialists and financial-services
or wealth work remain outside. Only register rows explicitly marked LIVE are
generated, and a slice needs six current jobs to publish.
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

import pandas as pd

from .customer_sales_production_refine import canonical_region, load_location_lookup, location_conflict
from .jobg8_family_discovery import (
    AREA_COL,
    DESCRIPTION_COL,
    DISPLAY_REF_COL,
    LOCATION_COL,
    SALARY_MAX_COL,
    SALARY_MIN_COL,
    SALARY_PERIOD_COL,
    TITLE_COL,
    any_match,
    compile_many,
    content_dedupe_key,
    load_geo_lookups,
    norm,
    ontap_region,
)
from .service_admin_pipeline_core import (
    COL,
    build_company,
    build_salary_details,
    clean_description,
    clean_record_strings,
    format_number,
    get_posted_date,
    norm_key,
)
from .shared_selection_policy import operational_title_family, salary_backed_title, explicit_salary_fields
from .service_admin_pipeline_core import MANDATORY_PROFESSIONAL_QUALIFICATION_RE, LANGUAGE_REQUIRED_DESCRIPTION_RE, SALARY_THRESHOLDS
from .pipeline_refinement import assess_salary
from .shared_selection_policy import (listing_date_allowed, family_seniority_evaluation, seniority_suitability_hold,
    CORE_HARD_SALARY_MAX_GBP, family_salary_ceiling_exceeded, family_salary_hold, family_salary_assessment)
from .pipeline_refinement import resolve_feed_date
from .slice_catalog import category_meta, output_filename
from .slice_registry import live_slices

CATEGORY = "finance_accounts"
PIPELINE_ROOT = Path(__file__).resolve().parents[1]
INPUT_PATH = PIPELINE_ROOT / "input/jobg8.xlsx"
GEO_PATH = PIPELINE_ROOT / "geo/geo_lookup.xlsx"
CONFIG_PATH = PIPELINE_ROOT / "config/family_discovery/finance_accounts_operations.json"
ASSESSABLE_PATH = PIPELINE_ROOT / "config/uk_assessable_regions.json"
PUBLISH_THRESHOLD = 6


def _load_config() -> dict[str, Any]:
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def _load_rollups() -> dict[str, str]:
    data = json.loads(ASSESSABLE_PATH.read_text(encoding="utf-8"))
    return {str(key): str(value) for key, value in data.get("detail_rollups", {}).items()}


def _based_in_conflict(description: str, region: str, lookup: list[tuple[str, str]]) -> str | None:
    text = re.sub(r"\s+", " ", description.casefold())[:700]
    target = canonical_region(region).casefold()
    for place, mapped in lookup:
        if canonical_region(mapped).casefold() == target:
            continue
        if re.search(rf"\bbased\s+in(?:\s+the)?\s+{re.escape(place)}\b", text):
            return f"advert says based in {place}, which maps to {mapped}, not {region}"
    return None


def classify(
    title: str,
    description: str,
    period: str,
    salary_min: object,
    salary_max: object,
    cfg: dict[str, Any] | None = None,
    *, region: str = '',
) -> tuple[bool, str]:
    cfg = cfg or _load_config()
    if family_salary_ceiling_exceeded(description, period, salary_min, salary_max):
        return False, "salary maximum over £50k"
    if MANDATORY_PROFESSIONAL_QUALIFICATION_RE.search(description) or LANGUAGE_REQUIRED_DESCRIPTION_RE.search(description):
        return False, 'mandatory professional qualification or language'
    if operational_title_family(title) == 'finance_accounts':
        pay = family_salary_assessment(description, period, salary_min, salary_max, region)
        if (not pay.corrupt and salary_backed_title(title,pay.annual_lower_gbp,pay.annual_upper_gbp,max(40000,pay.review_threshold_gbp))):
            return True, 'salary-backed operational finance title'
    if re.search(
        r"\baccountants?\b|\baccounts?\s+(?:senior|semi[-\s]?senior)\b",
        title,
        re.IGNORECASE,
    ):
        return False, "accountant roles are excluded regardless of working hours"
    parsed_lo,parsed_hi,explicit_period=explicit_salary_fields(salary_min,salary_max)
    if explicit_period:
        pay=assess_salary(salary_min=salary_min,salary_max=salary_max,salary_period=period,salary_text='',region=region,thresholds=SALARY_THRESHOLDS,family='admin_service')
        if pay.corrupt: return False, 'conflicting structured salary periods'
        salary_min,salary_max,period=parsed_lo,parsed_hi,explicit_period
    hard_max = CORE_HARD_SALARY_MAX_GBP

    approved_exact = {norm_key(value) for value in cfg.get("owner_approved_exact_titles", [])}
    if norm_key(title) in approved_exact:
        return True, "owner-approved exact Accounts & Finance Operations title"

    # Narrow title exceptions: salary is evidence of level, not occupational fit.
    # Only practical payroll/bookkeeping adverts with explicit operational duties enter.
    if norm_key(title) in {"payroll advisor", "payroll adviser", "payroll hr officer",
                          "payroll & bookkeeping specialist", "payroll and bookkeeping specialist",
                          "bookkeeping team leader"}:
        pay = family_salary_assessment(description, period, salary_min, salary_max, region)
        if (region and not pay.corrupt and pay.annual_lower_gbp is not None
                and pay.annual_upper_gbp is not None
                and 0 < pay.annual_lower_gbp <= pay.review_threshold_gbp
                and pay.annual_upper_gbp <= hard_max
                and not seniority_suitability_hold(title, description)):
            text = description.casefold()
            signals = set(cfg.get("description_signals", [])) | {
                "paye", "rti", "statutory payments", "pension contributions", "timesheets",
                "payroll records", "vat returns", "bookkeeping", "payroll queries"}
            hits = sum(signal.casefold() in text for signal in signals)
            actions = re.search(r"\b(?:process(?:ing)?|reconcil(?:e|ing|iation)|prepare|maintain|post|posting|run|running|calculat(?:e|ing)|rais(?:e|ing))\b", text)
            if hits >= 2 and actions:
                return True, "salary-backed practical payroll/bookkeeping duties"
    salary_seniority = family_seniority_evaluation(title, description, period, salary_min, salary_max, region, ceiling=hard_max)
    rank_only = set(cfg.get("rank_only_title_patterns", [])) if salary_seniority else set()
    if rank_only and any_match(compile_many(list(rank_only)), title) and (hold := seniority_suitability_hold(title, description)):
        return False, hold
    if any_match(compile_many([p for p in cfg.get("specialist_out_title_patterns", []) if p not in rank_only]), title):
        return False, "specialist/senior title boundary"
    if any_match(compile_many(cfg.get("likely_in_title_patterns", [])), title):
        return True, "approved Accounts & Finance Operations title"
    # Manager/supervisor variants not present in the junior-title list must
    # demonstrate substantive transactional work, rather than title alone.
    if salary_seniority and any_match(compile_many(cfg.get("broad_title_patterns", [])), title):
        if hold := seniority_suitability_hold(title, description):
            return False, hold
        hits = sum(signal.casefold() in description.casefold() for signal in cfg.get("description_signals", []))
        if hits >= int(cfg.get("description_min_hits", 2)) and re.search(r"\b(?:process(?:ing)?|reconcil(?:e|ing|iation)|prepare|maintain|post|posting|raise|raising)\b", description, re.I):
            return True, "salary-backed title with operational finance duties"
    return False, "outside frozen Accounts & Finance Operations boundary"


def main(*, salary_holds: frozenset[str] = frozenset()) -> int:
    active_regions = sorted(region for region, category in live_slices() if category == CATEGORY)
    if not active_regions:
        print("Accounts & Finance Operations slices: none LIVE; nothing to generate")
        return 0
    if not INPUT_PATH.is_file():
        raise SystemExit(f"STOP: missing {INPUT_PATH}")
    if not GEO_PATH.is_file():
        raise SystemExit(f"STOP: missing {GEO_PATH}")

    cfg = _load_config()
    rollups = _load_rollups()
    area_lookup, fallback_lookup = load_geo_lookups(GEO_PATH)
    location_lookup = load_location_lookup(GEO_PATH)
    feed = pd.read_excel(INPUT_PATH, dtype=str).fillna("")
    required = [
        COL["job_id"], TITLE_COL, COL["advertiser_name"], COL["advertiser_type"],
        COL["employment_type"], AREA_COL, LOCATION_COL, COL["apply_url"], DESCRIPTION_COL,
        SALARY_MIN_COL, SALARY_MAX_COL, SALARY_PERIOD_COL,
    ]
    missing = [column for column in required if column not in feed.columns]
    if missing:
        raise SystemExit(
            "STOP: current JobG8 input missing Accounts & Finance Operations columns: "
            + ", ".join(missing)
        )

    active = set(active_regions)
    outputs: dict[str, list[dict[str, Any]]] = defaultdict(list)
    seen_content: set[str] = set()
    df_columns = list(feed.columns)
    feed_date = resolve_feed_date(INPUT_PATH)

    for _, row in feed.iterrows():
        if not listing_date_allowed(get_posted_date(row,df_columns),feed_date):
            continue
        title = norm(row.get(TITLE_COL, ""))
        raw_description = norm(row.get(DESCRIPTION_COL, ""))
        if not title or not raw_description:
            continue
        area = norm(row.get(AREA_COL, ''))
        location = norm(row.get(LOCATION_COL, ''))
        raw_region = ontap_region(area, location, area_lookup, fallback_lookup)
        region = rollups.get(raw_region, raw_region)
        keep, reason = classify(
            title,
            raw_description,
            norm(row.get(SALARY_PERIOD_COL, "")),
            row.get(SALARY_MIN_COL, ""),
            row.get(SALARY_MAX_COL, ""),
            cfg, region=region,
        )
        if not keep:
            continue

        area = norm(row.get(AREA_COL, ""))
        location = norm(row.get(LOCATION_COL, ""))
        raw_region = ontap_region(area, location, area_lookup, fallback_lookup)
        region = rollups.get(raw_region, raw_region)
        if region not in active:
            continue

        conflict = location_conflict(title, raw_description, region, location_lookup)
        conflict = conflict or _based_in_conflict(raw_description, region, location_lookup)
        if conflict:
            print(
                f"Accounts & Finance Operations WITHHOLD "
                f"{norm(row.get(DISPLAY_REF_COL, ''))} | {title} | {conflict}"
            )
            continue

        # Review holds apply before dedupe and any slice minimum-count rule.
        if norm(row.get(COL["job_id"])) in salary_holds:
            continue
        salary_text, _salary_source = build_salary_details(row)
        if family_salary_hold(row, region, CATEGORY, salary_text):
            continue
        fingerprint = content_dedupe_key(title, location, raw_description)
        if fingerprint in seen_content:
            continue
        seen_content.add(fingerprint)

        job_id = norm(row.get(COL["job_id"]))
        apply_url = norm(row.get(COL["apply_url"]))
        description = clean_description(raw_description)
        if not job_id or not apply_url.lower().startswith("http") or not description:
            continue

        outputs[region].append(clean_record_strings({
            "job_id": job_id,
            "display_reference": norm(row.get(DISPLAY_REF_COL, "")),
            "title": title,
            "company": build_company(row),
            "advertiser_name": norm(row.get(COL["advertiser_name"])),
            "advertiser_type": norm(row.get(COL["advertiser_type"])),
            "location": location or area,
            "region": region,
            "country": "UK",
            "category": category_meta(CATEGORY)["category_label"],
            "employment_type": norm(row.get(COL["employment_type"])),
            "salary_min": format_number(row.get(COL["salary_min"])),
            "salary_max": format_number(row.get(COL["salary_max"])),
            "salary_text": salary_text,
            "posted_date": get_posted_date(row, df_columns),
            "description": description,
            "apply_url": apply_url,
            "source": "JobG8",
            "finance_accounts_family_reason": reason,
        }))

    output_dir = Path(category_meta(CATEGORY)["output_dir"])
    output_dir.mkdir(parents=True, exist_ok=True)
    for region in active_regions:
        jobs = sorted(outputs.get(region, []), key=lambda job: (
            str(job.get("location", "")).casefold(),
            str(job.get("title", "")).casefold(),
            norm_key(job.get("advertiser_name", "")),
        ))
        published = jobs if len(jobs) >= PUBLISH_THRESHOLD else []
        path = output_dir / output_filename(region, CATEGORY)
        path.write_text(json.dumps(published, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        if published:
            print(f"Accounts & Finance Operations {region}: {len(jobs)} jobs -> {path}")
        else:
            print(
                f"Accounts & Finance Operations {region}: {len(jobs)}/{PUBLISH_THRESHOLD} selected; "
                "refresh withheld"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

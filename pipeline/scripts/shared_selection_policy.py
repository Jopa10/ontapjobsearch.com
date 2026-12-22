"""Shared auditable rules for operational office vacancies.

Credible salary within the applicable regional threshold removes rank-only barriers.
The original title and all occupational and advert-level safeguards remain binding.
"""
import re
from html import unescape

LISTING_MAX_AGE_DAYS = 14
INDEXING_MAX_AGE_DAYS = 5
CORE_HARD_SALARY_MAX_GBP = 50_000
FINANCE_OPERATIONAL = re.compile(
    r"^(?:accounts? (?:payable|receivable)(?: (?:specialist|supervisor|team leader|accountant|analyst|clerk|assistant|administrator))?"
    r"|accounts? (?:semi[- ]?senior(?: / senior)?|senior|technician)"
    r"|(?:assistant|junior|assistant management) accountant"
    r"|bookkeeper (?:&|and) accounts preparation accountant)"
    r"(?:\s*[-–]\s*(?:temp|temporary|interim|contract))?$", re.I)
ADMIN_OPERATIONAL = re.compile(
    r"^(?:business support (?:manager|supervisor|team leader)|administration supervisor|administrative supervisor)$", re.I)

def operational_title_family(title):
    title = " ".join(unescape(str(title)).strip().split())
    if FINANCE_OPERATIONAL.fullmatch(title):
        return "finance_accounts"
    if ADMIN_OPERATIONAL.fullmatch(title):
        return "admin_service"
    return ""

def salary_backed_title(title, lower, upper, threshold=40000, ceiling=CORE_HARD_SALARY_MAX_GBP):
    return bool(operational_title_family(title) and lower is not None and upper is not None
                and 0 < lower <= threshold and lower <= upper <= ceiling)

# Rank terms are not themselves occupations. Do not remove them from the
# advertised title or suppress specialist/qualification exclusions.
SENIORITY_WORD = re.compile(r"\b(?:senior|semi[- ]?senior|manager|lead|leader|supervisor|head|director|chief|deputy|principal|strategic)\b", re.I)
RANK_ONLY_ADMIN_HITS = frozenset({"senior", "senior manager", "manager", "lead", "leader", "chief", "director", "head"})

def salary_allows_seniority_evaluation(title, pay, *, ceiling=CORE_HARD_SALARY_MAX_GBP):
    """A pay-backed rank exception is eligibility for evaluation, never inclusion."""
    return bool(SENIORITY_WORD.search(title) and pay.status not in {"missing", "corrupt", "unassessed"}
                and not pay.corrupt and pay.annual_lower_gbp is not None
                and pay.annual_upper_gbp is not None
                and 0 < pay.annual_lower_gbp <= pay.review_threshold_gbp
                and pay.annual_lower_gbp <= pay.annual_upper_gbp <= ceiling)

def family_salary_assessment(description, period, lower, upper, region):
    """Use the existing regional policy and explicit advert salary fallback."""
    from .service_admin_pipeline_core import SALARY_THRESHOLDS, extract_salary_from_description
    from .pipeline_refinement import assess_salary
    return assess_salary(salary_min=lower, salary_max=upper, salary_period=period,
                         salary_text=extract_salary_from_description(description),
                         region=region, thresholds=SALARY_THRESHOLDS, family="admin_service")


def family_seniority_evaluation(title, description, period, lower, upper, region, *, ceiling=CORE_HARD_SALARY_MAX_GBP):
    """Use the same existing salary assessment and description fallback for both suppliers."""
    if not region or not SENIORITY_WORD.search(title):
        return False
    pay = family_salary_assessment(description, period, lower, upper, region)
    return salary_allows_seniority_evaluation(title, pay, ceiling=ceiling)


def family_salary_ceiling_exceeded(description, period, lower, upper):
    """Single hard ceiling; retain explicit high-pay evidence from legacy classifiers."""
    from .jobg8_family_discovery import annualise, description_annualised_max
    lo, hi, explicit_period = explicit_salary_fields(lower, upper)
    if explicit_period:
        lower, upper, period = lo, hi, explicit_period
    values = (annualise(lower, period), annualise(upper, period),
              description_annualised_max(description))
    return any(value is not None and value > CORE_HARD_SALARY_MAX_GBP for value in values)


def family_salary_hold(row, region, category, salary_text):
    """Final automatic selection salary gate shared by JobG8 and WhatJobs.
    
    Preserve existing WhatJobs rules, including actual part-time finance
    earnings and title-specific owner rules. Missing salary remains eligible.
    """
    import pandas as pd
    from . import service_admin_pipeline_core as admin
    from .pipeline_refinement import assess_salary
    c = admin.COL
    title = row[c['title']]
    period = admin.normalise_salary_period(pd.Series(row))
    pay = assess_salary(salary_min=row[c['salary_min']], salary_max=row[c['salary_max']],
                        salary_period=period, salary_text=salary_text, region=region,
                        thresholds=admin.SALARY_THRESHOLDS, family='admin_service')
    if pay.corrupt or pay.status == 'unassessed':
        return 'unreliable_salary'
    if pay.annual_upper_gbp is not None and pay.annual_upper_gbp > CORE_HARD_SALARY_MAX_GBP:
        return 'hard_salary_max'
    part, status, _, _ = admin.assess_part_time_finance(
        title=title, employment_type=row[c['employment_type']], description=row[c['description']],
        salary_period=period, salary_text=salary_text, salary_assessment=pay)
    if part:
        return '' if status == 'ok' else 'part_time_salary_review'
    if pay.status == 'missing':
        return ''
    if operational_title_family(title) == 'finance_accounts' and salary_backed_title(
        title, pay.annual_lower_gbp, pay.annual_upper_gbp, max(40000, pay.review_threshold_gbp)):
        return ''
    status, _, hard = admin.owner_title_salary_rule(title, pay.annual_upper_gbp, pay.annual_lower_gbp)
    if hard or status in ('exclude', 'review'):
        return 'owner_title_salary_review'
    if status == 'ok':
        return ''
    return 'regional_salary_review' if pay.review_required else ''


def seniority_suitability_hold(title, description):
    from .service_admin_pipeline_core import (
        absolute_hard_fail_hits, normalise_title_for_register,
        LANGUAGE_REQUIRED_DESCRIPTION_RE, MANDATORY_PROFESSIONAL_QUALIFICATION_RE,
    )
    if absolute_hard_fail_hits(normalise_title_for_register(title)):
        return "owner absolute title exclusion"
    if LANGUAGE_REQUIRED_DESCRIPTION_RE.search(description):
        return "mandatory language"
    if MANDATORY_PROFESSIONAL_QUALIFICATION_RE.search(description):
        return "mandatory professional qualification"
    return ""

def geography_alias_key(value):
    value = unescape(str(value or "")).casefold()
    value = re.sub(r"[.\u2019']", "", value)
    value = re.sub(r"[-–—]", " ", value)
    value = re.sub(r"\bsaint\b", "st", value)
    return " ".join(value.split())

def add_unambiguous_geo_aliases(area, fallback):
    """Only derive aliases when every curated equivalent agrees."""
    choices = {}
    for mapping in (area, fallback):
        for name, region in mapping.items():
            choices.setdefault(geography_alias_key(name), set()).add(region)
    originals=set(area)|set(fallback)
    for name, regions in choices.items():
        if name and name not in originals and len(regions)==1 and name not in {"st ives", "newport", "bangor"}:
            region = next(iter(regions))
            area.setdefault(name,region)
            fallback.setdefault(name,region)
    # Map only aliases supported by the curated lookup or already-configured
    # region labels. Do not invent a Greater Manchester/West Midlands subregion.
    explicit = {"west yorkshire":"Yorkshire - West","south yorkshire":"Yorkshire - South",
                "north yorkshire":"Yorkshire - North","east yorkshire":"Yorkshire - East",
                "west sussex":"Sussex","east sussex":"Sussex"}
    valid=set(area.values())|set(fallback.values())
    for name, region in explicit.items():
        if region in valid:
            area.setdefault(name,region)
            fallback.setdefault(name,region)
    for name, target in {"city of leicester":"leicester","city of belfast":"belfast",
                         "burton upon trent":"burton-on-trent","bexhill":"bexhill-on-sea"}.items():
        values={m[target] for m in (area,fallback) if target in m}
        if len(values)==1:
            area.setdefault(name,next(iter(values)))
            fallback.setdefault(name,next(iter(values)))
    return area, fallback

def mapped_place(mapping, key):
    return mapping.get(key) or mapping.get(geography_alias_key(key), "")

# Structured feed labels only. Each equivalent resolves through the existing
# authoritative lookup; these are not new region assignments or description rules.
STRUCTURED_PLACE_ALIASES = {
    "kingston upon hull": "hull",
    "cardiff / caerdydd": "cardiff", "caerdydd": "cardiff",
    "swansea / abertawe": "swansea", "flint / y fflint": "flint",
    "wrexham / wrecsam": "wrexham", "oswestry / croesoswallt": "oswestry",
    "croesoswallt": "oswestry", "merthyr tydfil / merthyr tudful": "merthyr tydfil",
    "letchworth": "letchworth garden city",
    "bristol city": "bristol", "glasgow city": "glasgow",
    "brighton and hove": "brighton", "royal leamington spa": "leamington spa",
    "royal tunbridge wells": "tunbridge wells", "staines upon thames": "staines",
    "city of winchester": "winchester",
    "basingstoke and deane district": "basingstoke",
    "borough of burnley": "burnley", "borough of kettering": "kettering",
    "borough of wellingborough": "wellingborough", "boston district": "boston",
    "corby district": "corby", "eastleigh district": "eastleigh",
    "rugby district": "rugby", "scarborough district": "scarborough",
    "ashford district": "ashford", "basildon district": "basildon",
    "braintree district": "braintree", "bromsgrove district": "bromsgrove",
    "horsham district": "horsham", "central bedfordshire": "bedfordshire",
    "cheshire east": "cheshire - east", "cheshire west and chester": "cheshire - west",
    "north northamptonshire": "northamptonshire", "west berkshire": "berkshire",
    "east riding": "east yorkshire", "east riding of yorkshire": "east yorkshire",
    "south lanarkshire": "scotland west - lanarkshire",
    "central london": "london", "east london": "london",
    "london (city of westminster)": "london", "london (greenwich)": "london",
    "city of london, greater london": "london",
    # Explicit town/county equivalents where the county spans Ontap clusters.
    "hamilton, lanarkshire": "hamilton", "chorley, lancashire": "chorley",
    "clitheroe, lancashire": "clitheroe", "warrington, cheshire": "warrington",
    "driffield, north humberside": "driffield", "ashington, northumberland": "ashington",
    "carrickfergus, co antrim": "carrickfergus", "craigavon, co armagh": "craigavon",
    "holywood, co down": "holywood", "lisburn, co antrim": "lisburn",
    "newry, mourne and down": "newry", "newtownabbey, co antrim": "newtownabbey",
    "newtownabbey, county antrim": "newtownabbey", "antrim, co antrim": "antrim",
}

# Only counties that are themselves single Ontap clusters are eligible as
# corroborating qualifiers. No county-to-subregion guessing.
_SINGLE_REGION_COUNTIES = frozenset({
    "bedfordshire", "berkshire", "buckinghamshire", "cambridgeshire",
    "cornwall", "derbyshire", "devon", "dorset", "essex", "gloucestershire",
    "hampshire", "herefordshire", "hertfordshire", "kent", "leicestershire",
    "lincolnshire", "norfolk", "northamptonshire", "nottinghamshire",
    "oxfordshire", "shropshire", "somerset", "staffordshire", "suffolk",
    "surrey", "sussex", "wiltshire", "worcestershire",
    "east sussex", "west sussex", "east yorkshire", "north yorkshire",
    "south yorkshire", "west yorkshire",
})
_UK_QUALIFIERS = frozenset({"uk", "gb", "united kingdom",
    "united kingdom of great britain and northern ireland", "great britain"})
_AMBIGUOUS_STRUCTURED_PLACES = frozenset({
    "bangor", "gillingham", "st ives", "newport", "ash", "acton", "neston",
    "kingston", "thornbury", "woodley", "brompton", "easton", "branston",
    "brightwell", "newburgh", "stowe", "thornton", "wyton", "blackheath",
    "aston", "crumlin", "shankill", "city", "unknown", "not specified",
    "manchester", "greater manchester", "west midlands", "yorkshire",
    "lancashire", "cumbria", "cheshire", "merseyside", "lanarkshire",
    "northern ireland", "scotland", "wales", "england", "remote",
    "nationwide", "work from home", "united kingdom",
})

def structured_place_fallback(area, location, value):
    """Recover only corroborated structured variants after the exact lookup fails.

    Preserve original exact lookup and postcode/description precedence. A
    conflicting or unrecognised qualifier is never silently discarded.
    """
    key = geography_alias_key(value)
    def regions(name):
        name = STRUCTURED_PLACE_ALIASES.get(name, name)
        values = {mapped_place(m, name) for m in (area, location)} - {
            "", None, "unknown", "Unknown", "Other / Unknown"}
        return values
    def consensus(name):
        values = regions(name)
        return next(iter(values)) if len(values)==1 else ""
    if key in STRUCTURED_PLACE_ALIASES:
        return consensus(key)
    if "," not in key:
        return ""
    parts = [p.strip() for p in key.split(",")]
    if any(not p for p in parts):
        return ""
    while len(parts)>1 and parts[-1] in _UK_QUALIFIERS:
        parts.pop()
    stripped = ", ".join(parts)
    if stripped in STRUCTURED_PLACE_ALIASES:
        return consensus(stripped)
    town = parts[0]
    if town in _AMBIGUOUS_STRUCTURED_PLACES or town in _UK_QUALIFIERS:
        return ""
    town_regions = regions(town)
    if len(town_regions)>1:
        return ""
    town_region = next(iter(town_regions), "")
    if len(parts)==1:
        return town_region
    # A single unambiguous county is sufficient only when no curated town
    # mapping contradicts it. Multiple/foreign/unknown qualifiers fail closed.
    if len(parts)!=2 or parts[1] not in _SINGLE_REGION_COUNTIES:
        return ""
    county_region = consensus(parts[1])
    if not county_region or (town_region and town_region!=county_region):
        return ""
    return county_region


def duplicate_provider_decision(previous, current):
    """Only byte-equivalent logical records may share a provider ID."""
    return "identical" if previous == current else "conflicting"

def listing_date_allowed(posted, as_of):
    """Missing source date remains live-feed eligible; never invent a date."""
    from datetime import date
    try:
        start = date.fromisoformat(str(posted)[:10])
        end = date.fromisoformat(str(as_of)[:10])
    except ValueError:
        return True
    return 0 <= (end-start).days <= LISTING_MAX_AGE_DAYS

_PAY_N = r"(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?"
_PAY_P = r"(?:per\s+(?:hour|hr|year|annum|day|week|month)|hourly(?:\s+rate)?|annually|daily|weekly|monthly)"
_PAY_PREFIX = r"^\s*(?:pay:\s*)?"
# Only ignore known non-monetary suffixes. Never discard another amount,
# OTE, allowances, or arbitrary trailing text which could change the pay basis.
_PAY_SUFFIX = r"(?:\s*(?:\+|,)\s*(?:benefits(?:\s+package)?|excellent benefits|company benefits|none|benefits null))?\s*$"
_PAY_RANGE = re.compile(_PAY_PREFIX + r"(?:from\s+)?(?:£|GBP)\s*("+_PAY_N+r")\s*(?:-|–|—|to)\s*(?:£|GBP)?\s*("+_PAY_N+r")\s*("+_PAY_P+r")"+_PAY_SUFFIX,re.I)
_PAY_UP_TO = re.compile(_PAY_PREFIX + r"up to\s*(?:£|GBP)\s*("+_PAY_N+r")\s*("+_PAY_P+r")"+_PAY_SUFFIX,re.I)
_PAY_SINGLE = re.compile(_PAY_PREFIX + r"(?:£|GBP)\s*("+_PAY_N+r")\s*("+_PAY_P+r")"+_PAY_SUFFIX,re.I)
def explicit_salary_fields(lo,hi):
    """Normalise explicit GBP salary phrases identically for both suppliers.

    Accept a fixed rate, complete range or explicit ceiling only. Keep
    separately supplied numeric endpoints, unknown pay wording, conflicting
    amounts and mixed-rate phrases untouched for the existing safeguards.
    """
    a,b=str(lo or "").strip(),str(hi or "").strip()
    if a and b and a.casefold()!=b.casefold():
        return lo,hi,""
    phrase=a or b
    m=_PAY_RANGE.fullmatch(phrase)
    if m:
        lower,upper,p=m.groups()
        if float(lower.replace(",",""))>float(upper.replace(",","")):
            return lo,hi,""
    else:
        m=_PAY_UP_TO.fullmatch(phrase)
        if m:
            upper,p=m.groups()
            lower=""
        else:
            m=_PAY_SINGLE.fullmatch(phrase)
            if not m: return lo,hi,""
            upper,p=m.groups()
            lower=upper
    p=re.sub(r"^per\s+","",p.casefold())
    p=re.sub(r"\s+rate$","",p)
    period={"hour":"hourly","hr":"hourly","year":"annual","annum":"annual","annually":"annual","day":"daily","week":"weekly","month":"monthly"}.get(p,p)
    return lower,upper,period

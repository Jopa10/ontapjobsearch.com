"""Shared auditable rules for operational office vacancies.

Only salary-backed, recognisable operational titles override title seniority.
Other eligibility checks, qualifications, role relevance and scope remain binding.
"""
import re
from html import unescape

LISTING_MAX_AGE_DAYS = 14
INDEXING_MAX_AGE_DAYS = 5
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

def salary_backed_title(title, lower, upper, threshold=40000, ceiling=50000):
    return bool(operational_title_family(title) and lower is not None and upper is not None
                and 0 < lower <= threshold and lower <= upper <= ceiling)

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
_PAY_P = r"(?:per\s+(?:hour|hr|year|annum|day|week|month)|hourly|annually|daily|weekly|monthly)"
_PAY_RANGE = re.compile(r"^\s*(?:£|GBP)\s*("+_PAY_N+r")\s*(?:-|–|—|to)\s*(?:£|GBP)?\s*("+_PAY_N+r")\s*("+_PAY_P+r")\s*$",re.I)
_PAY_UP_TO = re.compile(r"^\s*up to\s*(?:£|GBP)\s*("+_PAY_N+r")\s*("+_PAY_P+r")\s*$",re.I)
def explicit_salary_fields(lo,hi):
    """Recognise only complete GBP ranges / ceilings, never infer mixed rates."""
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
        if not m: return lo,hi,""
        upper,p=m.groups()
        lower=""
    p=re.sub(r"^per\s+","",p.casefold())
    period={"hour":"hourly","hr":"hourly","year":"annual","annum":"annual","annually":"annual","day":"daily","week":"weekly","month":"monthly"}.get(p,p)
    return lower,upper,period

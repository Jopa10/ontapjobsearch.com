
"""
Ontap Phase-1: JobG8 CSV/XLSX -> admin/service JSON pipeline

V2_5 fix:
- missing salary no longer drops otherwise credible admin/service rows; salary_source remains missing for QA

V2 additions:
- manual_select = 1 can promote a credible POSS/NOT_SELECTED row as a swap candidate
- selected rows display as SELECTED in the first decision column
- decision report sorts West SELECTED -> West POSS -> South SELECTED -> South POSS -> rest below

V11_6 additions:
- adds salary_source to decision-report.csv: structured / description_fallback / missing

V11_5 additions:
- secondary salary fallback: if structured JobG8 salary fields are blank, extract only explicit £ salary phrases from /Job/Description; never infer or fabricate salary

V12_3 additions:
- separate selection-summary-report.csv for quick per-region QA

V11 additions:
- expanded North-of-England regional selection: Yorkshire - West, Yorkshire - South, Lancashire, Greater Manchester, Cumbria, North East

V10 additions:
- daily selection scenario reporting for West/Yorkshire - South
- manual_select = 1 for Scenario 3 candidate fill
- anchor-town selection logic before final output

V9 additions:
- title classification layer for Admin/Service slices
- HIGH_CONFIDENCE / ELASTIC_FIT / REVIEW_CONTEXT_DEPENDENT / HARD_PASS
- optional admin_service_title_classification_register.csv exact-title lookup
- hard-pass titles remain hard-pass even with FORCE_INCLUDE
- elastic titles can fill thin slices after high-confidence titles

Input folder:
  input/   put ONE JobG8 export here; geo defaults to pipeline/geo/lookup.xlsx

Output folder:
  output-admin-service/west-yorkshire-admin-service.json
  output-admin-service/south-yorkshire-admin-service.json
  output-admin-service/north-east-admin-service.json
  reports-daily/validation-report-admin-service.csv
  reports-daily/selection-summary-report-admin-service.csv
  reports-daily/decision-report-admin-service.csv  generated decision report artifact

Manual rerun edits:
  reviews/jobg8/service-admin-review.md   compact GitHub-editable action source
  reviews/jobg8/service-admin-review.csv  preview table; manual_override/manual_select mirror Markdown actions
  manual_override accepts FORCE_INCLUDE, FORCE_EXCLUDE, or exclude (alias for FORCE_EXCLUDE)

Run:
  python -m scripts.service_admin_pipeline

"""
from __future__ import annotations

import csv
import json
import re
from dataclasses import dataclass, replace
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

import pandas as pd

try:
    from .optional_reporting import atomic_report_file, optional_report
except ImportError:
    from optional_reporting import atomic_report_file, optional_report

try:
    from .shared_selection_policy import salary_backed_title, operational_title_family, listing_date_allowed, explicit_salary_fields, salary_allows_seniority_evaluation, RANK_ONLY_ADMIN_HITS, CORE_HARD_SALARY_MAX_GBP
except ImportError:
    from shared_selection_policy import salary_backed_title, operational_title_family, listing_date_allowed, explicit_salary_fields, salary_allows_seniority_evaluation, RANK_ONLY_ADMIN_HITS, CORE_HARD_SALARY_MAX_GBP

try:
    from .pipeline_refinement import (
        missing_owner_salary_should_exclude,
        assess_context_policy,
        assess_salary,
        load_refinement_rules,
        load_salary_thresholds,
        markdown_feed_date,
        resolve_feed_date,
    )
except ImportError:  # direct script/test loading
    from pipeline_refinement import (
        missing_owner_salary_should_exclude,
        assess_context_policy,
        assess_salary,
        load_refinement_rules,
        load_salary_thresholds,
        markdown_feed_date,
        resolve_feed_date,
    )

INPUT_DIR = Path("input")
OUTPUT_DIR = Path("output-admin-service")
REPORTS_DAILY_DIR = Path("reports-daily")
DECISION_REPORT_PATH = REPORTS_DAILY_DIR / "decision-report-admin-service.csv"
MANUAL_DIR = Path("reviews") / "jobg8"
MANUAL_REVIEW_CSV_PATH = MANUAL_DIR / "service-admin-review.csv"
MANUAL_REVIEW_MD_PATH = MANUAL_DIR / "service-admin-review.md"
# Backwards-compatible alias for older helper code.
MANUAL_REVIEW_PATH = MANUAL_REVIEW_CSV_PATH
MANUAL_REVIEW_FIELDNAMES = [
    "feed_date",
    "decision",
    "region",
    "title",
    "town",
    "salary_text",
    "manual_override",
    "manual_select",
    "job_id",
    "reason",
    "annual_salary_upper",
]
CURRENT_FEED_DATE = ""
SALARY_THRESHOLDS = load_salary_thresholds()

JOB_FILE_KEYWORDS = ["jobg8", "jobs"]
DEFAULT_GEO_LOOKUP_PATH = Path(__file__).resolve().parents[1] / "geo" / "geo_lookup.xlsx"
DEFAULT_GEO_LOOKUP_DISPLAY_PATH = Path("pipeline/geo/geo_lookup.xlsx")

TITLE_REGISTER_FILE_KEYWORDS = ["admin_service_title_classification_register", "title_classification_register"]

# Locked source columns from the real JobG8 export checked on 30-04
COL = {
    "job_id": "/Job/DisplayReference",
    "title": "/Job/Position",
    "advertiser_name": "/Job/AdvertiserName",
    "advertiser_type": "/Job/AdvertiserType",
    "employment_type": "/Job/EmploymentType",
    "area": "/Job/Area",
    "location": "/Job/Location",
    "apply_url": "/Job/ApplicationURL",
    "description": "/Job/Description",
    "salary_min": "/Job/SalaryMinimum",
    "salary_max": "/Job/SalaryMaximum",
    "salary_period": "/Job/SalaryPeriod",
    "salary_additional": "/Job/SalaryAdditional",
}

# There was no /Job/PostedDate column in the sample export. Keep blank unless JobG8 adds it later.
OPTIONAL_POSTED_DATE_COLUMNS = ["/Job/PostedDate", "/Job/Posted", "/Job/DatePosted"]

REQUIRED_COLUMNS = [
    COL["job_id"],
    COL["title"],
    COL["advertiser_name"],
    COL["advertiser_type"],
    COL["employment_type"],
    COL["area"],
    COL["location"],
    COL["apply_url"],
    COL["description"],
]

INCLUDE_TERMS = [
    "admin",
    "administrator",
    "administration",
    "administrative",
    "customer service",
    "receptionist",
    "office",
    "service advisor",
    "service administrator",
    "service coordinator",
    "business support",
    "data entry",
    "call handler",
    "contact centre",
    "scheduler",
    "planner",
    "booking",
    "bookings",
]

EXCLUDE_TERMS = [
    "support worker",
    "care assistant",
    "healthcare assistant",
    "health care assistant",
    "nurse",
    "teacher",
    "driver",
    "engineer",
    "warehouse",
    "operative",
    "labourer",
    "labourer",
    "manager",
    "senior manager",
    "sales executive",
    "field sales",
    "business development",
    "account manager",
]

REGION_MAP = {
    # Existing V10_3 regions
    "yorkshire - west": "Yorkshire - West",
    "yorkshire (west)": "Yorkshire - West",
    "yorkshire west": "Yorkshire - West",
    "west yorkshire": "Yorkshire - West",
    "yorkshire - south": "Yorkshire - South",
    "yorkshire (south)": "Yorkshire - South",
    "yorkshire south": "Yorkshire - South",
    "south yorkshire": "Yorkshire - South",

    # V11 North expansion regions. These map lookup.xlsx Cluster values to clean internal region names.
    "lancashire": "Lancashire",
    "greater manchester": "Greater Manchester",
    "manchester": "Greater Manchester",
    "cumbria": "Cumbria",

    # V11_4: split the old combined North East region into three publishable sub-regions.
    "north east - tyneside, wearside & northumberland": "North East - Tyneside, Wearside & Northumberland",
    "tyneside, wearside & northumberland": "North East - Tyneside, Wearside & Northumberland",
    "tyneside wearside northumberland": "North East - Tyneside, Wearside & Northumberland",
    "north east - county durham & darlington/hartlepool": "North East - County Durham & Darlington/Hartlepool",
    "county durham & darlington/hartlepool": "North East - County Durham & Darlington/Hartlepool",
    "county durham darlington hartlepool": "North East - County Durham & Darlington/Hartlepool",
    "north east - tees valley": "North East - Tees Valley",
    "tees valley": "North East - Tees Valley",
    "north east": "North East",
    "london": "London",
    "hampshire": "Hampshire",
    "surrey": "Surrey",
    "kent": "Kent",
}

# Detailed clusters that roll up into the combined public North East page.
# Tees Valley stays mapped separately in REGION_MAP for possible future use.
COMBINED_OUTPUT_REGION_MAP = {
    "North East - Tyneside, Wearside & Northumberland": "North East",
    "North East - County Durham & Darlington/Hartlepool": "North East",
}

OUTPUT_FILES = {
    "Yorkshire - West": "west-yorkshire-admin-service.json",
    "Yorkshire - South": "south-yorkshire-admin-service.json",
    "North East": "north-east-admin-service.json",
    "London": "london-admin-service.json",
    "Hampshire": "hampshire-admin-service.json",
    "Surrey": "surrey-admin-service.json",
    "Kent": "kent-admin-service.json",
}
# Loaded from the Anchor_towns sheet in geo_lookup.xlsx during main().
# No hard-coded fallback: missing or invalid configuration stops the pipeline.
ANCHOR_TOWNS: dict[str, str] = {}
SERVICE_ADMIN_HARD_SALARY_MAX_GBP = CORE_HARD_SALARY_MAX_GBP

# Owner-agreed title-specific salary review points. Values use the upper end of
# the annualised salary range and override regional Service Admin review points.
DOCUMENT_CONTROLLER_QUERY_GBP = 45_000
DOCUMENT_CONTROLLER_HARD_MAX_GBP = 45_000
COMMON_OFFICE_ROLE_QUERY_GBP = 40_000

IMPORT_EXPORT_TITLE_RE = re.compile(r"\b(?:import|export)\b", re.IGNORECASE)
IT_SUPPORT_TITLE_RE = re.compile(
    r"\b(?:database\s+administrator|systems?\s+administrator|it\s+support|it\s+help\s*desk|help\s*desk|service\s+desk\s+analyst|"
    r"product\s+support\s+analyst|software\s+(?:systems?\s+)?support|"
    r"sap\s+(?:systems?\s+)?support)\b",
    re.IGNORECASE,
)
SOFTWARE_IT_SUPPORT_RE = re.compile(
    r"\b(?:sap|software|systems?)\b.{0,45}\b(?:it\s+support|technical\s+support|"
    r"help\s*desk|service\s+desk|support\s+analyst|support\s+coordinator)\b"
    r"|\b(?:it\s+support|technical\s+support|help\s*desk|service\s+desk)\b"
    r".{0,45}\b(?:sap|software|systems?)\b",
    re.IGNORECASE | re.DOTALL,
)
PART_TIME_MARKER_RE = re.compile(r"\bpart[- ]?time\b", re.IGNORECASE)
PART_TIME_HOURS_RE = re.compile(
    r"\b(?P<low>\d{1,2}(?:\.\d+)?)\s*(?:-|–|to)\s*"
    r"(?P<high>\d{1,2}(?:\.\d+)?)\s*(?:hours?|hrs?)\s*(?:per|/)\s*week\b"
    r"|\b(?P<single>\d{1,2}(?:\.\d+)?)\s*(?:hours?|hrs?)\s*(?:per|/)\s*week\b",
    re.IGNORECASE,
)
FINANCE_PART_TIME_TITLE_RE = re.compile(
    # Match finance/accounting job titles without treating generic Account
    # Executive / Account Manager roles as finance work.
    r"\b(?:finance|financial|accounts|accounting|accountant|bookkeep(?:er|ing)|"
    r"payroll|ledger|credit\s+control(?:ler)?|billing|invoic(?:e|ing))\b",
    re.IGNORECASE,
)
MANAGER_TITLE_RE = re.compile(r"\bmanager\b", re.IGNORECASE)
PART_TIME_ELIGIBLE_MANAGER_AREA_RE = re.compile(
    r"\b(?:office|administration|administrative|admin|human\s+resources|hr|"
    r"finance|financial|accounts|accounting|payroll|bookkeep(?:er|ing)|"
    r"credit\s+control(?:ler)?|billing|invoic(?:e|ing)|service)\b",
    re.IGNORECASE,
)
ACCOUNTANT_ROLE_TITLE_RE = re.compile(
    r"\baccountants?\b|\baccounts?\s+(?:senior|semi[-\s]?senior)\b",
    re.IGNORECASE,
)
PART_TIME_ALWAYS_EXCLUDE_TITLE_RE = re.compile(
    r"\b(?:director|head|tax|audit|investment|advis(?:er|or)|consultant|paraplanner)\b",
    re.IGNORECASE,
)
PART_TIME_FTE_SALARY_RE = re.compile(
    r"\b(?:full[- ]time equivalent|FTE|pro[- ]?rata)\b", re.IGNORECASE
)
LANGUAGE_REQUIRED_TITLE_RE = re.compile(
    r"\bbilingual\b|\b(?:french|german|italian|spanish|mandarin|cantonese|arabic|"
    r"polish|portuguese|dutch|welsh|russian|ukrainian|hindi|japanese|swedish|"
    r"norwegian|danish|finnish|greek|turkish|bilingual)[- ](?:speaking|speaker)\b",
    re.IGNORECASE,
)
LANGUAGE_REQUIRED_DESCRIPTION_RE = re.compile(
    r"\b(?:must|required|essential|fluent|fluency|native|bilingual)\b.{0,100}"
    r"\b(?:french|german|italian|spanish|mandarin|cantonese|arabic|"
    r"polish|portuguese|dutch|welsh|russian|ukrainian|hindi|japanese|swedish|"
    r"norwegian|danish|finnish|greek|turkish)\b"
    r"|\b(?:french|german|italian|spanish|mandarin|cantonese|arabic|"
    r"polish|portuguese|dutch|welsh|russian|ukrainian|hindi|japanese|swedish|"
    r"norwegian|danish|finnish|greek|turkish)\b.{0,100}"
    r"\b(?:must|required|essential|fluent|fluency|native|bilingual)\b",
    re.IGNORECASE | re.DOTALL,
)

PUBLISH_THRESHOLDS = {
    "Yorkshire - West": 6,
    "Yorkshire - South": 6,
    "North East": 6,
    "London": 6,
    "Hampshire": 6,
    "Surrey": 6,
    "Kent": 6,
}

CLASSIFICATION_PRIORITY = {
    "HIGH_CONFIDENCE": 1,
    "ELASTIC_FIT": 2,
    "REVIEW_CONTEXT_DEPENDENT": 50,
    "HARD_PASS": 99,
    "OUT_OF_SCOPE": 99,
}

# Stable hard-pass title patterns for admin/service-office slice.
# These are excluded even if the slice is thin.
HARD_PASS_PATTERNS = [
    # Care/admin/service pollution from the first slice family.
    "support worker", "care assistant", "care worker", "healthcare assistant", "health care assistant",
    "homecare", "home care", "personal assistant", "residential support", "waking night",
    "nurse", "therapist", "social worker", "counsellor", "counselor", "psychologist",
    "teacher", "teaching", "school", "semh", "send", "sen ", "learning support", "teaching assistant",

    # Manual/technical/field roles.
    "driver", "drivers", "transport", "warehouse", "operative", "labourer", "laborer",
    "engineer", "technician", "mechanic", "electrician", "plumber", "fitter", "installer",
    "chef", "cook", "cleaner", "cleaning", "security guard", "production", "manufacturing",

    # Senior/management and sales-heavy roles.
    "senior manager", "general manager", "operations manager", "sales executive", "field sales",
    "business development", "account manager", "sales consultant", "telesales", "estate agent",

    # Agreed specialist-function and seniority barriers.
    "lead", "leader", "chief", "director", "head",
    "senior", "manager", "legal", "paralegal", "solicitor", "fee earner", "fee-earner", "pensions", "pension ", "ifa ", "wealth",
    "financial planning", "financial planner", "finance administrator", "credit administrator", "loan administrator",
    "paraplanner", "paraplanning", "para-planner", "para-planning", "para planner", "para planning",
    "billing administrator", "employee benefits", "payroll", "compliance", "regulatory affairs",
    "health & safety", "health and safety", "property administrator", "erp systems",
    "server administrator", "systems administrator", "asbestos administrator", "merchandising administrator",
    "freedom of information", "foi ",
]

# Owner-directed absolute hard fails. These rules run before exact title-register
# decisions so a prior include cannot admit a role the owner has ruled out.
# The planner patterns target town planning and specialist operational planning;
# they deliberately do not match Planning Administrator or planning coordinators.
ABSOLUTE_HARD_FAIL_PATTERNS = [
    "asset management coordinator", "salesforce administrator",
    "town planner", "town planning",
    "supply chain planner", "supply planner", "demand planner", "asset planner", "traffic planner",
    "linux",
    "helpdesk", "help desk", "service desk", "product support analyst",
    "recovery worker",
    "claims handler",
]

# Clear office/admin/service-support roles.
HIGH_CONFIDENCE_PATTERNS = [
    "administrator", "admin assistant", "administration assistant", "administrative assistant",
    "office administrator", "office assistant", "office support", "clerical", "data entry",
    "admin officer", "administration officer", "administrative officer",
    "admin support officer", "administration support officer", "administrative support",
    "admin clerk", "administration clerk", "office admin", "service admin",
    "business support admin", "project admin support", "purchasing admin",
    "customer support admin", "customer service support", "team assistant",
    "medical reception", "reception cover", "secretarial",
    "receptionist", "front of house", "secretary", "personal secretary", "pa to",
    "customer service advisor", "customer service adviser", "customer service assistant",
    "customer service administrator", "customer support advisor", "client service advisor",
    "call handler", "contact centre", "call centre", "service advisor", "service adviser",
    "service administrator", "service coordinator", "service co-ordinator", "business support officer",
    "business support administrator", "bookings administrator", "booking coordinator", "scheduler",
    "assistant accountant", "assistant management accountant", "management accountant assistant", "accounting assistant", "accountancy assistant", "accounts assistant",
    "finance assistant", "junior accountant", "junior bookkeeper", "bookkeeper", "credit controller",
    "payroll administrator", "payroll assistant", "payroll clerk", "payroll coordinator",
    "legal administrator", "legal assistant",
]

# Adjacent credible admin/service roles; useful for filling a thin slice but should not outrank HC.
ELASTIC_FIT_PATTERNS = [
    "coordinator", "co-ordinator", "planner", "scheduler", "recruitment administrator",
    "hr assistant", "hr administrator", "payroll administrator", "accounts assistant", "finance assistant",
    "procurement assistant", "purchasing assistant", "sales administrator", "sales support",
    "complaints handler", "claims handler",
    "case administrator", "document controller", "compliance administrator",
]

# Practical finance, payroll and legal-administration roles are valid
# office-work candidates even though their titles contain words that
# historically sat in the specialist hard-pass list. Legal practitioner titles
# remain excluded. Keep this list deliberately title-specific.
PRACTICAL_ROLE_PATTERNS = [
    "assistant accountant", "assistant management accountant", "management accountant assistant", "accounting assistant", "accountancy assistant",
    "accounts assistant", "finance assistant", "junior accountant", "junior bookkeeper",
    "bookkeeper", "credit controller", "payroll administrator", "payroll assistant",
    "payroll clerk", "payroll coordinator", "legal administrator", "legal assistant",
]

ACCOUNTANT_ASSISTANT_TITLE_RE = re.compile(
    r"\b(?:assistant\s+(?:management\s+)?accountant|"
    r"management\s+accountant\s+assistant)\b",
    re.IGNORECASE,
)
MANDATORY_PROFESSIONAL_QUALIFICATION_RE = re.compile(
    r"(?:"
    r"\b(?:must|required|essential|mandatory|minimum requirement)\b.{0,100}"
    r"\b(?:acca|aca|cima)\b"
    r"|"
    r"\b(?:acca|aca|cima)\b.{0,100}"
    r"\b(?:must|required|essential|mandatory|minimum requirement)\b"
    r")",
    re.IGNORECASE | re.DOTALL,
)
QUALIFICATION_SIGNAL_RE = re.compile(
    r"\b(?:acca|aca|cima|aat|qualification|qualified|professional body)\b",
    re.IGNORECASE,
)
PREFERRED_QUALIFICATION_RE = re.compile(
    r"\b(?:preferred|desirable|advantageous|ideally|would be useful|optional|"
    r"study support|working towards|part[- ]qualified)\b",
    re.IGNORECASE,
)
NON_NUMERIC_SALARY_RE = re.compile(
    r"\b(?:competitive|dependent on experience|depending on experience|doe)\b",
    re.IGNORECASE,
)

# Exact review titles can be added here after manual QA. Keep empty in V1.
REVIEW_CONTEXT_DEPENDENT_TITLES: set[str] = set()



# Decode intact UTF-8 punctuation fragments within otherwise valid Unicode.
# Whole-string conversion fails when an advert mixes correct Unicode and
# misdecoded Windows-1252/Latin-1 characters.
_UTF8_CONTINUATION_CHARS = "".join(chr(i) for i in range(0x80, 0xC0)) + "".join(
    bytes([i]).decode("cp1252", errors="ignore") for i in range(0x80, 0xC0)
)
_UTF8_PUNCTUATION_FRAGMENT = re.compile(
    r"â[" + re.escape(_UTF8_CONTINUATION_CHARS) + r"]{2}"
)


def repair_utf8_punctuation_fragments(text: str) -> str:
    def decode(match: re.Match[str]) -> str:
        fragment = match.group()
        try:
            raw = bytes(
                ord(char) if 0x80 <= ord(char) <= 0xBF else char.encode("cp1252")[0]
                for char in fragment
            )
            repaired = raw.decode("utf-8", errors="strict")
        except (UnicodeEncodeError, UnicodeDecodeError, ValueError, IndexError):
            return fragment
        # Only recover the actual Unicode punctuation/symbol/format codepoint
        # represented by the bytes. Never guess a missing byte.
        return repaired if len(repaired) == 1 else fragment

    return _UTF8_PUNCTUATION_FRAGMENT.sub(decode, text)


def fix_encoding(value: Any) -> Any:
    """
    Repair common mojibake from UTF-8 text misread as Windows/Latin-1.

    Examples fixed:
      Â£ -> £
      â€“ -> –
      â€™ -> '
      CafÃ© -> Café
    """
    if not isinstance(value, str):
        return value

    text = value

    def marker_score(s: str) -> int:
        markers = ["Â", "â", "Ã", "�", "¢", "€"]
        return sum(s.count(m) for m in markers)

    # Try latin1/cp1252 -> utf-8 repair twice to catch double-encoded text.
    for _ in range(2):
        for enc in ("latin1", "cp1252"):
            try:
                repaired = text.encode(enc, errors="strict").decode("utf-8", errors="strict")
                if marker_score(repaired) < marker_score(text):
                    text = repaired
            except (UnicodeEncodeError, UnicodeDecodeError):
                pass

    text = repair_utf8_punctuation_fragments(text)

    replacements = {
        "Â£": "£",
        "Â": "",
        "â€“": "–",
        "â€”": "—",
        "â€˜": "'",
        "â€™": "'",
        "â€œ": '"',
        "â€�": '"',
        "â€": '"',
        "â€¢": "•",
        "â€¦": "...",
        "Ã©": "é",
        "Ã¨": "è",
        "Ã¡": "á",
        "Ã ": "à",
        "Ã¶": "ö",
        "Ã¼": "ü",
        "Ã±": "ñ",
        "&nbsp;": " ",
    }

    for bad, good in replacements.items():
        text = text.replace(bad, good)

    return text
    """
    Repair common mojibake from UTF-8 text misread as Windows/Latin-1/CP1252.

    Keeps already-correct Unicode such as Café unchanged, while repairing cases like:
      CafÃ© -> Café
      Â£    -> £
      â€“   -> –
      â€¢   -> •
    """
    if not isinstance(value, str):
        return value

    text = value

    def mojibake_score(s: str) -> int:
        markers = [
            "Â", "Ã", "â€", "â€“", "â€”", "â€¢", "â€¦", "â?", "�",
            "Ã¢", "â€˜", "â€™", "â€œ", "â€�",
        ]
        return sum(s.count(marker) for marker in markers)

    # Try the common repair routes, but only accept a candidate if it reduces
    # mojibake markers. This avoids damaging already-correct accented text.
    candidates = [text]
    for source_encoding in ("latin1", "cp1252"):
        try:
            candidates.append(text.encode(source_encoding).decode("utf-8"))
        except (UnicodeEncodeError, UnicodeDecodeError):
            pass

    text = min(candidates, key=mojibake_score)

    # Safety-net replacements for common JobG8/export artefacts that may not
    # round-trip cleanly through encode/decode repair.
    replacements = {
        "Â£": "£",
        "Â ": " ",
        "Â": "",
        "â€“": "–",
        "â€”": "—",
        "â€˜": "'",
        "â€™": "'",
        "â€œ": '"',
        "â€�": '"',
        "â€": '"',
        "â€¢": "•",
        "â€¦": "...",
        "Ã©": "é",
        "Ã¨": "è",
        "Ã¡": "á",
        "Ãà": "à",
        "Ã ": "à",
        "Ã¶": "ö",
        "Ã¼": "ü",
        "Ã±": "ñ",
        "Ã¢": "â",
        "&nbsp;": " ",
        "\u00a0": " ",
    }

    for bad, good in replacements.items():
        text = text.replace(bad, good)

    return text

def clean_string(value: Any) -> str:
    return fix_encoding(norm(value))


def clean_record_strings(item: dict[str, Any]) -> dict[str, Any]:
    """Apply encoding cleanup to every string field in a JSON object."""
    cleaned: dict[str, Any] = {}
    for key, value in item.items():
        cleaned[key] = fix_encoding(value) if isinstance(value, str) else value
    return cleaned


def norm(value: Any) -> str:
    if value is None or pd.isna(value):
        return ""
    return fix_encoding(str(value).strip())


def norm_key(value: Any) -> str:
    return re.sub(r"\s+", " ", norm(value).lower())


class DescriptionCleaner(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []
        self.skip_depth = 0
        self.in_li = False

    def _append_break(self) -> None:
        if self.parts and not self.parts[-1].endswith("\n"):
            self.parts.append("\n")

    def _append_block_break(self) -> None:
        if not self.parts:
            return
        joined = "".join(self.parts)
        if joined.endswith("\n\n"):
            return
        if joined.endswith("\n"):
            self.parts.append("\n")
        else:
            self.parts.append("\n\n")

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()

        if tag in {"script", "style", "noscript"}:
            self.skip_depth += 1
            return

        if self.skip_depth:
            return

        # Drop tracking pixels / invisible image tags entirely.
        if tag == "img":
            return

        if tag == "li":
            self._append_break()
            self.parts.append("- ")
            self.in_li = True
            return

        if tag == "br":
            self._append_break()
            return

        # Avoid creating paragraph gaps inside list items such as <li><p>Text</p></li>.
        if self.in_li and tag in {"p", "div"}:
            return

        if tag in {"p", "div", "section", "article", "h1", "h2", "h3", "h4"}:
            self._append_block_break()

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()

        if tag in {"script", "style", "noscript"} and self.skip_depth:
            self.skip_depth -= 1
            return

        if self.skip_depth:
            return

        if tag == "li":
            self.in_li = False
            self._append_break()
            return

        if self.in_li and tag in {"p", "div"}:
            return

        if tag in {"p", "div", "section", "article", "h1", "h2", "h3", "h4", "ul", "ol"}:
            self._append_block_break()

    def handle_data(self, data: str) -> None:
        if self.skip_depth:
            return

        text = fix_encoding(unescape(data))
        text = text.replace("\u00a0", " ")

        # Inline bullet separators from pasted HTML/email markup.
        # Keep compact list breaks rather than rendering literal corrupted bullets.
        text = re.sub(r"\s*(?:[•·▪■◦]|â€¢|“¢|\"¢)+\s*", "\n- ", text)

        self.parts.append(text)

    def get_text(self) -> str:
        text = "".join(self.parts)
        text = fix_encoding(text)

        text = re.sub(r"\r\n|\r", "\n", text)

        # Repair common missing-space joins from stripped HTML.
        text = re.sub(r"([a-z])(\d)", r"\1 \2", text)
        text = re.sub(r"(\d)([A-Z])", r"\1 \2", text)
        text = re.sub(r"([a-z])\(([A-Z])", r"\1 (\2", text)
        text = re.sub(r"\b(at|for|with|in|on|to)([A-Z][a-z])", r"\1 \2", text)

        # Normalise whitespace without destroying intended paragraph/list breaks.
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n[ \t]+", "\n", text)
        text = re.sub(r"[ \t]+\n", "\n", text)

        # Remove empty/orphan bullets or separator-only lines.
        text = re.sub(r"(?m)^[ \t]*[-–—•·▪■◦][ \t]*$", "", text)
        text = re.sub(r"(?m)^[ \t]*[|][ \t]*$", "", text)

        # Compact heading -> bullet spacing and list spacing.
        text = re.sub(r"([^\n])\n{2,}(- )", r"\1\n\2", text)
        text = re.sub(r"(?m)^- (.+)\n{2,}(?=- )", r"- \1\n", text)

        # Prevent giant paragraph gaps.
        text = re.sub(r"\n{3,}", "\n\n", text)

        return text.strip()

def clean_description(html: str) -> str:
    try:
        from .shared_family_selection import strip_feed_junk
    except ImportError:
        from shared_family_selection import strip_feed_junk
    parser = DescriptionCleaner()
    parser.feed(norm(html))
    parser.close()

    text = parser.get_text()

    # Remove stray standalone/question-mark artifacts at paragraph starts.
    text = re.sub(r"(?m)^[ \t]*\?[ \t]+(?=[A-Z])", "", text)
    text = re.sub(r"(?m)^[ \t]*\?[ \t]*$", "", text)

    # Remove dangling separators left behind by malformed HTML.
    text = re.sub(r"(?m)^[ \t]*[|•·▪■◦][ \t]*$", "", text)
    text = re.sub(r"(?m)^[ \t]*[-–—][ \t]*$", "", text)

    # Final compacting pass for heading/list output.
    text = re.sub(r"([^\n])\n{2,}(- )", r"\1\n\2", text)
    text = re.sub(r"(?m)^- (.+)\n{2,}(?=- )", r"- \1\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return strip_feed_junk(text).strip()



def make_description_preview(raw_description: Any, max_chars: int = 350) -> str:
    """Short cleaned description preview for decision-report.csv only."""
    text = clean_description(norm(raw_description))
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rstrip() + "..."

def read_table(path: Path) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path, dtype=str)
    if suffix == ".csv":
        return pd.read_csv(path, dtype=str)
    raise ValueError(f"Unsupported file type: {path.name}")


def find_input_file(keywords: list[str], exclude: Path | None = None) -> Path:
    """Find the JobG8 input file inside /input without treating title registers as daily uploads."""
    files = [
        p
        for p in INPUT_DIR.iterdir()
        if p.suffix.lower() in {".xlsx", ".xls", ".csv"}
        and not p.name.startswith("~$")
    ]
    if exclude:
        files = [p for p in files if p.resolve() != exclude.resolve()]
    files = [
        p
        for p in files
        if not any(keyword in p.name.lower() for keyword in TITLE_REGISTER_FILE_KEYWORDS)
    ]
    matches = [p for p in files if any(k in p.name.lower() for k in keywords)]
    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        raise SystemExit("STOP: multiple matching input files found: " + ", ".join(p.name for p in matches))
    if len(files) == 1:
        return files[0]
    raise SystemExit(
        "STOP: could not identify the JobG8 input file clearly. Put ONE JobG8 export in /input, "
        "with a name including 'jobg8'."
    )




def read_xlsx_sheet(path: Path, sheet_name: str | int = 0, nrows: int | None = None) -> pd.DataFrame:
    """Read one XLSX sheet using pandas when available, with a stdlib fallback for the local shim."""
    try:
        return pd.read_excel(path, dtype=str, nrows=nrows, sheet_name=sheet_name)
    except TypeError:
        pass

    import zipfile
    from html import unescape
    from xml.etree import ElementTree as ET

    def namespace(tag: str) -> str:
        return tag[1:].split("}", 1)[0] if tag.startswith("{") else ""

    def column_index(cell_ref: str) -> int:
        value = 0
        for char in "".join(ch for ch in cell_ref if ch.isalpha()):
            value = value * 26 + ord(char.upper()) - ord("A") + 1
        return value or 1

    with zipfile.ZipFile(path) as archive:
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        workbook_ns = namespace(workbook.tag)
        rels = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        rels_ns = namespace(rels.tag)
        rel_targets = {rel.attrib.get("Id"): rel.attrib.get("Target", "").lstrip("/") for rel in rels.findall(f"{{{rels_ns}}}Relationship")}
        sheets = workbook.findall(f"{{{workbook_ns}}}sheets/{{{workbook_ns}}}sheet")
        if isinstance(sheet_name, int):
            sheet = sheets[sheet_name]
        else:
            sheet = next((candidate for candidate in sheets if candidate.attrib.get("name") == sheet_name), None)
            if sheet is None:
                raise ValueError(f"worksheet named {sheet_name!r} not found")
        rel_id = sheet.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
        sheet_path = rel_targets.get(rel_id, "")
        if not sheet_path.startswith("xl/"):
            sheet_path = "xl/" + sheet_path

        shared_strings: list[str] = []
        if "xl/sharedStrings.xml" in archive.namelist():
            shared_root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            shared_ns = namespace(shared_root.tag)
            for item in shared_root.findall(f"{{{shared_ns}}}si"):
                shared_strings.append(unescape("".join(node.text or "" for node in item.findall(f".//{{{shared_ns}}}t"))))

        root = ET.fromstring(archive.read(sheet_path))
    sheet_ns = namespace(root.tag)
    rows: list[list[str]] = []
    for row_node in root.findall(f".//{{{sheet_ns}}}sheetData/{{{sheet_ns}}}row"):
        row_values: list[str] = []
        for cell in row_node.findall(f"{{{sheet_ns}}}c"):
            while len(row_values) < column_index(cell.attrib.get("r", "")) - 1:
                row_values.append("")
            cell_type = cell.attrib.get("t")
            if cell_type == "inlineStr":
                value = unescape("".join(node.text or "" for node in cell.findall(f".//{{{sheet_ns}}}t")))
            else:
                value_node = cell.find(f"{{{sheet_ns}}}v")
                value = value_node.text if value_node is not None else ""
                if cell_type == "s" and value:
                    value = shared_strings[int(value)] if int(value) < len(shared_strings) else ""
            row_values.append(value or "")
        rows.append(row_values)
        if nrows == 0 and rows:
            break
        if nrows is not None and nrows > 0 and len(rows) > nrows:
            break
    if not rows:
        return pd.DataFrame([])
    columns = [str(cell or "") for cell in rows[0]]
    if nrows == 0:
        return pd.DataFrame([], columns=columns)
    data_rows = []
    for row in rows[1:]:
        padded = row + [""] * max(0, len(columns) - len(row))
        data_rows.append({columns[idx]: padded[idx] if idx < len(padded) else "" for idx in range(len(columns))})
    return pd.DataFrame(data_rows, columns=columns)


def load_anchor_towns(path: Path, category: str) -> dict[str, str]:
    """Load one category's authoritative region -> anchor-town mapping."""
    required_columns = {"region", "category", "anchor_town"}
    try:
        anchor_df = read_xlsx_sheet(path, sheet_name="Anchor_towns")
    except Exception as exc:
        raise SystemExit(
            "STOP: default geo lookup file must contain an Anchor_towns sheet "
            "with columns named exactly: region, category, anchor_town "
            f"({DEFAULT_GEO_LOOKUP_DISPLAY_PATH})"
        ) from exc

    if not required_columns.issubset(set(anchor_df.columns)):
        raise SystemExit(
            "STOP: Anchor_towns sheet must contain columns named exactly: "
            "region, category, anchor_town "
            f"({DEFAULT_GEO_LOOKUP_DISPLAY_PATH})"
        )

    anchors: dict[str, str] = {}
    for _, row in anchor_df.iterrows():
        row_category = norm_key(row.get("category"))
        if row_category != norm_key(category):
            continue
        region = norm(row.get("region"))
        anchor_town = norm(row.get("anchor_town"))
        if not region and not anchor_town:
            continue
        if not region or not anchor_town:
            raise SystemExit(
                f"STOP: Anchor_towns contains a partial row for category {category!r}."
            )
        if region in anchors:
            raise SystemExit(
                f"STOP: Anchor_towns contains duplicate rows for region {region!r} "
                f"and category {category!r}."
            )
        anchors[region] = anchor_town

    required_regions = set(OUTPUT_FILES)
    missing_regions = sorted(required_regions - set(anchors))
    unexpected_regions = sorted(set(anchors) - required_regions)
    if missing_regions:
        raise SystemExit(
            f"STOP: Anchor_towns is missing required {category} region(s): "
            + ", ".join(missing_regions)
        )
    if unexpected_regions:
        raise SystemExit(
            f"STOP: Anchor_towns contains unsupported {category} region(s): "
            + ", ".join(unexpected_regions)
        )

    return anchors


def _table_has_columns(path: Path, required: set[str], sheet_name: str | int = 0) -> bool:
    """Cheap header check used to identify geo lookup files safely."""
    try:
        if path.suffix.lower() in {".xlsx", ".xls"}:
            cols = set(read_xlsx_sheet(path, sheet_name=sheet_name, nrows=0).columns)
        elif path.suffix.lower() == ".csv":
            cols = set(pd.read_csv(path, dtype=str, nrows=0).columns)
        else:
            return False
    except Exception:
        return False
    return required.issubset(cols)


def _candidate_tables(search_dirs: list[Path]) -> list[Path]:
    """Return unique spreadsheet/CSV candidates from the supplied folders."""
    seen: set[Path] = set()
    candidates: list[Path] = []
    for directory in search_dirs:
        if not directory.exists() or not directory.is_dir():
            continue
        for candidate in directory.iterdir():
            if candidate.suffix.lower() not in {".xlsx", ".xls", ".csv"}:
                continue
            if candidate.name.startswith("~$"):
                continue
            resolved = candidate.resolve()
            if resolved in seen:
                continue
            seen.add(resolved)
            candidates.append(candidate)
    return candidates


def _unique_paths(paths: list[Path]) -> list[Path]:
    seen: set[Path] = set()
    unique: list[Path] = []
    for path in paths:
        resolved = path.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        unique.append(path)
    return unique


def find_lookup_file(job_file: Path) -> Path:
    """Return the shared Ontap geo lookup workbook.

    The daily /input folder is intentionally not searched for geography files.
    pipeline/geo/lookup.xlsx is the single source of truth; bad or missing
    places should be fixed there rather than by supplying per-run lookup files.
    """
    del job_file  # kept for backwards-compatible call sites.
    if not DEFAULT_GEO_LOOKUP_PATH.exists():
        raise SystemExit(
            "STOP: could not find the default geo lookup file at "
            f"{DEFAULT_GEO_LOOKUP_DISPLAY_PATH}. The lookup file must contain columns named exactly: Area, Cluster."
        )
    if not _table_has_columns(DEFAULT_GEO_LOOKUP_PATH, {"Area", "Cluster"}):
        raise SystemExit(
            "STOP: default geo lookup file must contain columns named exactly: Area, Cluster "
            f"({DEFAULT_GEO_LOOKUP_DISPLAY_PATH})"
        )
    if not _table_has_columns(DEFAULT_GEO_LOOKUP_PATH, {"Status", "Location", "Cluster"}, sheet_name="LocationFallback"):
        raise SystemExit(
            "STOP: default geo lookup file must contain a LocationFallback sheet with columns named exactly: "
            "Status, Location, Cluster "
            f"({DEFAULT_GEO_LOOKUP_DISPLAY_PATH})"
        )
    return DEFAULT_GEO_LOOKUP_PATH

def validate_job_columns(df: pd.DataFrame) -> None:
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise SystemExit("STOP: missing required JobG8 column(s): " + ", ".join(missing))


def build_lookup(lookup_df: pd.DataFrame) -> dict[str, str]:
    if "Area" not in lookup_df.columns or "Cluster" not in lookup_df.columns:
        raise SystemExit("STOP: lookup file must contain columns named exactly: Area, Cluster")

    lookup: dict[str, str] = {}
    for _, row in lookup_df.iterrows():
        area = norm_key(row.get("Area"))
        cluster = norm_key(row.get("Cluster"))
        if not area:
            continue
        region = REGION_MAP.get(cluster)
        if region:
            lookup[area] = region
    if not lookup:
        raise SystemExit("STOP: lookup file contains no supported V11 region areas after mapping Cluster values.")
    return lookup


def build_location_fallback_lookup(fallback_df: pd.DataFrame) -> dict[str, str]:
    required = {"Status", "Location", "Cluster"}
    if not required.issubset(set(fallback_df.columns)):
        raise SystemExit("STOP: LocationFallback sheet must contain columns named exactly: Status, Location, Cluster")

    lookup: dict[str, str] = {}
    for _, row in fallback_df.iterrows():
        if norm_key(row.get("Status")) != "auto":
            continue
        location = norm_key(row.get("Location"))
        cluster = norm_key(row.get("Cluster"))
        if not location or not cluster:
            continue
        region = REGION_MAP.get(cluster)
        if region:
            lookup[location] = region
    return lookup


def area_is_unusable(area: str) -> bool:
    # JobG8's generic Area="City" is not London geography.  Prefer the precise
    # Location fallback (for example Sheffield, Belfast or Liverpool).
    return norm_key(area) in {"", "not specified", "unknown", "city"}


def included_by_title(title: str) -> tuple[bool, str]:
    t = norm_key(title)
    include_hits = [term for term in INCLUDE_TERMS if term in t]
    exclude_hits = [term for term in EXCLUDE_TERMS if term in t]
    if not include_hits:
        return False, "failed filter: no include term"
    if exclude_hits:
        return False, "failed filter: excluded keyword " + ", ".join(exclude_hits)
    return True, "role_match: " + ", ".join(include_hits)


def format_number(value: Any) -> str:
    raw = norm(value)
    if raw == "":
        return ""
    try:
        number = float(raw)
    except ValueError:
        return raw
    if number.is_integer():
        return str(int(number))
    return str(number).rstrip("0").rstrip(".")


def salary_numbers_for_period_check(*values: Any) -> list[float]:
    """Return numeric salary values only, used for salary-period sanity checks."""
    nums: list[float] = []
    for value in values:
        raw = norm(value)
        if not raw:
            continue
        try:
            nums.append(float(raw))
        except ValueError:
            continue
    return nums


def normalise_salary_period(row: pd.Series) -> str:
    """
    Normalise JobG8 salary period with a guard for bad period labels.

    JobG8 exports can label small hourly-looking rates such as 14-15 as annual.
    That produces impossible display text like '£14 - £15 per year'.
    V7 treats annual values below £1,000 as hourly, because a UK annual salary
    below £1,000 is not a credible job salary but £14-£15 is a credible hourly rate.
    """
    period = norm(row.get(COL["salary_period"])).lower()
    nums = salary_numbers_for_period_check(row.get(COL["salary_min"]), row.get(COL["salary_max"]))
    max_num = max(nums) if nums else None

    if period in {"annual", "year", "yearly", "annum"} and max_num is not None and max_num < 1000:
        return "hourly"

    return period


def clean_salary_additional(value: Any) -> str:
    """Clean /Job/SalaryAdditional before adding it to salary_text."""
    raw = norm(value)
    if not raw:
        return ""

    had_mojibake = any(marker in raw for marker in ["Â", "Ã", "â", "�", "?", "¢"])
    text = fix_encoding(unescape(raw))
    text = text.replace("\u00a0", " ")

    # Normalise specific corrupted currency/bullet fragments seen in JobG8 exports.
    text = re.sub(r"(?:Ã¢|â)\s*[\"'“”]?\s*\??", "", text)
    text = text.replace("�", "")
    text = text.replace("¢", "")
    text = re.sub(r"\s+", " ", text).strip()

    # If a corrupted salary amount appears before a useful parenthetical addition,
    # drop the duplicate/bad amount and keep the useful note.
    # Example: â?32.920 (Inc. sleep-ins) -> Inc. sleep-ins
    if had_mojibake:
        text = re.sub(r"^[^A-Za-z(]*\d[\d,\.\s]*(?=\()", "", text).strip()
        m = re.fullmatch(r"\(([^)]{2,})\)", text)
        if m:
            text = m.group(1).strip()

    text = text.strip(" -–—,;")
    if not text or text.lower() == "not provided":
        return ""

    # Do not pass through fragments that still visibly contain mojibake markers.
    if any(marker in text for marker in ["Â", "Ã", "â", "�", "¢"]):
        return ""

    return text


def extract_salary_from_description(raw_description: Any) -> str:
    """
    Secondary salary fallback for JobG8 rows where structured salary columns are blank.

    Safety rules:
    - prefer explicit £ amounts with a nearby pay period from /Job/Description;
    - also accept a tightly-scoped annual line such as "Up to 28,000" or
      "Salary: 32,500" when the whole line is only a salary statement;
    - never infer from similar roles, title, employer, or location;
    - return blank if no clear explicit salary phrase is present.
    """
    raw = norm(raw_description)
    if not raw:
        return ""

    cleaned = clean_description(raw)
    if not cleaned:
        return ""

    # Some JobG8 advertisers omit both the pound sign and pay-period field but
    # put a standalone annual salary statement in the advert body. Keep this
    # deliberately strict: the whole line must be salary-shaped, and values
    # without an explicit period need an "Up to" or "Salary" cue.
    annual_line = re.compile(
        r"^\s*(?:(?P<salary>salary)\s*:?\s*)?"
        r"(?:(?P<prefix>up\s+to|from)\s+)?"
        r"(?P<amount>\d{2,3}(?:,\d{3})+)"
        r"(?:\s*(?P<period>per\s+annum|per\s+year|a\s+year|annually|annual|p\.?a\.?))?"
        r"\s*$",
        flags=re.IGNORECASE,
    )
    for line in cleaned.splitlines():
        match = annual_line.match(line)
        if not match:
            continue
        if not match.group('period') and not (match.group('salary') or match.group('prefix')):
            continue
        amount_text = match.group('amount')
        amount_value = int(amount_text.replace(',', ''))
        if not 10_000 <= amount_value <= 250_000:
            continue
        prefix = (match.group('prefix') or '').lower()
        if prefix.startswith('up'):
            return f"Up to £{amount_text} per year"
        if prefix == 'from':
            return f"From £{amount_text} per year"
        return f"£{amount_text} per year"

    # Recover annual salary headings without a period (including k shorthand).
    # Currency, plausible annual amounts and a salary-shaped line are required;
    # budgets, turnover, project values and small benefit amounts are not pay.
    annual_amount = r"£\s*(?:\d{1,3}(?:,\d{3})+(?:\.\d{1,2})?|\d{5,6}(?:\.\d{1,2})?|\d{2,3}(?:\.\d{1,2})?k)(?![\w\d]|[,.]\d)"
    annual_range = rf"{annual_amount}(?:\s*(?:-|–|—|to)\s*{annual_amount.replace('£', '£?')})?"
    bound_pattern = r"\b(up\s+to|starting\s+(?:at|from)|from|at\s+least)\s*$"
    for line in cleaned.splitlines():
        if re.search(r"\b(?:budget|turnover|revenue|project\s+value|portfolio|sales\s+target|OTE|on.target.earnings)\b", line, re.IGNORECASE):
            continue
        found = re.search(annual_range, line, re.IGNORECASE)
        if not found:
            continue
        prefix = line[:found.start()].strip(" -:•")
        suffix = line[found.end():].strip()
        salary_cue = re.search(r"\b(?:salary|pay|remuneration)\b", prefix, re.IGNORECASE)
        fte_cue = re.match(r"(?:FTE|pro[- ]?rata|full[- ]time equivalent)\b", suffix, re.IGNORECASE)
        bound = re.search(bound_pattern, prefix, re.IGNORECASE)
        standalone = not prefix or (bound is not None and bound.start() == 0 and
                                     bool(re.match(r"^(?:$|(?:per year|per annum|DOE|depending on experience|p\.?a\.?)(?:\b|$))", suffix, re.IGNORECASE)))
        if not (salary_cue or fte_cue or standalone):
            continue
        # Leave explicit monthly/daily/hourly phrases to the period-aware path.
        if re.match(r"(?:per\s+(?:hour|hr|day|week|month)|p/?h|hourly|daily|weekly|monthly)\b", suffix, re.IGNORECASE):
            continue
        # A salary heading sometimes loses its range delimiter during feed export.
        # Only recover adjacent, explicitly GBP-denominated amounts when the
        # heading labels salary and the second amount is followed by pay wording.
        phrase_text = found.group()
        adjacent = re.match(rf"\s+({annual_amount})(?=\s*(?:$|DOE\b|depending on experience\b|per year\b|per annum\b))", line[found.end():], re.IGNORECASE)
        if salary_cue and adjacent and phrase_text.count("£") == 1 and not re.search(r"[-–—]|\bto\b", phrase_text):
            phrase_text += adjacent.group(0)
        amounts = re.findall(r"([\d,]+(?:\.\d+)?)(k)?", phrase_text, re.IGNORECASE)
        values = [float(n.replace(',', '')) * (1000 if k else 1) for n,k in amounts]
        if not all(10_000 <= n <= 1_000_000 for n in values):
            continue
        if len(values) > 1 and values != sorted(values):
            continue
        phrase = " - ".join(f"£{n:,.2f}".rstrip('0').rstrip('.') for n in values)
        if len(values) == 1 and bound:
            qualifier = "Up to" if bound.group(1).lower().startswith("up") else "From"
            phrase = f"{qualifier} {phrase}"
        basis = f" ({fte_cue.group(0)})" if fte_cue else ""
        return f"{phrase} per year{basis}"

    text = re.sub(r"\s+", " ", cleaned).strip()
    # No word boundary exists between a numeric rate and 'ph'. Normalise the
    # tightly scoped currency-rate shorthand before the existing phrase parser.
    text = re.sub(r"(£\s*\d[\d,.]*)\s*(?:ph|p/h)\b", r"\1 per hour", text, flags=re.IGNORECASE)
    if not text:
        return ""

    # Some JobG8 adverts state hourly pay as a bare rate such as 12.71ph.
    # Accept only this explicit hourly shorthand when there is no currency sign;
    # unrelated bare numbers and pH measurements are not salary evidence.
    if "£" not in text:
        unmarked_hourly = re.search(
            r"(?<![\w£])(?P<rate>\d{1,3}(?:,\d{3})*(?:\.\d{1,2})?)\s*(?:ph|PH|per\s+hour|per\s+hr)\b",
            text,
        )
        if not unmarked_hourly:
            return ""
        rate = unmarked_hourly.group("rate").replace(",", "")
        return f"£{rate} per hour"

    amount = r"£\s*\d{1,3}(?:,\d{3})*(?:\.\d{1,2})?"
    range_amount = rf"{amount}(?:\s*(?:-|–|—|to)\s*{amount.replace('£', '£?')})?"
    period = (
        r"(?:"
        r"per\s+(?:hour|hr|annum|year|sleep[- ]?in|shift|week|month|day)"
        r"|an\s+hour|a\s+year"
        # Do not attach the label "Hourly rate" to a preceding annual amount,
        # e.g. "Salary: £13,928.53 Hourly rate: £13.35 per hour".
        r"|p/?h|ph|hourly(?!\s+rate)|annually|annual"
        r")"
    )
    salary_phrase = rf"{range_amount}\s*(?:{period})"
    step = r"(?:[^£.!?]{0,60}\b)?(?:increasing|rising)\s+to"
    chained_salary_phrase = rf"{salary_phrase}(?:\s*(?:\+|and|plus|{step})\s*{salary_phrase})*"

    match = re.search(chained_salary_phrase, text, flags=re.IGNORECASE)
    if not match:
        return ""

    extracted = match.group(0).strip(" .;,:")
    bound = re.search(bound_pattern, text[:match.start()], re.IGNORECASE)
    if bound and not re.search(r"[-–—]|\bto\b|\b(?:plus|and|rising|increasing)\b", extracted, re.IGNORECASE):
        extracted = ("Up to " if bound.group(1).lower().startswith("up") else "From ") + extracted
    extracted = re.sub(r"\s+", " ", extracted)
    extracted = re.sub(r"£\s+", "£", extracted)
    extracted = re.sub(r"((?:-|–|—|to)\s*)(\d[\d,.]*)", r"\1£\2", extracted)
    extracted = re.sub(r"\bph\b", "per hour", extracted, flags=re.IGNORECASE)
    extracted = re.sub(r"\bp/h\b", "per hour", extracted, flags=re.IGNORECASE)
    extracted = re.sub(r"\bannually\b", "per year", extracted, flags=re.IGNORECASE)
    extracted = re.sub(r"\bannual\b", "per year", extracted, flags=re.IGNORECASE)
    extracted = re.sub(r"\ban hour\b", "per hour", extracted, flags=re.IGNORECASE)
    extracted = re.sub(r"\ba year\b", "per year", extracted, flags=re.IGNORECASE)
    extracted = re.sub(r"sleep[ -]in", "sleep-in", extracted, flags=re.IGNORECASE)

    if "£" not in extracted:
        return ""
    if not re.search(r"\b(per hour|per hr|per annum|per year|per sleep-in|per shift|per week|per month|per day|hourly)\b", extracted, flags=re.IGNORECASE):
        return ""

    return fix_encoding(extracted)

def extract_advertised_pay_wording(raw_description: Any) -> str:
    """Only explicit pay phrases count; competitive workplace/benefits do not."""
    text = re.sub(r"\s+", " ", clean_description(raw_description))
    wording = r"(?:competitive(?:\s*,?\s*(?:depending|dependent)\s+on\s+experience)?|DOE|negotiable|depending\s+on\s+experience|dependent\s+on\s+experience|commensurate\s+with\s+experience)"
    match = re.search(rf"\b(?:salary|pay|rate|remuneration)\s*[:\-]?\s*({wording})\b|\b({wording})\s+(?:salary|pay|rate|remuneration)\b", text, re.IGNORECASE)
    return (match.group(1) or match.group(2)).strip() if match else ""


def build_salary_details(row: pd.Series) -> tuple[str, str]:
    """Return deterministic salary_text plus source marker for decision-report QA."""
    low,high,explicit_period=explicit_salary_fields(row.get(COL["salary_min"]),row.get(COL["salary_max"]))
    mn = format_number(low)
    mx = format_number(high)
    period = explicit_period or normalise_salary_period(row)
    additional = clean_salary_additional(row.get(COL["salary_additional"]))

    if not mn and not mx:
        # A numeric supplier amount retains priority, including a numeric
        # SalaryAdditional value. Generic benefits/competitive wording must not
        # conceal an explicit numeric rate in the advert.
        additional_has_amount = bool(re.search(r"\d", additional))
        if additional and additional_has_amount:
            return fix_encoding(additional), "structured"
        fallback = extract_salary_from_description(row.get(COL["description"]))
        if fallback:
            if additional:
                fallback = f"{fallback} ({additional})"
            return fallback, "description_fallback"
        if additional:
            return fix_encoding(additional), "structured"
        wording = extract_advertised_pay_wording(row.get(COL["description"]))
        if wording:
            return wording, "description_fallback"
        return "", "missing"

    period_text = ""
    if period in {"annual", "year", "yearly", "annum"}:
        period_text = " per year"
    elif period in {"hourly", "hour", "hr"}:
        period_text = " per hour"
    elif period:
        period_text = f" per {period}"

    if mn and mx and mn != mx:
        base = f"£{mn} - £{mx}{period_text}"
    else:
        base = f"{'Up to ' if not mn and (explicit_period or row.get('/Job/SalaryIsCeiling')=='true') else ''}£{mn or mx}{period_text}"

    # A matching advertised one-sided bound must not be relabelled as fixed
    # pay simply because the supplier's numeric fields provide a single value.
    if not (mn and mx and mn != mx) and not base.startswith("Up to "):
        advertised = extract_salary_from_description(row.get(COL["description"]))
        bound_match = re.fullmatch(r"(Up to|From) £([\d,]+(?:\.\d+)?) per (year|annum|hour|hr|day|week|month)", advertised, re.IGNORECASE)
        if bound_match and re.fullmatch(r"[\d.]+", mn or mx):
            advertised_period = {"annum": "year", "hr": "hour"}.get(bound_match.group(3).lower(), bound_match.group(3).lower())
            if float(bound_match.group(2).replace(",", "")) == float(mn or mx) and period_text == f" per {advertised_period}":
                base = f"{bound_match.group(1)} {base}"
    if additional:
        return fix_encoding(f"{base} ({additional})"), "structured"
    return fix_encoding(base), "structured"


def build_salary_text(row: pd.Series) -> str:
    """Compatibility wrapper: return salary text only."""
    salary_text, _salary_source = build_salary_details(row)
    return salary_text


def build_company(row: pd.Series) -> str:
    parts = [
        norm(row.get(COL["advertiser_name"])),
        norm(row.get(COL["advertiser_type"])),
        norm(row.get(COL["employment_type"])),
    ]
    return fix_encoding(" - ".join([p for p in parts if p]))


def get_posted_date(row: pd.Series, df_columns: list[str]) -> str:
    for col in OPTIONAL_POSTED_DATE_COLUMNS:
        if col in df_columns:
            return norm(row.get(col))
    return ""


@dataclass
class ManualDecisionState:
    """Editorial decisions loaded from the human review markdown or legacy CSV."""

    report_loaded: bool
    rerun_mode: bool
    overrides: dict[str, str]
    selections: set[str]
    previously_selected: set[str]
    load_warning: str = ""
    source: str = "none"
    markdown_excludes_loaded: int = 0
    markdown_selections_loaded: int = 0
    feed_date: str = ""


MANUAL_OVERRIDE_ALIASES = {
    "FORCE_INCLUDE": "FORCE_INCLUDE",
    "FORCE_EXCLUDE": "FORCE_EXCLUDE",
    "EXCLUDE": "FORCE_EXCLUDE",
}


def _truthy_manual_marker(value: Any) -> bool:
    return norm(value).strip().lower() in {"1", "yes", "y", "true", "select"}


def normalise_manual_override(value: Any) -> str:
    """Return the internal manual_override token for a human-entered value."""
    return MANUAL_OVERRIDE_ALIASES.get(norm(value).strip().upper(), "")


def _parse_markdown_review_blocks(text: str) -> list[dict[str, str]]:
    """Parse --- delimited key/value blocks from service-admin-review.md.

    The current compact review format keeps the editable ``action:`` field on
    one line and puts the immutable job summary on the next line. Older files
    used one key/value line per field. This parser accepts both shapes so
    existing edited actions can be preserved when the review file is tightened.
    """
    blocks: list[dict[str, str]] = []
    current: dict[str, str] | None = None
    last_key: str | None = None

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line == "---":
            if current is not None and current:
                blocks.append(current)
                current = None
            else:
                current = {}
            last_key = None
            continue

        if current is None or not line or line.startswith("#"):
            continue

        key_match = re.match(r"^([A-Za-z_][A-Za-z0-9_ -]*):(.*)$", line)
        if key_match:
            key, value = key_match.groups()
            last_key = key.strip().lower()
            current[last_key] = value.strip()
            continue

        if last_key == "action":
            current["summary"] = line

    if current is not None and current:
        blocks.append(current)

    return blocks


def _markdown_review_action_by_job_id(text: str) -> dict[str, str]:
    """Return explicit Markdown review actions keyed by job_id."""
    actions: dict[str, str] = {}
    for block in _parse_markdown_review_blocks(text):
        job_id = norm(block.get("job_id"))
        action = norm(block.get("action")).strip().lower()
        if job_id and action in {"exclude", "select"}:
            actions[job_id] = action
    return actions


def _markdown_review_action_rows(text: str) -> list[dict[str, str]]:
    """Return explicit action blocks as preview rows so reruns keep them visible."""
    rows: list[dict[str, str]] = []
    for block in _parse_markdown_review_blocks(text):
        job_id = norm(block.get("job_id"))
        action = norm(block.get("action")).strip().lower()
        if not job_id or action not in {"exclude", "select"}:
            continue

        summary_parts = [part.strip() for part in norm(block.get("summary")).split("|")]
        summary_decision = summary_parts[0].upper() if summary_parts else ""
        selection_status = ""
        decision = norm(block.get("decision"))
        if action == "exclude":
            decision = "DROPPED"
            selection_status = ""
        elif summary_decision == "SELECTED" or decision.upper() == "SELECTED":
            selection_status = "SELECTED"
            decision = "SELECTED"
        elif summary_decision.startswith("POSS") or decision.upper().startswith("POSS"):
            selection_status = "POSSIBLE_SELECTION"
            decision = decision or summary_parts[0]

        rows.append({
            "decision": decision,
            "region": norm(block.get("region")) or (summary_parts[1] if len(summary_parts) > 1 else ""),
            "title": norm(block.get("title")) or (summary_parts[4] if len(summary_parts) > 4 else ""),
            "town": norm(block.get("town")) or (summary_parts[2] if len(summary_parts) > 2 else ""),
            "salary_text": norm(block.get("salary_text")) or (summary_parts[3] if len(summary_parts) > 3 else ""),
            "manual_override": "FORCE_EXCLUDE" if action == "exclude" else "",
            "manual_select": "SELECT" if action == "select" else "",
            "job_id": job_id,
            "selection_status": selection_status,
        })
    return rows

def load_manual_decisions_from_markdown(current_feed_date: str = "") -> ManualDecisionState:
    """
    Read manual rerun decisions from reviews/jobg8/service-admin-review.md.

    Markdown blocks are intentionally GitHub-editable. Only the action field is
    treated as a human decision: action: exclude becomes FORCE_EXCLUDE and
    action: select becomes manual_select = 1. Historical SELECTED blocks are
    not retained as protected rows across days.
    """
    try:
        text = MANUAL_REVIEW_MD_PATH.read_text(encoding="utf-8-sig")
    except Exception as exc:
        return ManualDecisionState(
            report_loaded=False,
            rerun_mode=False,
            overrides={},
            selections=set(),
            previously_selected=set(),
            load_warning=f"human review Markdown exists but could not be read: {exc}",
            source="none",
        )

    expected_feed_date = current_feed_date or CURRENT_FEED_DATE
    stored_feed_date = markdown_feed_date(text)
    if not expected_feed_date or stored_feed_date != expected_feed_date:
        return ManualDecisionState(
            report_loaded=True,
            rerun_mode=False,
            overrides={},
            selections=set(),
            previously_selected=set(),
            load_warning=(
                f"manual review feed_date {stored_feed_date or 'missing'} does not match "
                f"current feed {expected_feed_date or 'unresolved'}; old actions ignored"
            ),
            source="markdown_stale",
            feed_date=expected_feed_date,
        )

    overrides: dict[str, str] = {}
    selections: set[str] = set()
    previously_selected: set[str] = set()

    for block in _parse_markdown_review_blocks(text):
        job_id = norm(block.get("job_id"))
        if not job_id:
            continue

        action = norm(block.get("action")).strip().lower()
        if action == "exclude":
            # Excluded rows may still have a SELECTED summary because the review
            # block preserves the original context. The action is the editorial
            # source of truth, so never carry these rows into the retained
            # previously-selected set for any combined output region.
            overrides[job_id] = "FORCE_EXCLUDE"
            selections.discard(job_id)
            previously_selected.discard(job_id)
            continue
        if action == "select":
            selections.add(job_id)

        # Do not infer a same-day selection from the generated SELECTED summary.
        # Only an explicit `action: select` is applied on rerun.

    markdown_excludes = sum(1 for value in overrides.values() if value == "FORCE_EXCLUDE")
    return ManualDecisionState(
        report_loaded=True,
        rerun_mode=bool(overrides or selections),
        overrides=overrides,
        selections=selections,
        previously_selected=previously_selected,
        source="markdown",
        markdown_excludes_loaded=markdown_excludes,
        markdown_selections_loaded=len(selections),
        feed_date=expected_feed_date,
    )


def load_manual_decisions_from_csv(current_feed_date: str = "") -> ManualDecisionState:
    """
    Read manual rerun decisions from reviews/jobg8/service-admin-review.csv.

    When the compact human review CSV is present and readable, the run is
    treated as an editorial/manual rerun: only explicit manual_select rows are
    retained after credibility checks. Previously marked SELECTED rows are not
    protected across days. All explicit manual selections that remain valid are retained.
    """
    try:
        df = pd.read_csv(MANUAL_REVIEW_CSV_PATH, dtype=str).fillna("")
    except Exception as exc:
        return ManualDecisionState(
            report_loaded=False,
            rerun_mode=False,
            overrides={},
            selections=set(),
            previously_selected=set(),
            load_warning=f"human review CSV exists but could not be read: {exc}",
            source="none",
        )

    expected_feed_date = current_feed_date or CURRENT_FEED_DATE
    stored_dates = {
        norm(value)
        for value in (df["feed_date"] if "feed_date" in df.columns else [])
        if norm(value)
    }
    stored_feed_date = next(iter(stored_dates)) if len(stored_dates) == 1 else ""
    if not expected_feed_date or stored_feed_date != expected_feed_date:
        return ManualDecisionState(
            report_loaded=True,
            rerun_mode=False,
            overrides={},
            selections=set(),
            previously_selected=set(),
            load_warning=(
                f"manual review feed_date {stored_feed_date or 'missing'} does not match "
                f"current feed {expected_feed_date or 'unresolved'}; old actions ignored"
            ),
            source="csv_stale",
            feed_date=expected_feed_date,
        )

    overrides: dict[str, str] = {}
    selections: set[str] = set()
    previously_selected: set[str] = set()

    has_manual_override = "manual_override" in df.columns
    has_manual_select = "manual_select" in df.columns
    for _, row in df.iterrows():
        job_id = norm(row.get("job_id"))
        if not job_id:
            continue

        override = ""
        if has_manual_override:
            override = normalise_manual_override(row.get("manual_override"))
            if override:
                overrides[job_id] = override

        if override == "FORCE_EXCLUDE":
            selections.discard(job_id)
            previously_selected.discard(job_id)
            continue

        if has_manual_select and _truthy_manual_marker(row.get("manual_select")):
            selections.add(job_id)

        # Do not infer a same-day selection from generated SELECTED/decision
        # columns. Only explicit manual_select values are applied on rerun.

    return ManualDecisionState(
        report_loaded=True,
        rerun_mode=bool(overrides or selections),
        overrides=overrides,
        selections=selections,
        previously_selected=previously_selected,
        source="csv",
        feed_date=expected_feed_date,
    )


def load_manual_decisions(current_feed_date: str = "") -> ManualDecisionState:
    """
    Prefer the GitHub-editable Markdown review file, with CSV retained as the
    backwards-compatible input source when Markdown is absent.
    """
    empty_state = ManualDecisionState(
        report_loaded=False,
        rerun_mode=False,
        overrides={},
        selections=set(),
        previously_selected=set(),
        source="none",
        feed_date=current_feed_date or CURRENT_FEED_DATE,
    )

    if MANUAL_REVIEW_MD_PATH.exists():
        return load_manual_decisions_from_markdown(current_feed_date)

    if MANUAL_REVIEW_CSV_PATH.exists():
        return load_manual_decisions_from_csv(current_feed_date)

    return empty_state

def load_manual_overrides() -> dict[str, str]:
    """
    Read supported manual_override values from the human review CSV.

    Supported manual_override values:
      FORCE_INCLUDE
      FORCE_EXCLUDE
      exclude (alias for FORCE_EXCLUDE)
    """
    return load_manual_decisions().overrides


def load_manual_selects() -> set[str]:
    """Read manual_select markers such as SELECT/1/yes/y/true from the human review CSV."""
    return load_manual_decisions().selections



def find_optional_input_file(keywords: list[str]) -> Path | None:
    """Return an optional input/register file if one clearly matches; otherwise None."""
    files = _candidate_tables([INPUT_DIR, Path("registers"), Path(".")])
    for keyword in keywords:
        matches = _unique_paths([path for path in files if keyword in path.name.lower()])
        if len(matches) == 1:
            return matches[0]
    return None

def normalise_title_for_register(title: Any) -> str:
    return re.sub(r"\s+", " ", norm(title).lower()).strip()


def load_title_register() -> dict[str, dict[str, str]]:
    """
    Optional exact-title classification register.

    Recommended source file:
      admin_service_title_classification_register.csv beside this script
      or input/admin_service_title_classification_register.csv

    Required columns if supplied:
      title, classification, review_status, reason

    If no register is supplied, V1 falls back to the embedded admin/service rule seeds.
    """
    register: dict[str, dict[str, str]] = {}
    register_path = find_optional_input_file(TITLE_REGISTER_FILE_KEYWORDS)
    if register_path:
        try:
            df = read_table(register_path).fillna("")
        except Exception:
            df = pd.DataFrame()
        required = {"title", "classification", "review_status", "reason"}
        if required.issubset(set(df.columns)):
            for _, row in df.iterrows():
                title_key = normalise_title_for_register(row.get("title"))
                if not title_key:
                    continue
                classification = norm(row.get("classification")).upper() or "REVIEW_CONTEXT_DEPENDENT"
                review_status = norm(row.get("review_status")).upper()
                if review_status == "REVIEW" and classification != "ELASTIC_FIT":
                    classification = "REVIEW_CONTEXT_DEPENDENT"
                register[title_key] = {
                    "classification": classification,
                    "reason": norm(row.get("reason")) or "exact title register match",
                    "review_status": review_status or "STABLE",
                    "context_policy": norm(row.get("context_policy")),
                    "salary_review_ceiling_gbp": norm(row.get("salary_review_ceiling_gbp")),
                }

    # Curated decisions are loaded last so they override the generated title
    # register without making the main register a one-off artifact.
    for row in load_refinement_rules("admin_service"):
        title_key = normalise_title_for_register(row.get("title"))
        classification = norm(row.get("classification")).upper() or "REVIEW_CONTEXT_DEPENDENT"
        register[title_key] = {
            "classification": classification,
            "reason": norm(row.get("reason")) or "agreed pipeline refinement",
            "review_status": norm(row.get("review_status")).upper() or "STABLE",
            "context_policy": norm(row.get("context_policy")),
            "salary_review_ceiling_gbp": norm(row.get("salary_review_ceiling_gbp")),
        }
    return register


def contains_pattern(title_key: str, pattern: str) -> bool:
    """Simple guarded substring matcher for title classification patterns."""
    padded_title = f" {title_key} "
    padded_pattern = f" {pattern.strip()} "
    if pattern.endswith(" "):
        return padded_pattern in padded_title
    return pattern in title_key


def is_practical_role_title(title: str) -> bool:
    """Return true only for the explicitly governed practical role families."""
    title_key = normalise_title_for_register(title)
    return any(contains_pattern(title_key, pattern) for pattern in PRACTICAL_ROLE_PATTERNS)


def assess_practical_role_qualifications(title: str, description: Any) -> tuple[str, str]:
    """Return ``ok``, ``review`` or ``exclude`` for qualification-sensitive roles.

    This is intentionally narrow: the ACCA/ACA/CIMA check applies to Assistant
    Accountant and Assistant Management Accountant titles. Bookkeeper, payroll,
    credit-control and legal-office titles do not enter this accountant
    qualification review. The complete advert text is inspected for in-scope
    titles.
    """
    if not is_practical_role_title(title) or not ACCOUNTANT_ASSISTANT_TITLE_RE.search(title):
        return "ok", ""

    text = norm(description)
    if MANDATORY_PROFESSIONAL_QUALIFICATION_RE.search(text):
        return "exclude", "explicit mandatory ACCA/ACA/CIMA requirement"

    # AAT is expressly allowed. A clearly stated AAT-only requirement is
    # not an exclusion. Optional/preferred professional qualifications pass;
    # mandatory ACCA/ACA/CIMA requirements are excluded above.
    if re.search(r"\baat\b", text, flags=re.IGNORECASE) and not re.search(
        r"\b(?:acca|aca|cima|solicitor|barrister|law degree|lpc)\b", text, flags=re.IGNORECASE
    ):
        if re.search(r"\b(?:must|required|essential|mandatory)\b.{0,100}\baat\b|\baat\b.{0,100}\b(?:must|required|essential|mandatory)\b", text, flags=re.IGNORECASE | re.DOTALL):
            return "ok", "AAT requirement is allowed"

    if not QUALIFICATION_SIGNAL_RE.search(text):
        return "review", "qualification information absent from full advert"
    if PREFERRED_QUALIFICATION_RE.search(text):
        return "ok", "professional qualification is optional/preferred"
    return "review", "qualification wording is present but not confidently interpretable"


def assess_admin_duties(title: str, description: Any) -> tuple[str, str]:
    """Keep the widened title/missing-pay paths inside ordinary office work."""
    text = clean_description(description)
    if re.search(r"\bwarehouse\b", title, re.IGNORECASE) and re.search(
        r"\b(?:operate|operating|operation\s+of)\s+(?:a\s+|the\s+)?(?:fork[- ]?lifts?|heavy\s+lifting\s+equipment)\b"
        r"|\b(?:fork[- ]?lift|FLT)\s+(?:licen[cs]e|certificat\w*)\s+(?:is\s+)?(?:required|essential)\b",
        text, re.IGNORECASE,
    ):
        return "exclude", "warehouse advert requires forklift/heavy-equipment operation"
    if not FINANCE_PART_TIME_TITLE_RE.search(title):
        return "ok", ""
    # Mandatory professional accountancy qualifications remain excluded.
    # Optional/preferred/study-support wording is a straight pass.
    for sentence in re.split(r"[\n.!?]+", text):
        professional = re.search(r"\b(?:ACA|ACCA|CIMA)\b|\bprofessionally\s+qualified\s+accountant\b", sentence, re.IGNORECASE)
        if not professional:
            continue
        mandatory = re.search(
            r"\b(?:must|required|essential|mandatory|need|looking\s+for|qualified)\b",
            sentence,
            re.IGNORECASE,
        )
        optional = re.search(
            r"\b(?:not\s+(?:required|essential)|no\s+requirement|optional|preferred|"
            r"desirable|advantageous|working\s+towards|study\s+support|part[- ]qualified)\b",
            sentence,
            re.IGNORECASE,
        )
        # A positive mandatory statement wins if the same sentence also says
        # another qualification is optional.
        if mandatory and not re.search(r"\b(?:not\s+(?:required|essential)|no\s+requirement)\b", sentence, re.IGNORECASE):
            return "exclude", "advert requires a professionally qualified accountant (ACA/ACCA/CIMA)"
        if optional:
            continue
        if mandatory:
            return "exclude", "advert requires a professionally qualified accountant (ACA/ACCA/CIMA)"
    if re.search(r"\bfinancial\s+controller\b", title, re.IGNORECASE):
        return "review", "financial controller duties need specialist/seniority review"
    if re.search(r"\b(?:payroll|finance|financial)\s+analyst\b", title, re.IGNORECASE) and re.search(
        r"\b(?:degree|transformation|system\s+integrat\w*|statutory\s+accounts)\b", text, re.IGNORECASE
    ):
        return "review", "specialist finance/payroll analyst duties need review"
    return "ok", ""


def absolute_hard_fail_hits(title_key: str) -> list[str]:
    """Return owner-directed hard-fail patterns, preserving the FNOL exception."""
    hits = [
        pattern
        for pattern in ABSOLUTE_HARD_FAIL_PATTERNS
        if contains_pattern(title_key, pattern)
    ]
    if contains_pattern(title_key, "fnol") or contains_pattern(
        title_key, "first notification of loss"
    ):
        hits = [pattern for pattern in hits if pattern != "claims handler"]
    # Passenger-facing station work is not office customer service.
    if re.search(r"\bcustomer\s+service\s+assistant\b", title_key) and re.search(
        r"\b(?:railway|train)\s+station\b|\bat\s+[a-z]+(?:\s+[a-z]+){0,3}\s+station\b", title_key
    ):
        hits.append("station passenger customer service title")
    if IT_SUPPORT_TITLE_RE.search(title_key):
        hits.append("IT/software support title")
    if IMPORT_EXPORT_TITLE_RE.search(title_key):
        hits.append("import/export named in title")
    if LANGUAGE_REQUIRED_TITLE_RE.search(title_key):
        hits.append("explicit language requirement in title")
    if ACCOUNTANT_ROLE_TITLE_RE.search(title_key):
        hits.append("accountant/accountancy senior role")
    return hits


def owner_title_salary_rule(
    title: str,
    annual_upper_gbp: float | None,
    annual_lower_gbp: float | None = None,
) -> tuple[str | None, str | None, str | None]:
    """Return (status, reason, hard-fail reason) for agreed title/pay rules."""
    title_key = normalise_title_for_register(title)
    if re.search(r"\bdocument\s+controller\b", title_key):
        if annual_upper_gbp is None:
            return "review", "Document Controller salary is unavailable or unclear", None
        if annual_upper_gbp > DOCUMENT_CONTROLLER_HARD_MAX_GBP:
            return "exclude", None, "Document Controller salary over £45k"
        if annual_upper_gbp > DOCUMENT_CONTROLLER_QUERY_GBP:
            return "review", "Document Controller salary over £45k", None
        return "ok", "Document Controller salary at or below £45k", None
    if (
        annual_upper_gbp is not None
        and annual_upper_gbp > SERVICE_ADMIN_HARD_SALARY_MAX_GBP
    ):
        return "exclude", None, "salary over £50k"
    if re.search(
        r"\b(?:assistant\s+(?:management\s+)?accountant|"
        r"management\s+accountant\s+assistant|bookkeeper|bookkeeping|finance\s+assistant|finance\s+officer|service\s+advis(?:or|er)|project\s+coordinator|hr\s+coordinator|administrator)\b",
        title_key,
    ):
        role = "Office/finance role"
        if annual_upper_gbp is None:
            return "review", f"{role} salary is unavailable or unclear", None
        if annual_upper_gbp > COMMON_OFFICE_ROLE_QUERY_GBP:
            if annual_lower_gbp is not None and annual_lower_gbp <= COMMON_OFFICE_ROLE_QUERY_GBP:
                return "ok", f"{role} salary range starts at or below £40k", None
            return "review", f"{role} salary over £40k", None
        return "ok", f"{role} salary at or below £40k", None
    if re.search(r"\breceptionist\b", title_key):
        if annual_upper_gbp is None:
            return "review", "Receptionist salary is unavailable or unclear", None
        if annual_upper_gbp > COMMON_OFFICE_ROLE_QUERY_GBP:
            if annual_lower_gbp is not None and annual_lower_gbp <= COMMON_OFFICE_ROLE_QUERY_GBP:
                return "ok", "Receptionist salary range starts at or below £40k", None
            return "review", "Receptionist salary over £40k", None
        return "ok", "Receptionist salary at or below £40k", None
    return None, None, None


def assess_part_time_role(
    *,
    title: str,
    employment_type: str,
    description: str,
    salary_period: str,
    salary_text: str,
    salary_assessment: Any,
    eligible_title_re: re.Pattern[str],
    always_review: bool = False,
) -> tuple[bool, str, float | None, str]:
    """Apply a scoped part-time exception using actual earnings.

    Hourly rates are annualised using stated weekly hours. Annual FTE/pro-rata
    ranges are reduced by the stated hours against a 37.5-hour week. Missing
    hours alone do not trigger review: use the ordinary salary band against
    the salary assessment's annual figure. Missing earnings remain review.
    """
    title_key = normalise_title_for_register(title)
    text = " ".join((employment_type or "", description or ""))
    hour_match = PART_TIME_HOURS_RE.search(text)
    stated_hours: float | None = None
    if hour_match:
        stated_hours = float(hour_match.group("high") or hour_match.group("single"))
    elif PART_TIME_HOURS_RE.search(title):
        title_hours = PART_TIME_HOURS_RE.search(title)
        stated_hours = float(title_hours.group("high") or title_hours.group("single"))

    explicitly_part_time = bool(PART_TIME_MARKER_RE.search(title + " " + text))
    # A stated 35–37 hour week can still be explicitly advertised as full-time.
    # In that narrow case, do not infer part-time solely from the 37.5-hour
    # salary annualisation benchmark. Explicit part-time wording still wins.
    plain_description = " ".join(re.sub(r"<[^>]+>", " ", description or "").split())
    explicit_full_time = bool(re.search(
        r"\b(?:this (?:is|will be) (?:a |an )?full[- ]?time (?:role|position|job)|"
        r"(?:working pattern|work pattern|hours|contract type)\s*:\s*full[- ]?time)\b",
        plain_description, re.IGNORECASE,
    ) or re.fullmatch(r"full[- ]?time", (employment_type or "").strip(), re.IGNORECASE))
    if stated_hours is not None and stated_hours < 37.5:
        if not (explicit_full_time and stated_hours >= 35 and not explicitly_part_time):
            explicitly_part_time = True
    if not explicitly_part_time or not eligible_title_re.search(title):
        return False, "", salary_assessment.annual_upper_gbp, ""

    if PART_TIME_ALWAYS_EXCLUDE_TITLE_RE.search(title_key):
        return True, "exclude", salary_assessment.annual_upper_gbp, "director/head or specialist finance work"

    annual_upper = salary_assessment.annual_upper_gbp
    annual_lower = salary_assessment.annual_lower_gbp
    if annual_upper is None:
        return True, "review", None, "part-time earnings are unclear"

    hours_unclear = stated_hours is None or stated_hours <= 0 or stated_hours > 168
    if hours_unclear:
        if annual_upper > 50_000:
            return True, "exclude", annual_upper, "salary over £50k"
        if always_review:
            return True, "review", annual_upper, "part-time manager role requires owner review"
        if annual_upper > 40_000:
            if annual_lower is not None and annual_lower <= 40_000:
                return True, "ok", annual_upper, "salary range lower bound is within £40k under normal selection rules"
            return True, "review", annual_upper, "salary over £40k under normal selection rules"
        return True, "ok", annual_upper, "salary at or below £40k under normal selection rules"

    # assess_salary annualises hourly pay on a 37.5-hour week. Correct that to
    # the advertised part-time hours; annual FTE/pro-rata salary ranges use the
    # same hours ratio, while a stated actual annual salary is already correct.
    salary_basis = f"{salary_period} {salary_text}".casefold()
    if re.search(r"\b(?:hour|hourly|hr|per\s+hour|/\s*hour)\b", salary_basis):
        annual_upper *= stated_hours / 37.5
        if annual_lower is not None:
            annual_lower *= stated_hours / 37.5
    elif re.search(r"\b(?:day|daily|per\s+day)\b", salary_basis):
        annual_upper *= stated_hours / 37.5
        if annual_lower is not None:
            annual_lower *= stated_hours / 37.5
    elif PART_TIME_FTE_SALARY_RE.search(description):
        annual_upper *= stated_hours / 37.5
        if annual_lower is not None:
            annual_lower *= stated_hours / 37.5

    if annual_upper > 50_000:
        return True, "exclude", annual_upper, "actual part-time annual earnings over £50k"
    if always_review:
        return True, "review", annual_upper, "part-time manager role requires owner review"
    if annual_upper > 40_000:
        if annual_lower is not None and annual_lower <= 40_000:
            return True, "ok", annual_upper, "actual part-time salary range lower bound is within £40k"
        return True, "review", annual_upper, "actual part-time annual earnings over £40k"
    return True, "ok", annual_upper, "actual part-time annual earnings at or below £40k"


def assess_part_time_finance(
    *,
    title: str,
    employment_type: str,
    description: str,
    salary_period: str,
    salary_text: str,
    salary_assessment: Any,
) -> tuple[bool, str, float | None, str]:
    return assess_part_time_role(
        title=title,
        employment_type=employment_type,
        description=description,
        salary_period=salary_period,
        salary_text=salary_text,
        salary_assessment=salary_assessment,
        eligible_title_re=FINANCE_PART_TIME_TITLE_RE,
    )


def assess_part_time_manager(
    *,
    title: str,
    employment_type: str,
    description: str,
    salary_period: str,
    salary_text: str,
    salary_assessment: Any,
) -> tuple[bool, str, float | None, str]:
    """Keep in-scope office/finance managers in owner review when part-time."""
    if not MANAGER_TITLE_RE.search(title):
        return False, "", salary_assessment.annual_upper_gbp, ""
    return assess_part_time_role(
        title=title,
        employment_type=employment_type,
        description=description,
        salary_period=salary_period,
        salary_text=salary_text,
        salary_assessment=salary_assessment,
        eligible_title_re=PART_TIME_ELIGIBLE_MANAGER_AREA_RE,
        always_review=True,
    )


def classify_title(title: str, title_register: dict[str, dict[str, str]] | None = None, *, salary_seniority: bool = False) -> tuple[str, str, int, str]:
    """
    Classify admin/service-office slice title intent.

    Returns:
      classification, reason, priority, review_status

    Rules:
    - exact register REVIEW stays REVIEW_CONTEXT_DEPENDENT
    - hard-pass patterns override everything
    - exact stable register match is used where present
    - high-confidence and elastic-fit patterns are fallback rules
    """
    title_key = normalise_title_for_register(title)
    title_register = title_register or {}

    absolute_hard_hits = absolute_hard_fail_hits(title_key)
    if absolute_hard_hits:
        classification = "HARD_PASS"
        return (
            classification,
            "absolute hard-fail title pattern: " + ", ".join(absolute_hard_hits),
            CLASSIFICATION_PRIORITY[classification],
            "STABLE",
        )

    exact = title_register.get(title_key)
    # Owner-agreed exact refinements are deliberately narrower than the stable
    # substring exclusions. They may admit one reviewed title containing words
    # such as production/transport, or explicitly hold it as HARD_PASS, without
    # changing the generic exclusion pattern for any neighbouring title.
    if exact and exact.get("review_status", "").startswith("AGREED_"):
        classification = exact.get("classification", "REVIEW_CONTEXT_DEPENDENT")
        return (
            classification,
            exact.get("reason", "agreed exact title refinement"),
            CLASSIFICATION_PRIORITY[classification],
            exact.get("review_status", "STABLE"),
        )

    hard_hits = [p.strip() for p in HARD_PASS_PATTERNS if contains_pattern(title_key, p)]
    if is_practical_role_title(title):
        # ``legal`` and ``payroll`` are too broad for the governed practical
        # titles above.  Other hard rules (for example ``senior`` or
        # ``manager``) remain fully effective.
        hard_hits = [hit for hit in hard_hits if hit not in {"legal", "payroll"}]
    if re.search(r"\b(?:administrator|administration assistant|admin assistant|admin clerk)\b", title_key):
        hard_hits = [hit for hit in hard_hits if hit not in {"warehouse", "engineer", "transport", "manufacturing"}]
    if salary_seniority:
        hard_hits = [hit for hit in hard_hits if hit not in RANK_ONLY_ADMIN_HITS]
    if hard_hits:
        classification = "HARD_PASS"
        return classification, "hard pass title pattern: " + ", ".join(hard_hits), CLASSIFICATION_PRIORITY[classification], "STABLE"

    if salary_seniority and exact and exact.get("review_status") == "STABLE":
        # Ignore only generated rank-only hard-pass records or old no-match
        # records; explicit agreed decisions and context reviews stay binding.
        reason = exact.get("reason", "")
        if (reason == "no admin/service title classification match"
                or (reason.startswith("hard pass title pattern: ")
                    and set(reason.removeprefix("hard pass title pattern: ").split(", ")) <= RANK_ONLY_ADMIN_HITS)):
            exact = None
    if exact:
        classification = exact.get("classification", "REVIEW_CONTEXT_DEPENDENT")
        review_status = exact.get("review_status", "STABLE")
        reason = exact.get("reason", "exact title register match")
        if classification not in CLASSIFICATION_PRIORITY:
            classification = "REVIEW_CONTEXT_DEPENDENT"
        return classification, "title register: " + reason, CLASSIFICATION_PRIORITY[classification], review_status

    if title_key in {"service advisor", "service adviser", "project coordinator", "hr coordinator", "finance assistant", "finance officer"}:
        return "HIGH_CONFIDENCE", "owner-approved ordinary office role", CLASSIFICATION_PRIORITY["HIGH_CONFIDENCE"], "STABLE"

    if title_key in REVIEW_CONTEXT_DEPENDENT_TITLES:
        classification = "REVIEW_CONTEXT_DEPENDENT"
        return classification, "context-dependent title from review queue", CLASSIFICATION_PRIORITY[classification], "REVIEW"

    # Recognise ordinary office-management functions after salary has removed
    # the rank barrier; do not infer occupational fit from "manager" alone.
    if salary_seniority and re.search(r"\b(?:office|administration|admin|administrative|business support|reception)\s+(?:manager|supervisor|team leader|lead)\b", title_key):
        return "HIGH_CONFIDENCE", "salary-backed office management function", CLASSIFICATION_PRIORITY["HIGH_CONFIDENCE"], "STABLE"
    hc_hits = [p for p in HIGH_CONFIDENCE_PATTERNS if contains_pattern(title_key, p)]
    if hc_hits:
        classification = "HIGH_CONFIDENCE"
        return classification, "high-confidence title pattern: " + ", ".join(hc_hits), CLASSIFICATION_PRIORITY[classification], "STABLE"

    elastic_hits = [p for p in ELASTIC_FIT_PATTERNS if contains_pattern(title_key, p)]
    if elastic_hits:
        classification = "ELASTIC_FIT"
        return classification, "elastic-fit title pattern: " + ", ".join(elastic_hits), CLASSIFICATION_PRIORITY[classification], "STABLE"

    classification = "OUT_OF_SCOPE"
    return classification, "no admin/service title classification match", CLASSIFICATION_PRIORITY[classification], "STABLE"

def title_filter_details(title: str) -> tuple[list[str], list[str]]:
    """Return include/exclude title hits separately so hard exclusions can stay hard."""
    t = norm_key(title)
    include_hits = [term for term in INCLUDE_TERMS if term in t]
    exclude_hits = [term for term in EXCLUDE_TERMS if term in t]
    return include_hits, exclude_hits


def _process_batch(
    job_df: pd.DataFrame,
    lookup: dict[str, str],
    location_fallback_lookup: dict[str, str],
    overrides: dict[str, str],
    manual_selects: set[str],
    title_register: dict[str, dict[str, str]],
) -> tuple[dict[str, list[dict[str, Any]]], list[dict[str, Any]]]:
    outputs = {region: [] for region in OUTPUT_FILES}
    report_rows: list[dict[str, Any]] = []
    df_columns = list(job_df.columns)

    for idx, row in job_df.iterrows():
        excel_row = idx + 2
        job_id = norm(row.get(COL["job_id"]))
        title = norm(row.get(COL["title"]))
        area = norm(row.get(COL["area"]))
        location = norm(row.get(COL["location"]))
        apply_url = norm(row.get(COL["apply_url"]))
        raw_description = norm(row.get(COL["description"]))
        description_preview = make_description_preview(raw_description) if raw_description else ""
        employment_type = norm(row.get(COL["employment_type"]))
        salary_text_preview, salary_source = build_salary_details(row)
        manual_override = overrides.get(job_id, "")
        manual_select = "1" if job_id in manual_selects else ""
        title_rule = title_register.get(normalise_title_for_register(title), {})
        title_classification, title_classification_reason, title_priority, review_status = classify_title(title, title_register)
        context_policy = norm(title_rule.get("context_policy"))
        reviewed_salary_ceiling = norm(title_rule.get("salary_review_ceiling_gbp"))
        context_status = ""
        context_reason = ""
        qualification_status = ""
        qualification_reason = ""
        salary_review_status = ""
        annual_salary_upper = ""
        regional_salary_review_point = ""
        review_required = False
        review_reasons: list[str] = []
        geo_source = ""
        town = area

        def add_report(decision: str, reason: str, region: str = "") -> None:
            selector_outcome = ""
            if decision == "INCLUDED":
                selector_outcome = "DAILY_REVIEW" if review_required else "INCLUDE_AUTOMATIC"
            elif decision == "DROPPED":
                selector_outcome = "EXCLUDE_AUTOMATIC"
            report_rows.append({
                "decision": decision,
                "selector_outcome": selector_outcome,
                "manual_override": manual_override,
                "manual_select": manual_select,
                "selection_status": "",
                "selection_scenario": "",
                "region_selection_message": "",
                "remaining_slots": "",
                "possible_selection_rank": "",
                "excel_row": excel_row,
                "job_id": job_id,
                "title": title,
                "town": town,
                "region": region,
                "employment_type": employment_type,
                "salary_text": salary_text_preview,
                "salary_source": salary_source,
                "salary_review_status": salary_review_status,
                "annual_salary_upper": annual_salary_upper,
                "regional_salary_review_point": regional_salary_review_point,
                "geo_source": geo_source,
                "description_preview": description_preview,
                "context_policy": context_policy,
                "context_status": context_status,
                "context_reason": context_reason,
                "qualification_status": qualification_status,
                "qualification_reason": qualification_reason,
                "title_classification": title_classification,
                "title_priority": title_priority,
                "review_status": review_status,
                "classification_reason": title_classification_reason,
                "reason": reason,
                "apply_url_present": "yes" if apply_url else "no",
                "description_present": "yes" if raw_description else "no",
            })

        def drop(reason: str, region: str = "") -> None:
            add_report("DROPPED", reason, region)

        try:
            from .shared_family_selection import non_vacancy_hold
        except ImportError:
            from shared_family_selection import non_vacancy_hold
        vacancy_hold = non_vacancy_hold(title, raw_description, norm(row.get(COL['advertiser_name'])))
        if vacancy_hold:
            drop(vacancy_hold)
            continue
        if not listing_date_allowed(get_posted_date(row,df_columns),CURRENT_FEED_DATE):
            drop('not fresh: source posted date outside listing window')
            continue
        if not job_id:
            drop("missing job_id")
            continue
        if not title:
            drop("missing title")
            continue
        if area_is_unusable(area):
            town = location
            region = location_fallback_lookup.get(norm_key(location))
            if not region:
                drop("invalid location: /Job/Area unusable and /Job/Location not in AUTO fallback lookup")
                continue
            geo_source = "location_fallback"
        else:
            region = lookup.get(norm_key(area))
            if not region:
                drop("invalid location: town not in lookup")
                continue
            geo_source = "area"
        region = COMBINED_OUTPUT_REGION_MAP.get(region, region)
        if region not in OUTPUT_FILES:
            drop("outside admin/service V1 target regions", region)
            continue
        if not apply_url or not apply_url.lower().startswith("http"):
            drop("missing apply_url")
            continue
        if not raw_description:
            drop("missing description")
            continue
        # V2_5 fix: missing salary must not remove otherwise credible admin/service roles.
        # JobG8 often supplies clear regional admin roles with blank structured salary
        # and no explicit salary in the description. Keep salary_source=missing for QA,
        # but allow the selector to count/select the role.
        if not salary_text_preview or str(salary_text_preview).strip() == "":
            salary_text_preview = ""
            salary_source = "missing"

        salary_assessment = assess_salary(
            salary_min=row.get(COL["salary_min"]),
            salary_max=row.get(COL["salary_max"]),
            salary_period=normalise_salary_period(row),
            salary_text=salary_text_preview,
            region=region,
            thresholds=SALARY_THRESHOLDS,
            family="admin_service",
            reviewed_ceiling_gbp=reviewed_salary_ceiling,
        )
        salary_seniority = salary_allows_seniority_evaluation(title, salary_assessment)
        prior_title_classification = title_classification
        if salary_seniority and prior_title_classification in {"HARD_PASS", "OUT_OF_SCOPE"}:
            title_classification, title_classification_reason, title_priority, review_status = classify_title(
                title, title_register, salary_seniority=True)
        missing_pay = salary_assessment.status == "missing"
        part_time_inputs = {
            "title": title,
            "employment_type": employment_type,
            "description": raw_description,
            "salary_period": normalise_salary_period(row),
            "salary_text": salary_text_preview,
            "salary_assessment": salary_assessment,
        }
        part_time_active, part_time_status, part_time_annual_upper, part_time_reason = (
            assess_part_time_finance(**part_time_inputs)
        )
        if (
            part_time_active
            and MANAGER_TITLE_RE.search(title)
            and part_time_status == "ok"
        ):
            part_time_status = "review"
            part_time_reason = "part-time manager role requires owner review"
        if not part_time_active:
            part_time_active, part_time_status, part_time_annual_upper, part_time_reason = (
                assess_part_time_manager(**part_time_inputs)
            )
        part_time_hard_fail = (
            part_time_reason
            if part_time_active and part_time_status == "exclude"
            else None
        )
        if part_time_active:
            salary_assessment = replace(
                salary_assessment,
                status=part_time_status,
                annual_upper_gbp=part_time_annual_upper,
                review_threshold_gbp=40_000.0,
                reason=part_time_reason,
            )
            # The part-time owner rule overrides ordinary senior/manager/title
            # exclusions, while absolute IT/import-export/language barriers and
            # director/head/specialist exclusions continue to apply.
            if (
                part_time_status in {"ok", "review"}
                and title_classification in {
                    "HARD_PASS", "OUT_OF_SCOPE", "REVIEW_CONTEXT_DEPENDENT"
                }
                and not absolute_hard_fail_hits(normalise_title_for_register(title))
                and not PART_TIME_ALWAYS_EXCLUDE_TITLE_RE.search(title)
            ):
                title_classification = "HIGH_CONFIDENCE"
                title_priority = CLASSIFICATION_PRIORITY[title_classification]
                title_classification_reason = "explicit part-time finance role rule"
        owner_salary_status, owner_salary_reason, owner_salary_hard_fail = (
            (None, None, None)
            if part_time_active or missing_pay
            else owner_title_salary_rule(
            title,
            salary_assessment.annual_upper_gbp,
            salary_assessment.annual_lower_gbp,
        )
        )
        if missing_pay and not (
            part_time_active
            and re.search(r"\b(?:senior|manager|lead|leader|head|director|chief|analyst)\b", title, re.IGNORECASE)
        ):
            salary_assessment = replace(
                salary_assessment, status="ok",
                reason="no numeric pay stated; otherwise eligible roles are permitted",
            )
        if owner_salary_status:
            owner_threshold = (
                DOCUMENT_CONTROLLER_QUERY_GBP
                if re.search(r"\bdocument\s+controller\b", normalise_title_for_register(title))
                else COMMON_OFFICE_ROLE_QUERY_GBP
            )
            salary_assessment = replace(
                salary_assessment,
                status=owner_salary_status,
                review_threshold_gbp=float(owner_threshold),
                reason=owner_salary_reason or owner_salary_hard_fail or salary_assessment.reason,
            )
        salary_review_status = salary_assessment.status
        annual_salary_upper = (
            round(salary_assessment.annual_upper_gbp, 2)
            if salary_assessment.annual_upper_gbp is not None
            else ""
        )
        regional_salary_review_point = salary_assessment.review_threshold_gbp

        if manual_override == "FORCE_EXCLUDE":
            drop("manual override: FORCE_EXCLUDE", region)
            continue
        if salary_assessment.corrupt:
            drop("salary credibility: " + salary_assessment.reason, region)
            continue
        if owner_salary_hard_fail and manual_override != "FORCE_INCLUDE":
            drop(owner_salary_hard_fail, region)
            continue
        if part_time_hard_fail:
            drop(part_time_hard_fail, region)
            continue
        if (
            salary_assessment.annual_upper_gbp is not None
            and salary_assessment.annual_upper_gbp > SERVICE_ADMIN_HARD_SALARY_MAX_GBP
            and manual_override != "FORCE_INCLUDE"
        ):
            drop(
                f"salary maximum over £{SERVICE_ADMIN_HARD_SALARY_MAX_GBP:,.0f}",
                region,
            )
            continue

        if (operational_title_family(title) == "admin_service"
                and salary_backed_title(title, salary_assessment.annual_lower_gbp,
                    salary_assessment.annual_upper_gbp, salary_assessment.review_threshold_gbp)
                and not absolute_hard_fail_hits(normalise_title_for_register(title))):
            title_classification = "HIGH_CONFIDENCE"
            title_priority = CLASSIFICATION_PRIORITY[title_classification]
            title_classification_reason = "salary-backed operational business support title"
        if title_classification in {"HARD_PASS", "OUT_OF_SCOPE"}:
            # Re-evaluate only title-boundary rejects, never agreed owner
            # exclusions. Normal duty, context, qualification and salary
            # review checks still run below, with the original advertised title.
            try:
                from .description_led_early_career import description_led_reason
            except ImportError:
                from description_led_early_career import description_led_reason
            alternative = (description_led_reason(title, raw_description, "admin_service")
                           if not norm(title_rule.get("review_status")).startswith("AGREED_")
                           and not absolute_hard_fail_hits(normalise_title_for_register(title)) else "")
            if alternative:
                title_classification = "ELASTIC_FIT"
                title_priority = CLASSIFICATION_PRIORITY[title_classification]
                title_classification_reason = alternative
            else:
                drop("title classification: " + title_classification + " - " + title_classification_reason, region)
                continue
        if (
            (
                LANGUAGE_REQUIRED_DESCRIPTION_RE.search(raw_description)
                or (
                    re.search(r"\b(?:sap|software|systems?)\b", title, re.IGNORECASE)
                    and SOFTWARE_IT_SUPPORT_RE.search(raw_description)
                )
            )
        ):
            reason = (
                "explicit language requirement in advert"
                if LANGUAGE_REQUIRED_DESCRIPTION_RE.search(raw_description)
                else "software/SAP role is explicitly IT support in advert"
            )
            drop(reason, region)
            continue

        if (salary_seniority and prior_title_classification in {"HARD_PASS", "OUT_OF_SCOPE"}
                and MANDATORY_PROFESSIONAL_QUALIFICATION_RE.search(raw_description)):
            drop("explicit mandatory professional qualification", region)
            continue

        duties_status, duties_reason = assess_admin_duties(title, raw_description)
        if duties_status == "exclude":
            drop("duties safeguard: " + duties_reason, region)
            continue
        if duties_status == "review":
            review_required = True
            review_reasons.append(duties_reason)

        context_assessment = assess_context_policy(context_policy, raw_description)
        context_status = context_assessment.status
        context_reason = context_assessment.reason
        if context_assessment.excluded and manual_override != "FORCE_INCLUDE":
            drop("context rule: " + context_assessment.reason, region)
            continue
        if context_assessment.review_required:
            review_required = True
            review_reasons.append(context_assessment.reason)

        qualification_status, qualification_reason = assess_practical_role_qualifications(
            title,
            raw_description,
        )
        if qualification_status == "exclude" and manual_override != "FORCE_INCLUDE":
            drop("qualification rule: " + qualification_reason, region)
            continue
        if qualification_status == "review":
            review_required = True
            review_reasons.append(qualification_reason)

        if title_classification == "REVIEW_CONTEXT_DEPENDENT":
            if context_policy and context_assessment.status == "ok":
                title_classification = "HIGH_CONFIDENCE"
                title_priority = CLASSIFICATION_PRIORITY[title_classification]
                title_classification_reason += "; agreed context rule satisfied"
            elif manual_override != "FORCE_INCLUDE":
                review_required = True
                review_reasons.append(title_classification_reason)

        if salary_assessment.review_required:
            review_required = True
            review_reasons.append(salary_assessment.reason)

        if manual_override == "FORCE_INCLUDE":
            reason = "manual override: FORCE_INCLUDE; title classification: " + title_classification
            review_required = False
            review_reasons = []
        else:
            reason = "title classification: " + title_classification + " - " + title_classification_reason
            if review_reasons:
                reason += "; manual review required: " + "; ".join(review_reasons)

        description = clean_description(raw_description)
        if not description:
            drop("missing description")
            continue

        item = {
            "_excel_row": excel_row,
            "_manual_override": manual_override,
            "_manual_select": manual_select,
            "_title_priority": title_priority,
            "_title_classification": title_classification,
            "_review_required": "1" if review_required else "",
            "_review_reason": "; ".join(review_reasons),
            "job_id": job_id,
            "title": title,
            "company": build_company(row),
            "location": town,
            "region": region,
            "country": "UK",
            "category": "Admin/Service – Office Support",
            "employment_type": employment_type,
            "salary_min": format_number(row.get(COL["salary_min"])),
            "salary_max": format_number(row.get(COL["salary_max"])),
            "salary_text": salary_text_preview,
            "posted_date": get_posted_date(row, df_columns),
            "description": description,
            "apply_url": apply_url,
            "source": "JobG8",
        }
        outputs[region].append(clean_record_strings(item))
        add_report("INCLUDED", reason, region)

    return outputs, report_rows


def process(
    job_df: pd.DataFrame,
    lookup: dict[str, str],
    location_fallback_lookup: dict[str, str],
    overrides: dict[str, str],
    manual_selects: set[str],
    title_register: dict[str, dict[str, str]],
) -> tuple[dict[str, list[dict[str, Any]]], list[dict[str, Any]]]:
    """Run selection in failure-isolated batches.

    A malformed or undecidable row is withheld and logged as DAILY_REVIEW. If
    a batch raises unexpectedly, it is retried one row at a time so one bad
    advert cannot abort the remaining JobG8 selection/publish run.
    """
    outputs = {region: [] for region in OUTPUT_FILES}
    report_rows: list[dict[str, Any]] = []
    batch_size = 256

    def review_error(row: pd.Series, exc: Exception) -> dict[str, Any]:
        job_id = norm(row.get(COL["job_id"]))
        title = norm(row.get(COL["title"]))
        town = norm(row.get(COL["area"])) or norm(row.get(COL["location"]))
        region = lookup.get(norm_key(row.get(COL["area"])), "")
        if not region:
            region = location_fallback_lookup.get(norm_key(row.get(COL["location"])), "")
        try:
            excel_row = int(row.name) + 2
        except (TypeError, ValueError):
            excel_row = ""
        return {
            "decision": "REVIEW_ERROR",
            "selector_outcome": "DAILY_REVIEW",
            "manual_override": "",
            "manual_select": "",
            "selection_status": "",
            "selection_scenario": "",
            "region_selection_message": "",
            "remaining_slots": "",
            "possible_selection_rank": "",
            "excel_row": excel_row,
            "job_id": job_id,
            "title": title,
            "town": town,
            "region": COMBINED_OUTPUT_REGION_MAP.get(region, region),
            "employment_type": norm(row.get(COL["employment_type"])),
            "salary_text": "",
            "salary_source": "",
            "salary_review_status": "",
            "annual_salary_upper": "",
            "regional_salary_review_point": "",
            "geo_source": "",
            "description_preview": make_description_preview(row.get(COL["description"])),
            "context_policy": "",
            "context_status": "review",
            "context_reason": "selector error; withheld from automatic selection",
            "qualification_status": "",
            "qualification_reason": "",
            "title_classification": "REVIEW_CONTEXT_DEPENDENT",
            "title_priority": CLASSIFICATION_PRIORITY["REVIEW_CONTEXT_DEPENDENT"],
            "review_status": "REVIEW",
            "classification_reason": "selector error",
            "reason": f"selector error: {type(exc).__name__}: {exc}",
            "apply_url_present": "yes" if norm(row.get(COL["apply_url"])) else "no",
            "description_present": "yes" if norm(row.get(COL["description"])) else "no",
        }

    for start in range(0, len(job_df), batch_size):
        batch = job_df.iloc[start:start + batch_size]
        try:
            batch_outputs, batch_reports = _process_batch(
                batch, lookup, location_fallback_lookup, overrides, manual_selects, title_register
            )
            for region, items in batch_outputs.items():
                outputs[region].extend(items)
            report_rows.extend(batch_reports)
            continue
        except Exception:
            # Retry only this batch row-by-row. The exception is deliberately
            # not allowed to escape and stop the wider daily process.
            pass

        for index in batch.index:
            row = job_df.loc[index]
            try:
                one_outputs, one_reports = _process_batch(
                    job_df.loc[[index]], lookup, location_fallback_lookup,
                    overrides, manual_selects, title_register,
                )
                for region, items in one_outputs.items():
                    outputs[region].extend(items)
                report_rows.extend(one_reports)
            except Exception as exc:
                report_rows.append(review_error(row, exc))

    return outputs, report_rows


def anchor_sort_and_select(
    outputs: dict[str, list[dict[str, Any]]],
    report_rows: list[dict[str, Any]],
    manual_rerun_mode: bool = False,
    previously_selected_ids: set[str] | None = None,
) -> tuple[dict[str, list[dict[str, Any]]], dict[str, dict[str, Any]]]:
    """
    Admin/service V2 selection logic.

    Core behaviour:
    - FORCE_EXCLUDE removes bad rows earlier in process(); human-entered
      exclude is normalised to FORCE_EXCLUDE.
    - Same-day manual actions are additive: manual_select = 1 promotes a credible
      POSS row while untouched routine selections remain selected.
    - ``manual_rerun_mode`` is retained for call compatibility; it never disables
      routine selection.
    - Every selected valid row is retained for JSON output; no arbitrary regional
      maximum is applied.
    - POSS rows are shown as the next credible swap/review candidates.
    """
    final_outputs: dict[str, list[dict[str, Any]]] = {}
    selected_ids: set[str] = set()
    # Historical selected IDs are intentionally ignored; every run is rebuilt
    # from the current JobG8 feed plus same-day explicit SELECT/EXCLUDE actions.
    previously_selected_ids = set()
    possible_selection_ids: dict[str, int] = {}
    region_status: dict[str, dict[str, Any]] = {}

    def feed_town_order(items: list[dict[str, Any]]) -> dict[str, int]:
        order: dict[str, int] = {}
        next_index = 0
        for item in items:
            town = norm_key(item.get("location"))
            if town not in order:
                order[town] = next_index
                next_index += 1
        return order

    for region, items in outputs.items():
        threshold = PUBLISH_THRESHOLDS.get(region, 6)
        anchor = ANCHOR_TOWNS[region]
        anchor_key = norm_key(anchor)
        town_order = feed_town_order(items)

        def routine_sort_key(item: dict[str, Any]) -> tuple[int, int, int, int]:
            return (
                int(item.get("_title_priority", 99)),
                0 if norm_key(item.get("location")) == anchor_key else 1,
                town_order.get(norm_key(item.get("location")), 9999),
                int(item.get("_excel_row", 999999)),
            )

        def anchor_sort_key(item: dict[str, Any]) -> tuple[int, int, int]:
            return (
                0 if norm_key(item.get("location")) == anchor_key else 1,
                town_order.get(norm_key(item.get("location")), 9999),
                int(item.get("_excel_row", 999999)),
            )

        forced = sorted(
            [item for item in items if item.get("_manual_override") == "FORCE_INCLUDE"],
            key=anchor_sort_key,
        )
        routine = [item for item in items if item.get("_manual_override") != "FORCE_INCLUDE"]
        auto_routine = [
            item for item in routine
            if str(item.get("_review_required", "")).strip() != "1"
        ]
        hc = sorted(
            [item for item in auto_routine if item.get("_title_classification") == "HIGH_CONFIDENCE"],
            key=anchor_sort_key,
        )
        anchor_elastic = sorted(
            [
                item for item in auto_routine
                if item.get("_title_classification") == "ELASTIC_FIT"
                and norm_key(item.get("location")) == anchor_key
            ],
            key=anchor_sort_key,
        )
        other_elastic = sorted(
            [
                item for item in auto_routine
                if item.get("_title_classification") == "ELASTIC_FIT"
                and norm_key(item.get("location")) != anchor_key
            ],
            key=anchor_sort_key,
        )
        manually_selected = sorted(
            [item for item in routine if str(item.get("_manual_select", "")).strip() == "1"],
            key=routine_sort_key,
        )
        selected: list[dict[str, Any]] = []
        seen: set[str] = set()

        def add_candidates(candidates: list[dict[str, Any]]) -> None:
            for item in candidates:
                job_id = str(item.get("job_id", ""))
                if job_id and job_id not in seen:
                    selected.append(item)
                    seen.add(job_id)

        base_without_manual = len(forced) + len(hc) + len(anchor_elastic)
        # Manual SELECT adds to the same automatic baseline used on first pass.
        # FORCE_EXCLUDE rows have already been removed by process(), so the only
        # difference on rerun is the user's explicit additions/removals.
        add_candidates(forced)
        add_candidates(manually_selected)
        add_candidates(hc)
        add_candidates(anchor_elastic)
        add_candidates(other_elastic)
        credible_total = len(selected)

        if credible_total < threshold:
            scenario = "SCENARIO_4_BELOW_PUBLISH_THRESHOLD"
            message = (
                f"{region} selection below publish threshold: {credible_total}/{threshold} credible roles. "
                "Do not publish/refresh this slice from this run."
            )
        elif manually_selected:
            scenario = "SCENARIO_3_MANUAL_SELECTION_APPLIED"
            message = (
                f"{region} manual_select applied additively: {len(manually_selected)} row(s) prioritised; "
                f"{len(selected)} selected."
            )
        elif len(forced) + len(hc) == len(selected):
            scenario = "SCENARIO_1_COMPLETE_HC_ONLY"
            message = (
                f"{region} selection complete: all {len(selected)} selected role(s) are HIGH_CONFIDENCE "
                f"or FORCE_INCLUDE; {anchor} HC roles protected in ordering."
            )
        elif base_without_manual == len(selected):
            scenario = "SCENARIO_2_COMPLETE_HC_PLUS_ANCHOR_ELASTIC"
            message = (
                f"{region} selection complete: all {len(selected)} selected role(s) are HIGH_CONFIDENCE "
                f"plus {anchor} ELASTIC_FIT roles."
            )
        else:
            scenario = "SCENARIO_3_FULL_VALID_SELECTION"
            message = (
                f"{region} selection complete: all {len(selected)} valid selected role(s) retained after "
                f"HIGH_CONFIDENCE, {anchor} ELASTIC_FIT and other ELASTIC_FIT ordering."
            )

        selected_for_region = {str(item.get("job_id", "")) for item in selected}

        # Show credible non-selected candidates as POSS for review. These are
        # typically review-required rows not promoted by an explicit manual select.
        review_pool = sorted(
            [item for item in items if str(item.get("job_id", "")) not in selected_for_region],
            key=routine_sort_key,
        )
        for rank, item in enumerate(review_pool, start=1):
            possible_selection_ids[str(item.get("job_id"))] = rank

        # Display-order only: render anchor-town jobs first in JSON.
        original_selected_order = {str(item.get("job_id", "")): idx for idx, item in enumerate(selected)}
        final_outputs[region] = sorted(
            selected,
            key=lambda item: (
                0 if norm_key(item.get("location")) == anchor_key else 1,
                original_selected_order.get(str(item.get("job_id", "")), 9999),
            ),
        )
        selected_ids.update(str(item["job_id"]) for item in final_outputs[region])
        region_status[region] = {
            "scenario": scenario,
            "message": message,
            "selected_count": len(final_outputs[region]),
            "credible_total": credible_total,
            "high_confidence_count": len(forced) + len(hc),
            "anchor_elastic_count": len(anchor_elastic),
            "other_elastic_count": len(other_elastic),
        }

    # Keep decision report truthful and actionable.
    for row in report_rows:
        region = str(row.get("region", ""))
        job_id = str(row.get("job_id", ""))
        status = region_status.get(region)
        if status:
            row["selection_scenario"] = status["scenario"]
            row["region_selection_message"] = status["message"]
            row["remaining_slots"] = ""

        if row.get("decision") == "INCLUDED" and job_id in selected_ids:
            row["selection_status"] = "SELECTED"
            row["decision"] = "SELECTED"
        elif job_id in possible_selection_ids:
            row["selection_status"] = "POSSIBLE_SELECTION"
            row["possible_selection_rank"] = possible_selection_ids[job_id]
            region_label = region.upper() if region else "UNKNOWN REGION"
            row["decision"] = f"POSS - {region_label}"
            if row.get("salary_review_status") == "review" or row.get("context_status") == "review":
                row["reason"] = "manual review required: " + str(row.get("reason", ""))
            else:
                row["reason"] = "possible manual_select candidate for review/swap"
        elif row.get("decision") == "INCLUDED" and job_id not in selected_ids:
            row["selection_status"] = "NOT_SELECTED"
            row["decision"] = "DROPPED"
            row["reason"] = "not selected by V2 regional selection logic"

    return final_outputs, region_status

def clean_for_json(item: dict[str, Any]) -> dict[str, Any]:
    cleaned = {k: v for k, v in item.items() if not k.startswith("_")}
    return clean_record_strings(cleaned)



def write_selection_summary_report(
    report_rows: list[dict[str, Any]],
    region_status: dict[str, dict[str, Any]],
) -> None:
    """Write a compact per-region dashboard for daily selection QA."""
    summary_path = REPORTS_DAILY_DIR / "selection-summary-report-admin-service.csv"
    fieldnames = [
        "region",
        "selected_total",
        "selected_high_confidence",
        "selected_anchor_elastic",
        "selected_other_elastic",
        "possible_candidates",
        "remaining_slots",
        "credible_total",
        "anchor_town",
        "scenario",
        "message",
    ]

    rows: list[dict[str, Any]] = []
    for region in OUTPUT_FILES:
        status = region_status.get(region, {})
        anchor = ANCHOR_TOWNS.get(region, "")
        anchor_key = norm_key(anchor)
        region_rows = [r for r in report_rows if str(r.get("region", "")) == region]
        selected_rows = [r for r in region_rows if str(r.get("selection_status", "")) == "SELECTED"]
        possible_rows = [r for r in region_rows if str(r.get("selection_status", "")) == "POSSIBLE_SELECTION"]

        selected_hc = sum(
            1 for r in selected_rows
            if str(r.get("title_classification", "")) == "HIGH_CONFIDENCE"
        )
        selected_anchor_elastic = sum(
            1 for r in selected_rows
            if str(r.get("title_classification", "")) == "ELASTIC_FIT"
            and norm_key(r.get("town", "")) == anchor_key
        )
        selected_other_elastic = sum(
            1 for r in selected_rows
            if str(r.get("title_classification", "")) == "ELASTIC_FIT"
            and norm_key(r.get("town", "")) != anchor_key
        )

        rows.append({
            "region": region,
            "selected_total": len(selected_rows),
            "selected_high_confidence": selected_hc,
            "selected_anchor_elastic": selected_anchor_elastic,
            "selected_other_elastic": selected_other_elastic,
            "possible_candidates": len(possible_rows),
            "remaining_slots": "",
            "credible_total": status.get("credible_total", ""),
            "anchor_town": anchor,
            "scenario": status.get("scenario", ""),
            "message": status.get("message", ""),
        })

    with atomic_report_file(summary_path, encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def decision_report_fieldnames() -> list[str]:
    return [
        # Daily QA / review columns first.
        "decision",
        "selector_outcome",
        "region",
        "title",
        "manual_override",
        "manual_select",
        "remaining_slots",
        "selection_status",
        "possible_selection_rank",
        "town",
        "title_classification",
        "selection_scenario",
        "employment_type",
        "salary_text",
        "salary_source",
        "salary_review_status",
        "annual_salary_upper",
        "regional_salary_review_point",
        "geo_source",
        "description_preview",
        "context_policy",
        "context_status",
        "context_reason",
        "qualification_status",
        "qualification_reason",

        # Audit/detail columns pushed right.
        "title_priority",
        "review_status",
        "classification_reason",
        "reason",
        "apply_url_present",
        "job_id",
        "description_present",
        "excel_row",
        "region_selection_message",
    ]


def decision_report_sort_key(r: dict[str, Any]) -> tuple[int, int, int, int, str, str]:
    # V2 daily QA order:
    # West SELECTED -> West POSS -> South SELECTED -> South POSS -> all remaining dropped/audit rows.
    region_order = {region: idx for idx, region in enumerate(OUTPUT_FILES.keys())}
    selection_status = str(r.get("selection_status", ""))
    region_rank = region_order.get(str(r.get("region", "")), 9999)
    if selection_status == "SELECTED":
        top_group = region_rank * 2
    elif selection_status == "POSSIBLE_SELECTION":
        top_group = region_rank * 2 + 1
    else:
        top_group = 9999
    return (
        top_group,
        int(r.get("possible_selection_rank") or 9999),
        int(r.get("excel_row") or 999999),
        region_rank,
        str(r.get("town", "")),
        str(r.get("title", "")),
    )


def write_decision_report(path: Path, rows: list[dict[str, Any]]) -> None:
    with atomic_report_file(path, encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=decision_report_fieldnames(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def _manual_review_csv_rows(
    rows: list[dict[str, Any]],
    markdown_actions: dict[str, str] | None = None,
) -> list[dict[str, Any]]:
    """Overlay Markdown actions onto CSV preview rows by job_id."""
    markdown_actions = markdown_actions or {}
    csv_rows: list[dict[str, Any]] = []
    for row in rows:
        csv_row = {field: row.get(field, "") for field in MANUAL_REVIEW_FIELDNAMES}
        csv_row["feed_date"] = CURRENT_FEED_DATE
        action = markdown_actions.get(norm(row.get("job_id")))
        if action == "exclude":
            csv_row["manual_override"] = "FORCE_EXCLUDE"
            csv_row["manual_select"] = ""
        elif action == "select":
            csv_row["manual_override"] = ""
            csv_row["manual_select"] = "SELECT"
        csv_rows.append(csv_row)
    return csv_rows


def write_manual_review_csv(
    path: Path,
    rows: list[dict[str, Any]],
    markdown_actions: dict[str, str] | None = None,
) -> None:
    """Write the compact GitHub-editable service-admin review CSV preview."""
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=MANUAL_REVIEW_FIELDNAMES, lineterminator="\n")
        writer.writeheader()
        writer.writerows(_manual_review_csv_rows(rows, markdown_actions))


def _markdown_review_rows(rows: list[dict[str, Any]], region: str, selection_status: str) -> list[dict[str, Any]]:
    return [
        row for row in rows
        if COMBINED_OUTPUT_REGION_MAP.get(str(row.get("region", "")), str(row.get("region", ""))) == region
        and str(row.get("selection_status", "")) == selection_status
    ]


def _manual_review_preview_rows(
    rows: list[dict[str, Any]],
    preserved_action_rows: list[dict[str, str]] | None = None,
) -> list[dict[str, Any]]:
    """Return compact selected/possible rows plus active actions still in today's report."""
    preview_rows: list[dict[str, Any]] = []
    preview_job_ids: set[str] = set()
    groups = [
        ("Yorkshire - West", "SELECTED"),
        ("Yorkshire - West", "POSSIBLE_SELECTION"),
        ("Yorkshire - South", "SELECTED"),
        ("Yorkshire - South", "POSSIBLE_SELECTION"),
        ("North East", "SELECTED"),
        ("North East", "POSSIBLE_SELECTION"),
        ("London", "SELECTED"),
        ("London", "POSSIBLE_SELECTION"),
        ("Hampshire", "SELECTED"),
        ("Hampshire", "POSSIBLE_SELECTION"),
        ("Surrey", "SELECTED"),
        ("Surrey", "POSSIBLE_SELECTION"),
        ("Kent", "SELECTED"),
        ("Kent", "POSSIBLE_SELECTION"),
    ]
    for region, status in groups:
        for row in _markdown_review_rows(rows, region, status):
            job_id = _markdown_value(row.get("job_id"))
            if job_id and job_id not in preview_job_ids:
                preview_rows.append(row)
                preview_job_ids.add(job_id)

    # Selector failures are withheld jobs and must remain visible to the owner
    # even when geography could not be resolved into one of the normal review
    # headings.
    for row in rows:
        if row.get("selector_outcome") != "DAILY_REVIEW":
            continue
        job_id = _markdown_value(row.get("job_id"))
        if job_id and job_id not in preview_job_ids:
            preview_rows.append(row)
            preview_job_ids.add(job_id)

    active_action_ids = {
        _markdown_value(row.get("job_id"))
        for row in (preserved_action_rows or [])
        if _markdown_value(row.get("manual_override")).upper() == "FORCE_EXCLUDE"
        or _markdown_value(row.get("manual_select")).upper() in {"1", "SELECT"}
    }
    for row in rows:
        job_id = _markdown_value(row.get("job_id"))
        if job_id in active_action_ids and job_id not in preview_job_ids:
            preview_rows.append(row)
            preview_job_ids.add(job_id)
    return preview_rows


def _markdown_value(value: Any) -> str:
    """Keep generated Markdown block values single-line and easy to edit."""
    return re.sub(r"\s+", " ", norm(value)).strip()


def _manual_review_salary_label(row: dict[str, Any]) -> str:
    """Show whether review salary came from JobG8 fields or description parsing."""
    salary = _markdown_value(row.get("salary_text"))
    source = _markdown_value(row.get("salary_source"))
    if salary:
        source_label = {
            "structured": "JobG8 salary fields",
            "description_fallback": "extracted from description",
        }.get(source, source or "source unspecified")
        return f"{salary} [{source_label}]"
    if source == "missing":
        return "no salary in JobG8 salary fields; no supported salary amount found in description"
    return "salary unavailable; source not established"


def write_manual_review_markdown(
    path: Path,
    rows: list[dict[str, Any]],
    preserved_actions: dict[str, str] | None = None,
    preserved_action_rows: list[dict[str, str]] | None = None,
) -> None:
    """Write the compact GitHub-editable service-admin review Markdown file."""
    preserved_actions = preserved_actions or {}
    # Do not append historical action rows: the review Markdown must reflect only
    # selected/possible jobs present in today's feed.
    lines = [
        "# Service-admin manual review",
        "",
        f"feed_date: {CURRENT_FEED_DATE}",
        "",
        "Edit only the `action:` line in each block:",
        "",
        "- For a selected job, use `action: exclude` to remove it.",
        "- For a possible job, use `action: select` to add it on a manual rerun if it remains credible and is not excluded.",
        "- Leave `action:` blank for no change.",
        "- Manual edits are matched by `job_id`.",
        "",
    ]

    groups = [
        ("WEST YORKSHIRE — SELECTED", "Yorkshire - West", "SELECTED", "SELECTED"),
        ("WEST YORKSHIRE — POSSIBLES", "Yorkshire - West", "POSSIBLE_SELECTION", "POSS"),
        ("SOUTH YORKSHIRE — SELECTED", "Yorkshire - South", "SELECTED", "SELECTED"),
        ("SOUTH YORKSHIRE — POSSIBLES", "Yorkshire - South", "POSSIBLE_SELECTION", "POSS"),
        ("NORTH EAST — SELECTED", "North East", "SELECTED", "SELECTED"),
        ("NORTH EAST — POSSIBLES", "North East", "POSSIBLE_SELECTION", "POSS"),
        ("LONDON — SELECTED", "London", "SELECTED", "SELECTED"),
        ("LONDON — POSSIBLES", "London", "POSSIBLE_SELECTION", "POSS"),
        ("HAMPSHIRE — SELECTED", "Hampshire", "SELECTED", "SELECTED"),
        ("HAMPSHIRE — POSSIBLES", "Hampshire", "POSSIBLE_SELECTION", "POSS"),
        ("SURREY — SELECTED", "Surrey", "SELECTED", "SELECTED"),
        ("SURREY — POSSIBLES", "Surrey", "POSSIBLE_SELECTION", "POSS"),
        ("KENT — SELECTED", "Kent", "SELECTED", "SELECTED"),
        ("KENT — POSSIBLES", "Kent", "POSSIBLE_SELECTION", "POSS"),
    ]

    emitted_job_ids: set[str] = set()
    for heading, region, status, decision_label in groups:
        lines.extend([f"## {heading}", ""])
        group_rows = _markdown_review_rows(rows, region, status)
        review_rows = [
            row for row in group_rows
            if _markdown_value(row.get("job_id"))
            and _markdown_value(row.get("job_id")) not in emitted_job_ids
        ]
        if not review_rows:
            lines.extend(["_No jobs in this group._", ""])
            continue

        for row in review_rows:
            job_id = _markdown_value(row.get("job_id"))
            emitted_job_ids.add(job_id)
            action = preserved_actions.get(job_id, "")
            review_label = decision_label
            if decision_label == "POSS":
                review_label = f"POSS - {region.upper()}"
            summary = " | ".join([
                review_label,
                _markdown_value(row.get("region")),
                _markdown_value(row.get("town")),
                _manual_review_salary_label(row),
                _markdown_value(row.get("title")),
            ])
            lines.extend([
                "---",
                f"action: {action}" if action else "action:",
                summary,
                f"job_id: {job_id}",
                "---",
                "",
            ])

    error_rows = [
        row for row in rows
        if row.get("selector_outcome") == "DAILY_REVIEW"
        and not row.get("selection_status")
        and _markdown_value(row.get("job_id"))
        and _markdown_value(row.get("job_id")) not in emitted_job_ids
    ]
    lines.extend(["## SELECTOR ERRORS / UNRESOLVED", ""])
    if not error_rows:
        lines.extend(["_No selector errors or unresolved rows outside the normal possible groups._", ""])
    else:
        for row in error_rows:
            job_id = _markdown_value(row.get("job_id"))
            emitted_job_ids.add(job_id)
            action = preserved_actions.get(job_id, "")
            summary = " | ".join([
                "REVIEW ERROR / UNRESOLVED",
                _markdown_value(row.get("region")),
                _markdown_value(row.get("town")),
                _markdown_value(row.get("title")),
            ])
            lines.extend([
                "---",
                f"action: {action}" if action else "action:",
                summary,
                f"job_id: {job_id}",
                "---",
                "",
            ])

    error_rows = [
        row for row in rows
        if row.get("selector_outcome") == "DAILY_REVIEW"
        and not row.get("selection_status")
        and _markdown_value(row.get("job_id"))
        and _markdown_value(row.get("job_id")) not in emitted_job_ids
    ]
    lines.extend(["## SELECTOR ERRORS / UNRESOLVED", ""])
    if not error_rows:
        lines.extend(["_No selector errors or unresolved rows outside the normal possible groups._", ""])
    else:
        for row in error_rows:
            job_id = _markdown_value(row.get("job_id"))
            emitted_job_ids.add(job_id)
            action = preserved_actions.get(job_id, "")
            summary = " | ".join([
                "REVIEW ERROR / UNRESOLVED",
                _markdown_value(row.get("region")),
                _markdown_value(row.get("town")),
                _markdown_value(row.get("title")),
            ])
            lines.extend([
                "---",
                f"action: {action}" if action else "action:",
                summary,
                f"job_id: {job_id}",
                "---",
                "",
            ])

    active_action_rows = []
    for row in rows:
        job_id = _markdown_value(row.get("job_id"))
        action = preserved_actions.get(job_id, "")
        if action in {"select", "exclude"} and job_id not in emitted_job_ids:
            active_action_rows.append((row, action))
            emitted_job_ids.add(job_id)

    lines.extend(["## ACTIVE MANUAL ACTIONS", ""])
    if not active_action_rows:
        lines.extend(["_No active manual actions outside the selected/possible groups._", ""])
    else:
        for row, action in active_action_rows:
            job_id = _markdown_value(row.get("job_id"))
            summary = " | ".join([
                _markdown_value(row.get("decision")),
                _markdown_value(row.get("region")),
                _markdown_value(row.get("town")),
                _markdown_value(row.get("salary_text")),
                _markdown_value(row.get("title")),
            ])
            lines.extend([
                "---",
                f"action: {action}",
                summary,
                f"job_id: {job_id}",
                "---",
                "",
            ])

    path.write_text("\n".join(lines), encoding="utf-8")


# Stale-job carry-forward has been removed for service-admin runs. Manual
# SELECT/EXCLUDE actions are applied only to jobs found in the current JobG8
# feed; previous output JSON is not read to recover missing job IDs.

def quarantine_output_encoding(outputs, report_rows, total_input):
    """Fail closed per identity; reject a systemic encoding incident."""
    markers = ("Â£", "Â", "â€“", "â€”", "â€", "Ã", "â?", "�", "“¢", '"¢')
    bad_ids = set()
    for items in outputs.values():
        for item in items:
            payload = json.dumps(clean_for_json(item), ensure_ascii=False)
            if any(marker in payload for marker in markers):
                job_id = str(item.get("job_id") or "").strip()
                if not job_id:
                    raise ValueError("Encoding quarantine requires a vacancy identity")
                bad_ids.add(job_id)
    if len(bad_ids) > 1 and len(bad_ids) * 100 > total_input:
        raise ValueError(f"Systemic output encoding failure: {len(bad_ids)} IDs / {total_input}")
    for job_id in sorted(bad_ids):
        print(f"WITHHELD_OUTPUT_ENCODING {job_id}")
    for row in report_rows:
        if str(row.get("job_id") or "").strip() in bad_ids:
            row["decision"] = "DROPPED"
            row["selection_status"] = "WITHHELD_ENCODING"
            row["reason"] = "irreparable output encoding; vacancy withheld"
    return {region: [item for item in items if str(item.get("job_id") or "").strip() not in bad_ids]
            for region, items in outputs.items()}


def write_outputs(
    outputs: dict[str, list[dict[str, Any]]],
    report_rows: list[dict[str, Any]],
    total_input: int,
    manual_decisions: ManualDecisionState | None = None,
) -> tuple[bool, bool]:
    OUTPUT_DIR.mkdir(exist_ok=True)

    manual_decisions = manual_decisions or ManualDecisionState(False, False, {}, set(), set())

    # Quarantine the identity across all scopes before ranking, so another
    # clean candidate can fill its place and reports reflect actual output.
    outputs = quarantine_output_encoding(outputs, report_rows, total_input)
    outputs, region_status = anchor_sort_and_select(
        outputs,
        report_rows,
        manual_rerun_mode=manual_decisions.rerun_mode,
        previously_selected_ids=set(),
    )

    for region, filename in OUTPUT_FILES.items():
        path = OUTPUT_DIR / filename
        payload = [clean_for_json(item) for item in outputs[region]]
        with path.open("w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)

    # Clean report rows after selection-status adjustment.
    report_rows = [clean_record_strings(row) for row in report_rows]

    # Compact daily selection dashboard.
    optional_report("selection summary", write_selection_summary_report, report_rows, region_status)

    # Short summary report
    report_path = REPORTS_DAILY_DIR / "validation-report-admin-service.csv"
    def write_validation_report():
        dropped_count = sum(1 for r in report_rows if r["decision"] == "DROPPED")
        included_count = sum(1 for r in report_rows if r["decision"] == "SELECTED")
        with atomic_report_file(report_path, encoding="utf-8-sig", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["metric", "value"], lineterminator="\n")
            writer.writeheader()
            writer.writerow({"metric": "total rows input", "value": total_input})
            writer.writerow({"metric": "total rows included", "value": included_count})
            writer.writerow({"metric": "total rows dropped", "value": dropped_count})
            for classification in ["HIGH_CONFIDENCE", "ELASTIC_FIT", "REVIEW_CONTEXT_DEPENDENT", "HARD_PASS", "OUT_OF_SCOPE"]:
                writer.writerow({
                    "metric": f"title classification count - {classification}",
                    "value": sum(1 for r in report_rows if r.get("title_classification") == classification),
                })
            for region in OUTPUT_FILES:
                status = region_status.get(region, {})
                writer.writerow({"metric": f"selection scenario - {region}", "value": status.get("scenario", "")})
                writer.writerow({"metric": f"selection message - {region}", "value": status.get("message", "")})
                writer.writerow({"metric": f"credible total - {region}", "value": status.get("credible_total", "")})
                writer.writerow({"metric": f"high confidence count - {region}", "value": status.get("high_confidence_count", "")})
                writer.writerow({"metric": f"anchor elastic count - {region}", "value": status.get("anchor_elastic_count", "")})
                writer.writerow({"metric": f"other elastic count - {region}", "value": status.get("other_elastic_count", "")})
                writer.writerow({"metric": f"total rows output - {region}", "value": len(outputs[region])})
                ids = "; ".join(item["job_id"] for item in outputs[region])
                writer.writerow({"metric": f"job_id included - {region}", "value": ids})

    optional_report("validation statistics CSV", write_validation_report)

    # Full audit report: this is the one to review daily.
    sorted_decision_rows = sorted(report_rows, key=decision_report_sort_key)
    optional_report("full decision audit CSV", write_decision_report, DECISION_REPORT_PATH, sorted_decision_rows)

    # Review sources for humans. The Markdown file is the GitHub-editable manual
    # source. It is regenerated in compact form while preserving explicit
    # action edits by job_id. The CSV remains a short preview/table overview for
    # backwards compatibility. The full decision report stays in
    # reports-daily as the audit/detail artifact.
    markdown_review_created = False
    csv_review_created = False
    MANUAL_DIR.mkdir(parents=True, exist_ok=True)
    preserved_markdown_actions: dict[str, str] = {}
    preserved_markdown_action_rows: list[dict[str, str]] = []
    markdown_review_existed = MANUAL_REVIEW_MD_PATH.exists()
    csv_review_existed = MANUAL_REVIEW_CSV_PATH.exists()
    markdown_review_can_write = True
    if markdown_review_existed:
        try:
            markdown_review_text = MANUAL_REVIEW_MD_PATH.read_text(encoding="utf-8-sig")
            if markdown_feed_date(markdown_review_text) == CURRENT_FEED_DATE:
                preserved_markdown_actions = _markdown_review_action_by_job_id(markdown_review_text)
                preserved_markdown_action_rows = _markdown_review_action_rows(markdown_review_text)
        except Exception:
            markdown_review_can_write = False
    if markdown_review_can_write:
        write_manual_review_markdown(
            MANUAL_REVIEW_MD_PATH,
            sorted_decision_rows,
            preserved_actions=preserved_markdown_actions,
            preserved_action_rows=preserved_markdown_action_rows,
        )
    markdown_review_created = not markdown_review_existed and markdown_review_can_write

    # The Markdown review remains the editable source of truth. Refresh the CSV
    # preview on each run so visible manual_override/manual_select columns mirror
    # the current Markdown actions by job_id.
    write_manual_review_csv(
        MANUAL_REVIEW_CSV_PATH,
        _manual_review_preview_rows(sorted_decision_rows, preserved_markdown_action_rows),
        markdown_actions=preserved_markdown_actions,
    )
    csv_review_created = not csv_review_existed

    return markdown_review_created, csv_review_created


def main() -> int:
    if not INPUT_DIR.exists():
        INPUT_DIR.mkdir()
        raise SystemExit("Created /input folder. Put the JobG8 export in it, then run again. Geo defaults to pipeline/geo/lookup.xlsx.")

    job_file = find_input_file(JOB_FILE_KEYWORDS)
    lookup_file = find_lookup_file(job_file)

    global ANCHOR_TOWNS, CURRENT_FEED_DATE
    ANCHOR_TOWNS = load_anchor_towns(lookup_file, "admin_service")
    CURRENT_FEED_DATE = resolve_feed_date(job_file)

    print(f"Reading JobG8 export: {job_file}")
    print(f"JobG8 feed date: {CURRENT_FEED_DATE}")
    job_df = read_table(job_file)
    validate_job_columns(job_df)

    print(f"Default geo lookup path: {DEFAULT_GEO_LOOKUP_DISPLAY_PATH}")
    print(f"Reading lookup file: {lookup_file}")
    lookup_df = read_xlsx_sheet(lookup_file)
    location_fallback_df = read_xlsx_sheet(lookup_file, sheet_name="LocationFallback")
    lookup = build_lookup(lookup_df)
    location_fallback_lookup = build_location_fallback_lookup(location_fallback_df)

    markdown_review_exists = MANUAL_REVIEW_MD_PATH.exists()
    human_review_csv_exists = MANUAL_REVIEW_CSV_PATH.exists()
    manual_decisions = load_manual_decisions(CURRENT_FEED_DATE)
    print(f"Markdown review file exists: {'yes' if markdown_review_exists else 'no'}")
    print(f"Human review CSV exists: {'yes' if human_review_csv_exists else 'no'}")
    if manual_decisions.load_warning:
        print(f"WARNING: {manual_decisions.load_warning}")
    print(f"Manual source used: {manual_decisions.source}")
    print(f"Manual rerun mode: {'yes' if manual_decisions.rerun_mode else 'no'}")
    print(f"Manual overrides loaded: {len(manual_decisions.overrides)}")
    print(f"Manual selections loaded: {len(manual_decisions.selections)}")
    print(f"Markdown excludes loaded: {manual_decisions.markdown_excludes_loaded}")
    print(f"Markdown selections loaded: {manual_decisions.markdown_selections_loaded}")
    if manual_decisions.rerun_mode:
        print("Same-day manual actions will be applied additively to routine auto-selection")

    overrides = manual_decisions.overrides
    manual_selects = manual_decisions.selections

    title_register = load_title_register()
    if title_register:
        print(f"Title classification register loaded: {len(title_register)} titles")
    else:
        print("Title classification register loaded: 0; using embedded V9 rule seeds")

    outputs, report_rows = process(job_df, lookup, location_fallback_lookup, overrides, manual_selects, title_register)
    markdown_review_created, csv_review_created = write_outputs(outputs, report_rows, len(job_df), manual_decisions)
    print(f"Markdown review file created: {'yes' if markdown_review_created else 'no'}")
    print(f"Human review CSV created: {'yes' if csv_review_created else 'no'}")
    existing_markdown_regenerated = markdown_review_exists and not markdown_review_created
    existing_csv_refreshed = human_review_csv_exists and not csv_review_created
    print(f"Existing Markdown review file regenerated compactly: {'yes' if existing_markdown_regenerated else 'no'}")
    print(f"Existing human review CSV refreshed: {'yes' if existing_csv_refreshed else 'no'}")
    if existing_markdown_regenerated and manual_decisions.rerun_mode:
        print("Existing Markdown review action edits preserved by job_id where present.")
    elif existing_markdown_regenerated:
        print("Previous-feed Markdown actions cleared before regenerating the current review.")
    if existing_csv_refreshed:
        print("Existing human review CSV preview refreshed from Markdown actions by job_id.")

    print("Done. Admin/service V2 selector workflow complete.")
    print(f"Input rows: {len(job_df)}")
    for region in OUTPUT_FILES:
        selected_count = sum(
            1 for row in report_rows
            if row.get("region") == region and row.get("selection_status") == "SELECTED"
        )
        print(f"{region} admin/service output: {selected_count} selected; check validation-report-admin-service.csv for actual count")
    print(f"Dropped rows: {sum(1 for r in report_rows if r['decision'] == 'DROPPED')}")
    print("Files written to /output-admin-service")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except pd.errors.ParserError as exc:
        raise SystemExit(f"STOP: row parsing error: {exc}") from exc
    except Exception as exc:
        raise SystemExit(f"STOP: unexpected error: {exc}") from exc

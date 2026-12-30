"""Public, bounded excerpts from the *already displayed* vacancy description.
Never expose raw feed fields, inferred eligibility, or employer identity.
"""
import html
import json
import re
import sys
from pathlib import Path

LABELS = {
    "qualification": "Qualifications mentioned",
    "experience": "Experience mentioned",
    "work_arrangement": "Working arrangements mentioned",
    "facility_mention": "Facilities mentioned (not verified employers)",
}
NOTE = ("Automatically selected excerpts from the published advert, not verified requirements. "
        "Read the full description for context; missing information does not mean a requirement is absent.")
PRIVATE = re.compile(r"https?://|www\.|\b[^\s@]+@[^\s@]+\.[a-z]{2,}\b|(?:password|accountnumber|token|api[_-]?key)\s*=", re.I)

def normalize(s):
    return " ".join(s.split())

# Same category keys, plus optional per-excerpt annotations. No new vacancy
# categories and no change to the version-1 fields arrays.
CRITERIA_STATUSES = {"required", "preferred", "not_essential", "conditional_or_conflict", "unspecified"}
# A separate bullet introducing an alternative route is not an unconditional
# requirement, even when that route has its own minimum or mandatory criteria.
ALTERNATIVE_ROUTE = re.compile(r"^\s*(?:[•●▪*–—-]\s*)?(?:or\b|alternatively\b)", re.I)
# A generic equal-opportunities policy may contain the words "experience
# required" without specifying any candidate experience for the vacancy.
EQUAL_OPPORTUNITY_POLICY = re.compile(
    r"\b(?:equal opportunit(?:y|ies)|(?:recruitment|employment|hiring|selection) decisions)\b", re.I)
GENERIC_POLICY_EXPERIENCE = re.compile(
    r"\bbased (?:solely |only |exclusively )?on (?:the )?"
    r"(?:skills and experience|qualifications and experience|experience and (?:skills|qualifications))"
    r"(?: (?:required|needed)(?: for (?:our professional services|(?:this|the) (?:role|position|job)))?)?"
    r"(?=\s*[-–—,;:.]?\s*(?:regardless of\b|irrespective of\b|without regard to\b|$))", re.I)

def generic_policy_experience(quote):
    if not EQUAL_OPPORTUNITY_POLICY.search(quote):
        return False
    remainder, removed = GENERIC_POLICY_EXPERIENCE.subn("", quote)
    # Preserve mixed excerpts if they also contain another experience mention.
    return bool(removed and not re.search(r"\bexperienc(?:e|ed)\b", remainder, re.I))

def public_evidence(description, extractor, include_criteria_status=False):
    if not isinstance(description, str) or not description or len(description)>60000:
        return {}
    try:
        # Treat input as displayed plaintext, not raw supplier HTML.
        normalized = normalize(description)
        candidate = extractor(html.escape(description, quote=False))
        fields = {}
        statuses = {}
        for field in LABELS:
            excerpts = []
            items = candidate.get(field, [])
            if field == "work_arrangement":
                # Prefer actual candidate working patterns over a generic
                # permanent/temporary contract when the three-excerpt cap bites.
                items = sorted(items, key=lambda item: not bool(re.search(
                    r"\b(?:hybrid|remote|work(?:ing)? from home|part[- ]?time|flexible (?:work(?:ing)?|hours))\b",
                    item.get("evidence", ""), re.I)))
            for item in items:
                quote = normalize(item.get("evidence", ""))
                if (not 5 <= len(quote) <= 450 or quote not in normalized or
                        PRIVATE.search(quote) or quote in excerpts):
                    continue
                if field == "experience" and generic_policy_experience(quote):
                    continue
                excerpts.append(quote)
                if field in ("qualification", "experience") and include_criteria_status:
                    from vacancy_metadata_pilot import criterion_status
                    # Only tag status from the excerpt itself, never an
                    # unshown heading or the absence of a word.
                    status = ("conditional_or_conflict" if ALTERNATIVE_ROUTE.match(quote)
                              else criterion_status(quote, field))
                    statuses.setdefault(field, []).append(status if status in CRITERIA_STATUSES else "unspecified")
                if len(excerpts) == 3:
                    break
            if excerpts:
                fields[field] = excerpts
        if statuses:
            fields["criteria_status"] = statuses
        return fields
    except Exception:
        # Enrichment is optional and must never block publication.
        return {}

def payload(fields):
    result = {"version": 1, "source": "published_advert_description",
              "interpretation": "unverified_excerpts_not_eligibility", "note": NOTE,
              "fields": {k: v for k, v in fields.items() if k in LABELS}}
    if fields.get("criteria_status"):
        result["criteria_status"] = fields["criteria_status"]
    return result

def render_html(fields):
    if not fields:
        return ""
    groups = "".join(
        '<h3>'+html.escape(LABELS[field])+'</h3><ul data-evidence-field="'+field+'">'+
        "".join("<li>"+html.escape(quote)+"</li>" for quote in quotes)+"</ul>"
        for field, quotes in fields.items() if field in LABELS)
    data = json.dumps(payload(fields), ensure_ascii=True).replace("<", "\\u003c")
    return ('<section aria-label="Advert evidence" id="ontap-advert-evidence-section">'
            '<h2>Advert evidence</h2><p>'+html.escape(NOTE)+'</p>'+groups+
            '<script type="application/json" id="ontap-advert-evidence">'+data+'</script></section>')

def main():
    from vacancy_metadata_pilot import evidence
    input_path, output_path = map(Path, sys.argv[1:])
    rows = json.loads(input_path.read_text(encoding="utf-8"))
    result = {}
    for row in rows:
        fields = public_evidence(row.get("description"), evidence, include_criteria_status=True)
        if fields:
            result[row["job_id"]] = fields
    output_path.write_text(json.dumps(result, ensure_ascii=True), encoding="utf-8")
    print(f"Advert evidence: {len(result)}/{len(rows)} published vacancies with excerpts.")

if __name__ == "__main__":
    main()

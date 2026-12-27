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

def public_evidence(description, extractor):
    if not isinstance(description, str) or not description or len(description)>60000:
        return {}
    try:
        # Treat input as displayed plaintext, not raw supplier HTML.
        normalized = normalize(description)
        candidate = extractor(html.escape(description, quote=False))
        fields = {}
        for field in LABELS:
            excerpts = []
            for item in candidate.get(field, []):
                quote = normalize(item.get("evidence", ""))
                if (not 5 <= len(quote) <= 450 or quote not in normalized or
                        PRIVATE.search(quote) or quote in excerpts):
                    continue
                excerpts.append(quote)
                if len(excerpts) == 3:
                    break
            if excerpts:
                fields[field] = excerpts
        return fields
    except Exception:
        # Enrichment is optional and must never block publication.
        return {}

def payload(fields):
    return {"version": 1, "source": "published_advert_description",
            "interpretation": "unverified_excerpts_not_eligibility", "note": NOTE, "fields": fields}

def render_html(fields):
    if not fields:
        return ""
    groups = "".join(
        '<h3>'+html.escape(LABELS[field])+'</h3><ul data-evidence-field="'+field+'">'+
        "".join("<li>"+html.escape(quote)+"</li>" for quote in quotes)+"</ul>"
        for field, quotes in fields.items())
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
        fields = public_evidence(row.get("description"), evidence)
        if fields:
            result[row["job_id"]] = fields
    output_path.write_text(json.dumps(result, ensure_ascii=True), encoding="utf-8")
    print(f"Advert evidence: {len(result)}/{len(rows)} published vacancies with excerpts.")

if __name__ == "__main__":
    main()

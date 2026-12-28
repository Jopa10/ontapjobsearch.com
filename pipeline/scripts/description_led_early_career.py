"""Conservative second look at rejected titles for genuine early-career office work.

The title remains an occupational hint, not an exception list. Require evidence
that the *advertised role* is accessible and multiple different substantive
duties in one family. This gate never overrides salary, geography, freshness,
non-vacancy, explicit owner exclusions, or review/deduplication decisions.
"""
import re
from html import unescape

def plain(value):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]*>", " ", unescape(str(value or "")))).strip()

def rx(pattern): return re.compile(pattern, re.I)

TITLE_ENTRY = rx(r"\b(?:graduates?|grad|junior|trainee|apprentice(?:ship)?|entry[- ]level|early[- ]career|intern(?:ship)?)\b")
# Explicit applicant/role evidence, not 'graduate visa', supervising graduates,
# recruitment of graduates for other roles, or employer-wide training claims.
DESC_ENTRY = rx(r"\b(?:recent|new|fresh|ambitious|business|law|finance|accounting|university)\s+graduates?\b(?!\s+visa)"
    r"|\bgraduates?\s+(?:with|looking|who|are welcome|will be considered|applications|opportunity)\b"
    r"|\b(?:ideal|suitable|opportunity|particularly suit(?:able)?|would suit)\s+(?:for\s+)?(?:a\s+)?(?:recent\s+)?graduates?\b"
    r"|\b(?:applications? from|welcome|consider|seeking|looking for)\s+(?:recent\s+)?graduates?\b"
    r"|\b(?:entry[- ]level|early[- ]career)\s+(?:role|opportunity|position|candidate|professional|finance|marketing|office|accounting)\b"
    r"|\bno (?:prior |previous |relevant )?experience (?:is )?(?:necessary|required|needed)\b"
    r"|\b(?:first (?:job|role|step)|school leaver|university leaver)\b")
NEGATIVE_ENTRY = rx(r"\b(?:not (?:an? )?(?:entry[- ]level|graduate)(?:\s+\w+){0,3}\s+(?:role|position)|not suitable for (?:law )?graduates?\b)")
RANK = rx(r"\b(?:senior|semi[- ]?senior|lead|leader|manager|head|director|chief|principal|partner|supervisor)\b")
OUT_TITLE = rx(r"\b(?:teacher|teaching|tutor|coach|trainer|school|sen|semh|send|classroom|learning support|cover supervisor|"
    r"psycholog\w*|mental health|behaviour support|care (?:assistant|worker)|support worker|nurs\w*|therap\w*|"
    r"driver|driving instructor|engineer|developer|software|it support|help ?desk|service desk|"
    r"technician|electrician|mechanic|warehouse operative|chef|cleaner|surveyor|architect|"
    r"recruitment consultant|headhunter|sales (?:executive|consultant|advisor|adviser|assistant)|customer (?:service|support) (?:advisor|adviser|assistant|representative)|call centre|contact centre|account manager|account handler|"
    r"estate agent|lettings negotiator|broker|financial advis(?:er|or)|financial planning|wealth|paraplanner|ifa|"
    r"investment (?:associate|analyst|adviser|advisor|manager)|mortgage adviser|insurance claims)\b")
OUT_DESC = rx(r"\b(?:candidate[- ]funded|self[- ]funded|course fees apply|job guarantee|"
    r"door[- ]to[- ]door sales|face[- ]to[- ]face sales|commission[- ]only|self[- ]employed|"
    r"paid survey|market research participant|operate (?:a )?forklift|forklift licen[cs]e (?:is )?required)\b")
# The fallback is for early-career posts, not ads merely mentioning early-career
# colleagues. Mandatory experience at senior level is incompatible.
EXPERIENCE_HOLD = rx(r"\b(?:minimum of |at least |minimum\s+)(?:[2-9]|[1-9][0-9]|two|three|four|five)\s*\+?\s*years?\b"
    r"|\b(?:[3-9]|[1-9][0-9])\s*\+?\s*years?[^.!?]{0,55}\b(?:required|essential|mandatory)\b")
LEGAL_LICENSE = rx(r"\b(?:qualified|admitted|practising|practicing)\s+(?:solicitor|barrister|lawyer)\b"
    r"|\b(?:LPC|SQE)\s+(?:complete(?:d)?|required|essential)\b"
    r"|\b(?:must|required|essential)\b.{0,45}\b(?:practising certificate|qualified solicitor|qualified lawyer)\b")
PROF_LICENSE = rx(r"\b(?:fully|newly|professionally)\s+qualified\s+(?:accountant|ACA|ACCA|CIMA)\b"
    r"|\b(?:ACA|ACCA|CIMA)\s+qualified\b"
    r"|\b(?:full or part|part or full) professional qualification\b")
# Context anchors are broad occupational concepts, not exact title overrides.
ANCHORS = {
 "admin_service": rx(r"\b(?:pa|ea|personal assistant|executive assistant|office|admin\w*|secretar\w*|reception\w*|business support|team assistant|operations|inventory|document|co-?ordinator|assistant)\b"),
 "finance_accounts": rx(r"\b(?:accounts?|accountant|accounting|accountancy|finance|financial|treasury|audit|tax|payroll|ledger|billing|biller|cashier|bookkeep\w*|credit control\w*)\b"),
 "legal_assistant_paralegal": rx(r"\b(?:legal|law|paralegal|litigation|conveyanc\w*|corporate governance|probate|company secretarial)\b"),
 "marketing": rx(r"\b(?:marketing|communications?|brand|social media|content|campaign|digital|public relations|pr|business development|events?)\b"),
}
GENERIC = rx(r"\b(?:graduate|trainee|apprentice|entry[- ]level)\b.*\b(?:scheme|programme|program|assistant|associate|executive|officer)\b")
DUTIES = {
 "admin_service": {
  "diaries_meetings": r"\b(?:diar(?:y|ies) management|manage\w* diar(?:y|ies)|schedul\w* meetings|coordinat\w* (?:internal and external )?meetings|room bookings|meeting logistics)\b",
  "office_operations": r"\b(?:office operations|office supplies|incoming (?:and outgoing )?post|courier deliveries|meeting rooms|office administration|stock administration)\b",
  "records_documents": r"\b(?:maintain\w* (?:accurate |administrative |company )?records|record keeping|data entry|updat\w* (?:internal systems|databases|records)|prepar\w* (?:documents|reports|presentations))\b",
  "correspondence": r"\b(?:manag\w* (?:a busy inbox|incoming emails|a high volume of incoming emails)|respond\w* to queries|client correspondence|customer queries|telephone enquiries)\b",
  "coordination": r"\b(?:travel arrangements|organis\w* (?:events|travel|appointments)|supplier(?:s| liaison)|order confirmations|purchase orders|expense claims)\b",
 },
 "finance_accounts": {
  "reconciliations": r"\b(?:bank|supplier|account|ledger|balance sheet|cash) reconciliations?\b|\breconcil\w* (?:bank|cash|accounts|balances|transactions)\b",
  "transactions": r"\b(?:process\w* (?:purchase |sales |supplier |client )?(?:invoices|payments|receipts|transactions)|payment operations|payment authori[sz]ation|authori[sz]\w* payments|payment-file uploads|record\w* bank transactions|process\w* sales and purchase invoices|payment runs?|cash movements|accounts payable|accounts receivable|invoice entry|issuing client invoices|transaction posting)\b",
  "accounting_records": r"\b(?:financial records|accounting records|treasury (?:trackers|records)|general ledger|bookkeeping|petty cash|cash declarations|post\w* (?:journals|transactions)|prepar\w* (?:journals|accruals)|maintain\w* ledgers)\b",
  "reporting": r"\b(?:management accounts|financial reporting|treasury reporting|management reports|operational statistics|operational reporting|financial statements|month[- ]end|year[- ]end accounts|balance sheets|statutory reporting)\b",
  "payroll_tax_audit": r"\b(?:payroll (?:processing|preparation|activities)|VAT returns|tax returns|audit testing|audit assignments|audit working papers)\b",
 },
 "legal_assistant_paralegal": {
  "research": r"\b(?:legal research|regulatory research|case law|legal precedents)\b",
  "drafting": r"\b(?:draft\w* (?:legal documents|contracts|applications|witness statements|correspondence)|prepar\w* (?:legal documents|corporate documentation|board minutes)|company resolutions|legal documentation)\b",
  "casework": r"\b(?:case preparation|case files|caseload|case records|claims against|litigation (?:matters|cases)|court documents)\b",
  "filing": r"\b(?:statutory registers|company records|companies house filings|statutory compliance|regulatory compliance|SRA regulations|legal systems|case management systems)\b",
  "legal_support": r"\b(?:dealing with (?:vulnerable and distressed )?clients|work\w* (?:closely |alongside )?(?:with )?(?:experienced )?solicitors|support\w* (?:solicitors|legal professionals|hearings)|client communications|client correspondence|company secretarial matters|legal administrative)\b",
 },
 "marketing": {
  "content": r"\b(?:content creation|creat\w* (?:engaging )?content|website content|copywriting|marketing collateral|marketing materials|brochures|practice profiles|content calendars)\b",
  "campaigns": r"\b(?:digital marketing campaigns|marketing campaigns|campaign (?:delivery|performance|management)|marketing initiatives|email campaigns|paid media|SEO activities)\b",
  "social": r"\b(?:social media (?:platforms|management|engagement|content|campaigns)|LinkedIn|Instagram|TikTok|social media competitor analysis)\b",
  "research_metrics": r"\b(?:market research|competitor research|market and competitor research|campaign performance|marketing analytics|competitor analysis|monitor\w* engagement|web analytics)\b",
  "events_communications": r"\b(?:client events|event coordination|coordinat\w* events|networking events|press releases|internal and external communications|brand (?:awareness|message)|CRM (?:systems|databases|campaigns))\b",
 },
}
DUTIES = {k:{name:rx(p) for name,p in sub.items()} for k,sub in DUTIES.items()}

def description_led_reason(title, description, category):
    """Return a traceable reason only if the second-look evidence clears every guard."""
    t,d=plain(title),plain(description)
    if category not in DUTIES or not t or not d: return ""
    if not (TITLE_ENTRY.search(t) or DESC_ENTRY.search(d)): return ""
    if NEGATIVE_ENTRY.search(d) or RANK.search(t) or OUT_TITLE.search(t) or OUT_DESC.search(d) or EXPERIENCE_HOLD.search(d): return ""
    # Preserve explicit absolute exclusions, including languages and IT.
    try:
        from . import service_admin_pipeline_core as admin
        from .finance_accounts_pipeline import _mandatory_finance_qualification
    except ImportError:
        import service_admin_pipeline_core as admin
        from scripts.finance_accounts_pipeline import _mandatory_finance_qualification
    absolute=admin.absolute_hard_fail_hits(admin.normalise_title_for_register(t))
    # 'accountant' is an occupational/seniority label already governed by
    # Finance's early-career rule; no other absolute exclusion may be bypassed.
    if any(x!="accountant/accountancy senior role" or category!="finance_accounts" for x in absolute): return ""
    if admin.LANGUAGE_REQUIRED_DESCRIPTION_RE.search(d) or _mandatory_finance_qualification(d) or PROF_LICENSE.search(d): return ""
    if category=="finance_accounts" and rx(r"\b(?:investment|wealth|mortgages?|insurance|pensions?|financial planning|financial advis(?:er|or)|banking consultant|financial crime|broker)\b").search(t):
        return ""
    if category=="legal_assistant_paralegal":
        if LEGAL_LICENSE.search(d): return ""
        if rx(r"\b(?:solicitor|barrister|lawyer|attorney)\b").search(t) and not (rx(r"\bparalegal\b").search(t) and DESC_ENTRY.search(d)): return ""
    elif rx(r"\b(?:solicitor|barrister|lawyer|attorney)\b").search(t): return ""
    anchors={k for k,p in ANCHORS.items() if p.search(t)}
    # Generic support words cannot reassign a clearly named Finance/Legal/Marketing role.
    if anchors-{"admin_service"}: anchors.discard("admin_service")
    if category not in anchors and not (not anchors and GENERIC.search(t)): return ""
    # Avoid classifying legal billing/cashiering as Legal; the actual work is Finance.
    if category=="legal_assistant_paralegal" and rx(r"\b(?:cashier|biller|billing|payroll|accounts?)\b").search(t): return ""
    hits={k:[name for name,p in rules.items() if p.search(d)] for k,rules in DUTIES.items()}
    # Strong duty evidence and a unique occupational fit. Do not let
    # generic admin terms in a specialist advert trigger a second family.
    minimum = 3
    # A two-cluster minimum is sufficient only with an explicit applicant
    # graduate cue, a clearly named family in the title and evidence of
    # actual casework or transactional accounting. This is not a title exception.
    if DESC_ENTRY.search(d) and category in anchors and category=="legal_assistant_paralegal" and "casework" in hits[category]:
        minimum = 2
    if DESC_ENTRY.search(d) and category in anchors and category=="finance_accounts" and "payroll_tax_audit" in hits[category] and "accounting_records" in hits[category]:
        minimum = 2
    if len(hits[category])<minimum: return ""
    if any(len(hits[k])>len(hits[category]) for k in anchors if k!=category): return ""
    if not anchors and any(len(hits[k])>=len(hits[category]) for k in hits if k!=category): return ""
    return "description-led early-career suitability: "+", ".join(hits[category])


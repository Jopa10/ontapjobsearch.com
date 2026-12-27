"""Read-only evidence extractor. No publication, ranking or eligibility decisions."""
import re
from html.parser import HTMLParser
from collections import defaultdict

class _Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts=[]
        self.skip=0
    def handle_data(self, data):
        if not self.skip: self.parts.append(data)
    def handle_starttag(self, tag, attrs):
        if tag in {'script','style','iframe','object'}: self.skip+=1
        if tag in {'p','li','br','div','h1','h2','h3','h4','tr','td'}:
            self.parts.append('\n')
    def handle_endtag(self, tag):
        if tag in {'script','style','iframe','object'} and self.skip: self.skip-=1
        if tag in {'p','li','div','h1','h2','h3','h4','tr','td'}:
            self.parts.append('\n')

QUAL = re.compile(r"\b(?:AAT|ACCA|ACA|CIMA|CILEX|NVQ|SVQ|LPC|SQE|GCSEs?|degree|diploma|qualified bookkeeper|qualified[/ ]part[- ]qualified|qualified by experience|(?:relevant|recognised|recognized|professional|accountancy|accounting) qualification|BC/BE|FNP|ACNP|BSN|specialty training program[- ]nursing|board[- ]certifi(?:ed|cation)|board[- ]eligible|licen[cs](?:e|ed|ure)|BLS|ACLS|PALS|DEA|certifications?|fellowship|NBCRNA|NCCPA|NCLEX|PA-C|APRN)\b",re.I)
# Explicit durations only; support decimals, ranges, written numbers and clinical specialisms.
NUMBER = r"(?:\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten)"
EXPERIENCE = re.compile(
    r"\b(?:(?:at least|minimum of|minimum|more than)\s+)?"+NUMBER+
    r"(?:\s*\(\d+\))?(?:\s*(?:[-–]|to)\s*"+NUMBER+r")?(?:\s*\+|\s+or more)?\s*"
    r"(?:years?|months?)(?:\(s\))?['’]?\s*(?:of\s+)?"
    r"(?:[A-Za-z][A-Za-z/-]*[,]?\s+|/\s+){0,9}experience\b", re.I)

EXPERIENCE_AS = re.compile(r"\b"+NUMBER+r"\s*(?:\+\s*)?(?:years?|months?)(?:\(s\))?\s+(?:of\s+)?(?:as (?:an? )?(?:registered nurse|RN|nurse practitioner|physician assistant|physician|accountant|bookkeeper|paralegal|administrator)|in (?:a clinical specialty|the role of))\b",re.I)
EXPERIENCE_PRACTICE = re.compile(r"\b"+NUMBER+r"(?:[-–]"+NUMBER+r")?\s+years?\s+minimum\s+within (?:accountancy )?practice\b",re.I)
EXPERIENCE_IN = re.compile(r"\b(?:work(?:ing|ed)?|done|practi[cs](?:e|ing|ed))\s+(?:in\s+)?[A-Za-z][A-Za-z ’'&/-]{1,45}\s+for\s+(?:at least\s+|minimum\s+)?"+NUMBER+r"\s+years?\b",re.I)

REQUIRED = re.compile(r"\b(?:required|must|essential|mandatory|at least|minimum|no new grads)\b",re.I)
PREFERRED = re.compile(r"\b(?:preferred|desirable|ideally|beneficial|advantageous|a plus|nice to have|not required|welcomed|helpful|preferably)\b",re.I)
CONDITIONAL = re.compile(r"\b(?:may be required|if required|where required|or obtained|within \d+ days|requirements may vary|most .* positions prefer|if not |if applicable|as applicable|or (?:possessing|equivalent|relevant)|in lieu of|or willingness to obtain|or obtain during orientation|eligible for/active|or be willing to obtain|or successful completion|or (?:the ability|eligible) to obtain)\b",re.I)
WORK = re.compile(r"\b(?:full[- ]?time|part[- ]?time|hybrid|remote(?:ly)?|locums?(?: tenens)?|permanent|temporary|fixed[- ]term|maternity cover|\d+(?:\.\d+)?(?:[-–]\d+)?[ -]+hours?\s+(?:per|a|each)\s+week|\d+(?:\.\d+)?[- ]hour work week|work(?:ing)? from home)\b",re.I)
WORK_FUSED_HEADING = re.compile(r"(?<!^)(?=(?:Position Highlights|Practice Environment|Responsibilities|Qualifications|Compensation & Benefits|Job Details|Position Details|Requirements)\s*:|(?<=program)Current |(?<=certification)Eligible |(?<=licensure)Strong |(?<=Variable )Scheduled Weekly Hours |(?<=Needed )Department )")
WORK_HEADING = re.compile(r"^(?:hours|schedule|scheduling|work(?:ing)? (?:hours|pattern|arrangement)|contract(?: type)?|employment type|job type|position type|type|shift|position details|location)\s*:",re.I)
WORK_ROLE = re.compile(r"\b(?:this (?:role|position|job)|(?:the|this) (?:role|position) (?:is|offers)|(?:working|work) hours|(?:on a|on either a) (?:full|part)[- ]time|hybrid working|hybrid role|(?:this|the) (?:is a )?(?:flexible,? )?(?:full|part)[- ]time (?:role|opportunity|position)|(?:full|part)[- ]time (?:opportunity|schedule|position)|opening for a locum|will consider part[- ]time|working in the office full time)\b",re.I)
FACILITY = re.compile(r"\b(?:[A-Z][A-Za-z&.'-]+[ ]+){1,7}(?:Hospital|Medical Center|Health Center|Medical Centre|Clinic|Care Center|Center for Rehabilitation and (?:Healthcare|Nursing))(?: of [A-Z][A-Za-z'-]+)?\b")
# Do not infer employer from a mention; only explicit facility-style names or a named place in a facility cue.
FACILITY_CUE = re.compile(r"\b(?:facility|hospital|clinic|worksite|practice site)\s*:\s*(?:[A-Z][A-Za-z&.'-]+\s+){1,5}[A-Z][A-Za-z&.'-]+\b")
WORK_PREFIX = re.compile(r"^(?:[•*–-]\s*)?(?:(?:flexible|permanent|temporary)[ ,]+)?(?:full[- ]time|part[- ]time|hybrid|remote|permanent|temporary)(?:\s*[,.!]|\s+(?:permanent|temporary|position|role|schedule|working|hours|office[- ]based|opportunity|or |and |direct[- ]hire)|$)",re.I)
WORK_DIRECT = re.compile(r"\b(?:this is a (?:fully remote|full[- ]time|part[- ]time|permanent|temporary)(?:,? (?:permanent|on[- ]site|remote|hybrid|office[- ]based))? (?:role|position|opportunity)|(?:location\s*:\s*)fully remote|(?:\d+:\d+|\d+ days? (?:in|at))\s+hybrid|this is a \d+ months? contract|provide [^.!?]{0,60} as a locum (?:physician|nurse|CRNA|clinician)|facility seeking locum|(?:full|part)[- ]time or (?:full|part)[- ]time|permanent [A-Z][^.!?]{0,70} role based)\b",re.I)
WORK_HOURS = re.compile(r"^(?:working hours|hours|work schedule|working pattern|scheduled weekly hours)\s*(?::|–|-|are|is)?\s*(?:flexible|\d+|Monday|Mon\b|full[- ]time|part[- ]time|as needed|variable)",re.I)
WORK_ADDITIONAL = re.compile(r"\b(?:on (?:an? )?(?:initial )?temporary basis|fixed[- ]term (?:maternity cover )?contract|part[- ]time opportunity|full[- ]time coverage|fully remote opportunity|remotely for a|seeking full[- ]time|seeking [^.!?]{0,100} for (?:an? )?(?:ongoing )?[^.!?]{0,35}locum(?:s)? opportunity|(?:ASAP[-– ]+ongoing|duration)[: -]+locum tenens|locum tenens coverage|locums? (?:opportunity|assignment)|flexible schedule to accommodate (?:full|part)[- ]time|(?:full|part)[- ]time (?:we see patients|and permanent|night roles)|(?:work|working) (?:a )?\d+[- ]hour schedule|permanent,? full[- ]time role|full[- ]time in the office|work (?:one|two|three|four|\d+) days? a week from home|(?:permanent|temporary)\s+(?:full|part)[- ]time)\b",re.I)
WORK_SCOPED = re.compile(r"^(?:[•*–-]\s*)?(?:Anticipated Schedule|Schedule|Status|Employment Type|Job Type|Type|Work Schedule)\s*:\s*(?:[\d]+(?:[x×]\d+|[-– ]+\d+)?|Monday|Mon\b|full[- ]?time|part[- ]?time|permanent|temporary|locum|hybrid|remote)|^(?:[•*–-]\s*)?Monday[-– ](?:to )?Friday[, :]|\b(?:on a permanent basis|work from home [\d]+(?:[-–][\d]+)? days? a week|permanent [A-Z][^.!?]{0,65} position, based|working \d+(?:\.\d+)? days per week|seeking a full[- ]time (?:nurse practitioner|physician assistant|physician|clinician)|full[- ]?time\s*with a minimum of \d+ working days per month)\b",re.I)
WORK_ABBREV = re.compile(r"^(?:[•*–-]\s*)?(?:\d+\s+)?(?:FT\s*(?:&|/|or)\s*PT|FT|PT)\s+(?:days|nights|evenings|weekends|positions?|roles?|schedule|hours)\b")
WORK_FUSED = re.compile(r"(?:Full[ -]?Time|Part[ -]?Time)(?:Permanent|Temporary|\d+ hour shifts)(?: Position)?",re.I)

WORK_EXPLICIT = re.compile(r"\b(?:\d+(?:\.\d+)?[- ]hour work week|(?:working|work) (?:approximately )?\d+(?:[-–]\d+)? hours (?:per|a|each) week)\b",re.I)
# Split at ordinary sentence boundaries and clear section headings, not commas, semicolons or credential alternatives.
SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9])")
FUSED_HEADING = re.compile(r"(?<!^)(?=(?:Position Highlights|Practice Environment|Responsibilities|Qualifications|Compensation & Benefits|Job Details|Position Details|Requirements)\s*:|(?<=program)Current |(?<=certification)Eligible |(?<=licensure)Strong |(?<=Variable )Scheduled Weekly Hours |(?<=Needed )Department )")
HEADING = re.compile(r"(?<!^)(?<!\w)(?=(?:Required Qualifications|Preferred Qualifications|Minimum Requirements|License & Certifications|Position Details|Schedule|Hours|Compensation & Benefits|About the Community|Practice Overview|Job Details|Requirements|Qualifications)\s*:|(?:Position Details|Required Qualifications|Preferred Qualifications|Practice Overview|About the Community|Compensation & Benefits)\s*[A-Z])")
# A supplier may glue headings and bullet points into one unpunctuated line.
STATUS_BOUNDARY = re.compile(r"(?<= required)\s+(?=[A-Z0-9])|(?<= preferred)\s+(?=[A-Z0-9])",re.I)
def _segments(text):
    text=" ".join(text.split())
    if not text: return []
    # Some supplier adverts are concatenated without newlines; split only clearly named sections.
    chunks=[piece for group in HEADING.split(text) for piece in FUSED_HEADING.split(group)] if len(text)>250 else [text]
    out=[]
    for chunk in chunks:
        if len(chunk)<=250: out.append(chunk.strip()); continue
        for part in SENTENCE.split(chunk):
            if len(part)>450 and re.match(r"^(?:Required Qualifications|Preferred Qualifications|Qualifications|Requirements)",part,re.I):
                out.extend(x.strip() for x in STATUS_BOUNDARY.split(part) if x.strip())
            elif part.strip(): out.append(part.strip())
    return out

SECTION = re.compile(r"^(?:requirements|qualifications(?: required)?|what (?:you(?:'ll| will) need|we(?:'re| are) looking for)|essential(?: criteria)?|preferred(?: qualifications)?|desirable|ideal candidate|skills and experience)\s*:?$",re.I)

def evidence(description):
    p=_Text();p.feed(str(description or ""));p.close()
    lines=[part for line in "".join(p.parts).splitlines() for part in _segments(line)]
    context=None;experience_section=False;out=defaultdict(list)
    for line in lines:
        if not line: continue
        if re.fullmatch(r"Experience\s*:",line,re.I):
            experience_section=True
            context=None
            continue
        if re.fullmatch(r"(?:Education|Licensure(?:/Certification/Listing)?|Certifications?|Qualifications|Requirements)\s*:",line,re.I):
            experience_section=False
        if SECTION.fullmatch(line):
            context="preferred" if PREFERRED.search(line) else "required" if REQUIRED.search(line) else "unspecified"
            continue
        if re.match(r"^(?:benefits|salary|rewards|compensation|responsibilities|duties|about (?:us|the company))\b",line,re.I):
            context=None;experience_section=False
        # preserve entire source line; refuse overlong paragraphs instead of attributing distant words.
        if len(line)>450: continue
        for field,found in [('qualification',QUAL.search(line)),('experience',EXPERIENCE.search(line) or EXPERIENCE_AS.search(line) or EXPERIENCE_IN.search(line) or EXPERIENCE_PRACTICE.search(line) or (experience_section and re.search(r'^(?:Required|Preferred)\s*:\s*'+NUMBER+r'\s*(?:years?|months?)\b',line,re.I)))]:
            if not found: continue
            if field=='experience' and re.search(r'years? of (?:service|employment)|years?[\'’]? experience, we (?:are|have|provide)|years? (?:of )?experience (?:in the industry|of our)|founded|company has|program automatically offered|\b[A-Z][A-Za-z]+ has \d+ years? of experience|years? of experience (?:as a company)|salary (?:based|depending) on experience',line,re.I): continue
            if field=='qualification':
                if re.search(r"\b(?:FNP|ACNP|BSN)\b",line,re.I) and not re.search(r"\b(?:education|degree|diploma|certif\w*|licen[cs]\w*|preferred|required|school of nursing|graduat\w*|DEA|BLS|ACLS|APRN)\b",line,re.I) and not re.search(r"\bBC/BE\b",line,re.I): continue
                if re.search(r"\b(?:licensed beds|reimbursement for|malpractice or licensure history|licensing concierge)\b",line,re.I): continue
                if re.fullmatch(r"(?:licen[cs](?:e|ure)|certifications?|license & certifications|education, experience, and licensure requirements|licensure/certification/listing)\s*:?",line,re.I): continue
                # Reject non-academic degree, invoice certificates, or credentials of other staff.
                if re.search(r"\b(?:degree of (?:accuracy|precision|autonomy|independence|flexibility|attention|detail|confidence)|customer certifications?|(?:payment|invoice|supplier|contract|account) certifications?|certified values|(?:reconcile|reconciliation) [^.!?]{0,100}certifications?|licensed (?:nursing staff|practical nurses|personnel)|unlicensed assistive personnel|updated CV[^.!?]{0,100}(?:license details|certification information))\b",line,re.I): continue
                if re.search(r"top of your license|certification support|maintaining licensing|scope of (?:practice|your license)|within your licensure scope|costs covered|recruitment incentives|paid (?:training|fellowship)|fellowship programs? offered|education benefits|tuition assistance|reimbursement for professional licenses|we provide.*(?:training|fellowship)|fellowship directors|licen[cs]e reimbursement|loan forgiveness|student loan|benefits for |company benefits|free training|paid CME|paid education",line,re.I): continue
            # Mixed criteria can have different statuses; never treat every credential on a line as preferred or required.
            mixed = field=="qualification" and PREFERRED.search(line) and (len(QUAL.findall(line))>1 or EXPERIENCE.search(line) or WORK.search(line))
            if CONDITIONAL.search(line) or mixed or (field=="experience" and PREFERRED.search(line) and len(re.findall(r"experience",line,re.I))>1) or (REQUIRED.search(line) and PREFERRED.search(line)):
                status='conditional_or_conflict'
            elif PREFERRED.search(line): status='preferred'
            elif REQUIRED.search(line): status='required'
            else: status=context or 'unspecified'
            out[field].append({'status':status,'evidence':line})
        work_candidate=(WORK.search(line) and (re.match(r"^Position Details\s+",line,re.I) or WORK_HEADING.search(line) or WORK_ROLE.search(line) or WORK_PREFIX.search(line) or WORK_EXPLICIT.search(line) or WORK_DIRECT.search(line) or WORK_ADDITIONAL.search(line))) or WORK_HOURS.search(line) or WORK_ADDITIONAL.search(line) or WORK_ABBREV.search(line) or WORK_FUSED.search(line) or WORK_SCOPED.search(line)
        work_noise=re.search(r"\b(?:full[- ]time and part[- ]time positions from day one|benefits for|full[- ]time employees|part[- ]time employees|recruitment agency|employment agency|permanent recruitment|temporary workers|career opportunities|our vacancies|other jobs|part[- ]time assistant|full[- ]time assistant|generalized description|positions are temporary assignments|career site)\b",line,re.I)
        if work_candidate and not work_noise:
            out['work_arrangement'].append({'status':'conditional' if re.search(r'\b(?:possibility|potential(?:ly)? (?:to become|for|hybrid|remote)|possible|dependent|may|consider(?:ed|ing)?|scope for|open to|view to|if|TBC|to be confirmed|ideally|temporary[- ]to[- ]permanent|temp[- ]to[- ]perm|not available|not offered|no remote|not remote)\b',line,re.I) or re.search(r'\bor\b',line) else 'stated','evidence':line})
        if FACILITY.search(line) or FACILITY_CUE.search(line):
            for m in list(FACILITY.finditer(line))+list(FACILITY_CUE.finditer(line)):
                if not re.search(r'federally qualified health center|community hospital|acute care hospital|care hospital|hospital review|private hospital|dermatology clinic|weight loss clinic|outpatient clinic|primary care clinic|family practice clinic|specialty clinic|medical clinic|hospital permanent|administration private|trauma center|medical center of excellence|health center of excellence|medical school|hospital system|work setting|facility type|hospital medicine|care center of excellence',m.group(),re.I) and not re.search(r'^(?:Facility Type|Work Setting):|Becker.s Hospital Review|world-famous .*?Medical Center \(\d+ miles? away\)',line,re.I):
                    out['facility_mention'].append({'status':'mention_only','evidence':line})
    return {k:list({tuple(i.items()):i for i in v}.values()) for k,v in out.items()}

if __name__=='__main__':
    import argparse,json
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',help='JSON list with id and description');args=p.parse_args()
    rows=json.load(open(args.input,encoding='utf-8'))
    print(json.dumps([{'id':r['id'],'evidence':evidence(r.get('description'))} for r in rows],ensure_ascii=False,indent=2))

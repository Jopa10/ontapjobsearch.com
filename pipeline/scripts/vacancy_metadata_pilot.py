"""Read-only evidence extractor. No publication, ranking or eligibility decisions."""
import re
from html import unescape
from html.parser import HTMLParser
from collections import defaultdict

class _Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts=[]
    def handle_data(self, data):
        self.parts.append(data)
    def handle_starttag(self, tag, attrs):
        if tag in {'p','li','br','div','h1','h2','h3','h4','tr'}:
            self.parts.append('\n')
    def handle_endtag(self, tag):
        if tag in {'p','li','div','h1','h2','h3','h4','tr'}:
            self.parts.append('\n')

QUAL = re.compile(r"\b(?:AAT|ACCA|ACA|CIMA|CILEX|GCSEs?|degree|diploma|qualified bookkeeper|specialty training program[- ]nursing|board[- ]certifi(?:ed|cation)|board[- ]eligible|licen[cs](?:e|ed|ure)|BLS|ACLS|PALS|DEA|certifications?|fellowship)\b",re.I)
EXPERIENCE = re.compile(r"\b(?:(?:at least|minimum of|minimum|more than|one or more|two or more)\s+)?(?:\d+|one|two|three|four|five|six|six months)\s*\+?\s*(?:years?|months?)(?:\(s\))?['’]?\s*(?:of\s+)?(?:relevant\s+|clinical\s+|conveyancing\s+|professional\s+)?experience\b",re.I)
REQUIRED = re.compile(r"\b(?:required|must|essential|mandatory|at least|minimum|no new grads)\b",re.I)
PREFERRED = re.compile(r"\b(?:preferred|desirable|ideally|beneficial|advantageous|a plus|nice to have|not required)\b",re.I)
CONDITIONAL = re.compile(r"\b(?:may be required|if required|where required|or obtained|within \d+ days|requirements may vary|most .* positions prefer|if not |if applicable|as applicable|or (?:possessing|equivalent|relevant)|in lieu of|or willingness to obtain|or obtain during orientation|eligible for/active|or be willing to obtain|or successful completion|or (?:the ability|eligible) to obtain)\b",re.I)
WORK = re.compile(r"\b(?:full[- ]time|part[- ]time|hybrid|remote|locum(?: tenens)?|permanent|temporary|\d+(?:\.\d+)?\s+hours\s+(?:per|a|each)\s+week)\b",re.I)
WORK_HEADING = re.compile(r"^(?:hours|schedule|scheduling|work(?:ing)? (?:hours|pattern|arrangement)|contract(?: type)?|job type|shift|position details)\s*:",re.I)
WORK_ROLE = re.compile(r"\b(?:this (?:role|position|job)|(?:the|this) (?:role|position) (?:is|offers)|(?:working|work) hours|(?:on a|on either a) (?:full|part)[- ]time|hybrid working)\b",re.I)
FACILITY = re.compile(r"\b(?:[A-Z][A-Za-z&.'-]+[ ]+){1,7}(?:Hospital|Medical Center|Health Center|Medical Centre)(?:[ ]+[A-Z][A-Za-z'-]+)?\b")
SECTION = re.compile(r"^(?:requirements|qualifications(?: required)?|what (?:you(?:'ll| will) need|we(?:'re| are) looking for)|essential(?: criteria)?|preferred(?: qualifications)?|desirable|ideal candidate|skills and experience)\s*:?$",re.I)

def evidence(description):
    p=_Text();p.feed(str(description or ""));p.close()
    lines=[" ".join(s.split()) for s in "".join(p.parts).splitlines()]
    context=None;out=defaultdict(list)
    for line in lines:
        if not line: continue
        if SECTION.fullmatch(line):
            context="preferred" if PREFERRED.search(line) else "required" if REQUIRED.search(line) else "unspecified"
            continue
        if re.match(r"^(?:benefits|salary|rewards|compensation|responsibilities|duties|about (?:us|the company))\b",line,re.I):
            context=None
        # preserve entire source line; refuse overlong paragraphs instead of attributing distant words.
        if len(line)>250: continue
        for field,found in [('qualification',QUAL.search(line)),('experience',EXPERIENCE.search(line))]:
            if not found: continue
            if field=='qualification':
                if re.fullmatch(r"(?:licen[cs](?:e|ure)|certifications?|license & certifications|education, experience, and licensure requirements)\s*:?",line,re.I): continue
                if re.search(r"top of your license|certification support|maintaining licensing|scope of (?:practice|your license)|within your licensure scope|costs covered|recruitment incentives|paid (?:training|fellowship)|fellowship programs? offered|education benefits|tuition assistance|reimbursement for professional licenses|we provide.*(?:training|fellowship)|fellowship directors",line,re.I): continue
            # Mixed criteria can have different statuses; never treat every credential on a line as preferred or required.
            mixed = field=="qualification" and PREFERRED.search(line) and len(QUAL.findall(line))>1
            if CONDITIONAL.search(line) or mixed or (REQUIRED.search(line) and PREFERRED.search(line)):
                status='conditional_or_conflict'
            elif PREFERRED.search(line): status='preferred'
            elif REQUIRED.search(line): status='required'
            else: status=context or 'unspecified'
            out[field].append({'status':status,'evidence':line})
        if WORK.search(line) and (WORK_HEADING.search(line) or WORK_ROLE.search(line)):
            out['work_arrangement'].append({'status':'conditional' if re.search(r'possibility|potential|may|considered|scope for|open to',line,re.I) else 'stated','evidence':line})
        if FACILITY.search(line):
            for m in FACILITY.finditer(line):
                if not re.search(r'federally qualified health center|community hospital|acute care hospital|care hospital|hospital review',m.group(),re.I) and not re.search(r'^(?:Facility Type|Work Setting):|Becker.s Hospital Review',line,re.I):
                    out['facility_mention'].append({'status':'mention_only','evidence':line})
    return {k:list({tuple(i.items()):i for i in v}.values()) for k,v in out.items()}

if __name__=='__main__':
    import argparse,json
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',help='JSON list with id and description');args=p.parse_args()
    rows=json.load(open(args.input,encoding='utf-8'))
    print(json.dumps([{'id':r['id'],'evidence':evidence(r.get('description'))} for r in rows],ensure_ascii=False,indent=2))

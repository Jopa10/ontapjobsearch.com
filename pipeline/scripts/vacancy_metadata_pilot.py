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

QUAL = re.compile(r"\b(?:AAT|ACCA|ACA|CIMA|CILEX|NVQ|SVQ|LPC|SQE|GCSEs?|A[- ]levels?|BTEC|HNC|HND|CIPD|CIM|MAAT|ATT|CTA|ICAEW|degree|diploma|qualified bookkeeper|qualified[/ ]part[- ]qualified|qualified by experience|(?:relevant|recognised|recognized|professional|accountancy|accounting|paralegal|legal) qualifications?|law graduate|BC/BE|FNP|ACNP|BSN|specialty training program[- ]nursing|board[- ]certifi(?:ed|cation)|board[- ]eligible|licen[cs](?:e|ed|ure)|BLS|ACLS|PALS|ATLS|NRP|CPR|DEA|certifications?|fellowship[- ]trained|fellowship|graduate of (?:an?|the) accredited (?:nursing |medical |professional )?(?:school|program|college)|graduat(?:ed|ion) from (?:an?|the) accredited (?:nursing |medical |professional )?(?:school|program|college)|NBCRNA|NCCPA|NCLEX|PA-C|APRN)\b",re.I)
# Explicit durations only; support decimals, ranges, written numbers and clinical specialisms.
NUMBER = r"(?:\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten)"
EXPERIENCE = re.compile(
    r"\b(?:(?:at least|minimum of|minimum|more than)\s+)?"+NUMBER+
    r"(?:\s*\(\d+\))?(?:\s*(?:[-–]|to)\s*"+NUMBER+r")?(?:\s*\+|\s+or more)?\s*"
    r"(?:years?|months?)(?:\(s\))?['’]?\s*(?:\+\s*)?(?:of\s+)?"
    r"(?:[A-Za-z0-9][A-Za-z0-9/-]*[,]?\s+|/\s+){0,9}experience\b", re.I)

EXPERIENCE_AS = re.compile(r"\b"+NUMBER+r"\s*(?:\+\s*)?(?:years?|months?)(?:\(s\))?\s+(?:of\s+)?(?:as (?:an? )?(?:registered nurse|RN|nurse practitioner|physician assistant|physician|accountant|bookkeeper|paralegal|administrator)|in (?:a clinical specialty|the role of))\b",re.I)
EXPERIENCE_PRACTICE = re.compile(r"\b"+NUMBER+r"(?:[-–]"+NUMBER+r")?\s+years?\s+minimum\s+within (?:accountancy )?practice\b",re.I)
EXPERIENCE_IN = re.compile(r"\b(?:work(?:ing|ed)?|done|practi[cs](?:e|ing|ed))\s+(?:in\s+)?[A-Za-z][A-Za-z ’'&/-]{1,45}\s+for\s+(?:at least\s+|minimum\s+)?"+NUMBER+r"\s+years?\b",re.I)

EXPERIENCE_DOMAIN = re.compile(r"\b"+NUMBER+r"(?:\s*[-–]\s*"+NUMBER+r")?\s*\+?\s*years?\s*\+?\s+(?:in (?:marketing|accounting|finance|conveyancing|clinical practice|nursing|[A-Za-z]+ law)|(?:of )?(?:B2B|B2C) marketing experience)\b|\b(?:Preferred|Required|Minimum) Experience\s*:\s*"+NUMBER+r"\s*\+?\s*(?:years?|months?)\b|\b"+NUMBER+r"\s+years? prior (?:Registered Nurse|RN|[A-Za-z]+) experience\b",re.I)
# Candidate experience can be explicit without a duration. Keep the whole line
# so that the subject, sector and strength of the requirement are not lost.
EXPERIENCE_UNTIMED = re.compile(
    r"\b(?:previous|prior|relevant|proven|demonstrable|practical|hands[- ]on|strong|solid|substantial|extensive|some|recent|commercial|professional|significant)\s+(?:[A-Za-z][A-Za-z/&-]*\s+){0,3}experience\b"
    r"|^(?:[•●▪*–-]\s*)?(?:experience|experienced)\s+(?:in|of|with|using|working|within|as|managing|supporting|handling|is|would|preferred|required|desirable|essential|not)\b"
    r"|\b(?:you (?:will |should )?(?:have|bring|possess)|candidates? (?:must|should) have|we (?:are looking for|require) (?:someone with|candidates? with)?)\s+(?:[A-Za-z][A-Za-z/&-]*\s+){0,4}experience\b"
    r"|\bexperience\s+(?:is |would be |will be )?(?:required|essential|mandatory|preferred|desirable|beneficial|advantageous|helpful|not (?:required|essential|necessary|mandatory)|a plus)\b"
    r"|\b(?:no|without)\s+(?:previous |prior |relevant |work |professional )?experience(?:\s+(?:is )?(?:required|needed|necessary|essential|welcome[d]?))?\b"
    r"|\b(?:SAP|Sage|Xero|Excel|QuickBooks|Microsoft Office|payroll|accounts|finance|accounting|administration|reception|conveyancing|paralegal|marketing|clinical|nursing|hospital|office)\s+experience\b", re.I)
EXPERIENCE_NOISE = re.compile(
    r"\b(?:customer|client|patient|user|employee|candidate|guest|visitor|shopping|digital user) experience\b"
    r"|\b(?:our|their|the company['’]s|the agency['’]s)\s+(?:extensive |combined |years of )?experience\b"
    r"|\b(?:we (?:have|bring|offer|boast)|(?:company|agency|firm|business|team) (?:has|have|brings|boasts))\b"
    r"|\b(?:salary|pay|rate|remuneration|compensation)\s+(?:will be |is )?(?:based on|dependent on|depending on|commensurate with)\s+experience\b"
    r"|\bdepending on experience\b|\bexperience (?:for our|for customers|for patients|for users|of our customers)\b", re.I)
NOT_ESSENTIAL = re.compile(
    r"\b(?:not (?:strictly )?(?:essential|required|necessary|mandatory)|need not|do(?:es)? not need|no (?:previous |prior |relevant |work |professional )?experience (?:is )?(?:required|needed|necessary|essential)|no (?:formal |specific |professional )?qualifications? (?:are |is )?(?:required|needed|necessary))\b", re.I)
REQUIRED = re.compile(r"\b(?:required|must|essential|mandatory|at least|minimum|no new grads)\b",re.I)
PREFERRED = re.compile(r"\b(?:preferred|desirable|ideally|beneficial|advantageous|a plus|nice to have|welcomed|helpful|preferably)\b",re.I)
CONDITIONAL = re.compile(r"\b(?:may be required|if required|where required|or obtained|within \d+ days|requirements may vary|most .* positions prefer|if not |if applicable|as applicable|or (?:possessing|equivalent|relevant)|in lieu of|or willingness to obtain|or obtain during orientation|eligible for/active|or be willing to obtain|or successful completion|or (?:the ability|eligible|ability) to obtain|or be working towards|working towards (?:one|the qualification)|eligible to obtain|ability to obtain|within \d+ (?:months|years))\b",re.I)
WORK = re.compile(r"\b(?:full[- ]?time|part[- ]?time|hybrid|remote(?:ly)?|locums?(?: tenens)?|permanent|temporary|fixed[- ]term|maternity cover|\d+(?:\.\d+)?(?:[-–]\d+)?[ -]+hours?\s+(?:per|a|each)\s+week|\d+(?:\.\d+)?[- ]hour work week|work(?:ing)? from home)\b",re.I)
WORK_HEADING = re.compile(r"^(?:hours|schedule|scheduling|work(?:ing)? (?:hours|pattern|arrangement)|contract(?: type)?|employment type|job type|position type|type|shift|position details|location)\s*:",re.I)
WORK_ROLE = re.compile(r"\b(?:this (?:role|position|job)|(?:the|this) (?:role|position) (?:is|offers)|(?:working|work) hours|(?:on a|on either a) (?:full|part)[- ]time|hybrid working|hybrid role|(?:this|the) (?:is a )?(?:flexible,? )?(?:full|part)[- ]time (?:role|opportunity|position)|(?:full|part)[- ]time (?:opportunity|schedule|position)|opening for a locum|will consider part[- ]time|working in the office full time)\b",re.I)
FACILITY = re.compile(r"\b(?:[A-Z][A-Za-z&.'-]+[ ]+){1,7}(?:Hospital|Medical Center|Health Center|Medical Centre|Clinic|Care Center|Regional (?:Midtown|Northside|Southside) Campus|County Jail|County Detention Center|Correctional Facility|Center for Rehabilitation and (?:Healthcare|Nursing))(?: of [A-Z][A-Za-z'-]+)?\b")
# Do not infer employer from a mention; only explicit facility-style names or a named place in a facility cue.
FACILITY_CUE = re.compile(r"\b(?:facility|hospital|clinic|worksite|practice site)\s*:\s*(?:[A-Z][A-Za-z&.'-]+\s+){1,5}[A-Z][A-Za-z&.'-]+\b")
WORK_PREFIX = re.compile(r"^(?:[•*–-]\s*)?(?:(?:flexible|permanent|temporary)[ ,]+)?(?:full[- ]time|part[- ]time|hybrid|remote|permanent|temporary)(?:\s*[,.!]|\s+(?:permanent|temporary|position|role|schedule|working|hours|office[- ]based|opportunity|or |and |direct[- ]hire)|$)",re.I)
WORK_DIRECT = re.compile(r"\b(?:this is a (?:fully remote|full[- ]time|part[- ]time|permanent|temporary)(?:,? (?:permanent|on[- ]site|remote|hybrid|office[- ]based))? (?:role|position|opportunity)|(?:location\s*:\s*)fully remote|(?:\d+:\d+|\d+ days? (?:in|at))\s+hybrid|this is a \d+ months? contract|provide [^.!?]{0,60} as a locum (?:physician|nurse|CRNA|clinician)|facility seeking locum|(?:full|part)[- ]time or (?:full|part)[- ]time|permanent [A-Z][^.!?]{0,70} role based)\b",re.I)
WORK_HOURS = re.compile(r"^(?:working hours|hours|work schedule|working pattern|scheduled weekly hours)\s*(?::|–|-|are|is)?\s*(?:flexible|\d+|Monday|Mon\b|full[- ]time|part[- ]time|as needed|variable)",re.I)
WORK_ADDITIONAL = re.compile(r"\b(?:on (?:an? )?(?:initial )?temporary basis|fixed[- ]term (?:maternity cover )?contract|part[- ]time opportunity|full[- ]time coverage|fully remote opportunity|remotely for a|seeking full[- ]time|seeking [^.!?]{0,100} for (?:an? )?(?:ongoing )?[^.!?]{0,35}locum(?:s)? opportunity|(?:ASAP[-– ]+ongoing|duration)[: -]+locum tenens|locum tenens coverage|locums? (?:opportunity|assignment)|flexible schedule to accommodate (?:full|part)[- ]time|(?:full|part)[- ]time (?:we see patients|and permanent|night roles)|(?:work|working) (?:a )?\d+[- ]hour schedule|permanent,? full[- ]time role|full[- ]time in the office|work (?:one|two|three|four|\d+) days? a week from home|(?:permanent|temporary)\s+(?:full|part)[- ]time)\b",re.I)
WORK_SCOPED = re.compile(r"^(?:[•*–-]\s*)?(?:Anticipated Schedule|Schedule|Status|Employment Type|Job Type|Type|Work Schedule)\s*:\s*(?:[\d]+(?:[x×]\d+|[-– ]+\d+)?|Monday|Mon\b|full[- ]?time|part[- ]?time|permanent|temporary|locum|hybrid|remote)|^(?:[•*–-]\s*)?Monday[-– ](?:to )?Friday[, :]|\b(?:on a permanent basis|work from home [\d]+(?:[-–][\d]+)? days? a week|permanent [A-Z][^.!?]{0,65} position, based|working \d+(?:\.\d+)? days per week|seeking a full[- ]time (?:nurse practitioner|physician assistant|physician|clinician)|full[- ]?time\s*with a minimum of \d+ working days per month)\b",re.I)
WORK_CONTEXTUAL = re.compile(r"^(?:Locums? (?:CRNA|Physician|NP|PA|[A-Z][a-z]+ Physician)|(?:[•*–-]\s*)?(?:Typical Shifts|Hours of Work|Days of Week)\s*(?::|are)\s*\d+)|\b(?:seeking (?:an? )?(?:skilled |experienced )?locum (?:CRNA|physician|nurse practitioner|physician assistant)|independent contract reviewers?(?=\s*\(1099\))|1099 independent contractor|flexibility in scheduling.{0,60}work as much or as little as you like|work (?:from home|remotely) \d+ days? (?:per|a) week|(?:offering|offers) (?:a )?hybrid (?:working|arrangement)|locums? [A-Z][a-z]+ [A-Z][a-z]+.{0,40}\bcoverage)\b",re.I)
WORK_PATTERN = re.compile(r"^(?:[•*–-]\s*)?(?:(?:work|working|your|shift|scheduled weekly|standard office|hours per week|hours of coverage|anticipated)\s+)?(?:hours|schedule|pattern|shift hours|hours per week|hours of coverage|dates/schedule|schedule/coverage|position schedule|opportunity)\s*:\s*(?:full[- ]?time|part[- ]?time|permanent|temporary|flexible|[0-9]|Monday|Mon\b|M-F|weekend|nights|days|evenings|PRN)|^(?:[•*–-]\s*)?(?:M-F|Mon(?:day)?[-– ](?:to )?Fri(?:day)?|Monday to Friday|Mon-Thurs|Mon-Fri)\s*[, :\-]+\s*(?:[0-9]|\()|\b(?:full[- ]?time|part[- ]?time)\s+(?:[0-9]|independent|certified|W2|vacanc(?:y|ies)|opportunit(?:y|ies)|and PRN)|\b(?:flexible working arrangements|flexible scheduling|flexible hours|hybrid work is available|home[- ]based role|fully remote working|temporary assignment|temporary contract|temporary support|maternity leave assignment|(?:offering|offers) (?:a )?(?:temporary|permanent) (?:role|contract)|[0-9]+(?:[-–][0-9]+)? month(?:s)? (?:FTC|contract)|[0-9]+(?:[-–][0-9]+)? hours? (?:per|a|each) week|[0-9]+ hour working week|(?:seeking|hiring) (?:a |an )?[^.!?]{0,75} (?:locum coverage|locum services|contractors)|[0-9]+ hour call locum coverage|(?:locum|locums) coverage|[0-9]+ shifts per month|[0-9]+/[0-9]+ schedule|(?:one|two|three|[0-9]+) (?:or (?:one|two|three|[0-9]+) )?Saturdays per month|no nights or weekends|no weekends|no more than [0-9]+ daysannuallyof|[0-9]+(?:\.[0-9]+)? surgery days/week|[0-9]+ day week is preferred)\b",re.I)
# Explicit schedule values even when suppliers omit punctuation, headings or spaces.
# These are candidate-work arrangements, not organisation opening hours or benefit entitlements.
DAY = r"(?:Mon(?:day)?|Tue(?:s(?:day)?)?|Wed(?:s|nesday)?|Thu(?:rs(?:day)?)?|Fri(?:day)?|Sat(?:urday)?|Sun(?:day)?)"
COUNT = r"(?:[1-9]\d?(?:\.\d+)?|one|two|three|four|five|six|seven)"
DAY_RANGE = DAY+r"\s*(?:[-–/]|to|through|thru|and)\s*"+DAY
DAY_LIST = DAY+r"(?:\s*,\s*"+DAY+r"){1,6}"
CLOCK = r"(?:[01]?\d|2[0-3])(?::[0-5]\d|\.[0-5]\d)?\s*(?:a\.?m\.?|p\.?m\.?|[ap])?"
WORK_DAY = re.compile(r"^(?:[•*–-]\s*)?(?:(?:schedule|working pattern|working hours|weekdays|days of work|hours)\s*[:–-]\s*)?(?:"+DAY_RANGE+r"|"+DAY_LIST+r"|M\s*[-–]\s*F|weekdays|weekends)(?:\s*[,.:;–-]?\s*(?:$|\(|"+CLOCK+r"\s*[-–]|day shift|only|with|working|hours))",re.I)
WORK_TIME = re.compile(r"^(?=.{0,80}(?:\d\s*(?:a\.?m\.?|p\.?m\.?|[ap])\b|\d:[0-5]\d))(?:[•*–-]\s*)?(?:(?:shift(?: hours)?|hours(?: of work)?|schedule|working hours)\s*[:–-]\s*)?(?:"+CLOCK+r"\s*(?:[-–]|to)\s*"+CLOCK+r")(?:\s*(?:$|on\b|[,.()]|"+DAY+r"\b|shift\b))",re.I)
WORK_EXTRA = re.compile(
    r"\b(?:fulltime|parttime)\s+(?:permanent|temporary|basis|position|role|hours|opportunity)\b"
    r"|\b(?:full[- ]time|part[- ]time)\s+(?:direct[- ]hire|[A-Z][a-z]+(?:\s+[A-Z][a-z]+){0,4}\s+(?:position|role|opportunity))\b"
    r"|\b(?:on a|on an|an initial|initially a)\s+\d+[- ]months?\s+(?:fixed[- ]term\s+)?contract\b"
    r"|^(?:[•*–-]\s*)?(?:An initial |Initial )?\d+[- ]months?\s+(?:fixed[- ]term\s+)?contract\b"
    r"|\b(?:ongoing need for a|need for a|looking for a|seeking a)\s+(?:flexible\s+)?locums?\s+(?:CRNA|NP|PA|OBGYN|OB/GYN|physician|nurse practitioner|physician assistant)\b"
    r"|^(?:[•*–-]\s*)?(?:[A-Z][A-Za-z/&-]+\s+){0,6}locums?\s+(?:job|tenens job|tenens assignment)\b"
    r"|^(?:[•*–-]\s*)?(?:setting|work setting|work location|work arrangement|hybrid policy)\s*:\s*(?:remote|hybrid|on[- ]?site|office[- ]based|"+COUNT+r"\s+days? in (?:the )?office)\b"
    r"|\b(?:100%\s+remote|remote\s+(?:assignment|opportunity|role|position)|flexible working within an office[- ]based role|flexible options for (?:the )?work week schedule|flexible work(?:ing)? patterns? (?:which|that|including|include)|flexible patterns which can typically include weekends)\b"
    r"|\b"+COUNT+r"\s+days?\s+(?:per|a|each)\s+week\b"
    r"|\b"+COUNT+r"\s+days?\s+(?:in (?:the )?office|office[- ]based|working from home)\b"
    r"|^(?:[•*–-]\s*)?"+COUNT+r"\s*(?:x|×|[- ]+)\s*(?:8|10|12|16|24)[- ](?:hours?|hrs?)(?:\s+(?:days?|shifts?))?\b"
    r"|^(?:[•*–-]\s*)?"+COUNT+r"\s*(?:x|×|[- ]+)\s*(?:8|10|12|16|24)s(?:\s+schedule)?\s*$"
    r"|\b(?:weekend coverage required|weekend on[- ]call shifts required|every other "+DAY+r"\b|permanent flexible schedule|flexible working within an office[- ]based (?:[A-Z][a-z]+\s+)?role)\b",re.I)
# Prefer a full explicit status line over inferring from an advert title supplied separately.
WORK_TITLE_LINE = re.compile(r"^(?:[•*–-]\s*)?(?:permanent|temporary|interim|full[- ]time|part[- ]time)\s+(?:(?:[A-Z][A-Za-z/&-]+|[/&])\s+){1,7}(?:position|role|opportunity|part[- ]time|full[- ]time)(?:\s+(?:based|in|near)\b|$)",re.I)
WORK_ABBREV = re.compile(r"^(?:[•*–-]\s*)?(?:\d+\s+)?(?:FT\s*(?:&|/|or)\s*PT|FT|PT)\s+(?:days|nights|evenings|weekends|positions?|roles?|schedule|hours)\b")
WORK_FUSED = re.compile(r"(?:Full[ -]?Time|Part[ -]?Time)(?:Permanent|Temporary|\d+ hour shifts)(?: Position)?",re.I)

WORK_EXPLICIT = re.compile(r"\b(?:\d+(?:\.\d+)?[- ]hour work week|(?:working|work) (?:approximately )?\d+(?:[-–]\d+)? hours (?:per|a|each) week)\b",re.I)
# Split at ordinary sentence boundaries and clear section headings, not commas, semicolons or credential alternatives.
SENTENCE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9])")
# Only split at known transitions; preserve the literal source substring.
GLUED = re.compile(r"(?<!^)(?=(?:Requirements|Qualifications|Required Qualifications|Preferred Qualifications|Assignment Details|Requested Coverage Dates|Schedule and Coverage Responsibilities|Why This Role|Compensation and Benefits|Job Details)(?=[A-Z][a-z]|:)|(?<=[a-z)])(?:Current (?:[A-Z]{2,}|[a-z]+ (?:license|certification))|Active [A-Z][a-z]+ (?:medical )?licen[cs]e|Fellowship[- ]trained|Board Certified|Board Eligible|Recent (?:inpatient|clinical)|[A-Z][a-z]+(?: [A-Z][a-z]+){0,2} Medical License|Telemedicine Consultation|Quick Training|Start ASAP|Available during office hours))")
BULLET = re.compile(r"(?<=[.!?])(?=[A-Z][a-z])|(?<=\w)(?=[•●▪])|\s+(?=[•●▪]\s*)")
FUSED_HEADING = re.compile(r"(?<!^)(?=(?:Position Highlights|Practice Environment|Responsibilities|Qualifications|Compensation & Benefits|Job Details|Position Details|Requirements)\s*:|(?<=program)Current |(?<=certification)Eligible |(?<=licensure)Strong |(?<=Variable )Scheduled Weekly Hours |(?<=Needed )Department )")
HEADING = re.compile(r"(?<!^)(?<!\w)(?=(?:Required Qualifications|Preferred Qualifications|Minimum Requirements|License & Certifications|Position Details|Schedule|Hours|Compensation & Benefits|About the Community|Practice Overview|Job Details|Requirements|Qualifications)\s*:|(?:Position Details|Required Qualifications|Preferred Qualifications|Practice Overview|About the Community|Compensation & Benefits)\s*[A-Z])")
# A supplier may glue headings and bullet points into one unpunctuated line.
STATUS_BOUNDARY = re.compile(r"(?<= required)\s+(?=[A-Z0-9])|(?<= preferred)\s+(?=[A-Z0-9])",re.I)
def _segments(text):
    text=" ".join(text.split())
    if not text: return []
    # Some supplier adverts are concatenated without newlines; split only clearly named sections.
    chunks=[part for group in HEADING.split(text) for piece in FUSED_HEADING.split(group) for segment in GLUED.split(piece) for part in BULLET.split(segment)] if len(text)>150 else [text]
    out=[]
    for chunk in chunks:
        if len(chunk)<=250: out.append(chunk.strip()); continue
        for part in SENTENCE.split(chunk):
            if len(part)>450 and re.match(r"^(?:Required Qualifications|Preferred Qualifications|Qualifications|Requirements)",part,re.I):
                out.extend(x.strip() for x in STATUS_BOUNDARY.split(part) if x.strip())
            elif part.strip(): out.append(part.strip())
    return out

SECTION = re.compile(r"^(?:requirements|qualifications(?: required)?|required qualifications|minimum requirements|required certifications (?:&|and) licensure|essential qualifications|what (?:you(?:'ll| will) need|we(?:'re| are) looking for)|essential(?: criteria)?|preferred(?: qualifications)?|desirable|ideal candidate|skills and experience)\s*:?$",re.I)

def criterion_status(line, field, context=None):
    negative = NOT_ESSENTIAL.search(line)
    # "not required" is not a positive requirement. Strip the entire matched
    # negative phrase before testing the positive words.
    required = REQUIRED.search(NOT_ESSENTIAL.sub("", line))
    preferred = PREFERRED.search(line)
    experience_count = len(re.findall(r"\bexperience\b", line, re.I))
    qualification_count = len(QUAL.findall(line))
    cross = qualification_count and (EXPERIENCE.search(line) or EXPERIENCE_UNTIMED.search(line))
    mixed = field == "qualification" and bool(preferred or negative) and (
        qualification_count > 1 or cross or WORK.search(line))
    mixed = mixed or field == "experience" and bool(preferred or negative) and (
        experience_count > 1 or cross)
    if CONDITIONAL.search(line) or mixed or (required and (preferred or negative)):
        return "conditional_or_conflict"
    if negative:
        return "not_essential"
    if preferred:
        return "preferred"
    if required:
        return "required"
    return context or "unspecified"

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
            context="preferred" if PREFERRED.search(line) else "required" if REQUIRED.search(line)  else "unspecified"
            continue
        if re.match(r"^(?:benefits|salary|rewards|compensation|responsibilities|duties|about (?:us|the company))\b",line,re.I):
            context=None;experience_section=False
        # preserve entire source line; refuse overlong paragraphs instead of attributing distant words.
        if len(line)>450: continue
        for field,found in [('qualification',QUAL.search(line) or re.search(r'\bno (?:formal |specific |professional )?qualifications? (?:are |is )?(?:required|needed|necessary)\b',line,re.I)),('experience',EXPERIENCE.search(line) or EXPERIENCE_AS.search(line) or EXPERIENCE_IN.search(line) or EXPERIENCE_PRACTICE.search(line) or EXPERIENCE_DOMAIN.search(line) or (EXPERIENCE_UNTIMED.search(line) and not EXPERIENCE_NOISE.search(line)) or (experience_section and re.search(r'^(?:Required|Preferred)\s*:\s*'+NUMBER+r'\s*(?:years?|months?)\b',line,re.I)))]:
            if not found: continue
            if field=='experience' and re.search(r'years? of (?:service|employment)|years?[\'’]? experience, we (?:are|have|provide)|years? (?:of )?experience (?:in the industry|of our)|founded|company has|program automatically offered|\b[A-Z][A-Za-z]+ has \d+ years? of experience|years? of experience (?:as a company)|salary (?:based|depending) on experience',line,re.I): continue
            if field=='qualification':
                if re.search(r'\bstudy support\b',line,re.I) and not (REQUIRED.search(line) or PREFERRED.search(line) or NOT_ESSENTIAL.search(line)): continue
                if re.search(r"\b(?:FNP|ACNP|BSN)\b",line,re.I) and not re.search(r"\b(?:education|degree|diploma|certif\w*|licen[cs]\w*|preferred|required|school of nursing|graduat\w*|DEA|BLS|ACLS|APRN)\b",line,re.I) and not re.search(r"\bBC/BE\b",line,re.I): continue
                if re.search(r"\b(?:licensed beds|reimbursement for|malpractice or licensure history|licensing concierge)\b",line,re.I): continue
                if re.fullmatch(r"(?:required certifications (?:&|and) licensure|licen[cs](?:e|ure)|certifications?|license & certifications|licensure/certification/registration|education, experience, and licensure requirements|licensure/certification/listing)\s*:?",line,re.I): continue
                # Reject non-academic degree, invoice certificates, or credentials of other staff.
                if re.search(r"\b(?:degree of (?:accuracy|precision|autonomy|independence|flexibility|attention|detail|confidence)|customer certifications?|(?:payment|invoice|supplier|contract|account) certifications?|certified values|(?:reconcile|reconciliation) [^.!?]{0,100}certifications?|licensed (?:nursing staff|practical nurses|personnel|clinical social workers)|unlicensed assistive personnel|updated CV[^.!?]{0,100}(?:license details|certification information))\b",line,re.I): continue
                if re.search(r"top of your license|certification support|support to obtain professional qualifications|maintaining licensing|scope of (?:practice|your license)|within your licensure scope|costs covered|recruitment incentives|paid (?:training|fellowship)|fellowship programs? offered|education benefits|tuition assistance|reimbursement for professional licenses|we provide.*(?:training|fellowship)|fellowship directors|licen[cs]e reimbursement|loan forgiveness|student loan|benefits for |company benefits|free training|paid CME|paid education",line,re.I): continue
            status = criterion_status(line, field, context)
            out[field].append({'status':status,'evidence':line})
        work_candidate=(WORK.search(line) and (re.match(r"^Position Details\s+",line,re.I) or WORK_HEADING.search(line) or WORK_ROLE.search(line) or WORK_PREFIX.search(line) or WORK_EXPLICIT.search(line) or WORK_DIRECT.search(line) or WORK_ADDITIONAL.search(line))) or WORK_HOURS.search(line) or WORK_ADDITIONAL.search(line) or WORK_ABBREV.search(line) or WORK_FUSED.search(line) or WORK_SCOPED.search(line) or WORK_CONTEXTUAL.search(line) or WORK_PATTERN.search(line) or WORK_DAY.search(line) or WORK_TIME.search(line) or WORK_EXTRA.search(line) or WORK_TITLE_LINE.search(line)
        work_noise=re.search(r"\b(?:full[- ]time and part[- ]time positions from day one|benefits for|full[- ]time employees|part[- ]time employees|employees on a permanent|employees on a fixed[- ]term|if applying for a remote or hybrid role|annual total cash compensation|compensation for this role assumes|salary (?:is )?based on full[- ]time|eligible to work in the UK full[- ]?time|right to work full[- ]?time|benefits for full[- ]time|medical benefits for full[- ]time|full[- ]time clinicians have the opportunity|summer hours in August|flexible scheduling for work/life balance|recruitment agency|employment agency|permanent recruitment|temporary workers|career opportunities|our vacancies|other jobs|part[- ]time assistant|full[- ]time assistant|generalized description|positions are temporary assignments|career site)\b",line,re.I)
        if work_candidate and not work_noise:
            out['work_arrangement'].append({'status':'conditional' if re.search(r'\b(?:possibility|potential(?:ly)? (?:to become|for|hybrid|remote)|possible|dependent|may|consider(?:ed|ing)?|scope for|open to|view to|if|TBC|to be confirmed|ideally|temporary[- ]to[- ]permanent|temp[- ]to[- ]perm|not available|not offered|no remote|not remote|subject to|after (?:your )?(?:probation|onboarding|training|induction))\b',line,re.I) or re.search(r'\bor\b',line) else 'stated','evidence':line})
        if FACILITY.search(line) or FACILITY_CUE.search(line):
            for m in list(FACILITY.finditer(line))+list(FACILITY_CUE.finditer(line)):
                if not re.search(r'federally qualified health center|community hospital|acute care hospital|care hospital|hospital review|private hospital|dermatology clinic|weight loss clinic|outpatient clinic|primary care clinic|family practice clinic|specialty clinic|medical clinic|hospital permanent|administration private|trauma center|medical center of excellence|health center of excellence|medical school|hospital system|work setting|facility type|hospital medicine|men.s clinic|women.s clinic|cardiology clinic|world.s best hospital|care center of excellence',m.group(),re.I) and not re.search(r'^(?:Facility Type|Work Setting):|Becker.s Hospital Review|\bHospital Medicine (?:Team|Advanced Providers|physician assistants|nurse practitioners)\b|world-famous .*?Medical Center \(\d+ miles? away\)',line,re.I):
                    out['facility_mention'].append({'status':'mention_only','evidence':line})
    return {k:list({tuple(i.items()):i for i in v}.values()) for k,v in out.items()}

if __name__=='__main__':
    import argparse,json
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('input',help='JSON list with id and description');args=p.parse_args()
    rows=json.load(open(args.input,encoding='utf-8'))
    print(json.dumps([{'id':r['id'],'evidence':evidence(r.get('description'))} for r in rows],ensure_ascii=False,indent=2))

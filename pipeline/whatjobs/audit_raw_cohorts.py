import argparse, collections, contextlib, datetime as dt, gzip, hashlib, html, json, os, re, sys, tempfile, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path
from zoneinfo import ZoneInfo
import pandas as pd
from scripts import assess_daily_family_coverage as cov
from scripts import jobg8_family_discovery as disc
from scripts import report_jobg8_potential_duplicates as dup
admin=cov.admin
C=admin.COL
def tag(x): return x.rsplit('}',1)[-1].lower()
def txt(x): return ''.join(x.itertext()).strip()
def period(s):
    s=s.strip().casefold()
    groups={'annual':{'annual','annually','annum','year','yearly','per year','per annum','pa','p.a.'},'hourly':{'hourly','hour','hr','per hour','per hr','ph','p/h','an hour'},'daily':{'daily','day','per day','pd','p/d'},'weekly':{'weekly','week','per week'},'monthly':{'monthly','month','per month'}}
    return next((k for k,v in groups.items() if s in v),'')
def amount(s):
    if not re.fullmatch(r'\d+(?:,\d{3})*(?:\.\d+)?',s.strip()): return None
    v=float(s.replace(',',''))
    return v if v>0 else None
# Diagnostic inference only; existing Ontap thresholds remain authoritative.
PAY_AMOUNT=r'(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?'
PAY_PERIOD=r'(?:(?:per|an?|each)\s+(?:annum|year|hour|hr|day|week|month)|annually|yearly|hourly|daily|weekly|monthly|p\.?\s*a\.?|p\s*/?\s*[hdwm])'
PAY=re.compile(r'(?:£\s*|GBP\s*)(?P<a>'+PAY_AMOUNT+r')\s*(?P<ak>[kK])?(?:\s*(?:-|–|—|to)\s*(?:£\s*|GBP\s*)?(?P<b>'+PAY_AMOUNT+r')\s*(?P<bk>[kK])?)?\s*(?P<p>'+PAY_PERIOD+r')\b',re.I)
def canonical_period(s):
    s=re.sub(r'\s+',' ',s.strip().casefold())
    s=re.sub(r'^(?:per|an?|each)\s+','',s)
    return {'p.a.':'annual','p.a':'annual','pa':'annual','ph':'hourly','p/h':'hourly','pd':'daily','p/d':'daily','pw':'weekly','p/w':'weekly','pm':'monthly','p/m':'monthly'}.get(s) or period(s)
def salary_basis(lo,hi,explicit,description):
    lv,hv=amount(lo),amount(hi)
    numbers={v for v in (lv,hv) if v is not None}
    if (lo and lv is None) or (hi and hv is None) or (lv and hv and lv>hv):
        return '', 'malformed'
    if not numbers: return '', 'no_structured_amount'
    plain=re.sub(r'<[^>]*>',' ',html.unescape(description))
    advert=[]
    for m in PAY.finditer(plain):
        vals={float(m.group('a').replace(',',''))*(1000 if m.group('ak') else 1)}
        if m.group('b'): vals.add(float(m.group('b').replace(',',''))*(1000 if m.group('bk') else 1))
        p=canonical_period(m.group('p'))
        if p: advert.append((p,vals))
    matches={p for p,vals in advert if numbers & vals}
    advert_periods={p for p,vals in advert}
    if len(explicit)>1 or len(matches)>1: return '', 'conflicting_periods'
    if explicit:
        p=next(iter(explicit))
        if matches and matches!={p}: return '', 'conflicting_periods'
        if advert_periods and advert_periods!={p}: return '', 'conflicting_advert_period'
        return p,'structured_confirmed'
    if len(matches)==1:
        p=next(iter(matches))
        if advert_periods!={p}: return '', 'conflicting_advert_period'
        return p,'description_confirmed'
    # Do not presume if the description has a different explicit rate.
    if advert_periods: return '', 'description_amount_mismatch'
    # Broad bands, both endpoints must agree; atypical rates are withheld.
    if all(v>=10000 for v in numbers): return 'annual','inferred_annual'
    if all(8<=v<100 for v in numbers): return 'hourly','inferred_hourly'
    return '', 'ambiguous_amount'
assert salary_basis('25000','30000',set(),'')==('annual','inferred_annual')
assert salary_basis('12','15',set(),'')==('hourly','inferred_hourly')
assert salary_basis('250','250',set(),'£250 per day')==('daily','description_confirmed')
assert salary_basis('250','250',set(),'£250 per week')==('weekly','description_confirmed')
assert salary_basis('250','250',set(),'')==('','ambiguous_amount')
assert salary_basis('25000','30000',set(),'£25,000 per year and £15 per hour')[0]==''
assert salary_basis('12','25000',set(),'')[0]==''
assert salary_basis('25000','30000',set(),'£40,000 per annum')[0]==''
assert salary_basis('','',set(),'')[1]=='no_structured_amount'
print('SALARY_BASIS_SYNTHETIC_CHECKS 9 passed',flush=True)
def dateval(s):
    try:
        if re.fullmatch(r'\d{10}|\d{13}',s):
            return dt.datetime.fromtimestamp(int(s)/(1000 if len(s)==13 else 1),dt.timezone.utc)
        v=dt.datetime.fromisoformat(s.replace('Z','+00:00'))
        return v.replace(tzinfo=dt.timezone.utc) if v.tzinfo is None else v.astimezone(dt.timezone.utc)
    except (ValueError,OverflowError,OSError): return None
def is_fresh(posted, now):
    return posted is not None and posted <= now and 0 <= (now.date()-posted.date()).days <= 5
check_now=dt.datetime(2026,12,16,8,30,tzinfo=dt.timezone.utc)
assert is_fresh(dt.datetime(2026,12,11,23,59,tzinfo=dt.timezone.utc),check_now)
assert not is_fresh(dt.datetime(2026,12,10,23,59,tzinfo=dt.timezone.utc),check_now)
assert not is_fresh(dt.datetime(2026,12,16,9,0,tzinfo=dt.timezone.utc),check_now)
def main():
    parser=argparse.ArgumentParser()
    args=parser.parse_args()
    url=os.environ.get('WHATJOBS_FEED_URL','').strip()
    if not url.startswith('https://feeds.whatjobs.com/'): raise RuntimeError('feed configuration')
    regions,rollups=cov._load_region_config()
    cov._prepare_family_module(admin,regions)
    geo=Path('geo/geo_lookup.xlsx')
    lookup=admin.build_lookup(admin.read_xlsx_sheet(geo))
    fallback=admin.build_location_fallback_lookup(admin.read_xlsx_sheet(geo,sheet_name='LocationFallback'))
    area_lookup,fallback_lookup=disc.load_geo_lookups(geo)
    rows=[]; seen=set(); repeated=set(); holds=set(); fresh=set(); stats=collections.Counter(); basis_by_id={}; raw_pay_by_id={}
    now=dt.datetime.now(ZoneInfo('Europe/London'))
    print('FULL_AUDIT_DOWNLOAD_START',flush=True)
    with tempfile.TemporaryFile() as raw:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Ontap-Feed-Probe/1.0','Accept-Encoding':'identity'}),timeout=60) as resp:
            size=0
            while chunk:=resp.read(1024*1024):
                size+=len(chunk)
                if size>500*1024*1024: raise RuntimeError('feed size limit')
                raw.write(chunk)
        raw.seek(0)
        with gzip.GzipFile(fileobj=raw) as stream:
            stack=[]
            for event,node in ET.iterparse(stream,events=('start','end')):
                if event=='start': stack.append(node); continue
                direct={tag(c.tag):c for c in node}
                if tag(node.tag) in {'job','vacancy','listing','posting','advert','position','item'} and 'title' in direct and 'id' in direct:
                    stats['raw_rows']+=1
                    def g(k): return txt(direct[k]) if k in direct else ''
                    def leaves(k,scope=node): return [txt(e) for e in scope.iter() if tag(e.tag)==k and txt(e)]
                    ident=g('id')
                    if not ident or ident in seen:
                        stats['missing_or_repeated_id']+=1
                        if ident: repeated.add('whatjobs:'+ident)
                    else:
                        seen.add(ident); jid='whatjobs:'+ident
                        locs=direct.get('locations')
                        cities=set(leaves('city',locs)) if locs is not None else set()
                        city=next(iter(cities)) if len(cities)==1 else ''
                        if len(cities)>1: stats['multiple_distinct_cities']+=1
                        if not city: stats['no_single_city']+=1
                        area=city if admin.norm_key(city) in lookup else ''
                        if city and (area or admin.norm_key(city) in fallback): stats['admin_geo_resolved']+=1
                        description=g('description')
                        lo=next(iter(leaves('salaryfrom')),''); hi=next(iter(leaves('salaryto')),'')
                        lo_v,hi_v=amount(lo),amount(hi)
                        explicit={canonical_period(v) for v in leaves('salaryperiod')+leaves('salarytype')}-{''}
                        pay_period,basis=salary_basis(lo,hi,explicit,description)
                        basis_by_id[jid]=basis
                        if not pay_period and (lo or hi): raw_pay_by_id[jid]=(lo,hi,sorted(explicit),basis)
                        stats['salary_basis_'+basis]+=1
                        if not pay_period and (lo or hi): holds.add(jid)
                        posted=dateval(g('timeposted'))
                        if is_fresh(posted,now): fresh.add(jid)
                        company=direct.get('company')
                        employer=next(iter(leaves('name',company)),'') if company is not None else ''
                        if not employer and company is not None and not len(company): employer=txt(company)
                        rows.append({C['job_id']:jid,C['title']:g('title'),C['advertiser_name']:employer,C['advertiser_type']:'',C['employment_type']:g('jobtype'),C['area']:area,C['location']:city,C['apply_url']:g('urldeeplink'),C['description']:description,C['salary_min']:str(lo_v) if lo_v and pay_period else '',C['salary_max']:str(hi_v) if hi_v and pay_period else '',C['salary_period']:pay_period,C['salary_additional']:'','/Job/PostedDate':posted.isoformat() if posted else ''})
                    if len(stack)>1: stack[-2].remove(node)
                    node.clear()
                stack.pop()
    if not rows: raise RuntimeError('no records')
    stats['unique_rows']=len(rows); stats['unresolved_structured_salary']=len(holds); stats['fresh_0_to_5_days']=len(fresh)
    print('ADAPTER',dict(stats),flush=True)
    from quality_gate import title_hold
    from urllib.parse import urlsplit
    advertiser_key=lambda e: re.sub(r'[^\w]+','',e.casefold()) or e.casefold()
    def panel_hold(title,description,company):
        title=html.unescape(title).casefold()
        desc=html.unescape(description).casefold()
        key=advertiser_key(company)
        if key in {'afginc','apexfocusgroup','apexfocusgroupinc'}:
            return 'research_participation_advertiser'
        if re.search(r'\b(?:panell?ist|survey taker|paid survey participant|focus group participant|market research participant)\b',title):
            return 'paid_research_participation'
        if re.search(r'\b(?:market research panel|focus group|paid survey|consumer insights panel)\b',title) and (re.search(r'\b(?:welcome|ideal for|work at home|work from home|participan\w*|paid panel)\b', title) or (re.search(r'\b(?:participat\w*|take part|share your opinions)\b',desc) and re.search(r'\b(?:studies|research sessions|product testing|focus groups|compensation)\b',desc))):
            return 'paid_research_participation'
        return ''
    assert panel_hold('Hiring: Market Research Panel - Part Time Administrator Assistant Welcome','Participants can take part in studies','AFG Inc')
    assert panel_hold('Online Consumer Insights Panelist','Research participants','Different source')
    assert not panel_hold('Market Research Analyst','Analyse focus groups and customer surveys','Example Ltd')
    assert not panel_hold('Marketing Assistant','Support research and paid campaigns','Placements24')

    family_keys={'admin_service','service_admin','finance_accounts','legal_assistant_paralegal','marketing'}
    registered=cov._load_statuses()
    active_regions={r for (r,c),status in registered.items() if c in family_keys and status=='LIVE'}
    broad=re.compile(r'\b(?:administrat\w*|office|business support|receptionist|executive assistant|personal assistant|secretar\w*|finance|accounts?|accounting|credit control|bookkeep\w*|payroll|paralegal|legal|conveyanc\w*|marketing|communications|social media|content|ecommerce|seo|ppc|hr assistant|human resources)\b',re.I)
    cohorts=collections.defaultdict(collections.Counter)
    advertisers=collections.Counter()
    other_titles=collections.Counter()
    other_office_titles=collections.Counter()
    other_office_reasons=collections.Counter()
    other_office_names=collections.Counter()
    salary_diagnostic=collections.defaultdict(collections.Counter)
    salary_examples=collections.defaultdict(list)
    def zero_or_blank(s): return not s.strip() or bool(re.fullmatch(r'0+(?:\.0+)?',s.strip().replace(',','')))
    for row in rows:
        jid=row[C['job_id']]
        name=row[C['advertiser_name']]
        title=row[C['title']]
        key=advertiser_key(name)
        group='Placements24' if key=='placements24' else 'AFG' if key in {'afginc','apexfocusgroup','apexfocusgroupinc'} else 'Other'
        count=cohorts[group]
        advertisers[name or '(missing name)']+=1
        count['raw_distinct']+=1
        office=bool(broad.search(title))
        if office: count['broad_office_title']+=1
        if group=='Other':
            other_titles[title.casefold().strip()]+=1
            if office:
                other_office_titles[title.casefold().strip()]+=1
                other_office_names[name or '(missing name)']+=1
        def reject(reason):
            count[reason]+=1
            if office:
                count['office_'+reason]+=1
                if group=='Other': other_office_reasons[reason]+=1
        if jid not in fresh: reject('not_fresh'); continue
        if jid in holds:
            lo,hi,explicit,basis=raw_pay_by_id[jid]
            kind='both_zero_or_blank' if zero_or_blank(lo) and zero_or_blank(hi) else 'one_zero_with_positive' if ((zero_or_blank(lo) and amount(hi)) or (zero_or_blank(hi) and amount(lo))) else 'other'
            label=group+(' office' if office else ' nonoffice')
            salary_diagnostic[label][basis+' / '+kind]+=1
            if len(salary_examples[label])<24: salary_examples[label].append(dict(title=title,company=name,lower=lo,upper=hi,explicit=explicit,basis=basis,kind=kind))
            reject('unresolved_salary'); continue
        if jid in repeated: reject('repeated_provider_id'); continue
        if not name or not row[C['location']] or not row[C['description']]: reject('missing_required_data'); continue
        reason=panel_hold(title,row[C['description']],name) or title_hold(title,row[C['description']])
        if reason: reject(reason); continue
        try:
            urlparts=urlsplit(row[C['apply_url']])
            if urlparts.scheme not in ('https','http') or not urlparts.hostname or urlparts.username or urlparts.password: reject('invalid_url'); continue
        except ValueError: reject('invalid_url'); continue
        region=disc.ontap_region(row[C['area']],row[C['location']],area_lookup,fallback_lookup)
        region=rollups.get(region,region)
        if region not in active_regions: reject('outside_registered_live_region'); continue
        count['preselector_input']+=1
        if office: count['office_preselector_input']+=1
    assert sum(c['raw_distinct'] for c in cohorts.values())==len(rows)
    for name,c in cohorts.items():
        assert sum(v for k,v in c.items() if not k.startswith('office_') and k not in ('raw_distinct','broad_office_title'))==c['raw_distinct'], name
    result=dict(raw_rows=stats['raw_rows'],distinct=len(rows),cohorts={name:dict(c) for name,c in cohorts.items()},top_raw_advertisers=advertisers.most_common(20),advertisers=len(advertisers),top_other_titles=other_titles.most_common(25),top_other_office_titles=other_office_titles.most_common(25),top_other_office_advertisers=other_office_names.most_common(20),other_office_rejections=dict(other_office_reasons),salary_diagnostic={group:dict(count) for group,count in salary_diagnostic.items()},salary_examples=dict(salary_examples),scope_note='Registered LIVE region pre-screen only; broad office title is diagnostic, not qualification; no production changes')
    print('RAW_COHORT_DIAGNOSTIC '+json.dumps(result,ensure_ascii=False,sort_keys=True),flush=True)
try: main()
except Exception as exc:
    import traceback
    frame=traceback.extract_tb(exc.__traceback__)[-1]
    sys.exit('Raw cohort audit failed: '+type(exc).__name__+' at '+Path(frame.filename).name+':'+str(frame.lineno))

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
def normalize_salary_field(raw):
    # Canonicalize only unambiguous GBP formatting and explicit missing-value sentinels.
    # Do not convert foreign currencies, OTE, ranges, or unknown pay text.
    v=raw.strip()
    if re.fullmatch(r'(?:£|GBP)\s*\d+(?:,\d{3})*(?:\.\d+)?',v,re.I):
        v=re.sub(r'^(?:£|GBP)\s*','',v,flags=re.I)
    if v.casefold() in {'n/a','na','not applicable'} or re.fullmatch(r'0+(?:\.0+)?',v):
        return ''
    return v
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
    lo,hi=normalize_salary_field(lo),normalize_salary_field(hi)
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
assert salary_basis('£27,999','£27,999',set(),'')==('annual','inferred_annual')
assert salary_basis('GBP 12.50','£15.00',set(),'')==('hourly','inferred_hourly')
assert salary_basis('N/A','N/A',set(),'')[1]=='no_structured_amount'
assert salary_basis('0.00','0',set(),'')[1]=='no_structured_amount'
assert salary_basis('0','£27,999',set(),'')==('annual','inferred_annual')
assert salary_basis('USD 25000','USD 30000',set(),'')[1]=='malformed'
assert salary_basis('Up to £60,000 OTE','',set(),'')[1]=='malformed'
assert salary_basis('£250','£250',set(),'')[1]=='ambiguous_amount'
assert salary_basis('£25,000','£30,000',set(),'£40,000 per annum')[1]=='description_amount_mismatch'
assert salary_basis('£30,000','£25,000',set(),'')[1]=='malformed'
print('SALARY_BASIS_SYNTHETIC_CHECKS 19 passed',flush=True)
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
    parser.add_argument('--primary',required=True,type=Path)
    parser.add_argument('--website-root',required=True,type=Path)
    parser.add_argument('--output-dir',required=True,type=Path)
    parser.add_argument('--rules-revision',required=True)
    args=parser.parse_args()
    url=os.environ.get('WHATJOBS_FEED_URL','').strip()
    if not url.startswith('https://feeds.whatjobs.com/'): raise RuntimeError('feed configuration')
    regions,rollups=cov._load_region_config()
    cov._prepare_family_module(admin,regions)
    geo=Path('geo/geo_lookup.xlsx')
    lookup=admin.build_lookup(admin.read_xlsx_sheet(geo))
    fallback=admin.build_location_fallback_lookup(admin.read_xlsx_sheet(geo,sheet_name='LocationFallback'))
    area_lookup,fallback_lookup=disc.load_geo_lookups(geo)
    rows=[]; seen=set(); repeated=set(); holds=set(); fresh=set(); stats=collections.Counter(); basis_by_id={}; raw_pay_by_id={}; repeated_raw_rows=[]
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
                        repeated_raw_rows.append(dict(identity=hashlib.sha256(ident.encode()).hexdigest() if ident else '', title=g('title'), reason='repeated_provider_id' if ident else 'missing_provider_id'))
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
                        raw_lo,raw_hi=lo,hi
                        raw_pay_by_id[jid]=(raw_lo,raw_hi)
                        lo,hi=normalize_salary_field(lo),normalize_salary_field(hi)
                        if (lo,hi)!=(raw_lo,raw_hi): stats['salary_fields_normalized']+=1
                        lo_v,hi_v=amount(lo),amount(hi)
                        explicit={canonical_period(v) for v in leaves('salaryperiod')+leaves('salarytype')}-{''}
                        pay_period,basis=salary_basis(lo,hi,explicit,description)
                        basis_by_id[jid]=basis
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
    from scripts.slice_catalog import category_meta, dynamic_data_path, region_slug, route_slug
    from scripts.live_job_source_counter import _iter_job_rows, canonical_source
    from compose_inventory_audit import compose_preview, stable_id
    from urllib.parse import urlsplit
    primary=json.loads(args.primary.read_text())
    assert primary['feedDate']==now.date().isoformat()
    baseline=[]
    for record in primary['records']:
        raw=record['raw_payload']
        desc=admin.clean_description(raw.get('/Job/Description') or '')
        baseline.append(dict(job_id=record['public_id'],source='JobG8',title=raw['/Job/Position'],
            company=raw['/Job/AdvertiserName'],location=raw['/Job/Location'],description=desc,
            full_description=raw['/Job/Description'],apply_url=raw['/Job/ApplicationURL']))
    assert baseline and len({r['job_id'] for r in baseline})==len(baseline)
    assert all(r['title'] and r['company'] and r['location'] and r['description'] and r['apply_url'] for r in baseline)
    jobg8_baseline=baseline[:]
    root=args.website_root.resolve()
    t=args.output_dir
    t.mkdir(parents=True,exist_ok=True)
    website=json.loads((root/'generated/published-jobs.json').read_text())
    assert website
    retained_ids={r['job_id'] for r in website if r.get('source')=='WhatJobs'}
    website=[r for r in website if r.get('source')!='WhatJobs']
    canonical_ids={r['job_id'] for r in website}
    aliases=json.loads((root/'generated/published-job-canonical-ids.json').read_text())
    baseline_aliases={k for k,v in aliases.items() if v in canonical_ids} | {r['job_id'] for r in baseline}
    # Both the exact current Neon master and the current canonical website are incumbent.
    # The latter additionally protects existing external suppliers and canonical aliases.
    baseline=jobg8_baseline+website
    registered=cov._load_statuses()
    family_keys=('admin_service','finance_accounts','legal_assistant_paralegal','marketing')
    if not any(c=='admin_service' for r,c in registered):
        family_keys=('service_admin',*family_keys[1:])
    admin_key=family_keys[0]
    files={}; scopes=set()
    for entry in primary['scopes']:
        cat,region=entry['scope'].split(':',1)
        if not entry['jobg8_ids'] or cat not in family_keys or registered.get((region,cat))!='LIVE': continue
        label=category_meta(cat)['category_label']
        slug=region_slug(region); cat_slug=route_slug(cat)
        static=root/'app'/slug/(cat_slug+'.json')
        dynamic=root/dynamic_data_path(region,cat)
        path=static if (root/'app'/slug/cat_slug/'page.tsx').is_file() and static.is_file() else dynamic
        if not path.is_file(): continue
        existing=json.loads(path.read_text())
        if not isinstance(existing,list) or not existing: continue
        files[(region,cat)]=(path,label)
        scopes.add((region,label))
    assert files and all(any(c==f for r,c in files) for f in family_keys)
    # Bounded deterministic sample, independently stratified by broad title band.
    patterns={
        admin_key:r'\b(?:administrator|administrative assistant|office assistant|business support|receptionist|executive assistant|personal assistant)\b',
        'finance_accounts':r'\b(?:accounts assistant|finance assistant|credit controller|bookkeeper|payroll|accounts administrator)\b',
        'legal_assistant_paralegal':r'\b(?:paralegal|legal assistant|legal secretary|conveyancing assistant)\b',
        'marketing':r'\b(?:marketing|communications|social media|content|ecommerce|seo|ppc)\b',
    }
    from quality_gate import title_hold, eligibility_hold
    from scripts.customer_sales_production_refine import load_location_lookup
    quality_geo=load_location_lookup(geo)
    # Explicit alias for the verified Northwest Wales location mismatch.
    quality_geo.extend([('anglesey','North Wales - West')])
    quality_holds=collections.Counter()
    screened=collections.Counter()
    sampled={}
    prescreen={}; region_by_id={}; family_outcomes=collections.defaultdict(dict)
    active_regions={r for r,c in files}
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
    for row in rows:
        jid=row[C['job_id']]
        if jid not in fresh:
            screened['not_fresh']+=1; prescreen[jid]='not_fresh'; continue
        if jid in holds:
            screened['unresolved_salary']+=1; prescreen[jid]='unresolved_salary'; continue
        if jid in repeated:
            screened['repeated_provider_id']+=1; prescreen[jid]='repeated_provider_id'; continue
        if not row[C['advertiser_name']] or not row[C['location']] or not row[C['description']]:
            screened['missing_required_data']+=1; prescreen[jid]='missing_required_data'; continue
        reason=panel_hold(row[C['title']],row[C['description']],row[C['advertiser_name']]) or title_hold(row[C['title']],row[C['description']])
        if reason:
            quality_holds[reason]+=1
            prescreen[jid]=reason
            continue
        try:
            url=urlsplit(row[C['apply_url']])
            if url.scheme not in ('https','http') or not url.hostname or url.username or url.password:
                prescreen[jid]='invalid_apply_url'; continue
        except ValueError:
            prescreen[jid]='invalid_apply_url'; continue
        region=disc.ontap_region(row[C['area']],row[C['location']],area_lookup,fallback_lookup)
        region=rollups.get(region,region)
        region_by_id[jid]=region
        if region not in active_regions:
            screened['outside_active_region']+=1; prescreen[jid]='outside_active_region'; continue
        sampled[jid]=row
        prescreen[jid]='evaluated'
    assert sampled
    print('FULL_ELIGIBILITY_INPUT',len(sampled),'all fresh valid active-region candidates; no sampling or title-band cap',flush=True)
    df=pd.DataFrame(list(sampled.values())); admin.validate_job_columns(df)
    print('FULL_ADMIN_SELECTION_START',flush=True)
    admin.CURRENT_FEED_DATE=now.date().isoformat()
    with open(os.devnull,'w') as sink,contextlib.redirect_stdout(sink),contextlib.redirect_stderr(sink):
        title_register=admin.load_title_register()
        if not title_register: raise RuntimeError('title register missing')
        outputs,reports=admin.process(df,lookup,fallback,{},set(),title_register)
        selected,_=admin.anchor_sort_and_select(outputs,reports,manual_rerun_mode=False,previously_selected_ids=set())
    print('FULL_ADMIN_SELECTION_COMPLETE',sum(map(len,selected.values())),flush=True)
    salary_holds={r['job_id'] for r in reports if r.get('salary_review_status')=='review' and (r.get('selector_outcome')=='DAILY_REVIEW' or r.get('selection_status')=='POSSIBLE_SELECTION')}
    errors={r['job_id'] for r in reports if r.get('decision')=='REVIEW_ERROR'}
    candidates=[]
    admin_report={r['job_id']:r for r in reports if r.get('job_id')}
    def append(row,region,cat):
        jid=row[C['job_id']]
        if (region,cat) not in files:
            family_outcomes[jid][cat]='inactive_scope'; return
        if jid in errors or jid in salary_holds or jid in holds:
            family_outcomes[jid][cat]='selector_error' if jid in errors else 'salary_review_hold'; return
        desc=admin.clean_description(row[C['description']])
        if not desc:
            family_outcomes[jid][cat]='empty_clean_description'; return
        salary_text,_=admin.build_salary_details(pd.Series(row))
        reason=eligibility_hold(row,region,cat,desc,salary_text,quality_geo)
        if reason:
            quality_holds[reason]+=1
            family_outcomes[jid][cat]='quality:'+reason
            return
        family_outcomes[jid][cat]='qualified_before_dedupe'
        posted=dateval(row['/Job/PostedDate'])
        candidates.append(dict(provider_id=jid.split(':',1)[1],source='WhatJobs',
            title=row[C['title']],company=row[C['advertiser_name']],advertiser_name=row[C['advertiser_name']],
            location=row[C['location']],region=region,category=files[(region,cat)][1],
            description=desc,apply_url=row[C['apply_url']],posted_date=posted.date().isoformat(),posted_date_basis='source',
            salary_min=row[C['salary_min']],salary_max=row[C['salary_max']],salary_period=row[C['salary_period']],
            salary_text=salary_text,employment_type=row[C['employment_type']],country='UK',
            selection_approved=True,salary_hold=False))
    for region,jobs in selected.items():
        for item in jobs:
            if item['job_id'] in sampled: append(sampled[item['job_id']],region,admin_key)
    for module in (cov.finance,cov.legal,cov.marketing):
        cat=module.CATEGORY; cfg=module._load_config()
        print('FULL_FAMILY_SELECTION_START',cat,flush=True)
        ll=module.load_location_lookup(geo) if module in (cov.finance,cov.marketing) else []
        classify=module._include if module is cov.legal else module.classify
        for row in sampled.values():
            title=module.norm(row[C['title']]); desc=module.norm(row[C['description']])
            region=module.ontap_region(row[C['area']],row[C['location']],area_lookup,fallback_lookup)
            region=rollups.get(region,region)
            jid=row[C['job_id']]
            if (region,cat) not in files:
                family_outcomes[jid][cat]='inactive_scope'; continue
            ok,why=classify(title,desc,row[C['salary_period']],row[C['salary_min']],row[C['salary_max']],cfg)
            if not ok:
                family_outcomes[jid][cat]='classifier:'+str(why)[:160]; continue
            if ll and (module.location_conflict(title,desc,region,ll) or module._based_in_conflict(desc,region,ll)):
                family_outcomes[jid][cat]='location_conflict'; continue
            append(row,region,cat)
        print('FULL_FAMILY_SELECTION_COMPLETE',cat,flush=True)
    print('REAL_SELECTED_SAMPLE',len({r['provider_id'] for r in candidates}),'placements',len(candidates),'selector errors',len(errors),flush=True)
    print('FINAL_QUALITY_HOLDS',dict(quality_holds),flush=True)
    alias_held_ids={stable_id(r['provider_id']) for r in candidates if stable_id(r['provider_id']) in baseline_aliases}
    candidates=[r for r in candidates if stable_id(r['provider_id']) not in baseline_aliases]
    by_candidate=collections.defaultdict(set)
    names={}
    for row in candidates:
        pid=stable_id(row['provider_id'])
        by_candidate[pid].add(row['category'])
        names[pid]=row['company']
    audit=[]
    print('FULL_DEDUP_START',len(by_candidate),flush=True)
    combined,receipt=compose_preview(baseline,candidates,active_scopes=scopes,as_of=now.date(),limit=len(by_candidate),source_healthy=True,audit=audit,retained_ids=retained_ids)
    assert combined[:len(baseline)]==baseline, 'incumbent changed'
    assert not receipt.get('source_isolated') and not receipt.get('over_trial_cap'), 'audit not fully evaluated'
    unique={}
    fams=collections.defaultdict(set)
    for row in combined[len(baseline):]:
        jid=row['job_id']
        unique[jid]=row
        fams[jid].add(row['category'])
    assert len(unique)==receipt['accepted_unique'] and set(unique)<=set(by_candidate)
    assert not any(x['candidateId'] in unique for x in audit), 'held duplicates included'
    assert not any(panel_hold(r['title'],r['description'],r['company']) for r in unique.values())
    counts=collections.defaultdict(lambda: {'qualified_before_dedupe':0,'qualified_unique':0,'family_counts':collections.Counter(),'name_variants':set()})
    for jid,name in names.items():
        e=counts[advertiser_key(name)];e['qualified_before_dedupe']+=1;e['name_variants'].add(name)
    for jid,row in unique.items():
        e=counts[advertiser_key(row['company'])];e['qualified_unique']+=1;e['family_counts'].update(fams[jid])
    families=collections.Counter(f for fs in fams.values() for f in fs)
    advertisers=[]
    for key,e in counts.items():
        advertisers.append(dict(advertiser_key=key, name_variants=sorted(e['name_variants']),qualified_before_dedupe=e['qualified_before_dedupe'],qualified_unique=e['qualified_unique'],family_counts=dict(e['family_counts'])))
    advertisers.sort(key=lambda x:(-x['qualified_unique'],x['advertiser_key']))
    assert sum(a['qualified_unique'] for a in advertisers)==len(unique)
    assert sum(a['qualified_before_dedupe'] for a in advertisers)==len(by_candidate)
    assert dict(collections.Counter(f for a in advertisers for f,n in a['family_counts'].items() for _ in range(n)))==dict(families)
    dedupe_sources=collections.Counter((x['matchedSource'],x['reason']) for x in audit)
    summary=dict(date=now.date().isoformat(),rules_revision=args.rules_revision,raw_feed_count=stats['raw_rows'],distinct_feed_count=len(rows),fresh_count=len(fresh),evaluated_count=len(sampled),qualified_before_dedupe=len(by_candidate),qualified_unique=len(unique),family_counts=dict(families),dedupe=dict(receipt),dedupe_by_source_reason=[dict(source=s,reason=r,count=n) for (s,r),n in sorted(dedupe_sources.items())],screened=dict(screened),quality_holds=dict(quality_holds),selector_errors=len(errors),jobg8_master_count=len(jobg8_baseline),active_scopes=len(scopes),advertiser_count=len(advertisers),placements24=next((a for a in advertisers if a['advertiser_key']=='placements24'),None),audit_only=True)
    # Full distinct-feed decision ledger: one stable row per provider identity.
    # No source descriptions, application links or commercial rates leave the runner.
    import csv
    broad=re.compile(r'\b(?:administrat\w*|office|business support|receptionist|executive assistant|personal assistant|secretar\w*|finance|accounts?|accounting|credit control|bookkeep\w*|payroll|paralegal|legal|conveyanc\w*|marketing|communications|social media|content|ecommerce|seo|ppc|hr assistant|human resources)\b',re.I)
    held_by_id={x['candidateId']:x for x in audit}
    assert len(held_by_id)==len(audit)
    detail_rows=[]
    for row in rows:
        jid=row[C['job_id']]
        pid=stable_id(jid.split(':',1)[1])
        gate=prescreen[jid]
        company=row[C['advertiser_name']]
        key=advertiser_key(company)
        outcomes=family_outcomes.get(jid,{})
        admin_r=admin_report.get(jid,{})
        region=region_by_id.get(jid)
        if region is None and row[C['location']]:
            region=disc.ontap_region(row[C['area']],row[C['location']],area_lookup,fallback_lookup)
            region=rollups.get(region,region)
        if gate!='evaluated':
            final=gate
        elif pid in unique:
            final='accepted_unique'
        elif pid in held_by_id:
            final='dedupe:'+held_by_id[pid]['matchedSource']+':'+held_by_id[pid]['reason']
        elif pid in alias_held_ids:
            final='incumbent_canonical_alias'
        elif pid in by_candidate:
            final='other_compose_hold'
        else:
            final='not_qualified_in_any_active_family'
        if gate=='evaluated' and admin_key not in outcomes:
            if (region,admin_key) not in files:
                adm='inactive_scope'
            elif admin_r:
                adm='not_selected:'+str(admin_r.get('decision',''))[:100]+'|'+str(admin_r.get('selector_outcome',''))[:100]+'|'+str(admin_r.get('selection_status',''))[:100]
            else:
                adm='not_selected_no_report'
        else:
            adm=outcomes.get(admin_key,'not_evaluated')
        raw_lo,raw_hi=raw_pay_by_id[jid]
        h=held_by_id.get(pid,{})
        detail_rows.append(dict(stable_id=pid,advertiser=company,advertiser_key=key,title=row[C['title']],location=row[C['location']],
            region=region or '',posted_date=row['/Job/PostedDate'][:10],employment_type=row[C['employment_type']],
            salary_from_raw=raw_lo,salary_to_raw=raw_hi,salary_min=row[C['salary_min']],salary_max=row[C['salary_max']],
            salary_period=row[C['salary_period']],salary_basis=basis_by_id[jid],
            broad_office_title=bool(broad.search(row[C['title']])),fresh=jid in fresh,active_region=region in active_regions,
            prescreen_gate=gate,admin_outcome=adm,finance_outcome=outcomes.get('finance_accounts','not_evaluated'),
            legal_outcome=outcomes.get('legal_assistant_paralegal','not_evaluated'),marketing_outcome=outcomes.get('marketing','not_evaluated'),
            qualified_families='; '.join(sorted(by_candidate.get(pid,set()))),accepted_families='; '.join(sorted(fams.get(pid,set()))),
            final_outcome=final,matched_source=h.get('matchedSource',''),matched_id=h.get('matchedId',''),
            match_reason=h.get('reason',''),similarity_score=h.get('similarityScore','')))
    assert len(detail_rows)==len(rows) and len({x['stable_id'] for x in detail_rows})==len(rows)
    assert sum(x['prescreen_gate']=='evaluated' for x in detail_rows)==len(sampled)
    assert sum(x['final_outcome']=='accepted_unique' for x in detail_rows)==len(unique)
    assert sum(x['final_outcome'].startswith('dedupe:') for x in detail_rows)==len(audit)
    assert sum(bool(x['qualified_families']) for x in detail_rows)==len(by_candidate)
    assert len(detail_rows)+len(repeated_raw_rows)==stats['raw_rows']
    detail_rows.sort(key=lambda x:(x['advertiser_key'],x['title'].casefold(),x['location'].casefold(),x['stable_id']))
    accepted_other=[x for x in detail_rows if x['final_outcome']=='accepted_unique' and x['advertiser_key']!='placements24']
    def csv_export(name,records,fields):
        path=t/name
        with path.open('w',encoding='utf-8-sig',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=fields)
            writer.writeheader()
            writer.writerows(records)
        return dict(file=name,rows=len(records),bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    exports=[csv_export('all-distinct-feed-decisions.csv',detail_rows,list(detail_rows[0])),
        csv_export('qualifying-other-advertisers.csv',accepted_other,list(detail_rows[0])),
        csv_export('repeated-or-missing-provider-id-rows.csv',repeated_raw_rows,['identity','title','reason'])]
    print('FULL_FEED_DETAIL_MANIFEST '+json.dumps(dict(exports=exports,raw_count=stats['raw_rows'],distinct_count=len(detail_rows),
        accepted_other=len(accepted_other),cohort_stage_counts=[dict(cohort=c,stage=k,count=n) for (c,k),n in sorted(collections.Counter(('Placements24' if x['advertiser_key']=='placements24' else 'Other',x['final_outcome']) for x in detail_rows).items())])),flush=True)

    # Internal-duplicate detail export for the isolated operator audit only.
    # Do not include descriptions, application URLs, rates, or provider credentials.
    import base64
    candidate_rows={}
    for row in candidates:
        candidate_rows.setdefault(stable_id(row['provider_id']),row)
    matched_rows={row['job_id']:row for row in combined}
    duplicate_rows=[]
    for held in audit:
        if held['matchedSource']!='WhatJobs': continue
        candidate=candidate_rows[held['candidateId']]
        matched=matched_rows[held['matchedId']]
        duplicate_rows.append(dict(candidate_id=held['candidateId'],candidate_title=candidate['title'],
            candidate_advertiser=candidate['company'],candidate_location=candidate['location'],
            candidate_region=candidate['region'],candidate_salary=candidate['salary_text'],
            candidate_posted_date=candidate['posted_date'],candidate_families=sorted(by_candidate[held['candidateId']]),
            matched_id=held['matchedId'],matched_title=matched['title'],matched_advertiser=matched['company'],
            matched_location=matched['location'],matched_salary=matched.get('salary_text',''),
            matched_posted_date=matched.get('posted_date',''),matched_families=sorted(fams[held['matchedId']]),
            reason=held['reason'],match_type=held['matchType'],decision=held['decision'],
            similarity_score=held['similarityScore']))
    assert len(duplicate_rows)==sum(x['count'] for x in summary['dedupe_by_source_reason'] if x['source']=='WhatJobs')
    assert len({row['candidate_id'] for row in duplicate_rows})==len(duplicate_rows)
    duplicate_rows.sort(key=lambda r:(r['candidate_advertiser'].casefold(),r['candidate_title'].casefold(),r['candidate_location'].casefold(),r['candidate_id']))
    export_bytes=json.dumps(duplicate_rows,ensure_ascii=False,separators=(',',':'),sort_keys=True).encode('utf-8')
    (t/'internal-duplicates.json').write_bytes(export_bytes)
    blob=base64.b64encode(gzip.compress(export_bytes,mtime=0)).decode('ascii')
    chunks=[blob[i:i+8000] for i in range(0,len(blob),8000)]
    print('DUPLICATE_DETAIL_MANIFEST '+json.dumps(dict(rows=len(duplicate_rows),chunks=len(chunks),sha256=hashlib.sha256(export_bytes).hexdigest(),bytes=len(export_bytes))),flush=True)
    for i,chunk in enumerate(chunks):
        print('DUPLICATE_DETAIL_CHUNK '+json.dumps(dict(index=i,payload=chunk)),flush=True)
    report=dict(summary=summary,advertisers=advertisers)
    (t/'inventory-audit.json').write_text(json.dumps(report,ensure_ascii=False,sort_keys=True))
    print('INVENTORY_AUDIT_SUMMARY '+json.dumps(summary,ensure_ascii=False,sort_keys=True),flush=True)
    for a in advertisers:
        print('INVENTORY_AUDIT_ADVERTISER '+json.dumps(a,ensure_ascii=False,sort_keys=True),flush=True)
    print('INVENTORY_AUDIT_COMPLETE',len(unique),'unique; no publication, staging receipt or production writes',flush=True)
try: main()
except Exception as exc:
    import traceback
    frame=traceback.extract_tb(exc.__traceback__)[-1]
    sys.exit('Full inventory audit failed: '+type(exc).__name__+' at '+Path(frame.filename).name+':'+str(frame.lineno))

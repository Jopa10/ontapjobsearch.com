import argparse, collections, contextlib, datetime as dt, gzip, hashlib, html, json, os, re, sys, tempfile, urllib.request, xml.etree.ElementTree as ET
from pathlib import Path
from zoneinfo import ZoneInfo
import pandas as pd
from scripts import assess_daily_family_coverage as cov
from scripts import jobg8_family_discovery as disc
from scripts import service_admin_pipeline as geo_admin
from scripts import jobg8_geo_resolver as geo_resolver
from scripts.shared_selection_policy import LISTING_MAX_AGE_DAYS, duplicate_provider_decision, explicit_salary_fields
from selection_scope import live_scope_entries, region_aliases, publication_prefix
from whatjobs.trial_policy import trial_advertiser_excluded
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
    if v.casefold() in {'n/a','na','not applicable','not provided','not disclosed','not specified','unspecified','competitive'} or re.fullmatch(r'0+(?:\.0+)?',v):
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
    return posted is not None and posted <= now and 0 <= (now.date()-posted.date()).days <= LISTING_MAX_AGE_DAYS
check_now=dt.datetime(2026,12,16,8,30,tzinfo=dt.timezone.utc)
assert is_fresh(dt.datetime(2026,12,11,23,59,tzinfo=dt.timezone.utc),check_now)
assert is_fresh(dt.datetime(2026,12,2,23,59,tzinfo=dt.timezone.utc),check_now)
assert not is_fresh(dt.datetime(2026,12,1,23,59,tzinfo=dt.timezone.utc),check_now)
assert not is_fresh(dt.datetime(2026,12,16,9,0,tzinfo=dt.timezone.utc),check_now)
def location_lookup_subset(title, description, lookup):
    """Only discard places that cannot match any existing geographic regex.

    Keep original order and all possible matches, including overlaps. The
    existing functions still decide exact boundaries, target and conflicts.
    Their searches use lower/strip/collapsed title and 240-char opening, or
    casefolded/collapsed 700-char opening (with and without leading strip).
    """
    normalized_title=re.sub(r'\s+',' ',title.strip().lower())
    lower_opening=re.sub(r'\s+',' ',description.strip().lower())[:240]
    folded_opening=re.sub(r'\s+',' ',description.casefold())[:700]
    return [(place,region) for place,region in lookup
            if place in normalized_title or place in lower_opening or place in folded_opening]

def verify_location_lookup_subset():
    from quality_gate import geographic_hold
    from scripts.customer_sales_production_refine import location_conflict
    lookup=[('newcastle upon tyne','North East'),('newcastle','North East'),
            ('north wales','North Wales - West'),('anglesey','North Wales - West'),
            ('york','Yorkshire - North'),('yorkshire','Yorkshire - West'),
            ('derby','Derbyshire'),('brighton','Sussex'),('st albans','Hertfordshire'),
            ('strasse','London'),('a-b','London'),('ab','London')]
    titles=['Administrator','Newcastle upon Tyne Administrator','Yorkshire Office',
            'Newcastleton','DERBY / Brighton','St\tAlbans assistant','Straße','a-b']
    descriptions=['Based in the Newcastle upon Tyne office','  \n Based in YORK.',
                  'Looking for support in Brighton','Recruiting colleagues. '+('x'*240)+' Based in Derby.',
                  'x'*700+' based in York','Work in Anglesey','Straße',
                  'x'*238+' York','x'*680+' based in St Albans',
                  'Newcastleton and Yorkshire','  '+('x'*238)+' York']
    for title in titles:
        for desc in descriptions:
            reduced=location_lookup_subset(title,desc,lookup)
            for region in ('North East','Yorkshire - West','London','Hampshire','North Wales - West'):
                assert geographic_hold(title,desc,region,lookup)==geographic_hold(title,desc,region,reduced)
                assert location_conflict(title,desc,region,lookup)==location_conflict(title,desc,region,reduced)
                for module in (cov.finance,cov.marketing):
                    assert module._based_in_conflict(desc,region,lookup)==module._based_in_conflict(desc,region,reduced)
    print('LOCATION_PREFILTER_PARITY_PASS',len(titles)*len(descriptions)*5,'cases',flush=True)

def main():
    verify_location_lookup_subset()
    parser=argparse.ArgumentParser()
    parser.add_argument('--primary',required=True,type=Path)
    parser.add_argument('--website-root',required=True,type=Path)
    parser.add_argument('--output-dir',required=True,type=Path)
    parser.add_argument('--rules-revision',required=True)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--limit',type=int,choices=(250,500,750))
    mode.add_argument('--audit-only',action='store_true')
    parser.add_argument('--shadow-limit',type=int,choices=(250,500,750))
    parser.add_argument('--audit-feed-file',type=Path)
    parser.add_argument('--audit-as-of')
    parser.add_argument('--allow-prior-day-baseline',action='store_true')
    args=parser.parse_args()
    if args.shadow_limit and not args.audit_only: parser.error('--shadow-limit is audit-only')
    if (args.audit_feed_file or args.audit_as_of or args.allow_prior_day_baseline) and (not args.audit_only or args.shadow_limit):
        parser.error('frozen feed/date/baseline options are audit-only and cannot create a staging package')
    url=os.environ.get('WHATJOBS_FEED_URL','').strip()
    if not args.audit_feed_file and not url.startswith('https://feeds.whatjobs.com/'): raise RuntimeError('feed configuration')
    regions,rollups=cov._load_region_config()
    cov._prepare_family_module(admin,regions)
    geo=Path('geo/geo_lookup.xlsx')
    lookup=admin.build_lookup(admin.read_xlsx_sheet(geo))
    fallback=admin.build_location_fallback_lookup(admin.read_xlsx_sheet(geo,sheet_name='LocationFallback'))
    area_lookup,fallback_lookup=geo_admin.build_complete_geo_lookups(geo)
    for key,value in region_aliases(regions).items():
        # Do not override a curated mapping.
        area_lookup.setdefault(key,value)
        fallback_lookup.setdefault(key,value)
    postcode_overrides=geo_resolver.load_postcode_overrides()
    description_rules=geo_resolver.description_place_rules_for_lookup(area_lookup)
    resolved={}
    def resolve_row(row):
        result=geo_resolver.resolve_job_geography(row,area_column=C['area'],location_column=C['location'],description_column=C['description'],area_lookup=area_lookup,location_lookup=fallback_lookup,postcode_overrides=postcode_overrides,area_is_unusable=geo_admin.area_is_unusable,description_place_rules=description_rules)
        return rollups.get(result.region,result.region) or 'Other / Unknown',result.town
    rows=[]; seen={}; repeated=set(); holds=set(); fresh=set(); stats=collections.Counter(); basis_by_id={}; raw_pay_by_id={}; repeated_raw_rows=[]; repeated_detail_rows=[]; source_row_by_id={}
    now=dt.datetime.fromisoformat(args.audit_as_of) if args.audit_as_of else dt.datetime.now(ZoneInfo('Europe/London'))
    print('FULL_AUDIT_DOWNLOAD_START',flush=True)
    with tempfile.TemporaryFile() as raw:
        with (args.audit_feed_file.open('rb') if args.audit_feed_file else urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Ontap-Feed-Probe/1.0','Accept-Encoding':'identity'}),timeout=60)) as resp:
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
                    def logical_record(e):
                        return (tag(e.tag),tuple(sorted(e.attrib.items())),(e.text or '').strip(),tuple(logical_record(c) for c in e))
                    fingerprint=hashlib.sha256(repr(logical_record(node)).encode()).hexdigest()
                    if not ident or ident in seen:
                        stats['missing_or_repeated_id']+=1
                        decision=duplicate_provider_decision(seen[ident],fingerprint) if ident else 'missing'
                        if decision=='conflicting': repeated.add('whatjobs:'+ident)
                        stats['provider_id_'+decision]+=1
                        repeated_raw_rows.append(dict(identity=hashlib.sha256(ident.encode()).hexdigest() if ident else '', title=g('title'), reason='repeated_provider_id_'+decision))
                        company=direct.get('company')
                        employer=next(iter(leaves('name',company)),'') if company is not None else ''
                        if not employer and company is not None and not len(company): employer=txt(company)
                        locs=direct.get('locations')
                        cities=sorted(set(leaves('city',locs))) if locs is not None else []
                        posted=dateval(g('timeposted'))
                        repeated_detail_rows.append(dict(source_row=stats['raw_rows'],provider_id=ident,title=g('title'),advertiser=employer,location='; '.join(cities),posted_date=posted.date().isoformat() if posted else '',employment_type=g('jobtype'),salary_from_raw=next(iter(leaves('salaryfrom')),''),salary_to_raw=next(iter(leaves('salaryto')),''),prescreen_gate='repeated_provider_id_'+decision,final_outcome='repeated_provider_id_'+decision))
                    else:
                        seen[ident]=fingerprint; jid='whatjobs:'+ident; source_row_by_id[jid]=stats['raw_rows']
                        locs=direct.get('locations')
                        cities=set(leaves('city',locs)) if locs is not None else set()
                        city=next(iter(cities)) if len(cities)==1 else ''
                        if len(cities)>1: stats['multiple_distinct_cities']+=1
                        if not city: stats['no_single_city']+=1
                        counties=set(leaves('county',locs)) if locs is not None else set()
                        postal=set(leaves('postcode',locs)+leaves('postalcode',locs)+leaves('zip',locs)) if locs is not None else set()
                        if len(cities)>1: postal=set(); counties=set()
                        area=next(iter(counties)) if len(counties)==1 else (city if admin.norm_key(city) in area_lookup else '')
                        if city and (area or admin.norm_key(city) in fallback): stats['admin_geo_resolved']+=1
                        description=g('description')
                        lo=next(iter(leaves('salaryfrom')),''); hi=next(iter(leaves('salaryto')),'')
                        raw_lo,raw_hi=lo,hi
                        raw_pay_by_id[jid]=(raw_lo,raw_hi)
                        lo,hi,field_period=explicit_salary_fields(lo,hi)
                        salary_is_ceiling=bool(field_period and not lo and hi)
                        lo,hi=normalize_salary_field(lo),normalize_salary_field(hi)
                        if (lo,hi)!=(raw_lo,raw_hi): stats['salary_fields_normalized']+=1
                        lo_v,hi_v=amount(lo),amount(hi)
                        explicit={canonical_period(v) for v in leaves('salaryperiod')+leaves('salarytype')}-{''}
                        if field_period: explicit.add(field_period)
                        pay_period,basis=salary_basis(lo,hi,explicit,description)
                        basis_by_id[jid]=basis
                        stats['salary_basis_'+basis]+=1
                        if not pay_period and (lo or hi): holds.add(jid)
                        posted=dateval(g('timeposted'))
                        closing=next((v for key in ('closingdate','expirydate','expirationdate','dateexpires') if (v:=dateval(g(key)))),None)
                        if is_fresh(posted,now) and (closing is None or closing.date()>=now.date()): fresh.add(jid)
                        company=direct.get('company')
                        employer=next(iter(leaves('name',company)),'') if company is not None else ''
                        if not employer and company is not None and not len(company): employer=txt(company)
                        rows.append({C['job_id']:jid,C['title']:g('title'),C['advertiser_name']:employer,C['advertiser_type']:'',C['employment_type']:g('jobtype'),C['area']:area,C['location']:city,C['apply_url']:g('urldeeplink'),C['description']:description,C['salary_min']:str(lo_v) if lo_v and pay_period else '',C['salary_max']:str(hi_v) if hi_v and pay_period else '',C['salary_period']:pay_period,C['salary_additional']:'','/Job/SalaryIsCeiling':'true' if salary_is_ceiling else '', '/Job/PostalCode':next(iter(postal)) if len(postal)==1 else '', '/Job/PostedDate':posted.isoformat() if posted else '', '/Job/ClosingDate':closing.date().isoformat() if closing else ''})
                    if len(stack)>1: stack[-2].remove(node)
                    node.clear()
                stack.pop()
    if not rows: raise RuntimeError('no records')
    stats['unique_rows']=len(rows); stats['unresolved_structured_salary']=len(holds); stats['fresh_0_to_14_days']=len(fresh)
    print('ADAPTER',dict(stats),flush=True)
    from scripts.slice_catalog import category_meta, dynamic_data_path, region_slug, route_slug
    from scripts.live_job_source_counter import _iter_job_rows, canonical_source
    from compose_trial import compose_preview, stable_id
    from urllib.parse import urlsplit
    primary=json.loads(args.primary.read_text())
    if args.allow_prior_day_baseline:
        assert 0 <= (now.date()-dt.date.fromisoformat(primary['feedDate'])).days <= 1
    else:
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
    for entry in live_scope_entries(primary['scopes'],registered,family_keys):
        cat,region=entry['scope'].split(':',1)
        label=category_meta(cat)['category_label']
        slug=region_slug(region); cat_slug=route_slug(cat)
        static=root/'app'/slug/(cat_slug+'.json')
        dynamic=root/dynamic_data_path(region,cat)
        path=static if (root/'app'/slug/cat_slug/'page.tsx').is_file() and static.is_file() else dynamic
        if not path.is_file(): continue
        existing=json.loads(path.read_text())
        if not isinstance(existing,list): continue
        files[(region,cat)]=(path,label)
        scopes.add((region,label))
    assert files and all(any(c==f for r,c in files) for f in family_keys)
    from quality_gate import title_hold, eligibility_hold, SNIPPET
    from scripts.customer_sales_production_refine import load_location_lookup
    quality_geo=load_location_lookup(geo)
    # Explicit alias for the verified Northwest Wales location mismatch.
    quality_geo.extend([('anglesey','North Wales - West')])
    quality_holds=collections.Counter()
    screened=collections.Counter()
    sampled={}
    prescreen={}; region_by_id={}; family_outcomes=collections.defaultdict(dict); description_diagnostics={}
    active_regions={r for r,c in files}
    advertiser_key=lambda e: re.sub(r'[^\w]+','',e.casefold()) or e.casefold()
    def panel_hold(title,description,company):
        title=html.unescape(title).casefold()
        desc=html.unescape(description).casefold()
        key=advertiser_key(company)
        if key in {'afginc','apexfocusgroup','apexfocusgroupinc','glinc'}:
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
        # Commercial trial exclusions apply before duplicate matching and prioritisation.
        # Diagnostic-only audits can still measure Placements24 inventory.
        if (not args.audit_only or args.shadow_limit) and trial_advertiser_excluded(row[C['advertiser_name']]):
            quality_holds['trial_advertiser_excluded']+=1; prescreen[jid]='trial_advertiser_excluded'; continue
        reason=panel_hold(row[C['title']],row[C['description']],row[C['advertiser_name']])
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
        region,town=resolve_row(row)
        region_by_id[jid]=region
        resolved[jid]=(region,town)
        reason=title_hold(row[C['title']],row[C['description']],row,region)
        if reason:
            quality_holds[reason]+=1; prescreen[jid]=reason; continue
        if region not in active_regions:
            screened['outside_active_region']+=1; prescreen[jid]='outside_active_region'; continue
        # Preserve supplier location for publication/dedupe; give the core
        # selector a mapped area and curated town lookup for routing.
        sampled[jid]=row
        prescreen[jid]='evaluated'
    assert sampled
    print('FULL_ELIGIBILITY_INPUT',len(sampled),'all fresh valid active-region candidates; no sampling or title-band cap',flush=True)
    df=pd.DataFrame(list(sampled.values())); admin.validate_job_columns(df)
    for region,town in resolved.values():
        if region!='Other / Unknown': lookup.setdefault(admin.norm_key(region),region)
    # Route via the shared resolver once; the established admin selector
    # still applies its own conflict guard and normal selection rules.
    for idx,row in df.iterrows():
        region,town=resolved[row[C['job_id']]]
        area=town or region
        # A conflicting lookup is not overwritten; the shared-vs-admin
        # region agreement check below will withhold conflicting decisions.
        lookup.setdefault(admin.norm_key(area),region)
        df.at[idx,C['area']]=area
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
        reason=eligibility_hold(row,region,cat,desc,salary_text,location_lookup_subset(row[C['title']],desc,quality_geo))
        if reason:
            quality_holds[reason]+=1
            family_outcomes[jid][cat]='quality:'+reason
            if reason=='truncated_description':
                plain=re.sub(r'\s+',' ',desc).strip()
                description_diagnostics[jid]=(len(plain),bool(SNIPPET.search(plain)),bool(re.search(r'\.\.\.|…\s*$',plain[-55:])))
            return
        family_outcomes[jid][cat]='qualified_before_dedupe'
        posted=dateval(row['/Job/PostedDate'])
        candidates.append(dict(provider_id=jid.split(':',1)[1],source='WhatJobs',
            title=row[C['title']],company=row[C['advertiser_name']],advertiser_name=row[C['advertiser_name']],
            location=row[C['location']],region=region,category=files[(region,cat)][1],
            description=desc,apply_url=row[C['apply_url']],posted_date=posted.date().isoformat(),posted_date_basis='source',closing_date=row.get('/Job/ClosingDate',''),
            salary_min=row[C['salary_min']],salary_max=row[C['salary_max']],salary_period=row[C['salary_period']],
            salary_text=salary_text,employment_type=row[C['employment_type']],country='UK',
            selection_approved=True,salary_hold=False))
    print('FULL_ADMIN_QUALITY_START',flush=True)
    for region,jobs in selected.items():
        for item in jobs:
            if item['job_id'] in sampled:
                shared_region,_=resolved[item['job_id']]
                if region==shared_region: append(sampled[item['job_id']],region,admin_key)
                else: family_outcomes[item['job_id']][admin_key]='quality:shared_geography_disagreement'
    print('FULL_ADMIN_QUALITY_COMPLETE',len(candidates),flush=True)
    for module in (cov.finance,cov.legal,cov.marketing):
        cat=module.CATEGORY; cfg=module._load_config()
        print('FULL_FAMILY_SELECTION_START',cat,flush=True)
        ll=module.load_location_lookup(geo) if module in (cov.finance,cov.marketing) else []
        classify=module._include if module is cov.legal else module.classify
        for row in sampled.values():
            title=module.norm(row[C['title']]); desc=module.norm(row[C['description']])
            region,_=resolved[row[C['job_id']]]
            jid=row[C['job_id']]
            if (region,cat) not in files:
                family_outcomes[jid][cat]='inactive_scope'; continue
            kw={'region':region} if module is cov.finance else {}
            ok,why=classify(title,desc,row[C['salary_period']],row[C['salary_min']],row[C['salary_max']],cfg,**kw)
            if not ok:
                family_outcomes[jid][cat]='classifier:'+str(why)[:160]; continue
            nearby=location_lookup_subset(title,desc,ll) if ll else []
            if nearby and (module.location_conflict(title,desc,region,nearby) or module._based_in_conflict(desc,region,nearby)):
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
    print('FULL_ACCEPTED_COHORTS',dict(collections.Counter('Placements24' if advertiser_key(r['company'])=='placements24' else 'Other' for r in unique.values())),flush=True)
    def build_detail_rows():
        # Full distinct-feed decision ledger: one stable row per provider identity.
        # No source descriptions, application links or commercial rates leave the runner.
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
                region,_=resolve_row(row)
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
            quality_detail=description_diagnostics.get(jid,('','',''))
            detail_rows.append(dict(source_row=source_row_by_id[jid],stable_id=pid,advertiser=company,advertiser_key=key,title=row[C['title']],location=row[C['location']],
                region=region or '',posted_date=row['/Job/PostedDate'][:10],employment_type=row[C['employment_type']],
                salary_from_raw=raw_lo,salary_to_raw=raw_hi,salary_min=row[C['salary_min']],salary_max=row[C['salary_max']],
                salary_period=row[C['salary_period']],salary_basis=basis_by_id[jid],
                broad_office_title=bool(broad.search(row[C['title']])),fresh=jid in fresh,active_region=region in active_regions,
                prescreen_gate=gate,admin_outcome=adm,finance_outcome=outcomes.get('finance_accounts','not_evaluated'),
                legal_outcome=outcomes.get('legal_assistant_paralegal','not_evaluated'),marketing_outcome=outcomes.get('marketing','not_evaluated'),
                qualified_families='; '.join(sorted(by_candidate.get(pid,set()))),accepted_families='; '.join(sorted(fams.get(pid,set()))),
                final_outcome=final,matched_source=h.get('matchedSource',''),matched_id=h.get('matchedId',''),
                match_reason=h.get('reason',''),similarity_score=h.get('similarityScore',''),description_chars=quality_detail[0],description_boilerplate_flag=quality_detail[1],description_trailing_ellipsis_flag=quality_detail[2]))
        assert len(detail_rows)==len(rows) and len({x['stable_id'] for x in detail_rows})==len(rows)
        assert sum(x['prescreen_gate']=='evaluated' for x in detail_rows)==len(sampled)
        assert sum(x['final_outcome']=='accepted_unique' for x in detail_rows)==len(unique)
        assert sum(x['final_outcome'].startswith('dedupe:') for x in detail_rows)==len(audit)
        assert sum(bool(x['qualified_families']) for x in detail_rows)==len(by_candidate)
        assert len(detail_rows)+len(repeated_raw_rows)==stats['raw_rows']
        return detail_rows

    def export_daily_decision_report(capped_ids):
        import csv
        detail_rows=build_detail_rows()
        for row in detail_rows:
            row['trial_status']='Within cap' if row['stable_id'] in capped_ids else ('Qualified – beyond cap' if row['final_outcome']=='accepted_unique' else 'Not qualified')
        for row in repeated_detail_rows:
            raw=dict.fromkeys(detail_rows[0],'')
            raw.update({k:v for k,v in row.items() if k in raw})
            raw['stable_id']=stable_id(row['provider_id']) if row['provider_id'] else ''
            raw['advertiser_key']=advertiser_key(row['advertiser'])
            raw['trial_status']='Not qualified'
            for k in ('admin_outcome','finance_outcome','legal_outcome','marketing_outcome'): raw[k]='not_evaluated'
            detail_rows.append(raw)
        for row in detail_rows:
            final=row['final_outcome']
            if final=='accepted_unique':
                label='Selected'
                reason='Qualified in '+row['accepted_families']+'; passed duplicate checks'
            elif re.sub(r'[^a-z0-9]+','',html.unescape(row['advertiser']).casefold())=='placements24':
                label='PL24 – not selected'; reason='Commercial advertiser exclusion; first gate: '+final
            elif re.sub(r'[^a-z0-9]+','',html.unescape(row['advertiser']).casefold())=='glinc':
                label='GL – not selected'; reason='Commercial advertiser exclusion; first gate: '+final
            elif final=='repeated_provider_id_missing':
                label='Not selected – missing provider ID'; reason=final
            elif final.startswith(('dedupe:','repeated_provider_id_')) or final in ('incumbent_canonical_alias','repeated_provider_id'):
                label='Duplicate – not selected'; reason=final
            else:
                label='Not selected – '+final.replace('_',' ')
                reason=final
                if final=='not_qualified_in_any_active_family':
                    reason='; '.join(f"{k}: {row[k]}" for k in ('admin_outcome','finance_outcome','legal_outcome','marketing_outcome'))
            row['selection_outcome']=label
            row['selection_reason']=reason
        assert len(detail_rows)==stats['raw_rows']
        assert len({r['source_row'] for r in detail_rows})==stats['raw_rows']
        assert sum(r['selection_outcome']=='Selected' for r in detail_rows)==len(unique)
        assert sum(r['trial_status']=='Within cap' for r in detail_rows)==len(capped_ids)
        def safe_cell(v):
            return "'"+v if isinstance(v,str) and v.lstrip().startswith(('=','+','-','@')) else v
        detail_rows.sort(key=lambda x:(safe_cell(x['title']).casefold(),x['advertiser'].casefold(),x['location'].casefold(),x['source_row']))
        fields=['title','advertiser','location','region','posted_date','salary_min','salary_max','salary_period','selection_outcome','selection_reason','trial_status']
        fields+= [k for k in detail_rows[0] if k not in fields]
        path=t/'decision-report-whatjobs.csv'
        with path.open('w',encoding='utf-8-sig',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=fields)
            writer.writeheader()
            for row in detail_rows:
                writer.writerow({k:safe_cell(v) for k,v in row.items()})
        manifest=dict(date=now.date().isoformat(),rules_revision=args.rules_revision,raw_count=stats['raw_rows'],distinct_count=len(rows),qualified_count=len(unique),within_cap_count=len(capped_ids),outcome_counts=dict(collections.Counter(r['selection_outcome'] for r in detail_rows)),sha256=hashlib.sha256(path.read_bytes()).hexdigest())
        (t/'decision-report-whatjobs-summary.json').write_text(json.dumps(manifest,ensure_ascii=False,sort_keys=True))
        print('WHATJOBS_DECISION_REPORT '+json.dumps(manifest,ensure_ascii=False,sort_keys=True),flush=True)

    def prepare_capped_stage():
        if args.audit_only: args.limit=args.shadow_limit
        # Full eligibility and duplicate evaluation is identical to diagnostic
        # mode. Only the final publication prefix is capped.
        additions=publication_prefix(combined[len(baseline):],args.limit)
        assert 0<len({r['job_id'] for r in additions})<=args.limit
        assert compose_preview(baseline,None,active_scopes=scopes,as_of=now.date(),limit=args.limit,source_healthy=False)[0]==baseline
        print('FULL_SELECTION_BEFORE_CAP',len(unique),'SELECTED_FOR_TRIAL',len({r['job_id'] for r in additions}),flush=True)
        write_stage_package(args, now, rows, sampled, candidates, additions, list(audit), baseline, jobg8_baseline, files, primary, root, stable_id, receipt)
        return {r['job_id'] for r in additions}
    if not args.audit_only:
        capped_ids=prepare_capped_stage()
        # Reporting must not prevent the already prepared publication package.
        try:
            export_daily_decision_report(capped_ids)
        except Exception as exc:
            print('::warning::WhatJobs decision report failed: '+type(exc).__name__,flush=True)
            for name in ('decision-report-whatjobs.csv','decision-report-whatjobs-summary.json'):
                (t/name).unlink(missing_ok=True)
        return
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
    # Preserve the summary immediately, independently of detail exports and staging.
    report=dict(summary=summary,advertisers=advertisers)
    (t/'inventory-audit.json').write_text(json.dumps(report,ensure_ascii=False,sort_keys=True))
    print('INVENTORY_AUDIT_SUMMARY '+json.dumps(summary,ensure_ascii=False,sort_keys=True),flush=True)
    print('FULL_FEED_DETAIL_START',flush=True)
    import csv
    detail_rows=build_detail_rows()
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
    for a in advertisers:
        print('INVENTORY_AUDIT_ADVERTISER '+json.dumps(a,ensure_ascii=False,sort_keys=True),flush=True)
    print('INVENTORY_AUDIT_COMPLETE',len(unique),'unique; audit exports saved; no production writes',flush=True)
    if args.shadow_limit:
        prepare_capped_stage()

def write_stage_package(args, now, rows, sampled, candidates, additions, audit, baseline, jobg8_baseline, files, primary, root, stable_id, receipt):
    from sample_audit import sample_audit
    print('MISSED_DUPLICATE_SAMPLE',sample_audit(jobg8_baseline,additions,audit),flush=True)
    additions_by_scope=collections.defaultdict(list)
    for row in additions:
        assert not trial_advertiser_excluded(row['company']), 'Commercially excluded advertiser'
        assert row['source']=='WhatJobs' and row['job_id']==stable_id(row['provider_id'])
        assert row['apply_url'] in {x['apply_url'] for x in candidates if x['provider_id']==row['provider_id']}
        scope=(row['region'],row['category'])
        key=next(k for k,v in files.items() if (k[0],v[1])==scope)
        row={k:v for k,v in row.items() if k!='provider_id'}
        additions_by_scope[key].append(row)
    assert 0<len({r['job_id'] for r in additions})<=args.limit
    expected={r['job_id']:r['apply_url'] for r in additions}
    unique_additions={r['job_id']:r for r in additions}
    print('FINAL_ADVERTISER_COUNTS',dict(collections.Counter(r['company'] for r in unique_additions.values()).most_common(15)),flush=True)
    print('FULL_PRECAP_COMPOSITION',dict(receipt),'families',dict(collections.Counter(r['category'] for r in additions)),flush=True)
    # Pass only ephemeral runner-local data to the database step.
    # Compose only from the exact governed database readback, keeping all scoped JobG8 IDs in order.
    paths={}; scope_info={}; by_id={r['job_id']:r for r in jobg8_baseline}
    incumbent={entry['scope']:[by_id[jid] for jid in entry['jobg8_ids']] for entry in primary['scopes']}
    for (region,cat),(path,label) in files.items():
        scope=cat+':'+region
        paths[scope]=str(path.relative_to(root))
        scope_info[scope]={'region':region,'category':label}
    grouped=collections.defaultdict(list)
    for key,extra in additions_by_scope.items():
        scope=key[1]+':'+key[0]
        for row in extra: grouped[row['job_id']].append((scope,row))
    provider_ids={r['job_id']:r['provider_id'] for r in additions}
    position_by_id={stable_id(r[C['job_id']].split(':',1)[1]):i+1 for i,r in enumerate(rows) if r[C['job_id']] in sampled}
    package=[]
    for jid,variants in sorted(grouped.items()):
        variants.sort(key=lambda x:x[0])
        display=variants[0][1]
        core=lambda r:{k:v for k,v in r.items() if k not in ('region','category')}
        assert all(core(row)==core(display) for _,row in variants)
        assert all({**display,**scope_info[scope]}==row for scope,row in variants)
        package.append(dict(providerId=provider_ids[jid],publicId=jid,position=position_by_id[jid],
            scopes=[scope for scope,_ in variants],display=display))
    t=args.output_dir
    (t/'second-package.json').write_text(json.dumps(dict(date=now.date().isoformat(),
        records=package,duplicateDecisions=audit,sourceHealthy=True,receivedCount=len(rows),limit=args.limit,
        rulesRevision=args.rules_revision)))
    (t/'primary-replay.json').write_text(json.dumps(incumbent))
    (t/'scope-manifest.json').write_text(json.dumps(dict(paths=paths,scope_info=scope_info)))
    (t/'expected-whatjobs.json').write_text(json.dumps(expected))
    print('Ephemeral selection package prepared for local PostgreSQL; no artifact uploaded.',flush=True)

if __name__=='__main__':
    try: main()
    except Exception as exc:
        import traceback
        frame=traceback.extract_tb(exc.__traceback__)[-1]
        sys.exit('Selection failed: '+type(exc).__name__+' at '+Path(frame.filename).name+':'+str(frame.lineno))

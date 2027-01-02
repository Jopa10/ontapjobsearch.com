"""Stage the approved, Neon-read-back supplier package after ordinary city derivation.

All work that can fail (including canonical generation and city derivation) occurs
in a temporary checkout copy. Promote only allowlisted file changes after parity.
This script does not commit, deploy, index, contact email users, or connect to Neon.
"""
from __future__ import annotations
import argparse, json, os, re, shutil, subprocess, tempfile
from collections import Counter
from datetime import datetime,date
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo
from scripts import publish_verified_pages_live_config as configured
from scripts.slice_catalog import category_meta
from scripts.publication_guard_removals import reconcile_primary, verified_guard_removals
from whatjobs.trial_policy import trial_advertiser_excluded, parse_publication_limit, within_publication_limit, APPROVED_LIMITS

ROOT=Path(__file__).resolve().parents[2]
FAMILIES={'admin_service','service_admin','finance_accounts','legal_assistant_paralegal','marketing'}
ID=re.compile(r'whatjobs-[0-9a-f]{64}')

def read(path): return json.loads(path.read_text(encoding='utf-8-sig'))
def write(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_name(path.name+'.whatjobs-temp')
    try:
        tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        os.replace(tmp,path)
    finally:
        tmp.unlink(missing_ok=True)

def check_package(receipt,scope_rows,*,today,limit,verified_removals=None):
    assert receipt['date']==today.isoformat(), 'Stale supplier package'
    assert receipt['limit']==limit and limit in APPROVED_LIMITS, 'Unexpected trial limit'
    assert re.fullmatch(r'[0-9a-f-]{36}',receipt['runId'])
    primary={s['scope']:s['jobg8_ids'] for s in receipt['primaryScopes']}
    actual={s:[r['job_id'] for r in rows if r['source']=='JobG8'] for s,rows in scope_rows.items()}
    removed=reconcile_primary(primary,actual,verified_removals or {})
    if removed:
        print('WHATJOBS_VERIFIED_GUARD_REMOVALS',json.dumps(removed,sort_keys=True))
    assert not any(r['source']=='WhatJobs' for rows in scope_rows.values() for r in rows), 'Unexpected incumbent WhatJobs data'
    existing={r['job_id'] for rows in scope_rows.values() for r in rows}
    seen=set(); added={s:[] for s in scope_rows}
    assert within_publication_limit(len(receipt['records']),limit)
    for record in receipt['records']:
        jid=record['publicId']; display=record['display']; scopes=record['scopes']
        assert ID.fullmatch(jid) and jid not in existing and jid not in seen
        seen.add(jid)
        assert display['job_id']==jid and display['source']=='WhatJobs'
        assert all(isinstance(display[k],str) and display[k].strip() for k in ('title','company','location','description','apply_url'))
        assert not trial_advertiser_excluded(display['company']), 'Commercially excluded advertiser'
        u=urlsplit(display['apply_url'])
        assert u.scheme in ('http','https') and u.hostname and not u.username and not u.password
        if display.get('posted_date'):
            assert 0<=(today-date.fromisoformat(display['posted_date'])).days<=14
        else:
            assert display.get('posted_date')=='' and not display.get('posted_date_basis'), 'Missing date with asserted basis'
        assert not display.get('closing_date') or date.fromisoformat(display['closing_date'])>=today
        assert scopes and len(set(scopes))==len(scopes)
        for scope in scopes:
            cat,region=scope.split(':',1)
            assert scope in primary and cat in FAMILIES
            added[scope].append({**display,'region':region,'category':category_meta(cat)['category_label']})
    return added

def validate_canonical(old,new,old_alias,new_alias,records):
    old_by={r['job_id']:r for r in old}; new_by={r['job_id']:r for r in new}
    expected={r['publicId']:r['display']['apply_url'] for r in records}
    assert len(old_by)==len(old) and len(new_by)==len(new)
    assert set(new_by)-set(old_by)==set(expected) and len(new)==len(old)+len(expected)
    assert all(new_by.get(k)==v for k,v in old_by.items()), 'Incumbent canonical payload changed'
    assert all(new_alias.get(k)==v for k,v in old_alias.items()), 'Incumbent alias changed'
    assert all(new_by[k]['source']=='WhatJobs' and new_by[k]['apply_url']==v for k,v in expected.items())
    assert Counter(r['source'] for r in new)==Counter(r['source'] for r in old)+Counter({'WhatJobs':len(expected)})

def promote(root,stage,mappings):
    allowed=set(mappings.values())
    for base in ('app/_city-pages','pipeline/reviews/city-pages','generated'):
        for directory in (root,stage):
            src=directory/base
            if src.exists():
                allowed.update(p.relative_to(directory) for p in src.rglob('*') if p.is_file())
    changes=[]
    for rel in sorted(allowed):
        before=root/rel; after=stage/rel
        old=before.read_bytes() if before.is_file() else None
        new=after.read_bytes() if after.is_file() else None
        if old!=new: changes.append((rel,old,new))
    # A file-by-file move is reversible; a failed promotion restores all touched paths.
    done=[]
    def put(rel,data):
        target=root/rel
        if data is None: target.unlink(missing_ok=True); return
        target.parent.mkdir(parents=True,exist_ok=True)
        tmp=target.with_name(target.name+'.whatjobs-temp')
        try: tmp.write_bytes(data); os.replace(tmp,target)
        finally: tmp.unlink(missing_ok=True)
    try:
        for rel,old,new in changes:
            put(rel,new);done.append((rel,old))
    except BaseException:
        for rel,old in reversed(done): put(rel,old)
        raise
    return len(changes)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--receipt',required=True,type=Path)
    p.add_argument('--limit',required=True,type=parse_publication_limit)
    args=p.parse_args()
    receipt=read(args.receipt)
    today=datetime.now(ZoneInfo('Europe/London')).date()
    mappings={f'{m.category}:{m.region}':m.destination for m in configured.core.MAPPINGS}
    assert len(mappings)==len(configured.core.MAPPINGS)
    assert all(str(path).startswith('app/') and path.suffix=='.json' for path in mappings.values())
    scope_rows={scope:read(ROOT/path) for scope,path in mappings.items()}
    primary={s['scope']:s['jobg8_ids'] for s in receipt['primaryScopes']}
    verified_removals={}
    for mapping in configured.core.MAPPINGS:
        scope=f'{mapping.category}:{mapping.region}'
        live_ids={r['job_id'] for r in scope_rows[scope] if r['source']=='JobG8'}
        if set(primary.get(scope,()))-live_ids:
            verified_removals[scope]=verified_guard_removals(ROOT/mapping.source,live_ids)
    additions=check_package(receipt,scope_rows,today=today,limit=args.limit,
                            verified_removals=verified_removals)
    old=read(ROOT/'generated/published-jobs.json')
    old_alias=read(ROOT/'generated/published-job-canonical-ids.json')
    with tempfile.TemporaryDirectory(prefix='whatjobs-publication-') as temp:
        stage=Path(temp)/'site'
        shutil.copytree(ROOT,stage,ignore=shutil.ignore_patterns('.git','node_modules','.next','.vercel','__pycache__'))
        if (ROOT/'node_modules').exists(): (stage/'node_modules').symlink_to(ROOT/'node_modules',target_is_directory=True)
        for scope,rows in additions.items():
            if rows: write(stage/mappings[scope],scope_rows[scope]+rows)
        # Regenerate city membership and apply the existing permanent-city and Accountant guards.
        subprocess.run(['python','-m','scripts.derive_city_pages','--publish'],cwd=stage/'pipeline',check=True,timeout=1800,stdout=subprocess.DEVNULL)
        subprocess.run(['python','-m','scripts.maintain_active_city_pages'],cwd=stage/'pipeline',check=True,timeout=1800,stdout=subprocess.DEVNULL)
        subprocess.run(['python','pipeline/scripts/enforce_jobg8_accountant_exclusion.py','--app-dir','app'],cwd=stage,check=True,timeout=1800,stdout=subprocess.DEVNULL)
        subprocess.run(['npm','exec','--yes','--package=tsx','--','tsx','scripts/generate-search-index.ts'],cwd=stage,check=True,timeout=1800,stdout=subprocess.DEVNULL)
        new=read(stage/'generated/published-jobs.json')
        new_alias=read(stage/'generated/published-job-canonical-ids.json')
        validate_canonical(old,new,old_alias,new_alias,receipt['records'])
        changed=promote(ROOT,stage,mappings)
    print('WHATJOBS_PUBLICATION_STAGED',len(receipt['records']),'canonical additions;',changed,'verified local file changes')
if __name__=='__main__': main()


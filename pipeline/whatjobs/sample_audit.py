"""Independent deterministic sample of accepted candidates, no new automatic exclusions."""
from collections import defaultdict
from hashlib import sha256
from scripts.report_jobg8_potential_duplicates import _normalise_words,_normalise_advertiser

def words(v): return _normalise_words(v or '')
def shingles(row):
    t=words(row.get('description') or row.get('full_description')).split()[:600]
    return set(zip(t,t[1:],t[2:]))
def ratio(a,b): return len(a&b)/len(a|b) if a and b else 0

def sample_audit(incumbent,additions,audit,*,size=50):
    # Different title block from the exact/similarity selection rule: review near title
    # matches at the same location. Never drop or reprioritise a candidate on this basis.
    blocks=defaultdict(list)
    for r in incumbent:
        if r['source']=='JobG8':
            blocks[words(r.get('location'))].append((r,set(words(r.get('title')).split()),shingles(r)))
    already={r['candidateId'] for r in audit}
    unique={r['job_id']:r for r in additions}
    sample=sorted(unique.values(),key=lambda r:sha256(r['job_id'].encode()).digest())[:size]
    flags=0
    for r in sample:
        if r['job_id'] in already: continue
        t=set(words(r.get('title')).split())
        sh=shingles(r)
        choices=[]
        for other,title,osh in blocks.get(words(r.get('location')),[]):
            if ratio(t,title)<.4: continue
            similarity=ratio(sh,osh)
            same_employer=_normalise_advertiser(r.get('company') or '')==_normalise_advertiser(other.get('company') or '')
            if similarity>=.60 or (same_employer and similarity>=.35 and ratio(t,title)>=.65):
                choices.append((similarity,str(other['job_id'])))
        if not choices: continue
        score,matched=sorted(choices,key=lambda x:(-x[0],x[1]))[0]
        audit.append(dict(providerId=r['provider_id'],candidateId=r['job_id'],matchedId=matched,
                         matchedSource='JobG8',matchType='similarity',decision='review',
                         reason='possible_match_review',similarityScore=round(score,6)))
        flags+=1
    return {'sampled':len(sample),'additional_review_flags':flags}

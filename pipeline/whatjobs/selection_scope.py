"""Feed-independent selection scope and final publication-cap helpers.

The supplier does not determine whether an approved scope is eligible. A scope
must be in the governed incumbent manifest, the central LIVE register, and one
of the four approved core families. A LIVE scope may be empty.
"""
from collections.abc import Iterable, Mapping

def region_aliases(regions):
    aliases={str(region).strip().casefold():region for region in regions}
    explicit={
        'west yorkshire':'Yorkshire - West',
        'south yorkshire':'Yorkshire - South',
        'north yorkshire':'Yorkshire - North',
        'east yorkshire':'Yorkshire - East',
        'east riding of yorkshire':'Yorkshire - East',
        'west sussex':'Sussex',
        'east sussex':'Sussex',
        'st albans':'Hertfordshire',
        'st. albans':'Hertfordshire',
    }
    aliases.update({k:v for k,v in explicit.items() if v in regions})
    # Never infer a subregion for broad Greater Manchester, West Midlands,
    # nationwide or remote. Existing precise postcode/place evidence may do so.
    return aliases

def live_scope_entries(entries, registered, families):
    seen=set()
    for entry in entries:
        category,region=entry['scope'].split(':',1)
        if entry['scope'] in seen: raise ValueError('duplicate primary scope')
        seen.add(entry['scope'])
        if not isinstance(entry['jobg8_ids'],list): raise ValueError('invalid primary scope IDs')
        if category in families and registered.get((region,category))=='LIVE':
            yield entry

def publication_prefix(rows, limit):
    """Cap unique identities after complete eligibility/dedupe; preserve all placements."""
    if limit == "FULL":
        return list(rows)
    if not isinstance(limit,int) or isinstance(limit,bool) or limit<0:
        raise ValueError('invalid publication limit')
    selected=set()
    for row in rows:
        if len(selected)>=limit: break
        selected.add(row['job_id'])
    return [row for row in rows if row['job_id'] in selected]

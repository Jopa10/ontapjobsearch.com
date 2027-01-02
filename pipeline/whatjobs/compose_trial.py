"""Supplier trial composition contract. No I/O, network or database writes.

Consumes already selected, salary-cleared WhatJobs rows, NOT raw feed records.
No import from production publishing workflows. Baseline remains authoritative.
"""
from collections import Counter, defaultdict
from copy import deepcopy
from datetime import date
from hashlib import sha256
from urllib.parse import urlsplit
import re

from external_sources.compose_northeast_admin import factual_fingerprint, normalise
from scripts.jobg8_family_discovery import content_dedupe_key
from scripts.report_jobg8_potential_duplicates import _normalise_words, _normalise_advertiser

from scripts.shared_selection_policy import LISTING_MAX_AGE_DAYS

SOURCE = "WhatJobs"
MAX_BAD_ROW_PERCENT = 1


def stable_id(provider_id):
    if not isinstance(provider_id, str) or not provider_id.strip():
        raise ValueError("missing provider identity")
    return "whatjobs-" + sha256(provider_id.strip().encode()).hexdigest()


def validate(row, active_scopes, as_of):
    if not isinstance(row, dict):
        raise ValueError("invalid row type")
    required = ("provider_id", "title", "company", "location", "region",
                "category", "description", "apply_url")
    if any(not isinstance(row.get(k), str) or not row[k].strip() for k in required):
        raise ValueError("missing required value")
    if row.get("source") != SOURCE:
        raise ValueError("unexpected source")
    if row.get("selection_approved") is not True or row.get("salary_hold") is not False:
        raise ValueError("not selector approved")
    if (row["region"], row["category"]) not in active_scopes:
        raise ValueError("unapproved scope")
    if not isinstance(row.get("posted_date"), str):
        raise ValueError("missing posted_date field")
    if row.get("posted_date"):
        posted = date.fromisoformat(row["posted_date"])
        if not 0 <= (as_of - posted).days <= LISTING_MAX_AGE_DAYS:
            raise ValueError("outside fresh window")
    elif row.get("posted_date_basis"):
        raise ValueError("missing date with asserted date basis")
    if row.get("closing_date") and date.fromisoformat(row["closing_date"]) < as_of:
        raise ValueError("expired")
    url = urlsplit(row["apply_url"])
    if url.scheme.lower() not in ("https", "http") or not url.hostname or url.username or url.password:
        raise ValueError("invalid apply URL")
    if not all(factual_fingerprint(row)):
        raise ValueError("unusable factual identity")


def content_key(row):
    desc = row.get("full_description") or row.get("description") or ""
    if len(normalise(desc)) < 120:
        return None
    if not normalise(row.get("title")) or not normalise(row.get("location")):
        return None
    return content_dedupe_key(row["title"], row["location"], desc)


def compose_preview(baseline, selected, *, active_scopes, as_of, limit, source_healthy, audit=None, retained_ids=()):
    """Return in-memory rows and aggregate receipt. Never modifies baseline.

    Trial policy: retain existing published source/ID/URL; hold exact or factual
    cross-source matches. Do not create public aliases or replace incumbents.
    Same source ID may have multiple approved scope placements, not conflicting
    core payloads. Cap applies to unique new IDs; ordering deterministic.
    """
    if limit != "FULL" and (not isinstance(limit, int) or isinstance(limit, bool) or limit < 0):
        raise ValueError("explicit nonnegative cap required")
    original = deepcopy(baseline)
    counts = Counter()
    if not source_healthy or not isinstance(selected, list):
        return original, {"source_isolated": 1, "accepted_unique": 0}
    if audit is not None:
        if not isinstance(audit, list) or audit:
            raise ValueError('audit must be an empty list')
    by_id = defaultdict(list)
    invalid_ids = set()
    unidentified_bad = 0
    for row in selected:
        try:
            validate(row, active_scopes, as_of)
        except (ValueError, TypeError, AttributeError):
            counts["invalid_or_unapproved"] += 1
            if isinstance(row, dict) and isinstance(row.get("provider_id"), str) and row["provider_id"].strip():
                invalid_ids.add(stable_id(row["provider_id"]))
            else:
                unidentified_bad += 1
            continue
        by_id[stable_id(row["provider_id"])].append(row)
    eligible = {}
    for job_id, group in by_id.items():
        if job_id in invalid_ids:
            counts["invalid_or_unapproved"] += len(group)
            continue
        # Every substantive field must agree across legitimate scope placements.
        core = lambda r: {k: v for k, v in r.items() if k not in ("region", "category")}
        if any(core(r) != core(group[0]) for r in group):
            counts["conflicting_source_id"] += len(group)
            invalid_ids.add(job_id)
            continue
        unique = {}
        for row in group:
            unique[(row["region"], row["category"])] = row
        eligible[job_id] = list(unique.values())
    bad_identities = len(invalid_ids) + unidentified_bad
    total_identities = len(set(by_id) | invalid_ids) + unidentified_bad
    if bad_identities > 1 and bad_identities * 100 > total_identities * MAX_BAD_ROW_PERCENT:
        counts.update({"source_isolated": 1, "accepted_unique": 0})
        return original, dict(counts)
    occupied_ids = {r["job_id"] for r in original}
    # Keep representative identities, not advert content, in persisted audit rows.
    factual = {}
    content = {}
    occupied = {}
    similarity_blocks = defaultdict(list)
    def words(v): return _normalise_words(v or "")
    def shingles(row):
        tokens = words(row.get("full_description") or row.get("description")).split()[:600]
        return set(zip(tokens, tokens[1:], tokens[2:]))
    def employer(row): return _normalise_advertiser(row.get("company") or row.get("advertiser_name") or "")
    def block(row): return (words(row.get("title")), words(row.get("location")))
    for r in sorted(original, key=lambda r: (r.get("source") != "JobG8", str(r["job_id"]))):
        occupied.setdefault(r["job_id"], r)
        fp = factual_fingerprint(r)
        if all(fp): factual.setdefault(fp, r)
        key = content_key(r)
        if key: content.setdefault(key, r)
        if audit is not None and r.get("source") == "JobG8" and all(block(r)):
            similarity_blocks[block(r)].append((r, employer(r), shingles(r)))
    def note(first, matched, method, decision, reason, score=None):
        if audit is None: return
        audit.append(dict(providerId=first["provider_id"], candidateId=stable_id(first["provider_id"]),
            matchedId=matched["job_id"], matchedSource=matched["source"], matchType=method,
            decision=decision, reason=reason, similarityScore=score))
    def flag_similarity(first):
        if audit is None: return None
        sh = shingles(first)
        emp = employer(first)
        matches = []
        for r, other_emp, other_sh in similarity_blocks.get(block(first), []):
            score = len(sh & other_sh)/len(sh | other_sh) if sh and other_sh else 0
            same = bool(emp and emp == other_emp)
            if same or score >= .60:
                matches.append((same and score >= .85, score, str(r["job_id"]), r))
        if matches:
            strong, score, _, r = sorted(matches, key=lambda m: (-int(m[0]), -m[1], m[2]))[0]
            return (r, round(score, 6), "strong_same_employer_content_match" if strong else "possible_match_review")
        return None
    # Same-provider factual and high-similarity template holds are conservative
    # trial review decisions. Different employers or genuinely different short
    # payloads are never blocked merely because a title is repeated.
    supplier_blocks=defaultdict(list)
    def template(row):
        text=words(row.get('full_description') or row.get('description'))
        for place in sorted({words(row.get('location')),words(row.get('region'))},key=len,reverse=True):
            if place: text=re.sub(r'\b'+re.escape(place)+r'\b','locationtoken',text)
        tokens=text.split()[:600]
        return set(zip(tokens,tokens[1:],tokens[2:]))
    def supplier_key(row): return (employer(row),words(row.get('title')))
    def supplier_template_match(row):
        sh=template(row)
        if len(sh)<40: return None
        matches=[]
        for previous,other in supplier_blocks.get(supplier_key(row),[]):
            if words(previous.get('location'))==words(row.get('location')): continue
            if len(other)<40: continue
            overlap=len(sh&other)
            score=overlap/len(sh|other)
            # One feed variant often adds a short boilerplate suffix. If the
            # shorter text is almost wholly contained and lengths comparable,
            # preserve that strong evidence rather than missing the template.
            if min(len(sh),len(other))/max(len(sh),len(other))>=.80:
                score=max(score,overlap/min(len(sh),len(other)))
            if score>=.92: matches.append((score,previous))
        return sorted(matches,key=lambda x:(-x[0],x[1]['job_id']))[0] if matches else None
    additions = []
    accepted_ids = set()
    retained=set(retained_ids)
    for job_id, group in sorted(eligible.items(), key=lambda item: (item[0] not in retained, -(date.fromisoformat(item[1][0]["posted_date"]).toordinal() if item[1][0].get("posted_date") else 0), item[0])):
        first = group[0]
        if job_id in occupied_ids:
            counts["id_collision_held"] += 1
            note(first, occupied[job_id], "identity", "held", "id_collision_held")
            continue
        key = content_key(first)
        if key and key in content:
            counts["exact_content_held"] += 1
            note(first, content[key], "exact_content", "held", "exact_content_held")
            continue
        fp = factual_fingerprint(first)
        if fp in factual:
            counts["possible_factual_match_held"] += 1
            note(first, factual[fp], "factual", "held", "possible_factual_match_held")
            continue
        template_match=supplier_template_match(first)
        if template_match:
            score,matched=template_match
            counts['same_supplier_template_held']+=1
            note(first,matched,'similarity','held','same_supplier_template_held',round(score,6))
            continue
        flagged = flag_similarity(first)
        if flagged:
            matched, score, reason = flagged
            note(first, matched, "similarity", "review", reason, score)
            counts['similarity_review_held'] += 1
            continue
        if limit != "FULL" and len(accepted_ids) >= limit:
            counts["over_trial_cap"] += 1
            continue
        accepted_ids.add(job_id)
        if key:
            content[key] = {**first, "job_id": job_id}
        representative={**first,'job_id':job_id}
        factual[fp]=representative
        supplier_blocks[supplier_key(first)].append((representative,template(first)))
        for row in sorted(group, key=lambda r: (r["region"], r["category"])):
            new = deepcopy(row)
            new["job_id"] = job_id
            new.pop("selection_approved")
            new.pop("salary_hold")
            additions.append(new)
    counts["accepted_unique"] = len(accepted_ids)
    counts["accepted_placements"] = len(additions)
    return original + additions, dict(counts)

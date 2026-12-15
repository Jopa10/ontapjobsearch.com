"""Temporary preview-only composition contract. No I/O, network or database writes.

Consumes already selected, salary-cleared WhatJobs rows, NOT raw feed records.
No import from production publishing workflows. Baseline remains authoritative.
"""
from collections import Counter, defaultdict
from copy import deepcopy
from datetime import date
from hashlib import sha256
from urllib.parse import urlsplit

from external_sources.compose_northeast_admin import factual_fingerprint, normalise
from scripts.jobg8_family_discovery import content_dedupe_key

SOURCE = "WhatJobs"
MAX_BAD_ROWS = 15


def stable_id(provider_id):
    if not isinstance(provider_id, str) or not provider_id.strip():
        raise ValueError("missing provider identity")
    return "whatjobs-" + sha256(provider_id.strip().encode()).hexdigest()


def validate(row, active_scopes, as_of):
    if not isinstance(row, dict):
        raise ValueError("invalid row type")
    required = ("provider_id", "title", "company", "location", "region",
                "category", "description", "apply_url", "posted_date")
    if any(not isinstance(row.get(k), str) or not row[k].strip() for k in required):
        raise ValueError("missing required value")
    if row.get("source") != SOURCE:
        raise ValueError("unexpected source")
    if row.get("selection_approved") is not True or row.get("salary_hold") is not False:
        raise ValueError("not selector approved")
    if (row["region"], row["category"]) not in active_scopes:
        raise ValueError("unapproved scope")
    posted = date.fromisoformat(row["posted_date"])
    if not 0 <= (as_of - posted).days <= 5:
        raise ValueError("outside fresh window")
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


def compose_preview(baseline, selected, *, active_scopes, as_of, limit, source_healthy):
    """Return in-memory rows and aggregate receipt. Never modifies baseline.

    Trial policy: retain existing published source/ID/URL; hold exact or factual
    cross-source matches. Do not create public aliases or replace incumbents.
    Same source ID may have multiple approved scope placements, not conflicting
    core payloads. Cap applies to unique new IDs; ordering deterministic.
    """
    if not isinstance(limit, int) or isinstance(limit, bool) or limit < 0:
        raise ValueError("explicit nonnegative cap required")
    original = deepcopy(baseline)
    counts = Counter()
    if not source_healthy or not isinstance(selected, list):
        return original, {"source_isolated": 1, "accepted_unique": 0}
    by_id = defaultdict(list)
    for row in selected:
        try:
            validate(row, active_scopes, as_of)
        except (ValueError, TypeError, AttributeError):
            counts["invalid_or_unapproved"] += 1
            continue
        by_id[stable_id(row["provider_id"])].append(row)
    eligible = {}
    for job_id, group in by_id.items():
        # Every substantive field must agree across legitimate scope placements.
        core = lambda r: {k: v for k, v in r.items() if k not in ("region", "category")}
        if any(core(r) != core(group[0]) for r in group):
            counts["conflicting_source_id"] += len(group)
            continue
        unique = {}
        for row in group:
            unique[(row["region"], row["category"])] = row
        eligible[job_id] = list(unique.values())
    if counts["invalid_or_unapproved"] + counts["conflicting_source_id"] > MAX_BAD_ROWS:
        counts.update({"source_isolated": 1, "accepted_unique": 0})
        return original, dict(counts)
    occupied_ids = {r["job_id"] for r in original}
    factual = {fp for r in original if all(fp := factual_fingerprint(r))}
    content = {key for r in original if (key := content_key(r))}
    additions = []
    accepted_ids = set()
    for job_id, group in sorted(eligible.items(), key=lambda item: (-date.fromisoformat(item[1][0]["posted_date"]).toordinal(), item[0])):
        first = group[0]
        if job_id in occupied_ids:
            counts["id_collision_held"] += 1
            continue
        key = content_key(first)
        if key and key in content:
            counts["exact_content_held"] += 1
            continue
        fp = factual_fingerprint(first)
        if fp in factual:
            counts["possible_factual_match_held"] += 1
            continue
        if len(accepted_ids) >= limit:
            counts["over_trial_cap"] += 1
            continue
        accepted_ids.add(job_id)
        if key:
            content.add(key)
        # Keep distinct source IDs with same factual headline only if content
        # differs; factual blocks against incumbents stay conservative.
        for row in sorted(group, key=lambda r: (r["region"], r["category"])):
            new = deepcopy(row)
            new["job_id"] = job_id
            new.pop("selection_approved")
            new.pop("salary_hold")
            additions.append(new)
    counts["accepted_unique"] = len(accepted_ids)
    counts["accepted_placements"] = len(additions)
    return original + additions, dict(counts)

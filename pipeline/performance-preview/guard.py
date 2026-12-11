"""Conservative, side-effect-free JobG8 review no-op candidate for preview.

A production caller must independently validate the exact archived feed bytes,
capture the first successful run's receipt atomically, and evaluate while
holding the publication lock. Missing or invalid evidence means full rebuild.
"""
import hashlib
import json
import re
import subprocess
from pathlib import Path

MASTER = "pipeline/reviews/daily/ontap-daily-review.md"
HEX = re.compile(r"[0-9a-f]{64}")
FAMILIES = {"admin": "output-admin-service", "support": "output-support-worker"}

def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()

def inventory(root, artifact=False):
    result = {}
    for group, directory in FAMILIES.items():
        folder = root / (group if artifact else "pipeline/" + directory)
        paths = sorted(folder.glob("*.json"))
        if not paths:
            raise ValueError(f"Missing inventory {group}")
        for path in paths:
            rows = json.loads(path.read_text(encoding="utf-8-sig"))
            if not isinstance(rows, list) or any(not isinstance(r, dict) or not str(r.get("job_id") or "").strip() or not r.get("source") for r in rows):
                raise ValueError(f"Invalid vacancy payload {path.name}")
            result[group + "/" + path.name] = rows
    return result

def state(root):
    # Fingerprint the entire committed checkout, excluding only the master
    # review surface that is independently parsed and validated.
    def git(*args):
        return subprocess.check_output(["git", "-C", str(root), *args])
    changes = git("status", "--porcelain=v1", "--untracked-files=all", "-z").split(b"\0")
    if any(change for change in changes if change):
        raise ValueError("Working tree is not clean")
    entries = git("ls-tree", "-r", "-z", "HEAD").split(b"\0")
    relevant = []
    for entry in entries:
        if not entry:
            continue
        meta, path = entry.split(b"\t", 1)
        if path.decode() != MASTER:
            relevant.append((path.decode(), meta.decode()))
    return digest(relevant)

def receipt(date, archive_sha, source_run, tree_digest, rows):
    return {"date": date, "archive_sha": archive_sha, "source_run": source_run,
            "tree_digest": tree_digest, "output_digest": digest(rows),
            "scope_count": len(rows)}

def evaluate(expected, current, plan, rows):
    """Return (may_skip, reason). All malformed evidence fails closed."""
    try:
        required = {"date", "archive_sha", "source_run", "tree_digest", "output_digest", "scope_count"}
        if set(expected) != required or set(current) != required:
            return False, "receipt incomplete"
        if expected != current:
            return False, "input, source run, tracked state or output changed"
        if any(not isinstance(expected[k], str) or not HEX.fullmatch(expected[k]) for k in ("archive_sha", "tree_digest", "output_digest")):
            return False, "invalid digest"
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", expected["date"]) or not str(expected["source_run"]).isdigit():
            return False, "invalid source identity"
        if not rows or len(rows) != expected["scope_count"] or digest(rows) != expected["output_digest"]:
            return False, "output manifest mismatch"
        if plan["review_date"] != expected["date"] or plan["unresolved_policy"] != "withhold":
            return False, "review date or policy changed"
        if any(type(plan[k]) is not int or plan[k] != 0 for k in ("actions", "selected", "excluded", "quarantined", "unapplied")):
            return False, "review action or unresolved routing requires rebuild"
        if any(plan[k] != [] for k in ("quarantined_jobs", "unapplied_jobs", "isolated_sources")):
            return False, "review routing not clean"
        withheld = plan["withheld_jobs"]
        if not isinstance(withheld, list) or type(plan["withheld"]) is not int or type(plan["review_items"]) is not int or plan["withheld"] != len(withheld) or plan["review_items"] != len(withheld):
            return False, "review accounting incomplete"
        publishers = [p for p in plan["publish"] if p["source"] == "jobg8"]
        if len(publishers) != 1 or publishers[0]["workflow"] != "apply-jobg8-review-decisions.yml":
            return False, "JobG8 source not eligible"
        if any(w["source"] != "jobg8" or not isinstance(w["source_job_id"], str) or not w["source_job_id"].strip() for w in withheld):
            return False, "other-source holds or incomplete withheld identity"
        held = {w["source_job_id"] for w in withheld}
        selected = {str(j["job_id"]) for jobs in rows.values() for j in jobs if j["source"] == "JobG8"}
        if held & selected:
            return False, "withheld JobG8 vacancy present in inventory"
        return True, "unchanged validated source/state/output; all unresolved JobG8 jobs absent"
    except (KeyError, TypeError, ValueError, AttributeError):
        return False, "malformed evidence"

if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument("--first", type=Path, required=True)
    p.add_argument("--review", type=Path, required=True)
    p.add_argument("--artifact", type=Path, required=True)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--plan", type=Path, required=True)
    a = p.parse_args()
    s = json.loads(a.source.read_text())
    sha = "4902f359d328329a9ce9c0f1b03aabeba5a85e0cf91cc366fa30f35f8dc32046"
    assert s["archiveDate"] == "2026-12-11" and s["archiveSha256"] == sha
    assert str(s["productionOutputRunId"]) == "48681945028"
    assert s["productionAppCommitSha"] == "c5911a3192f68ec5677e0b3e066dd10804bd1131"
    assert s["archiveKey"] == "jobg8/raw/2026-12-11.zip"
    old = inventory(a.artifact, artifact=True)
    new = inventory(a.review)
    assert old == inventory(a.first), "original artifact does not match original committed outputs"
    expected = receipt("2026-12-11", sha, "48681945028", state(a.first), old)
    # Historical replay only: the original archive digest is pinned from the
    # successful first-run artifact. This does NOT independently read S3 today.
    current = receipt("2026-12-11", sha, "48681945028", state(a.review), new)
    plan = json.loads(a.plan.read_text())
    allowed, reason = evaluate(expected, current, plan, new)
    print(f"Friday candidate: {allowed}; {reason}; {len(new)} scopes; {plan['withheld']} held review items")
    if not allowed:
        import csv
        from collections import Counter
        held = {w["source_job_id"] for w in plan["withheld_jobs"] if w["source"] == "jobg8"}
        matches = {}
        for scope, jobs in new.items():
            for job in jobs:
                if job["source"] == "JobG8" and str(job["job_id"]) in held:
                    matches.setdefault(str(job["job_id"]), []).append(scope)
        print(f"DIAGNOSTIC: {len(matches)} unique held IDs present in {sum(map(len,matches.values()))} inventory rows")
        for filename in ("decision-report-admin-service.csv", "decision-report-support-worker.csv"):
            path = a.review / "pipeline/reports-daily" / filename
            with path.open(encoding="utf-8-sig", newline="") as handle:
                records = [r for r in csv.DictReader(handle) if r.get("job_id") in matches]
            keys = ("decision", "selector_outcome", "selection_status", "manual_override", "manual_select")
            print(filename, "status combinations:", dict(Counter(tuple(r.get(k,"") for k in keys) for r in records)))
            for jid in sorted(matches)[:15]:
                print("DIAGNOSTIC", jid, "scopes:", matches[jid], "decision rows:", [{k:r.get(k,"") for k in ("region","title","reason",*keys)} for r in records if r.get("job_id")==jid])
        for filename in ("service-admin-review.csv","support-worker-review.csv"):
            with (a.review/"pipeline/reviews/jobg8"/filename).open(encoding="utf-8-sig",newline="") as handle:
                records=[r for r in csv.DictReader(handle) if r.get("job_id") in matches]
            print(filename, "review states:", dict(Counter(r["decision"] for r in records)))
        raise SystemExit("Guard refused Friday fixture; do not enable skip")

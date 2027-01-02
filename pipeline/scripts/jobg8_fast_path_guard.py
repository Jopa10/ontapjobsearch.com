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
# Exactly these files are generated reports, not JobG8 selection inputs.
# The master review is independently rebuilt and checked by evaluate().
REPORT_ONLY = frozenset({
    MASTER,
    "pipeline/reports-daily/decision-report-whatjobs.csv",
    "pipeline/reports-daily/decision-report-whatjobs-summary.json",
})
NHS_REVIEW_EXPORT = "pipeline/reviews/external/nhs-jobs-review.csv"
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

def state(root, *, recompose_external=False):
    # Strict reuse still fingerprints every selection input, all inventory,
    # and external review decisions. Only the archive-backed reuse path may
    # ignore the NHS review export: that path must recompose external sources.
    ignored = REPORT_ONLY | ({NHS_REVIEW_EXPORT} if recompose_external else set())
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
        if path.decode() not in ignored:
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


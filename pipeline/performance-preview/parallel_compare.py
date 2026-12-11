"""Compare exact JobG8 payloads/order and decision artifacts; external feeds not replayed."""
import csv
import json
import sys
from pathlib import Path

def load(path):
    if path.suffix == ".json":
        return json.loads(path.read_text(encoding="utf-8-sig"))
    if path.suffix == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as f:
            return list(csv.DictReader(f))
    return path.read_text(encoding="utf-8-sig")

def collect(root):
    result={}
    for folder in ("output-admin-service","output-support-worker"):
        for path in sorted((root/folder).glob("*.json")):
            rows=load(path)
            if not isinstance(rows,list):
                raise ValueError(str(path))
            result[str(path.relative_to(root))]=[r for r in rows if r.get("source")=="JobG8"]
    return result

reference, selected=map(Path,sys.argv[1:])
a,b=collect(reference),collect(selected)
if not a or a.keys()!=b.keys():
    raise SystemExit(f"Scope mismatch: expected {len(a)}, found {len(b)}")
bad=[]
for key in a:
    if a[key]!=b[key]:
        ids=lambda rows:[r.get("job_id") for r in rows]
        ai,bi=ids(a[key]),ids(b[key])
        bad.append((key,len(ai),len(bi),ai==bi))
if bad:
    print("Mismatches (scope, original count, replay count, same ordered IDs):",bad[:25])
    raise SystemExit(f"FAIL: {len(bad)} JobG8 scope payloads differ; investigate external composition or selector differences.")
print(f"PASS: {len(a)} exact JobG8 scope files, {sum(map(len,a.values()))} ordered JobG8 rows, {len({r['job_id'] for rows in a.values() for r in rows})} unique IDs")
files=[f"reviews/jobg8/{name}" for name in ("service-admin-review.csv","service-admin-review.md","support-worker-review.csv","support-worker-review.md","jobg8-exclusion-list.md")]
files += [f"reports-daily/{kind}-{family}.csv" for kind in ("decision-report","validation-report","selection-summary-report") for family in ("admin-service","support-worker")]
for path in files:
    if load(reference/path)!=load(selected/path):
        raise SystemExit(f"FAIL: review or decision artifact differs: {path}")
    print("PASS:",path)

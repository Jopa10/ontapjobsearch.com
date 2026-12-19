#!/usr/bin/env bash
# Persist only the verified WhatJobs report; never touch published job data.
set -euo pipefail
report_dir="${1:?report directory required}"
target_ref="${2:-main}"
report_dir="$(cd "$report_dir" && pwd)"
csv="decision-report-whatjobs.csv"
summary="decision-report-whatjobs-summary.json"
python - "$report_dir" <<'PY'
import csv, datetime, hashlib, json, pathlib, sys
from zoneinfo import ZoneInfo
p=pathlib.Path(sys.argv[1])
s=json.loads((p/'decision-report-whatjobs-summary.json').read_text())
assert s['date']==datetime.datetime.now(ZoneInfo('Europe/London')).date().isoformat(), 'Stale report'
f=p/'decision-report-whatjobs.csv'
assert hashlib.sha256(f.read_bytes()).hexdigest()==s['sha256'], 'Report checksum mismatch'
with f.open(encoding='utf-8-sig',newline='') as h:
    rows=csv.DictReader(h)
    assert {'source_row','selection_outcome','selection_reason','trial_status'}<=set(rows.fieldnames or [])
    count=0; selected=0; capped=0; ids=set()
    for row in rows:
        count+=1
        selected+=row['selection_outcome']=='Selected'
        capped+=row['trial_status']=='Within cap'
        ids.add(row['source_row'])
    assert count==s['raw_count']==len(ids)
    assert selected==s['qualified_count'] and capped==s['within_cap_count']
PY
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
for attempt in 1 2 3; do
  git fetch --depth=1 origin "refs/heads/$target_ref"
  git reset --hard FETCH_HEAD
  mkdir -p pipeline/reports-daily
  cp "$report_dir/$csv" "$report_dir/$summary" pipeline/reports-daily/
  git add -- "pipeline/reports-daily/$csv" "pipeline/reports-daily/$summary"
  if git diff --cached --quiet; then
    echo "WhatJobs decision report already current"
    exit 0
  fi
  while IFS= read -r path; do
    case "$path" in
      "pipeline/reports-daily/$csv"|"pipeline/reports-daily/$summary") ;;
      *) echo "::error::Unexpected staged path: $path"; exit 1 ;;
    esac
  done < <(git diff --cached --name-only)
  git commit -m "Refresh daily WhatJobs decision report"
  if git push origin "HEAD:refs/heads/$target_ref"; then
    exit 0
  fi
  echo "::warning::Report commit push raced or failed (attempt $attempt)"
  sleep 2
done
echo "::error::Could not commit WhatJobs report; the workflow artifact remains available"
exit 1

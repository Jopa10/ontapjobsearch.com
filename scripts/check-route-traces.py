"""Diagnose runtime file traces; ensure publication-only data is not bundled."""
from collections import defaultdict
import json
from pathlib import Path

root = Path.cwd()
traces = list((root / ".next/server/app").rglob("*.nft.json"))
if not traces:
    raise SystemExit("No Next.js app route traces found")
allowed_pipeline = {"config", "registers", "city_pages"}
history = "pipeline/reports-daily/published-job-first-seen-history.csv"
violations = set()
sizes = []
for trace in traces:
    paths = {(trace.parent / item).resolve() for item in json.loads(trace.read_text())["files"]}
    total = 0
    groups = defaultdict(int)
    for file in paths:
        if not file.is_file():
            continue
        try:
            relative = file.relative_to(root)
        except ValueError:
            continue
        parts = relative.parts
        size = file.stat().st_size
        total += size
        group = "/".join(parts[:2]) if len(parts) > 1 else parts[0]
        groups[group] += size
        if parts[0] == "pipeline" and len(parts) > 1 and parts[1] not in allowed_pipeline and relative.as_posix() != history:
            violations.add(relative.as_posix())
    sizes.append((total, trace.relative_to(root).as_posix(), groups))
for total, name, groups in sorted(sizes, reverse=True)[:8]:
    print(f"{total / 1_000_000:.2f} MB {name}")
    print("  largest groups:", ", ".join(f"{name}={size / 1_000_000:.2f}MB" for name, size in sorted(groups.items(), key=lambda item: item[1], reverse=True)[:6]))
if violations:
    raise SystemExit("Publication-only files still traced: " + ", ".join(sorted(violations)[:20]))

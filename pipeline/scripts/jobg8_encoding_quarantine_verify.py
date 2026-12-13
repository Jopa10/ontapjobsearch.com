"""Check that no withheld JobG8 vacancy leaked into a selection family."""
import argparse
import csv
import json
from pathlib import Path

def verify(audit: Path, outputs: list[Path]) -> None:
    with audit.open(encoding="utf-8", newline="") as f:
        ids = {row["job_id"] for row in csv.DictReader(f)}
    for directory in outputs:
        for file in directory.glob("*.json"):
            rows = json.loads(file.read_text(encoding="utf-8-sig"))
            leaked = {str(row.get("job_id")) for row in rows
                      if row.get("source") == "JobG8"} & ids
            if leaked:
                raise ValueError(f"Encoding quarantine leaked into {file.name}: {sorted(leaked)}")
    print(f"Verified {len(ids)} encoding-quarantined IDs absent from all selection families")

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--audit", type=Path, required=True)
    p.add_argument("--output", type=Path, action="append", required=True)
    a = p.parse_args()
    verify(a.audit, a.output)

if __name__ == "__main__":
    main()

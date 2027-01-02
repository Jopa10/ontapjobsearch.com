"""Isolate optional supplier composition failures without exposing partial writes."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

OUTPUT = Path("output-admin-service")
NHS_REVIEW = tuple(Path("reviews/external") / name for name in (
    "nhs-jobs-review.csv", "nhs-jobs-summary.md", "nhs-jobs-decisions.csv"))
STAGES = {
    "northeast": ("external_sources.compose_northeast_admin", {"NEJobs", "VONNE"}),
    "west-yorkshire": ("external_sources.compose_west_yorkshire_admin", {"Teaching Vacancies"}),
    "teaching": ("external_sources.compose_teaching_vacancies_regional", {"Teaching Vacancies"}),
    "nhs": ("external_sources.compose_nhs_admin_daily", {"NHS Jobs"}),
}


def snapshot() -> dict[Path, bytes]:
    paths = sorted(OUTPUT.glob("*.json"))
    if not paths:
        raise ValueError("no current output scopes")
    return {p: p.read_bytes() for p in paths}


def validate(before: dict[Path, bytes], after: dict[Path, bytes], sources: set[str]) -> None:
    if before.keys() != after.keys():
        raise ValueError("optional supplier changed the scope set")
    for path, old in before.items():
        a, b = json.loads(old), json.loads(after[path])
        for rows in (a, b):
            if not isinstance(rows, list) or any(
                not isinstance(row, dict) or not row.get("job_id") or not row.get("source")
                for row in rows
            ):
                raise ValueError("invalid scope row")
        if [r for r in a if r["source"] not in sources] != [r for r in b if r["source"] not in sources]:
            raise ValueError("optional supplier changed unrelated inventory")
        ids = [str(r["job_id"]) for r in b]
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate scope identity")


def restore(path: Path, data: bytes | None) -> None:
    if data is None:
        path.unlink(missing_ok=True)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        temp = Path(f.name)
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    try:
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def run_stage(stage: str, fallback: Path | None = None) -> bool:
    module, sources = STAGES[stage]
    before = snapshot()
    # Validate the protected base first; a corrupt primary is not optional.
    validate(before, before, set())
    reviews = {p: p.read_bytes() if p.exists() else None for p in NHS_REVIEW} if stage == "nhs" else {}
    args = [sys.executable, "-m", module, "--write"]
    if stage == "northeast":
        args.append("--isolate-sources")
    if stage == "nhs" and fallback:
        args += ["--fallback-output-dir", str(fallback)]
    try:
        subprocess.run(args, check=True)
        validate(before, snapshot(), sources)
        return True
    except (OSError, ValueError, TypeError, subprocess.SubprocessError) as exc:
        # Restore exact bytes, including review ledger and any lost scopes.
        for path in OUTPUT.glob("*.json"):
            if path not in before:
                path.unlink()
        for path, data in {**before, **reviews}.items():
            restore(path, data)
        if snapshot() != before:
            raise RuntimeError("supplier rollback failed; publication unsafe") from exc
        print(f"::warning::Optional supplier {stage} isolated ({type(exc).__name__}); unchanged verified base restored")
        return False


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=STAGES)
    parser.add_argument("--fallback-output-dir", type=Path)
    args = parser.parse_args()
    run_stage(args.stage, args.fallback_output_dir)


if __name__ == "__main__":
    main()

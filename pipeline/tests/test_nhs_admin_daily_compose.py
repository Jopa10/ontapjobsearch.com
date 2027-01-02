from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import pytest

from external_sources import nhs_admin_service as nhs
from external_sources.compose_nhs_admin_daily import retain_last_approved_nhs, verify_composition


def write_rows(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows), encoding="utf-8")


def base_job(job_id: str) -> dict[str, object]:
    return {
        "job_id": job_id,
        "source": "JobG8",
        "title": "Administrator",
        "apply_url": "https://example.test/base",
        "description": "Base description",
    }


def nhs_job(job_id: str) -> dict[str, object]:
    return {
        "job_id": job_id,
        "source": nhs.SOURCE,
        "title": "Administrator",
        "apply_url": "https://example.test/nhs",
        "description": "NHS description",
    }


def test_verify_composition_accepts_preserved_base_and_20_percent_cap(tmp_path: Path) -> None:
    current = tmp_path / "current"
    composed = tmp_path / "composed"
    base = [base_job(f"base-{n}") for n in range(4)]
    write_rows(current / "north-east-admin-service.json", base)
    write_rows(composed / "north-east-admin-service.json", base + [nhs_job("nhs-1")])

    result = verify_composition(current, composed)

    assert result == {"files": 1, "nhs_accepted": 1, "combined_rows": 5}


def test_verify_composition_rejects_non_nhs_changes(tmp_path: Path) -> None:
    current = tmp_path / "current"
    composed = tmp_path / "composed"
    write_rows(current / "north-east-admin-service.json", [base_job("base-1")])
    write_rows(composed / "north-east-admin-service.json", [base_job("different")])

    with pytest.raises(RuntimeError, match="non-NHS rows changed"):
        verify_composition(current, composed)


def test_verify_composition_rejects_cap_breach(tmp_path: Path) -> None:
    current = tmp_path / "current"
    composed = tmp_path / "composed"
    base = [base_job(f"base-{n}") for n in range(3)]
    write_rows(current / "north-east-admin-service.json", base)
    write_rows(composed / "north-east-admin-service.json", base + [nhs_job("nhs-1")])

    with pytest.raises(RuntimeError, match="cap breached"):
        verify_composition(current, composed)


def test_verify_composition_rejects_missing_nhs_description(tmp_path: Path) -> None:
    current = tmp_path / "current"
    composed = tmp_path / "composed"
    base = [base_job(f"base-{n}") for n in range(4)]
    missing = nhs_job("nhs-1")
    missing["description"] = ""
    write_rows(current / "north-east-admin-service.json", base)
    write_rows(composed / "north-east-admin-service.json", base + [missing])

    with pytest.raises(RuntimeError, match="no description"):
        verify_composition(current, composed)


def test_unavailable_source_retains_last_approved_nhs_against_fresh_base(
    tmp_path: Path,
) -> None:
    current = tmp_path / "current"
    approved = tmp_path / "approved"
    path = "north-east-admin-service.json"
    fresh_base = [
        {**base_job(f"base-{n}"), "region": "North East"}
        for n in range(4)
    ]
    retained = {
        **nhs_job("nhs-1"),
        "company": "Example NHS Trust",
        "region": "North East",
        "hc_tier": "A",
        "switchability": "OPEN_SWITCH",
    }
    write_rows(current / path, fresh_base)
    write_rows(approved / path, [base_job("old-base"), retained])

    result = retain_last_approved_nhs(
        output_dir=current,
        approved_output_dir=approved,
        today=date(2026, 9, 17),
        write=True,
    )

    output = json.loads((current / path).read_text(encoding="utf-8"))
    assert [row["job_id"] for row in output] == [
        "base-0", "base-1", "base-2", "base-3", "nhs-1"
    ]
    assert result["source_status"] == "ISOLATED_RETAINED_LAST_APPROVED"
    assert result["retained_nhs_jobs"] == 1


def test_daily_workflows_snapshot_and_supply_approved_nhs_fallback() -> None:
    root = Path(__file__).parents[2]
    for relative in (
        ".github/workflows/run-full-jobg8-daily-process.yml",
        ".github/workflows/apply-jobg8-review-decisions.yml",
    ):
        workflow = (root / relative).read_text(encoding="utf-8")
        snapshot = workflow.index("Snapshot last approved NHS state")
        rebuild = workflow.index("python -m scripts.service_admin_pipeline_north_yorkshire")
        fallback = workflow.index('--fallback-output-dir "$RUNNER_TEMP/approved-admin-service"')
        assert snapshot < rebuild < fallback


def test_jobg8_review_apply_recomposes_nhs_before_committing() -> None:
    workflow = (
        Path(__file__).parents[2] / ".github/workflows/apply-jobg8-review-decisions.yml"
    ).read_text(encoding="utf-8")

    service_admin = workflow.index("python -m scripts.service_admin_pipeline_north_yorkshire")
    nhs_compose = workflow.index("python -m scripts.isolated_external_composition nhs")
    commit = workflow.index("- name: Commit applied review decisions")

    assert service_admin < nhs_compose < commit
    for path in (
        "pipeline/reviews/external/nhs-jobs-review.csv",
        "pipeline/reviews/external/nhs-jobs-summary.md",
        "pipeline/reviews/external/nhs-jobs-decisions.csv",
    ):
        assert path in workflow


def test_all_nhs_and_jobg8_writers_share_non_cancelling_queue() -> None:
    """Regression for 15 Dec: standalone NHS review raced JobG8's commit."""
    import re

    root = Path(__file__).parents[2] / ".github/workflows"
    writers = (
        "run-full-jobg8-daily-process.yml",
        "apply-jobg8-review-decisions.yml",
        "refresh-nhs-admin-service-review.yml",
        "publish-reviewed-nhs-admin-service.yml",
    )
    for name in writers:
        workflow = (root / name).read_text(encoding="utf-8")
        # Require the lock at workflow level, not on only one job or step.
        block = re.search(r"(?m)^concurrency:\n((?:[ \t]+[^\n]*\n)+)", workflow)
        assert block, name
        settings = dict(
            line.strip().split(": ", 1)
            for line in block.group(1).splitlines()
            if line.strip() and not line.lstrip().startswith("#")
        )
        assert settings == {
            "group": "jobg8-daily",
            "cancel-in-progress": "false",
            "queue": "max",
        }, name
    for name in writers[:2]:
        workflow = (root / name).read_text(encoding="utf-8")
        assert "scripts.isolated_external_composition nhs" in workflow
        assert '--fallback-output-dir "$RUNNER_TEMP/approved-admin-service"' in workflow

"""Reconcile only independently verified, final Accountant-guard removals."""
import json


def verified_guard_removals(source_path, live_ids):
    """Return absent JobG8 IDs whose original selected rows fail the final guard."""
    from .jobg8_title_policy import is_jobg8_accountant_title

    if not source_path.is_file():
        return []
    rows = json.loads(source_path.read_text(encoding="utf-8-sig"))
    assert isinstance(rows, list), "Invalid selected inventory"
    return sorted({
        row["job_id"] for row in rows
        if isinstance(row, dict) and row.get("source") == "JobG8"
        and isinstance(row.get("job_id"), str) and row["job_id"]
        and row["job_id"] not in live_ids and is_jobg8_accountant_title(row)
    })


def reconcile_primary(primary, actual, verified_removals):
    """Keep exact scope membership and order, excluding only proven removals."""
    assert primary.keys() == actual.keys(), "Current publisher JobG8 scopes changed"
    removed = {}
    for scope, expected in primary.items():
        approved = set(verified_removals.get(scope, ()))
        final = [jid for jid in expected if jid not in approved]
        assert actual[scope] == final, f"Unexplained JobG8 scope inventory change: {scope}"
        if final != expected:
            removed[scope] = [jid for jid in expected if jid in approved]
    return removed

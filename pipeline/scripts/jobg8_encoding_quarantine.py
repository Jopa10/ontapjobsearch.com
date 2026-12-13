"""Withhold malformed JobG8 rows from all selectors for this feed only."""
from __future__ import annotations

import argparse
import csv
import os
from pathlib import Path

from openpyxl import Workbook, load_workbook

from . import service_admin_pipeline_core as core
from .jobg8_xml_adapter import _stamp_workbook_core_timestamp

BAD_MARKERS = ("Â£", "Â", "â€“", "â€”", "â€", "Ã", "â?", "�", "“¢", '"¢')
FIELDS = (
    "title", "advertiser_name", "advertiser_type", "employment_type",
    "area", "location", "apply_url", "description", "salary_period",
)

def affected_fields(row: dict) -> list[str]:
    bad = []
    for field in FIELDS:
        value = row.get(core.COL[field])
        if not isinstance(value, str) or not any(m in value for m in BAD_MARKERS):
            continue
        cleaned = core.clean_description(value) if field == "description" else core.fix_encoding(value)
        if any(m in cleaned for m in BAD_MARKERS):
            bad.append(field)
    return bad

def quarantine(workbook: Path, original: Path, audit: Path) -> int:
    """Keep the validated workbook intact outside input while selectors run."""
    if original.exists():
        raise RuntimeError("Raw workbook backup already exists")
    source = load_workbook(workbook, read_only=True, data_only=True)
    try:
        if len(source.sheetnames) != 1:
            raise ValueError("Unexpected JobG8 workbook structure")
        sheet = source.active
        rows = sheet.iter_rows(values_only=True)
        headers = tuple(next(rows))
        id_col = core.COL["job_id"]
        if not {id_col, core.COL["title"], core.COL["advertiser_name"]}.issubset(headers):
            raise ValueError("Missing expected JobG8 text fields")
        bad: dict[str, set[str]] = {}
        total = 0
        for values in rows:
            total += 1
            record = dict(zip(headers, values))
            fields = affected_fields(record)
            if fields:
                job_id = str(record.get(id_col) or "").strip()
                if not job_id:
                    raise ValueError("Malformed vacancy lacks an ID")
                bad.setdefault(job_id, set()).update(fields)
        # A widespread supplier encoding problem is a feed failure, not an
        # isolated advert problem. Never allow a mass silent inventory loss.
        if len(bad) > 100 or (len(bad) > 1 and len(bad) * 100 > total):
            raise ValueError(f"Systemic encoding failure: {len(bad)} IDs / {total} rows")
        excluded = 0
        if bad:
            stamp = source.properties.modified
            if stamp is None:
                raise ValueError("Missing source feed timestamp")
            filtered = workbook.with_name(".jobg8-encoding-filtered.xlsx")
            result = Workbook(write_only=True)
            result.properties.created = stamp
            result.properties.modified = stamp
            dest = result.create_sheet(sheet.title)
            dest.append(headers)
            id_index = headers.index(id_col)
            try:
                for values in sheet.iter_rows(min_row=2, values_only=True):
                    if str(values[id_index] or "").strip() in bad:
                        excluded += 1
                    else:
                        dest.append(values)
                result.save(filtered)
                _stamp_workbook_core_timestamp(filtered, stamp)
                if excluded > 100 or (excluded > 1 and excluded * 100 > total):
                    raise ValueError(f"Systemic encoding failure: {excluded} affected rows / {total}")
                original.parent.mkdir(parents=True, exist_ok=True)
                os.replace(workbook, original)
                try:
                    os.replace(filtered, workbook)
                except BaseException:
                    os.replace(original, workbook)
                    raise
            finally:
                filtered.unlink(missing_ok=True)
        audit.parent.mkdir(parents=True, exist_ok=True)
        with audit.open("w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(("job_id", "fields", "decision"))
            for job_id, fields in sorted(bad.items()):
                writer.writerow((job_id, ";".join(sorted(fields)), "WITHHELD_ENCODING"))
                print(f"WITHHELD_ENCODING {job_id}: {','.join(sorted(fields))}")
        print(f"Encoding quarantine: {len(bad)} unique IDs / {excluded} rows withheld; {total-excluded} rows available to selectors")
        return excluded
    finally:
        source.close()

def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--workbook", type=Path, required=True)
    p.add_argument("--original", type=Path, required=True)
    p.add_argument("--audit", type=Path, required=True)
    a = p.parse_args()
    quarantine(a.workbook, a.original, a.audit)

if __name__ == "__main__":
    main()

"""Read-only Friday preview comparisons. No production calls or writes."""
import argparse
import csv
import json
from pathlib import Path

def load(path):
    if path.suffix == '.json':
        return json.loads(path.read_text(encoding='utf-8-sig'))
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))

def compare_inventory(first, second):
    left = {p.relative_to(first): p for p in first.rglob('*.json')}
    right = {p.relative_to(second): p for p in second.rglob('*.json')}
    if not left or set(left) != set(right):
        raise SystemExit(f'Scope mismatch: {len(left)} vs {len(right)}; missing={sorted(set(left)-set(right))}; extra={sorted(set(right)-set(left))}')
    errors = []
    rows = 0
    for name in sorted(left):
        a, b = load(left[name]), load(right[name])
        if not isinstance(a, list) or not isinstance(b, list):
            raise SystemExit(f'Unexpected inventory structure: {name}')
        rows += len(a)
        if a != b:
            errors.append(str(name))
    if errors:
        raise SystemExit(f'Full payload or ordered inventory differs in {len(errors)} scopes: {errors}')
    print(f'PASS: {len(left)} exact scope files, {rows} ordered rows; all payload fields match.')

def compare_reports(first, second, files):
    for name in files:
        a, b = load(first / name), load(second / name)
        if a != b:
            raise SystemExit(f'FAIL: report differs: {name}. Keep dependency or investigate before any parallel change.')
        if name == 'daily-family-coverage.csv':
            assert len(a) == 624
            assert len({(x['region'],x['family']) for x in a}) == 624
            assert {x['feed_date'] for x in a} == {'2026-12-11'}
        print(f'PASS: exact structured report {name}')

if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('mode', choices=['inventory','reports'])
    p.add_argument('first', type=Path)
    p.add_argument('second', type=Path)
    p.add_argument('files', nargs='*')
    a = p.parse_args()
    if a.mode == 'inventory':
        compare_inventory(a.first, a.second)
    else:
        if not a.files:
            p.error('report filenames required')
        compare_reports(a.first, a.second, a.files)

"""Resolve the overview source from the live site's version, never from latest main."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import time
import urllib.request

VERSION_URL = 'https://www.ontapjobsearch.com/api/deployment-version'


def live_sha() -> str:
    request = urllib.request.Request(VERSION_URL, headers={'Cache-Control': 'no-cache'})
    with urllib.request.urlopen(request, timeout=30) as response:
        sha = json.load(response).get('version', '')
    if not isinstance(sha, str) or not re.fullmatch(r'[0-9a-f]{40}', sha):
        raise RuntimeError('Production did not return a valid source commit SHA.')
    return sha


def resolve(receipt: Path | None = None, expected: str | None = None) -> str:
    sha = live_sha()
    if receipt is not None and receipt.read_text().strip() != sha:
        raise RuntimeError('Deployment receipt no longer matches live production.')
    if expected is not None and expected != sha:
        raise RuntimeError('Production changed while the overview was being built; retry against the new live commit.')
    subprocess.run(['git', 'merge-base', '--is-ancestor', sha, 'origin/main'], check=True)
    return sha


def needs_rebuild(sha: str, report: Path) -> bool:
    return not report.exists() or f'Production source commit: `{sha}`' not in report.read_text(encoding='utf-8')


ANALYTICAL_SOURCE = 'pipeline/reports-daily/jobg8-analytical-source.json'


def read_analytical_source() -> tuple[str, str] | None:
    """Read the receipt from one immutable main revision."""
    subprocess.run(['git', 'fetch', 'origin', 'main', '--quiet'], check=True, timeout=30)
    revision = subprocess.check_output(['git', 'rev-parse', 'origin/main'], text=True).strip()
    result = subprocess.run(['git', 'show', f'{revision}:{ANALYTICAL_SOURCE}'],
                            capture_output=True, text=True)
    if result.returncode:
        return None
    return revision, result.stdout


def wait_for_analytical_source(date: str, run_id: str, output: Path,
                               attempts: int = 41, interval: int = 15) -> str:
    """Wait only in the post-publication report; never accept a different feed."""
    for attempt in range(attempts):
        candidate = read_analytical_source()
        if candidate is not None:
            revision, content = candidate
            receipt = json.loads(content)
            if receipt.get('date') == date and receipt.get('run_id') == run_id:
                if not re.fullmatch(r'[1-9][0-9]*', str(receipt.get('attempt', ''))):
                    raise RuntimeError('Current analytical receipt has an invalid attempt.')
                output.write_text(content, encoding='utf-8')
                return revision
        if attempt + 1 < attempts:
            print('Waiting for the exact current JobG8 analytical receipt.', file=sys.stderr)
            time.sleep(interval)
    raise RuntimeError('Current analytical reports not ready after bounded wait; reporting recovery may retry.')


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--receipt', type=Path)
    parser.add_argument('--check-sha')
    parser.add_argument('--report', type=Path, default=Path('pipeline/reports-daily/daily-region-overview.md'))
    parser.add_argument('--output', type=Path)
    parser.add_argument('--wait-analytics', nargs=3, metavar=('DATE', 'RUN_ID', 'RECEIPT'))
    args = parser.parse_args()
    if args.wait_analytics:
        date, run_id, receipt = args.wait_analytics
        print(wait_for_analytical_source(date, run_id, Path(receipt)))
        return
    sha = resolve(args.receipt, args.check_sha)
    output = f'sha={sha}\nrebuild={str(needs_rebuild(sha, args.report)).lower()}\n'
    if args.output:
        with args.output.open('a', encoding='utf-8') as handle:
            handle.write(output)
    print(output, end='')


if __name__ == '__main__':
    main()

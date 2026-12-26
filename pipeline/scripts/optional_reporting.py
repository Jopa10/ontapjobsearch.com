"""Diagnostic exports cannot decide vacancy eligibility or publication."""
from contextlib import contextmanager
import os
from pathlib import Path
import tempfile


@contextmanager
def atomic_report_file(path: Path, *, encoding: str, newline=None):
    """Only replace the previous completed report after all bytes were written."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        mode="w", encoding=encoding, newline=newline,
        dir=path.parent, prefix=f".{path.name}.", suffix=".tmp", delete=False,
    ) as handle:
        temp = Path(handle.name)
        try:
            yield handle
            handle.flush()
            handle.close()
            os.replace(temp, path)
        finally:
            temp.unlink(missing_ok=True)


def optional_report(name, writer, *args, **kwargs):
    """Isolate only the diagnostic write; leave operational validation outside."""
    try:
        writer(*args, **kwargs)
    except Exception as exc:
        print(f"::warning title=Optional report failed::{name}: {type(exc).__name__}; prior complete report retained.", flush=True)
        return False
    return True

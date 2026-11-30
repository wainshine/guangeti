"""Atomic JSONL output helper (P1-19 / W1 X-33).

Generate to `path + ".tmp"`, then `os.replace` on success.  The old code opened the
destination directly: a worker crash left a truncated file that looked like a valid
product.  `expected` makes the row count a hard check before the rename.

Usage:
    from atomic_jsonl import atomic_lines
    with atomic_lines(out_path, expected=len(chars)) as fh:
        fh.write(json.dumps(row, ensure_ascii=False) + "\\n")
"""
from __future__ import annotations

import os
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def atomic_lines(path, expected: int | None = None):
    dst = Path(path)
    tmp = dst.with_name(dst.name + ".tmp")
    fh = tmp.open("w", encoding="utf-8")
    try:
        yield fh
        fh.close()
        if expected is not None:
            n = sum(1 for _ in tmp.open(encoding="utf-8"))
            if n != expected:
                raise SystemExit(
                    f"ABORT: wrote {n} rows to {dst.name}, expected {expected}; "
                    "destination left untouched")
        os.replace(tmp, dst)
    except BaseException:
        try:
            fh.close()
        finally:
            tmp.unlink(missing_ok=True)
        raise

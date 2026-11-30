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


def _sort_tmp(tmp: Path, key: str) -> None:
    import json
    rows = []
    with tmp.open(encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                rows.append((json.loads(line).get(key, ""), line))
    rows.sort(key=lambda x: x[0])
    tmp.write_text("".join(line for _k, line in rows), encoding="utf-8")


@contextmanager
def atomic_lines(path, expected: int | None = None, sort_key: str | None = None):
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
        if sort_key:
            _sort_tmp(tmp, sort_key)
        os.replace(tmp, dst)
    except BaseException:
        try:
            fh.close()
        finally:
            tmp.unlink(missing_ok=True)
        raise


@contextmanager
def atomic_append_lines(path):
    """Append to `path` without truncating the existing file on failure.

    The fill_fallback scripts append ribbons to an already-written generation; the old
    `open(path, "a")` left a half-appended file if a trace failed mid-way.  Copy the
    current file to `<path>.tmp`, append to the copy, then `os.replace`.
    """
    import shutil

    dst = Path(path)
    tmp = dst.with_name(dst.name + ".tmp")
    with dst.open("rb") as src, tmp.open("wb") as out:
        shutil.copyfileobj(src, out)
    fh = tmp.open("a", encoding="utf-8")
    try:
        yield fh
        fh.close()
        os.replace(tmp, dst)
    except BaseException:
        try:
            fh.close()
        finally:
            tmp.unlink(missing_ok=True)
        raise

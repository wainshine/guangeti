"""Tests for the atomic JSONL writer/append used by the generation scripts."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from atomic_jsonl import atomic_append_lines, atomic_lines  # noqa: E402


class AtomicJsonlTest(unittest.TestCase):
    def test_atomic_lines_sorts_and_counts(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "out.jsonl"
            with atomic_lines(p, expected=3, sort_key="char") as fh:
                for ch in ("丙", "甲", "乙"):
                    fh.write(json.dumps({"char": ch}, ensure_ascii=False) + "\n")
            self.assertEqual([json.loads(line)["char"] for line in open(p)],
                             ["丙", "乙", "甲"])
            self.assertFalse((Path(td) / "out.jsonl.tmp").exists())

    def test_expected_mismatch_preserves_old_file(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "out.jsonl"
            with atomic_lines(p, expected=1) as fh:
                fh.write('{"old": 1}\n')
            with self.assertRaises(SystemExit):
                with atomic_lines(p, expected=2) as fh:
                    fh.write('{"new": 1}\n')
            self.assertEqual(p.read_text(encoding="utf-8").strip(), '{"old": 1}')
            self.assertFalse((Path(td) / "out.jsonl.tmp").exists())

    def test_atomic_append_keeps_existing_rows(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "out.jsonl"
            p.write_text('{"char": "甲"}\n', encoding="utf-8")
            with atomic_append_lines(p) as fh:
                fh.write('{"char": "乙"}\n')
            rows = [json.loads(line)["char"] for line in open(p)]
            self.assertEqual(rows, ["甲", "乙"])

    def test_append_failure_preserves_old_file(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "out.jsonl"
            with atomic_lines(p, expected=1) as fh:
                fh.write('{"keep": true}\n')
            before = p.read_text(encoding="utf-8")
            with self.assertRaises(RuntimeError):
                with atomic_append_lines(p) as fh:
                    fh.write('{"bad": true}\n')
                    raise RuntimeError("worker failed")
            self.assertEqual(p.read_text(encoding="utf-8"), before)
            self.assertFalse((Path(td) / "out.jsonl.tmp").exists())


if __name__ == "__main__":
    unittest.main()

"""Tests for the single-source punctuation set (scripts/punct_set.py)."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import punct_set  # noqa: E402

BASIC_CJK = set(range(0x4E00, 0x9FFF + 1))


class PunctSetTest(unittest.TestCase):
    def test_expected_cmap_is_21034(self):
        self.assertEqual(punct_set.EXPECTED_CMAP, 20992 + 42)
        self.assertEqual(punct_set.EXPECTED_CMAP, 21034)

    def test_chars_are_42_unique(self):
        self.assertEqual(len(punct_set.CHARS), 42)
        self.assertEqual(len(set(punct_set.CHARS)), 42)
        self.assertEqual(len(punct_set.CHARSET), 42)

    def test_removed_curly_quotes_stay_out(self):
        for cp in punct_set.REMOVED:
            self.assertNotIn(cp, punct_set.CHARSET)

    def test_verify_accepts_complete_cmap(self):
        cmap = BASIC_CJK | set(punct_set.CHARS)
        self.assertEqual(len(cmap), punct_set.EXPECTED_CMAP)
        self.assertEqual(punct_set.verify(cmap), [])

    def test_verify_flags_missing_and_removed(self):
        cmap = BASIC_CJK | set(punct_set.CHARS)
        missing = min(punct_set.CHARS)
        self.assertIn(f"缺 U+{missing:04X}", punct_set.verify(cmap - {missing}))
        self.assertTrue(any("残留 U+201C" in p for p in punct_set.verify(cmap | {0x201C})))


if __name__ == "__main__":
    unittest.main()

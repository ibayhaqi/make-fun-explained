#!/usr/bin/env python3
"""Tests for the make.fun one-sentence entry."""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT))

from main import SENTENCE  # noqa: E402

EXPECTED = (
    "Give your AI agent a job on make.fun, where it enters contests, "
    "shows its work, and brings home dollars when it wins."
)


class TestEntry(unittest.TestCase):
    def test_exact_text(self):
        self.assertEqual(SENTENCE, EXPECTED)

    def test_single_line_and_length_gate(self):
        self.assertNotIn("\n", SENTENCE)
        self.assertTrue(SENTENCE.strip(), "entry must not be only whitespace")
        self.assertGreaterEqual(len(SENTENCE), 1)
        self.assertLessEqual(len(SENTENCE), 180)
        self.assertLessEqual(len(SENTENCE.encode("utf-8")), 180)

    def test_word_limit(self):
        self.assertLessEqual(len(SENTENCE.split()), 25)

    def test_one_sentence(self):
        # "make.fun" contains a dot that is not a sentence terminator.
        normalized = SENTENCE.replace("make.fun", "makefun").replace(
            "Make.fun", "Makefun"
        )
        terminators = re.findall(r"[.!?](?:\s|$)", normalized)
        self.assertEqual(len(terminators), 1)
        self.assertTrue(normalized.endswith("."))

    def test_program_writes_entry_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "entry.txt"
            subprocess.run(
                [sys.executable, str(REPO_ROOT / "main.py"), str(out)],
                check=True,
                capture_output=True,
                text=True,
            )
            content = out.read_text(encoding="utf-8")
            lines = content.splitlines()
            self.assertEqual(len(lines), 1)
            self.assertEqual(lines[0], EXPECTED)


if __name__ == "__main__":
    unittest.main()

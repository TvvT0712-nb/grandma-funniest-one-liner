"""Gate and anchor tests for the grandma one-liner entry."""

import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))


def run_entry() -> str:
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "entry.txt")
        env = dict(os.environ, ENTRY_OUTPUT=out)
        subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                       check=True, env=env, timeout=30)
        with open(out, encoding="utf-8") as fh:
            return fh.read()


class TestEntry(unittest.TestCase):
    def test_gate(self):
        text = run_entry()
        line = text.strip()
        self.assertTrue(1 <= len(line) <= 120)
        self.assertNotIn("\n", line)
        self.assertTrue(line.strip())

    def test_deterministic(self):
        self.assertEqual(run_entry(), run_entry())

    def test_anchors(self):
        line = run_entry().strip().lower()
        self.assertIn("haunted doll", line)
        self.assertIn("sweetheart", line)
        self.assertTrue(line.endswith("haunted doll."))
        for cliche in ("back in my day", "bingo", "cookies"):
            self.assertNotIn(cliche, line)


if __name__ == "__main__":
    unittest.main()

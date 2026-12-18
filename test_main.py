"""Checks: gate shape, determinism, and the winning anchors."""

import os
import subprocess
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.abspath(__file__))


def produce():
    with tempfile.TemporaryDirectory() as folder:
        out = os.path.join(folder, "entry.txt")
        env = dict(os.environ, ENTRY_OUTPUT=out)
        subprocess.run([sys.executable, os.path.join(ROOT, "main.py")],
                       check=True, env=env, timeout=30)
        with open(out, encoding="utf-8") as handle:
            return handle.read()


class EntryChecks(unittest.TestCase):
    def test_shape(self):
        line = produce().strip()
        self.assertGreaterEqual(len(line), 1)
        self.assertLessEqual(len(line), 120)
        self.assertNotIn("\n", line)

    def test_repeatable(self):
        self.assertEqual(produce(), produce())

    def test_winner(self):
        line = produce().strip().lower()
        self.assertIn("sweetheart", line)
        self.assertTrue(line.endswith("haunted doll."))
        for tired in ("bingo", "cookies", "back in my day"):
            self.assertNotIn(tired, line)


if __name__ == "__main__":
    unittest.main()

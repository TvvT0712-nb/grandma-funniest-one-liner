"""Guard rails for the grandmother text: shape, stability, winner."""

import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import main  # noqa: E402

EXPECTED = ("Darling, I bought you a memorial bench by the duck pond. "
            "You're alive, but strangers keep leaving flowers.")


def run_entry():
    """Execute the program into a scratch folder and read its line."""
    with tempfile.TemporaryDirectory() as scratch:
        target = os.path.join(scratch, "entry.txt")
        env = dict(os.environ, ENTRY_OUTPUT=target)
        subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                       check=True, env=env, timeout=30)
        with open(target, encoding="utf-8") as handle:
            return handle.read()


class GrandmaText(unittest.TestCase):
    def test_fits_one_banner(self):
        line = run_entry().strip()
        self.assertTrue(1 <= len(line) <= 120)
        self.assertNotIn("\n", line)

    def test_same_answer_every_run(self):
        self.assertEqual(run_entry(), run_entry())

    def test_the_memorial_bench_wins(self):
        self.assertEqual(run_entry().strip(), EXPECTED)
        self.assertEqual(main.CHOSEN, EXPECTED)
        self.assertEqual(main.ranked()[0], EXPECTED)

    def test_winner_outscores_every_rival(self):
        rivals = [d for d in main.DRAFTS if d != EXPECTED]
        self.assertTrue(rivals)
        for rival in rivals:
            self.assertGreater(main.mark(EXPECTED), main.mark(rival))

    def test_bench_lane_carries_the_winner(self):
        breakdown = main.explain(EXPECTED)
        self.assertEqual(breakdown["bench"], 42.0)
        self.assertEqual(max(breakdown, key=breakdown.get), "bench")

    def test_no_stock_grandma_furniture(self):
        low = EXPECTED.lower()
        for tired in ("bingo", "cookies", "back in my day", "knitting"):
            self.assertNotIn(tired, low)

    def test_gate_disqualifies_the_untextable(self):
        self.assertEqual(main.mark("x" * 121), float("-inf"))
        self.assertEqual(main.mark("two\nlines"), float("-inf"))
        self.assertEqual(main.mark(""), float("-inf"))


if __name__ == "__main__":
    unittest.main()

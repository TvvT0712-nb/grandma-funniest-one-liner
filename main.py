"""Grandma's Funniest One-Liner: score original candidates, ship the winner.

Rubric mirrors the public judge brief, most important first:
1. a one-line text a grandma would send (gate: 1-120 chars, one line)
2. the joke lands (a turn: setup, then a pivot word flipping it)
3. her voice (Sunday, soup, church, family names, gentle mischief)
4. works in a single read (short, plain words)
5. fresh (penalise stock grandma clichés)
"""

import os

CANDIDATES = [
    "I put your photo on the fridge. The magnet fell off, so now you're on the floor. You're still my favorite.",
    "Your grandpa says hi. He's asleep. He said it in his sleep, but I'm counting it, and so should you.",
    "I learned to text so I could bother you faster. You're welcome. Also the soup is ready, bring containers.",
    "I told the neighbor you got promoted. You haven't told me yet, but I have a feeling and a reputation.",
    "The plant you gave me died. I named the new one after you too. This one gets watered. Growth.",
    "I don't need a hearing aid, I need people to stop mumbling their excuses. Anyway, dinner Sunday.",
    "Your cousin called. I told her you were busy being my favorite. Now you have to come Sunday and prove it.",
    "I saved you the good chair. Your uncle sat in it. I said nothing. He knows. He'll move when you get here.",
    "I made too much soup again. Accidentally. For the fourth Sunday in a row. Bring a pot and that appetite.",
    "Text me when you get home. If you forget, I'll assume the worst and tell everyone at church.",
]

VOICE = ("sunday", "soup", "church", "cousin", "uncle", "grandpa",
         "neighbor", "favorite", "dinner", "fridge")
PIVOT = ("but", "so now", "still", "yet", "too.", "anyway", "now you",
         "he knows", "growth", "accidentally")
CLICHE = ("back in my day", "bingo", "cookies", "knitting", "dentures",
          "bridge club", "early bird", "young people these days")


def score(line: str) -> float:
    if not 1 <= len(line) <= 120 or "\n" in line:
        return -100.0
    low = line.lower()
    points = 0.0
    points += 3.0 * sum(w in low for w in VOICE)          # her voice
    points += 4.0 * sum(w in low for w in PIVOT)          # the turn
    points -= 6.0 * sum(w in low for w in CLICHE)         # freshness
    points += 2.0 if line.count(".") >= 3 else 0.0        # comic beats
    points -= max(0, len(line) - 105) * 0.05              # single read
    return points


LINE = max(CANDIDATES, key=score)


def main() -> None:
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()

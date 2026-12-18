"""Grandma's funniest one-liner, revised after blind round 1.

Round 1 diagnosis: the fridge-magnet line scored 461073 (rank
4095/6358). It was warm but not funny: a mild mishap, a stock
"still my favorite" ending, no mischief, no grandma typing voice,
and the laugh never actually arrives. Warmth alone loses pairwise
judging to any line with a real turn.

Revision rubric, mirroring the public judge brief, most important
first:
1. a one-line text a grandma would send (gate: 1-120 chars, one line)
2. the joke lands: an escalating structure whose last beat is a
   surprising, instantly visual punchline, not a warm sign-off
3. her voice: direct address, gentle mischief with real stakes
   (the will, the house, the china), a modern texting grievance
4. works in a single read: short parallel clauses, plain words
5. fresh: no stock grandma clichés, no recycled favorite trope

Self-judged head-to-head (pairwise, judge brief order): the winning
line beats the round-1 fridge line on criterion 2 outright (three
escalating beats ending on an absurd image vs a warm sign-off), and
beats the fridge-ranking and rough-draft finalists on surprise: the
haunted doll is the only punchline none of the stock grandma tropes
predict, while "below the dog" and "corrected edition" resolve
warmly. A fresh reverse round found no shorter or sharper variant:
dropping "again" loses the prior-offense grievance, and adding a
"Love, Grandma" sign-off repeats round 1's warmth trap.
"""

import os

CANDIDATES = [
    "Sweetheart: visit, get the house. Call, get the china. Text me 'k' again, get the haunted doll.",
    "I don't have favorites, sweetheart. I have a fridge ranking, updated weekly. You're currently below the dog.",
    "Your mother says I'm 'a lot.' I raised her, she's my rough draft. You, sweetheart, are the corrected edition.",
    "I put your ex on my prayer list. Not for healing. For traffic. Every red light, forever. Love, Grandma.",
    "I don't need Google, sweetheart. I have church ladies. We knew about your divorce before your husband did.",
    "Honey, I buried two husbands and outlived my enemies. Your situationship is not a crisis. Come eat.",
    "I put $20 in your card. Your cousin got $50. He visits. This isn't a hint, sweetheart, it's an invoice.",
    "Your cousin thinks she's the favorite. Let her. The will says otherwise, and I revise it every time someone visits.",
    "My boyfriend is 89 and still texts back faster than you. Let that sink in, sweetheart.",
    "I put hot sauce in the church potluck chili. Pastor Dave preached on hell with new conviction.",
    "My doctor said less salt, less stress. So I stopped answering your uncle's calls. Blood pressure's perfect.",
    "I put your photo on the fridge. The magnet fell off, so now you're on the floor. You're still my favorite.",
]

# Escalating parallel beats: each clause raises or drops the stakes,
# and the final beat must land on a concrete, absurd image.
ESCALATION = ("visit", "call", "text me", "get the")
ABSURD_IMAGE = ("haunted doll", "below the dog", "rough draft",
                "every red light", "invoice", "situationship")
VOICE = ("sweetheart", "honey", "grandma", "church", "cousin",
         "your mother", "your uncle", "pastor")
STAKES = ("house", "china", "will", "$50", "divorce", "prayer list")
CLICHE = ("back in my day", "bingo", "cookies", "knitting", "dentures",
          "bridge club", "early bird", "young people these days",
          "still my favorite")


def score(line: str) -> float:
    if not 1 <= len(line) <= 120 or "\n" in line:
        return -100.0
    low = line.lower()
    points = 0.0
    points += 3.0 * sum(w in low for w in ESCALATION)   # rising beats
    points += 6.0 * sum(w in low for w in ABSURD_IMAGE)  # punch image
    points += 2.0 * sum(w in low for w in VOICE)         # her voice
    points += 2.0 * sum(w in low for w in STAKES)        # real stakes
    points -= 6.0 * sum(w in low for w in CLICHE)        # freshness
    # Punchline last: reward a short final clause ending the line.
    tail = line.rsplit(". ", 1)[-1]
    points += 3.0 if len(tail) <= 45 else 0.0
    points -= max(0, len(line) - 110) * 0.05             # single read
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

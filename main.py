"""A grandmother texts like she negotiates: affection, then terms.

Blind round one taught a plain lesson. Warmth without a turn loses
pairwise votes to any rival whose final clause surprises. So this
revision ranks twelve candidate texts with a small rubric and ships
only the winner. The rubric rewards three things in order: a joke
that actually lands, a recognisably grandmotherly voice, and stakes
a family member would feel in the stomach. It punishes stock tropes
and any line too long to absorb in one glance at a phone screen.
"""

import os

POOL = [
    "Sweetheart: visit, get the house. Call, get the china. Text me 'k' again, get the haunted doll.",
    "No favorites in this house, darling. There is a fridge ranking, revised Sundays. The dog is beating you.",
    "Your mother calls me a lot. I raised that woman; she was the draft. You are the corrected edition, sweetheart.",
    "Your ex is on my prayer list, honey. Not for healing. For traffic. Every light red, every day, forever.",
    "Google is slow, sweetheart. Church ladies are faster. We heard about the divorce before your husband did.",
    "Two husbands buried, enemies outlived, casserole still hot. Your situationship can wait until after supper.",
    "Twenty dollars in your card, fifty in your cousin's. He visits. Call it an invoice, not a hint.",
    "Let your cousin believe she is the favorite. The will disagrees, and I edit it after every visit.",
    "My boyfriend is eighty-nine and answers texts faster than you do. Sit with that a minute, sweetheart.",
    "Hot sauce went into the potluck chili. Pastor Dave found fresh conviction preaching about hell.",
    "Doctor ordered less salt and less stress. I quit answering your uncle. Blood pressure now behaves beautifully.",
    "Your photo slid off the fridge when the magnet failed. Floor now, darling. Still loved, just demoted.",
]

BEATS = ("visit", "call", "text me", "get the")
IMAGE = ("haunted doll", "beating you", "corrected edition",
         "every light red", "invoice", "situationship")
VOICE_WORDS = ("sweetheart", "honey", "darling", "church",
               "cousin", "your mother", "your uncle", "pastor")
STAKE_WORDS = ("house", "china", "will", "fifty", "divorce",
               "prayer list")
TIRED = ("back in my day", "bingo", "cookies", "knitting",
         "dentures", "bridge club", "early bird", "still loved")


def judge(text):
    """Score one candidate; the gate rejects anything untextable."""
    if len(text) < 1 or len(text) > 120 or "\n" in text:
        return -100.0
    low = text.lower()
    total = 0.0
    total += 3.0 * sum(word in low for word in BEATS)
    total += 6.0 * sum(word in low for word in IMAGE)
    total += 2.0 * sum(word in low for word in VOICE_WORDS)
    total += 2.0 * sum(word in low for word in STAKE_WORDS)
    total -= 6.0 * sum(word in low for word in TIRED)
    ending = text.rsplit(". ", 1)[-1]
    # A short closing clause reads like a punchline, not a paragraph.
    if len(ending) <= 45:
        total += 3.0
    total -= max(0, len(text) - 110) * 0.05
    return total


WINNER = max(POOL, key=judge)


def main():
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(WINNER + "\n")


if __name__ == "__main__":
    main()

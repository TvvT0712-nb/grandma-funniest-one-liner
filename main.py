"""One text from Grandma, graded like a tiny inheritance hearing.

The trick worth keeping is escalation with manners. Each clause
offers a warmer reward for warmer behaviour, then the last clause
quietly swaps the prize for something nobody wants to inherit. The
affectionate address up front is what lets the threat land as love
rather than spite, and the whole thing has to read in the time a
phone banner stays on screen.

So the program keeps a shelf of rival drafts and marks every one
against the same yardstick: a three-step ladder, concrete family
stakes, a voice you can hear, a short final twist, and a penalty
for the greeting-card clichés that make a grandmother sound like a
stock character. Only the top mark gets written out.
"""

import os

# Rival drafts. All are meant to be plausible; the yardstick, not
# their position in this list, decides which one is sent.
DRAFTS = [
    "Sweetheart: visit, get the house. Call, get the china. Text me 'k' again, get the haunted doll.",
    "Darling, the neighbour's boy mows my lawn now. He also gets Sunday gravy. Arithmetic is not on your side.",
    "I taught your mother everything she knows, honey, then kept the useful chapters for myself.",
    "Your cousin phoned twice this week. Twice. I have started spelling her name correctly in the will.",
    "Church parking lot gossip travels at light speed, sweetheart. I knew about the tattoo before the ink dried.",
    "I buried two husbands and outlived their opinions. Your new boyfriend can survive one supper.",
    "There is a casserole with your name on it, darling. It has been reheated since Easter. So has my patience.",
    "Grandpa's watch goes to whoever visits. The cuckoo clock goes to whoever only sends emojis.",
    "My bridge partner is ninety-one and replies within the hour. You, sweetheart, are being outpaced.",
    "The pastor asked after you on Sunday. I said you were busy. He nodded like that explained everything.",
    "Doctor says avoid stress, so I stopped reading the family group chat. My blood pressure sent a thank-you card.",
    "Your school photo is still on my fridge, honey. It is behind the grocery list now. Priorities shift.",
]

# Words that build the ladder: each rung pairs an effort with a prize.
EFFORT = ("visit", "call", "text me")
PRIZE = ("get the house", "get the china", "get the haunted doll",
         "gets sunday gravy", "in the will", "goes to whoever")
# Things a family actually argues about at the reading of a will.
STAKES = ("house", "china", "haunted doll", "will", "watch",
          "cuckoo clock", "fridge")
# Markers that make the voice audible rather than generic.
VOICE = ("sweetheart", "darling", "honey", "church", "pastor",
         "your mother", "your cousin", "grandpa")
# Punchy closing images: specific, visual, slightly unhinged.
TWIST = ("haunted doll", "arithmetic is not on your side",
         "before the ink dried", "outpaced", "thank-you card",
         "priorities shift", "only sends emojis")
# Stock-grandma furniture; every appearance costs marks.
CLICHE = ("back in my day", "bingo", "cookies", "knitting",
          "dentures", "early bird", "bridge club")


def mark(draft):
    """Grade one draft; anything untextable is disqualified outright.

    A single line of at most 120 characters is the gate. Past it,
    the ladder dominates: three effort rungs matched with three
    prize rungs is the structure that makes the joke escalate
    instead of merely list. Stakes, voice and a visual twist add
    smaller amounts, a short closing clause earns a bonus because
    punchlines should snap shut, and clichés are fined heavily.
    """
    if not 1 <= len(draft) <= 120 or "\n" in draft:
        return float("-inf")
    low = draft.lower()
    points = 0.0
    rungs = min(sum(word in low for word in EFFORT),
                sum(word in low for word in PRIZE))
    points += 9.0 * rungs
    points += 3.0 * sum(word in low for word in STAKES)
    points += 2.0 * sum(word in low for word in VOICE)
    points += 6.0 * sum(word in low for word in TWIST)
    points -= 8.0 * sum(word in low for word in CLICHE)
    closing = draft.rsplit(". ", 1)[-1]
    if len(closing) <= 45:
        points += 4.0
    # Brevity past the gate is a nudge, never the deciding factor.
    points -= max(0, len(draft) - 105) * 0.05
    return points


CHOSEN = max(DRAFTS, key=mark)


def main():
    destination = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(CHOSEN + "\n")


if __name__ == "__main__":
    main()

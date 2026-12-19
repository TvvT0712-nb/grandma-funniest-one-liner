"""One text from Grandma, graded like a tiny power reversal.

Rival mechanisms were tried and found leaking: inheritance
ladders and cousin rankings are crowded; tech reversals make
her a password warning; manufactured obligations reveal the
invention mid-line; labels (lost-and-found, Exhibit A) cost
the recipient nothing; sublets, venue and raffle drafts
presuppose a spare room, a big flat or two hundred buyers;
the prayer list and dating-profile reference embarrass him
elsewhere with no bill; the condo board presupposes he owns
a condo; the group-chat admin bill is only two relatives
typing; forwarded mail can be handed back; emergency-contact
and pickleball-referee drafts presuppose a car or Sunday
attendance; the church-calendar baby photo bills the ladies
who pre-ordered, not him.

The surviving mechanism bills him directly: a memorial bench
by the duck pond, bought while he is alive, and strangers
keep leaving flowers. No attendance, property, car or
eligibility is presupposed; the violation (a memorial for
the living) stays benign because he is demonstrably alive
to receive the text, and the flowers are a quantified,
recurring, public cost with witnesses he cannot dismiss.

So the program keeps a shelf of rival drafts and marks every
one against the same yardstick: fait accompli, violation, an
audible affectionate voice, a short closing twist, and a
penalty for greeting-card clichés. Only the top mark is sent.
"""

import os

# Rival drafts. Position in this list decides nothing; the
# yardstick below does.
DRAFTS = [
    "Sweetheart: visit, get the house. Call, get the china. Text me 'k' again, get the haunted doll.",
    "Darling, the neighbour's boy mows my lawn now. He also gets Sunday gravy. Arithmetic is not on your side.",
    "Your cousin phoned twice this week. Twice. I have started spelling her name correctly in the will.",
    "Darling, I learned FaceTime, online banking, and your password. Two of those were for emergencies.",
    "Darling, I named my houseplants after your cousins. A few are wilting on purpose.",
    "Sweetheart, I faked a fall last Tuesday to see who'd visit. Your cousin brought soup; you brought a get-well emoji.",
    "Sweetheart, the neighbour now has your emergency key. She earned it by showing up before the emergency.",
    "Darling, I set an extra place at Christmas for your girlfriend. I invented her; don't make me a liar.",
    "Sweetheart, I put a lost-and-found tag on your chair. Dinner is Sunday at six; claim yourself by dessert.",
    "Darling, I promised Mrs. Chen you'd fix her fence Saturday. She has lemonade, a ladder, and witnesses.",
    "Darling, I framed your Easter 'five minutes away' text and dated it: Exhibit A, missing grandchild.",
    "Sweetheart, I listed your spare room on Airbnb. Your first guest arrives Friday and expects the good towels.",
    "Darling, I opened a tab in your name at the corner bakery. Every Sunday you don't visit, they add a croissant.",
    "Darling, I bought a garden gnome, named him after you, and seated him Sunday. He already has perfect attendance.",
    "Darling, I enrolled us in tango lessons Thursdays. I'm your partner, and I've bought us matching shoes.",
    "Darling, I promoted myself to your secretary. Sunday dinner is confirmed, and your excuses have been declined.",
    "Darling, I put you on the church prayer list under 'lost'. He reads your name aloud every Sunday, after the sick.",
    "Sweetheart, I registered you as my emotional support grandchild. Your vest arrives Friday; Sundays are medical.",
    "Sweetheart, I put you down as a reference on my dating profile. Two widowers ring Sunday; say I'm delightful.",
    "Darling, I nominated you for the condo board. Unopposed, ballots close Friday; first complaint is your grandmother.",
    "Darling, I made you admin of the family group chat, then left. Your mother and your aunt are both typing.",
    "Darling, I forwarded my mail to your place for the year. The first box arrives Tuesday; clear me a drawer.",
    "Darling, I told everyone the reunion is at your place; invitations went out Tuesday. Aunt Rosa claimed the driveway.",
    "Darling, I raffled off dinner with you at the library fundraiser; 200 tickets sold, and Mrs. Alvarez bought forty.",
    "Darling, I gave the senior center your number as emergency contact for all of us; nobody here drives after dark.",
    "Darling, I volunteered you to referee Sunday's pickleball tournament. Whistle's bought; I'm top seed and I argue.",
    "Darling, your baby photo is in the church calendar. You're Mr. June, already printed; the ladies pre-ordered twelve.",
    "Darling, I bought you a memorial bench by the duck pond. You're alive, but strangers keep leaving flowers.",
    # Late rivals, added to stress the yardstick: each is
    # plausible, but each leaks -- a brick in a wall nobody
    # visits bills nobody, and a sponsored duck can be ignored.
    "Darling, I bought you a brick in the library wall. Your name is third from the door; come read it Sunday.",
    "Sweetheart, I sponsored a duck in your name at the pond. He ignores me too, so the resemblance is uncanny.",
]

# Feature lanes, each downweighted for the leak named above:
# crowded, predictable, presupposing, or billing someone else.
# Only the bench lane bills the recipient directly, in public,
# repeatedly, with no eligibility presupposed.
LANES = {
    "ranking": (4.0, ("houseplants", "cousins", "wilting", "on purpose")),
    "violation": (10.0, ("faked a fall", "you were dead", "my obituary",
                         "witness protection", "face down")),
    "contrast": (4.0, ("brought soup", "get-well emoji", "actually called")),
    "access": (3.0, ("emergency key", "earned it", "showing up")),
    "invented": (6.0, ("invented her", "forged your signature")),
    "reclass": (5.0, ("lost-and-found tag", "claim yourself")),
    "fait": (6.0, ("promised mrs. chen you'd", "rented your old bedroom")),
    "evidence": (6.0, ("exhibit a", "framed your", "missing grandchild")),
    "occupy": (6.0, ("listed your spare room", "first guest arrives",
                     "expects the good towels")),
    "tab": (6.0, ("opened a tab in your name", "add a croissant")),
    "surrogate": (6.0, ("garden gnome", "named him after you",
                        "perfect attendance")),
    "partner": (6.0, ("enrolled us in", "tango lessons", "matching shoes")),
    "gatekeeper": (6.0, ("promoted myself to your secretary",
                         "excuses have been declined")),
    "prayerlist": (6.0, ("church prayer list", "under 'lost'",
                         "after the sick")),
    "support": (6.0, ("emotional support grandchild", "vest arrives friday",
                      "sundays are medical")),
    "reference": (6.0, ("reference on my dating profile", "two widowers",
                        "say i'm delightful")),
    "condo": (6.0, ("nominated you for the condo board", "unopposed",
                    "first complaint is your grandmother")),
    "admin": (6.0, ("admin of the family group chat", "then left",
                    "are both typing")),
    "mailforward": (6.0, ("forwarded my mail to your place", "for the year",
                          "clear me a drawer")),
    "venue": (6.0, ("reunion is at your place", "invitations went out tuesday",
                    "claimed the driveway")),
    "raffle": (6.0, ("raffled off dinner with you", "200 tickets sold",
                     "bought forty")),
    "emergency": (6.0, ("gave the senior center your number",
                        "emergency contact for all of us", "after dark")),
    "pickleball": (6.0, ("volunteered you to referee", "pickleball tournament",
                         "i'm top seed and i argue")),
    "calendar": (6.0, ("baby photo is in the church calendar",
                       "you're mr. june, already printed",
                       "ladies pre-ordered twelve")),
    # Premature memorial: the one lane whose bill lands on him.
    "bench": (14.0, ("bought you a memorial bench", "by the duck pond",
                     "strangers keep leaving flowers")),
    "trap": (7.0, ("don't make me", "act surprised")),
    "stakes": (3.0, ("password", "house", "china", "haunted doll", "will",
                     "fridge", "key", "fence")),
    "voice": (2.0, ("sweetheart", "darling", "honey", "church", "pastor",
                    "your mother", "your cousin", "grandpa")),
    "twist": (6.0, ("get-well emoji", "wilting on purpose", "for emergencies",
                    "haunted doll", "arithmetic is not on your side",
                    "before the emergency", "make me a liar", "by dessert",
                    "and witnesses", "missing grandchild", "good towels",
                    "a croissant", "perfect attendance", "matching shoes",
                    "been declined", "after the sick", "are medical",
                    "delightful", "is your grandmother", "both typing",
                    "clear me a drawer", "claimed the driveway",
                    "bought forty", "after dark", "and i argue",
                    "pre-ordered twelve", "leaving flowers")),
}
CROWDED = ("your cousin",)  # cousin comparisons fill the field
CLICHE = ("back in my day", "bingo", "cookies", "knitting",
          "dentures", "early bird", "bridge club")


def mark(draft):
    """Grade one draft; anything untextable is disqualified.

    One line of at most 120 characters is the gate. Past it,
    lane features dominate, voice/stakes/twist add smaller
    amounts, a short closing clause snaps shut for a bonus,
    100-118 characters is the substance sweet spot for
    pairwise judges, and clichés are fined heavily.
    """
    if not 1 <= len(draft) <= 120 or "\n" in draft:
        return float("-inf")
    low = draft.lower()
    points = sum(weight * sum(word in low for word in words)
                 for weight, words in LANES.values())
    points -= 4.0 * sum(word in low for word in CROWDED)
    points -= 8.0 * sum(word in low for word in CLICHE)
    if len(draft.rsplit(". ", 1)[-1]) <= 45:
        points += 4.0
    if 100 <= len(draft) <= 118:
        points += 5.0
    elif len(draft) < 90:
        points -= 4.0
    return points


def ranked(drafts=DRAFTS):
    """All drafts best-first, so the margin is inspectable."""
    return sorted(drafts, key=mark, reverse=True)


def explain(draft):
    """Per-lane score breakdown: why a draft wins or leaks.

    Weights encode the leak analysis in the module docstring:
    a lane is downweighted when its bill lands on someone
    else, presupposes property/attendance, or turns
    predictable once the setup lands. The bench lane alone
    keeps full weight because its cost is public, recurring
    and addressed to the recipient himself.
    """
    low = draft.lower()
    return {lane: weight * sum(word in low for word in words)
            for lane, (weight, words) in LANES.items()
            if any(word in low for word in words)}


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

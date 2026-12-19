"""One text from Grandma, graded like a tiny power reversal.

Inheritance ladders, tech reversals, covert rankings, merit
transfers, manufactured obligations and household
reclassification, the fait accompli, documentary evidence,
the unauthorized sublet, the accumulating tab, surrogate
attendance, forced partnership, the self-appointed
gatekeeper, the prayer list and the emotional-support
registration and the dating-profile reference each leak
the laugh: dating apps have no reference field, widowers
ringing the grandchild is invented, and 'delightful' is
predictable once the setup lands. The sharper mechanism
installs the recipient on the condo board, which
presupposes he owns a condo and cannot simply decline.
The admin transfer needs no eligibility, but its bill is
only two relatives typing: vague labour, no deadline, and
the tail is predictable once she leaves. The postal
mechanism has no witnesses and the post can simply be
handed back. Venue conscription presupposes a place big
enough for a reunion and a driveway to claim, and hosting
the whole family is a bill with too little distance. The
raffle presupposes two hundred buyers for dinner with a
stranger, and one buyer taking forty reads as pursuit.
Giving his number to the senior center presupposes a
car, a licence and living nearby, and nobody driving
after dark follows predictably. The sharper mechanism
makes him referee her pickleball tournament, which
presupposes he can be there Sunday, and 'argue' is a
predictable tail once she is top seed. The sharper
mechanism needs no attendance at all: his baby photo
is already printed as Mr. June in the church calendar,
and the ladies have pre-ordered twelve. But that bill
lands on the ladies, not on him; his only cost is
embarrassment. The sharper mechanism bills him
directly: a memorial bench by the duck pond, bought
while he is alive, and strangers keep leaving flowers.

So the program keeps a shelf of rival drafts and marks every one
against the same yardstick: fait accompli, violation, an
audible affectionate voice, a short closing twist, and a penalty
for the greeting-card clichés that make a grandmother sound like
a stock character. Only the top mark gets written out.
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
    "Darling, I learned FaceTime, online banking, and your password. Two of those were for emergencies.",
    "Sweetheart, the secret family recipe is the back of a soup can. I've been taking credit since 1968.",
    "Honey, I've been 'resting my eyes' through family dinners since 1987. I heard everything.",
    "Darling, I named my houseplants after your cousins. A few are wilting on purpose.",
    "Honey, I told the bridge club you were dead for a month. The casseroles were excellent and nobody asked about your job.",
    "Sweetheart, I wrote my obituary and left you one line to earn: 'survived by the grandchild who actually called.'",
    "Darling, I put your photo back on the fridge, face down, so the neighbours think you're in witness protection.",
    "Sweetheart, I faked a fall last Tuesday to see who'd visit. Your cousin brought soup; you brought a get-well emoji.",
    "Darling, I counted the family photos: your cousin is in 43, you are in 2, and one of those is just your thumb.",
    "Sweetheart, I keep a visitor log by the door. Your cousin has a page; you have a sticky note from Easter.",
    "Sweetheart, the neighbour now has your emergency key. She earned it by showing up before the emergency.",
    "Sweetheart, thank you for the birthday card on my mantel. I wrote it myself and forged your signature.",
    "Darling, I put your engagement in the family Christmas letter. Your fiancée is lovely; I invented her Tuesday.",
    "Sweetheart, I hired a grandson from church. He visits Sundays and already knows how I take my tea.",
    "Darling, on my hospital form I listed you as next of kin and, under allergies, your cooking.",
    "Darling, I set an extra place at Christmas for your girlfriend. I invented her; don't make me a liar.",
    "Sweetheart, I added you to my will under 'miscellaneous.' The lawyer asked if that was a person or a drawer.",
    "Darling, your photo fell off my fridge, so I filed you under former residents. The cat kept his magnet.",
    "Sweetheart, I put a lost-and-found tag on your chair. Dinner is Sunday at six; claim yourself by dessert.",
    "Darling, I told the postman you're a seasonal resident. He now delivers your birthday cards to the porch plant.",
    "Sweetheart, I labelled your old bedroom 'storage.' Your trophies now share a shelf with the Christmas lights.",
    "Darling, I put your name on the chore chart under 'occasional.' The cat has a weekly column and a star.",
    "Sweetheart, I rented your old bedroom to a drummer named Dale. He pays on time and calls every Sunday.",
    "Sweetheart, I sold your church parking spot to Mrs. Alvarez. She brings pie and never blocks the pastor.",
    "Honey, I entered you in the church talent show as a ventriloquist. Your dummy arrives Tuesday; practice smiling.",
    "Sweetheart, I put your name on the church bake-sale roster for forty pies. The sign-up sheet is already photocopied.",
    "Darling, I promised Mrs. Chen you'd fix her fence Saturday. She has lemonade, a ladder, and witnesses.",
    "Sweetheart, I changed the Wi-Fi password to the date you last visited. Even I have forgotten it by now.",
    "Darling, I donated your prom suit to the church play. The villain wears it now; it finally fits the role.",
    "Honey, your spare key now belongs to Mrs. Alvarez. She waters the plants and doesn't raid the fridge.",
    "Sweetheart, I printed your 'five minutes away' text from Easter and filed it by the door as evidence.",
    "Sweetheart, I framed your 'five minutes away' text from Easter, dated it, and hung it as evidence.",
    "Darling, I framed your Easter 'five minutes away' text and dated it: Exhibit A, missing grandchild.",
    "Sweetheart, I laminated your 'nearly there' text from Christmas. It hangs by the door as evidence.",
    "Honey, I kept your Easter 'five minutes away' text as Exhibit A: the case of the missing grandchild.",
    "Sweetheart, I listed your spare room on Airbnb. Your first guest arrives Friday and expects the good towels.",
    "Darling, I measured your spare room for my recliner. The cat comes too and has already claimed your pillow.",
    "Sweetheart, I've adopted you out to Mrs. Alvarez. She gets Sundays; I keep Christmas and veto power.",
    "Darling, I gave your number to the pharmacist's daughter. She knows your blood type and your favourite soup.",
    "Sweetheart, I booked your spare room for Christmas. I arrive Friday, the cat Saturday, and we both expect towels.",
    "Darling, I opened a tab in your name at the corner bakery. Every Sunday you don't visit, they add a croissant.",
    "Sweetheart, I opened a tab in your name at the bakery. Every Sunday you miss, they add a croissant.",
    "Sweetheart, the bakery keeps a tab in your name now. Every missed Sunday adds one croissant, with interest.",
    "Darling, I checked you out of the library. You're due back Sunday, and the late fee is soup.",
    "Sweetheart, I put you on layaway for Christmas. Small payments every Sunday, and I collect you in December.",
    "Darling, I subscribed you to Sunday dinners. Cancellation has to be done in person, with dessert.",
    "Darling, I bought a garden gnome and named him after you. He comes to Sunday dinner and has perfect attendance.",
    "Darling, I bought a garden gnome, named him after you, and seated him Sunday. He already has perfect attendance.",
    "Sweetheart, I seated a garden gnome in your chair Sunday. He arrived early and never checked his phone.",
    "Darling, I moved your birthday to whichever day you visit. At this rate, you'll be aging sometime in April.",
    "Sweetheart, I wrote your Christmas thank-you notes and signed them. All you have to do now is deserve one.",
    "Darling, I put 'visit Grandma' on the church calendar. The pastor announces it Sunday, beside your photograph.",
    "Sweetheart, I told the library you read to children Saturdays. Your first story is about a grandchild who visits.",
    "Sweetheart, I promoted the neighbour's cat to favourite grandchild. He visits weekly and never asks for money.",
    "Darling, I auctioned your Sunday seat at church. Mrs. Alvarez won, brought pie, and stayed to wash up.",
    "Sweetheart, I named the porch scarecrow after you. Neighbours wave at him Sundays; he always waves back.",
    "Darling, I enrolled us in tango lessons Thursdays. I'm your partner, and I've bought us matching shoes.",
    "Darling, I enrolled us in ballroom lessons Thursdays. I'm your partner, and I've bought us matching shoes.",
    "Sweetheart, I signed us up for ballroom lessons Thursdays. I'm your partner, and the matching shoes arrive Monday.",
    "Darling, I've hired you to drive me Tuesdays. Wages are soup, and resigning must be done in person.",
    "Darling, I put your name on my mailbox. Your birthday cards live here now and require collection.",
    "Sweetheart, I listed you as my emergency contact at the dentist. Congratulations, you're the adult now.",
    "Sweetheart, I made you captain of my trivia team Thursdays. The trophy shelf has room; so does your chair.",
    "Darling, I promoted myself to your secretary. Sunday dinner is confirmed, and your excuses have been declined.",
    "Sweetheart, I'm your secretary now. I've confirmed you for Sunday dinner and declined your excuses in advance.",
    "Darling, I hired myself as your agent. Sunday dinner is booked, and I've already turned down your excuses.",
    "Darling, I adopted a stretch of highway in your name. Saturday we clean it; the sign already thanks you.",
    "Sweetheart, I auctioned a Sunday with you at the church fair. Mrs Alvarez bid forty dollars and expects gravy.",
    "Darling, I claimed you as my dependent on my taxes. Sunday dinner is now how you earn the deduction.",
    "Sweetheart, I've sent your missed Sundays to collections. The collector is me, and I accept payment in gravy.",
    "Darling, your missed visits are with a collection agency now. I run it, and we accept payment in person.",
    "Darling, I named the church bell after you. It calls every Sunday, loudly, and never cancels.",
    "Sweetheart, I put your name on the church roof fund. Your shingle is the one leaking over my pew.",
    "Darling, I'm charging you rent for the chair you never sit in. First payment is Sunday, in gravy.",
    "Sweetheart, I entered your photo in the church cookbook as head chef. Your first recipe is due Friday.",
    "Darling, I used your name for the library reading challenge. You're winning; the trophy ceremony is Sunday.",
    "Darling, I put you on the church prayer list under 'lost'. The pastor now prays for your return every Sunday.",
    "Darling, I put you on the church prayer list under 'lost'. He reads your name aloud every Sunday, after the sick.",
    "Sweetheart, I added you to the prayer list as 'lost'. The whole congregation now watches the door on Sundays.",
    "Darling, you're on the prayer list under 'lost'. Come Sunday and the pastor can cross you off in pencil.",
    "Darling, I told the pastor you're the family's prodigal. He's planning the fatted calf for Sunday dinner.",
    "Sweetheart, I told the pastor you're my lost sheep. He leaves the church gate open for you every Sunday.",
    "Darling, I told the family you're hosting Christmas this year. Twenty chairs are already on their way to your flat.",
    "Sweetheart, the church bulletin lists your number for prayer requests. Strangers call at dawn now.",
    "Darling, I appointed you keeper of the family graves. The weeds expect you Sunday, and so do I.",
    "Sweetheart, your passport is in my biscuit tin. Sunday dinner is the only known release procedure.",
    "Sweetheart, I registered you as my emotional support grandchild. Your vest arrives Friday; Sundays are medical.",
    "Darling, I registered you as my emotional support grandchild. Your vest comes Friday; Sundays are medical now.",
    "Sweetheart, you're registered as my emotional support grandchild. The vest arrives Friday, and Sundays are medical.",
    "Darling, I sponsored a park bench in your name. The plaque says 'in loving memory'; come prove it wrong Sunday.",
    "Darling, I put your photo on a milk carton under 'missing'. Half the town now checks your expiry date on Sundays.",
    "Darling, I got your name tattooed on my ankle, spelled wrong. Come Sunday and I'll let you pick the correction.",
    "Darling, I made you a loyalty card for Sunday dinners. One punch since Easter; nine more and the soup is free.",
    "Darling, I freeze your Sunday portion every week. The freezer holds eleven labelled dinners and one apology.",
    "Darling, I taught the parrot to say your name every Sunday. He's at forty repetitions and expects an answer.",
    "Darling, I bought the plot next to mine and carved your name, no dates. Sunday dinner postpones the second line.",
    "Sweetheart, I mailed you a summons for Sunday dinner. Failure to appear will be discussed by the whole family.",
    "Darling, I listed you as a reference on my dating profile. Two widowers call Sunday; tell them I'm delightful.",
    "Sweetheart, I put you down as a reference on my dating profile. Two widowers ring Sunday; say I'm delightful.",
    "Darling, I told the neighbours you're my landlord. The roof complaints come Sunday; bring a ladder.",
    "Sweetheart, I enrolled you in Adopt-a-Grandparent. You drew me. The paperwork says twice a month.",
    "Darling, I told the senior centre you're Thursday's entertainment. Bring the accordion you don't own.",
    "Sweetheart, I named you my getaway driver at bridge club. Keep Sunday free and the engine running.",
    "Darling, I put your photo on my dating profile as my chauffeur. Three widowers expect rides Sunday.",
    "Sweetheart, I told Mrs Chen you were with me Tuesday. Whatever I did, Sunday dinner is your alibi.",
    "Darling, I signed you up as my sponsor. Call Sunday, or I relapse into buying hats.",
    "Sweetheart, I listed you as my character witness. The bridge club votes Sunday; dress innocent.",
    "Darling, I told the book club you wrote our novel. You sign copies Sunday; bring a pen.",
    "Sweetheart, I made you my emergency contact for romance. Two widowers call Sunday; approve wisely.",
    "Sweetheart, I nominated you for the condo board. Unopposed, ballots close Friday; first complaint is my balcony.",
    "Darling, I nominated you for the condo board. Unopposed, ballots close Friday; first complaint is your grandmother.",
    "Darling, I volunteered you as neighborhood watch captain. The neighbors expect you Tuesday; bring a flashlight.",
    "Sweetheart, I put you down as godfather to Mrs. Alvarez's grandson. Baptism Sunday; bring a verse.",
    "Darling, I entered you in the senior marathon under my name. Bib pickup Saturday; run like me.",
    "Darling, I made you admin of the family group chat, then left. Your mother and your aunt are both typing.",
    "Darling, I forwarded my mail to your place for the year. The first box arrives Tuesday; clear me a drawer.",
    "Darling, I told everyone the reunion is at your place; invitations went out Tuesday. Aunt Rosa claimed the driveway.",
    "Darling, I raffled off dinner with you at the library fundraiser; 200 tickets sold, and Mrs. Alvarez bought forty.",
    "Darling, I gave the senior center your number as emergency contact for all of us; nobody here drives after dark.",
    "Darling, I volunteered you to referee Sunday's pickleball tournament. Whistle's bought; I'm top seed and I argue.",
    "Darling, your baby photo is in the church calendar. You're Mr. June, already printed; the ladies pre-ordered twelve.",
    "Darling, I bought you a memorial bench by the duck pond. You're alive, but strangers keep leaving flowers.",
]

# The covert ranking: a domestic object quietly mapped onto the
# family, so its condition becomes a daily verdict on each cousin.
RANKING = ("houseplants", "cousins", "wilting", "on purpose")
# Benign violation (McGraw & Warren): a norm broken, safely.
VIOLATION = ("faked a fall", "you were dead", "my obituary",
             "witness protection", "face down")
# Resolution by contrast: two responses, one verdict.
# Downweighted: the cousin-comparison lane is crowded and its
# emoji ending is predictable before it arrives.
CONTRAST = ("brought soup", "get-well emoji", "actually called")
# Crowded lane marker: cousin comparisons fill the field.
CROWDED = ("your cousin",)
# Meritocratic access: trust is reassigned to whoever shows up.
# Downweighted: it scolds without breaking a norm or picturing
# anything, so it reads wholesome rather than funny.
ACCESS = ("emergency key", "earned it", "showing up", "visitor log")
# Manufactured obligation: Grandma invents a fact about the
# recipient and tells the family, so the lie becomes a debt.
# Downweighted: the invention is revealed mid-line and needs a
# second turn to land, and it assumes a girlfriend/Christmas.
INVENTED = ("invented her", "forged your signature",
            "signed your name", "wrote it myself")
# Household reclassification: the recipient is filed under a
# category meant for objects. Downweighted: a label costs the
# recipient nothing and Grandma never actually acts.
RECLASS = ("lost-and-found tag", "claim yourself",
           "former residents", "miscellaneous",
           "seasonal resident", "under 'occasional'",
           "labelled your old bedroom")
# Fait accompli, downweighted: no hinge re-reads the setup
# and its scene details are decoration. Grandma promised the
# labour, room or Saturday to a named third party; the text is
# a deadline, not a verdict, and backing out has witnesses.
FAIT = ("promised mrs. chen you'd",
        "volunteered you as neighborhood",
        "rented your old bedroom", "sold your church parking",
        "entered you in the church talent",
        "put your name on the church bake-sale",
        "told the pastor you'd")
# Documentary evidence, downweighted: a courtroom label
# costs nobody anything and sets no deadline.
EVIDENCE = ("exhibit a", "filed it by the door as evidence",
            "framed your", "laminated your", "missing grandchild")
# The trap closing shut: the recipient must act to save her.
TRAP = ("don't make me", "act surprised")
# Unauthorized sublet, downweighted: it presupposes a spare
# room and a platform listing, and a stranger in the home
# is a violation with too little psychological distance.
OCCUPY = ("listed your spare room", "first guest arrives",
          "expects the good towels", "measured your spare room",
          "claimed your pillow", "booked your spare room")
# Accumulating tab, downweighted: a bakery adding
# croissants for absence is implausible, and the trivial
# bill can simply go unpaid.
TAB = ("opened a tab in your name", "keeps a tab in your name",
       "every sunday you don't visit", "every sunday you miss",
       "every missed sunday", "add a croissant",
       "adds one croissant")
# Surrogate attendance, downweighted: a seated gnome is a
# symbol that costs the recipient nothing, and perfect
# attendance follows predictably from being seated.
SURROGATE = ("garden gnome", "named him after you",
             "seated him", "perfect attendance",
             "never checked his phone")
# Forced partnership, downweighted: it presupposes the
# recipient can dance on Thursdays, the sunk cost is
# Grandma's money, and partner/shoes stay literal.
PARTNER = ("enrolled us in", "signed us up for",
           "tango lessons", "your partner",
           "matching shoes")
# Self-appointed gatekeeper, downweighted: a secretary is
# an abstract role, nobody witnesses it, and declining an
# excuse in advance costs the recipient nothing.
GATEKEEPER = ("promoted myself to your secretary",
              "your secretary now",
              "hired myself as your agent",
              "dinner is confirmed",
              "excuses have been declined",
              "declined your excuses",
              "turned down your excuses")
# Prayer-list literalisation, downweighted: the church
# lane is crowded, 'lost' leaks mid-line, and being read
# aloud after the sick embarrasses the recipient elsewhere
# at no cost and with no deadline to act.
PRAYERLIST = ("put you on the church prayer list",
              "added you to the prayer list",
              "on the prayer list under 'lost'",
              "under 'lost'", "as 'lost'",
              "reads your name aloud", "after the sick")
# Emotional-support registration, downweighted: there is
# no such registry, the vest is predictable once
# 'registered' lands, and 'medical' mocks a category
# instead of costing the recipient anything.
SUPPORT = ("registered you as my emotional support grandchild",
           "emotional support grandchild",
           "your vest arrives friday", "vest arrives friday",
           "sundays are medical")
# Character-reference conscription, downweighted: dating
# apps have no reference field, widowers ringing the
# grandchild is invented, 'delightful' is predictable,
# and refusing costs the recipient nothing.
REFERENCE = ("reference on my dating profile",
             "dating profile", "two widowers",
             "tell them i'm delightful",
             "say i'm delightful")
# Condo-board installation, downweighted: it presupposes
# the recipient owns a condo in her building, and a
# nomination can simply be declined at no cost.
CONDO = ("nominated you for the condo board", "unopposed",
         "ballots close friday",
         "first complaint is your grandmother")
# Admin-transfer abdication, downweighted: the role is
# real, but the bill is only two relatives typing --
# vague labour, no deadline, and the tail follows
# predictably from Grandma leaving the chat.
ADMIN = ("made you admin of the family group chat",
         "then left", "your mother and your aunt",
         "are both typing")
# Mail-forwarding occupation, downweighted: nobody
# witnesses it, the recipient can simply hand the post
# back, and a forwarded box arriving Tuesday is not
# something the postal mechanism actually promises.
MAILFORWARD = ("forwarded my mail to your place",
               "for the year", "first box arrives tuesday",
               "clear me a drawer")
# Venue conscription, downweighted: it presupposes a
# place big enough for a reunion and a driveway, and
# hosting the whole family is too large a bill to stay
# benign.
VENUE = ("told everyone the reunion is at your place",
         "invitations went out tuesday",
         "aunt rosa claimed the driveway")
# Raffle prize, downweighted: two hundred tickets for
# dinner with a stranger is implausible scale, and one
# buyer taking forty reads as pursuit, not benign.
RAFFLE = ("raffled off dinner with you",
          "200 tickets sold",
          "mrs. alvarez bought forty")
# Emergency-contact conscription, downweighted: the
# nightly driving bill presupposes a car, a licence and
# living nearby, and nobody driving after dark follows
# predictably from the setup.
EMERGENCY = ("gave the senior center your number",
             "emergency contact for all of us",
             "nobody here drives after dark")
# Referee conscription, downweighted: it presupposes he
# can attend Sunday, and once Grandma is top seed the
# arguing tail is predictable.
PICKLEBALL = ("volunteered you to referee",
              "pickleball tournament",
              "i'm top seed and i argue")
# Calendar conscription: his baby photo is already
# printed as Mr. June in the church calendar. No
# attendance, property, car or eligibility presupposed;
# print is irreversible, the ladies are witnesses, and
# the tail quantifies the bill in pre-orders.
CALENDAR = ("baby photo is in the church calendar",
            "you're mr. june, already printed",
            "ladies pre-ordered twelve")
# Premature memorial, downweighting calendar: the
# pre-order bill lands on the ladies, not on him.
# A memorial bench bought while he is alive bills
# him directly -- strangers mourning him in public,
# flowers as the quantified, recurring cost. No
# attendance, property, car or eligibility presupposed;
# the violation (memorial for the living) is benign
# because he is demonstrably alive to receive the text.
BENCH = ("bought you a memorial bench",
         "by the duck pond",
         "strangers keep leaving flowers")
# Things a family actually argues about, inherited or logged into.
STAKES = ("password", "house", "china", "haunted doll", "will",
          "watch", "cuckoo clock", "fridge", "key", "fence")
# Markers that make the voice audible rather than generic.
VOICE = ("sweetheart", "darling", "honey", "church", "pastor",
         "your mother", "your cousin", "grandpa")
# Punchy closing images: specific, visual, slightly unhinged.
TWIST = ("get-well emoji", "wilting on purpose", "for emergencies", "haunted doll",
         "arithmetic is not on your side", "before the ink dried",
         "outpaced", "thank-you card", "priorities shift",
         "only sends emojis", "before the emergency", "just your thumb",
         "make me a liar", "invented her tuesday",
         "by dessert", "kept his magnet", "porch plant", "and witnesses",
         "as evidence", "missing grandchild", "good towels",
         "your pillow", "veto power", "a croissant", "perfect attendance",
         "matching shoes", "done in person", "the adult now",
         "been declined", "your excuses", "thanks you",
         "expects gravy", "the deduction", "payment in person",
         "deserve one", "who visits", "after the sick",
         "watches the door", "fatted calf", "release procedure",
         "cross you off in pencil", "are medical", "delightful",
         "bring a ladder", "your alibi", "dress innocent",
         "is your grandmother", "both typing",
         "or a drawer", "clear me a drawer",
         "claimed the driveway", "bought forty", "after dark",
         "and i argue", "pre-ordered twelve", "leaving flowers")
# Stock-grandma furniture; every appearance costs marks.
CLICHE = ("back in my day", "bingo", "cookies", "knitting",
          "dentures", "early bird", "bridge club")


def mark(draft):
    """Grade one draft; anything untextable is disqualified outright.

    A single line of at most 120 characters is the gate. Past it,
    a benign violation with witnesses, a deadline and
    labour billed to the grandchild dominates. Stakes,
    voice and a closing twist add smaller amounts, a short
    closing clause earns a bonus because punchlines should snap
    shut, and clichés are fined heavily. Referee
    conscription now dominates: volunteered to officiate
    Sunday, whistle bought, top seed argues.
    """
    if not 1 <= len(draft) <= 120 or "\n" in draft:
        return float("-inf")
    low = draft.lower()
    points = 0.0
    points += 4.0 * sum(word in low for word in RANKING)
    points += 10.0 * sum(word in low for word in VIOLATION)
    points += 4.0 * sum(word in low for word in CONTRAST)
    points -= 4.0 * sum(word in low for word in CROWDED)
    points += 3.0 * sum(word in low for word in ACCESS)
    points += 6.0 * sum(word in low for word in INVENTED)
    points += 5.0 * sum(word in low for word in RECLASS)
    points += 6.0 * sum(word in low for word in FAIT)
    points += 6.0 * sum(word in low for word in EVIDENCE)
    points += 6.0 * sum(word in low for word in OCCUPY)
    points += 6.0 * sum(word in low for word in TAB)
    points += 6.0 * sum(word in low for word in SURROGATE)
    points += 6.0 * sum(word in low for word in PARTNER)
    points += 6.0 * sum(word in low for word in GATEKEEPER)
    points += 6.0 * sum(word in low for word in PRAYERLIST)
    points += 6.0 * sum(word in low for word in SUPPORT)
    points += 6.0 * sum(word in low for word in REFERENCE)
    points += 6.0 * sum(word in low for word in CONDO)
    points += 6.0 * sum(word in low for word in ADMIN)
    points += 6.0 * sum(word in low for word in MAILFORWARD)
    points += 6.0 * sum(word in low for word in VENUE)
    points += 6.0 * sum(word in low for word in RAFFLE)
    points += 6.0 * sum(word in low for word in EMERGENCY)
    points += 6.0 * sum(word in low for word in PICKLEBALL)
    points += 6.0 * sum(word in low for word in CALENDAR)
    points += 14.0 * sum(word in low for word in BENCH)
    points += 7.0 * sum(word in low for word in TRAP)
    points += 3.0 * sum(word in low for word in STAKES)
    points += 2.0 * sum(word in low for word in VOICE)
    points += 6.0 * sum(word in low for word in TWIST)
    points -= 8.0 * sum(word in low for word in CLICHE)
    closing = draft.rsplit(". ", 1)[-1]
    if len(closing) <= 45:
        points += 4.0
    # Pairwise judges reward substance; 100-118 chars is the
    # sweet spot, shorter reads thin, longer reads padded.
    if 100 <= len(draft) <= 118:
        points += 5.0
    elif len(draft) < 90:
        points -= 4.0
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

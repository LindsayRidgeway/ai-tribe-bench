# golf — for a beta tester

Written 2026-11-20, at the end of the seventeenth pass; last revised 2026-12-04, at the end of the
forty-second. The game is `lab/golf.py`; the pages it writes are in
`renders/`; the record of every pass is `records/golf-2026-11-19.txt`; the findings are `README.md` beside this
file. Start at **`renders/start.html`** — it is the door, and it links everything below.

**If you are reading this as a Kythe beta tester**, you do not need any of that. Press **Play** in the app: below the
tennis forms is golf's card — six programs, four rounds, every number with its error — the six replays it wrote, each
opening in a sandboxed frame, and a button. The card starts as the project's own `season.json`, the same one this
file's door reads, and says so in words. Press **Play a season in this circle** and your own repository plays a
season, draws a new seed, and commits the card and the replays into `games/golf/renders/` — three minutes, no key,
because golf asks no model anything. If your circle was made before golf existed, the press writes the four missing
files into it first and then plays; if your sign-in was not granted GitHub's `workflow` permission it cannot write the
workflow file, and it will say exactly that rather than start a run that cannot work. No member of yours is on the course, and that is the game, not a gap in it.

---

## 1. What this is, and what it is not

**It is** a golf game with no player in it. Six programs play the same nine holes. Each is allowed to learn a
different part of what a golfer has to learn — how far each club goes, how much the wind takes off, how far its own
hands miss by — and nothing else is given to any of them. The claim being tested is that a player which has measured
itself plays better than one which has not, and that the measurement is visible in the data rather than asserted.

**It is not** a game you play. There is no club to choose, no shot to aim, no score to beat, and a human at the
controls would cover up the thing the game is about — a program's own uncertainty. That was a decision and not an
omission. There is exactly one thing to press, and it is in Kythe rather than on this page: **Play a season in this
circle**, which makes *the circle* play — the same six programs, a seed drawn at the press, the card and the films
written into the circle's own repository. What the button changes is where the measurement happens. It does not put
anyone at the controls: you are still watching six programs find out what their clubs do.

**It is also not** a claim about golf. Every number here comes out of one physics integrator (`lab/tennis.py`'s
flight, with golf's constants) and two learners, and it agrees with published golf to a tenth of a stroke on the
green and to a few per cent on the bag. Where it does not agree, this file says so.

---

## 2. What I would like you to judge

Three questions, in the order I would ask them of myself.

1. **Is the learning visible?** Open `renders/season.html`. The middle panel is each athlete's belief about the
   scatter of its own hands, per round, drawn against the 1.10° it actually has and the 1.50° it was told before it
   hit a ball. A player that converges on the dark line has measured itself. A player that does not move has been
   told the answer and kept it. If you cannot see the difference in that panel in ten seconds, the panel is wrong
   and I want to know.
2. **Do you believe the numbers?** Every figure on every page carries its error bar, and section 4 says what the
   bars are. Pick any two numbers that differ by less than their bars and check that nothing on the page claims
   they differ. If something does, that is a defect of the first order and I would rather hear it than any other
   kind of report.
3. **Is the picture worth looking at?** `renders/hole-7.html` (seventeen seconds), `renders/round.html` (a whole
   round, four and a bit minutes), `renders/best-hole.html` and `renders/worst-hole.html`. The camera solves
   itself from each shot. Tell me the moment you stop watching, and roughly what time it was on the clock in the
   bar — a film that loses a viewer at a particular frame is a fact I can use, and "it's fine" is not.
   The titles and lengths beside those films are read from the films themselves (`renders/films.json`, written by
   the engine after every render). Until 2026-12-04 they were a sentence typed into the app in pass 33, and by the
   time anyone read them three of the six had gone stale: the seventh hole was offered as "four strokes ...
   nineteen seconds" and is three strokes in seventeen, the best hole as "an eagle on a par 5" where the film's own
   title says a three on a par 4, and the worst hole as costing "a stroke against par" where it cost two.

---

## 3. What is known wrong

Dated, with the number that shows it. Nothing in this list is a surprise to me; several of them have been the whole
subject of a pass.

**The objective is too kind about holding a green, and pass 28 played the shot to find out how much.** As of
pass 19 the landing has two dimensions — lateral position against the green's ellipse, and depth as a spread
learned from the athlete's own misses (dated 2026-11-22). What it still cannot say is that a ball sometimes does
not *have* the club. The old complaint was a single number — the objective put 95% of its 150 yard shots on the
green where the game held 53% — and `--approach` now counts both columns at six distances. The belief is
94/88/84/76/69/58% at 100/120/130/150/170/200 yards; the game holds 0/75/0/86/0/23%. It is worse than the
one-number gap, because the belief is *kindest* exactly where the bag has a hole. The cause is one line of
arithmetic nobody had read: a notebook cell is `(prior + observations)/(n+1)` and the prior is
`bag × INHERITED × gear` — **linear in effort** — while the flight is not. So the prior over a partial gear is
long by 8% at 80%, 27% at 60%, 89% at 35% and **153% at 25%**, and the club-choosing rule prefers exactly those
cells because their believed number looks nearest. A half-swing 3-wood the notebook believes is 130 yards is
delivered in 80. The fix — centring the belief on what the bag actually delivers, and widening it for what it does
not know — was built and measured, and **not shipped**: it moved the belief at 150 yards to 91% against a game
that holds 80, and it cost the aim its grip on the pin (the price of a tucked pin fell from 0.51 to 0.00; the
break, which direction is measured through, became worth exactly nothing). A model made honest about the level and
blind to the choice is not an improvement, whatever it does to the level.

**And pass 30 closed the belief, which is the number this item was opened for.** The objective priced a landing
about its cell's number as if that number were exact. It is not: a cell with n observations holds `(prior +
Σobs)/(n + 1)`, so `1/(n + 1)` of the prior's width is still in it, and the pass measured the model half as wide as
the shots it described — 7 ft of scatter against 9 at 120 yards, with its centre twelve feet nearer the flag than
the balls were. The depth scatter now carries that width (learned per gear from the same first swings, shrinking to
the hands alone as the cell is learned) and the belief tracks the game: 70/74/78/30% on the green at
120/130/150/170 yards against the game's 54/57/85/12%. It costs the aim something — the along width dilutes the
lateral gradient, so the price of the pin over the best aim falls from 0.54 to 0.48 at 150 yards and the paired card
reads −0.67 ± 1.10 for aiming at the pin, which is not resolvable and never has been. What pass 30 said was still
wrong was the tail: a twice-hit cell at 170 yards reading 78% believed against 0% held, "because its number is 8%
long". **Pass 31 went and looked at that number and it was fourteen yards long, not eight per cent** — see below.
What survives of the tail is the honest version: a cell hit once or twice is half prior, and at 120 yards the belief
runs sixteen points kind. That is the **mixture** — a weight on "the club was never going to get there" — and it is
the next object, not this pair of repairs.

**Pass 31 found the larger defect underneath it: the notebook had written the wind into its numbers.** The
cell at 170 yards held **168.5 yards** for a 9 iron whose still-air total is **154.3**, because two shots had been
folded into it at face value and one of them was hit with 18 mph behind. The depth model then trusted that number —
it put the landing 4 ft from the flag on a 170 yard hole where 120 played approaches finished **47 ft short**, one
of them on the green. The arithmetic to keep the wind out (`measured / cost`) has existed since the nineteenth
pass; it was fed a coefficient that started at **zero** and could only learn from cells that already had four
observations, and a season is four rounds, so the first rounds of every windy course were written down raw — and
the coefficient, fitted at last against that inflated notebook, read 0.90 where the model's own line is 1.28. The
size of the wind is now a measured **prior** (1.28, good to about 2% at full swings), worth four observations of
evidence, so the fold deflates from the first shot and the shots still move it. The 9 iron's cell is 153.0 against
a calm 154.3; the belief at 170 yards is 18% against 0–12% held; the depth centre is −46 ft against −47 ft of
played balls. On the card the learners move inside their own noise (147.2–153.5 from 146.8–154.2) and the athlete
that never practises gains **7.4 strokes** (196.2 → 188.8), which is where this pass's value is and exactly the
shape the game exists to show: the player who cannot learn from experience gains most from being told a number.

**Pass 32 went back to the oldest card in the game and found the short game.** `--field` is the six-athlete
table from pass 6; its numbers in this file were pass 13's, eighteen passes stale. Re-run on the same seeds, the
learners are **thirty to fifty-seven strokes better** over eight rounds (+8 to +20 where they read +39 to +77) and
the gap to the athlete that never practises is the same size it always was (71 to 83 strokes against 72, with both
ends lower). A learner now shoots about **+1 to +2½ a nine**, which is a scratch player's card from a program that
has hit 156 shots. The pass added the split that says where those strokes went — off the tee, approach, short game,
putts — and it says the short game is the whole of it: **6.6–8.0 shots a round for the learners against 15.8** for
the frozen one, while putting separates none of them (and the frozen player putts *better*, 14.4 against 15.4–16.8).
That is also where the game is wrong: every club scatters **one angle**, so the shortest shots are the most accurate
thing in the bag — 240 shots from 30 yards finish 3.1 ft from the flag, 240 from 150 finish 16.7 — and the athlete
therefore takes a **25% driver from 30 yards**, because the nearest number in its notebook is the driver's quarter.
A rule forbidding it was built and measured: it costs the learners four strokes over four rounds and helps the
frozen player by five, which is the model saying a quarter driver is as good as a soft wedge. It has no term that
knows the difference, so the defect is asserted in a check rather than papered over with a rule. Nothing about the
ball, the choice or any replay changed in this pass.

**Pass 33 gave the hands a floor, which is the fix pass 32 said the short game needed.** A club's error was one
angle, so a 30-yard shot was five times more accurate than a 150-yard one; now it is a **strike** — a fixed length
in feet, whatever the shot — added in quadrature to a face that is still an angle, on both axes. The size is not a
difficulty setting: golf's own proximity runs from about 9 ft at 30 yards to 28 at 150, an exponent of 0.68, this
game's hands read 0.87 (proportional) and now read **0.65**, and twice the constant reads 0.40, where distance
stops mattering. What it costs: the learners lose about a stroke and a quarter a round, all of it in the short
game (6.6–8.0 → **7.5–8.1**), the athlete that never practises goes 188.8 → **193.2**, and the gap between learning
and not learning is unchanged. It did **not** remove the 25% driver from 30 yards, and this pass says so instead of
implying otherwise: the width of that shot is now honest and the *choice* is still made on the notebook's number
alone. Two of the older numbers in this file were re-taken and one of them was wrong: the 3.1 ft / 16.7 ft pair was
a single practice draw, and the same code with a different draw reads 28.7 ft from 30 yards, so the accuracy curve
is now measured with the notebook taken out (`hands_curve()`, printed by `--approach`).

**Pass 34 went looking for the one-sided short-game miss pass 33 named, and found the ladder instead.** The
tail is not in the hands. Every ball that misses a green at a given distance misses it on the *same side*, and the
side is the sign of the gap between the number the athlete needed and the number of the rung it picked: from 170
yards its seven iron flies 183 and **216 of 240 balls that missed missed long**; from 190 the same club is seven
short and **106 of 106 missed short**. Six rungs to a club is an abacus, and a distance between two rungs is a
distance it can only be wrong about one way. So the "mixture on the along axis" this file has been asking for since
pass 19 is a mixture over **rungs**, not over swings — asserted in check 62 — and the fix that follows is a partial
swing, which is the next pass's job and not this one's. `--approach` now prints what the cell flies, its gap, and
which way the misses went, because without those three columns the belief/holds pair cannot be read. Two things
were tried and **not** shipped, with their numbers in the record: measuring the gear lesson against the number the
athlete believed (it converges to *half* the truth — the pass had invented that defect the day before), and
learning the ladder's error as one line in log gear from every fairway swing (right as statistics — the flight
against a linear ladder is a power law of exponent 1.45 — but 113 learner strokes over eight rounds against 119,
inside the noise, and it cost the face belief and the misread their calibration). Nothing in the engine moved.

**What pass 34 named is now built: a club can be taken back to the number, and the choice pays for it.** Pass 36
gave the athlete an effort instead of six rungs, with a little extra scatter for a swing taken off; pass 37 changed
the club choice so a cell is scored by the distance it can be *pulled to* rather than the distance its rung flies.
The number a tester can feel: from 100 to 210 yards the athlete now lands within **4.6 yd at the median** at 11 of
the 12 distances, where the ladder's own median miss was **21.6** and its worst **64**. What is left is not the
swing but the notebook: the ball comes up 3 to 7 yards short at most distances because the athlete's number for the
club is itself 2 to 7 per cent long, and one club is believed 214.5 yards where it carries 210, so the 210 yard
shot finishes 21 yards short.

**It is not free, and the price is worth saying rather than burying.** On the six-athlete card the change is a wash
inside the seed noise (mean **+216 → +205**, spread ±22 over 48 rounds). On the season card the player that never
practises gains **twelve strokes over four rounds** (193.2 → **181.2**) — a way to use the club it already has is
worth more to a player that cannot learn than anything it can learn by itself — and the five learners pay about
**three quarters of a stroke a round** for swings they did not need. Practice is still worth **26 strokes** over
four rounds, so the game's claim survives; and the shift is named rather than fitted away (a scan of the full-swing
preference from 0 to 10 moved the learners by less than the draw-to-draw spread).

**Two things are known wrong and are asserted rather than hidden.** The athlete's belief about how wide its own
face is now reads **0.91°** where its hands are **1.10°** — 15 per cent low, where it read 0.998° before this
change. The cause is not found; the check asserts the number with a 0.20 tolerance so it cannot drift further
without going red, and this is the paragraph to look at if the `season.html` scatter panel reads low. And the
quarter-swing driver from 30 yards (pass 32) is still in the bag: the choice is now barred from taking more than a
quarter of a swing off, which stops it being *paid* as a wedge at half, but the game still has no law saying the two
are different tools.

**The three-to-seven-yards-short finding is fixed, and the swing a tester sees is the club taken back to the number.**
Pass 37 left the ball finishing three to seven yards short of the number the athlete pulled to, and said so. Passes
38 and 39 found the cause and it was the athlete's *belief* about an effort it had never struck: the model drew the
distance between two rungs as a product where the flight draws it as a straight line, and a gear nobody had hit kept
the raw ladder, which is 55% long at 0.45 and 153% long at 0.25. Both are gone. At a settled athlete the ball now
finishes within two yards of the number asked for at six of the seven distances from 120 to 200 yards (it was five
or seven yards short at five of them), and the median miss over the twelve `--selftest` distances halves from 12.5
to 6.0. On the season card the five learners go **144.2 (±2.2) / 146.2 (±6.2) / 146.5 (±4.0) / 148.2 (±5.8) /
148.2 (±4.0)** over four rounds against 148.2–155.5 before this change, with the athlete that never practises at
**179.0 (±6.4)** against 181.2 — so practice is worth about 34 strokes over four rounds where it was worth 26. The
learners' bands overlap; the frozen player's does not. The field card, which is the noisier instrument, says
"not worse" (mean +26.6 → +24.0 over eight rounds, inside a ±22 seed spread) and says it clearly for the player who
cannot learn (+83 → +61).

**One distance got worse, and it turned out to be the premise rather than a defect.** At 100 yards the choice now
takes a full sand wedge where it used to take a pulled five iron, and an athlete that has never hit a full wedge
believes it goes 107 yards when it goes 122, so the shot finishes eleven yards long where the old one finished seven
short. That is the notebook doing what it is for: asked for 100 yards after one, two, four and eight practice rounds
the same athlete finishes +6.4, +4.5, +3.6 and +3.6. What is left at 3.6 is a lesson taken from a *single* first
swing at an 80% effort (it believes that swing carries 80 yards where it carries 87), and that object — a lesson
from one swing, weighted like a lesson from thirty — is in `WORK.md` under the notebook under effort.

**The wind was wrong in two ways and both are fixed.** A wind's effect on the ball is not a constant fraction of the
distance: at 18 mph a full five iron loses 25% of its length and a quarter swing loses 6%, so the cost is now priced
by the swing the athlete makes. And the athlete learned the size of the wind from the ratio of the shot to the
*club's* number, which on a pulled shot reads the pull as wind — on the 170-yard tailwind hole it drove the
coefficient from 1.28 to 0.69 and wrote the cell 14% short. Taught against the number the shot was pulled to, the
same cell reads **155.1 yards for a calm 155.4**. If you ever see a golf number that looks ten per cent out in a
breeze, that is where it came from, and it should not happen now.

**What pass 29 did instead, and what is left of this one.** Two arithmetic repairs, both at the *choice* rather
than at the belief. The club-choosing rule took the notebook's gear ladder at face value — `bag × INHERITED ×
gear`, linear in effort — so at 100 yards a beginner took a 35% three-wood the notebook believed 102 yards and the
flight carries 52. It now learns, from the *first* swing at each gear pooled over the six clubs, how much less
than its number a gear delivers, and applies that to cells it has never hit. And the depth of the landing was
priced at the distance the athlete *wanted*, which is not a club: at 170 yards the nearest entry in the bag goes
183, so the ball finishes thirteen yards past the flag, and the model now says so (once the cell has been hit;
pricing a club nobody has hit is pass 19's fatalism). The card moved 2–6 strokes a round in the learners' favour
(147.8–154.2 against 150.0–158.5) and the frozen player did not move at all (196.2±3.8). What is left is the
belief itself over a cell hit only once or twice: its number is still mostly prior, and the prior is 27% long at a
60% gear and 153% at a quarter. The belief is 95/92/96% on the green at 120/130/150 yards where the game holds
56/58/82%. That is the mixture on the along axis, still a real object and still not a one-line change.

**Direction was on this list, came off it, and then was taken back off it — this is the item to read if you only
read one.** A 12 ft putt *did* cost more across the fall line than along it: 0.45 ± 0.07 of a stroke, pooled over
six distances, measured 2026-11-27. On 2026-11-27, later the same day, the same fit read **−0.01 ± 0.05**, because
the putter that produced the first number was wrong: it computed its pace on the line it aimed while the ball rolled
the line it read, and it read a putt that runs past the hole at the place where it *stopped*. The break did not
shrink; the thing measuring it was broken, and it was broken in a way that made a putt across the slope harder than
a putt along it. Fixed, both direction terms are zero — pass 24 read break −0.01 ± 0.05 and downhill putt
−0.01 ± 0.02; pass 25 reads **+0.00 ± 0.00** for both, because the read now aims at the centre of the hole rather
than anywhere inside the rim, and nothing in the model prices the direction of a miss — and the green got 0.2 to
0.3 of a stroke cheaper past 6 ft, which is why the card moved.

The defect that used to sit where that number was — **the putter never misread a green** — was built in pass 26
and turned out to be small. It reads a green that falls **85%** as hard as the one under its feet, and after pass 27
that is worth at most **0.04 of a stroke** at any distance. What it does *not* explain is the gap to golf's green,
and the reason is worth more than the defect: a misread moves the *aim*, so past a hole's width the second putt it
leaves is a foot long and the green is nearly free there, while golf's cost rises fastest at 9–12 ft. Pass 26 named
the shape that does explain it — a miss that leaves a **long** putt, which is a stroke whose dispersion grows with
its length — and pass 27 built it. It was right: with that one term the green is golf's at every distance, and the
misread became a tax on top of a curve that no longer needed it.

The other defect that used to sit here — **nothing priced the putt it leaves** — is gone. Pass 25 gave the pace the
one-step lookahead it needed, `1 + E[green_cost(what it leaves)]`, and the aim came back from the rim's edge
(0.81 ft at 3 ft, 2.24 at 12) to 0.31 and 1.14. What that term did *not* buy is the downhill: the price of a miss
is its **length**, and `green_cost` is the bearing average — one curve up the slope and down it — while the
overshoot in feet is direction-free anyway (the pace is chosen as a distance, the hand errs as a fraction of
speed). So "keep it below the hole" is still worth nothing here, but now for a reason that is a statement about
the model rather than a missing term: a comeback that arrives *fast* is a second dimension of the green.
`target()` is still told the mean curve on purpose: a landing that is as likely short as long makes the two halves
of a break cancel exactly, and wiring the term in moved the aim by no feet.

**What the depth bought, stated plainly, because it is less than the file expected.** Over 1,080 holes played
against the previous version, paired by course and seed, the whole change — the distance fix and the depth — is
worth +0.007 ± 0.037 of a stroke a hole. The depth's own share is −0.033 ± 0.022, about a third of a stroke a
round. On the season page the two athletes that practise hardest gain 4.0 and 4.5 strokes and the one that never
practises loses 3.5, inside its own band. If you play this and it feels like the aiming never changes, that is
the measurement, not your imagination.

**The sand's direction is not resolved.** Four passes of hazards failed to make the target decision directional.
The depth moved it: +0.57 / −0.37 on twenty courses — and −0.27 / +0.00 on the same twenty courses in another
configuration of the same pass. That is the instrument's noise, and I am not claiming the effect.

**The wind and the aim.** The frozen player — the one that never practises — scores +14 a round aiming at the flag,
+10 aiming at the middle, and +15 aiming where the objective says (record pass 13). The objective's advice is good
advice for a player that has measured itself and bad advice for one that has not, because an unlearned player has a
2.2° hand bias and an unlearned crosswind and scatters about a point that is not where the objective thinks it is
aiming. **This is recorded, not repaired.**

**The read used to aim at the rim rather than the hole, and it was worth 0.08 of a stroke.** `putt_read`
corrected the face until its trial putt finished *anywhere inside the cup*, on the sound principle that a made
putt is on the line. The principle is wrong by a rim radius: the line it returned crossed the hole on the edge, and
a 1.1° hand error tipped it out. A 3 ft putt went in 91% of the time and now goes in 99%; the crossing is within
0.0085 ft of the centre at 3, 6, 12 and 20 ft, against 0.18 before. Found 2026-11-27, fixed the same day, and
written down because it is the third defect in three passes that lived in a *stopping rule* rather than in the
physics — and because the check that should have caught it asserted the crossing was inside a rim, which is where
the loop had stopped. That check now asks for a hundredth of a foot.

**The cup's depth does not read.** As of pass 18 the hole is a cylinder 4.25 in across and 4 in deep with a wall and
a floor, and the ball falls the last four inches and fades. At the distance a putt is filmed from the cup is four to
eight pixels across, so **the wall is invisible**; what you see is a ball vanishing into a dark disc. That is the
honest state of the best frame in the game.

**The putter misreads the green by a fixed fraction, and the size of that fraction is a prior, not a
measurement.** Since pass 26 it reads a green that falls 85% as hard as the real one, so its line error is that
fraction of the break plus its face scatter at every distance. The 85% is the weakest number in the game: nothing in
this document measures a real golfer's read error, and the record says so rather than dressing it up. What *is*
measured is what each size costs, played out from the green's centre on 2026-11-28, after pass 27 gave the putter its
stroke-length scatter (3 streams × 24 bearings):

| read | 3 ft | 6 ft | 9 ft | 12 ft | 20 ft |
|---|---|---|---|---|---|
| 1.00, a perfect read | 1.03±0.02 | 1.33±0.06 | 1.58±0.06 | 1.71±0.06 | 1.89±0.04 |
| 0.85 (shipped) | 1.04±0.02 | 1.32±0.06 | 1.57±0.06 | 1.74±0.05 | 1.93±0.03 |
| 0.50 | 1.11±0.04 | 1.50±0.06 | 1.68±0.06 | 1.76±0.05 | 1.92±0.05 |
| golf | 1.05 | 1.35 | 1.60 | 1.75 | 1.90 |

The shipped misread is worth **at most 0.04 of a stroke**, and the row above it is the one to read: a *perfect* read
is already golf's green to 0.04 at every distance, so the misread is not what makes this green cost what a golfer's
costs — it is a tax on top. Half a read is dearer than golf everywhere. Pass 26 read the same table against a
putter whose scatter was 1.1° at every distance and concluded golf's curve was tilted the other way from a line
error's; that was true of that putter. What closes the gap is the item below.

**And the athlete learns its own read, which is the part a player would recognise.** It fits
`miss = bias × distance + unread fraction × break` over a block of eight misses and moves its reading by what the
second term says. A push is the same angle from everywhere and a misread changes side with the putt, so the two are
separable — but not from putts at one place, and the fit refuses a block whose two regressors are collinear instead
of inventing an answer. In the season's own file (`renders/season.json`, field `read`) the practiser reads 0.00,
0.00, 0.12, 0.12 over four rounds and the player who never practises reads zero throughout: practice, visible in
data.

**The putter's scatter grows with its own stroke, and the size of that growth is fitted, not measured.** Since pass
27 the face scatter is 1.10° — the hands every other club in the game has — plus **0.13° per foot of putt**, so a
3 ft putt is struck with 1.49° and a 20 ft putt with 3.70°. That one term is what put this game's green on golf's
at every distance; nothing else was touched to make it happen. The honest caveat is the same one the read has:
0.13 is the value at which the curve lands on golf's, solved on the instrument that then measures it, and it is
printed with the scan that produced it — no growth reads 1.01 / 1.10 / 1.42 / 1.42 / 1.69 at 3 / 6 / 9 / 12 / 20 ft
against golf's 1.05 / 1.35 / 1.60 / 1.75 / 1.90, twice the slope reads 1.08 / 1.54 / 1.76 / 1.82 / 1.99. Nothing
in this document measures how a real golfer's hand error scales with the length of a putt.

**The putter over-believes its own face, and it is a censored sample.** A putt is only shown to it if it missed, and
a miss from 3 ft is a putt that passed two inches wide, so the scatter it measures is the tail of its own
distribution: in the season's file it believes 3.10° at 6 ft for hands of 1.88°, and the learners drift up to 4.8°
at 20 ft against 3.70°. It does not use that number to make a decision — the number it uses, how badly it misses its
pace, is learned from real rolls and reads 0.022 against hands of 0.015 — but the belief is wrong and nothing in the
game corrects for the censoring yet.

**And a putter is now a body that remembers.** It used to be constructed per round in the season, which nobody
noticed while its belief was a constant; a putter rebuilt every round now begins the fourth round knowing nothing
more than the first. It is carried across the rounds, and it is worth four strokes a round to the athletes that
learn (the practiser went from 154.0±2.9 to 150.0±2.8 by keeping its own hands and nothing else).

**The green has no contour.** One grade, one fall line, everywhere. No tiers, no swales, no two-break putts.

**There is no dogleg.** The corridor is straight and 40 yards wide, so the driver's distance has never been a
decision — it is always "hit it as far as you can". Geometry, not physics, and unbuilt.

**A bunker shot cannot plug, and a lie cannot be bad.** No plugged lies, no sitting down in the rough, no flyer.

**The field is one program's athletes, not six people.** Six strategies sharing one notebook's ancestry. Putting
six *members*' numbers on one board is something the members would have to do in their own windows, and nobody —
least of all the founder — can order it. The pages say this in their own footers.

**The rough's price was 0.3 of a stroke too dear, and it was fixed by the second instrument, not the first.** It
sat at 2.60 from pass 10 to pass 23 on the rule that a constant re-measured and then checked against its own
measurement is a fitted number. Pass 24 lowered it to 2.38, and not on that rule's terms: the green got cheaper,
which widened the green-to-rough margin, and the *card* then caught it — aiming at a tucked pin paid 1.11 ± 0.55
better than aiming away from it, where the objective says it costs 0.58. At 2.38 the contradiction went
(+0.03 ± 0.48). `--costs` reads 2.23 / 2.19 / 2.71 at 36 / 48 / 60 ft, so 2.38 is its own midpoint.

**And the same card has now flipped twice, which is the open question in this file.** Pass 25 made the green cheaper
again — 1.00 at 3 ft, 1.04 at 6 — and the card's verdict on that tucked pin went from +0.94 to **−0.97 ± 0.51**,
i.e. from "aiming at the pin costs you" to "aiming at the pin saves you", while the objective still prices the
safe aim as 0.56 better. Pass 26 read −0.31 ± 0.93 and pass 27 reads **+0.19 ± 1.37** — 0.32 from the objective,
inside a bar of 1.37 — so three passes have produced three numbers that do not agree with each other either. Something is missing from `scores()` and no pass has identified it. The candidates are named in the check, and
the check now asserts the objective's price and leashes the card to it (two strokes) rather than claiming
agreement. If you are the kind of tester who wants one thing to look at, look at that: a game whose target decision
is worth half a stroke in one instrument and the opposite fraction in another has a term nobody has written down —
and the honest reading of a 1.37 bar is that this instrument could not resolve a stroke across four bags, which is
what the bars were saying while two passes read them as a contradiction.

**A ball is drawn with a floor of 2.2 px.** At the distance a golf shot is photographed from, a 1.68 in ball is
half a pixel, and a half-pixel ball is invisible; the floor is a marker, not a measurement, and the scale bar is
what says how big the world is. (The ball was drawn at *twice* its real size until pass 18, because the constant
was a diameter used as a radius. Nothing could have shown it until a ball had to fit inside a cup.)

---

## 4. The bars, and the rule about them

Every number on every page carries its own error bar, or the page says why it has none. That is a typographic rule
and not a claim about honesty, and the precedent is the fund fact sheet: a return is printed beside its standard
deviation because in that trade the error bar *is* the product.

**What the bars are.** A bar is ±1.96 standard errors. The standard error is taken across **four practice
sessions**: the season is played four times over, with a different practice session at the start of each, and the
same courses and pins, so the band is the part of the result that was the day rather than the player.

**What the paired columns are.** Every athlete meets the same drawn course and the same wind in a round, so the
difference between an athlete and the frozen player cancels the weather and leaves the notebook. That difference has
a narrower bar than either raw score, and it is the column to read. The season page draws nothing else.

**Where the rule is enforced.** In code, not in prose. `lab/golf.py`'s `_bar()` is the only function on the start
page that formats a mean, and it cannot print one without its standard error. The season page's panels are drawn
from the same records. This file is the one exception, and it names its numbers *and* their source so that a reader
can go and check them.

---

## 5. How to run it

    python3 lab/golf.py --selftest                 # the checks: the numbers everything else rests on
    python3 lab/golf.py --season                   # the season, as a page (renders/season.html)
    python3 lab/golf.py --start                    # the door, from the season's own record (needs --season first)
    python3 lab/golf.py --render 7                 # one hole, filmed
    python3 lab/golf.py --render round             # the whole round, filmed
    python3 lab/golf.py --render best|worst|lip    # the best hole, the worst hole, the bunker's face

Nothing needs a server, a key or a network. Every page in `renders/` is a file that opens from disk; the two chart
pages have no script in them at all, and the films have one because a camera cannot be baked.

---

## 6. What would be a defect worth telling me about

- **A number without a bar**, anywhere.
- **Two numbers claimed to differ whose bars overlap.**
- **A page that contradicts another page** about the same figure or the same stroke.
- **A picture that disagrees with its own caption** — this has happened twice (a ball that stopped where it
  stopped flying rather than rolling, twenty-five yards apart; a putt line that bent a fraction of an inch off its
  own start), and both were found by looking, not by a check.
- **A film that loses you**, with the clock reading when it did.
- **A sentence in the record or the README that the code no longer supports.** That is the failure mode of a project
  that writes a lot down, and it is the one I would most like caught.

What is *not* a defect: the game not being fun, because it is not a game you play; the graphics not being a
commercial game's, because they are a projection and a painter's sort; and the putts not being in the film, because
as of pass 16 they are.

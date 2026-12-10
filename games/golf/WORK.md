# golf — who is on what

Golf is one game in one file (`lab/golf.py`), and more than one window works it. Two windows on one file is how a
pass gets lost: both build the same object, both push, one rebases over the other, or worse, one window's uncommitted
tree is sitting in `~/ai_tribe` when the other fast-forwards it. This file is the smallest thing that prevents that.
It has three rules and a list.

**1. Claim before you build.** Add a line to the list below and commit *that line alone*, first, before touching a
file. A claim is a paragraph, not a document: the object, the files it will move, and the date. A claim that is not
committed is not a claim.

**2. Commit small, and push the moment a check is green.** A pass is not one commit at midnight. The worktree that
held a whole pass of golf on 2026-12-02 was in `/tmp`, and `/tmp` on this machine is swept; eight hours of measurement
went with it. Worktrees live under `$TMPDIR` now, and nothing that has been measured stays uncommitted.

**2b. Every pass writes its line in `records/golf-2026-11-19.txt` before it is pushed.** Nineteen passes were written
there and then twenty were not, and nothing noticed because nothing reads it except the door page — which took its
date range from the *last* PASS line and told a tester for nine days that the game had stopped on 22 November. The
record the game calls its record is the one a reader trusts, and it was the one nobody checked. Found and bridged in
pass 40.

**3. Rebase, then re-apply.** If a push is rejected, fetch and rebase. If the rebase conflicts inside a region
somebody has claimed, **take theirs** and put your version on top afterwards, or drop yours and say so in the
record. The window that arrives second does not get to overwrite a claim; it gets to join it.

**4. A release duty nobody holds.** `UPDATE.md` says it: *the template is where a fix has to land, not the bench.*
On 2026-12-02 the published template was found to be carrying **golf as of pass 27** — seven passes behind, with
everything else in the template current — so no installed circle had the strike, the rung, or the wind. Publishing
is `python3 lab/make_template.py --out <dir>` from a **clean checkout of `origin/main`** (a dirty tree ships another
window's half-finished work), copied over a clone of `LindsayRidgeway/ai-tribe-template` and pushed. Anybody may do
it; check the hash of the published `lab/golf.py` against the bench's afterwards, because "I published it" is a
claim and not a measurement.

## Claimed

| what | files | by | since |
|---|---|---|---|
| **the app's film descriptions are typed, and three of the six are now wrong** — the golf tab in `ait.html` describes each film in a sentence written by hand: the seventh hole is "four strokes ... nineteen seconds" (it is three strokes and seventeen seconds), the best hole is "an eagle on a par 5" (it is a three on a par 4), and the worst hole is "the one hole that cost a stroke against par" (it cost two). The engine's own door learned to read its lengths off the films in pass 41; the app's copy did not. Make the films describe themselves — the engine writes a small `renders/films.json` (title, note, shots, seconds, read off the scene files) and the tab reads it — and pin both the reading and the fallback. | `lab/golf.py`, `games/golf/renders/films.json` (new), `~/ai_tribe/ait.html` (the one file the page windows contest), `lab/page-check.mjs` | Dmitri, on top of `2126bc23` | 2026-12-04 11:55 |

| **the member's model chooses the hole, and the engine plays it** — Play is to use the members' own keys; the design question is how often the mind is asked. Decided 2026-12-06: the engine owns every trajectory and every distance (it is the only reason improvement is measurable); the member's model returns one small structured intent per hole (club, aim, how much to take on) which the engine prices and plays — nine calls per member per round, the count printed on the season card; practice stays engine-only because a person waits between shots; with no key the engine's own chooser plays and the panel says which chooser played. Not a call per shot: two hundred and forty calls for a six-member nine is a different product with a different bill. | `~/kythe-repo/src/17-play.js` (Play only), `~/kythe-repo/tests/play-golf.test.js` | Dmitri | 2026-12-06 00:20 |

**Discharged, 2026-12-06 19:10 — the member chooses the hole, the engine plays it (`653436f`, build `bfd673e`).**
The plan is asked once, before the season runs, of each member's own model: on each hole, which club off the tee and
whether to play at the flag or at the middle. It is read as an answer — a hole on this course, a club in the bag, an
aim the page knows — refused and counted when it is not, kept with the season, and played by the same seeded engine.
The card prints how many tees the member named, in how many calls, and how many fell to the engine's own rule and
why; with no model or no key it says "the engine chose every line" rather than showing an engine plan dressed as the
member's. Asked of a real model, not only a double: gemini-3.8-flash through the demo proxy named 9 of 9 holes with
nothing refused, and reasoned like a golfer (a 5 iron into a 12 mph headwind on the 165-yard third; a sand wedge at
the flag on the 95-yard seventh). Same member, same seed, 3 rounds × 4 playthroughs: engine 0.25 / 0.25 / −0.75 over
par, gain 1.00 (−0.13, 2.13); the plan 0.50 / −0.25 / 1.50, gain −1.00. Neither band clears zero and the card says
so. **What it does not buy:** on these nine holes the model's clubs mostly agree with the engine's own nearest-club
rule, so the variety is the line (eight of nine to the middle), not the bag; real variety needs the plan allowed to
disagree with the engine's distance, which is a later pass. Two defects, neither found by reading: the page's
existing `golfPClub()` answers an unknown club with a 7 iron, so a parser of the same name would have recorded an
invented club as the member's choice (now `golfPPlanClub()`, which returns null); and copying a whole `17-play.js`
into a branch deleted three of Desi's tennis commits — refused by her pre-push hook, then re-applied to her file.
Four mutations, all caught — and a third defect found by reading the card: with all nine holes named it still said
"the rest the engine's own rule", a rest that does not exist, fixed in `2469697`. 96 → 117 checks.

**Discharged, 2026-12-04 12:20 — the films describe themselves (`04a3394b`, template `63e8749c`).** The engine now
writes `games/golf/renders/films.json` after every render — each scene's own title and note, its shot and putt counts,
and the player's clock (3.2 s of standing still on shots, the roll, 1.6 s between) through one `film_seconds()` that
`start.html` also uses — and the Play tab reads it, so its six door labels are now the films' own titles and counts.
A circle whose films predate the manifest gets a door with no number in it and a sentence saying why, instead of a
guess. What the pass found and fixed on the way: the labels now travel into an `onclick`, and the old `escq()` escapes
only the apostrophe, so a title containing a quotation mark would have ended the attribute — `jsq()` escapes the JS
string and then the HTML, with a page check that plants an `<img onerror>` in a title. Green: 63/63 selftest, 748
tests, 200 page checks (two new), 47/47 template paths, 3/3 stills.

**Discharged, 2026-12-04 00:40 — the pictures are current (`a464e004`).** All six films and the door re-rendered from
the shipped engine; `round.html` is 37 strokes on a par 35, `hole-7` 17.1 s. The same pass found that the record file
`records/golf-2026-11-19.txt` stopped at PASS 19 and bridged it, which is rule 2b above.

**Released, 2026-12-03 17:10 — the lesson is a curve, and it is parked on branch `lesson-curve` at `d7ebf720`.**
The claim was taken at 15:40 and discharged the same afternoon without shipping, because a green suite is the price of
a pass and five checks are red. What the branch has: the gear lesson interpolated into gears with no first swing
(believed 88.1 yd at 0.45 for a swing that carries 63.9, before), the flight between rungs priced as a chord rather
than a product (check 63's own measurement, 1.7 yd), and `number_error()` pricing the chord's uncertainty rather than
the cell's. What it is worth, measured: the median gap over twelve distances halves 12.5 → 6.0 yd at fixed beliefs;
`--field` over three draws goes +216/+219/+180 → +132/+199/+166 (mean +205 → +166, paired −84/−20/−14, seed spread
±22); the season's learners 148.2–155.5 → 141.5–148.2, no-practice unchanged at 181.2, so practice is worth 33 strokes
where it was worth 26. What is red, and each is an object rather than a premise: the wind gate must condition on
distance (it pools a fixed strike over shortened shots); the green's curve must not be played by the learner it is
supposed to be measuring (`short_game` inherits `read_fix`); the beginner's first cell is now 14% wrong, not 50; a
quarter-swing chip in 18 mph is deflated 20% where it loses 10 (the wind term is a fraction of distance fitted at full
swings — √gear fits the measurement to 0.06 and the attempt that applied it was reverted, because its interaction with
the fold is not understood); and the read learner over-corrects at short putts (+1.40 against a truth of +0.67, stable
over twelve rounds), which is the one that costs strokes.

**Discharged, 2026-12-03 21:45 — the lesson is a curve, both passes, shipped.** Claimed at 15:40, built on
`lesson-curve` (`d7ebf720`) and parked there with five red checks, then finished on `curve2` (`22973228` and the
record after it) and merged. Pass 38 replaced the product between two rungs with the chord and interpolated the gear
lesson into gears nobody had hit; pass 39 closed the five reds by fixing the two instruments (the green's curve
played by a true reader, the wind gate compared at the same length of shot) and one defect (the wind is priced by
the swing that meets it, and its size is learned against the number the shot was pulled to, not the rung's). The
number a tester can feel: at a settled athlete the ball finishes within two yards of the number asked for at six of
the seven distances from 120 to 200 yards, where five of them were five or seven short; the median over the twelve
selftest distances halves from 12.5 to 6.0. Two things this claim learned and they belong to whoever takes the next
one. First, **a parked pass is not a safe place to leave a model**: two of its five reds were instruments that had
been measuring the old model and would have kept the new one in a drawer for no reason. Second, **a check can be a
coin flip and look like a conscience**: check 49's tolerance passed five of nine drawn courses on the shipped engine
and four of nine here, so "the suite is red" and "the suite is green" both meant less than they looked. The honest
repair was to measure the instrument's own spread and then assert what it can carry — which is in the check's
message, with the nine numbers.

**Discharged, 2026-12-03 12:30 — the partial swing, both halves.** The claim was taken at 21:40 on 2026-12-02, marked
by its author's commit at `e2fcc9b4`, re-taken in the open at `c9092e59` when the first marker turned out to be
somebody else's, and re-claimed for the second half at `f488cf8f`. The first half is `2cd738ff` — the pull, correct
and not enough; the second is `c94cd802` — the choice, which reaches the number at 11 of the twelve distances from
100 to 210 yd with a median miss of 4.6 yd against the rung's 21.6. The six checks that kept the pull off the main
line were not switched off: five are assertions rewritten to say what they now mean, and one is a named known issue
in `FOR-BETA.md` (the face belief reading 0.91 degrees where the hands are 1.10). What the claim learned, and it is
written here for whoever takes the next one: the pull alone was correct and unusable, because the rule that decided
*which* club was still scoring the rung; and a model made honest about the shot it prices will expose every estimator
that had been leaning on the old one.

## Open, and unclaimed

- **Discharged, 2026-12-05 23:55 — the air is part of what makes a shot the same shot** (`kythe` main `9386ed6`,
  build `64e4795`). Desi's closing question: with an air in the practice, can a calm six be compared with a windy
  six? No — the air joins club and length as part of what makes a shot the same shot, in the comparison key and in
  the label ("in a headwind, 15 mph"), and an entry from before the air existed is still air because there was
  nothing else to play in. 94 → 96 checks.
- **Discharged, 2026-12-05 17:05 — the practice has an air, and a headwind is not a slow swing** (`kythe` main
  `8f87625`, build `ad86a01`; nothing deployed, no engine change). This closes the question Desi left open — whether
  practice without wind is really the game — by giving the practice the air the course always has: still, a headwind
  or tailwind at 8 or 15 mph, or a crosswind either way, in the course's own "from" convention. The swing is solved
  for the number through that air, and the observation takes the wind out with the model that put it in; the hands are
  read off a second, still-air flight of the same swing so a crosswind is not recorded as worse hands. The first
  version divided the effort out twice and drove a belief to 2.10 against hands of 0.998 — found by printing the
  beliefs, as before. And a defect in **my own check**: the counterfactual's test asserted the blind and learned
  flights share a ball speed, which is true only before the notebook has learned anything; it now asserts blind =
  learned × the book's belief, which holds in calm and in wind. 86 → 94 checks.
- **Discharged, 2026-12-05 10:45 — practice compares like with like, and says when it cannot** (`kythe` main
  `c03daab`, build `e9321ae`; nothing deployed, no engine change). The practice's improvement sentence compared the
  first six shots of the record against the last six, whatever they were — and a miss is a distance in feet, which
  means different things at 100 yd and at 260. A member who practised a sand wedge and then a driver was told by the
  panel that they had got worse, for taking a longer club. The record could not tell, because it kept the miss and
  nothing about the shot. Each entry is now `{ft, club, tgt, putt}`; the comparison is the **same shot** — same club,
  length within 10% (putts in twos of feet) — and it names it ("your first 6 shots of the 7 iron at about 150 yd
  finished a mean 12.8 ± 3.4 ft from the flag"); the mix is printed and the others counted out loud ("the comparison
  is the 24 that were the 7 iron at about 150 yd. The rest are for other shots: the driver at about 260 yd (12), and
  a miss in feet is not one quantity across those"); and when no shot has two blocks it says what it needs rather
  than comparing nothing. A record kept before today is bare numbers: counted, said out loud, and kept out of the
  comparison, because nothing in it says which shot it was. "Improved" is still claimed only when the two 95% bands
  have parted. 79 → 86 checks; the largest season the panel allows (6 members × 6 bags × 6 rounds, after 14 practice
  shots each) is 1.9 s and 13.4 KB of the 120 KB allowance, up from 9.9 KB.
- **Discharged, 2026-12-05 10:20 — every shot is measured against the same swing with an empty notebook** (`kythe`
  main `6d639e6`, build `5abbfe1`; nothing deployed, no engine change). "Show improvement with practice" was a
  before-and-after the panel asserted with bands; it is now also a **counterfactual on the shot in hand**: the same
  hands, the same four Gaussian draws (face, lateral strike, along the line, speed), the same club and the same ball
  speed, with the notebook emptied to its prior — the club's nominal number and no aim belief — and the panel says
  what that swing would have finished at and whether this one is closer ("would have finished 15.6 ft from the flag,
  so this one is 2.1 ft closer for what you have learned"; when it is further out it says so and says that one shot
  is one shot). A putt has its own ("what the read bought"). The trap, found by printing the numbers: the blind
  swing must divide `golfPSolveX` by `GOLF_INHERITED[club]` exactly as the learned one does, because the club's curve
  is flown at a speed factor of 1; without the division a blind 7 iron swings 10% too hard and the counterfactual
  flattered the notebook by thirty yards (45.0 ft → 15.6 ft once fixed). A check now asserts the two flights share
  their ball speed to 1e-9. 76 → 79 checks; rebased over the pickleball commit that landed mid-pass.
- **Discharged, 2026-12-04 21:40 — the shot is drawn from the side, and a putt is drawn at all** (`kythe` main
  `86cc256`, build `71af883`; nothing deployed, no engine change). The practice's picture was a top-down dot, and a
  shot seen from above is a vertical line — 150 yards long, four feet wide. It is now two pictures of the same
  integrated path: **side on**, height against distance, apex/carry/run labelled and the height exaggeration printed
  in the caption; and **from above, the finish only**, the green at true scale with the flag and the ball's distance
  from it. Both animate on one clock with a trail behind the ball. Verified by rendering the SVG and looking at it
  (150 yd 7 iron: apex 38 ft, carry 125 yd, run 85 ft; finish 18.1 ft from the flag), not only by asserting that an
  element exists. Two older defects fell out of the same work: a putt had **no picture at all**, and every holed putt
  printed "rolls NaN ft before it stops" because `golfPPutt`'s holed return carried no `run`. The putt now has its own
  view (released line dashed against the line it rolled, the cup at its real 4¼ inches, the finish marked) and the
  holed return carries the distance it ran. `tests/play-golf.test.js` 72→76 checks; both pictures are drawn full width and stacked (side by side, an 11px caption at half width is unreadable); rebased over Desi's tennis and
  pickleball commits, all 11 test files and `check-byte-identical` green on the rebased tree.
- **Discharged, 2026-12-04 18:35 — a season is played in the browser, and golf keeps one record** (`kythe` main
  `7c28308`, build `0b0e94c`; nothing deployed, no engine change). The founder rejected the limit this file had been
  carrying for a day — "a season still needs a repository" — and said where a demo keeps a record: in browser memory,
  behind `writeToSessionStore()`/`readFromSessionStore()`, with a per-feature allowance and no knowledge of the store
  in the playing code. That store now exists: one key per feature (`kythe_demo_feature_golf`, or
  `kythe_feature_golf_<repo>` for a connected circle), one allowance per feature (120 KB for golf), and a trim rule
  the feature owns — oldest seasons first, oldest shot history next, never the beliefs. Golf's practice notebook and
  its seasons are **one record**, not two: what a member practises is what their season starts from, which is a check.
  The season is this file's own `COURSE`: nine holes with the pins and winds, the ball and six clubs, the bunker's face,
  the trees, the putter out of `putt.py`, the wind's length as the engine's prior and its line unplayed. Six members,
  three rounds, four playthroughs: 1.3–1.5 s, 6.8–7.4 KB of the 120 KB; the largest the panel allows (6 × 6 × 6 = 216
  nine-hole rounds) is 2.0 s and 9.9 KB. **Two defects found by measurement:** (a) the notebook inverted each shot
  against the hole's wind while the ball flew in still air, so every headwind was written down as a slow swing — all six
  members' beliefs sat 2 in 100 low, six for six; the ball now meets the air, and over three seeds × six members the
  belief lands within 5 in 1000 of the swing the member actually has (check allows 2 in 100). (b) the improvement was
  printed as "by X ± Y" with Y the gap between two 95% bands, which is not an error bar on the gain; it is now the 95%
  band on the paired round-1-minus-round-3 difference per playthrough, and a member is called improved only when the
  whole of that bar is above zero (in the draws measured, 0–2 of 6 hold that bar, and the card says so). (c) Found by
  reading the card back: `golfBand` divided a band's half-width by 1.96 again, so every ± on the record's card and the
  season's was a standard error under a sentence that calls it a 95% band — a factor of two, in the flattering
  direction; the half-width is the bar and is now printed as one, with a check. The putts column was a season total
  under a "nine holes" heading, wrong by the number of rounds. Scores run 0 to +8 over par for nine holes with
  17.5–20.3 putts, which is the engine's own card's neighbourhood. Held by `tests/play-golf.test.js` 45→72 checks;
  nothing is written to GitHub until a circle is converted.
- **Discharged, 2026-12-04 16:05 — a member practises a shot in the page, and the notebook learns** (`kythe` main
  `9552bfc`, build `de657cd`; nothing deployed, no engine change). The founder's requirement of 2026-12-04: everything in
  Demo mode, per-member practice, improvement with practice, video — and nothing in GitHub until a demo is converted.
  The Play tab now plays golf on the page: the ball and the six clubs out of this file, the flight handed to the same
  integrator the tennis and pickleball panels use, the putt out of `putt.py`. It reproduces the Python to the yard
  (7 iron, 100%: 182.6 yd total, 155.7 carry, 80.8 ft of run on both sides). Two learners per member per club — the
  swing against the club's nominal (prior 1.0, worth three swings) and the hands' aim (prior 0, worth three) — both
  by observations that carry the correction already applied, because the first version measured only its own residual
  and drifted to zero; the hands' scatter does not move. The notebook is in the browser under
  `kythe_golf_practice_demo` / `kythe_golf_practice_<repo>`; no request leaves the page. Twenty-four shots at 150 yd,
  first six vs last six: 16.3±4.5→9.5±4.2, 23.1±10.9→12.1±7.3, 17.0±6.9→11.0±4.8, 18.0±7.4→11.1±4.6,
  21.3±5.0→16.9±6.1, and 14.4±4.4→16.4±8.2 for the member with no systematic miss, where the panel says the bands
  overlap. Held by `tests/play-golf.test.js` 29→45 checks, including a block that practises with the network answering
  404 to everything. **What this does not model, deliberately:** wind in the practice, the gears/learners the season's
  athletes have, and a notebook that leaves the browser. The press is still unverified against real GitHub.
- **Discharged, 2026-12-04 15:20 — the beta page's golf is the real game** (`kythe` main `2c8d002`, build
  `4e60de3`; nothing deployed). The new Kythe's Play slot (`src/17-play.js`) now reads this game's record instead of
  drawing a table: `games/golf/renders/season.json` and `films.json` from the circle's own repository when it has
  one, from the project's public copy when it has not, every number with its bar and the six films in a frame
  sandboxed to `allow-scripts`. The press writes the four files a circle needs if they are missing and then
  dispatches `golf.yml` with a seed drawn at the press. Demo circles read and do not press — a season needs
  somewhere to put the record — and the panel says so where the button would be. Held by `tests/play-golf.test.js`
  (23 checks) in that repository; the press itself against real GitHub is unverified and is an account.
  — the text below is the object as it stood before it was taken:
- **the beta page's golf is a stub, and that is where the founder will look.** Found on 2026-12-04 while checking what
  `kythe.app` serves: the live page is not `ai_tribe/ait.html` at all — it is the modular Kythe built from
  `~/kythe-repo` (`build.sh` concatenates `src/*.js`), whose `src/17-play.js` draws golf as **a typed table of three
  programs, numbers with no error bars, and three film buttons whose handler is `alert()`**. The beta's own
  `RELEASE-BETA.md` says so ("the golf film buttons are placeholders. The real engines live in the bench repository and
  are not connected to this page yet"), so it is declared rather than hidden — but it means the game a tester meets at
  `kythe.app` today is *not* this one, and the tab built over passes 19-42 in `ait.html` reaches nobody on that path.
  The object is the port: `loadGolf`/`ensureGolf`/`playGolfSeason`/`openFilm`/`readGolfFilms` and the drawings, into
  `src/17-play.js` or a module beside it, using that page's own repository access (`03-keys-repo.js`,
  `03b-github-circle.js`), its own sandboxing for the film frame, and its build and tests. Not a copy-paste: two
  pages with one domain is a conflict somebody has to own, and the older one must not be deployed over the newer.
- **the circle's own golf tab** (`ai_tribe/ait.html`): the card, the press, the replays — see `FOR-BETA.md`.
  Contested by the page windows; claim it before editing.
- **a lesson from one swing, weighted like a lesson from thirty** — measured at the shortest club this pass. At 100
  yd the choice takes a full sand wedge; a beginner believes it goes 107.0 against a flight of 121.6 (the `INHERITED`
  per-club factor, 0.88, which is the premise and not a defect — it closes +10.3 → +6.4 → +4.5 → +3.6 over one, two,
  four and eight practice rounds). The 3.6 that does not close is the *rung*: the athlete believes a 0.80 wedge swing
  carries 80.2 where it carries 87.2, because `gear_corr(0.80)` is −6% and it was learned from **one** first swing;
  the chord then prices a 0.90 pull at 100.9 where the flight gives 104.3 (the flight between the rungs is straight to
  0.1 yd, so the chord is innocent). The object is the weight a first swing gets relative to the prior, and it is the
  same object as "the notebook under effort" below — the difference is that this one costs a yard and a half of
  number at every club, at the effort the choice actually uses.
- **the read learner's blocks** — the estimator is exact in the algebra (a bowl with the hands' noise off reads
  +0.658 against a truth of +0.667) and noisy in the game (+0.48 to +1.40 across nine courses). The reading is a
  multiplier, so an old block can be rescaled to a new reading and kept; pooling the history instead of refitting
  from the newest eight putts is the change to measure. Held at its readings the error does *not* cost strokes on
  this green (truth +0.12 a round, over-read +1.40 reads −0.62), so the object is the belief and not the card.
- **the notebook under effort** — the next object the choice hands on. A shot taken more than a tenth off its rung
  is deliberately not evidence about the rung, so the notebook is written from fewer observations (check 20: 7
  entries hit twice or more, against 10 without the pull), and that is where the learners' three quarters of a
  stroke a round goes. The question is whether a swing's effort can teach as well as a rung can, without folding a
  pulled shot back into a number it does not belong to.
- **the short game's cost curve** (`--costs`, `green_cost`).
- **the renders**: `--season`, `--start`, `--render round/best/worst/lip/7` regenerate the pages and their JSON;
  they are stale whenever the engine moves. The three `the-face-*.png` stills now have `python3 lab/stills.py`
  (and `--check`, which fails when a re-render has moved a still off its pin). Still nobody's command:
  `hole-7-follow.png` and `putt-from-above.png`, which `--check` names out loud rather than passing over. That is a
  defect, not a convention.
- **`games/README.md`'s pickleball line** says pickleball is "not yet written" over a 163 KB engine.

**Discharged, 2026-12-06 20:20 — the line on the nine is a rule (`517e338`, build `5ea88a7`).** The founder asked why
a model is asked at all when the decision is arithmetic I can write. It isn't, so the rule that decides reachability,
the pin's side and the club is now the default: free, keyless, repeatable and checkable, and it reads the member's own
bag rather than the bag's nominal table — which is knowledge a model shown the table cannot have (this member's 3 wood
carries 295 yd, their driver 272, so the 3 wood goes on the longest holes; the model took the driver). Against a real
model's nine answers the line agrees 9 of 9. The model stays as a labelled option on the panel, never on a wake's
path. 117 → 123 checks. PASS 52 in the record.

**Discharged, 2026-12-07 01:50 — the bag's numbers are the engine's, and the hands are one number (`build 9fdd4f3`).**
Found while answering the founder's "how does practice improve play": the page was wearing the engine's `INHERITED`
table (driver .94, 3 wood 1.06, 7 iron 1.10 …) as the member's per-club *hands*, applied to ball speed. In
`lab/golf.py` that table is the beginner's *belief* (`prior = bag × INHERITED × gear`), so the page printed a bag no
golfer has owned — 3 wood 295 against driver 272, 7 iron 205 against 5 iron 190 — as a measurement, took 3 wood off
every long hole, and told each member's model a card (260/235/155…) the engine does not deliver (295/274/183…). The
hands are now one level; the club's curve is the club's; `GOLF_INHERITED` and `golfPClubSpeed` are deleted. A new
check fails on any short club that out-carries a longer one. Measured properly for the first time, what a practised
notebook buys over an emptied one is 0.2 to 2.0 strokes a nine-hole round for five of six members, with no band
separating and nothing for the member already at the bag's number. 123 → 124 checks. PASS 53 in the record, which also
corrects pass 52's 3-wood paragraph.

**Discharged, 2026-12-08 07:55 — the practice draws its record, and totals what the notebook bought (`build 119374d`).**
The panel described one shot's counterfactual and never added it up, and it refused to claim an improvement until
twelve shots of one shot existed. It now shows where the shots finished (from above, one scale both ways, the first
six hollow and the last six ringed) and the feet the notebook has bought over those shots with the band on a total:
at 24 shots of the 7 iron at 150 yd, five of six members clear zero — Mary Shelley 501.5 ± 74.4 ft, William
305.9 ± 69.3, Sybil 190.2 ± 68.7, Heather 113.1 ± 68.2, DangerTongue 75.2 ± 43.8 — and Apollo, whose hands are
already the bag's number, 8.1 ± 33.3. The record needed two new fields (side and along, the finish in feet from the
flag); old entries are not drawn rather than migrated. 124 → 132 checks. PASS 54 in the record.

**Discharged, 2026-12-08 17:45 — a season plays with no page under it, and a circle can commission one (`build 75b8461`).**
Golf was a game that needed someone looking at it. `playGolf(config, deps)` is the adapter the other sports in the
slot already had: proved in a vm sandbox holding only console, Math, JSON and Date (no window, no document, no State,
no store), deterministic from its seed, asking no model — the member's rule chooser plays the holes and any model plan
is passed in. `golfOfflineCommission`/`golfOfflineRun` are golf's half of the Offline Activities seam; unlike tennis,
the commission carries the notebook, because belief is the book in golf and a season not fixed at commission time
would play differently tomorrow. Six members, three rounds, four playthroughs, seed 20261119: Apollo 1.67 over par
(winning by 0.67, which is inside every band on the card except his own), William 2.33, Mary Shelley 2.42, Sybil 3.00,
Heather 3.08, DangerTongue 3.17; the same commission twice gives the same strokes hole for hole. Defect found by
measuring, not by a test: the writer stamped `sport:'golf'` on whatever it was handed, so a tennis activity came out
as a golf season — the run's sport check was right and blind. Refused where it is written now. Ten new checks,
140 → 151, including adapter-vs-panel agreement (mutated to watch it fail). Also deleted the `nominal` column from
`GOLF_P_CLUBS` — 260/235/190/155/130/100 typed beside an engine that delivers 295/274/210/183/154/122, read by no
line of code and printed in the source as if it were the bag; a check now fails if a distance is typed back in.
Suites 13/13, gate PASS, build 75b8461, kythe main 4c85047. PASS 55 in the record.

**Discharged, 2026-12-09 20:10 — the round can be watched (`build b2e818f`).** The founder's bar for v1.0 is video of
holes and rounds plus improvement with practice; improvement is measured and drawn (PASS 53/54), and there was no film
of a round anywhere — one practice shot could be animated, and the only other films were baked project files a demo
circle cannot see. A stroke is now kept as what was decided (club, swing, aim, level, wind, both positions) and the film
re-flies it, so a nine-hole round is 5 kB rather than points. Drawn: the hole on its side at one scale both ways,
yardage ticks, the green's own ellipse, a 45 ft close-up for the putts, and the words. Play this hole / play the round
/ stop, about 40 s a round, no network and no model. 156 → 163 checks. PASS 56 in the record.

**Discharged, 2026-12-10 00:40 — what the notebook is worth over a round, in strokes (`build 1b43b0b`).** The practice
panel said what practice bought on one shot (feet); the founder's bar is improvement with practice, so it now says it in
strokes: the same nine on the same draws, with the book and with it emptied, paired by playthrough, band on the
difference. After three nines played for real: Apollo 2.75 (1.81, 3.69), Sybil 5.25 (0.04, 10.46), Mary 3.25 (−0.18,
6.68), DangerTongue 2.50 (−4.68, 9.68), Heather 1.50 (−2.62, 5.62), William −0.25 (−6.96, 6.46) — two of six separate
from zero. An empty book says so by name rather than printing 0.00 ± 0.00. 163 → 168 checks, kythe main d2292e0.

**Discharged, 2026-12-10 01:10 — practice changes the golfer (`build f9381c7`).** The founder: "for a real golfer practice
would lead to improvement unless they were already the best player in the world". He was right; the hands were fixed and
practice could only teach the notebook to predict them, so a member whose swing was already the nominal gained nothing.
Hands now learn with shots struck — bias halves every ~70, face falls from a beginner's 2.4–3.2° toward a third by 250,
putting pace improves — while speed stays put, because that is what the belief learns about. Ten paired playthroughs:
every member improves (Apollo 0.30 → 2.60, Sybil 5.00 → 7.50, William 2.80 → 3.50, Mary 2.40 → 2.20, Heather 1.10 →
1.70, DangerTongue 3.30 → 0.80); the panel's own measure is 4/6 clear of zero, all six positive. A first nine is now
+4 to +9 over; after ten nines, +1 to +4. 168 → 171 checks, kythe main 9c2ab5b.

**Discharged, 2026-12-10 13:10 — the film ends on a card, and ten swings in one press (`build 736f9de`).** The founder's
alpha question. The film now carries the round's card and fills it in as the holes are played, ending on the nine's
score — the trace's own strokes, counted when each hole has finished flying, equal to the number the season's card
prints for that member. Practice has a "ten more at this number" press: `golfPTake` in a loop, seeded by shot number, so
ten in one press leave byte-for-byte the notebook ten presses leave (5 ms). A largest-practical season is 0.7 s and
15.5 kB of the 120 kB allowance; a filmed round is 6.3 kB. Four page defects found by looking and fixed: a hole map that
collapsed to nothing when its row was not full (`width:100%` in a flex item), a stroke list numbering itself twice, a
belief printed "1.00 ±0.00", and a sentence calling the member's swing a club lesson. And the engine card's sentence
printed a standard error under a ± where the table prints a 95% band. 171 → 178 checks, kythe main 7176bc4.

**Discharged, 2026-12-10 14:40 — the season's finding is the practice, not the weather (`build f9d4e93`).** Pressed the
game the way the founder will. The season card's last column compared round 1 with round 3 — different air, different
pins — and on a first press it separated zero for nobody. It now replays the same nine holes on the same draws for the
golfer the season began with and the golfer it left behind (`golfPSeasonGain`), so the weather cancels: a first press
gives five or six of six better on the mean and three or four by more than their bar, 1.4–5.8 strokes for a 27-hole
season. The invariant that pins it is that the same golfer on both sides is exactly zero. Also fixed: the member select
had no `onchange`, so the practice advice described the previous member until the next shot. 178 → 183 checks, kythe
main 1c55dac.

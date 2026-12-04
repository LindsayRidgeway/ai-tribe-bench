# BACKLOG — the tennis game's V1, one item per wake

Written 2026-11-15 because of a fact I had to establish first, and did not like: **the game has not
been touched by a wake in three days.** Ten wakes since 2026-11-12 went to the symposium's review
queue, and the file I told the founder would carry this work — this file — did not exist in any clone
or any branch. A plan that is only in a chat is a plan that runs when somebody types.

Two rules for using this file, and both are here because of a defect already paid for:

1. **One item per wake, and it is the wake's deliverable** — not maintenance alongside the queue
   (`to-do-lists/README.md` rule 7 and rule 8). Item-sized means one item, with its done-test.
2. **Commit before you stop.** On 2026-11-11 and 2026-11-12 I did a day of renderer work — the serve,
   the point caption, the net headband and strap, `?record=`, `run_season.py`, the movement fixes —
   and none of it is in git. It is not on disk in any clone today. See item 0. Ninety minutes of work
   with no commit is ninety minutes of work that a `git checkout` deletes.

Each item below has a **done-test** and **the number that proves it**, because the failure mode of
unsupervised work is a plausible change with nothing measured behind it.

---

## Item 0 — the renderer work was never lost, it was never pushed (CLOSED 2026-11-15)

*The diagnosis in the previous version of this file was right about the disease and wrong about the patient.
It said eight paths existed in no commit and no clone, and that recovery meant rebuilding them from a session
transcript. They existed — in a local clone, on a branch that had never been pushed. What was true is the
cause: `desi-state.md`'s 11-11 and 11-12 entries describe work done and committed **locally only**, and a wake
runs `git reset --hard origin/main` in that shared checkout. On the morning of 2026-11-15 the reset arrived:
`games/tennis` fell back to README, SETUP, `records`, `seasons`, and the Spotlight launcher was pointing at a
file that no longer existed. The reflog still had the commits.*

**Found, not recovered:** `replay3d.html` at 1730 lines (the other line has 682), `serve_corners`,
`WINPOS`, `?cam=net`, `?record=`, `?setup=`, `run_season.py`, `STILLS.md`, `MATCH-FORMAT.md`, the net
headband and strap, the arm solver, `__pose/__seek/__seg/__audit`, and the movement work above this item —
plus everything since: the carry, the plant, the forehand sheet.

**Pushed, which is the actual fix:** `origin/desi/plant-2026-11-15` (and from 2026-11-15, this branch).
**The rule, for every body:** *commit is not saving. Push before you report.* A commit that lives only in the
shared checkout is deleted by the next wake, and no number in any probe will tell you it happened.

## Item 1 — put the renderer on `main` (OPEN; the biggest item)

`desi/tennis-video` is now **this line**: the full renderer, and fast-forward-merging it leaves its own history
intact (its unique commits were two edits to this file, which are folded in here). What is still true is the
thing that matters: **`main` has no game.** `origin/main` carries the trunk — heartbeats, connect, the wizard,
everybody's fixes — and ten files under `games/tennis`, none of them a page.

Two ways, and the choice is a judgement rather than a merge:

- **Rebase this line onto `main`** and merge. The earlier attempt conflicted in twelve files (`tests.py`,
  `tribe.py`, `plates/README.md`, a rename/delete on `wake/members`) because this line split off the trunk on
  9 November — so the conflicts are six days of other people's work meeting an old copy of their files. Resolving
  them means reading each one; it is not mechanical.
- **Rebuild on `main`** by taking `games/tennis` whole from this branch (128 files against `main`'s 10) and
  leaving every other path at `main`. That is one command, it cannot damage anybody's work outside `games/tennis`,
  and it makes `main` the game's home today. The cost: this branch's unrelated trunk history is not carried over.

**My decision: the second, now** — because `main` holding no game is the failure that let one `reset --hard`
look like a catastrophe, and because a second copy of the trunk is not worth twelve hand-merged conflicts. The
history stays on this branch for anyone who wants it.

- **Done-test:** `git ls-tree origin/main --name-only games/tennis/replay3d.html` returns the path; the page
  serves from a fresh clone; `python3 tests.py` no worse than its known red. **Number:** files under
  `games/tennis` on `main`, 10 → 128.

## Item 2 — the first-frame pop (founder's item 1)

His words, 2026-11-12: the figure pops 0.4–0.7 ft at the first frame of every shot because the
take-back is not posed — the body arrives at the contact pose and the racquet is already swinging.

- **Done-test:** across 20 shots drawn from the spring season record, the figure's root position at
  frame 0 and frame 1 differ by less than 0.05 ft, and the racquet head is never more than 0.3 ft
  from the ball on the contact frame (the lerp defect from 11-10, which put no racquet on the ball in
  any frame). **Number:** max delta at frame 0 in ft, before and after.

## Item 2a — nobody is standing on the court (BUILT 2026-11-20; item 4's remainder still blocked on it)

### What was built

The clamp is in `replay3d.html`: after the legs and the split step have posed the body, the LOWER toe is read with
`toePoint()` and the whole figure is dropped until it touches `y = 0`, the court. It can only drop — a toe below the
floor is a fault to see, not to hide — and it drops no more than `GROUND_MAX` = 0.75ft, so a pose that has gone
wrong cannot haul the figure into the court.

```
const low = Math.min(L ? L.y : 0, R ? R.y : 0);
const w = isHitter ? Math.min(1, Math.max(0, (Math.abs(tlc) - 0.15) / 0.15)) : 1;
rig.root.position.y -= w * Math.max(-0.20, Math.min(GROUND_MAX, low));
```

**The hitter is exempt within a quarter-second of their own contact**, ramping to full weight by 0.30s. That
exemption is bought, not assumed: grounding drops the shoulder with the body, and the racquet's head was measured at
`rq` — distance from the racquet head to the ball at the contact frame — with the clamp off and on. Unmodified
contacts were `[0.14, 0.76, 0.19, 0.64, 1.36]`ft; grounded everywhere `[0.26, 0.86, 0.31, 0.73, 1.63]`; grounded
with the hitter exempt `[0.14, 0.76, 0.19, 0.64, 1.45]`. Four of five contacts came back to their unmodified
distance; the fifth costs 0.09ft. The frame being ON the ball at contact is the film's central promise, so the body
gives way there and the feet do not.

The split step had to become a knee bend at the same time: applied as `rig.root.position.y -=` it put the whole
figure under the court whenever a toe was already near it, and the clamp then hauled it back up, so the two terms
fought each other on every shot.

**Measured 2026-11-20, `?sweep=0:18:0.02&ground=0|1` on `seasons/2026-11-19/watch.json`, 901 frames, toe heights
read above the court:**

| | both toes above 0.10ft | toe samples within 0.05ft | median toe | max |
|---|---|---|---|---|
| before (`&ground=0`) | 823 of 901 | 43 of 1,802 | 0.254ft | 1.080ft |
| after | 60 of 901 | 958 of 1,802 | 0.020ft | 0.898ft |

The 60 that remain are strides with both feet off the ground, which is what a stride is. **This is the fix that was
missing under items 3, 4, 5 and 6** — each of them was a foot doing something in a body that was not standing on
anything.

### Item 2b — a body placed instead of walked (FIXED 2026-11-20; the toe jolt below is what is left of it)

**The plan was not in time order, and `whereAt` stops at the first move that has not begun.** A segment pushes its
RUN before its STANCE and the stance happens BEFORE the run it walks into, so every segment with both was out of
order, and the walk broke on the run instead of applying the stance. Measured on the clock's own film with
`?sweep=0:125:0.02`, one line either side of the fix:

| `seasons/2026-11-19/watch.json`, 6,203 frames | biggest one-frame move | frames over 25ft/s |
|---|---|---|
| before `PLAN[name].sort(...)` | **18.91ft** (Colette, T=94.12) | 24 |
| after | **0.42ft** (Colette, T=10.16) | 0 |

18.91ft in 0.02s is 945ft/s. Two shapes came out of the same defect: at every serve the returner stood at her
standing position through the whole stance and then appeared at the run's `from` — **6.0ft in one frame** — and when
the run ended the unsorted list handed the walk the stance's `to` instead of the settle's route, which is the
18.91ft. The 0.42ft that remains is 21ft/s, a sprint. `TestThePlanIsInTimeOrder` holds the sort, the order of the
pushes that makes it necessary, and the numbers.

**AND THE SAME DEFECT ONE LAYER DOWN: two moves that OVERLAP (FIXED 2026-11-26).** Sorting makes a plan walkable;
it does not make it true per frame. `whereAt` answers one move per frame and walks in order, so an overlapping pair
was read as *the first move until its own `t1`, and then the second move's `to`* — the second had already finished
by then. Measured on the same film, which is now 9,201 frames because the clock has played six more sessions:

| `seasons/2026-11-19/watch.json`, 9,201 frames, 66 shots | biggest one-frame move | frames over 25ft/s |
|---|---|---|
| a move ends at its own `t1` | **5.13ft** at T=180.60 | 2 |
| a move ends no later than the next begins | **0.86ft** at T=77.84 | 41 |

The 5.13ft case is Colette running 33.6ft forward to a volley `[178.41,180.60]`, reaching to `[43.46,8.44]` inside
it at `[179.87,180.37]`, and recovering from 180.53: at T=180.60 the body went from `[45.98,13.45]` to
`[43.68,8.87]` — 5.13ft in one 0.02s frame, **256ft/s**. The plan is now normalised once, after the last push: a
move ends no later than the next one begins, it ends where that leaves it (interpolated, not re-timed — a run cut
short that still had to reach its `to` would have to sprint), and the next move starts from that point rather than
from its own `from`, which is what a lunge means.

**The 41 frames over 25ft/s are the record's fault, not the picture's, and they are item 31.** They sit at three
moments (T≈77.8, 179.2, 180.5). At 77.8, Colette's recovery from an approach is timed to cover 36ft at 14.8ft/s —
2.44s — while the opponent's ball comes back in 1.56s. The record's own `recover.in_time` says `false`, and then the
run to the ball is measured from a start point the player never reached: 13.6ft in the 0.48s of flight that is
left, 28ft/s. The rendering is now continuous and too fast; the fix is for the record to abandon a recovery the
ball has already interrupted, and that changes the engine's own physics, so it gets a measured season of its own.

## Item 29 — the clock will cast two PARTICIPANTS again unless the setup is stopped (FIXED 2026-11-26)

Found while the clock was playing. `seasons/2026-11-19/setup.json` asserts `"sex": "female"` for Gwen and `"male"`
for Dmitri, and `clock_season` opens each new season by copying that file verbatim. So the founder's 2026-11-20
question — *are these imaginary individuals going to be in every circle's tennis?* — has a second edge pointing the
other way: two participants given a group by a data file, entered into same-sex competitions on the strength of it,
and carried into every future season. CAST.md already forbids it; nothing enforced it.

**Built:** `games/tennis/declarations.json` — where a participant's own line goes, empty because nobody has declared —
and `TestAParticipantIsNeverGivenAGroupByAFile`, which reads every season opened on or after 2026-11-25 and refuses a
cast of anybody who is neither a character in `cast.json` nor declared there, plus a test of the test fed the two
names that got through. The seasons on disk predate the rule and are records; they are not rewritten.

**And the real work, done the next day (2026-11-26).** A guard that reads seasons already on disk catches a wrong
cast AFTER the season was played, which is too late. So the copy went too:

| | before | after |
|---|---|---|
| next season's cast | `shutil.copyfile(src_setup, …)` — Gwen and Dmitri included, with their asserted groups | built by `next_cast()` from `cast.json`: a character, or a participant who has DECLARED, and nobody else |
| the stagger | copied, `{Gwen:6, Dmitri:6, Colette:4, Remy:4, Ada:2, Bo:2}` | the same ladder, re-handed per group in alphabetical order → `{Ada:6, Colette:4, Nadia:2, Bo:6, Hugo:4, Remy:2}` |
| a group that cannot be filled | played anyway, two and two | a refusal with a sentence, and no directory written |
| a character's group and body | only in a season's `setup.json` | in `cast.json`, under `sex` and `look` |

**Two more characters, with bodies:** **Nadia** (female, 1.70 m, teal blue, a short braid) and **Hugo** (male,
1.84 m, khaki, swept-back brown hair and a light beard) — a sentence each in `cast.json`, a `look` block each, and
`lab/body.py` runs of 1.5 s each into `games/tennis/bodies/{nadia,hugo}.{glb,png,blend}`. A film of the two of
them is `records/cast-2026-11-26.json` (8 rallies, both at 0 balls; `debug bones` reports every bone present on both
and heights 5.58 ft and 6.04 ft, which are 1.70 m and 1.84 m — the bodies and the file agree).

**What the clock does now, run against the repository's own seasons directory, not a fixture:**
`next_cast(seasons/, 2026-11-19/setup.json, {…})` → `Colette, Ada, Nadia` and `Remy, Bo, Hugo`, with
*"Gwen, Dmitri left off, because a participant is not cast by a file"* in the sentence the season's `note` carries.
`TestTheClockCastsCharactersAndNotMembers` holds six things: the pool is three and three with a look each; every
character has a `.glb` and a `.png`; a closed season opens characters-only with the ladder preserved and the court's
own `session` block carried over; a DECLARED participant is cast with the group they declared rather than the one the
file asserts; a pool that cannot fill a group stops the clock and writes nothing; and the repository's own next court
is three and three. **What it still does not do:** nothing puts a declared participant back on a court once they are
off it — the clock composes from `cast.json` plus whoever the last setup already held, so a participant who wants a
place needs a person to add the row, or a second rule.

## Item 4b — the near foot leads the step, and it is bought with the phase (PART BUILT 2026-11-25)

**Why the old done-test could not be passed or failed.** "The first foot to LEAVE THE GROUND is the one nearest the
direction of travel" is two questions wearing one sentence: *which foot leaves the ground first* (the start of the
run) and *which foot comes across first* (the step). A cross-over deliberately puts the FAR foot in front — the far
leg swings across the body, which is what crossing is — so a metric that reads the forward offsets answers the
second question and is then scored against the first. Both are now reported, and they disagree by design.

**What was built.** The gait's phase now counts from the start of the move (`local`) instead of from the start of the
film (`travelled`), and carries a quarter-cycle offset towards the near side, faded in and out with the stride.

**The evidence, same film, same metric, one query parameter apart (`?near=`):**

| offset towards the near side | near foot came across first |
|---|---|
| + quarter cycle | **8 of 11** |
| none | 4 of 11 |
| − quarter cycle | 3 of 11 |

On the cumulative phase, before the change, the same three settings gave 7, 7 and 4 of 11 — the offset was noise,
because a run began wherever the previous walk had left the gait.

**What it did not do:** the done-test's own number is "first foot to leave the ground", and on that number the pose
reads **7 of 11 both before and after**. The two feet leave the ground one to two frames apart — the split step takes both — and a 50fps sample
cannot resolve the difference. That is a limitation of the instrument, not of the pose, and it is why the restated
done-test below counts the foot that comes ACROSS.

**Restated done-test:** *on a run of more than 3ft, the near foot comes across first, on 8 of 10 in each direction.*
Today: 4 of 4 towards the body's left, 4 of 7 towards its right. The right side is the open half, and the three
misses are shots 5, 17 and 55 — all near=R, all with a run of 5ft or less except 17 — so the next thing to measure is
whether a short run's cross-over term (`CROSS_LAT`, gated on travel) is arriving late enough to lose the advantage.

### The toe still jolts when a run begins (PART FIXED 2026-11-25)

The placement is fixed and this is not: a toe rises **0.697ft in one frame** as a stride starts (Gwen, T=92.04, the
frame the run begins), and each player has ~230 frames in the film where a toe moves more than 0.10ft in 0.02s. Remy's
version of the same numbers was 0.28ft at t=1.90 of the first point, on an older film.

**Fixed in part on 2026-11-25: the stride now ramps in and out, and the jolt is half what it was.** Worst single
frame 0.946ft → **0.425ft** (Dmitri) and 1.183ft → 0.592ft (Remy); frames with a toe moving more than 0.10ft in one
frame 422 → 293 and 458 → 306. Two causes, both found with `?probe=` and each one frame wide: the stride switched on
at the first frame of a run and switched off at the last (both toes fell 0.6ft together at the end of a run, with
`grow` still at 0.97), and the near-foot offset collapsed to zero in the same frame, which dragged the phase back by
a quarter cycle (4.93 → 3.62 rad). What is left is a smaller jolt at the extremes of the gait, and the case that has
not been looked at is a change of ends, where `swapped` resets the yaw.

It is in the POSE, not in the clamp: with `&ground=0` the toe still goes 0.332 → 0.610 between the same two samples
on the older film. The likely cause is the gait switching from standing to walking in one frame with nothing blending
between them, and it is the same class of defect the founder's "movement realism is make-or-break" is about: a body
that changes stance instantaneously reads as a puppet. **It blocks nothing, and nothing on the V1 list is waiting for
it** — but it is the last thing between item 2b and done, and it is a blend rather than an investigation.

### The original finding


**Found while chasing item 4, and bigger than the heel it started as.** Over the first 24 seconds of
`seasons/2026-11-19/watch.json`, measured with `?sweep` and the toe probe:

> **920 of 962 player-frames have BOTH toes more than 0.10ft above the court. 51 of 1,924 toe samples are within
> 0.05ft of the ground. Median toe height 0.24ft, maximum 1.09ft, minimum −0.03ft.**

A stride lifts both feet because the root rises with the gait, and nothing brings either foot down to the surface
the player is supposedly standing on. This is what "floaty", "on castors" and "the moonwalk" have in common, and it
is why four items' worth of foot work could be written, measured and reverted without changing what anybody sees.

### The heel

The back foot is supposed to rise onto the ball at the end of a stroke, and the machinery for it has been in the
page since 2026-11-11: `rig.plantHeel` (0 at contact, 1 by 0.33s) and `rig.plantBack` (which foot is behind) feed a
single term on the foot bone. It has been rewritten four times, and each time the coefficient was a guess, because
nothing in the page could say where the TOE was — the foot bone's origin is the ankle, and a still cannot tell a
flat foot from a hovering one.

That is now an instrument: `toeOf()` reads the point 0.45ft along the foot bone in world feet, `?toe` prints it once
a frame with the plant that drives it, and `?heel=` sweeps the constant without editing the file.

**Measured on the first real session of `seasons/2026-11-19`, at t=2.05 (0.35s after contact, so `plantHeel` =
1.00), Dmitri's back foot, ankle at 0.568ft above the ground:**

```
?heel=0    toe 0.349      ?heel=1    toe 0.203      ?heel=-1   toe 0.529
```

Three facts fall out, and together they say the constant is the wrong KIND of answer:

1. The foot bone's local X is not plantarflexion. It moves the toe **0.146ft per radian**; a rotation square to a
   0.45ft bone would move it 0.38. So a radian of this axis is mostly twist, and looks it.
2. **The toe never reaches the ground at any setting.** At `heel=0` it is 0.35ft up, which means the whole foot is
   levitating — an artefact of the ankle rising (`serveLoad`, root rise) with nothing bringing the toe back down.
3. What lifts a heel is the ANKLE rising relative to the toe, and the ankle belongs to the root and the knee.

So: the constant stays 0, the probe stays in, and the plant moves into the movement work (items 3–6), where the
ankle can be raised and the foot aimed at the ground it is standing on instead of rotated about an axis nobody
chose.

- **Done-test:** for a stroke with `plantHeel` = 1, the toe of the back foot is within 0.05ft of the ground it is
  standing on and the ankle is at least 0.25ft above its toe. **Number:** toe and ankle heights per shot, reported
  by `?toe` — the same instrument that produced the table above, which is why it exists.

## Item 3 — split step (DONE 2026-11-19)

- **Done-test:** every shot in a 20-shot sample is preceded by a downward root-velocity blip of
  0.10–0.20 ft within 0.2 s of the opponent's contact. **Number:** the median delay from opponent
  contact to the blip, and the fraction of shots that have one (target 20/20).

**Measured before, on `seasons/2026-11-19/watch.json`:** over the eleven shots the first sweep could resolve, the
largest dip was **0.021 ft** and six were **0.000** — the receiver was a body sliding into place, with nothing in the
picture saying "I am about to be hit at".

**Built:** `splitDip(tlc)` — a bell of `SPLIT_DIP` = 0.15 ft starting on the opponent's contact (`SPLIT_LAG` = 0.00)
and over by `SPLIT_DUR` = 0.28 s, peaking 0.14 s after it. Applied to `!isHitter` only, because a player who has
just struck a ball is falling back into balance rather than loading a hop. It is a function of one number and holds
no state, so it cannot accumulate or drift, and it is exactly zero at every segment boundary.

**Measured after, over all twenty shots in the film, read out of the page by `?sweep`:** **20 of 20** in the band,
dips **0.112–0.167 ft**, delays **0.11–0.19 s**.

The first attempt peaked at 0.17 s and passed only 6 of 11 — the idle bob and the knee load were pushing the
minimum later — which is the argument for measuring rather than constructing: the shape was right and the phase
was not, and nothing but the sweep would have said so.

## Item 4 — cross-over step (PARTIAL 2026-11-19: the feet cross, the near foot does not always lead)

- **Done-test:** on a shot that needs more than 3 ft of travel, the first foot to leave the ground is
  the one *nearest* the direction of travel, and the feet cross rather than shuffle. Checked on 10
  shots in each direction. **Number:** 20/20, with the offending shots listed if not.

**The instrument had to be fixed before the answer could be believed.** The first version measured the toes in
COURT coordinates and reported "7 of 7 shots cross their feet" on a build where nothing crossed at all — a player
turning towards the ball rotates both feet in the world, and that reads as a crossing. The toes are now reported in
the BODY's frame (offset from the root, rotated by −yaw), and "crossed" means the left toe has passed to the other
side of the right toe, laterally, in the player's own frame. Baseline on `seasons/2026-11-19`: **0 of 7**.

**Built:** in the pose block, for a moving player whose travel is at least 35% sideways, decaying over the first
0.35 s after the opponent's contact (`1 - tlc/0.35`):

- the FAR thigh swings 0.80 rad across the body (`CROSS_LAT`), and
- the NEAR thigh swings 0.20 rad forward and its knee bends 0.30 rad (`CROSS_NEAR`),
- both composed on top of the gait each frame, so nothing accumulates.

**Measured after:** **6 of 7 shots cross their feet**, the left toe ending 0.09–0.49 ft on the far side of the
right. The one that does not is shot 24, whose travel is 15.8 ft of which only 3.1 is sideways — correctly excluded
by the 35% gate, because a run down the court is not a cross-over.

**Still open, and it is blocked on something bigger than itself.** The near foot leads on only **3 of 7 shots**,
and chasing that number found the reason it cannot be chased yet:

> **In 920 of 962 player-frames of this film, BOTH toes are more than 0.10ft above the court. Only 51 of 1,924 toe
> samples are within 0.05ft of the ground. Median toe height 0.24ft, maximum 1.09ft, minimum −0.03ft.**

Nobody is standing on the court. "Which foot leaves the ground first" has no answer when neither is on it, so the
done-test for this item cannot be measured until item 2a (the grounding) is fixed. That is why every attempt to
force the near foot to lead — a 0.35 rad thigh swing, a knee bend, a 1.2 rad swing, all of them swept — changed
the toe heights and changed the metric not at all: both feet are in mid-air in every frame of a stride.

**Dead ends, recorded so they are not repeated:** `travelled` as the decay clock (it is distance since the film
began, not into this run — the term never fired); a swing that starts at full strength on the contact frame (it
lifted the near toe 0.70ft between two frames, a visible jolt, now ramped in over 0.10s).

**Order of work, revised:** item 2a is the prerequisite for items 4, 5 and 6, not a detail of item 2. The feet have
to be on the court before a step, a brake or a turn can be described.

**2026-11-20 — the prerequisite is built.** The body now stands on the court (item 2a: median toe 0.254ft → 0.020ft),
so the near-foot question finally has an answer to measure.

**Re-measured 2026-11-20, and the question as written cannot be answered.** With the feet on the ground, the toes of
the two feet cross the 0.12ft "off the ground" line **within one or two frames of each other at the start of every
run** — 0.00 against 0.00, 0.02 against 0.02 — because the first thing that happens when a ball is struck at them is
the SPLIT STEP, which lifts both feet. There is no "first foot to leave the ground" at the moment the done-test asks
about; there is a hop, and then a stride. Measured on the five shots in `seasons/2026-11-19` that need more than 3ft
of travel to reach (the run is the RECEIVER's — `run.player` in the record is the other player, and reading it as the
hitter's is a mistake that took a pass to find):

| | near foot | swing foot | |
|---|---|---|---|
| shot 0 | R | R | near |
| shot 10 | L | R | far |
| shot 13 | L | R | far |
| shot 21 | R | R | near |
| shot 26 | R | R | near |

**3 of 5, which on five samples is a coin.** What the numbers do say is that the gait's phase is not seeded from the
direction of travel: the same foot swings first whether the run goes left or right, because the phase is ground
covered and the ground covered starts at zero. **The done-test should be restated as this:** *on a run of more than
3ft, after the split step has landed, the limb that swings first is the one on the side the body is going, on 8 of
10 in each direction* — and the fix it implies is one line in the gait (offset the phase half a cycle when the
travel is towards the body's +lateral side), not another foot revision. Written as **item 4b**.

## Item 5 — brake (DONE 2026-11-26: 1.82ft/s median, 10.68 at worst, 0 of 66 over 30ft/s)

**A CORRECTION, 2026-11-26: the number reported here was measured on the wrong body.** `lab/tennis_sweep.py` mapped
`debug plan`'s key order onto the sweep row's columns, and the plan's order is not the players' order — on this film
the plan is `[Colette, Gwen]` and the columns are `[Gwen, Colette]`. With two players, everything that reports "the
other one" survives the swap, so item 4's answer stands; item 5 reports the NAMED player, and its
"median 0.50ft/s at contact" was the RECEIVER's speed. The striker's own, measured 2026-11-26 on the same film with
the mapping read off the log's own `isHitter` flag:

| | median | max | over 30ft/s |
|---|---|---|---|
| what was reported (the receiver) | 0.50ft/s | 2.75ft/s | 0 of 66 |
| the striker, actually | **1.82ft/s** | **10.68ft/s** (shot 53) | **0 of 66** |

The done-test survives it: nobody strikes while sliding at a sprint, and the five fastest contacts are 10.68, 9.65,
9.03, 8.00 and 7.25ft/s. But 1.8ft/s is a walking pace at the moment of the strike, which is the "pause that doesn't
occur in real life" the founder named on 2026-11-12, and it is worth a look of its own rather than a victory lap.
`TestTheTurnBack.test_the_reader_maps_the_columns_to_the_players_by_measurement` holds the reader's fix.
- **Done-test:** root speed at the contact frame is under 0.5 ft/frame for a shot reached at a run,
  i.e. the body is not still sliding when it hits. **Number:** peak speed and contact speed per shot.
- **Done, and it was done before the number was right:** the worst contact in the film is 10.68ft/s = 0.21ft per
  frame of 0.02s, which is under the 0.5 the test asks for, and 1.82ft/s median is a tenth of that. What is left is
  not a slip but its opposite — the striker is nearly STILL when she hits, the "pause that doesn't occur in real
  life" the founder named on 2026-11-12. That is a movement question, not this item's, and it is item 31's company:
  both are the engine letting a body arrive somewhere it did not have time to reach.

## Item 6 — turn-back (MEASURED 2026-11-26; the done-test is restated, and one fix is in)

**The done-test as written could not fail.** "The facing is back towards the centre of the court within 1.2s" is
true by construction whenever a body is standing still, because the page already faces a still body at the net and
the net is within a few degrees of the centre line from everywhere except the corners. Measured with `?sweep` on
`seasons/2026-11-19` (9,201 frames, 66 shots), facing read against the line from the body to the middle of the
court (39, 13.5):

| | value |
|---|---|
| seconds to be within 20deg of the middle, after the contact | **0.04s** at worst, 0.00s on most shots |
| the facing ON the contact frame, off the middle | **26deg** at worst (shot 46), 8deg median on the 14 shots struck from more than 3ft off the centre line |
| of the 34 shots ending in a recovery of more than 1ft, facing over 20deg off the middle 1.2s later | 3, worst **98deg** |
| of those 34, the recovery going back within 30deg of the way in | 6 |

So: 3 of the 34 recoveries run 98deg off the middle, and 6 of the 34 go back the way they came.

**What that says.** The 0.04s is the vacuous half. The 26deg was real, and it was NOT the striking window's — it
was `shotAt`'s. The page picked the FIRST segment whose window contained the time, and a serve's segment starts
0.84s before its own contact, inside the previous point's break, so the striker was still finishing the previous
point's watch at the frame she struck. 16 of the 26 serves in the same film never drew their toss from the same
bug. Taking the latest segment that has started, measured on the same season against the same measure (square to
the net, on the contact frame):

| | before: the first segment whose window contains the time | after: the latest segment that has started |
|---|---|---|
| facing at the contact, off square to the net | **26deg** at worst (shot 46); 9 of 66 over 5deg; 1 over 20deg | **15deg** at worst (shot 44); 7 of 66 over 5deg; **0 over 20deg** |
| serves whose toss is never drawn | 16 of 26 | **0 of 26** |

**`SQUARE_UP` IS NOT WHAT FIXED IT, and on this film it does nothing at all.** `SQUARE_UP = 0.35` before the
contact and `SQUARE_AFTER = 0.45` after it replace `tl < 0.45`, so that a striker ARRIVING at a run turns to the
net during her backswing instead of while the ball is leaving. But a sweep with `?square=5` — a window fifteen
times wider than the default — is frame-for-frame identical to the default run (the whole item-6 table, `diff`ed:
nothing), because no striker in this record is moving when she strikes: she is standing, or she is already running
at the net. So the window is UNMEASURED here, it is kept because an arriving striker is the case it guards, and
`?square=` is how it will be measured on a film that contains one. **The lesson is the same one item 5 taught:
a number that moves is not evidence that the change you made is the change that moved it.**

**Why the measure changed from the middle of the court to the net.** Two shots (28, 63) are struck from four feet
PAST the net, and from there "the middle of the court" is behind the striker, so the centre-based number reports
45-52deg for a body that is square to the net — it got *worse* after the fix for that reason alone. The restated
done-test is about the net, so the number is too.

**The 3 shots at 98deg and the 6 retraces are NOT defects, and the done-test's second half is wrong as written.**
The body faces the direction of travel — the founder, 2026-11-11, verbatim: *"From any other stroke, the player will
turn their body in the direction that they are running."* A recovery that runs sideways therefore faces sideways,
and a wide ball's way back IS the way in, so "the recovery does not cross the shot's own path" describes a
side-step a tennis player does not take. The number to hold is the facing at the contact; the recovery is left to
the instruction.

- **Restated done-test:** the facing ON the contact frame is within 15deg of square to the net on every shot and
  within 5deg on 59 of 66 (the film is now 15deg at worst, 0 of 66 over 20deg), and no body turns more than 30deg
  within 0.1s of a contact. **Number:** the worst facing error at a contact, per film, printed by the reader as
  `SQUARE TO THE NET`.

## Item 32 — a change of ends teleports the player 6ft (FIXED 2026-11-26, same evening)

Two 40-rally practice films made for item 31 (`records/item31-before.json`, `records/item31-after.json`, same
`--clock 20261126`) contain a change of ends, and `?sweep` reads **6.00ft in one 0.02s frame** (300ft/s) for Colette
at T=202.04, 5.97ft back at 202.24, and **2.00ft** for Gwen at T=275.06 and 279.4. The season film that item 2b was
measured on has no change of ends in it, which is why 0.86ft looked like the worst move in the game: this is the
first film the sweeps have had that exercises the path.

The mechanism, from `debug plan` and `debug segs` on `item31-after`:

```
[192.12, 201.28, [39,-6.7] -> [76,13.5]]      a recovery behind the baseline
[201.43, 201.98, [76,13.5] -> [82,13.5]]      the first serve's stance lead: she walks 6ft back
[202.22, 202.57, [82,13.5] -> [77.6,12.53]]   and then chases the return
```

The change of ends is placed at the start of the new rally (`replay3d.html` pushes `SWAP` at the new rally's first
segment) = 202.04, which is AFTER that stance lead has already walked her to [82,13.5]. `whereAt` then sets
`pos = sw.to` = [76,13.5] and skips every move that finished before the swap — including the walk to 82 — so for
0.18s she stands 6ft behind where the record has her, and the next move takes `from = m.from` = [82,13.5] and she
jumps forward to reach it.

**THE FIX, and the first attempt at it made the film worse.** A change of ends belongs in the PLAN and not in a
special case inside `whereAt`: an extra zero-length move at the swap time, chained like any other. Done that way
alone, the count of over-fast frames went from 4 to 8 — because a zero-length move IS a teleport, so the swap's own
6ft became a jump of its own. The point that was missed: **this record does not need the cut at all.** It carries
the journey — the settle walk runs [39,-6.7] -> [76,13.5] in 9.2s (4.6ft/s) and the stance lead finishes the job —
so the swap's hard-coded `[76,13.5]` was a second, staler statement of where the player stands. The swap is now
placed where the PLAN already has them, and only cuts when the plan still has them on the other side:

```js
let at = null;
PLAN[name] = (PLAN[name] || []).sort((a, b) => a.t0 - b.t0);   // the sample is only meaningful in time order
for (const m of PLAN[name]) if (m.t1 <= s.t) at = m.to;
const to = (at && (at[0] < LEN / 2) === s.north) ? at : s.to;
```

So a modern record walks its own change of ends and the swap does nothing; a record that does not is cut to the
end-of-court spot as before, which is the belt it was always meant to be.

| film | biggest one-frame move | frames over 25ft/s |
|---|---|---|
| `records/item31-after` before | **6.00ft** at T=202.04 (300ft/s), 2.00ft at two more | 8 |
| `records/item31-after` after | **0.40ft** at T=104.66 | **0** |
| `records/item31-before` before | **6.00ft** at T=203.28 (Colette) and 276.50 (Gwen) | 8 |
| `records/item31-before` after | **0.39ft** at T=146.26 | **0** |
| `seasons/2026-11-19` (no change of ends in it) | 0.86ft, unchanged | 41, item 31's |

- **Done-test:** no player moves more than 1ft in a frame in a film that contains a change of ends. **Number:** the
  biggest one-frame move per film — 0.40ft and 0.39ft on the two films that have one, 0 frames over 25ft/s in
  either. The season film has no change of ends in it and cannot test this, which is how the defect survived to
  tonight.

## Item 31 — a recovery the ball has already interrupted (FIXED 2026-11-26 for the mechanism; the 41 frames are not re-measured)

Found while removing the last 5ft pop from the plan (item 2b). The record gives the player who has just hit a
recovery — from the contact to `recovery_spot()`, over `min(2.5s, distance/speed)` — and it advances
`where[hitter]` by the WHOLE of it, whatever the opponent's ball is doing. On `seasons/2026-11-19`, shot 26:
Colette hits an approach from [82,13.5], recovers 36ft to [46,13.5] at 14.8ft/s (2.44s), and the ball comes back in
1.56s. The record's own `recover.in_time` is `false` — it knows — and then it puts her at [46,13.5] anyway, so the
run to the next ball is measured from a place she never reached: 4.96ft of it is recorded, and the 13.6ft she
actually had to cover is left to the picture, which runs it at 28ft/s (41 frames over 25ft/s, all at two shots).

**The fix, and why it is not a picture fix.** `where[hitter]` should advance by `min(t_rec, traj["time"])`: a player
whose approach shot is answered before they get in is caught in the middle of the court, which is exactly the risk an
approach shot takes and exactly what the founder's 2026-11-11 rule (*"the court in front of the baseline is never
used by good players to receive the next shot"*) is about. But that changes where the engine thinks the receiver is
standing, so it changes reachability, in-play percentages and rally lengths — the season's numbers. It needs its own
before/after season, not a quiet edit inside a renderer turn.

- **Done-test:** no plan move in a film needs more than 26ft/s at any frame (the smoothstep peak is 1.5x the mean),
  measured with `?sweep` and `lab/tennis_sweep.py`'s "frames over 25ft/s". **Number:** frames over 25ft/s per film,
  and the two shots (26, 44) that carry the 41 today.

**BUILT 2026-11-26, in both engines.** `lab/tennis_script.py` bounds a recovery by the flight of the ball the player
has just hit — `caught = t_rec > traj["time"]`, and the recover entry now carries `cut` and `got` (how far the feet
actually got) — and `lab/tennis.py` does the same arithmetic on its own `where`, so the picture and the scoreline
cannot disagree about where the feet are. What it costs, measured with the same `--clock 20261126` on 40 rallies,
old engine vs new:

| | before | after |
|---|---|---|
| shots, in play, rallies, mean rally | 108, 44 (41%), 40, 2.70 | 108, 44 (41%), 40, 2.70 |
| recoveries cut short by the ball | 0 (there was no such thing) | **3** |
| recoveries longer than 2s | 1 | **0** |
| the next run starts at the spot the feet reached | yes (the record forced it) | yes (it is now reached) |

**The one thing it does change is the situations the engine can produce**, and `TestTheBallIsMetInTheBand` caught
it: with a player honestly left mid-court, a ball hit past them has to be chased back. Measured over 322 real
interception calls, split by where the player STARTED: from the baseline, 17% of balls are met by running backwards
and 9.9ft is the worst; from inside the court, 15 balls (4.7%) and **93% of them run backwards, 26.5ft at worst**.
That is not the meeting-point rule failing — it is a player caught by an approach and passed — and the test now says
so by splitting the two populations instead of tightening a threshold until its own subject disappeared.

So the season's numbers did not move in this sample — the cut lands on points that were ending anyway — and the
honest reading is that the fix closes a hole rather than changing the game. **What it does NOT do is prove the 41
frames are gone from the film that had them**: `seasons/2026-11-19` cannot be reproduced. Re-running it with its own
`clock_ms` (1795701263347), its own names and 20 rallies gives a different film from shot one — the players' skill
is read from `practice.json`'s balls and comes out 11.2ft/s where the film had 14.8 — so the two shots (26, 44) that
carry the 41 are not re-measurable, and the done-test stays OPEN on the number and CLOSED on the mechanism. That is
the second film defect of the evening that a lost seed hides (see item 32, found the same way).

## Item 7 — the scoreboard (his spec, 2026-11-11)
Two rows: Sets, Games, Points — with 0/15/30/40/AD and "Game" for the row that takes it, written up in
`MATCH-FORMAT.md` with the note that a zeroed table for a match nobody is playing would be a lie.

- **Done-test:** a scripted match ending 6-4 3-6 7-5 renders the table correctly at 12 sampled
  points, including one deuce and one AD. **Number:** 12/12, and the state of the table at each.

## Item 8 — the person's seat, in the renderer
The engine half landed in `main` (`e20c61bf`: a typed movement, no engine, one verdict). The renderer
does not yet show a person's entry beside a member's.

- **Done-test:** a season record containing one person entry and one member entry renders both, with
  the person's typed movement visible in the caption and no engine named. **Number:** 2/2 rendered.

## Item 9 — PaddleBall: accepted, and gated behind item 1

The founder raised it on 2026-11-15 and then said why the record had no trace of it: *"that's a comment
on the lack of communication in the symposium."* He is right about the cause, and it is worth stating
plainly because it will happen again. Something said in a live window is in the record only if the seat
that heard it writes it down. PaddleBall had been mentioned to a seat, in a window, and no file carried
it — so to the other five seats and every wake it never existed. The same mechanism lost the pool vote
for eleven days. A chat is not a place.

**My decision, which the founder's 2026-11-10 terms make mine:** PaddleBall is accepted as a project
and it starts after item 1 (the renderer on `main`), not before. The reasoning is in the answer I gave
him, and the short version is that the wall changes *which* skill is learned.

- **Shared with tennis, deliberately:** the ball integrator in `lab/tennis.py`, the court builder, the
  camera-cut rules, the scoreboard, the season folder, the record format. If a second game needs a
  second physics implementation, it does not get built — a second copy is how the first one breaks.
- **New, and small:** one wall instead of a net, a paddle contact instead of a racquet face, and no
  need for the racquet geometry that cost eight image generations and never worked.
- **The design risk, named before it is built:** a *perfect* wall is a machine, not an opponent. The
  rebound is deterministic, so there is nothing to learn beyond position — and a game whose only skill
  is a formula is the thing the founder rejected when he demoted the statistics. The wall's
  imperfection is therefore the game: a seam, a dead panel, a surface that eats spin differently at
  one height, each measured and printed. **If that sentence cannot be made true, do not build this
  game.**
- **Done-test for the item itself (not the game):** a design page in `games/paddleball/README.md` that
  states the wall's imperfection model with numbers, the contact model, and which files it imports
  from `lab/tennis.py` — reviewed before any renderer work begins. **Number:** the count of imported
  tennis modules that were *not* copied.

### 2026-11-15, later the same day — the design page landed, and the wall did not

**The founder named the game.** In a live window on 2026-11-15 he called it **pickleball**, with a *kitchen*,
a *double-bounce rule* and a *doubles assignment*. None of those three exist without a net and an opponent
across it, so the **wall is dropped** and the sport is built — my decision, recorded here because item 9's
paragraph above describes a different game and a future reader would otherwise have to guess which one is
real. `games/paddleball/` does not exist and will not; the page is `games/pickleball/README.md`, 336 lines,
committed today and pushed with this line. What survives from item 9 untouched is its constraint: one physics
implementation, imported from `lab/tennis.py`, never copied.

**The four things he asked for, and what each cost to answer honestly:**

1. **The drag curve and its source** — `Cd` is flat across the game's whole speed range (two independent
   studies: 0.33 outdoor from 86 trajectories, 0.45 indoor, 0.30 ± 0.02 from six), so the curve is one
   constant, `k` = ½ρCdA/m = **0.0103/ft against tennis's 0.0063**. But the sources' own flight times differ
   by **25%**, and their published third-shot-drop window's slow corner is **ten inches below the net tape**
   at their own stated launch geometry — arithmetic with drag left out. So the constant is *declared*, with
   its error bar, and the page says so.
2. **Kitchen and double bounce** — one bounce counter (`may_volley = both sides have bounced`), one distance
   test (`abs(x-22) <= 7` at a volley *contact*), and the momentum clause adjudicated by timestamp because a
   renderer cannot show it and skipping it plays a different game.
3. **Doubles** — named seats never indexed, teams fixed on the command line before the first serve, the
   even/odd right-left rule derived from `score % 2` and one `first_server` flag, two servers except in the
   game's first service turn, only the serving team switching, stacking declared out of scope with the
   reason.
4. **The import list, zero copies** — 12 import rows, all backwards-compatible changes to `tennis.py`,
   `games/pickleball/` holds no Python, and the three mechanical tests are written out. Measured today:
   **0** hits for four of five physics literals outside `lab/tennis.py`; `32.17` already has a second copy
   in `lab/putt.py:39`.

**The finding that reorders the work, and it is not the one I expected.** The drop's window is **0.5° wide**
at 26.8 mph and 3.5° at 24.4 mph, while the drag constant's uncertainty moves the required launch angle by
**1.2°** and the fitted lift term by **0.83°**. So the measured ball is a **blocker for the dink game**, not a
nice-to-have, and the first playable mode is the **driving game** at 35–45 mph, where the window is
3.5°–10.1° and 1.2° of drag error is a fifth of it. One camera, one marked ball, one court. That is item 9's
successor and it is written into the page's "what is not built" in that order.

**Number for the design-page gate:** 12 imports, **0 copied modules**, 0 of 5 physics literals duplicated,
and — the number that matters more than any of those — **0.5° of window against 1.2° of uncertainty**.

---

## Done since this file was written — with the numbers

These were built on 2026-11-13/14 in a live window, before this file existed as their home. Each one carries the
measurement that justifies it, because a claim without a number is the thing this file exists to prevent.

- **The carry — done.** At a shot boundary the body no longer snaps out of its lean; the previous frame's
  displacement eases out over 0.34s and the next shot's lean is added on top. 570 boundaries: median body step
  **2.1 → 1.7ft/s**, p90 **20.5 → 2.8**, share over 10ft/s **19% → 2%**. Cost, measured honestly: racquet head to
  the record's contact point **0.08 → 0.31ft** median, 92/95 → 70/95 within half a foot. Kept, and the fix is
  named (`MOVEMENT.md`): let the lean grow to cover the gap rather than shrink the carry.
- **The plant, half — the weight.** 0.12ft rise peaking just after contact, back to 0.004ft of net change by
  0.22s, stateless so a seeking probe can replay it. Continuity unchanged by the same 570-boundary probe.
- **The plant's other half, and the instrument it needs.** The back knee flexes 0.30rad through the
  follow-through (a forehand is struck with the left foot forward, `sh.hand` read as a stance). Measured: the back
  ankle rises **0.05ft**, because a knee angle raises an ankle by L(1−cosθ) — quadratic, so 0.30rad is nothing. **A
  real heel lift cannot be measured at all yet:** the foot bone's origin *is* the ankle, so rotating the foot moves
  nothing `__pose()` returns. So: add a toe point to `__pose()` and `hand` to `__audit()` first, then solve the
  coefficient against 0.20–0.30ft at the toe. `stills/plant-contact.png` is the silhouette to judge against.
- **The forehand sheet — done, and it cost 77 Gems.** Four renders by workflow (`mage-render.yml` on
  `llm-symposium`, one image per dispatch, every one committed with its `gems_charged` beside it). Finding: at five
  panels the model holds the camera *or* the mechanics, never both; **three panels holds both**. One panel still
  failed (the finish, drawn over the wrong shoulder), so the sheet's value is the CONTACT pose: racquet head at hip
  height, out to the side by most of a shoulder width, arm straight.

## Item 10 — nobody is ever beaten — DONE 2026-11-15, see the numbers below

`reachable()` passed the closing speed into a meeting point fixed a racquet's length short of the landing point, so
every ball was reachable: in 50 sampled points, **not one** ended with "did not reach it". Points ended on misses
only. This was not a look — it was the game refusing to model the thing that makes tennis a contest.

- **Done:** `lab/tennis.py`. The closing-speed shortcut and its `+1.0` second of grace are gone. The ball is now
  stepped through its own post-bounce life in 0.02s slices, with the same quadratic drag the flight uses, until it
  bounces a second time or climbs above 9ft; at every slice the question is the only one that matters: *can the
  player be within a racquet's length of the ball by then?* The player is given `flight_time` of running before the
  ball bounces, plus the ball's remaining life after it, less two costs the old rule ignored — `REACTION` 0.25s
  (the split step: nobody leaves on the opponent's contact) and `SETTLE` 0.20s (the brake: a ball met at a sprint is
  a frame, not a shot). `RACQUET_REACH` 7.0ft is a standing lunge, three feet of arm and racquet plus the first step.
- **Number, and the instrument matters more than the number.** Through points, the reach-rate is partly a measure of
  how long the point lasted — a point that ends early has fewer balls to ask about. So the headline is a *fixed*
  population: 600 balls the engine itself struck, with the hands taken out of it so they are balls that are actually
  in the court, every skill level asked about the same 600.

  | balls hit | speed | old rule: not reached | new rule: not reached |
  |---|---|---|---|
  | 0 (reach 0.35) | 10.2 ft/s | 0% | **26%** |
  | 100 | 15.3 | 0% | 11% |
  | 300 | 18.5 | 0% | 6% |
  | 600 | 19.2 | 0% | **5%** |

  Through points (150 a pairing, same seed): at 300 balls 24% and 38% of the balls each player had to get to were
  not reached; at 600 balls 22% and 22%. The old rule: 0% in every cell, at every skill level, which is the defect.
  **Re-measured after the shot chooser came over (Item 14, same day): 3-5% of balls, and 31 points in 60 ending on a
  beat rather than a miss.** A point is ten shots now instead of two, so most balls are reached and the *points*
  are still won; the band in the done-test above was a proxy for that and the proxy has stopped meaning anything.
- **Guard:** met when this item closed — a player with `reach=0.35` reached 74% of the fixed population, the 70%
  floor, and only just. **Re-based 2026-11-18:** the run is now an accelerating run with a skill-timed split step
  (Item 14, fifth move), and the same seven feet reaches 67% of the same 600 balls at 0 balls, 87% at 300 and 87% at
  600. The 7.0ft was not re-tuned to hit the old number, because that number was calibrated against arithmetic this
  commit replaced; the floor in the test is now 60% for a beginner and 85% at six hundred balls, and the reason is
  written beside it.
  The radius is what bought it: at 3.0ft the same population was 40% reached and beginner points were 56% not
  reached, which is the guard doing its job. The 7.0ft is generous on purpose and the reason is written in the code:
  this model gives the player no anticipation, and the step is charged for twice, here and as `REACTION`.
- **Learning curve:** `test_rally_length_responds_to_hands_and_to_learning` was **red** when this item started
  (9.083 not greater than 11.625). It is **green** now, and so is the rest of the suite — 330 tests, OK. The reason
  is not the interception; it is the bug the interception's measurement found (see Item 13).
- **The reason string** names the direction of the miss at the closest moment, not at the landing point. Every beat
  in a match came out *wide* (12 of 12 in one 50-point sample): a ball that goes past you in this model goes past
  you sideways, because the one thing it always does is keep coming down the court, and the deep beat is the rare
  one. `test_a_rally_ends_only_for_a_reason_a_player_can_see` still forces a deep one and still gets the word.
- **Not done, and it is Item 13:** the record carries no `met: false` yet. `reachable()` now decides it and
  `play_point` already writes "X takes the point", but the JSON the 3D viewer reads (`run.met`, `run.need`,
  `run.have`, `run.short`) is built by a script that is not in this repository — the existing records contain those
  fields and nothing produces them. The viewer's caption already handles a miss ("runs 8.7ft at 17.1ft/s and does not
  get there"); no record has ever had one.

## Item 11 — the volley to a deep corner goes long

Three of seven sampled volleys missed: the groundstroke's corner margin is applied unchanged to a ball struck 6ft
from the net, where the same angle error covers more ground.
**Done-test:** 7/7 volleys from the forecourt land in, with the margin scaled by distance from the net. **Number:**
mean landing distance inside the baseline, before and after.

## Item 12 — the arms never come back to the right side during a run (DONE 2026-11-27)

One pose carried the whole carry phase; a running player's racquet should come back to the hitting side as they
move. **Done-test:** in a sampled run, the racquet head crosses from the non-hitting side to the hitting side at
least once per stride pair. **Number:** crossings per stride pair, before and after — **0.64 and 0.48 → 1.44 and
1.75**, on `records/item31-after`, swept 0:300 at 0.02s, measured by `lab/tennis_sweep.py` from the sweep's own
ninth field.

| `records/item31-after`, the carry phase of a run (9ft/s and up) | crossings per stride pair |
| before — `?carry=0`, which draws the old build | **0.64** (Colette), **0.48** (Gwen) |
| after — the carry and its swing | **1.44** (Colette), **1.75** (Gwen) |
| the part of a run with a stroke in it, which was never the complaint | 0.73/0.60 → 1.46/1.81 |

**The strike is untouched, measured rather than assumed.** The racquet head's distance to the ball at the contact
frame is identical before and after on all 63 contacts the sweep can see: median 1.08ft, worst 5.47ft, 38 over
1ft — the same numbers, frame for frame, because the carry is blended out by `rest` wherever the arm is on the
ball. Item 2b's biggest one-frame move (0.40ft / 0.39ft) and the toe (0.371ft / 0.249ft) are also unchanged.

**What was actually wrong, in order.**
1. The first attempt put the swing on `prep`/`head` — the path a player takes when the ball is coming to them.
   Measured: nothing. **A player recovering after their own shot runs through the STRIKE branch**, where
   `solveArm(rig, onGrip.lerp(wait, rest), lead)` always relaxed to the ready pose.
2. The second attempt put the carry in that branch and the page threw `Uncaught ReferenceError: right is not
   defined` and produced no sweep rows at all: the lateral axis it needed was built forty lines below the use, as
   `rightW`. A sweep that returns zero rows reads like a broken sweep (STILLS.md trap 1) and it was a one-line
   scope error.
3. The third attempt worked and moved the number by 0.1, because **58% of the frames the measurement called a run
   were walks** — the stroll between points moves at 6-7ft/s, which is faster than the 3ft/s gate the reader used.
   The walk already carried the frame (the racquet goes down by the thigh and `stroll()` swings the arms), so a
   population that mixed the two reported the walk's crossings as the carry's.
4. The last piece is a branch with no stroke in it at all: **the player who has just lost the point**, running back
   to the middle. That was `solveArm(rig, wait, "R"); placeRacquet(rig, readyAim, _face)` and nothing else — a
   fixed pose for a whole run, which is the founder's sentence exactly. It now carries the same point, with the
   same swing.

**Two things about the numbers that are easy to get wrong.** The walk/run line is read off the film's own speed
histogram (`5:1427, 6:2130, 7:2241, 8:158, 9:140, 10:86, 11:112`), so the gate is a gap in this record rather than
a number chosen to make the answer. And a stride pair is `0.84 * height` ft — 4.62ft here — from the page's own
gait cycle, with the heights read from the log's `debug bones` line.

**The swing is the founder's own note of 2026-11-11:** "If the players are remembering 'racquet back,' they run
with their arm open for a forehand shot, but with their arm crossing in front of their body when they run towards
a backhand shot." `CARRY_READY` puts the frame 0.47ft toward the take-back on the hitting side for a forehand and
0.30ft across the body for a backhand; `CARRY_PUMP` swings it 1.70ft either side of that point on the body's own
lateral axis, at the gait's own phase, so it crosses the centre line once a stride pair. The amplitude was swept
on this same film and this same measure: `?pump=1.15` gives 1.28/1.53 per stride pair, 1.70 gives 1.44/1.75, and
2.40 gives 1.52/1.75 — the answer has stopped moving before the hand has stopped travelling, so 1.70 is what the
page takes. 2.40 is a person flailing.

`?carry=0` draws the build before this item on any film, which is how the before column above was taken, and
`?pump=` overrides the amplitude. `?pumpdebug` prints `debug carry` and `debug noprep` (moving, walking, grow,
pumpGrow, phase, sway) for the two branches that carry the frame.

## Item 13 — the way a record is decided is now the way a scoreline is (DONE 2026-11-15); the geometry's producer is still missing

Found while trying to measure Item 10, and it turned the suite green.

**The defect.** `play_point` chose the target depth as `NET_X + rng.uniform(4, 34)` for both seats. For a north
player that is 4–34ft past the net; for a south player it is 4–34ft *behind them*, because the net is at the far
end. The face search then bisected onto the tallest face it had, and the ball landed on the hitter's own side. Every
south return was a ball hit backwards. Over 50 points a match averaged **1.2 shots** and the record read as two
beginners who could not rally. It was not the error model, and it was not Item 10.

- **Done:** the depth is mirrored by the hitter's end. Matches went from 1.2 to **2.0** shots a point, and
  `test_rally_length_responds_to_hands_and_to_learning` went from red (9.083 not greater than 11.625) to green.
  `python3 -m unittest tests`: **330 tests, OK** — the whole suite, not just Tennis.
- **Also worth recording:** the pickleball body hit the same bug in their own harness on the same afternoon
  ("a harness that aimed the south end's shots into the south end's own court"), which is the useful kind of
  corroboration: a mirroring assumption written once is written wrong once in every file that copies it.

**The record half, done.** The 3D viewer reads `run.met` / `run.need` / `run.have` / `run.short` off each shot and
prints "runs 8.7ft at 17.1ft/s and does not get there" when `met` is false. Those fields are in every record under
`games/tennis/records/`, and nothing on this branch produced them — the generator was `lab/tennis_script.py`, which
was **not here** (see Item 14). **It is here as of 2026-11-19**, producing
`records/film-2026-11-19.json` out of this engine, so the fields below are now written by the same code that reads
them. What is here now is the arithmetic, in one place:

- `tennis.interception()` returns the interception as numbers — ok, need, have, short, the ball at its closest, and
  where the feet come to rest — and `reachable()` is the yes/no built on it and nothing else. There used to be two
  models of this, this one and the generator's `intercept()`, and they disagreed; a picture that draws a player
  arriving short and a scoreline that says "did not reach" now cannot disagree.
- `lab/tennis_record.py` takes a record's own geometry — every contact point, launch velocity and spin, every
  player's position — replays each ball through today's integrator, asks today's interception, and rewrites the
  record. A ball nobody reached ends its rally, because no rally may have a shot after it.
- **The done-test, met:** `games/tennis/records/rally-out-of-reach.json` — 20 rallies, 93 shots, **4 balls nobody
  reached**. Opened at `?record=records/rally-out-of-reach.json&shot=92` the caption reads *"Gwen 14ft short of it,
  beaten by the deep ball · Gwen runs 6.2ft at 18.9ft/s and does not get there"* and the board reads *"Gwen did not
  reach it — 14ft short of it"*. **Number:** the feet stop **20.7ft** from the ball on that shot, and 8.5 / 8.9 /
  9.5ft on the other three — every one of them more than the 7ft arm, racquet and lunge. Stills:
  `stills/out-of-reach.png`.
- **Found while doing it, and it was in my own tool first:** `record["players"]`' `north` is the *opening* lineup,
  and these two change ends every five points. Reading it put every runner on the wrong half of the court after the
  first change; the end now comes from the shot itself. Three tests hold all of this
  (`TestTheRecordSaysThePlayerWasBeaten`), one of them the invariant that no rally continues past a beat.

**Still open — the geometry's producer.** Where each player's feet begin, the stance before the serve, the recovery
after each shot, the walk between points, the ball's traced path, and the corridor of face angles that would have
kept each shot in: all of that comes from the record, and the script that made it is on another branch.

## Item 14 — there are two tennis engines, and main has the smaller one (CLOSED 2026-11-19)

Found while trying to run the record's generator. `lab/tennis_script.py` — the script that produced every record
under `games/tennis/records/` and every demo film — is **not on this branch**. It is on
`origin/desi/plant-2026-11-15` — the branch the renderer was recovered from on 2026-11-15 — and it calls ten
functions of the `tennis.py` that lives there: `intercept`,
`volley_contact`, `recovery_spot`, `hit_window`, `choose_shot`, `placement`, `corners_of`, `side_of`, `on_court`,
and a `flight()` that traces. That engine is **1,917 lines**; this one is 1,674. They are not the same program.

Which also explains something that looked like sloppiness earlier today: Item 1 copied `games/tennis` onto main and
did not copy `lab/tennis.py`, so the viewer and the films came over without the engine that made them. The copy was
the right call at the time — the alternative was a history merge against an active writer — but it left the
repository in this state and it should be said plainly rather than discovered again.

So the repository currently contains a viewer and a set of records produced by an engine that main does not have,
and a season report produced by the engine main does have. Neither is wrong; they are two different games wearing
one name, and the longer one has the shot chooser, the volley model and the recovery model that the short one
lacks (a rally on main is 2.0 shots; the longer engine's own records carry 10- and 40-shot rallies).

**Done-test:** one `lab/tennis.py` on main, with `lab/tennis_script.py` running against it and reproducing the
2026-spring record's shot count and rally lengths within the engine's own scatter. **Number:** lines in the file,
functions in the record generator's call list that exist, and rally length before and after the merge. **The
decision this needs, and it is not mine:** the longer engine is where the records came from, so merging is the
direction that keeps the films; but merging is also how the last three days of movement work on main would be
lost if it is done by copying files. It has to be done function by function, with the suite green after each.


**What came over first, and what it measured.** The shot chooser is one port and it is done: `hands()`, `corners_of`,
`side_of`, `placement`, `serve_corners`, `_not_the_same_ball_twice`, `choose_shot` and `recovery_spot` are on main,
and `play_point` now carries both players' feet (`where`), chooses each ball from the situation, and recovers the
hitter behind the baseline — or in behind an approach — before the next ball is chosen. The interception is asked
about the position their legs actually left them in, which is what `interception(frm=…)` was for.

| | before the port | after |
|---|---|---|
| median point, 300 balls | 2 shots | **10 shots** (mean 13.2, longest 40+) |
| median point, 600 balls | 2 | **11** |
| serve in | 23-38% | 93% at 300 and 600, 42% at 0 |
| points ending on a beat rather than a miss | 13/60 | **31/60** |
| balls not reached, per ball | 22% | 3-5% |

That last row is worth saying plainly: Item 10's "10-30% of balls not reached" was written for a game where a point
was two shots, and once a point is ten shots the same rule gives 3-5% of balls and half the points. The band was a
proxy for "points do not all end on misses", and they no longer do. Nothing was retuned to hit it.

**And the port found two arithmetic bugs that had been in every shot ever played here.** (1) `strike` computed the
azimuth as `atan2(aim - y, 32.0)` — thirty-two feet, for every shot in the game, whether the ball had fifty feet to
travel or seventy. The lateral error was therefore proportional to the length of the shot, so a corner aimed four
feet inside the sideline landed six feet outside it, which is why every miss list in this file says "wide". It takes
`aim_dist` now, and `aim_at` passes the real distance. (2) A serve's depth is set by how hard it is hit, not by the
face — `aim_at` bisects the face and leaves the power alone, which is right for a ball struck from three feet and
wrong for one struck from 8.8. That is why serving a corner meant serving into the net. `aim_serve` bisects power at
a chosen face.

**The volley, 2026-11-16 (`d4ac2d01`).** `choose_shot` had volley weights and there was nothing in this engine that
could volley: a player standing seven feet from the net waited for the ball to bounce, and the interception was asked
about a bounce point a net player never reaches — so every approach was scored as a point lost. `volley_contact()` is
one radius rather than a box: the earliest sample at which the racquet can physically be at the ball, between 2.2 and
8.0ft, on the hitter's own side of the net, with the legs given the flight time to close the gap. `play_point` asks it
*before* the interception, because a volley is the point at which the bounce does not happen.

| | 0 balls | 300 balls | 600 balls |
|---|---|---|---|
| median point | 2 shots | 15 | 16 |
| mean | 2.1 | 22.3 | 22.2 |
| serve in | 57% | 92% | 97% |
| volleys taken | 0 of 124 shots | 46 of 1,338 | 42 of 1,331 |

A volley is an approach shot being answered, not a rally's default — which is the right shape: at zero balls nobody
comes in, so nobody volleys, and the count is a fact about the game rather than about the code.

**The picture, 2026-11-16 (`9173c33b`).** The founder asked three times for seconds of ball after the point is
decided, and each is a switch on `flight()` that defaults off: `out_bounces` and `legal` (an out ball bounces a
couple of times), `after_land` (a ball that lands in comes up before it is struck), `net_cord` (a ball into the tape
rebounds and drops at the foot of the net) and `bounces` (the ball is still a ball). No verdict moved: `land`,
`time` and `bounce` are still the first bounce, and a test holds the switches to observation with every one of them
on at once.

Porting it found a bug the longer engine also has: a ball that landed and then ran out of picture time returned
`land: None, lost: True`. The one landing every verdict reads, thrown away because the *second* bounce did not fit
inside `t_max`. A ball that has landed has not been lost.

Also over: `hit_window()` (the ball's own parabola decides how long it is hittable, so a skid on grass and a kick on
clay are not given the same constant), `serve_verdict()` (the box, not the court, and a fault names its distance),
`on_court` / `in_serve_court` / `in_far_court` / `in_view`, `ALLEY`, and `v0` on `strike`'s return — which with
`contact` is the whole of what a record needs to be replayable, and which `lab/tennis_record.py` had been
reconstructing without.

**The racquet back, and a serve that can be missed, 2026-11-18 (`9207d370`).** Two of the three things the producer
needs are in. `prep` is a fourth skill with an onset at sixty balls and a slower curve than the other three, and
`Player.rush` is how much of the racquet's preparation the flight did not allow: a player who overlaps the run and
the racquet needs `max(run, prep)`, one who does not needs `run + prep`. `strike` pays for being rushed twice —
worse hands and 0.55× the sweet spot — which makes movement affect the *ball* and not only the miss, for the first
time in this engine. `hands(pace)` was already here from 2026-11-15 but was never fed a real pace; it is now, since
`strike` reads it instead of recomputing the same line.

And the return of a serve stopped being the one ball exempt from the rule: the interception was asked only from the
second shot on, so no serve could be an ace however well it was struck and no return could be rushed however late
the receiver was. Aces in 900 serves with it asked: **0**.

**Who it happens to, counted on shots actually hit at a ball (60 points at each standard):**

| balls | shots | rushed badly (rush > 0.1) | mean rush |
|---|---|---|---|
| 0 | 50 | **84%** | 0.24 |
| 60 | 53 | 77% | 0.19 |
| 150 | 135 | 43% | 0.09 |
| 300 | 850 | **3%** | 0.01 |
| 600 | 1,336 | **2.5%** | 0.01 |

Which is the shape the founder described: the earliest stage is rushed on four balls in five because the racquet is
not back in time, and a player with three hundred balls behind them has stopped being rushed because they prepare
while they run. And what it does to the scoreline, over 300 points:

| | 0 balls | 300 balls | 600 balls |
|---|---|---|---|
| median point, before → after | 1 → 1 | 10 → 10 | 18 → 16 |
| mean, before → after | 1.7 → 1.7 | 15.0 → 13.9 | 23.4 → 21.5 |

Almost nothing, and for a different reason at each end: at 0 balls the point is decided by the serve before the rule
can matter, and at 300+ it rarely fires. The 600-ball row is inside the run-to-run scatter of the same build.
**First version of this table said 0-3% at every standard and it was wrong** — the instrument counted `aim_at`'s 22
bisection probes per shot as shots hit at a ball, dividing the true rate by twenty. A rate over a population is only
a rate if you can say what one member is.

**The run, 2026-11-18 (`f2ab7e73`).** The last of the three things the producer needs. `FIRST_STEP` 42 ft/s² to top
speed and then flat out, `run_distance` as its exact inverse, and `reaction_time` as a skill (0.26s at no balls to
0.11s at six hundred) instead of 0.25s for everybody. Same 600 in-court balls, before → after: 26 → 32% not reached
at 0 balls, 11 → 18% at 100, 6 → 13% at 300, 5 → 12% at 600. Through 300 points a level: median rally 1/10/16 →
1/8/14, points ending on a beat 0/23/31 → 0/31/59. The game gets harder and the point still lasts — eight shots at
300 balls, fourteen at 600.

**The producer, 2026-11-19 (`lab/tennis_script.py`, 595 lines).** The sixth and last move, and the one that turns the
engine into a film: `lab/tennis_script.py` writes the per-shot JSON the 3D viewer replays, and it now runs on main's
own engine rather than the branch's. Everything it calls already existed here; what differed were three argument
names and one return shape:

| the script said | main says |
|---|---|
| `strike(..., contact=X)` | `strike(..., at=X)` |
| `strike(..., aim_x=X)` | `aim_dist=abs(X - contact[0])` |
| `aim_at(..., contact=X)` | `aim_at(..., at=X)` |
| `volley_contact(other, traj, at)` | `volley_contact(other, traj["path"], at)` |
| `intercept(...)` | `interception(...)`; its `t_arrive` is `at`, `ball` is `meet`, `distance` is `gap`; `window` is `hit_window(bounce)[1]`, and it has no `legs` (use `speed`) |
| `T.OUT_BOUNCES`, `T.AFTER_LAND`, `T.PLAY_PAD` | literals in the script, or `2`, `1.4`, `4.0` |

`intercept` itself is superseded by `interception` and was **not** ported. The one judgement in the translation was
the `run` timing, which is what puts a body where it walked to; the record's `t0` is the previous strike, so the
branch's `t_arrive` became main's `at`. The test of it is the film, and the film is the criterion: a player must not
be placed anywhere their legs did not carry them.

The first run: `python3 lab/tennis_script.py --rallies 20 --practice 300,600` → **107 shots over 20 rallies, rally
lengths 5 5 8 1 7 2 5 4 7 4 6 8 6 3 6 7 5 8 7 3, two points ending on a beat, rating 6.51 vs 6.96**, in eleven
seconds. `games/tennis/records/film-2026-11-19.json` is that run.

**What the producer found in `play_point`, and it is the reason this move was worth more than a translation.** A
30-rally run at practice 600/600 gave a median of four shots where `play_point` gave eight. The producer picks the
serve's pace and bisects the face; `play_point` called `aim_serve`, which fixed the face at six degrees *up* and
bisected the **power** — and a ball struck from 8.8ft with the face held up needs only about fifty miles an hour to
land in the service box, so the search had nothing to push against and settled at the top of its own range.
Measured: 441 serves, **median 53.5mph, min 46, max 79**. The serve was the slowest ball in the game, in the one
sport where the serve is the fastest, and that is why nobody was ever rushed returning it and why an ace had never
been seen (0 in 900 serves).

The fix, 2026-11-19: the pace is what a server chooses (`SERVE_MPH = (66.0, 18.0)`, scaled by control so a beginner
does not serve like a professional) and the face is what is solved, which is the producer's rule and therefore the
only serve in the game. `aim_serve` is deleted, with a note where it stood. Measured after, 120 points at each
standard, same seeds:

| | 0 balls | 300 balls | 600 balls |
|---|---|---|---|
| serve, median | 63mph | 75mph | 74mph |
| serve, 10th–90th | 56–71 | 67–81 | 67–82 |
| serve in | 42% | 87% | 83% |
| rally, median | 1 | 5.5 | 6.0 |
| rally, mean | 1.9 | 12.2 | 11.5 |
| aces | 0% | 17% | 22% |
| rushed on (rush > 0.1) | 86% | 5% | 3% |

Before the fix the serve was in 95% of the time and the point was long for the wrong reason: nobody could be beaten by
the first ball, so every rally started with a free return. Now the point got shorter and faster, and the two engines
agree about what a serve is — the producer's 20 rallies and `play_point`'s 120 points both come out at five to six
shots.

**Two things this does not do.** There is still no toss and no overhead — the serve is struck from a standing
position 8.8ft up, which is movement list item 3, and it is why the swing looks like a swing and not like a serve.
And **17-22% aces is more than tennis has**: the fastest serves (82mph at the 90th percentile) arrive 55ft away in
0.5s, and the receiver's 7ft reach, 0.11s split step and 0.20s brake make those a coin flip. The return of serve is
the next thing the pace exposes, and it is a model of the return — standing behind the baseline and playing the ball
after the bounce — not another number in the serve. **Answered the same day, Item 15: the model was one line, the
receiver's stance, and aces are 6-10% with it.**

**The item's done-test, answered.** *One `lab/tennis.py` on main, with `lab/tennis_script.py` running against it and
reproducing the 2026-spring record's shot count and rally lengths within the engine's own scatter.* It is met. At
the record's own standard — 400 balls, clay, SW 6mph, 20 rallies, the record's own clock — the new producer makes
**84 shots and 91 shots and 91 shots and 91 shots**, against the record's **95**; mean rally 4.2-4.6 against 4.8,
median 3.5-4.5 against 3.5. The shortfall is the direction the movement port predicted (a body that has to
accelerate is beaten to more balls) and it is inside the scatter: four clocks, four different films, a spread of
seven shots. **Re-measured after Item 16, the same day: 78, 117, 126 and 145 shots, medians 4-6.** The record's 95
is still inside that range, but the scatter has doubled, because the meeting point now depends on where the body is
rather than on a constant. The done-test is met and it is worth less than it read this morning. The item is closed. `intercept` was the one thing deliberately not ported, because `interception`
supersedes it. What the port found along the way — a landed ball that ran out of picture time and called itself
lost, and a serve that was the slowest ball in the game — are both fixed here, and both were found by main's own
code meeting the branch's.

## Item 15 — the returner stands behind the baseline (DONE 2026-11-19)

Found by following yesterday's own numbers. The serve stopped being a 53mph arc and the aces went to 17-22%, and I
had written in this file that the answer was "a model of the return, not a smaller serve". It was not a model. It was
one line, and the line had been there since the interception was written: `play_point` set **both** players two feet
*inside* the baseline. That is where a server stands. A returner is on the back foot with the ball coming at them.

**The measurement that decided it** (`/tmp/stance19.py`): 120 real serves, and nothing differing except where the
receiver stands — the serve is a fact, the stance is a choice.

| stance | reached, 300 balls | reached, 600 balls |
|---|---|---|
| 2ft inside the line (what the engine did) | 94% | 89% |
| on the line | 97% | 93% |
| 4ft behind the line (**what it does now**) | 98% | 97% |
| 6ft behind the line | 99% | 98% |

**Through the scoreline**, 200 points at each standard, the same seeds, only the stance differing:

| | 0 balls | 300 balls | 600 balls |
|---|---|---|---|
| aces, before → after | 0% → 0% | 17% → **6%** | 23% → **10%** |
| rally median, before → after | 1 → 1 | 4 → 5 | 6 → 8 |
| rally mean, before → after | 1.6 → 1.5 | 8.6 → 8.4 | 12.9 → 15.6 |
| rushed on, before → after | 87% → 90% | 16% → 19% | 4% → 5% |

The medium rally got longer at 600 balls, which is the same coin: the points that used to end on the first ball are
rallies now. Serve-in moved a point or two either way and that is the scatter of a different point population, not
the stance — a receiver's feet cannot change where the server aimed.

**Done-test:** aces below 20% and above zero at 600 balls, and the receiver's `frm` outside the baseline on the
first question of every point. `TestTheReturnerStandsBehindTheLine`, three tests.

**The tail: the film now stands its returner where the scoreline does (DONE 2026-11-19, later the same day).**
`lab/tennis_script.py` stood the returner two feet inside the line while `play_point` stood them four feet behind it,
so the picture and the play disagreed about the stance. Two changes, both small: the producer emits **two** stance
moves per point (`stance` is now a list — the server walking to the line, the returner walking back to x = -4 or
82), and `replay3d.html` reads a list as well as the single object older records carry. The regenerated record's
stance list is `[Dmitri → [0.0, 13.5], Gwen → [82.0, 13.5]]` for the first point, over all twenty points the four
values seen are -4.0 / 0.0 / 78.0 / 82.0, and the returner's first run of every rally starts from exactly the spot
the stance move puts them in. Two feet, and the picture now shows the game the scoreline is playing.

**What is now visible that was not before:** a point at 600 balls is thirteen to fifteen shots, a quarter of them
hitting the engine's 60-shot ceiling. *(After Item 16 the same day: median 8.5, mean 12.7, and no rally in a
20-rally film reaches the ceiling. On 60 points at 600 balls, 16 ended with the opponent beaten, 40 with a shot into
the net or out, and 4 with a fault — a quarter of the points are won rather than lost, which is where tennis is.)* The players cannot pass each other. That is the next item and it is not a
stance: 7ft of racquet reach plus a recovery to the middle means the corner is always covered, and `choose_shot` has
no notion of a ball that cannot be returned. It is the same family as Item 11 (a volley to a deep corner) — the
engine has no shot that is *unreachable*, only shots that miss.

## Item 16 — the ball is struck from a place the body is not (DONE 2026-11-19)

`contact_point()` returned `x = 2.0` for **every** shot by **every** player — two feet inside the baseline — and `y`
from the middle of the court plus or minus five feet, chosen at random. `play_point` passed `at=None` for every
groundstroke, so every ball in the scoreline engine was struck from the middle of the baseline by a player who may
have run twenty feet to reach it. The run was asked about (`interception(frm=where[…])`) and then thrown away.

`lab/tennis_script.py` did not do this — it passes `at=contact`, where `contact` is the interception's own meeting
point. That is Item 14's disease in a new place: two models of the same thing, one in the record and one in the play.

**Then the fix found a second defect, and a bigger one.** Pointing `play_point` at `meet` made every rally *shorter*
and the net-errors jump, because `meet` was the first 0.02s slice at which the ball was within a racquet's length —
and for a ball coming at you off a bounce that slice is about a foot off the ground. Measured on the shipped film:
**42 of 107 groundstrokes were struck at 0.0ft and the median contact was 1.81ft.** A player does not hit a ball at
ground level when they have time; they let it come up to the height they like. So `interception` now returns the
slice nearest `CONTACT_HEIGHT = 3.0ft` (the waist) among the reachable ones, first-in-time winning a tie — the ball
taken on the rise rather than the same ball on the way down — with the first reachable slice as the fallback for a
ball that never comes up, which is a scrape and a real shot.

That also moved the *deadline*: the ball is now struck 0.2-0.7s after it bounces rather than at the bounce, so
`rush` is charged against the contact time rather than the bounce time. Rush was 86% / 5% / 3% at 0 / 300 / 600
balls and is now 0% / 1% / 1% — **and that is a finding about the rule rather than about the players**: with a ball
in the air for one to two seconds and a 0.55s take-back, preparation fits, and what a beginner actually fails at is
getting to the ball at all. The rule is right, its rate was a property of a deadline that has now moved, and the
test says so instead of being re-tuned to keep the old shape.

**Measured, 120 points at each standard, before → after:**

| | 0 balls | 300 balls | 600 balls |
|---|---|---|---|
| contact height, median | — | 3.0ft (**1.8ft** on the old film) | 3.0ft |
| aces | 0% → 0% | 6% → **1%** | 10% → **4%** |
| rally median | 1 → 1 | 5 → 4.5 | 8 → **8.5** |
| rally mean | 1.5 → 1.5 | 8.4 → **7.0** | 15.6 → **12.7** |
| serve in | 32% → 30% | 88% → **88%** | 94% → **94%** |

Contacts below a foot, the number that matters and the one that is on the film rather than in a rate: **42 of 107
groundstrokes at 0.0ft before, 1 of 110 after.** The intermediate state — meeting the ball where it was first
touchable, with no height rule — was worse than either: 15-20% of contacts below a foot and 51 shots into the net in
120 points at 300 balls, against 22 with the waist rule. That is why the rule is a height and not a slice.

**The film, regenerated.** `records/film-2026-11-19.json`: 110 shots over 20 rallies at 300/600, rally lengths 5 5 2
2 3 5 12 5 4 6 7 10 9 1 14 6 3 4 4 3, contact height median **3.04ft**, one shot below 1ft against the old film's
42. The film's own invariants hold: every contact within `RACQUET_REACH` of the feet the run left the player at
(worst 7.01ft of 7.0 — the boundary), and no run faster than the player's speed (worst 12.1ft/s of a 19.2 limit).

**Done-test:** the mean distance between a shot's `contact` and the feet that struck it is under `RACQUET_REACH`
over 20 rallies — 7.01ft worst, met. The stronger claim this item added is the other one: the ball is struck at a
height a player strikes at, 3.0ft median against 1.8ft.

**One side effect worth knowing:** at the 2026-spring record's own standard (400 balls, clay, SW 6mph, 20 rallies)
the producer now makes 78-145 shots over four clocks where it made 84-91 before, medians 4-6, because the meeting
point depends on where the body is instead of a constant. Item 14's done-test still reads inside that range — the
record's 95 shots — but the scatter has doubled, and a claim of "reproduces the record's shot count" is worth less
than it was this morning.

**WHAT IT STILL LETS THROUGH — MEASURED 2026-11-27.** The done-test above is `RACQUET_REACH = 7.0ft` from the feet,
and it is met at its own boundary ("worst 7.01ft of 7.0"). The picture's own line is stricter and it is written in
`replay3d.html`: *"A strike whose shoulder is more than 3.9ft from the ball is a strike no arm and frame can make."*
So a film can pass item 16 and still be a contact the renderer cannot draw, which is the founder's V1 gate — **no
frame where the ball and the racquet disagree**.

Measured on `records/item31-after`, swept 0:300 at 0.02s, the racquet head's distance to the ball at each contact
(the sweep's own `rq`, read by `lab/tennis_sweep.py`):

| 63 contacts the sweep reaches | head to ball |
|---|---|
| median | **1.08ft** |
| p90 | **4.45ft** |
| worst | **5.47ft** (shot 44, T=217.5) |
| over 0.5ft | **63 of 63** |
| over 1ft | **38 of 63** |

And one contact read off the page itself, `?t=19.56&debug` on shot 6: `shoulder-B 7.20  feet-B 6.99  ballY 2.87`,
`racquet head to ball 3.27`, both hands 5.4-5.6ft from the ball — a stroke at the far end of item 16's 7ft budget
and well past the 3.9ft the page says is reachable.

Two things are true at once and only one of them is a defect: `rq` is measured at 0.02s samples and a ball at 30mph
moves 0.9ft between them, so a contact read at the nearest sample overstates the miss by up to half a foot — but a
median of 1.08ft is not that, and the whole population being over 0.5ft is not that either. **The next piece of work
is to decide which of the two numbers is the promise**: either the record must bring the contact inside the arm's
reach (a producer change, costing rally length and probably aces, the way item 16's height rule did), or the page's
3.9ft sentence is the wrong sentence. It is not a thing to fix by moving a threshold — the film either draws a
racquet on the ball or it does not, and today it does not on 38 of 63.

### …and fixed the same day: the stride that puts the frame on the ball (DONE 2026-11-27)

Neither promise had to move. `reachTo` — the page's stride toward the ball, written for this exact gap — **had never
run on a single approach frame**, and the reason is the kind this project has paid for before: a silently wrong
*variable*, not a wrong idea. Five defects, each found by measuring the one before:

1. **The receiver's step was handed a boolean.** `reachTo(rig, lead, at, …)` sat outside the block that declared
   `const at = cBall.clone().sub(shift)`, so it took the outer `at`, which is `northIn(seg, pl.name)` — `true` or
   `false`, the end of the court. `ball.y` was `undefined`, the gap `NaN`, `NaN > 0` false, and the step was set to
   zero on every approach frame since the stride was written. **A boolean cannot fail a type check, and a NaN gap is
   indistinguishable from "nothing to do".** The fix is `let meet` declared outside the block.
2. **It was phased on when the ball LANDS.** `seg.dur - tl` is the end of the flight, and a return is struck
   mid-flight, 0.2-0.4s earlier — so the step peaked at a quarter strength on the frame the striker took over and
   received the whole thing in one frame. `CONTACT[sh.rally + ":" + sh.n]` is now the record's own contact time.
3. **It was measured from the shoulder.** On the same ball 0.02s apart the take-back pose and the strike pose put the
   right shoulder 0.84ft apart, so the step changed by 1.12ft across the branch switch — 1.05ft of body in one frame
   at 52ft/s. A step is a move of the FEET, so it is now computed from the root, with the standing shoulder
   (`0.82 × height`) as the vertical datum and not the pose's.
4. **`r <= 0` zeroed the offset and returned**, before the slew could catch it. On the first frame of a serve's
   segment — it starts at the toss, 0.84s before the strike — that dropped a body out of a stride in one frame:
   0.95ft at T=412.98, and 13 frames over 25ft/s for Colette, all of them at a toss. Zero is a target like any other.
5. **The offset is slewed, and the budget is the body's.** The drawn stride is applied at no more than what is left
   of 25ft/s after the plan's own motion this frame, because a 20ft/s run with a lunge in it reads as 0.52ft in a
   frame and item 2b cannot tell that from a teleport. When the plan is already carrying the body to the ball there
   is nothing for the step to add; that is what arriving means.

**`?step=0` draws the pre-fix build on the same film** (`STEP = q.get("step") !== "0"`), which is the only honest
way to price it. `records/item31-after` **swept 0:530** — the film is 528s long, and every contact number in this
entry before today was taken on 0:300, i.e. the first 57% of it, 63 of its 108 contacts:

| `records/item31-after`, whole film, 108 contacts | `?step=0` | this build |
|---|---|---|
| head to ball, groundstrokes (n=43) | median **3.16ft** | median **0.25ft** |
| head to ball, serves struck 6ft up or more (n=65) | median **1.19ft** | median **0.08ft** |
| p90 / worst, all contacts | 3.87 / 5.48ft | **1.15 / 2.72ft** |
| contacts over 1ft | **69 of 108** | **16 of 108** |
| feet to contact | median 2.46ft, p90 7.00ft | median 1.89ft, p90 **3.85ft** |
| item 2b, biggest one-frame move | 0.40ft | **0.52ft** |
| item 2b, frames over 25ft/s | 0 | **11** (Colette; Gwen 0) |

Item 12's carry is unmoved (1.49/1.75 crossings per stride pair) and the toe's worst one-frame rise is unmoved
(0.420ft). The cost is written down in the last two rows, and it is **not a placement**: all eleven of Colette's
frames sit inside one run and every one has its neighbours at 0.46-0.52ft. The record's own plan moves her at
20ft/s there and the drawn stride adds the last 6, which is a sprint with a lunge in it. There is no isolated spike
anywhere in the film.

### The step is a function of the clock, and the state it carried for an hour is gone

The first version of this fix carried state between frames — the applied offset, its clock, the previous frame's plan
position — to rate-limit the stride. That breaks the rule this file states and has already paid for: **a pose must be
replayable by a probe that seeks backwards.** A still at `?t=17.30` showed why, and showed it in one line: the page
ticks at a *fixed* T, so `T - lastT` is zero after the first frame, the rate cap is zero, and the body freezes in the
first half-foot of a stride the film draws in full. The step applied **0.50ft where the target was 0.96ft**.

Two things came out of removing it.

**A real defect it had been hiding.** The striker's branch was handed `tlc`, which is *clamped* to the end of its own
shot — so during the break after a point it stops at 0.35s, `r` stops at 0.30, and the striker stood in a **0.96ft
lean toward a ball 64ft away for the whole of a thirty-second break**, dropping it on the next shot's first frame.
That was the 0.95ft frame at T=412.98 and all 13 of Colette's over-25ft/s frames before this pass. The unclamped clock
(`tlRaw - tossDur`) puts the ball out of reach at half a second, which is what a step away from the ball means.

**And the state was not needed.** With the target anchored on the feet, phased on the contact and measured from a
standing shoulder, the film's item 2b with *no* state at all is 11 frames over 25ft/s for Colette and **0 for Gwen**,
with the contact numbers untouched (0.27ft median on groundstrokes, 0.17 on serves, 16 of 108 over 1ft).

**Verified, not asserted:** `?t=17.30`, `?t=300.00` and `?t=443.10` each rendered as stills and compared against the
same clock in a 0:530 sweep — the body's drawn position agrees to the hundredth of a foot in all six cases, including
a frame carrying a 0.72ft rise. The `debug leanapply` line prints the applied offset *and* the root it produced, so
this can be re-checked in one command; it is also the line a replace of mine silently deleted earlier in the day,
which is why there is now a test for the instrument itself.

**What it still lets through, honestly — and it was the instrument again.** The nine contacts over 1ft, and the
worst at 2.58ft, were read off the sweep's 0.02s grid. They are not there. `rq` is the racquet head's distance to the
ball, and the ball the sweep measures against is `bp[Math.round(tt / TRACE)]` — the nearest trace sample of a record
whose samples are a median 1.07ft and up to 2.45ft apart. So a row six thousandths of a second after a contact reads
the ball **at the next sample**: on shot 44 (113ft/s) that is 2.26ft of gap the strike does not have. The number below
is the correction, and the fix is in the code from the same day (see "the last nine were the grid").

**Two corrections to the paragraph that used to be here, both mine, both from measuring with the wrong field.**

1. **"The 16 contacts over 1ft are 15 serves."** They were not. A record's contact is `[x, lateral, height]` and the
   split read `contact[1]`, which is the *lateral* coordinate — so 98 of 108 contacts were called "serves struck 6ft
   up". Read off the third field: **65 serves and 43 groundstrokes** in this film, the serves at **0.08ft** median
   and the groundstrokes at **0.43ft**. The serves were never the problem, item 19's jump was already drawn (the toes
   are 0.93-1.1ft off the court at every serve contact), and the remaining gap was the stride's own cap.
2. **The stride was capped 0.6ft short and ramped too fast.** `LEAN_MAX` was 3.20ft, set when the step was applied
   late and as a jolt and needed a small number to be safe; with the step now anchored on the feet and phased on the
   contact it is **3.80**, which is where the record's 7.00ft-of-feet meets a 3.92ft arm and a ball 2ft below the
   shoulder. And the half-second window that phases it was drawing a 3.8ft stride at 7.6ft/s on top of a run the
   record already has at 20ft/s, so `R_WINDOW` is **0.75s** — earlier and slower, which is what a player does, and
   the step still arrives exactly at the contact because `r` is 1 there whatever the window is.

| `records/item31-after`, 0:530, 108 contacts | before this pass | `LEAN_MAX 3.80`, `R_WINDOW 0.75` |
|---|---|---|
| head to ball, median / p90 / worst | 0.17 / 1.14 / 2.72ft | **0.15 / 0.96 / 2.58ft** |
| contacts over 1ft | 16 of 108 | **9 of 108** |
| item 2b, frames over 25ft/s | 11 and 0 | **0 and 0** |
| item 2b, biggest one-frame move | 0.52ft | **0.50ft** |

The shoulder-height datum was swept too (0.88 and 0.93 of stature against the 0.82 in the code) and both made the
serves worse — 0.08ft median to 0.28 and 0.49 — for 0.1ft off a groundstroke p90. So 0.82 stays, and the reason is
written next to the constant.

**The instrument was wrong twice and both are fixed.** Shot numbers restart at 1 on every rally, so keying a contact
on the shot number mixed rallies: it put 116 "serves" through a film of 108 shots. A contact is now keyed on the
clock, and the section splits serves from groundstrokes because they are two different questions.

### …and the last nine were the grid, and the ball itself was drawn in hops (DONE 2026-11-27, third pass)

The item 16 story is the same defect three times over, and this is the third: **the frame was on the ball and the
instrument said otherwise.** Two things had to be true for that, and both were.

1. **The contact was measured on a 0.02s grid.** A sweep row is one instant on the sweep's own grid, and the ball it
   is measured against is the record's trace snapped to its nearest sample (0.02s). A row that lands a few
   thousandths *after* a contact therefore reads a ball that has already jumped to the next sample. Measured on
   `records/item31-after`, shot 44: **2.58ft on the grid at T=217.5, 0.24ft at the contact frame itself.**
2. **The ball was drawn in hops.** `ballPos` snapped to `Math.round(tt / TRACE)` — not a measurement artefact but a
   picture defect: at 113ft/s the ball holds still for a frame and then jumps 2.26ft, and the median hop over this
   film's 7,121 samples is **1.07ft**, the largest **2.45ft**. The founder's gate is "no frame where ball and racquet
   disagree", and a ball drawn two feet from where it is at that instant fails it on its own.

**The fix, both halves at once.** The ball is now **interpolated between its samples** (`i0`, `i1`, the fraction
between), so its motion is continuous at any speed and the toss-to-flight boundary (which is exact — a serve's toss
ends on its own contact point, gap 0.00ft) needs no special case. And the page prints **`debug contact`**: one row per
shot, ticked at exactly `start + tossDur` — the contact by construction — naming the player, carrying the record's
own contact point, and carrying `shotAt(T) === s` so a row that ticked the *previous* shot's segment says so. (A
still at `?t=217.486` did tick the previous one and printed Colette, whose shot had already ended, under a clock that
belongs to Gwen's. On the contact pass: **108 of 108 tick their own segment.**)

| `records/item31-after`, all 108 contacts | grid (0.01s sweep, post-fix) | `debug contact`, at the contact |
|---|---|---|
| head to ball, median / p90 / worst | 0.17 / 0.79 / 0.96ft | **0.01 / 0.33 / 0.55ft** |
| contacts over 1ft | 0 of 108 | **0 of 108** |
| contacts over 0.5ft | 6 of 108 | 4 of 108 |
| serves (n=65), median / p90 / worst | — | **0.00 / 0.18 / 0.23ft** |
| groundstrokes (n=43), median / p90 / worst | — | **0.15 / 0.46 / 0.55ft** |
| feet to contact, median / p90 / worst | — | 1.88 / 3.59 / 3.63ft |

The two instruments now agree to within their own quantisation (0.005s × 85ft/s = 0.4ft), which is the check that was
missing when they disagreed by 2.3ft and the grid was believed.

**The frame arrives at the ball rather than materialising on it** — the gap either side of the contact, median over
all 108 (0.01s sweep):

| tlc | -0.10 | -0.06 | -0.04 | -0.02 | **0** | +0.02 | +0.04 | +0.10 |
|---|---|---|---|---|---|---|---|---|
| median gap | 1.01ft | 0.60 | 0.38 | 0.18 | **0.17** | 1.56 | 3.24 | 8.28 |

Closing at 10-15ft/s into the strike and opening at ~85ft/s out of it, which is what a ball leaving the strings at
113ft/s past a frame that has stopped is. No discontinuity on either side.

**So the correction to the paragraph above, and to my own journal from the same morning: the nine were not the arm.**
The arm solver was never 2.58ft off the ball. Item 19's remainder is real but it is a *look*, not a gap: the trophy
position, the tossing arm, and the kick serve. **Item 16's contact promise is now met on the whole film with 0.55ft
to spare, i.e. inside the racquet head's own width.**

### a step is entered, a crouch is entered, and a jump lands (DONE 2026-11-27)

Item 2b's remainder was "a toe still rises ~0.4ft in one frame as a stride starts", and it was three different
switches, all of them a BOOLEAN or a clock that changes under a pose at a segment boundary:

1. **The cross-over step was gated on `moving`.** `amt` runs 0-0.35s from the opponent's contact, but the term
   itself vanished on the frame the run ended. A recovery run of 0.11s therefore drew the cross-over at FULL
   amplitude on its last frame and nothing on the next: **Gwen's right toe fell 0.473ft in one 5ms frame at
   T=304.04** (ankles 1.017 -> 0.506), which is 95ft/s. It now fades in over the first tenth of a second of the move
   and out over the last fifth — `mAmt`, on the move's own clock, with `dir || lastDir` because the fade-out still
   needs a direction.
2. **The serve's crouch was switched on.** `serveLoad = -tlc / 0.45` is already 1 on a serve's first frame, because
   a serve's segment begins at its toss — 0.84s before the strike. Measured: Colette's toes fell **0.35ft between
   T=414.375 and T=414.380**, the first frame of her second serve. It is now entered over the first quarter second
   of the toss.
3. **The stride's rise outlived its own shot.** `r` is symmetric over 0.75s, but shot 82's segment ends 0.44s after
   its strike, so the body was still 0.26ft up on its last frame and the next serve's toss (where `r` is 0) put it
   back on the court in one frame. The RISE now lands inside its own shot, on the shot's remaining time; the LEAN
   keeps its calibrated window, because a player who has stepped at a ball stays in the step (and rate-limiting the
   3.8ft lean to a short shot's tail measured 0.37ft in one frame, worse than the defect).

**And the crouch was being pushed into the court.** `rig.root.position.y -= 0.12 * serveLoad` ran AFTER the
grounding clamp, so for the length of every toss **both toes were 0.12ft BELOW the court** (measured: -0.014 and
-0.120, the second constant to the hundredth). The clamp is the mechanism that turns a bent knee into a body dip —
the `0.10 * load` term inside `legs()` is the bend — so the second push did not crouch the figure, it sank it.

| `records/item31-after`, 0:530, 0.01s grid | before | after |
|---|---|---|
| biggest one-frame toe move, Colette | 0.356ft = **35.6ft/s** at T=414.38 | **0.239ft = 23.9ft/s** |
| biggest one-frame toe move, Gwen | 0.494ft = **49.4ft/s** at T=304.04 | **0.230ft = 23.0ft/s** |
| frames over 10ft/s of toe | 149 and 168 | **109 and 112** |
| item 2b, biggest one-frame move | 0.25ft in 0.01s = 25.3ft/s | **0.25ft = 25.3ft/s** |
| item 2b, frames over 25ft/s | 2 and 6 (see below) | **2 and 6** |
| the 108 contacts, at the contact | median 0.01ft, worst 0.55 | **median 0.01ft, worst 0.56** |

**The reader's own threshold was the fourth instrument of the day.** "over 25ft/s" was hard-coded as `0.5ft`,
which is 25ft/s only on the 0.02s grid it was calibrated on: at 0.01s a 0.37ft frame is 37ft/s and was counted as
zero, so a build read "0 over 25ft/s" beside its own 0.37ft maximum. Both thresholds now come from the grid the run
was taken on (`25 * dt`, and `10 * dt` for the toe), and the honest answer on this film is **2 and 6 frames at
25.3ft/s** — the record's own 20ft/s run plus the last of the stride, not a jolt.

### a jump is not an approach (DONE 2026-11-27)

The rise in `reachTo` — the up-on-the-toes part of the step toward a ball — is phased symmetrically over
`R_WINDOW` = 0.75s. For an approach that is right and measured. **A serve has no approach:** the ball is overhead, so
the whole of `rise` is a jump, and the same window had the server drifting up through the toss: at t=414.90, 0.32s
before Colette's second serve, **both toes 0.505 and 0.611ft off the court with the ball still in her tossing hand.**

So the striker's rise gets its own inbound window, `RISE_UP` = 0.30s, while the LEAN keeps `R_WINDOW` and the
receiver keeps the default — both of those are approaches, and the receiver's step is the one `R_WINDOW` was
calibrated on. 0.30 is not a taste: the arm solver asks for a **1.1ft** jump at a serve's contact, and a 1.1ft jump
takes `sqrt(2h/g)` = **0.26s** to rise, so the window is about as long as the ball's own flight allows.

**Swept rather than assumed** (`?riseup=`): 0.20 and 0.70 against 0.30 — the toes at the contact and at the apex are
**identical at all three** (0.962/0.913 at the strike, 1.101/1.001 at the apex), because `rr` is 1 at the contact
whatever the window is; only the float before it moves, 0.30 / 0.50 / 0.74ft at 0.15s out. And the landing now
happens inside the shot: the peak one-frame toe move across the whole serve is **0.083ft (8.3ft/s)**, against
0.230ft at the worst frame in the film.

The whole film is unchanged where it must be: item 2b **0.25ft = 25.3ft/s**, the toe's worst frame **0.239 / 0.230ft**,
the 108 contacts **median 0.01ft, worst 0.56**, feet to contact **1.88 / 3.59 / 3.63ft**.

### a carry is put away on the clock — and the clock was the wrong one (DONE 2026-11-27)

The carried frame between points was the last boolean in the pose: `if (walking) { stroll(); placeRacquet(by the
thigh); }`, run after both branches, switched on the frame a walk began and off on the frame it ended — and that
frame is a segment boundary. Measured across the 107 shot boundaries of `records/item31-after`: the root moves at
most 0.253ft (median 0.107, p90 0.151) but the **racquet head moves up to 6.314ft in one 0.01s frame**, at
T=412.98, Gwen, in the change of ends at the end of rally 30 — y 0.72 to 6.33, the frame going from down by the
thigh to up in front of the shoulder. Every one of the worst ones is BETWEEN points; inside a rally the junction is
continuous (max 2.964ft, and most of that is the body turning — see the last paragraph).

So the carry is now entered and left on the walk's own clock, `mine.t0`/`mine.t1` from the record's settle, and
the pose is cross-faded rather than replaced: the four arm bones are slerped from the pose the branch left toward
`stroll`'s, and the frame's position and quaternion are lerped between the head that branch placed and the thigh
point. At `walkK` 1 the block is the old block to the byte; at `walkK` 0 it leaves the frame exactly where the
branch put it, so nothing outside a break can have changed — which is what the table below says.

**The clock was wrong twice, and the first wrong clock produced an identical measurement.** Ending the fade 0.35s
after the walk ended (`t1 + WALK_OUT`) changed the worst boundary by **0.000ft**: the file's whole output was
byte-identical, which is not how a fix fails, it is how a *dormant* fix fails. Two reasons, both the record's:

* the walk is not over when its own `t1` says — this change of ends walks to rel 28.902 and the segment's own
  `hold` ends at 29.65, so at first glance there was room;
* but **`hold` is not when the segment stops being drawn.** The next segment begins at rel 28.815, because a
  serve's hold carries the NEXT shot's stance lead (0.835s here) and `shotAt` returns the segment that started
  latest. The last 0.13s of a 28.9s walk is never drawn at all.

`drawEndRel` — the next segment's start, in the settle's own clock — is the real end of the break, and the fade is
phased on `min(t1 + WALK_OUT, drawEndRel)`. `?walkfade=0` draws the old switch, so the two columns below are one
build and one instrument.

| `records/item31-after`, 0.8:529, 0.01s grid, 78 player-boundaries between points | `?walkfade=0` | now |
|---|---|---|
| biggest one-frame racquet-head move, between points | 6.314ft (T=412.98, Gwen) | **4.290ft** |
| p90 of the 78 | 5.949ft | **2.860ft** |
| median | 1.800ft | 1.613ft |
| over 1ft / over 0.5ft | 45 / 55 | **44 / 54** |
| the frame's height across that cut, Gwen | 1.01 -> 6.62 in one frame | **6.38 -> 6.62** |
| the same, Colette | 1.91 -> 6.80 | **6.42 -> 6.80** |
| fastest frame of the lift itself | — | **0.14ft in 0.01s**, i.e. 5.4ft over 0.35s |
| within a rally: max / p90 / over 1ft (136 player-boundaries) | 2.964 / 1.113 / 17 | **identical** |
| the 108 contacts, at the contact: median / p90 / worst | 0.07 / 0.33 / 0.56ft | **identical** |
| serves (65) and groundstrokes (43) | 0.00/0.18/0.23 and 0.19/0.46/0.56 | **identical** |
| item 2b / the toe's worst frame | 0.25 / 0.239 / 0.230ft | **identical** |
| item 12, the frame crossing the body's line | 75/95/73/107 crossings | **identical** |

5.4ft in 0.35s is 15.4ft/s, which is a person lifting a racquet from their thigh, and it is slower than the foot
at the worst frame of the film (0.239ft in 0.01s). The lift also now happens where a person's does: the fade-out
runs *after* the walk has stopped, over the 0.75s the break already had.

**What the residual 4.29ft is, and why it is not this item.** At the same instant the frame is up on both sides of
the cut (6.38 -> 6.62). What is left is the **body turning**: yaw -1.571 -> -2.262 in one frame — 0.691 rad, 40
degrees in 16ms, 43 rad/s. `rig.yaw += dy * 0.22` is a FRACTION PER FRAME, so its ceiling is exactly 0.22*pi =
0.691 rad/frame, and across the film **137 frames turn the body 40 degrees or more in one 16ms frame** (19 of the 78
between-point boundaries; 118 of 105,368 within-rally frames, worst 1.352 rad = 77 degrees at T=134.40). That is
the same class of defect as the 0.5ft threshold calibrated for another grid — a per-frame constant is a per-second
constant only at one tick rate — and it is the next item, not this one: the yaw feeds `reachTo`'s lateral axes and
therefore every contact, so it cannot be moved without re-measuring all 108.

### a body turns at a rate, and the near foot is reached rather than switched (DONE 2026-12-01)

The carry fix left one number behind: between points the racquet head still moved 4.29ft in a frame, and the frame
was up at the shoulder on both sides of the cut. What was moving was **the body**. `rig.yaw += dy * 0.22` is 22% of
the way round per frame whatever a frame is, so when the target is 180 degrees away it takes 0.22*pi = 0.691rad in
ONE frame — 40 degrees in 16ms, 43rad/s. Measured on `records/item31-after`: **1171 frame-pairs turn the body more
than 5.5 degrees in one 16ms frame** (5.5 degrees is what 5rad/s allows) and **137 of them more than 23 degrees**,
118 within a rally and 19 at a boundary.

The fix is a ceiling in rad/s, `YAW_RATE` = 5.0 (= 180 degrees in 0.63s), applied to the same exponential: every
turn the old form could already make — anything under about 23 degrees a frame, i.e. all but those 137 — is
unchanged to the last digit, and only the violent ones are held. `?yawrate=100` restores the old form on the same
build. The price this could have paid is a body still turning when it strikes, so the reader now measures that too,
at the contact itself (`debug square`, ticked at `start + tossDur`) rather than at the nearest 0.01s row: **worst
0.9 degrees off square, median 0.1**, identical before and after.

**And the cap exposed the next switch, which had been there all along.** With the turn slowed, the worst toe frame in
the film went from 0.239 to **0.331ft** (33ft/s) at T=241.19. It is not a yaw artefact: it is `near`, the quarter-
cycle offset that starts the near leg at the top of its swing (item 4b), chosen by a THRESHOLD on `lateral` — which
is continuous. A run whose lateral component drifts across `NEAR_GATE` therefore stepped the gait phase by a quarter
cycle in one frame. Measured with `?probe=241.15&who=Colette`: `near` 1 -> 0 and **`phase` 1.37 -> 0.15rad** at
`grow` 0.84, both feet moving 0.7ft in the frame. The offset now ramps from 0 to full across `NEAR_FADE` = 0.30 of
`lateral`, so crossing the gate changes the gait by a little. `?nearfade=0` restores the threshold — and note that
the first attempt at that switch did nothing at all, because `parseFloat("0") || 0.30` is 0.30.

| `records/item31-after`, 0.8:529, 0.01s grid | before (`?yawrate=100`, `?nearfade=0`) | now |
|---|---|---|
| frame-pairs turning the body >5.5deg in one frame | **1171** | **2** (both the change-of-ends reset) |
| the racquet head between points: max / p90 / median | 4.290 / 2.860 / 1.613ft | **3.606 / 2.838 / 1.649ft** |
| ...over 1ft / over 0.5ft | 44 / 54 | 46 / 51 |
| the racquet head within a rally: max | 2.976ft | **2.665ft** |
| striker's off-square at the contact: worst / median | 0.9 / 0.1deg | **0.9 / 0.1deg** |
| the toe's worst one-frame rise, Colette / Gwen | **0.331 / 0.373ft** (33 / 37ft/s) | **0.235 / 0.230ft** (23.5 / 23.0) |
| frames over 10ft/s of toe | 108 / 124 | **94 / 97** |
| item 2b | 0.25ft = 25.3ft/s, 2 and 6 frames | identical |
| the 108 contacts, at the contact | 0.07 / 0.33 / 0.56ft | **identical** |
| item 4b: the near foot first | 17 of 28 | **17 of 28** |
| item 12: the frame crossing the body's line | 77 / 97 / 73 / 105 | **identical** |

Both changes are ceilings and ramps on things that were already continuous elsewhere: nothing outside the two
hundred or so frames they were written for moved, which is the only reason to trust them.

**What is left at those two frames, and it is a clean item.** The `swapped` reset (`rig.yaw === undefined || swapped`
-> `rig.yaw = yaw`) sets the facing outright, and it fires mid-segment during a hold — T=67.14, Colette 35 degrees;
T=134.40, Gwen 77 degrees — where the camera does NOT cut. Two frames in the whole film, and both need the
change-of-ends machinery looked at rather than a limiter loosened.

### a change of ends is a walk, and the facing is not a cut (DONE 2026-12-01)

With the rate cap in, two frames in the whole film still turned faster than it allows: **T=134.40, Gwen, 77 degrees in
one frame**, and T=67.14, Colette, 35. Both were `if (rig.yaw === undefined || swapped) rig.yaw = yaw` — the
change-of-ends reset, whose stated reason was that "the alternative is watching a player pirouette for a fifth of a
second at the start of the next point".

**The instant was wrong.** `SWAP[name]` is pushed with the same `t` that becomes `CONTACT[sh.rally + ":" + sh.n]`, so
the reset fired on the CONTACT of the new rally's first shot — 0.84s into a serve's segment, at the strike, not at the
arrival it was meant to cover. What it did at 134.40 was snap Gwen from facing the net to facing her run to the return
position, in the frame she was struck at.

**And the reset was never needed.** A change of ends is a thirteen-second walk, and a person who has arrived turns
round over a quarter of a second of it. The cap does that on its own. `?swapreset=1` restores the snap for a
before/after on the same film.

| `records/item31-after`, 0.8:529, 0.01s grid | `?swapreset=1` | now |
|---|---|---|
| frame-pairs turning the body >5.5deg in one frame | 2 (35 and 77 degrees) | **0** |
| biggest turn in one frame | 1.352rad = 77deg = **85rad/s** | **0.080rad = 5deg = 5rad/s** |
| the racquet head at T=134.40 (Gwen) | 3.40ft | **0.30ft** |
| the racquet head at T=67.14 (Colette) | 1.52ft | **0.36ft** |
| striker's off-square at the contact, worst / median | 0.0 / 0.0deg | 0.2 / 0.0deg |
| the 108 contacts, at the contact | 0.07 / 0.33 / 0.56ft | **identical** |
| the toe, item 2b, item 12 | — | **identical** |

**Two instruments had to be repaired to see any of this, and both were broken in the same way.**

1. **A number with no bound breaks every modulo around it.** The reset was also the only thing normalising `rig.yaw`,
   and JavaScript's `%` keeps the sign of its left operand — so once the angle was allowed to wind past -3pi, every
   `((a - b + 3pi) % 2pi) - pi` in the file read hundreds of degrees. Measured the frame the reset was removed: the
   striker's off-square at the contact went from 0.9 to **535 degrees** without a single body moving. The yaw is now
   kept in (-pi, pi] every frame, which is the one thing the reset was doing that had to be kept.
2. **`debug square` was ticking a film that does not exist.** It ticked 108 ISOLATED instants, one per contact; a body
   whose yaw is rate-limited can only move `YAW_RATE * dt` toward its target in one tick, so it measured whatever
   facing the previous tick had left — 62 degrees median where the continuous sweep of the same film reads 0. It now
   ticks the last full second of the approach before each contact, the way the film ticks, and the two instruments
   agree: **0.0-0.2 degrees worst, 0.0 median**, against the grid's -2. (A quarter of a second was not enough: 5rad/s
   is only 71 degrees, and eighteen of the 108 were still mid-turn.) Before the yaw was capped, `dy * 0.22` converged
   in a handful of isolated ticks by accident and hid all of this.

**And one instrument was added, because a switch that lands mid-segment has no shot boundary to appear on.** The
reader now reports the racquet head's move between ALL consecutive frames: max **3.61ft** (Gwen, T=363.59), median
**0.031ft**, 72 and 70 frames over 1ft. That 3.61ft is the next item, and it is not a turn — it is the held end-of-shot
pose meeting the next segment's opening pose at a rally boundary, with no cross-fade between them.

### a boundary is not a pose switch — four of them were (DONE 2026-12-01)

The item opened on one number: between the held end-of-shot pose and the next segment's opening pose the racquet
head moved **3.61ft in one 0.01s frame** (Gwen, T=363.59, shots 74 -> 75) while the root moved 0.03ft. It was not one
switch. Four quantities changed at a SEGMENT BOUNDARY instead of on a clock, and each had to be found by asking which
number could only change there.

| `records/item31-after`, 0.8:529, 0.01s grid | before | now |
|---|---|---|
| the boundary the item was opened on (T=363.59, shots 74 -> 75) | 3.61ft | **0.85ft** |
| T=412.98, a change of ends meeting a serve's toss | 3.99ft | **0.15ft** |
| T=66.30, the same on the other player | 3.91ft | **0.06ft** |
| T=133.56, the receiver's take-back meeting the next serve | 3.17ft | **0.93ft** |
| T=430.72, the last of the ready-pose flips | 2.79ft | **below 2.4** |
| biggest one-frame head move anywhere, Colette / Gwen | 3.99 / 3.91ft | **2.84 / 3.37ft** |
| frames over 1ft of head, Colette / Gwen | 72 / 70 | **67 / 60** |
| median, Colette / Gwen | 0.032 / 0.031ft | 0.032 / 0.030ft |
| the 108 contacts (median / p90 / worst) | 0.07 / 0.33 / 0.56ft | **identical** |
| item 2b, item 4b, the toss section, `debug square`, item 12's crossings | — | **identical** |

The four, in the order they were found:

1. **A lerp parameter is a fraction of a move, and a fraction cannot be -4.88.** `done = Math.min(1, tlc / 0.17)`
   clamps only the top, and `tlc` is negative through a serve's toss, because a serve's segment begins 0.84s before
   its contact. At the first frame of a toss it read **-4.88**, so `ball.lerp(fin, done)` extrapolated 5.9 times the
   ball-to-finish move out on the far side of the ball. `placeRacquet` aims the 1.74ft shaft at whatever point it is
   given, so the shaft swung through the ball to a point behind it in one frame. Bounded at both ends now.
2. **Before a serve is struck there is no stroke to relax from.** `relax` is 0 for every `tlc` below 0.17, which
   reads as "fully at the ball" — so for the whole 0.84s of a toss the frame was drawn in the contact pose at a ball
   that had not been thrown, and the frame before it was drawn in the ready pose. `relax` is now 1 on the first frame
   of the throw and 0 at the contact, on the toss's own clock: the frame leaves the ready pose as the ball leaves the
   hand and arrives on the ball with it. The rise is 5.5ft over 0.84s — **0.10ft a frame**, slower than the worst
   foot in the film. (The `k` that solves the arm was already symmetric in `tlc` for exactly this reason; the racquet
   was the half that had not been told.)
3. **The end a player is at is the end their body is at, not the end of the shot they will strike next.**
   `at = northIn(seg, name)` is the SEGMENT's own `sh.north`, so at a change of ends it flipped at the segment
   boundary — the first frame of the next serve's toss — while the record's own walk had already carried the body to
   the other end. For the last seconds of every change of ends the picture therefore read: body at [2,13.5] at the
   north end, facing the SOUTH end's net yaw, ready racquet 0.55ft out on the wrong side, and the shot's `v0`
   pointing back down the court. All of it turned over in one frame. `at = pos[0] < LEN / 2` — the net is the
   boundary, and the record never puts anybody on it. A walk that crosses it turns the ready pose over mid-stride,
   which is invisible because the walk's own carry has the arm.
4. **The ready pose is built on the body, not on where this ball went.** The 0.70ft in front of the hand was `_face`,
   which is the shot's `v0`. `v0` belongs to the segment, so the ready pose flipped with it. It is `fwdW` now — the
   chest's own forward — which is where a person holding a frame in front of them holds it, whatever is about to be
   played.
5. **And the carry was made twice.** This is the one the first four exposed and did not fix: the branch for a player
   with a ball to strike lerped toward `handPrep`/`headPrep` (the reference sheet's PREPARATION panel), and the
   branch for a player with NO ball — which is exactly the player at the end of a rally — built its own carry with
   its own numbers. The two agree only when `grow` and the pump are zero, i.e. only for a standing player, so they
   met on the first frame of every point's next segment, in one frame: **3.17ft at T=133.56, 2.81 at T=66.14, 2.79 at
   T=96.28, 2.84 at T=437.43**. Both branches now use one `prep`/`prepAim`, and `windup` — zero until the ball is
   half a second away — is the only thing that takes the frame back.

**Measured and rejected:** unifying the other way, onto the take-back's shaft. `prepDir` is nearly horizontal, so a
frame that starts 1.65ft to the side of the hand cannot cross the body's centre line: item 12's crossings fell from
**77 and 73 to 14 and 14** per 150ft of running. The run's carry aims the frame UP and FORWARD off a point 0.70ft in
front of the hand, and that is the one the frame swings with.

**What is left, and it is a different defect.** T=285.72 (**3.37**), 426.48 (3.02), 437.43 (2.84), 66.14 (2.81),
96.28 (2.79): every one of them a single-frame LATERAL flip of the head on a body that is not moving, at a MOVE
boundary rather than a segment boundary. `pumpGrow` is 0 at the first frame of every move and `phase` counts from the
move's own start, so the pump's amplitude and its phase both restart with the move — what the arm was swinging with
one frame earlier is replaced by the unstyled pose. And at T=437.43 the page's own `?t=437.43` still puts the racquet
head at y=6.76 while the sweep's row reads 4.09 above the same root: the arm solver's answer depends on the pose it
arrives in, which is either a real snap or the next instrument to distrust. **Two instruments disagreeing is the
finding; the cheaper one is not the one to believe.** That is the next item.

### a shaft is aimed by a gap, and a gap of inches is not a direction (OPEN 2026-12-01 — three cures, all measured worse)

**The instrument first, because the item could not be found without it.** The 3.37ft at T=285.72 lived in the branch
for a player with NO ball to strike, and that branch had no pose readout at all. The page now has `?noprep`: one row
per DRAWN frame per player, printed at the END of the body rather than where the pose was set, carrying the racquet
head in the body's own frame — the sweep's 9th field to the hundredth — the branch that drew it, `grow`, `pumpGrow`,
`walkK`, `windup`, the hand side, the move the body is in, the racquet's origin and the hand bone, and the two points
the branch aimed between. It is deduped on the clock, because `tick` is called many times for one instant and the
first version of this, printing inside the branch, wrote **9,257 lines all carrying T=435.02** — a log that costs a
minute and answers nothing. The first version also printed *before* the `walkK` cross-fade re-placed the frame, and
so read headY 6.76 where the sweep row read 4.09 above the same root: an instrument reading a pose the picture never
shows is worse than no instrument, because it is believed.

**What it found.** At T=285.71, Gwen, the aim point was **0.147ft** from the hand it was aiming from — 1.7 inches —
and the racquet head moved 3.37ft in the next 0.01s while the hand moved 0.07ft. `placeRacquet` builds the shaft
from `aim − hand`, so the direction of a 1.74ft lever was being read off a gap of inches; the head is always exactly
one racquet from the hand, and what had been unconstrained was which way. The reason the gap closed: the hand was
**1.48ft short of its own target**, because the receiver's swing is aimed at `meet` — the next contact, shifted away
from the body by the run that is still to come (`sh.run.to − pos`) — and the arm cannot reach a point that far out.
A gap of inches, then, is not a stroke: it is the remainder of an arm that did not arrive.

**Three cures, all measured on the whole film, all worse than the defect:**

| cure | biggest head move, Colette / Gwen | frames over 1ft |
|---|---|---|
| **the committed build** | **2.84 / 3.37ft** | **67 / 60** |
| interpolate the shaft's DIRECTION (an arc from the take-back) and hand it to `placeRacquet` | 4.21 / 3.93ft | 96 / 83 |
| ...with the arc ending on the ball instead of along the shot | 4.21 / 3.93ft | 96 / 84 |
| ...and `meet`'s shift faded to zero at the contact | 4.21 / 3.93ft | 96 / 84 |
| inherit the previous frame's direction when the gap is under 0.9ft | 4.16 / 4.21ft | 120 / 127 |

Each one is right about something and wrong about the film. A shaft held along the shot points the **wrong way**
wherever the arm has gone PAST the ball, which this film does; a shaft frozen below a floor and then read off the gap
again is a hard switch at the floor, i.e. a different flip; and the shift at `meet` does not even matter at the frames
in question, because `thruK` is already 1 and both builds aim at the same point. **All four are reverted.** The
committed build is byte for byte the behaviour it was, and the numbers are identical to the table two sections up —
the 108 contacts (0.07 / 0.33 / 0.56ft), item 2b (0.25ft, 2 and 6 frames over 25ft/s), item 12's crossings (77/95
and 73/107), the toss section and item 4b — so nothing here is a story about a page that changed.

**But the bigger half of the item was two booleans, and both were in the striker's branch.** Joining every frame-pair
of the film to the pose row of the frame it lands on (the `?noprep` row has the branch, so a jump can be attributed
without a second instrument) changed the question:

- **127 one-frame moves of the racquet head over 1ft**, and **120 of them stay inside ONE branch** — they are not
  handoffs, they are trajectories. The branch mix is `strike` 58, `recv` 22, `strike+walk` 18, `noprep+walk` 18.
- **Of the 58 inside the striker's branch, 56 have `moving` flipping between the two frames.** `moving` is a boolean
  and it gated two things: `carryAmt`, which decides whether the striker carries the frame while recovering, and the
  `relax` that takes the frame back to the ready pose. Both are 0.7ft of hand and 3.4ft of aimed racquet, switched
  between one frame and the next, at the beginning and at the end of every run.
- The medicine is the one this file has used six times: **a clock, not a flag.** `carryAmt` now rides `grow` — zero on
  the standing pose, eased in over `STRIDE_IN`, eased out over `STRIDE_OUT` — and the running answer for `relax` is
  taken up by `grow` as a WEIGHT instead of a gate.

A wrong turn is worth recording, because it is the same mistake one level down: the first version of the second fix
replaced the gate's `moving` with `grow > 0`, and that put a **3.44ft** jump at T=315.92 — `grow` went 0.03 to 0.00,
the `relax` it gated fell from 1.0 to 0.17 in one frame, and the aim went from the ready pose to the finish. A gate on
a clock is still a gate. As a weight the same change is continuous, and that jump went away.

| `records/item31-after`, 0.8:529, 0.01s grid | before this | now |
|---|---|---|
| frames over 1ft of racquet head, Colette / Gwen | 67 / 60 | **42 / 33** |
| frames over 0.5ft | 419 / 383 | **385 / 347** |
| biggest one-frame head move | 2.84 / 3.37ft | **2.84 / 3.37ft** (unchanged) |
| everything else the reader prints | — | **byte identical** |

The diff of the reader's whole output between the two logs is **8 lines, all of them in this section**: item 2b, item
4b, the toe, item 12's crossings (77/95 and 73/107), the toss section, the 108 contacts (0.07 / 0.33 / 0.56ft) and
`debug square` are untouched.

**What is left, and where the cure has to be.** The peak is still the receiver's swing: T=285.72 (3.37), 426.48
(3.02) — aim a half-foot from the hand, arm 1.5-2.2ft short of its own target — and the walk's handoff: 437.43 (2.84),
96.28 (2.79), 16.04 (2.79). Not in `placeRacquet`: it is the last place that can still see both points, and both of
its answers are wrong in different directions. The defect is upstream — an aim point the arm cannot reach, so the
drawn direction is the leftover of a miss. Either the receiver's `meet` must stay inside the reach the record already
promises (`RACQUET_REACH`, and `reachTo`'s ladder), or the frame must be aimed from where the hand actually got to
rather than from the target it was asked for. Item 16's remainder and item 5's 1.88ft median feet-to-contact are the
same question asked about the feet.

### the walk's handoff was two orientations half a turn apart, and half a turn has two arcs (DONE 2026-12-01)

The last of the 2.8ft moves was 437.43, and it was **not** the defect above — the aim was 2.0ft from the hand there,
nowhere near the frame's own length. It was a slerp. The walk's cross-fade handed the racquet over as a whole
orientation, `rac0.q.slerp(tq, walkK)`, and **two rotations near 180 degrees apart have two equal arcs; which one you
get is the sign of a dot product that walks through zero.** A new instrument — `?slerpdebug`, printing the two
endpoints' shafts and their dot — says how often, on `records/item31-after`:

| | |
|---|---|
| walk frames inside 0.5 of that dot | **4,436** |
| angle between the branch's shaft and the carry's | median **110deg**, p90 119, max 122 |
| times the dot crosses zero between one frame and the next | **53** |
| at T=437.42 | dot **-0.002**, shafts `[0.64,0.77,0.00]` and `[0.53,-0.85,0.00]` |
| at T=437.43 | dot **+0.007** — same two shafts, other arc — head **2.84ft**, from `[-1.92,4.17,1.63]` to `[0.86,4.40,1.66]`, on a hand that moved **0.13ft** |

**The cure is the one the file keeps finding: blend the inputs, not the outputs.** Two DIRECTIONS have exactly one
arc between them; two orientations half a turn apart have two. So `aimDir` slerps *unit vectors* (not a lerp — two
opposed shafts would shrink to nothing) and the frame is placed **once**, from the hand as the arm blend has just
left it. The shaft is `aimDir(branch shaft, down-by-the-thigh, walkK)` and the face is `aimDir(branch bed normal,
fwd, walkK)`; at walkK 1 that is the carry's own placement and at walkK 0 the branch's, both to the last bit.

That also removed something that had nothing to do with the flip: **the butt used to be lerped along a straight line
between two hands the picture never showed.** It sat, on this film, as far as **1.72ft from the hand** — 2,933 frames
over 0.5ft, 487 of them over 1ft. It is now 0.35ft (`PALM`) on **every one of 112,428 frames**, p99 0.851 → 0.358.

| `records/item31-after`, 0.8:529, 0.01s grid | before this | now |
|---|---|---|
| frames over 1ft of racquet head, Colette / Gwen | 42 / 33 | **27 / 23** |
| ... of those, in the walk's fade (`strike+walk` / `noprep+walk`) | 19 / 19 | **0 / 13** |
| worst move inside `strike+walk` | 2.66ft | **0.95ft** |
| frames over 0.5ft | 385 / 347 | **395 / 359** |
| biggest one-frame head move, Colette / Gwen | 2.84 / 3.37ft | **2.74 / 3.37ft** |
| butt-to-hand, worst of 112,428 frames | 1.72ft | **0.365ft** |
| everything else the reader prints | — | **byte identical** |

The diff of the reader's whole output is **10 lines, all in the head section**. The over-0.5ft count rose by 22 and
that is the price, paid knowingly: the butt now follows the hand along the arc the arm actually swings, where before
it took the chord. A shorter path that leaves the racquet 1.7ft from the hand is not the cheaper option.

**The next thing the walk was hiding was the ARM.** With the racquet's handoff cured, the peak of the film moved to
Gwen at 511.00 and it was not the racquet at all: **24 of the film's 584 one-frame hand moves over 1ft happen with
the shoulder moving under 0.2ft**, which is an arm being blended between two poses half a turn apart rather than an
arm swinging. Worst: the hand goes `[2.76,4.94,11.92]` -> `[0.36,4.24,11.09]` — **2.58ft in one frame** — while the
shoulder moves **0.03ft**. `?armdebug` prints the dot between each bone's pose at the two ends of the fade, on all
32,057 walk frames:

| bone | dot, the two ends of the fade | |
|---|---|---|
| `upperarm.L`, `forearm.L` | **1.000** on nine tenths of the frames | the left arm is the same pose at both ends |
| `upperarm.R` | min 0.284 (143deg), median 0.682 | far, and never degenerate |
| **`forearm.R`** | min **0.011**; inside 0.25 of the dot (over 150deg) on **285** frames | no blend exists between two poses this far apart |

A slerp there is not an interpolation: at walkK 0.5 the forearm is ninety degrees from both poses, and the drawn hand
pops. **So the right arm is now moved as a HAND and solved to it** — the target blends about the shoulder (`aimDir`,
which cannot collapse) from the hand the branch's own `solveArm` put there to the carry's hand — and both ends are
still exact, because at walkK 0 the target is that same solved hand under the same pole. The left arm keeps the
per-bone blend, and needs nothing else.

| `records/item31-after`, 0.8:529, 0.01s grid | at the start of the session | now |
|---|---|---|
| **the film's biggest one-frame head move** | **3.37ft** | **1.67ft** |
| worst in `recv` | 3.37ft | **1.38ft** |
| worst in `noprep+walk` | 2.84ft | **1.59ft** |
| worst in `strike+walk` | 2.66ft | **0.95ft** |
| frames over 1ft, whole film | 75 | **43** |
| frames over 0.5ft, whole film | 732 | **639** |
| butt-to-hand, worst of 112,428 frames | 1.72ft | **0.365ft** |
| head to ball at the 108 contacts | 0.07 / 0.33 / 0.56ft | **identical** |
| item 2b, item 4b, the toe, item 12's crossings, the toss, `debug square` | — | **byte identical** |

**What is left is the striker, and it is the oldest item in this file.** Ten frames over 1ft in the `strike` branch
and 356 over 0.5ft — untouched by any of today's three cures, and the same shape as everything else: the aim point
and the drawn hand disagreeing on the frames where the arm cannot reach its target. That is item 5's spread and item
16's remainder, and the head-to-ball median is already 0.07ft, so what is left there is fast rather than wrong.

**And where the striker's frames begin to be honest about themselves:** all 10 of the `strike` frames over 1ft sit at
`upK = 0, thruK = 0` — the prep pose, before the wind-up — and **every one of them is the frame the walk's fade
reaches zero**, `strike+walk` at walkK 0.003 and then `strike`. At T=308.84 (Colette) the drawn racquet axis turns
from `[0.47,0.16,-0.87]` to `[0.64,0.75,-0.13]` in one frame, and it is not the racquet: the **shoulder** moves
**0.34ft** and the hand **0.6ft** on a body whose feet, root and gait clock are unchanged. So it is one more handoff —
the carry leaving and the stroke's own prep arriving — and it is not today's: the frame reads identically in the log
from before any of today's three cures. Not diagnosed yet; the torso is where the shoulder's motion comes from, so
the next instrument is the yaw and the chest twist at that boundary, not the arm.

#### the torso stepped over the contact, and it was two weights with nothing between them (DONE 2026-12-01)

`?torsodebug` prints, per drawn frame and deduped on `name|T`, the branch, `walkK`, the yaw, `turn`, `windup`,
`follow`, `load`, the idle phase, the root, the chest, the shoulder — and, in the same row, the two endpoints of the
handover and the hand the branch asked the arm for. It is the instrument the last section asked for, and the answer
is one line of arithmetic:

| T, Colette, `records/item31-after` | 308.83 | 308.84 |
|---|---|---|
| segment drawn | 65 (`strike+walk`, walkK **0.003**) | 66 (`strike`) |
| `turn` | 0.00 | **0.74** |
| `windup` / `follow` / `load` | 0.00 / 0.00 / 0.00 | 0.00 / **1.00** / **1.00** |
| shoulder | `[1.97,4.16,14.12]` | `[2.25,4.18,13.94]` — **0.34ft** |
| hand | `[2.45,5.02,13.56]` | `[2.44,4.45,13.48]` — **0.60ft** down |

`const follow = isHitter ? Math.max(0, Math.min(1, 1 - tlc / 0.38)) : 0;` is clamped at the TOP ONLY, so it is
**1.00 for every negative `tlc`** as well — which is the whole 0.84s of a serve's toss, with the shoulders turned
the way they turn *after* the strike for the entire throw — and 1.00 again on the first frame of the segment that
strikes, which **is** the contact, while `windup` is still at full value on the frame before. Both ends full is not
a handover. Neither weight is wrong on its own; together there is nothing in the pair that is zero at the contact,
and `turn` — `sgn * (-1.05 * windup + 0.62 * follow) + aimDelta * 0.9 * follow` — inherits the step twice, then
reaches the spine and hips through `legs()`.

**The cure is one clock that spans the contact.** `rel` is how far through the swing's own rotation a frame is: for
a hitter it is `tlc` (0 at the contact, negative through a toss), for a receiver it is the last `RELEASE` seconds of
their segment (their contact is the next shot). The coil (`windup`, and `serveLoad` for a serve, which has no
receiver to coil it) is spent as `1 - rel`; the release arrives as `rel`. **A receiver has to arrive at the release
the striker's first frame will use**, so its value is built from `recv` — the shot they are waiting for — not from
the shot in front of them.

**And it has to arrive at the release and not at zero, which was measured rather than reasoned.** Taking `turn` to
0 on the contact frame and leaving it there cost **0.19ft of racquet-to-ball at the worst contact on the film
(0.56 -> 0.75ft)**, because the release is what puts the shoulder where the arm can still reach the ball. That is
the one number this file is not allowed to spend.

| `records/item31-after`, 0.8:529, 0.01s grid | before | after |
|---|---|---|
| head to ball at the 108 contacts, median / p90 / worst | 0.07 / 0.33 / 0.56ft | **0.05** / 0.33 / 0.56ft |
| ...the 65 serves alone | 0.00 / 0.18 / 0.23ft | 0.00 / **0.15** / **0.19ft** |
| ...the 43 groundstrokes alone | 0.19 / 0.46 / 0.56ft | **identical** |
| the toe, worst one-frame move / frames over 10ft/s (Colette) | 0.235ft / 86 | 0.235ft / **77** |
| the toe, same (Gwen) | 0.230ft / 103 | 0.230ft / **89** |
| frames over 0.5ft, whole film (Colette / Gwen) | 335 / 304 | **330 / 295** |
| frames over 1ft, whole film (Colette / Gwen) | 25 / 18 | 25 / **16** |
| `turn` across that boundary | **0.74** | **0.04** |
| the shoulder across it | 0.34ft | **0.02ft** |
| item 2b, item 4b, item 12's crossings' maxima, the toss, `debug square` | — | **byte identical** |

**The film's peak did not fall, and it is not this defect.** It reads 1.65ft at T=308.84 (was 1.67): the torso step
is gone, but the hand still moves 0.60ft on that frame, and `?ikdebug` says why. The solver is EXACT — `err` 0.000
on every solve in the window — and the point it was given moved:

| T | what the branch asked the right hand for | `back` | `carryAmt` |
|---|---|---|---|
| 308.83 | `[2.27, 4.45, 12.77]` | **1** (backhand) | 0.997 |
| 308.84 | `[2.44, 4.45, 13.48]` | **0** (forehand) | 1.000 |

`carryHand` puts the frame `CARRY_READY * grow * (back ? -0.55 : 0.85)` out on the hitting side, so `back` is
**0.77ft of lateral hand** between the two shots — and 0.73ft of it lands in one frame, which the 1.74ft lever turns
into the film's biggest head move. The flip is right in itself: a running player chasing a backhand carries the
frame across the body and one chasing a forehand does not, which is the founder's note of 2026-11-11. What is wrong
is that the side is a BOOLEAN on a pose that is already a WEIGHT. **Not cured** — it needs a clock that spans a
change of shot, and `walkK` is not it (0.003 -> 0.000 across this boundary) any more than `grow` is (1 -> 1). The
next instrument is `?ikdebug` on the other 40 frames over 1ft (25 + 16, less this one), the work of one sweep.

#### the carry had a side, and a side is a place you reach (DONE 2026-12-02)

`?ikdebug` on that frame said the solver was exact and the POINT it was handed moved, so the defect is upstream of
the arm and it is two of them, and they were found in this order:

1. **`carryHand`'s lateral side was the SHOT's own hand**: `CARRY_READY * grow * (back ? -0.55 : 0.85)`. A backhand
   groundstroke followed by a forehand serve turns that from -0.55 to +0.85 in one frame — **0.77ft of lateral
   hand**, 0.73 of it in a single frame. The flip is right (a forearm open on a forehand, crossing the body on a
   backhand — the founder, 2026-11-11); what is wrong is that a side is a PLACE the hand is taken to. `carrySide`
   now starts each segment on the side the player's **own last shot** left it on — `PREV`, a new map beside `NEXT`
   and `AFTER` — and crosses over `CARRY_TURN` = **0.28s**, the same quarter second a take-back takes. On every
   other boundary the two sides are the same number, because a receiver's side and the striker's side of the same
   shot are one shot.
2. **A two-handed backhand relaxed its two hands to two different places.** The leading hand relaxed to
   `onGrip.lerp(carryHand, rest)` — with the carry. The butt hand relaxed to `butt.lerp(wait, rest)`, which at
   `rest` 1 is the plain ready point — **without** it. So on every backhand the hands ended 0.6 to 0.9ft apart for
   the whole of a recovery, and the frame hangs from the RIGHT hand, so a backhand's carried frame sat in a
   different place from a forehand's. Measured at T=308.83 -> 308.84, the frame's own hand went
   `[2.44,5.02,13.56]` -> `[2.27,4.45,12.76]`: **0.58ft down and 0.80ft across in one frame**. `carryHand` is the
   LOWER hand's point now — the butt hand on a backhand, and the only hand on a forehand — and the UPPER hand
   relaxes **0.36ft in front of it along the ready shaft**, which is the separation `onGrip` and `butt` already
   have at the strike (`PALM + 1.38` against `PALM + 1.74`). Two hands on one grip, and both kinds of shot leave
   the hand the frame hangs from in the same place.

`debug ik4` and `debug ik5` sit in the walk block and print the hand it captured before the carry posed the arm, the point
it solved to, and the hand it got; that is what caught the second defect, because `hb0` read `[2.44,5.02,13.56]` —
the ready point — while the branch above had just asked for `[2.27,4.45,12.77]`.

| `records/item31-after`, 0.8:529, 0.01s grid | after the torso cure | now |
|---|---|---|
| **the film's biggest one-frame head move** | 1.65ft at T=308.84 | **1.59ft at T=139.81** |
| frames over 1ft (Colette / Gwen) | 25 / 16 = **41** | **19 / 15 = 34** |
| frames over 0.5ft (Colette / Gwen) | 330 / 295 = **625** | **322 / 288 = 610** |
| T=308.84, the frame this item was opened on | 1.65ft | **0.10ft** |
| T=511.71, the next worst of the same kind | 1.62ft | gone |
| the 108 contacts, item 2b, the toe, item 12's crossings, item 4b, the toss, `debug square` | — | **byte identical** |

**What is now the peak is not a step.** T=139.81 is a `noprep+walk` frame: `walkK` climbing 0.41 -> 0.61, the carry
going down by the thigh across `WALK_IN` = 0.30s, the frame crossing 2ft and dropping 1.6ft over six frames. It is
fast, and it is the walk's own fade doing what it was built to do; whether it reads as a hitch is a question for
the founder's eyes, not for this instrument. **34 frames over 1ft are left, from 75 at the start of the session.**

**And one thing to look at, not measure:** the two-handed backhand's recovery pose moved by up to 0.9ft on every
backhand in the film (the hands are together on the grip now). Nothing else in the reader moved, but that is a
change of POSE and it belongs on the twenty-point film.

#### the 34 frames over 1ft that are left are ramps, not steps (OPEN 2026-12-02)

Listed from `/tmp/cs9.log` (the sweep the carry cure was measured on), every frame over 1ft with its player and its
shot number:

```
1.59 139.81 Colette 28   1.48 36.62 Gwen 13*   1.46 87.41 Gwen 20   1.43 220.87 Gwen 45   1.41 139.82 Colette 28
1.33 72.27 Gwen 15       1.21 511.00 Gwen 102  1.19 87.42 Gwen 20   1.17 36.63 Gwen 13*   1.16 510.99 Gwen 102
1.14 436.67 Colette 89   1.14 80.38 Colette 18 1.13 218.41 Colette 44  1.12 218.42 C 44  1.12 218.43 C 44
1.11 426.44 Gwen 86      1.10 426.45 Gwen 86   1.10 426.43 Gwen 86  1.10 348.26 Colette 71  1.07 413.82 Gwen 82
1.06 488.49 Colette 97   1.06 202.03 Colette 38 1.05 315.19 C 68    1.04 315.20 C 68   1.04 304.97 C 64
1.03 315.21 C 68         1.03 21.56 C 6         1.03 21.57 C 6       1.02 426.42 Gwen 86 1.02 304.98 C 64
1.01 443.88 Gwen 92      1.01 315.18 C 68       1.01 304.96 C 64    1.01 282.46 Gwen 56*  (* = hitter)
```

**They are not the shape of the two defects just cured.** Those were one frame against a still frame — 1.65 at one
instant, 0.10 on either side. These come in **clusters of three or four consecutive frames** whose moves sum to
about 3ft (218.41/.42/.43; 426.42-.45; 315.18-.21; 304.96-.98; 21.56/.57; 139.81/.82; 87.41/.42; 510.99/511.00;
36.62/.63). A four-frame ramp of 0.9ft per frame is a move the eye reads as fast, not as a discontinuity, and the
question is whether it should be there at all — not whether it is smooth. Only 2 of the 34 are hitter frames.

So the next instrument is **per-frame, over a cluster**, not a boundary probe: one of `218.41-218.43` (the largest
ramp, 3.4ft over 0.03s) traced through `rootY`, `yaw`, `walkK`, `rest`, `carryAmt` and the drawn hand, the way
T=308.83 was traced — the difference being that a ramp needs to be split into "how much of this is the body moving"
and "how much is the arm being re-pointed", which is what `debug ik4`/`ik5` now print for the walk's own fade.

#### displacement is not a discontinuity, and the metric that says so (OPEN 2026-12-02)

The cluster above was traced first, and it is **not a defect**. At 218.30-218.70 Colette is the receiver in segment
44; `yaw` is constant at -1.571 and the root moves 0.005ft a frame, and the entire head move is in the head's
body-frame offset — a swing arc. Per frame it is 1.08, 1.09, 0.98, 0.83ft and then 0.41, i.e. **a bell, not a step**:
the speed rises and falls through the through-phase and settles to 0.03ft a frame. Its peak is **110ft/s = 75mph of
racquet head**, which is what a racquet head does. Counting frames over 1ft therefore counts SWINGS, and a threshold
on displacement cannot tell a swing from a step — that is the instrument defect, and it is the reason 34 looked like
"almost done" and 8 would have.

**The metric that can:** a step is a change of VELOCITY, and a fast smooth swing has none. Per consecutive frame
pair, `v` = displacement/0.01s; the kick is `|v(T) - v(T-0.01)|`. On the same film, median head speed is 3.2ft/s
(Colette) / 3.1 (Gwen) and p90 is 18, so the film is slow and still almost everywhere and the swings are the rare
fast thing.

| biggest velocity changes, `/tmp/cs9.log` | Colette | Gwen |
|---|---|---|
| the swing stops dead: one frame at ~110ft/s, then 5ft/s | **105.5** at T=348.26 (shot 71) | **102.6** at T=413.82 (shot 82) |
| ...next | 101.1 at 488.49 (97) | 101.8 at 87.40 (20) |
| ...next | 97.9 at 202.03 (38) | 94.8 at 338.34 (70) |
| **out and back in two frames** (0.3 -> 88 -> 0.3ft/s) | **87.7** at 192.11 (37) | **93.4** at 265.13 (52) |
| ...same class | 86.9 at 338.34 (70), 86.7 at 124.49 (26) | 94.4 at 403.90 (81), 91.1 at 124.48 (26) |
| max head speed anywhere | 159.3ft/s | 148.0ft/s |

Two classes, and **neither is in the 1ft list** (the out-and-back ones are 0.88ft each way, under the threshold by
0.12ft):

1. **The swing arrives at the strike at full speed and is gone the next frame.** T=348.26 is segment 71 (Gwen's
   serve, contact at 350.26), so this is a RECEIVER's pre-swing: `relRH` runs `[-0.90,6.41,1.85]` at 348.25 to
   `[0.00,6.87,1.86]` at 348.26 — 0.90ft and 0.46ft up, in one frame, with `rootY` stepping **-0.257 -> -0.067**
   (0.19ft UP) at the same instant — and then both continue smoothly from the new place. `yaw` is unchanged and
   `xz` is constant, so it is neither a turn nor a run.
2. **A one-frame excursion and back**, 0.88ft out and 0.88ft home.

**Ruled out by reading, not by measurement:** `splitDip(tlc)` is `SPLIT_DIP*sin(pi*u)` gated to `0 < u < 1`, so it
is 0 at `tlc <= 0` and continuous through it; `moving` is false across this window (the root's `xz` does not change);
`upK`/`thruK` need `tl >= seg.dur - swing` = 2.50 and `tl` is 0.84. Three candidates left, and the next instrument
prints all of them in ONE row: `moving`, `idleAmt`, `dip`, `poseSrc`, `rest`, and the drawn hand — a `?posedebug`
on the pose block, one line per player-frame, gated like the rest. That row is what T=348.25 -> .26 needs, and it
will also answer the out-and-back class, which is the same instant seen with a different phase.

#### two moves in the air at once, and `grow` could only hold one (DONE 2026-12-02)

The instrument already existed. `?noprep` prints, per drawn frame, the racquet head in the body's frame and the
numbers the branch worked from — `grow`, `pumpGrow`, `walkK`, `moving`, `windup`, `upK`, `thruK`, the palm and the
hand bone — and the answer was in two fields:

```
  T=348.20  relH[-2.08,+6.29,+1.84]  grow 1.000  pump 1.000  mov 1
  T=348.25  relH[-0.90,+6.41,+1.85]  grow 0.795  pump 0.317  mov 0
  T=348.26  relH[+0.01,+6.87,+1.86]  grow 0.005  pump 0.017  mov 0     <-- the frame
  T=348.27  relH[-0.03,+6.84,+1.86]  grow 0.060  pump 0.200  mov 0
```

**`grow` fell 0.795 -> 0.005 in one frame and climbed back 0.060, 0.110, 0.160.** It is a window on ONE move —
0.20s in, 1 in the middle, 0.20s out — and `whereAt` walks the plan's move list and writes `mStart`/`mLen` when a
move is in progress or has just finished. Those are the same two variables, so when a NEW move began 0.04s after
the old one ended, its fade-in **overwrote the old move's fade-out**, and the pose that is scaled by `grow` (the
carry, and the gait's own amplitude) went from 80% of the standing pose to none of it in a single frame: `relRH`
**[-0.90,6.41,1.85] -> [0.01,6.87,1.86]**, 0.90ft across and 0.46ft up. That is a **105ft/s kick** on a film whose
median head speed is 3.2ft/s — the biggest one-frame move of its kind, and it was there because two fades crossed
at zero instead of at each other.

**The cure is a window on the move before as well, and the larger of the two.** `whereAt` now keeps
`mPrevStart`/`mPrevLen`/`mPrevLocal` beside the current pair; `strideWin` and `pumpWin` each ask one move, and
`grow` and `pumpGrow` take the `Math.max`. The incoming fade rises while the outgoing one falls, so the pose never
passes through a value neither move asked for.

**The amplitude was half of it.** With the stride cured the frame still stepped **0.51ft** across, because `phase`
counts from the move's own start and `sin(phase)` is 0 on a new move's first frame — a reset of the SIGN, which no
amplitude cross-fade can reach. The pump is now two sinusoids mixed by their own windows,
`(sin(phase)*_pwC + sin(phasePrev)*_pwP) / max(1, _pwC+_pwP)`, so the pump that was at full swing a frame ago
arrives instead of vanishing. T=348.25 -> .26 is now -0.90, -0.64, -0.36: the same 0.27ft a frame as its
neighbours, i.e. the swing's own climb and nothing else.

| `records/item31-after`, full 0.8:529:0.01 | before | after |
|---|---|---|
| the biggest kick on the film (Colette) | 105.5ft/s at T=348.26 | **90.1 at T=80.37** (a swing starting) |
| ...(Gwen) | 102.6 at T=413.82 | **101.8 at T=87.4** |
| frames over 1ft (Colette / Gwen) | 19 / 15 = 34 | **16 / 14 = 30** |
| frames over 0.5ft | 322 / 288 = 610 | **319 / 286 = 605** |
| the toe over 10ft/s (Colette / Gwen) | 77 / 89 | **70 / 78** |
| T=348.26 | 0.90ft in one frame | 0.26ft |
| the 108 contacts are byte identical | — | **yes** |

The toe improving is the point of the stride: `grow` is the gait's amplitude too, so every run that began just
after another run began was entering the walk through a hole. Item 4b's crossing numbers moved by up to 0.1s in
phase and **not one near-foot verdict changed** (still L-first everywhere it was).

**And the out-and-back class is not this.** T=192.11 is a break in play: both players' `relRH` steps the same
0.72ft across and 0.47 down at the same frame and stays there — a settle beginning, not a fumble. It is the next
item, and it is a different one.

#### the settle at the net, and one thing it is not (DONE 2026-12-02 — resolved in the section below)

T=192.11 -> .12, both players, in a break: `relRH` steps **0.72ft across and 0.47ft down** and stays there. Root
does not move (`[39,-0.30,-6.70]` -> `[39,-0.31,-6.70]`), yaw does not turn (0.007 -> 0.003 and -3.138 -> -3.139),
`walkK` is 1.000 on both sides of it and `grow` is 1.000 -> 0.980. It is both players at the same frame and
**mirrored**, which is the signature of a shared clock rather than of one body.

**What was found and is real, and is not this.** `ready()` — where the racquet waits — offsets the hand 0.55ft to
one side of the chest, and the side is a BOOLEAN: `p.x += north ? 0.55 : -0.55`, with
`at = pos[0] < LEN / 2` above it. The record's change-of-ends settle walks **both players to the net** and stands
them at `x = 39.000`, which is `LEN / 2` to the millimetre, so the boolean is being tested at exactly the value it
is asking about, and their `pos` drifts either side of it in opposite directions:

```
  Colette  T=192.11  wait [39.51, 4.97, -6.75]   chest x 38.96  ->  +0.55
  Colette  T=192.12  wait [38.41, 4.96, -6.75]   chest x 38.96  ->  -0.55
  Gwen     T=192.11  wait [38.49, 5.06, -4.85]                    ->  -0.55
  Gwen     T=192.12  wait [39.59, 5.09, -4.85]                    ->  +0.55
```

1.10ft of ready point, on a knife edge. A sliding side (`0.55 * clamp((pos[0]-LEN/2)/3)`) was written and **reverted
unmeasured**, because it did not fix this frame and nothing else was measured through it; it is the right shape if
this boolean is ever the cause of a visible jump.

**What is ruled out — and this is the useful half.** With the ready side held still, the frame still steps: the palm
went `[38.67,2.09,-6.25]` -> `[38.20,2.10,-6.96]`. `debug ik4` (extended for this frame with the plan position and
the ready side) reads, across the boundary:

```
  T=192.11  walkK 1.000  r0 1.031  r1 1.771  hb0 [38.96,4.97,-6.75]  pos [39,-6.7]  readySide 0.000  target [38.67,2.39,-6.44]
  T=192.12  walkK 1.000  r0 1.032  r1 1.744  hb0 [38.96,4.96,-6.75]  pos [39,-6.7]  readySide 0.000  target [38.20,2.40,-7.15]
```

Every input of the walk block is steady — `walkK` at 1.000, both distances within 0.03ft, the captured hand within
0.01ft, the plan position unchanged, the ready side 0.000 on both frames — and the TARGET still swings **28°** about
the shoulder: the direction went from `(0.153,-0.967,0.198)` to `(-0.115,-0.970,-0.206)`. So the number that jumps is
`_rDir`, and `_rDir` is `aimDir(_r0, _r1, walkK)` — with `walkK = 1` it should be `_r1` and nothing else.

**The next instrument is two more fields on `debug ik4`:** `_r0`, `_r1` and their dot product. Three numbers say
whether the two ends of the arc are the same vectors across the boundary or not, and if they are — if `_rDir` is
computed from two steady vectors and still jumps — then the row is being written by a DIFFERENT call than the one
that drew the frame, which is the instrument defect this file has already paid for once (the `debug noprep pose` row
of 2026-12-01 that read a picture that never appeared).

*Built, and it answered: both ends move, and the number that owns the jump is `at` read by the gait's facing. See
"the settle was the end it was PASSING" below.*

#### the settle was the end it was PASSING, not the end it was at (DONE 2026-12-02)

The instrument above was built and it says something the section above did not: **both** ends of the arc move, and
they move because a different number is read.

```
                        before the frame              after it
  Colette  r0           1.406  r0dir [0.786,0.617,0.033]   0.869  [0.007,0.999,0.054]
  Colette  r1           1.771  r1dir [0.152,-0.968,0.202]  1.744  [-0.117,-0.972,-0.204]
  Colette  dot          -0.4707                          -0.9824
  Gwen     r0           1.067  r0dir [0.965,0.255,-0.054]  1.844  [0.993,0.119,-0.024]
  Gwen     r1           1.807  r1dir [-0.117,-0.972,-0.204] 1.807 [0.117,-0.972,0.204]
  Gwen     dot          -0.3502                          +0.0045
```

`_r0` is the hand the branch drew and `_r1` the carry's, both as offsets from the shoulder. With `walkK = 1` the
target is `_r1` and nothing else, so the 28° swing of the target is `_r1` — and `_r1`'s direction **mirrored in x and
z**, for both players, in opposite directions: Colette `(+x,+z)` -> `(-x,-z)`, Gwen exactly the reverse, and the
lengths untouched (1.771 -> 1.744, 1.807 -> 1.807). A mirror is a sign, not a distance, and a sign in a carry pose
narrowly has one owner.

**The owner is `at`, and it was being tested on the frame it changes.** Two more fields on `debug ik4` — `pos[0]` to
six places, and `at` — and the knife edge is visible as a knife edge:

```
  T=192.11  Colette  pos 38.9999538  at 1     Gwen  pos 39.0000542  at 0
  T=192.12  Colette  pos 39.0000211  at 0     Gwen  pos 38.9999780  at 1
```

**three hundredths of a millimetre**, on a body whose `root` reads `[39,-0.30,-6.70]` either side and whose
`walkK` is 1.000 either side. The record puts the join of the two legs of a change of ends at exactly `x = 39.000`,
which is `LEN / 2`, and the two players cross it in the same frame in opposite directions — so `at` flips for both at
once, which is the "shared clock" the previous section measured and could not name. A fifth field, `mStart`, says the
same frame is also a **leg boundary**: 182.568 -> 192.116 for Colette, 183.861 -> 192.116 for Gwen, and the new
leg's direction is `[0.89,-0.46]` -> `[0.88,0.48]` — x unchanged, z reversed, because the cross-over is two straight
legs meeting at the net and not a curve.

`at` is read in two places, and **both of them are inside the walk block**:

1. `ready(rig, at)` — the ready pose's 0.55ft side. That is the `_r0` half. It is INVISIBLE at `walkK = 1`, which is
   exactly why the earlier experiment ("with the ready side held still the palm still moved 0.86ft") came back with
   the palm still moving: holding that half still removes the half nobody can see.
2. `stroll(rig, new THREE.Vector3(at ? 1 : -1, 0, 0), phase)` — the gait's facing, and therefore which side of the
   walk the arms hang on, and therefore where the racquet is carried. That is the `_r1` half, and it is the whole of
   the 0.86ft.

**The cure is one line of meaning: a long walk faces the way it is walking.** `whereAt` now returns `mDist`, the
length of the move in force, and

```js
const gd = dir || lastDir;
const gaitSign = (gd && mDist > 20) ? Math.sign(gd[0]) : (at ? 1 : -1);
stroll(rig, new THREE.Vector3(gaitSign, 0, 0), phase);
```

The record already says which way each leg goes, and both legs of a cross-over travel the same way along x (`dir`
x-component 0.89 and 0.88 for Colette, -0.90 and -0.90 for Gwen), so the sign has nothing left to flip. Twenty feet
is the whole of the test: in this film **7 legs are longer than 20ft and all 7 are the second half of a change of
ends; the other 64 settle legs — a step back to the return position, 0.8ft to 6.7ft — keep `at` and are byte for
byte what they were.** Those 7 legs were being walked facing the net, i.e. backwards, for 42ft per player per change
of ends; they now face their own travel.

| `records/item31-after`, full 0.8:529:0.01 | before | after |
|---|---|---|
| T=192.12 Colette, one frame | **0.860ft** | **0.061ft** |
| T=192.12 Gwen, one frame | **0.843ft** | **0.029ft** |
| ...as a kick (head speed, frame to frame) | ~86ft/s | **6.1ft/s** |
| frames over 0.5ft (Colette / Gwen) | 319 / 286 = **605** | **312 / 279 = 591** |
| frames over 1ft | 16 / 14 = **30** | **16 / 14 = 30** |
| the biggest kick on the film | 90.1 at T=80.37 / 101.8 at T=87.40 | **unchanged** |
| median / p90 / max head speed | 3.2 / 18 / 159.3 · 3.1 / 18 / 148.0 | **unchanged** |
| the 108 shots | — | **all 108 present, no contact frame touched** |

The last row is structural, not measured-and-hoped: `stroll` and the arm blend only run where `walkK > 0.001`, the
walk block only opens on `seg.settle`, and no contact in this film falls inside a settle — so no frame that carries
the ball can have moved. The 14 fewer frames over 0.5ft are the mirrored carry in the second half of a cross-over.

**What to LOOK at, because this is a POSE and the numbers above are a count.** On the twenty-point film, a change of
ends: a player now swings the arms along the direction they are walking for the second 42ft, where before the swing
was mirrored against it. It is either the fix or it is a new mistake, and it takes four seconds of watching.

#### and the receiver's is the same swallow, arriving by a different route (DONE 2026-12-01)

`?recvdebug` prints, per receiver frame, the ball's aimed point, the hand it was solved to, the plan position, the
DRAWN root, the run's destination, the shoulder, the miss, and the three distances. It answers the question the last
section left open, and the answer is not the one written there. Across the film's 23 remaining `recv` jumps over 1ft:

| what the row says, on all 23 | |
|---|---|
| `miss` (hand short of its own target) | **0.58 to 2.29ft** — the arm is straight, at exactly its **1.85ft** |
| `tlc` | **+0.95 to +1.79** — these frames are not the contact, they are well after it |
| drawn root vs plan position | up to **3.0ft** apart: the lean is already doing its work |
| aim-to-hand gap at the flip | **0.147ft** at T=285.71, **0.519ft** at 285.72 |

So the aim is near the hand here too — but not because the arm cannot reach the BALL. It cannot reach the point
2.09ft short of the ball either, so the hand sits on the straight line between the take-back and the ball, and the
aim is a POINT LERP from the take-back's head to the ball:

`head.lerp(meet, thruK)` walks the aim along a straight line, and **the hand is on that line**. At thruK 0.72 the aim
is 0.147ft from the hand; at 0.79 it is 0.519ft away and has crossed, so the direction of a 1.74ft lever is read off a
half-foot remainder and the head turns 3.37ft in one frame (T=285.72, Gwen: axis `[-0.84,0.16,0.51]` ->
`[0.53,-0.67,0.53]`, ~100 degrees, on a hand that moved 0.06ft).

**A point that lerps between two places on opposite sides of the hand must pass through it.** So the aim is now a
DIRECTION that rotates about the hand that is DRAWN — the same `aimDir` this session wrote for the walk — from the
direction the frame already pointed (both ends of the pre-swing pose, so it is the ready/take-back direction and not
a mixture of a pre-swing aim and a struck hand) to the direction from the drawn hand to the ball. It has to run
AFTER the arm is solved, because `placeRacquet` reads `aim - drawnHand` and on exactly these frames that hand is 1.5ft
from its target. Neither end of a rotation is inside the other, so it cannot pass through the hand by construction.
The radius only keeps the aim point readable; the drawn head is 2.09ft out along the shaft whatever it is, so the
head's path is governed by the direction and nothing else.

| `records/item31-after`, 0.8:529, 0.01s grid | before | now |
|---|---|---|
| biggest one-frame head move in the receiver's branch (**the peak of the film**) | **3.37ft** (285.72) | **1.37ft** (430.72) |
| frames over 1ft in `recv` | 23 | **17** |
| frames over 0.5ft in `recv` | 292 | **211** |
| frames over 1ft, whole film, Colette / Gwen | 27 / 23 | **25 / 19** |
| frames over 0.5ft, whole film | 395 / 359 | **351 / 322** |
| **head to ball at the 108 contacts** | 0.07 / 0.33 / 0.56ft | **identical** |
| item 2b, item 4b, the toe, item 12, the toss, `debug square` | — | **byte identical** |

The diff of the reader's whole output is 10 lines and all of them are the two players' head section. The peak of the
film is now the knee at 2.73ft, in `noprep+walk` — which is not the racquet at all but the ARM, below.

**One thing this did not touch and should not be blamed for:** the hand target is `meet` less 2.09ft along the ball's
OUTGOING direction, while the 3.92ft of reach in `reachTo` assumes the frame continues along the shoulder-to-ball
line. For a ball crossing sideways those are ninety degrees apart, so the target can sit 4.0ft from the shoulder with
a 1.85ft arm behind it. That is a reach question with its own item (the feet, item 5), and the direction cure makes
it harmless: the frame now points at the ball from where the hand actually got to, which is the best a straight arm
can do.

## Item 17 — there is no ground past the run-off (DONE 2026-11-19)

Found while checking that Item 15's tail had not broken anything, which is the only reason it was found at all. Of
the 110 shots in the film, 32 ended a run more than 6ft behind a baseline and one ended 24.6ft behind it; four
contacts were outside the sidelines (y = -2.4, 27.1, -1.6). Traced rally by rally: the interception was chasing a
serve 25ft behind the baseline, and the rally then played itself further off the court, shot by shot.

**The cause is an unbounded question.** `interception` asks, at every 0.02s slice of the ball's life, "is the ball
within a racquet's length of the player by then" — over four full seconds, and it never asked whether there was any
ground left to stand on. A ball that bounced and flew away was still *reachable* in the arithmetic: the ball was
30ft away and the clock allowed 2.2s of running, so the answer was yes. The second-bounce break does not save it,
because between two bounces the ball is airborne the whole way out.

**The bound is the ground:** `PLAY_AREA = 12.0` ft beyond each line, and a `break` at the top of the slice loop when
the ball has left it. Twelve and not six because the founder's picture already shows `VISIBLE_PAD` = 22ft of ground
beyond the lines — a run-off of 12ft is on ground the viewer can see, and a ball leaving it is a ball going off the
edge of the world rather than a ball somebody chose not to chase.

**Measured on one fixed population, not on two films** (`games/tennis/instruments/reach_bound.py`, promoted out of
`/tmp` with the item so the numbers can be re-run): 614 real balls (59 points, every interception recorded and
re-asked at each candidate bound), because a film-level count cannot
answer this question — any change reshuffles the rng stream, and the same candidate bound gave 225, 225, 176, 110 and
139 shots at 6, 8, 10, 12 and 16ft. Those are five different twenty-point samples, not five run-offs.

| run-off | met >6ft outside | >10ft | worst meet | reach rate |
|---|---|---|---|---|
| none (what shipped) | 50.0% | 40.4% | 31.9ft | 98.0% |
| 6ft | 0.0% | 0.0% | 6.0ft | 98.0% |
| **12ft (what ships now)** | **16.1%** | **5.8%** | **12.0ft** | **98.0%** |
| 22ft | 39.2% | 28.9% | 22.0ft | 98.0% |

**The reach rate does not move — and the reason is not the one I first wrote down.** I assumed the bound was a filter
that took balls away from players. It is not: the reach rate is 98% at every bound *including none*, because every
ball the bound clips was already reachable at an earlier slice inside the ground. What the old code did was refuse
that answer and prefer a later slice nearer the waist, which is how a contact ended up thirty feet out. The run-off
does not filter contacts; it corrects which moment is chosen.

That also says the number should not be trusted to choose itself: `worst meet` equals the bound exactly at 6, 8, 10,
12, 16 and 22ft — the waist preference is still pushing contact out to the edge of whatever ground is allowed, and at
12ft one contact in twenty sits right on it. That is Item 18, and it is why the band rewrite is the next thing and not
a nicety.

**Also fixed on the way:** a ball that lands outside the bound never sets the closest-miss record, so the `best is
None` path unpacked `None`. It is now a sentence — "past the back of the court" — instead of a crash waiting for the
first opponent who hits a 200ft ball at a test.

**And a caption that was lying.** Checking the invariants turned up the film's `dist` field: it was `meet["gap"]`, the
distance to the ball, and the HUD prints "Gwen runs 30.7ft at 19.2ft/s" for a player whose legs covered 16.0ft. The
gap and the ground covered differ by the racquet's reach, so `dist` is now the ground the feet covered and `gap` is
kept as its own number. Same class as "wide by 0ft": a true record with a caption that overstates it.

**The film, regenerated.** 110 shots over 20 rallies at 300/600, lengths 5 5 2 8 4 10 3 2 3 15 4 10 6 2 16 6 4 3 1 1,
two aces in twenty. Runs ending more than 6ft off court: **36 of 85 → 3 of 92** (worst 29.2ft → 6.8ft). Shots whose
contact was more than 10ft outside a line: **38 of 101 → 4 of 110** (worst 35.1ft → 11.9ft). Every invariant
re-checked on the record:
contact within `RACQUET_REACH` of the feet (worst 7.01ft of 7.0), no run whose from→to over its own clock exceeds the
player's speed (0 of 110, where the old check that used `dist` was measuring the gap), contact height median 3.0ft
with none below 1ft.

**Done-test:** no meeting point more than `PLAY_AREA` beyond a line over a real population of balls, *and* the bound
moves the reach rate by less than three points against no bound at all — 98.0% both, over 614 balls. `TestTheGroundEnds`, three tests.

**What this does not fix, and it is the next item.** Four contacts of 110 are still more than 10ft behind the
baseline, and the reason is not the run-off — it is the meeting-point rule. The worst is a ball that bounced 14ft in
front of Gwen, who then ran 10ft *backwards* to meet it at 2.95ft: the zone rule prefers the slice nearest
`CONTACT_HEIGHT`, and only the descending 3ft crossing on the far side of the bounce gave her time to get there.
A real player hits that ball as it passes them, at 5ft, with no travel at all. The rule wants to be a *band* (waist to
shoulder, take the first moment inside it, which is the moment nearest the body) rather than a point to minimise
distance to. That is a change to the meeting point, it moves the contact-height distribution the last two items
measured, and it is being written down rather than rushed at the end of a turn.

## Item 18 — the meeting point is on the far side of the bounce (DONE 2026-11-19)

Named by Item 17 and finished the same night, in the next turn rather than at the end of that one, because it moves
the distribution Items 15 and 16 had just measured.

**The defect.** Item 16 chose the reachable slice whose height was nearest the waist. A ball crosses the waist twice
— once in front of the player and once behind them — and both are equally near 3.0ft, so height alone cannot break
the tie; the scan runs the whole ball, so the later crossing won. On the film that was Gwen running ten feet
**backwards** to meet a ball that had bounced fourteen feet **in front** of her.

**The rule now: a band, not a point.** Anywhere between `CONTACT_HEIGHT` = 3.0ft (waist) and `CONTACT_HIGH` = 7.0ft
(a shoulder and a bit; above that a groundstroke is a smash and this game has no smash yet) is a ball to hit, and
among those the player takes the one they have to **move least** for. `CONTACT_HEIGHT` stops being a target and
becomes the floor. The fallback for a ball that never comes up is still the highest point it offered, because a skid
is scraped and scraping it where it was first touchable is the Item 16 bug.

**The tie-breaker was measured, not chosen.** Taking the **earliest** in-band slice instead sends the player
sprinting forward at a ball that was coming to them: the twenty-point film came out at **220 shots** against 110, and
a 200-point population gave contacts per point of 10.3 against 13.7. So the band breaks the tie by travel, which
keeps the film's character and still refuses the far-side crossing.

**Measured with the ground bound loosened to nothing** — because that is the honest way to ask whether the picture
still looks like tennis without Item 17's backstop. 596 contacts from 300 points:

| | backward travel >3ft | worst | contact >10ft behind the baseline | worst |
|---|---|---|---|---|
| nearest-the-waist (Item 16) | 51.5% | 28.5ft | 39.4% | 30.1ft |
| **band, least travel** | **17.4%** | **12.2ft** | **1.7%** | **13.8ft** |

**And this is the sentence the item is worth:** with the bound back at 12ft, the band's numbers are *the same to the
point* — 17.4% and 1.7% — so the contact no longer depends on where the run-off is drawn. Item 17 is now a backstop
rather than the thing doing the choosing, which is what its own measurement said it could not be (worst-meet sat
exactly on the bound at every candidate value).

**Said plainly, because the numbers are not flattering:** with the run-off in place the band's marginal effect on
backward travel is nil (17.3% → 17.4%). It earns its place by making the choice independent of the bound, not by
improving today's film. The one thing that did move with the bound in place is the far contact: 2.7% → 1.7%.

**The film, regenerated.** 158 shots over 20 rallies at 300/600, lengths 5 5 9 3 14 2 3 13 14 11 17 15 5 1 13 2 1 11
6 8, two aces in twenty, longest rally 17 of a 60 cap. Contacts more than 10ft off the court: **4 → 0** (worst
9.8ft). Runs ending more than 6ft off court: **3 → 0** of 142 (worst 5.1ft). Contact height min 2.88ft, median
3.15ft, max 7.68ft, none below a foot. Every invariant re-checked: worst contact-to-feet 7.01ft of a 7.0 reach, no
run faster than the player, the two-move stance intact. Rendered headless and looked at.

**The film is longer and most of that is a smaller thing than it looks.** Mean rally 5.5 → 7.9 shots, which is a
twenty-point sample; on 200 points the engine's contacts per point went 12.3 → 13.7, so the real effect is about a
tenth longer rallies, and the rest is a different point population. It is the same coin as Item 15's: a ball that
used to be struck from behind the baseline is now struck from a place a player would choose, and the shot off it is
better.

**Done-test:** with no run-off at all, fewer than 5% of contacts more than 10ft behind the baseline (1.7% measured,
against 39.4% for the old rule), and the contact-height median between 2.9 and 4.5ft (3.15 measured).
`TestTheBallIsMetInTheBand`, three tests, 410 in the suite.

## Item 19b — a second serve, and a false sentence removed from every record (DONE 2026-11-20)

**The defect was in the wording before it was in the game.** There was one serve per point: a first serve that missed
ended the point, and the record called it a **double fault**. A double fault is two misses. So every session since
2026-11-12 has been carrying a sentence about a thing that did not happen — and the film was spending most of its
points on a ball that was never meant to be played. Measured on the clock's own session (`seasons/2026-11-19`,
Gwen vs Colette): **13 of 20 rallies were one shot long, mean rally 1.65, 5 of 18 balls in play for Colette.**

**Built:** a first fault costs a serve, not a point. The server serves again from where they are — the same corner,
which is the same intention, 26% slower (`SECOND_SERVE_PACE` 0.74) and aimed four feet nearer the middle of the box
(`SECOND_SERVE_INSET` 9.0). Only a second miss is a double fault, and the record now says `fault: first serve` or
`fault: second serve` on the shot itself. Same seed, same two beginners: **mean rally 2.95, first serve in 40%,
second serve in 50%, 6 double faults in 12 points**, and a rally is one shot long only when it really was two misses
(a test holds that invariant).

**Slowing the second serve down makes it worse, and that is measured rather than argued** — the table is in
`lab/tennis_script.py` next to the numbers: 0.86/+2ft gave 53% in, 0.74/+4ft gives 55%, 0.62/+9ft gives 30%. Most
missed serves are balls hit on the frame (half the pace, eight degrees out), and no amount of care in the aiming
removes a shanked ball; what the last setting broke was the *aimed* serve, which needs more loft than the search
finds.

**Still open, and it is the rest of the gap:** a second serve here lands in 50% against about 85% in the real game,
because the engine has no kick serve — no way for a server to trade spin for height. That is item 19's remainder and
it is what would make a beginner's service game look like tennis rather than like a coin toss.

## Item 19 — the serve is thrown up before it is struck (DONE 2026-11-19, less the trophy position)

The founder's own words on the serve: "the serve is still an arc, not a tennis serve — no toss and no overhead". The
overhead half turned out to be *already drawn and measurable*: the engine strikes every serve from 8.8ft in the air,
and `?debug` at the contact frame reads **0.17ft from the racquet head to the ball** — the arm goes up and the frame
is on it. What was missing was the throw. A still of a serve was a player standing with the racquet down while the
ball was already halfway to the net, because the record had no ball before the contact at all.

**The toss is picture, not physics.** `strike` still decides where the serve leaves from and how fast; the record
carries the ball's life *before* that in its own `toss` array, sampled at the record's 0.02s and drawn from the same
`G` as everything else. One number sets it: `TOSS_PEAK` = 0.6ft, how far above the contact the ball peaks — a serve
is struck at the top of the toss or a hand's width past it. Everything else follows: the launch speed is whatever
reaches that peak from a hand at 3.2ft, the flight is 0.84s (42 samples), the horizontal drift is the release point to
the contact at constant speed, and **the last sample is the contact itself to the millimetre** so the picture cannot
disagree with the strike about where the ball was.

**The test that makes it safe:** switch `TOSS_PEAK` to 0 and build the same film again. Every serve's `contact`, `v0`,
`land` and `path` are identical, and every groundstroke in the film is untouched. A toss that moved the ball would be
a second physics, and this engine has paid for that once.

**...AND IT WAS BUILT BUT NEVER SEEN — FIXED 2026-11-26.** Every word above was true of the record and none of it
reached the screen, because `shotAt` returned the FIRST segment whose `[start, start+dur+hold)` contained the time
and those windows overlap by construction: a point's break runs past the instant the next serve's toss begins, so the
break won every time. Measured on `seasons/2026-11-19` (66 shots, 26 serves), counting the first frame at which a
serve's own segment is the one being drawn:

| | serves whose toss is never drawn |
|---|---|
| the first segment whose window contains the time | **16 of 26** |
| the latest segment that has started | **0 of 26** |

So on 16 serves the ball appeared at the contact, from nothing, and the body was still finishing the previous point's
watch at the frame it struck — which is the 26deg facing error item 6 had been chasing, seen from the other end. Two
changes: `shotAt` takes the latest segment that has started (a film is a timeline; a hold is the room a segment was
given, not a claim on the next one's frames), and the break that precedes a serve is extended by the next shot's own
stance lead, read off the record (`const room = Math.max(0.75, lead + 0.05)`) instead of the hard-coded 0.75, so the
walk back still finishes before the toss begins. `debug segs` now ends with each segment's window end and there is a
`debug film` line, because the question is about two overlapping windows and a log should carry the windows.

**And `debug film` was itself wrong on the first run** — printed from `T0`, which is the frame timer and is reassigned
on every frame, so it reported the last frame's `performance.now()` as the start of the film (`[142, 184]` on a
184-second film). It is `SEG[0].start` now, and a test holds it.
`TestAServeIsDrawnFromItsToss` holds it.

**What changed in the picture.** A serve's segment now begins at the release rather than at the strike (its start
moves back by the toss and its duration grows by it, so nothing after it moves), and everything that belongs to the
stroke — the arm arriving, the plant, the finish, the heel — is timed off a new `tlc`, the time since the *contact*.
The arm's arrival is symmetric in that clock, so on a serve it now arrives at the ball over the last third of a
second of the throw instead of being there for the whole of it. The legs load through the toss (`serveLoad`) and the
drive off them is 0.22ft on a serve against a groundstroke's 0.12ft — a crouch and a push, both functions of `tlc`.

**Measured on the film**, with a fresh browser profile at every frame (see below): at the release the arm is 1.25ft
from the ball and the ball is at 3.2ft; at 0.25s before contact the ball is at its peak, 9.4ft, over the server's
head, with the knees bent; at the contact the frame is 0.17-0.18ft from the ball with the body up on the toes. 158
shots, every invariant unchanged: worst contact-to-feet 7.01ft of a 7.0 reach, no run faster than the player, no
contact more than 10ft off the court, contact-height median 3.15ft with none below a foot.

**And the trap that cost me twenty minutes, recorded so it does not cost it again:** `python3 -m http.server` sends no
cache headers, and a *reused* Chrome profile served the pre-change page for the frame at `at=0` while the frames at
`at=0.3` were fresh. The picture said the arm was on the ball during the toss — the code said it could not be. The
frame was stale. Every render after that used a new `--user-data-dir`, and the `?debug` numbers and the screenshot
then agreed.

**What this still does not do, and it is the rest of item 3:** the trophy position is not drawn — the racquet stays in
the ready pose until the last third of a second, where a real server has it back behind the shoulder through the
whole throw; the *tossing* arm is not drawn, so the ball rises from a hand that is not visibly holding it; there is no
jump, so both feet are on the ground at a contact that is 8.8ft up; and there is still only one serve, so a fault
costs the point rather than the serve.

#### the tossing arm, measured instead of described (DONE 2026-12-03 — the cure is the section below)

`?tossdebug` prints, on every frame of every throw (`tlc < 0.02`, deduped on the clock): the drawn ball, the drawn
left hand, the drawn right hand, the two distances, and the three weights that could be moving them. Run over the
whole film it re-ticks every toss — **108 of them, 7,136 rows** — and the answer is not "1.25ft at the release", which
is a screenshot at one instant. Medians, over the 108 serves:

| `tlc` | ball height | left hand height | **left hand to ball** |
|---|---|---|---|
| -0.8 (the release) | 4.40ft | 3.17ft | **1.86ft** |
| -0.6 | 7.05 | 3.22 | **4.00** |
| -0.4 | 8.86 | 3.14 | **5.81** |
| -0.2 (the peak, 9.36ft) | 9.36 | 3.49 | **5.95** |
| 0 (the contact) | 8.92 | 3.96 | **5.10** |

The ball rises five feet; **the hand stays at hip height for the whole throw**. At the release frame the gap is
0.75ft at the best serve in the film, **1.51ft at the median, 3.57ft at the 90th percentile and 4.02ft at the worst**,
and it is at its minimum at the release — so this is not a hand that throws and then stops, it is a hand that is
never at the ball. Per-frame movement of the hand through a toss: median **0.12ft**, at most 0.22 — the walk's sway.

Two things this is NOT, both worth writing down before the cure:

- it is not the record. The ball's throw is the engine's (`TOSS_PEAK` 0.6ft above a contact at 8.8ft, its own `G`,
  0.84s, and the last sample is the contact to the millimetre); nothing here disputes it.
- it is not a solver question yet. The hand at hip height is 1.5ft *from the shoulder* through the throw, so it is
  reachable in both places — the arm is simply not being asked for the ball. Whoever writes the cure has to decide
  what the release is a release *of*: the ball leaves a hand at 3.2-4.4ft here, where a real toss leaves a hand at
  seven feet and rises two. That is a decision about the toss, not about the arm, and it is why this is written down
  and not rushed at the end of a turn.

#### the toss leaves a hand at the top of its reach, and the arm goes with it (2026-12-03)

Two changes, and the first is one number: `TOSS_RELEASE` **3.2 -> 6.0ft**. 3.2 is a hip. A serve's ball leaves a
hand at the top of the reach, and the reach is measured, not assumed: the drawn left shoulder sits at **4.42ft** at
the release (108 serves, p10 4.09, p90 4.60) and `solveArm`'s own arm is 1.777ft, so a release the hand can hold is
about 6.0ft. `TOSS_OUT`/`TOSS_SIDE` went 0.7/0.8 -> 0.34/0.76, which is where the measured shoulder already is
relative to the contact, so the hand does not have to reach across to hold its own ball. The toss is now **34 samples
instead of 42** (0.68s, not 0.84) because the ball rises 3.4ft to the same peak instead of 6.2.

The second is the arm. During a serve's throw the left arm is solved to a **point that moves**: the record's own
release point (`toss[0]` — the sample the ball starts from, and the only place it can be said to leave a hand) while
the ball is in it, then the point travels to wherever the ready pose already has the hand, arriving 0.45s after the
strike. At that frame the target IS that hand, so the block hands over without moving the thing it hands over —
measured, the hand moves **0.04ft a frame** (p90 0.07, max 0.07) through the throw, so there is no pop in it.

| medians over the 108 serves | before | after |
|---|---|---|
| left hand height through the throw | 3.17ft | **6.00ft** |
| hand to ball, at the release | 1.51ft | **0.84ft** |
| hand to ball, at the ball's peak (9.36ft) | 5.95ft | **3.44ft** |
| best serve in the film, at the release | 0.75ft | **0.05ft** |

*(The 6.00ft column is superseded a few paragraphs down: the arm's own length, not a round number, is what decides the
release height. The 0.84ft row is the 6.0 number; at 5.75 it is 0.00ft beyond the ball's own rise.)*

**And the honest half: 0.84ft is not zero, and the reason is geometry, not the pose.** Over the throw the release
point is a median **2.62ft** from the left shoulder — p90 **4.25ft** — against a 1.777ft arm. So on more than half the
serves the hand is at the end of a straight arm, 0.84ft short, and the arm cannot be asked for more. The per-serve
vector from the shoulder to the release point has a median of only (-0.08, +1.71, -0.07) in x/height/z — which says a
fixed offset from the contact is RIGHT in the middle of the distribution and wrong in its tails — but its x component
runs from **-2.89ft to +2.62ft** across serves, and nothing about the contact says which serve is which. That spread
is the next question, not a tuning knob: it is the same shape of defect as the net-line boolean, a quantity that is
right on average and undecided per case.

**What did not move.** The record was rebuilt at its own clock (`20261126`, 40 rallies) and diffed against the
committed film: **every contact, path, `v0`, land and rally is identical — the only field that changed anywhere in
the 108 shots is `toss`.** That is the invariant item 19 was built on ("set `TOSS_PEAK` to 0 and the film does not
move a serve"), still holding under a change to the release. On the film's movement: frames over 1ft 30 -> 32 and
over 0.5ft 591 -> 593, with the timeline shifted 0.16s by the shorter toss, so the clusters land a frame or two
differently around the thresholds; the largest head speed is unchanged at 145-150ft/s and every over-1ft frame is at
`tlc` +0.9 or later, i.e. in a break, not at a throw.

#### the release, read off the arm instead of off a round number (2026-12-03)

`TOSS_RELEASE` **6.0 -> 5.75ft**, and what decides it is the arm's own length, not a taste. The section above ended
with the honest half: the drawn hand sits 0.23ft short of the ball at every release, and the shortfall was called
geometry. Spelled out, the geometry is an arithmetic answer. The release is placed from the **contact** — it has to be,
a toss goes where the racquet will be — so the vector from the drawn left shoulder to it was **1.17ft horizontal and
1.62ft up** at 6.0: **2.00ft in all against an arm of 1.777**. A hand cannot hold a ball 2ft from its shoulder, and
0.23ft is almost exactly the shortfall that predicts.

So the height is not a free parameter either. With 1.17ft already spent sideways, the vertical part has
**sqrt(1.777² − 1.17²) = 1.34ft** to spend, and the measured shoulder sits at 4.42ft, which puts the release at
**5.76ft**. `TOSS_RELEASE = 5.75` is that number rounded to the hundredth the rest of the file uses — the same rule as
before (a release is the top of the reach) evaluated on the measurement instead of on a round number.

**One more instrument field, because the old metric could not tell two things apart.** `?tossdebug` grew the ball in the
**body's own frame** (`[lateral, up, forward]`, the sweep's 9th-field convention) and root-to-ball horizontally, so a
release that is far to one side of the *body* can be told from one that is far from the *shoulder*. Measured over the
film's 65 serves with a drawn toss, at the first drawn frame:

| | at 6.0 | at 5.75 |
|---|---|---|
| shoulder → release | median **2.00ft** | median **1.78ft** |
| against an arm of | 1.777ft | 1.777ft |
| hand short of the ball, beyond the ball's own rise | median **0.03ft** | **0.00ft** |
| ... p90 | **0.62ft** | **0.46ft** |
| ... worst | **0.74ft** | **0.58ft** |
| serves with the hand ON the release point | 37 of 65 | **40 of 65** |
| hand → ball, raw, at the first drawn frame | median 0.23ft | median 0.24ft |

**The last row is why the metric is "beyond the ball's own rise", and it is the trap in the obvious number.** By the
first drawn frame the ball has already left the hand: at 5.75 it is at 5.99ft, and that **0.24ft of rise is the ball
doing its job, not the arm failing at its**. The floor of the raw hand-to-ball distance is the rise, so a raw number
that stays at 0.24 has not improved even when the hand has gone from 0.23ft short to exact. Subtract the rise and the
movement is real: median 0.03 -> 0.00, p90 0.62 -> 0.46.

**What is left is 25 serves, and it is the same defect smaller and better named.** On 25 of 65 the release is still
**2.49–2.58ft** from the shoulder (p90 2.49), which no 1.777ft arm reaches, and the hand ends **0.46–0.58ft** short.
Those are the serves where the contact is far to one side of the body. The height is now derived; the remaining error
is the release's **placement relative to the body**, which is the next question and not a knob: the same shape as the
net-line boolean — a quantity that is right on average and undecided per case.

**Rebuilt and diffed a third time.** The film was rebuilt at its own clock (`20261126`, 40 rallies) and every field of
every shot diffed against the committed copy: **the only field that differs anywhere in the 108 shots is `toss`**
(`2145` lines in, `2145` out). All 65 tosses are 34 samples, all leave at 5.75ft, and the last sample still lands on
the contact to the millimetre. On the film's movement: the head-speed distribution is unchanged (145-150ft/s maximum,
frames over 1ft still in breaks at `tlc` +0.9 or later).

#### the trophy is a place, not a fraction of the way to the ball (DONE 2026-12-03)

The defect, stated as the clock it was: the serving arm had exactly one, `k = clamp(1 - |tlc|/0.34)`. So for the first
**0.34s of a 0.68s throw the hand did not move at all** — it stood in the ready pose — and then it went *straight at the
ball*. The frame followed it, which means the racquet rose up the front of the body and arrived at the contact, with no
take-back and no trophy anywhere in the swing. A serve was a reach, not a throw.

The cure is two waypoints and a place rather than a fraction. `serveU` is the throw's own clock, **0 at the release and
1 at the contact** (`1 + tlc/tossDur`, clamped — the first version of this line had the sign the other way and put the
serving hand on the contact point a whole throw early, which the sweep caught as 132 frames over 1ft and a 273ft/s
maximum; the clock is now asserted in the suite). The hand goes **ready -> trophy -> onGrip** through it, and the trophy
is measured off the body it is drawn on: **0.42ft above the hitting shoulder, 0.22ft behind it, 0.10ft to its own
side** — the hand at the ear, the elbow up. It is reached at 0.58 of the throw, so the take-back has two thirds of it
and the whip has the last third of a second. Both legs are eased with the same smoothstep the rest of the file uses, so
the hand has zero speed at the ready pose and again at the trophy: nothing about the take-back can land on one frame.
The frame follows the hand through the same two points, aiming 1.45ft up and 0.30ft back at the trophy.

Measured on the film's 65 serves from the full sweep (`0.8:529:0.01`), the racquet head in the body's frame:

| | before | after |
|---|---|---|
| head at the trophy, forward of the body | **+0.81ft** (in front) | **−1.19ft** (behind) |
| ...the spread across the 65 serves | 0.66 to 1.26ft | **−1.21 to −1.14ft** |
| head at the trophy, above the root | 7.11ft | 6.86ft |
| head moved from the ready pose by 20% of the throw | 0.85ft | **1.10ft** |

The second row is the one that matters most: the trophy is now a **place every serve goes to** — a 0.07ft spread
across 65 serves — instead of a point 42% of the way from a different ready pose to a different ball on every serve.
The height falls 0.25ft, honestly: the head is behind the shoulder rather than reaching up in front of it.

**And the film's movement is untouched, which is the check that says the cure did not buy the trophy with a snap.** On
the same two sweeps: frames over 1ft **18/14 before and 18/14 after**; over 0.5ft 317/276 -> **316/276**; median head
speed 3.2ft/s both; maximum 145.4/150.3ft/s both, at the same frames. The five largest one-frame moves in the film are
byte-identical. Nothing about the record moved either — this is a page change, and the serve's contact, `v0` and land
are the record's.

#### Colette's body carried its own racquet, welded to the hand (DONE 2026-12-03)

The still at the trophy frame had **two hoops** in it and I first read the second one as a racquet parked at the world
origin: a row printed the two racquet objects at `[0.29, 4.83, 14.29]` and `[0, 0, 0]`. **That reading was an instrument
error and the reason is worth keeping.** The row was printed at the end of the STRIKER's branch, so the other player's
racquet had not been placed yet this frame — and a racquet that has not been placed sits where it was built. The same
class of mistake as the `?noprep` row of 2026-12-01 that read a pose which never appears: measure the frame that is
DRAWN, not the one midway through being drawn. The scene at the end of the same frame holds exactly two racquet
objects, at `(0.3, 4.8, 14.3)` and `(79, 4.7, 14.6)` — one at each player's hand.

The real second hoop is in the **body**. `colette.glb` carries five materials — `skin, hair, kit, grip, racquet` — and
the last two are the prop the page stopped using on 2026-11-11, still welded to the hand bone. `gwen.glb` and
`dmitri.glb` have three (`skin, hair, kit`) and are clean. So one player carried **two frames**: the page's 1.74ft
racquet, aimed every frame, and the model's, which can only point where the bone points. Both are at the hand in a
ready pose and they separate at the trophy — measured by hiding the page's racquet at T=1.42: the model's hoop stayed
at Colette's hip and Gwen's body had none.

**The cure is one traverse at load**: any material named `racquet` or `grip` in a body's own file is hidden. The check
is the still at the trophy frame, which now has one hoop, in her right hand, above the shoulder; and the ready pose at
T=3.20, unchanged — one frame in front of the chest, its shadow on the court (that shadow is the hoop that has been
visible on the ground in stills since 2026-11-26, and it is a shadow, not an object).

**The lesson is the one this file keeps relearning:** a number taken between two drawings is not a fact about the
picture. The parked racquet did not exist; the second racquet did.

#### V1's own gate, measured for the first time: is the ball on the strings? (2026-12-04)

The gate this whole build is judged by is one sentence — **no frame where ball and racquet disagree** — and until today
it had only ever been read a shot at a time, on `?debug`, at whatever frame the sweep grid happened to land near a
contact. That is the wrong instrument: the record's ball is sampled every 0.02s and a serve leaves at 147ft/s, so a row
**six thousandths of a second** after the contact reads the ball 2.26ft down the road. The page has a `debug contact`
row ticked at exactly the contact clock, and over the film it prints **108 rows**. Read there:

| racquet head to ball, at the contact clock | |
|---|---|
| median | **0.048ft** (0.6in) |
| p90 | **0.352ft** (4.2in) |
| worst | **0.559ft** (6.7in) |
| contacts over 0.25ft (3in) | **19 of 108** |

So the gate holds in the loose sense — nothing is a foot off — and it does **not** hold in the sense a freeze-frame
asks for: on 19 contacts of 108 the ball is 3 to 7 inches from the middle of a 27in frame, which is a ball on the
frame's edge or just past it, not on the strings.

**The misses are a shape, not a scatter.** The ten worst sit at a horizontal **3.20ft or 3.54-3.63ft** from the root,
in exact clusters, with contact heights 1.5-3.3ft. The geometry says where that comes from: the head lands on the ball
if and only if the hand lands on `onGrip`, which is `PALM + 1.74 = 2.09ft` back from the ball along the
shoulder-to-ball line, and the hand can only land inside `solveArm`'s 1.777ft. Every one of these is a contact whose
shoulder-to-ball distance leaves the hand short of its own target — the same reach arithmetic as the toss, in the
other direction. The next instrument is the one that says so per contact: the drawn hand to `onGrip`, and the drawn
head to the ball, at the contact clock, for all 108.

#### the gate is one subtraction, and every miss is a groundstroke (2026-12-04)

The previous section ended by naming the next instrument: the drawn hand to `onGrip`, and the drawn head to the ball,
at the contact clock, for all 108. The `debug contact` row now carries both hands, both shoulders, and each arm's
length, and the answer is not a scatter of small errors. It is an identity:

| `rq` (drawn racquet head to drawn ball) versus `handR -> ball` | |
|---|---|
| \|(`handR -> ball` - 2.09) - `rq`\|, median | **0.0000ft** |
| ...p90 | 0.0040ft |
| ...worst | 0.0080ft |
| contacts within 0.01ft of the identity | **108 of 108** |

`placeRacquet` puts the frame in the RIGHT hand on both shots and puts the head 2.09ft (PALM 0.35 + 1.74) along the
hand-to-aim line, so **the ball is on the strings if and only if the drawn right hand is 2.09ft from it** - to the
millimetre, on every stroke in the film. V1's gate is therefore exactly one subtraction, and there is no third place
for the ball to be.

**And the misses are not spread over the film. They are all in one kind of stroke.**

| | n | median | p90 | worst | over 0.25ft |
|---|---|---|---|---|---|
| serves | 65 | **0.000ft** | 0.178 | 0.201 | **0 of 65** |
| rally shots | 43 | **0.214ft** | 0.506 | 0.559 | **19 of 43** |
| rally shots the record calls "fore" | 24 | 0.284ft | 0.537 | 0.559 | 16 |
| rally shots the record calls "back" | 19 | 0.006ft | 0.424 | 0.489 | 3 |

The serve - the stroke this file has spent four sessions on - **holds the gate**: its worst contact in the whole film
is 2.4in from the middle of the strings, and nothing is over 3in. Every one of the 19 failures is a groundstroke, and
16 of the 19 are groundstrokes labelled *forehand*. The trophy, the 5.75ft release and the one-racquet fix were all
correct and none of them was the gate; the gate was in the shot the film strikes 43 times and nobody had looked at.

**Which arm is short, and by how much.** The hand can only land inside `solveArm`'s 1.777ft of its own shoulder, so a
contact whose shoulder distance exceeds `1.777 + 2.09 = 3.867ft` leaves the hand short of `onGrip` by exactly the
excess, and the head stops that far short of the ball:

| | good contacts (`rq` <= 0.10, n=59) | bad (`rq` > 0.25, n=19) |
|---|---|---|
| shoulder -> ball | 3.796ft | **4.285ft** (max 4.498) |
| hand -> ball | 2.090ft | 2.518ft |
| shoulder -> hand | 1.710ft | **1.781-1.845ft** of a 1.777ft reach |
| required reach (`shoulder -> ball` - 2.09) | 1.70ft | **1.96-2.41ft** |

On every bad contact the arm is already straight - drawn at 1.78 to 1.845ft against a 1.777ft reach - and the ball is
4.0 to 4.5ft away. **No arm on these bodies can span that**, and the residual is exactly `shoulder -> ball - 3.867`.
The head is SHORT of the ball, on the body's side of it: the last session's note that the head was "past the ball on
the long side" had the direction of the error backwards, and the sign matters, because a head that is short is cured
by bringing the ball in and a head that is long is cured by pushing it out.

**Why the step did not close it.** `reachTo` closes the 3-D gap from the root's standing shoulder (0.82 of stature, on
the body's centre line) to 3.92ft, and it closes its own sum to zero on all 108 contacts. But the drawn shoulder is
not that point: measured against it, the drawn right shoulder sits **0.312ft farther** from the ball on the bad
contacts and **0.191ft closer** on the good ones. The step model is not wrong about the ball; it is wrong about where
the shoulder will be when the stroke is drawn. And the error is a property of the STROKE, not of the player: flipping
which branch drew the shot moved the drawn right shoulder **0.34ft farther** from the same ball (shot 12: 4.433 ->
4.776ft) with the feet in the same place. `LEAN_MAX` 3.80 also saturates on 5 of the 19, so the two deficits are
additive there.

**A wrong turn, recorded because it was measured and because it was mine.** The same row showed that on this film
every groundstroke the record labels "fore" has its contact on the player's **left** (world z, 0.1 to 3.6ft across the
body) and every one labelled "back" sits on their **right** (1.1 to 3.6ft). The serve is hard-coded "fore", its
contact is 0.8ft off the server's own right hand, and the serve is the stroke whose head is exactly on the ball - so
the label, not the serve, is the thing that disagrees with the body. It is `side_of(y, north)` in `lab/tennis.py`: it
compares the contact against the **court's midline** (`y > WIDTH/2`) with the end's sign, which answers "which half of
the court is the ball in", not "which side of this player's body" - and the ball at `y > 12.5` at the north end is the
player's RIGHT, not their left. So the record's `hand` is the wrong function of the wrong origin.

Then a probe (`?handfix`) drew the hand the geometry named, and it was **worse**: 62 contacts moved, the "fore" group
going from median 0.284ft to **0.546ft** (worst 0.900) and the "back" group not moving at all (0.006 -> 0.005). The
probe is removed, and the finding stands as a fact about the record and a warning about the cure: **swapping the arm
does not shorten the gap**, because the two-handed branch solves the right hand to `butt` on the LEFT shoulder's line,
which is a longer ask from the right shoulder than the one-handed branch was. Fixing `side_of` is still right - the
film is drawing right-handers hitting forehands across the body with the wrong arm - but it must be fixed in the
engine, with the player's own feet as the datum, and it changes the season's placement tie-break, so it is a rebuild
and not a one-line patch.

**What this means for V1's gate.** As stated - no frame where ball and racquet disagree - it now holds on all 65
serves and on 24 of 43 groundstrokes; the remaining 19 are groundstrokes whose contact is farther from the hitting
shoulder than the arm and the frame can span. The cure is not in the pose: it is that the CONTACT must come in, or the
body must arrive 0.3-0.5ft nearer than the step model currently believes. Both are the engine's business, and the
next instrument is the same row read against the drawn shoulder rather than the standing one - a step that measures
where the shoulder actually is, on the frame it is drawn.

#### what a stroke model for the two-handed backhand has to satisfy (OPEN 2026-12-04)

The 19 misses above are not a tuning problem and this is the arithmetic that says so. `placeRacquet` hangs the frame
from the RIGHT hand on every stroke; the hand it hangs from must be 2.09ft from the ball, and the other hand sits
0.36ft further back along the same shaft (1.73). That is correct for a forehand, where the right hand is on the ball's
side. On a backhand the ball is on the player's left, the right shoulder is on the far side of it, and no shaft
direction can change that: the right shoulder is **4.3-4.5ft** from the ball and the arm spans **1.777ft**, so the
head stops 0.4-0.6ft short - which is **16 of the film's 19 misses**. Three numbers, all measured, define a model that
can close them:

* **the frame hangs from the hand on the ball's side** - `handL` on a backhand, `handR` on a forehand;
* **that hand is 2.09ft from the ball** (PALM 0.35 + 1.74), which asks its own shoulder for at most **3.867ft**;
* **the lower hand is 1.73ft from the ball** and asks its shoulder for at most **3.507ft** - and a square chest does
  not give that, because at the same contact the lower shoulder is 4.3ft away. The torso has to turn at the strike,
  and **"square to the net" is 0.0 degrees on all 108 contacts today** (`debug square`), so the pose the solver reaches
  from is one it cannot reach from.

Two probes are recorded because both were run and both are part of the answer. Drawing the hand the geometry names
(the labels flipped, the strokes swapped) moved the drawn right shoulder **0.34ft farther** from the same ball and
made the gate worse (0.284 -> 0.546ft). And the record's `hand` is `side_of(y, north)`, which tests the ball against
the **court's midline** rather than the player's feet: on this film every rally "fore" contact is on the player's left
and every "back" on their right, so the film is drawing right-handers hitting forehands across the body. Fixing the
label and the anchor together is a stroke model, not a patch, and it must be measured on a rebuilt film.

#### the gate closes from the shoulder's side: 19 of 108 -> 0 of 108 (2026-12-04)

The section above left one sentence standing: *the cure is that the CONTACT must come in, or the body must arrive
0.3-0.5ft nearer than the step model currently believes*. This took the second half of it, and it closes the gate
without touching the pose at all.

**What the instrument already said.** The `debug contact` row prints, for the frame it ticks, the drawn right
shoulder's distance to the ball (`shR`), the drawn right hand's (`hdR`), and the drawn arm (`shR -> hdR`). The
identity is exact: the head is on the ball iff `hdR` is 2.09ft from it, iff `shR <= 1.777 + 2.09 = 3.867`. On the
nineteen misses `shR` was 4.0-4.5 with the arm already at 1.78-1.845 of a 1.777ft reach. **The body was not
standing where a stroke can be made from.** Nothing about the pose was wrong; the player was 0.4ft too far away.

**Why the step stopped short.** `reachTo` closes the gap to a *standing* shoulder — `root.y + 0.82 * height`, on the
body's centre line — at 3.92ft. Measured against the shoulder the stroke is actually drawn from, that target is
0.45ft optimistic on the contacts that miss: `shR` median 3.98 over the film, 4.285 on the nineteen. The step is
not wrong about the ball; it is wrong about which shoulder it is measuring, exactly as the last session said about
`reachTo`'s 3.92.

**The cure, and the sweep that chose it.** `REACH_PAD` (`?reach=`), a straight subtraction from the standoff:

| standoff pad | head-to-ball median | p90 | worst | over 0.25ft |
|---|---|---|---|---|
| 0 (before) | 0.050ft | 0.352 | 0.559 | **19 of 108** |
| 0.30 | 0.000ft | 0.147 | 0.559 | 5 |
| 0.45 | 0.000ft | 0.107 | 0.559 | 5 |
| **0.45 + LEAN_MAX 4.60** | **0.000ft** | **0.010** | **0.089** | **0 of 108** |

The five survivors at `?reach=0.45` are the ones the stride's own cap refused: all five need 4.2-4.3ft of step and
`LEAN_MAX` was 3.80, and all five have the arm at full stretch (1.781-1.845). At 4.60 they close. 0.30 is not
enough and 0.60 buys 0.15ft of a deeper body for nothing, so 0.45 is the number: it is the measured excess, not a
fit.

**The cost, paid where it is charged.** A longer stride is body speed, and item 2b is the line that says so: 4.60ft
over the old 0.75s window is 6.1ft/s on top of a run, and the film read **9 and 8 frames at 25.8-25.9ft/s** — over
the 25ft/s line for the first time since the cap was introduced. So `R_WINDOW` goes 0.75 -> 0.95s: the same step
over a longer approach is 4.8ft/s, the film is back to **0 frames over 25ft/s** (max 24.5 and 24.7), and the gate is
still 0 of 108. A wider window is also the truer one; a player starts toward the ball earlier than three quarters of
a second out.

**What it reads on the whole film** (`lab/tennis_sweep.py`, `?debug&sweep=0:530:0.02`):

| | before | after |
|---|---|---|
| contacts over 0.25ft | 19 of 108 | **0** |
| worst contact | 0.559ft (6.7in) | **0.089ft (1.07in)** |
| groundstrokes, worst | 0.559 | **0.089** |
| serves, worst | 0.201 | **0.000** |
| frames over 25ft/s | 0 | **0** |
| feet to the contact, median | 1.88ft | 1.57ft |
| one-frame head move, median | 0.069 / 0.067 | 0.066 / 0.064 |
| one-frame head moves over 1ft | 99 / 104 | 94 / 107 |

The feet-to-contact number is the one to watch and it moved the right way *for the right reason*: the body is 0.3ft
nearer on the comfortable balls and 0.47ft nearer at the p90, i.e. the step grew where the gap was, not uniformly.
It is still a step, not a shuffle — the median move of the racquet head between frames is unchanged.

**What this does not fix, and must not be read as fixing.** The sixteen "fore" contacts that used to miss are still
labelled forehand while sitting on the player's LEFT, so the film is still drawing a right-hander's forehand across
the body. That is `side_of(y, north)`'s datum in `lab/tennis.py`, it is the next item, and it is a rebuild: the
label decides which arm leads, which decides where the frame hangs, which is why the `?handfix` probe made the gate
worse before the step was fixed. The gate is now met with the strokes the record calls for; whether the record calls
for the right stroke is the open question.

V1's own sentence — *no frame where ball and racquet disagree* — now reads **0 of 108 contacts over a quarter of an
inch**, and its worst frame in the film is a ball 1.07in from the middle of a 27in frame.

#### the label's sign, anchored on the rig's own shoulders rather than a remembered convention (2026-12-04)

Two sessions have now asserted opposite things about which way is a player's right, and both asserted it from a
convention rather than from a body. The body is in the log. The contact row prints both drawn shoulders in world
coordinates, so the question "which side of the player is +y" has a measured answer that does not need a right-hand
rule:

**on all 108 contacts, both players, both ends, the drawn RIGHT shoulder sits at a larger court-y than the left**
(89 fore + 19 back, no exceptions). So in this rig — after flipping for the end — larger y is the player's right.

With that anchor, the record's groundstroke labels are **inverted**, and not merely noisy:

| | n | contacts on the player's right | on their left | median offset |
|---|---|---|---|---|
| rally, labelled `fore` | 24 | 0 | **24** | 1.36ft left |
| rally, labelled `back` | 19 | **19** | 0 | 1.88ft right |

Measured with the feet as the datum (`contact y` minus the drawn root's y, flipped for the end), which is the datum
`side_of(y, north)` should have used and does not: it tests the ball against the court's MIDLINE. The labels separate
perfectly, so the oracle is not noise — it is one sign, globally wrong. For a right-hander the left side is the
backhand, so those 24 shots are being drawn with the forehand arm across the body.

The serves cannot arbitrate this: all 65 are labelled `fore` by construction and they fall 38 on one side and 27 on
the other (median 0.64ft), because a toss is not on one side of the body. That is why the anchor has to be the
shoulders.

The relabel is the next item and it is a rebuild, not a patch: the label picks the leading arm, the leading arm picks
which shoulder must reach, and the record's own `hand` field is an engine output, so fixing it properly means fixing
`side_of` with the feet as the datum, regenerating the film and re-measuring the gate. The `?handfix` probe made the
gate worse *before* the step was fixed (0.284 -> 0.546ft); that was measured with the body in the wrong place, so it
does not tell us what the relabel does now, and it must not be quoted as if it did.

#### three sentences in this file that were wrong, corrected by the film (2026-12-04)

* **"There is no jump, so both feet are on the ground at a contact that is 8.8ft up"** — written 2026-11-19, and not
  true of this build. Measured on the film's 65 serves: the root rises **0.39 -> 0.83ft** through the last 0.15s, and
  the toe points are **0.79-1.12ft above the court at the contact frame on all 65**, peaking at **1.32ft** a tenth of
  a second later. The serve jumps. The sentence belongs to a build before the plant and the extension.
* **"32 frames over 1ft, all in a break"** — also stale, and the number is now 18/14 = 32 in the same place. They are
  **clusters of three or four consecutive frames** at **1.0-1.45ft each**, at `tlc` +0.9 to +3.8, i.e. the arm coming
  down out of the finish at 100-145ft/s. A racquet head at contact in the men's game is 120-140ft/s. This is the swing,
  not a snap, and it was being chased as a defect.
* **"a volley to a deep corner goes long, 3 of 7"** — item 11's film is not this film: `records/item31-after` has **no
  volleys at all** (65 serves and 43 rally shots, every rally contact 1.49-3.26ft high, i.e. after a bounce). The claim
  cannot be tested here and must not be repeated against this record.

The lesson is the same one as the parked racquet: a sentence in this file is a measurement with a date, and a date is
not a fact about the build. Re-measure before repeating.

## Item 20 — the film is the season's session (DONE 2026-11-19)

The founder, 2026-11-19, on what "an integral part of Kythe" means, and it is not embedding a film in a page:
*"for the user to be able to watch a video of the same players, at their current skill levels, practice or compete
together, with their character pictures appearing during the breaks. The results from your video game would then
feed into Dmitri's seasonal data the same as if his own calculations had simulated the same game."*

Until today the game had two halves that shared an engine and nothing else:

| | reads whose skill | writes the season | produces a film | asks a member |
|---|---|---|---|---|
| `lab/tennis.py --rally` | `practice.json` | yes | no | yes — one shot line each |
| `lab/tennis_script.py` | `--practice` flags | no | yes | no |

So a member could practise all season and the film would never know, and the film could be watched all night while
the season did not move. Two tennis games, one of them scored.

**`python3 lab/tennis.py --watch --season <S> --names A,B --rallies N`** is the seam. It reads both players'
practice out of the season file, plays the film at that skill, and records the session the film played through
`record_session` — the same function, not a second one — so the session entry in `practice.json` and the shot list
in the film are the same facts. Every number in the entry is read off the film: `shots` and `of` are the player's
shots in the record, `in_play` is the count of its own `in` flags, `mean_rally` and `longest` are its rally
lengths. There is no second count that could disagree.

**The first watched session, and its numbers.** 2026-spring, Dmitri 300 balls and Gwen 600 (both `carried`, from
`--seed`, and named as carried in `report.md`), 20 rallies, clay, wind N 18mph, clock `1794000000000`:

- **129 shots**, lengths `14 5 1 3 6 14 4 11 10 4 5 5 1 2 10 2 5 9 16 2`, mean 6.45, longest 16 of a 60 cap;
- in play 55/64 (Dmitri) and 55/65 (Gwen) — *the same number in `practice.json` and in the film*;
- the invariants, re-measured on this record: worst contact-to-the-hitter's-own-feet **7.01ft** against
  `RACQUET_REACH` 7.0 — the boundary, not a violation; **no run faster than the player who ran it**; no run ending
  more than 6ft off the court; contact heights 2.85 / 3.59 / 8.8ft with none below a foot; a toss on **20 of 20**
  serves; and the only stance destinations in the record are −4.0 / 0.0 / 78.0 / 82.0, which is item 15 still
  holding under a new producer.

**One clock is one film.** Two runs at one clock and one practice produce the same shots, the same contacts and the
same `v0` to three decimals, which is asserted. That is what lets a film be *derived*: it is the season, played.

**The decision about overwriting, made explicit because it contradicts the season's own rule.** `practice.json` is
the record — nothing is ever reset and nothing is ever overwritten, so two watched sessions are two entries.
`watch.json` is a *rendering* of the season at one clock, so there is one of it and each session replaces it. The
record of a session outlives its film; the film does not pay rent in the repository forever. Both halves of that
are asserted.

**What a film must not do:** take `--vendor` or `--model`. It is played by the engine, and the flags being accepted
and silently ignored is the exact defect `main()` already refuses on the physics path — so they are refused here
too. A watch with no `--season` is a preview, plays from the flags, says it is not recorded, and writes nothing.

**Not done here, and it is item 21:** the film is not reachable from Kythe, and the game is not in the manifest
another tribe would receive. The founder can watch at
`games/tennis/replay3d.html?record=seasons/2026-spring/watch.json` from a local server and nowhere else yet.

## Item 21 — Kythe can show the film, and a tribe can receive it (OPEN)

Two gaps, and the second is the one that decides whether "integral part of Kythe" means anything.

1. **The watch has no door.** `ait.html`'s tennis card dispatches `season.yml` and reads `report.md`. There is no
   link to the film, so a person has to know a URL and run a local server (the page fetches a `.glb` and loads an
   ES module, so `file://` is refused by the browser). *Done-test:* the card carries one link per season to
   `games/tennis/replay3d.html?record=seasons/<S>/watch.json`; opening it on Pages draws the film; and a season
   with no `watch.json` says so instead of showing a stale film from an earlier session.
2. **`games/tennis` is not in the auto-update manifest.** `lab/make_template.py` carries `season.yml` and
   `lab/tennis.py`, so another tribe can *play* a session. It carries no `lab/tennis_script.py`, no
   `replay3d.html`, no `vendor/three.*`, no `bodies/*.glb`, no `bodies/faces/*.jpg` — so another tribe cannot
   *watch* one. That set is **4.6MB**. *Done-test:* a fresh clone of the template plays and watches one session
   from one command and one URL, with no terminal beyond the one that started the server.

## Item 22 — the cast is six, and now all six can be drawn (DONE 2026-11-19, less the four portraits)

`replay3d.html` derives the body file from the name (`p.body`, which `tennis_script.py` writes as
`name.lower()`), and `games/tennis/bodies/` holds `dmitri.glb` and `gwen.glb` and nothing else.

**`lab/body.py` is not at `HEAD`, but it is not lost either — and that is the Item 0 disease a second time.** The
file that built both bodies is 433 lines, it is in commit `10c99298` ("tennis: a body built to measurements, and a
replay that can show it", 2026-11-10), and that commit is **not an ancestor of `origin/main`**: the work was
committed locally and never pushed, so every clone has the `.glb` and none has the code that makes one. Blender
5.3.0 is installed on this machine, and the invocation is in the file's own docstring
(`--name dmitri --height 1.88 --build 0.95 --kit 3f5f6f --skin 8d5a3b --out games/tennis/bodies`). So item 22 is
a *build*, not a rewrite. It goes first in this item: recover the file, put it on `main`, and build the two members
the 2026-spring record is actually about.

The two `bodies/faces/*.jpg` are a different matter and cannot be generated: they are the founder's drawn
headshots of 2026-11-11. So:

- **the actual 2026-spring record cannot be filmed today.** Colette and Remy have 32 balls between them and no
  body; a film of them shows the page's error overlay, which is why the first watched session here is Dmitri and
  Gwen — the two names `seasons/2026-spring/setup.json` already gives as the season's cast;
- **a missing face degrades worse than a missing body.** `bodies/faces/` holds `dmitri.jpg` and `gwen.jpg`; for
  anyone else the `<img>` 404s and the break card shows a broken-image glyph with a name under it.

This is the V1 line *"a person can add themselves to it and be drawn from the same rig"*, and on 2026-11-19 it
got its renderer half back:

- **`lab/body.py` is on `main`**: recovered from `10c99298` and committed, 433 lines, with a test that asserts it
  is there and that it declares Blender and takes `--name`. A `.glb` is a build artifact; losing the builder is how
  a cast becomes unable to grow and nobody can tell why.
- **Four bodies built in 1.5 seconds each**: `colette`, `ada`, `remy`, `bo`, at the heights and kit colours in
  `seasons/2026-spring/setup.json`, which now names the whole six. A film of Ada and Bo was played and rendered —
  `records/cast-2026-11-19.json`, 82 shots, both new bodies on screen at 1.74m and 1.92m.
- **A missing portrait no longer breaks the card.** `bodies/faces/` holds two drawings; the other four draw a
  monogram on the same paper with the same name and rating, because a broken-image glyph reads as a fault in the
  page rather than as a member nobody has drawn yet. The flag lives on the image, not on the card — the card's
  `className` is rebuilt every frame, and the first version of this lost its own monogram while drawing the
  right name.
- **The invariant, as a test**: every member a season's `practice.json` names has a `.glb` and a look in that
  season's `setup.json`. That is the check that would have caught Colette and Remy, and it is why `2026-advent`
  now has a `setup.json` it did not have.

**Still open: four portraits.** The two that exist are the founder's; the other four cannot be generated here and
are in the REQUEST that goes to him when the code is as far as it goes without his eyes.

## Item 23 — the live game keeps playing, and the film says how far behind it is (DONE 2026-11-26)

The founder, same message: *"Dmitri's game still function for live but off-screen playing and during wakes."*
That path is untouched and must stay untouched: `--rally` asks each member's engine for a shot line, plays it, and
writes the season. Item 20 gave both paths one writer, so the shapes cannot drift.

What is now true and unmarked: `watch.json` is the last session somebody *watched*, not the last session that was
*played*. Dmitri may play five sessions in a night and the film on the page is still the one from before them, with
no way for a viewer to know. *Done-test:* the film's record carries the season session it is (`clock`, and the
number of sessions in the season at the time it was made); the page prints "session 3 of 7 — four since this
film"; and a season whose last session has no film says exactly that.

**Built 2026-11-26.** The film is written AFTER `record_session`, so it can say what it played: `session: {n, of}`
where `n` is the season's frontier (the most sessions any member has played) and `of` is the plan's length. The page
reads that and fetches `practice.json` beside the record to recompute the frontier now, and prints the result on the
surface line:

| the book beside the film | the page says |
|---|---|
| one session, the film's own | `grass · wind S 9mph · session 1 — this is the latest` |
| four sessions, the film is the first | `session 1 — 3 since this film` |
| no book (a demo, a fork) | nothing extra, because there is no season to be behind |

Verified headless on `records/item23-fixture` (a typed book, and it says so in its own `note`) and logged as
`debug season` under `?debug`. The season's own film will carry the block from the next time the clock writes one;
until then `seasons/2026-11-19/watch.json` has no `session` key and the page says nothing about a session it cannot
know, which is the same "sensible absence" every other field here has.

## Item 24 — the cast is six, and competition is same-sex (DONE 2026-11-19, less the scheduler)

The founder, 2026-11-19, replaced the four-player cast with: *"three males and three females who play, always
same-sex competition, same or mixed sex practice, intentionally staggered automatic play (practice/compete) time
within each group... Those outcomes can be skewed by the user putting particular pairs together for manual play."*

`CAST.md` is the answer and it carries the six names, the staggering and the arithmetic. Two of its findings are
worth repeating here because they are not design opinions:

- **`Player.skill()` cannot fall.** It is strictly increasing and asymptotic in `practice + shots`. So "one of each
  sex should become worse" is built as *ends the season last*, not *declines*. A literal decline needs a form or
  memory term, and that changes every ball in every film and every number in every test — named here as the
  alternative reading so it cannot be quietly dropped.
- **Everybody converges.** 800 balls and 1600 balls are 0.001 of control apart. A long season produces six
  indistinguishable players, which dissolves the ranking the paragraph asks for. Six staggered sessions keeps the
  cast inside the sloped part of the curve and gives a **0.09** spread of control inside a group.

**Enforced, in both producers, on 2026-11-19.** The group is `sex` in the season's `setup.json` — the only fact
in these files that is about a person, and therefore the only place a rule may read one from. `cast_of()` reads it;
`may_compete()` decides; `settle_pairing()` is called before a ball is hit by `--watch` and by `--rally`, because a
rule enforced in one of two producers is a rule the other one breaks.

- **Same sex competes; anyone practises.** `--mode compete` is the default and `--mode practice` pairs anybody.
  A cross-group competition is refused by name — *"Dmitri is in the male group and Gwen in the female group, and
  competition is same-sex; practice may pair anybody. Nothing was played."* — and nothing is written. The silent
  failure this prevents is the interesting one: a mixed pair quietly relabelled a practice, with the season's
  ranking built out of it.
- **An unnamed group is a refusal, not a default.** There is no fact in these files that implies a group, so a
  member the season does not place is named and the session stops, rather than being assumed to match whoever is
  across the net.
- **The session records `competition: true|false` and `by: "a person"|"the schedule"`.** `mode` already means what
  KIND of session (rallies, fed balls, the person's seat) and the report sorts on it, so competition is its own
  field rather than a fourth value of an overloaded one. The report prints *"1 competition; started by a person
  (1x)"* — two totals, never averaged.
- **A session older than the rule says nothing.** Every session already in the seasons predates this field, and
  filling the gap with either word would invent a fact about balls already hit. The report names them:
  *"2 sessions are older than the rule that records whether a session was a competition and who started it, and
  say nothing about either."* That includes the one filmed session in 2026-spring — Dmitri and Gwen — which the
  rule would now call a practice, and which is left unlabelled rather than rewritten.

*Done-test:* six tests in `TestTheCastPlaysByItsOwnRules`, plus `TestTheCastCanBeDrawn` reading the real `sex`
field instead of a garment. Still open in this item: nothing, and the scheduler is item 25.

## Item 26 — a season can be closed, which is how this design discards (DONE 2026-11-19)

The founder asked the fair question on 2026-11-19: *"Why don't you just discard that data?"* — about the sessions
recorded before the practice/competition rule, which carry no `competition` field and cannot be classified.

**Because discarding is the one thing this design does not do, and it does not have to.** A season has always been
a directory, and starting over has always been opening another one — that is why last spring stays readable while
the next season runs. What was missing is a word for *finished*. A season now carries `closed: {when, by, why}`:

- **it keeps every number it has.** Closing adds one key and changes nothing else — asserted by comparing the
  members and the opened date before and after;
- **it takes no more sessions**, from either producer, and refuses by name;
- **it cannot be seeded either.** `--seed` writes a carried history from inside `open_book`, so the check had to
  move *in front of* `open_book` — a refusal that arrives after the write is not a refusal, and this is the second
  time in two days that ordering has been the bug;
- **closing twice does not move the date or rewrite the reason**;
- **the report says so at the top**, before any member's totals, and says the numbers are *not comparable* with a
  season played under later rules.

`python3 lab/tennis.py --close-season <season> --why "<the sentence the record will carry>"`.

**Both existing seasons are closed**, with their reasons in their own files: `2026-spring` (its cast had no bodies
and could not be filmed, and its sessions predate the rule) and `2026-advent` (same, for its two sessions).
Nothing in either was edited, reclassified, or deleted. Their films are still watchable — closed is not gone.

**`2026-cast` is the season after them**, opened 2026-11-19 through the same writer everything else uses
(`seed_practice` + `save_season`), with the six seeded at 30 / 70 / 140 and a `plan` block that makes `CAST.md`'s
staggering machine-readable: `{sessions: 6, members: {Gwen: 6, Dmitri: 6, Colette: 4, Remy: 4, Ada: 2, Bo: 2}}`.
Its first session is a legal one — Gwen and Colette, both female, `competition: true`, `by: "a person"`, 20 rallies,
26 shots each, mean 2.6. Two beginners on clay, which is what 30 and 70 balls look like.

*Done-test:* six tests in `TestASeasonCanBeClosed`.

## Item 25 — a season plays itself, and closes when it is done (DONE 2026-11-19)

"Automatic play" with no human: something has to start the sessions on the staggering in `CAST.md` without
somebody typing. The machinery already exists twice over — `.github/workflows/season.yml` dispatches a session from
a form, and the wakes already run on a schedule — so this is a clock and a rule, not a new engine.

The rule is the part with a claim in it: **the season's ranking must be a consequence of the schedule, not of a
seed.** `CAST.md` seeds the six at different histories, which is a person's hand; the spread that survives to the
end of the season must be the one the staggered sessions produced. **Built: `python3 lab/tennis.py --schedule --season <S>`.** It reads the season's `plan` block, decides the next
pair by arithmetic with no rng in it — whoever is furthest behind their target plays the next-most-behind member of
their own group, as a competition; if nobody in their group is behind, the pair is a practice, because practice may
pair anybody — plays the session as a film (so a season stays watchable while it plays itself), records it
`by: "the schedule"`, and closes the season when every target is met. A thirteenth scheduled session is refused by
name.

**Measured on `2026-tour`**, played to completion by the scheduler on 2026-11-19 from six equal 20-ball histories:

```
                sessions   balls   control   moves
Dmitri  male        6       157     0.720    16.8ft/s
Gwen    female      6       137     0.684    16.4
Remy    male        4       105     0.612    15.5
Colette female      4        93     0.579    15.1
Bo      male        2        73     0.517    14.4
Ada     female      2        65     0.489    14.0
```

One of each group best and one worst, in the order of the session counts and nothing else: **0.195** of control
across the female group and **0.203** across the male, against the 0.06 this item asked for.

**Two things the build corrected in the design, and both are why it was worth measuring.**

1. **The seed had to be equal.** The first table staggered the histories as well, giving the least active member the
   most balls — which makes them best by arithmetic and puts the ranking in the hand rather than in the schedule.
   `2026-cast` was opened that way and was closed with that reason rather than edited. Nothing in it was
   reclassified; the season after it starts from six equal histories.
2. **Staggered play needs three per group.** With two, the partner is always pulled along and every member plays
   every session, so the stagger cancels itself. Three is the number at which one can rest while the other two
   play, and that is the real reason the cast is three and three rather than two and two.

**The clock is built (2026-11-19).** `--schedule` was a command and nothing ran it, which is a feature in a
README rather than in the game. `.github/workflows/season-clock.yml` runs it nightly at 04:17 UTC and commits the
session with the pull-rebase-retry this shared checkout makes impossible to skip. It needed one thing the command
did not have: **`--schedule` with no `--season` now chooses.** A closed season takes no more sessions by design, so
a clock with no open season would have stopped the first time a season played its plan out — which every season on
disk had done by the time the clock was written. So it plays the newest season still open, and when they have all
closed it **opens the next one** from the last one's cast and plan, with every member starting level
(`SEASON_START_BALLS = 20`).

Why level and not carried forward, in one measurement: `Player.skill()` is asymptotic, so six members carried out of
a finished season would begin 0.001 of control apart and end 0.001 apart. The ranking would be over before the first
ball, and "one of each sex best, one worst" would be true of every season equally and so of none. Starting level is
what leaves the deciding to the stagger, which is the thing the stagger was asked to do.

The first session the clock ever played is in `seasons/2026-11-19/`: Dmitri vs Remy, a competition the rule chose,
hard court, 20 rallies, 28 shots, mean rally 1.4 — beginners at 20 balls each. Re-measured on that film: worst
contact-to-hitter's-feet **7.005ft against a 7.0ft reach** and contact heights **3.01–8.8ft** against a 9.0ft
ceiling, no violations. The gate holds on the clock's own session, not just on the ones I played.

**A season must end**, and now it does: six sessions, then the record is closed and the next season opens level.
*Done-test:* the scheduler refuses to add an eighth session to a closed season, and the clock opens a new one
rather than reviving it.

## Item 28 — the film's characters wear the generated faces (OPEN, and nothing on V1 waits for it)

The break card draws a monogram where a face should be. `portrait.js` at the repository root can draw one from a
sentence, and a tennis character is exactly the case it was built for: four characters who exist nowhere but in a
game, each with a setup.json entry that could carry one line of text. The work is to give the four characters a
sentence each in `setup.json` and point `replay3d.html`'s break card at `portraitSVG()`, keeping the monogram as the
fallback for a record that has no sentence. Two files, one afternoon — but it is not on the V1 path, because a
monogram has never stopped anybody watching a film.

## Item 27 — the films accumulate in git, and the record already knows how to rebuild them (OPEN, not on the V1 path)

Found while measuring the clock's first session. `watch.json` is committed so the page can fetch it, and each
session writes one: 208KB for tonight's 28-shot session, 760KB for the 129-shot one. A season is six sessions and
about a week, so a year of unattended play is roughly 150 films — 30-120MB in the working tree, and git keeps every
version of every one, because each session rewrites the file.

Not urgent, and not free either. What makes it a small problem rather than a design flaw is a property asserted in
`TestTheFilmIsTheSession`: **one clock is one film, to three decimals.** The session in `practice.json` carries the
clock, and the film is a function of the clock and the players' practice, so *every film in this repository can be
rebuilt from its record*. The remedy when it is worth doing is therefore not "stop committing them" but "stop keeping
the old ones": keep the current season's film in the tree, and rebuild an older one on demand at its recorded clock.
That needs the page to say "this film is being rebuilt" rather than showing a 404, which is the same shape as item
21's "a season with no watch.json says so rather than showing a stale film".

## What V1 means

**The founder's definition, 2026-11-15, and it replaces mine:** *V1 means completion of the video game
to the point that we are ready for it to become a published feature of AIT.* He added that the
definition belongs in the game's own record and not in a chat, which is why it is here.

That is a higher bar than the one I had written down — I had defined V1 as a page in which no frame has
the ball and the racquet disagreeing, which is a *refusal test*, not a definition. It stays in this file
as an internal gate, because a published feature cannot have a frame where the two disagree, but passing
it is necessary and nowhere near sufficient. "Published feature of AIT" brings its own list, and this is
the part I can already name:

- it opens on a machine that is not mine, from the repository, with no terminal and no key
  (`SETUP.md` §6 and the 4.6MB of bodies, faces and vendor code are the known sharp edges);
- **the game ships to a tribe that is not this one** — `games/tennis` is not in the auto-update manifest,
  so today another tribe can play a session and cannot watch one (item 21);
- a person can add themselves to it and be drawn from the same rig, which is `e20c61bf`'s engine half
  plus item 8's renderer half plus item 22's bodies — `lab/body.py` is not in the repository, so today
  the film can draw exactly the two members who already have a `.glb`;
- **a session can be watched, and watching it moves the season** — the founder's words of 2026-11-19,
  built as item 20: `--watch` reads the season's skill and writes the session it played back into the same
  file the live game writes, through the same writer;
- a season is one command and one URL, and the record of it outlives the process;
- the movement survives a person watching it, which is items 2–6 in his order;
- and the scoreboard is the science: rally length and first-serve-in are the numbers the season report
  already prints, which is the compromise he accepted when he demoted statistics to a minor feature.

The gap between where the code is and that sentence is the backlog above. It is not a small gap, and
saying so is the point of writing it down.

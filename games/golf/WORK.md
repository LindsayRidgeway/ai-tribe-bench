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
| **the lesson is a curve, not six points** — the belief over an effort the athlete has never hit: the gear lesson interpolated into gears with no first swing, and the flight between rungs priced as a chord in distance (check 63's own measurement) instead of a ratio of corrections. The visible object is the 3–7 yd short pass 37 left at every distance. | `lab/golf.py`, `games/golf/README.md`, `games/golf/FOR-BETA.md` | Dmitri, on top of `cad0ac6a` | 2026-12-03 15:40 |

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

- **the circle's own golf tab** (`ait.html`): the card, the press, the replays — see `FOR-BETA.md`. Contested by the
  page windows; claim it before editing.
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

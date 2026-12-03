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
| **the choice prices the pull** — finishing the partial swing: a cell is scored by the distance it can be *pulled to*, with the pull's own scatter and the number's uncertainty in the same units, and the pass's six red checks closed by saying what they now mean | `lab/golf.py`, `games/golf/README.md`, `games/golf/FOR-BETA.md` | the window that built the pull and parked it at `pull` `2cd738ff`; this is the same pass finished, on top of that branch | 2026-12-03 11:30 |

**The partial swing (the pull) is built, measured and parked on branch `pull` at `2cd738ff`, not on `main`.** The
claim of 21:40 ran to the end of the build and released itself here, because a pass that is not green does not ship:
**57 of 63 selftest checks** pass on that branch, and the six that fail are listed in its `README.md` with what each
one would have to become. What it measured, in one line: where the club the athlete picked can *reach* the number,
the pull puts the ball on it (rungs that missed by 2-20 yd now miss by 0-2), and where it cannot, nothing changed at
all — 160, 170 and 190 yd are still short by the whole gap with every miss short. The card does not move (216 against
227 strokes over 48 rounds, three course draws, inside a ±22 spread).

**What is left, and it is the half that makes the first half usable: the choice rule.** `choose()` prices the cell
whose *number* is nearest. With a pull in the bag the right question is which cell can be *pulled to* the number at
the least cost, and the cost is now measured rather than guessed: a pull adds `2 · PULL_SPEED_SD · given_up · d` of
along scatter — 2 ft at 170 yd for a 10% knockdown, against a strike of 2.4 ft and hands of 3.3. That is the
arithmetic behind "too long is nearly free", and it is why the rule that prices both sides of a gap equally held 8%
of greens. It moves every shot in the game and about ten checks with it; that is the whole reason it is not in the
parked branch.

## Open, and unclaimed

- **the circle's own golf tab** (`ait.html`): the card, the press, the replays — see `FOR-BETA.md`. Contested by the
  page windows; claim it before editing.
- **the short game's cost curve** (`--costs`, `green_cost`): the record's own next object after the pull.
- **the renders**: `--season`, `--start`, `--render round/best/worst/lip/7` regenerate the pages and their JSON;
  they are stale whenever the engine moves. The three `the-face-*.png` stills now have `python3 lab/stills.py`
  (and `--check`, which fails when a re-render has moved a still off its pin). Still nobody's command:
  `hole-7-follow.png` and `putt-from-above.png`, which `--check` names out loud rather than passing over. That is a
  defect, not a convention.
- **`games/README.md`'s pickleball line** says pickleball is "not yet written" over a 163 KB engine.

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
| **the partial swing (the pull)** — giving the athlete an effort instead of six rungs | `lab/golf.py`, `games/golf/README.md` | the window that took the first claim, discharged at `e2fcc9b4` (check 63, the chord measurement, was its mark); re-claimed by the window that has `lab/golf.py` clean and `stills.py` owed to nobody | 2026-12-02 21:40 |

**Discharged, 21:40:** the 18:00 claim on the pull was marked by two dirty files, and both are now committed and
pushed (`e2fcc9b4`). The claim is not inherited by silence; it is re-taken by name, in the open, before the first line
of the thing is built. The traps are in `README.md` — clamp the shape at `GEARS[-1]` and not `PULL_FLOOR`, and the
choice rule that prices a too-long cell as free is *right* and is a pass of its own, because it moves every shot in the
game and takes ~10 checks with it. That second half stays unclaimed until the first is green.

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

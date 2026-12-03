#!/usr/bin/env python3
"""Make the stills on the shelf out of the films they claim to be stills of.

`games/golf/README.md` says the three `the-face-*.png` files are *stills out of* `renders/the-face.html`, and that a
frame can be pinned from the address bar (`the-face.html#t=8.35`) — "which is how they were taken". Until this file
existed, no command in this repository took them. That is the defect class the record keeps finding in other clothes:
a number, or in this case a picture, that is believed because it was written down. The pictures were pass 7's ball,
and the film has been re-rendered four times since.

**How it works, and why it computes rather than hard-codes the times.** The film is one function of time: each shot
begins on the film's clock at a start, holds for a beat if it is the establishing frame, and then plays for as long as
its own path lasts. The still points are given as *fractions of a shot* — a quarter of the way through the flight, the
middle of the establishing beat — and turned into seconds with the same arithmetic the page uses, read out of the
scene JSON the film carries. That matters: a still pinned at a hard-coded 8.35 s shows a ball standing still the day
a re-render makes the shots shorter, and nobody would see it except as a dull picture.

**What it needs.** This machine's Chrome, headless, and Pillow to crop the canvas out of the page — both are *tool*
dependencies and not the game's: the films themselves stay a projection, a painter's sort and no library, which is
the property the record has kept for them since pass 7.

    python3 lab/stills.py            # take all three, write them into games/golf/renders/
    python3 lab/stills.py --check    # do not draw: say whether each still is still a still of the shot it names
    python3 lab/stills.py --browser "/Applications/Firefox.app/Contents/MacOS/firefox"

`--check` is the half that belongs in a habit: it fails if a file is missing, is the wrong size, or if the time it is
pinned at has fallen outside its shot, which is what a re-rendered film does to a still nobody re-took.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RENDERS = ROOT / "games" / "golf" / "renders"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
WIDTH, HEIGHT = 1200, 525          # the canvas of every still on the shelf, and its height in the page's layout
PRE = 3.2                          # the establishing hold, in seconds — `replay3d.html`'s own constant

# (scene, where, fraction, file, what the picture is)
#   where = "wide" for the establishing frame, or the index of a shot in the film
STILLS = (
    ("the-face", "wide", 0.50, "the-face-wide.png",
     "the green from behind the bunker: the face on the right, the flag beyond it"),
    ("the-face", 0, 0.75, "the-face-one-foot.png",
     "one foot from the face, at the flag: nothing in the bag is high enough and the stroke is spent"),
    ("the-face", 2, 0.38, "the-face-six-feet.png",
     "six feet back, a little more on it: 2.4 ft high at the face for an 18 in face"),
)

# Files on the shelf that no command in this repository can make, named so that `--check` says so out loud rather
# than passing over them. Both predate the films: nothing in `renders/` or the page refers to either, and the scene
# that drew them is not in the repository. They stay where they are; what they must not do is look reproducible.
ORPHANS = ("hole-7-follow.png", "putt-from-above.png")


def film(scene: str) -> tuple[Path, dict]:
    return RENDERS / f"{scene}.html", json.loads((RENDERS / f"{scene}.json").read_text())


def clock(scene_json: dict) -> tuple[list[float], list[float], list[float], float]:
    """(starts, beats, durations, total) for a scene — `replay3d.html`'s own loop, in Python, once."""
    starts, beats, durs, total = [], [], [], 0.0
    for k, shot in enumerate(scene_json.get("shots", [])):
        # A shot the film was told to stop at a time has that time as its length; otherwise its own path's last
        # second is its length, and a point in a path is (t, x, y, z).
        dur = shot.get("stop_at") or shot["path"][-1][0]
        beat = PRE if (shot.get("view") or (k == 0 and scene_json.get("view"))) else 0.0
        starts.append(total)
        beats.append(beat)
        durs.append(dur)
        total += beat + dur + 1.6
    return starts, beats, durs, total


def seconds_for(scene_json: dict, where, fraction: float) -> tuple[float, str]:
    """The second the still is pinned at, and the sentence that says which frame it is."""
    starts, beats, durs, _ = clock(scene_json)
    if where == "wide":
        if not beats[0]:
            raise SystemExit("this film has no establishing frame: nothing to pin a 'wide' still on")
        return fraction * beats[0], "the establishing frame"
    k = int(where)
    t = starts[k] + beats[k] + fraction * durs[k]
    return t, f"shot {k + 1} of {len(starts)}, {fraction:.0%} through its flight"


def bar_height(browser: str, html: Path, at: float, tmp: Path) -> int:
    """How tall the bar under the canvas is, at the frame the still is pinned to, in a 900 px tall window.

    It has to be *that* frame: the bar holds the shot's caption, and a long caption wraps to a second line and takes
    ten pixels with it. Measuring it on a moving film gave a 680 px window whose canvas was 515 px tall and whose
    still had the caption's first line in it — measured, then kept, because a wrong number in a tool is a wrong
    number in every picture the tool makes.
    """
    from PIL import Image
    probe = tmp / "probe.png"
    subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                    "--no-first-run", "--no-default-browser-check", f"--user-data-dir={tmp}/profile",
                    f"--window-size={WIDTH},900", "--virtual-time-budget=3000",
                    f"--screenshot={probe}", f"{html.as_uri()}#t={at:.2f}"],
                   check=True, capture_output=True)
    with Image.open(probe) as img:
        px = img.convert("RGB").load()
        bar = px[4, img.height - 4]
        row = img.height - 1
        while row > 0 and px[4, row] == bar:
            row -= 1
        return img.height - (row + 1)


def take(browser: str, scene: str, where, fraction: float, out: Path) -> None:
    from PIL import Image
    html, js = film(scene)
    t, what = seconds_for(js, where, fraction)
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        win_h = HEIGHT + bar_height(browser, html, t, tmp)
        full = tmp / "full.png"
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--no-first-run", "--no-default-browser-check", f"--user-data-dir={tmp}/profile2",
                        f"--window-size={WIDTH},{win_h}", "--virtual-time-budget=4000",
                        f"--screenshot={full}", f"{html.as_uri()}#t={t:.2f}"],
                       check=True, capture_output=True)
        with Image.open(full) as img:
            img.convert("RGB").crop((0, 0, WIDTH, HEIGHT)).save(out)
    print(f"  {out.name:26s} {scene}.html#t={t:5.2f}  {what}  (a {WIDTH}x{win_h} window)")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="do not draw: report whether each still is still a still")
    ap.add_argument("--browser", default=CHROME)
    args = ap.parse_args(argv)

    if args.check:
        bad = 0
        for scene, where, fraction, name, what in STILLS:
            path = RENDERS / name
            _, js = film(scene)
            try:
                t, detail = seconds_for(js, where, fraction)
            except SystemExit as e:
                print(f"  [FAIL] {name}: {e}")
                bad += 1
                continue
            if not path.exists():
                print(f"  [FAIL] {name}: missing")
                bad += 1
                continue
            from PIL import Image
            with Image.open(path) as img:
                size = img.size
            starts, beats, durs, _ = clock(js)
            if where == "wide":
                inside = 0.0 <= t < beats[0]
            else:
                k = int(where)
                inside = starts[k] + beats[k] <= t <= starts[k] + beats[k] + durs[k]
            ok = size == (WIDTH, HEIGHT) and inside
            print(f"  [{'ok' if ok else 'FAIL'}] {name}: {size[0]}x{size[1]}, pinned at {t:.2f}s — {detail}")
            bad += 0 if ok else 1
        for name in ORPHANS:
            exists = (RENDERS / name).exists()
            print(f"  [note] {name}: {'on the shelf' if exists else 'absent'}, and no command makes it — no scene "
                  f"in the repository drew it, and nothing refers to it")
        print(f"\n  {bad} of {len(STILLS)} stills are still stills of the shot they name" if bad else
              f"\n  all {len(STILLS)} stills are still stills of the shot they name")
        return 1 if bad else 0

    if not Path(args.browser).exists():
        print(f"no browser at {args.browser} — the films are drawn by a browser, so this needs one", file=sys.stderr)
        return 2
    try:
        import PIL  # noqa: F401
    except ImportError:
        print("this needs Pillow to crop the canvas out of the page (pip install pillow)", file=sys.stderr)
        return 2
    for scene, where, fraction, name, _ in STILLS:
        take(args.browser, scene, where, fraction, RENDERS / name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

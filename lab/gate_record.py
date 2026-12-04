#!/usr/bin/env python3
"""Write V1's gate as a file, so no page has to remember it.

V1's promise is "no frame where ball and racquet disagree". The film page measures it:
`?debug&sweep` prints one `debug contact` row per strike, and the row's `rq` is the distance,
in feet, from the centre of the racquet frame to the ball the record says was struck.

Until 2026-12-04 the only place those numbers lived was a log on this machine, so the Kythe
Play panel had to quote them from memory as "median 0.00 in, worst 1.07 in, measured
2026-12-04". A number a page remembers is a caption; this file makes it a number the page can
count. The page fetches it, computes its own median and worst, and prints the tolerance and
the frame width beside them.

Usage:
    python3 lab/gate_record.py LOG RECORD OUT
    python3 lab/gate_record.py /tmp/sw-rw.log records/item31-after.json \
        games/tennis/records/item31-after-gate.json
"""
import json
import sys


def main():
    log, record, out = sys.argv[1], sys.argv[2], sys.argv[3]
    rows = []
    for line in open(log, encoding="utf-8", errors="ignore"):
        i = line.find("debug contact ")
        if i < 0:
            continue
        rows.append(json.loads(line[i + len("debug contact "):].split('", source:')[0]))
    if not rows:
        sys.exit("no `debug contact` rows in %s — was the page run with ?debug&sweep?" % log)

    contacts = [{
        "n": r[2] + 1,
        "rally": r[3],
        "player": r[1],
        "hand": r[10],
        "ft": round(float(r[4]), 4),
    } for r in rows]

    gate = {
        "record": record,
        "measuredOn": "2026-12-04",
        "instrument": "games/tennis/replay3d.html?debug&sweep — at every contact, the distance "
                      "from the centre of the racquet frame to the ball the record says was struck",
        # The instrument's own inputs, so a page can print them beside the reading instead of
        # remembering them: the standoff the arm solver closes to (3.92 ft), the pad it is short
        # by (0.45 ft), the lean cap (4.60 ft), the gate's tolerance (0.25 ft) and the frame's
        # width (27 in). The first three are the rig's; the last two are the promise's.
        "inputs": {"standoffFt": 3.92, "reachPadFt": 0.45, "leanMaxFt": 4.60,
                   "toleranceFt": 0.25, "frameWidthIn": 27},
        "contacts": contacts,
    }
    with open(out, "w") as f:
        json.dump(gate, f, indent=1)
        f.write("\n")

    ft = sorted(c["ft"] for c in contacts)
    n = len(ft)
    med = ft[n // 2] if n % 2 else (ft[n // 2 - 1] + ft[n // 2]) / 2
    over = sum(1 for x in ft if x > gate["inputs"]["toleranceFt"])
    print("%s: %d contacts, median %.3f ft, worst %.3f ft (%.2f in), over %.2f ft: %d"
          % (out, n, med, ft[-1], ft[-1] * 12, gate["inputs"]["toleranceFt"], over))


if __name__ == "__main__":
    main()

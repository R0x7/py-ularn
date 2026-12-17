#!/usr/bin/env python3
"""Win-path calculator for pyularn (exact odds from the source; no engine state is read).

  python3 swarm/tools/winpath.py odds [DEX WEIGHT]   level-change tables, pit-fall chance
  python3 swarm/tools/winpath.py cure                cure square of each canned V5 map
  python3 swarm/tools/winpath.py match FILE          which canned map is this screen dump?
                                                     (17 map rows, walls as '#')
  python3 swarm/tools/winpath.py test                self-check

Levels are internal numbers: 0 town, 1-15 dungeon, 16-20 = V1-V5.
See swarm/mechanics/win-path.md for the rules behind each table.
"""
import os
import sys
from collections import Counter
from fractions import Fraction as F

DB, VB, MAXX, MAXY = 15, 20, 67, 17
UMAPS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pyularn", "data", "Umaps")


def name(lv):
    return "town" if lv == 0 else "DL%d" % lv if lv <= DB else "V%d" % (lv - DB)


def teleport(lv):
    """Destination odds of any teleport (scroll, Z, trap, throne): dungeon_obj.py:508-525."""
    out = Counter()
    if lv == 0:
        return {0: F(1)}
    for r in range(1, 6 if lv <= DB else 5):
        if lv <= DB:
            t = max(0, min(DB, r + lv - 3))
        else:
            t = min(VB, r + lv - 2)
            t = 0 if t < DB + 1 else t
        out[t] += F(1, 5 if lv <= DB else 4)
    return dict(out)


def elevator_up(lv):
    """dungeon_obj.py:587-595."""
    if lv <= DB:
        return {t: F(1, lv) for t in range(lv)}
    return {(0 if k == 0 else DB + k): F(1, lv - DB) for k in range(lv - DB)}


def elevator_down(lv):
    """dungeon_obj.py:598-614.  DL15 and V5: straight to HELL."""
    bottom = DB if lv <= DB else VB
    return {} if lv == bottom else {lv + k: F(1, bottom - lv) for k in range(1, bottom - lv + 1)}


def pit_fall(dex, weight):
    """Chance per turn spent on a pit square of falling: dungeon_obj.py:542-545."""
    t = 9 * dex - weight
    p1 = F(max(0, min(70, 70 - t)), 70)
    return F(81, 101) * (p1 + (1 - p1) * F(4, 101))


def time_warp():
    """Mobuls moved by one scroll: scroll.py:207-221 (cdiv truncates toward zero)."""
    out = Counter()
    for r in range(1, 1001):
        v = r - 850
        i = abs(v) // 100 * (1 if v >= 0 else -1) or 1
        out[i] += F(1, 1000)
    return dict(out)


def maps():
    rows = open(UMAPS).read().split("\n")
    return [rows[m * (MAXY + 1):m * (MAXY + 1) + MAXY] for m in range(20)]   # rund(20): map 20 is never used


def cure_square(m):
    return next((x, y) for y, row in enumerate(m) for x, ch in enumerate(row) if ch == "!")


def match(screen_rows):
    """Score each canned map against a screen dump: (mismatches, matches, index), best first."""
    res = []
    for i, m in enumerate(maps()):
        good = bad = 0
        for y, row in enumerate(screen_rows[:MAXY]):
            for x, ch in enumerate(row[:MAXX]):
                if ch == "#":
                    good, bad = (good + 1, bad) if m[y][x] == "#" else (good, bad + 1)
        res.append((bad, -good, i))
    return sorted(res)


def fmt(d):
    return ", ".join("%s %d%%" % (name(k), round(float(v) * 100)) for k, v in sorted(d.items()))


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "odds"
    if cmd == "odds":
        for lv in (1, 2, 3, 13, 14, 15, 16, 17, 18, 19, 20):
            print("teleport from %-4s -> %s" % (name(lv), fmt(teleport(lv))))
        for lv in (17, 18, 19):
            print("elevator up from %s -> %s" % (name(lv), fmt(elevator_up(lv))))
        dex, w = (int(argv[2]), int(argv[3])) if len(argv) > 3 else (14, 10)
        print("pit fall per turn on the pit, DEX %d weight %d: %.1f%%" % (dex, w, 100 * float(pit_fall(dex, w))))
        print("time warp (mobuls): " + ", ".join("%+d %.0f%%" % (k, 100 * float(v)) for k, v in sorted(time_warp().items())))
    elif cmd == "cure":
        for i, m in enumerate(maps()):
            print("map %2d  cure/Lucifer at x=%d y=%d" % ((i,) + cure_square(m)))
    elif cmd == "match":
        ms = maps()
        for bad, good, i in match(open(argv[2]).read().split("\n"))[:3]:
            print("map %2d  wall mismatches %d  matches %d  cure at %s" % (i, bad, -good, cure_square(ms[i])))
    elif cmd == "test":
        assert teleport(16) == {0: F(1, 4), 16: F(1, 4), 17: F(1, 4), 18: F(1, 4)}
        assert teleport(20) == {19: F(1, 4), 20: F(3, 4)} and teleport(1)[0] == F(2, 5)
        assert elevator_up(17) == {0: F(1, 2), 16: F(1, 2)} and elevator_down(20) == {}
        assert pit_fall(14, 10) == F(81, 101) * F(4, 101) and pit_fall(14, 126) == F(81, 101)
        tw = time_warp()
        assert tw[1] == F(1, 4) and tw[-8] == F(1, 20) and sum(tw.values()) == 1
        ms = maps()
        assert len(ms) == 20 and all(len(m) == MAXY and sum(r.count("!") for r in m) == 1 for m in ms)
        assert match(ms[7])[0][2] == 7
        print("ok")
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv)

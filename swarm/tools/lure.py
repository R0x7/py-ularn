#!/usr/bin/env python3
"""Lucifer lure solver for the 20 canned V5 maps (pure search, no engine state is read).

  python3 swarm/tools/lure.py all [--doors] [--anywhere]             one line per map
  python3 swarm/tools/lure.py MAP [--doors] [--anywhere] [--block x,y ...]   start square and keys
  python3 swarm/tools/lure.py test                       self-check

Finds the fewest player actions that take the cure with Lucifer never getting a
swing, walking only (no walk-through-walls, no hold, no time stop).
  grab = cure in the pack (then leave by Z or a teleport scroll at once)
  away = cure in the pack AND Lucifer outside your window, where he stops for good
  hold = lure him off the square, read hold monsters / cast hld ('R' in the keys),
         walk to the cure while he stands still (he can be next to you, not on your path)

The model (monster.py:885-987, 1609-1679; checked against the engine by
swarm/mechanics/experiments/win-path/lure_solver_check.py):
  - Lucifer moves only when he is within 5 columns and 3 rows of you, one step a
    turn, after your action; walls do not stop him.  He takes the first of
    S, E, N, W, NE, NW, SE, SW that lowers max(|dx|,|dy|) by one.
  - If he is next to you when his turn comes he hits instead.  The search never
    allows that.
  - The pickup prompt comes before his move.
What the model leaves out: every other monster, objects on the floor (pits and
trap doors are death on V5), and stealth.  It is right when he is awake or no
stealth is running, and nothing else is awake nearby.  Use --block for squares
you must not step on.  Closed doors (D) count as walls unless --doors is given
(then they are taken as already open: opening one is a 5/11 roll a turn).
The start square is one outside his window with him still on the cure.  By
default it must lie in the largest region you can walk without entering his
window; --anywhere also allows sealed pockets (a teleport or a fall can land there).
Keys: hjkl yubn as in the game, '.' = rest one turn.
"""
import os
import sys
from collections import deque

MAXX, MAXY = 67, 17
UMAPS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pyularn", "data", "Umaps")
KEYS = {"h": (-1, 0), "j": (0, 1), "k": (0, -1), "l": (1, 0),
        "y": (-1, -1), "u": (1, -1), "b": (-1, 1), "n": (1, 1), ".": (0, 0)}
ORDER = [(0, 1), (1, 0), (0, -1), (-1, 0), (1, -1), (-1, -1), (1, 1), (-1, 1)]  # diroffx/diroffy 1..8


def load(i):
    rows = open(UMAPS).read().split("\n")[i * (MAXY + 1): i * (MAXY + 1) + MAXY]
    return [r.ljust(MAXX) for r in rows]


def in_window(p, l):
    return abs(p[0] - l[0]) <= 5 and abs(p[1] - l[1]) <= 3


def lucifer_step(p, l):
    """Lucifer's square after his turn, or None if he hits the player."""
    if not in_window(p, l):
        return l
    d = max(abs(p[0] - l[0]), abs(p[1] - l[1]))
    if d == 1:
        return None
    for ox, oy in ORDER:
        nx, ny = l[0] + ox, l[1] + oy
        if 1 <= nx <= MAXX - 2 and 1 <= ny <= MAXY - 2 and max(abs(p[0] - nx), abs(p[1] - ny)) == d - 1:
            return (nx, ny)
    return l


def solve(rows, doors=False, block=(), anywhere=False):
    """Return {'grab': (turns, start, keys, end, lucifer), 'away': ..., 'hold': ...}; a goal that cannot be met is absent."""
    P = next((r.index("!"), y) for y, r in enumerate(rows) if "!" in r)
    bad = "#" if doors else "#D"
    walk = {(x, y) for y in range(1, MAXY - 1) for x in range(1, MAXX - 1)
            if rows[y][x] not in bad and (x, y) not in block}
    prev, q, out, walks = {}, deque(), {}, {}

    def walk_to_cure(p, l):
        """Keys of the shortest walk from p to the cure with Lucifer frozen on l (cached per l)."""
        if l not in walks:
            back, wq = {P: ""}, deque([P])
            while wq:
                a = wq.popleft()
                for k, (dx, dy) in KEYS.items():
                    b = (a[0] - dx, a[1] - dy)
                    if b in walk and b != l and b not in back:
                        back[b] = k + back[a]
                        wq.append(b)
            walks[l] = back
        return walks[l].get(p)
    left, starts = {p for p in walk if not in_window(p, P)}, set()
    while left:  # regions of squares outside his window
        region, todo = set(), [left.pop()]
        while todo:
            a = todo.pop()
            region.add(a)
            for dx, dy in ORDER:
                b = (a[0] + dx, a[1] + dy)
                if b in left:
                    left.discard(b)
                    todo.append(b)
        starts = starts | region if anywhere else max(starts, region, key=len)
    for p in starts:
        prev[(p, P, 0)] = None
        q.append((p, P, 0))

    def trace(s):
        keys = ""
        while prev[s]:
            s, k = prev[s]
            keys = k + keys
        return s[0], keys

    while q:
        s = q.popleft()
        p, l, has = s
        if not has and l != P:
            w = walk_to_cure(p, l)
            if w is not None and len(w) <= 27:  # hold scroll = 30 turns; hld = rnd(10)+CL
                start, keys = trace(s)
                if "hold" not in out or len(keys) + 1 + len(w) < out["hold"][0]:
                    out["hold"] = (len(keys) + 1 + len(w), start, keys + "R" + w, P, l)
        for k, (dx, dy) in KEYS.items():
            p2 = (p[0] + dx, p[1] + dy)
            if p2 not in walk or p2 == l:
                continue
            has2 = 1 if (has or p2 == P) else 0
            l2 = lucifer_step(p2, l)
            if l2 is None:
                continue
            s2 = (p2, l2, has2)
            if s2 in prev:
                continue
            prev[s2] = (s, k)
            q.append(s2)
            for goal, ok in (("grab", has2), ("away", has2 and not in_window(p2, l2))):
                if ok and goal not in out:
                    start, keys = trace(s2)
                    out[goal] = (len(keys), start, keys, p2, l2)
    return out


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return
    doors, anywhere = "--doors" in argv, "--anywhere" in argv
    block = set()
    if "--block" in argv:
        block = {tuple(int(v) for v in a.split(",")) for a in argv[argv.index("--block") + 1:] if "," in a}
    if argv[0] == "test":
        assert lucifer_step((10, 5), (5, 5)) == (6, 5) and lucifer_step((10, 9), (5, 5)) == (5, 5)
        assert lucifer_step((8, 8), (5, 5)) == (6, 6) and lucifer_step((6, 5), (5, 5)) is None
        r = solve(load(10))
        assert r["grab"][0] == 11 and r["away"][0] == 25 and len(r["grab"][2]) == 11
        assert set(solve(load(11), doors=True)) == {"hold"}  # 2-row vault: he cannot be walked round
        print("ok")
        return
    if argv[0] == "all":
        print("map  cure     grab  away  hold   (turns from the last square outside his window)")
        for i in range(20):
            rows = load(i)
            P = next((r.index("!"), y) for y, r in enumerate(rows) if "!" in r)
            r = solve(rows, doors, anywhere=anywhere)
            print("%3d  %-8s %4s  %4s  %4s" % ((i, "%d,%d" % P) + tuple(r[g][0] if g in r else "-"
                                                                       for g in ("grab", "away", "hold"))))
        return
    r = solve(load(int(argv[0])), doors, block, anywhere)
    for goal in ("grab", "away", "hold"):
        if goal in r:
            n, start, keys, end, luc = r[goal]
            print("%s: %d turns, start at x=%d y=%d, keys %s, you end at %s, Lucifer at %s" %
                  (goal, n, start[0], start[1], keys, end, luc))
        else:
            print("%s: no walking solution without a hit" % goal)


if __name__ == "__main__":
    main(sys.argv[1:])

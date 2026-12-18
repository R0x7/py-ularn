#!/usr/bin/env python3
"""Hazard calculator and run planner for pyularn (rules from the source; no game is run).

  python3 swarm/tools/hazards.py monsters [LEVEL]   every monster: level, AC, HP, blow, INT, exp,
                                                    special attack, the AC that mutes it, where it
                                                    is generated.  With LEVEL (1-15 dungeon,
                                                    16-20 = V1-V5): only what that level makes
  python3 swarm/tools/hazards.py fall HP [LEVEL]    chance that a pit / trap door / shaft slip /
                                                    chest / arrow kills at that HP
  python3 swarm/tools/hazards.py runs FILE X0 Y0 X1 Y1 [OK]
                                                    keys from (X0,Y0) to (X1,Y1) that get the
                                                    fewest squares checked for a hidden trap:
                                                    capital = a run that ends against a wall (no
                                                    square checked), small = one checked step
  python3 swarm/tools/hazards.py test               self-check

FILE for `runs` is 17 map rows of 67 characters (a screen dump or a Umaps map): '#' wall,
' ' or '.' or '@' floor, anything else an object or monster: never entered, except the goal
and the glyphs listed in OK (objects you accept to stop on, e.g. '*' gold: answer their prompt).
The first row of FILE is map row y=0.  A closed door counts as an object: plan to it, open it,
plan on from it.  Runs are straight; a monster that wakes and hits you
stops one early, so read the position after every key.
See swarm/mechanics/hazards.md for the rules behind every number.
"""
import heapq
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
os.environ.setdefault("USER", "agent")
from pyularn import monster as M  # noqa: E402  (the monster table only)

MAXX, MAXY = 67, 17
# special attack number -> (name, largest damage before AC or 0)   monster.py:461-624
SPECIAL = {0: ("-", 0), 1: ("rust armour", 0), 2: ("fire 9-23", 23), 3: ("fire 26-45", 45),
           4: ("sting STR-1", 0), 5: ("cold 19-33", 33), 6: ("drain level", 0),
           7: ("gusher 26-40", 40), 8: ("steal gold", 0), 9: ("disenchant -3", 0),
           10: ("tail 1-25", 25), 11: ("confuse", 0), 12: ("any of ten", 45),
           13: ("psionics 31-45", 45), 14: ("steal item", 0), 15: ("bite 6-15", 15),
           16: ("bite 11-25", 25)}
KEYS = {(0, 1): "J", (1, 0): "L", (0, -1): "K", (-1, 0): "H",
        (1, -1): "U", (-1, -1): "Y", (1, 1): "N", (-1, 1): "B"}


def blow(m):
    """(min, max) of dam + rnd(dam) + level before AC: monster.py:1435-1436."""
    return m.damage + 1 + m.level, m.damage + max(m.damage, 1) + m.level


def mute_ac(m, hard=0):
    """AC from which the special attack is tried only 1 time in AC: monster.py:1468."""
    return blow(m)[1] + hard + 9 if m.attack else 0


def made_by(lev):
    """Ids makemonst(lev) returns (monster.py:1498-1528); a dungeon level adds 9% lemmings."""
    lev = min(max(lev, 1), 12)
    lo = 1 if lev < 5 else M.monstlevel[lev - 4] + 1
    return [i for i in range(lo, M.monstlevel[lev - 1] + 1) if i != M.WATERLORD]


def where(i):
    """Dungeon levels whose own makemonst(level) can return monster i."""
    levs = [lv for lv in range(1, 21) if i in made_by(lv)]
    if not levs:
        return {47: "fountain wash", 64: "V1-V5, DL15 eye", 65: "V5 cure"}.get(i, "DL11-15")
    lo, hi = levs[0], levs[-1]
    return "DL%d-%s" % (lo, "V5" if hi == 20 else hi)


def monsters(level=None):
    ids = range(1, M.MONST_COUNT) if level is None else made_by(level)
    out = ["%-19s %2s %4s %5s %7s %3s %7s  %-15s %4s  %s" % (
        "name", "lv", "AC", "HP", "blow", "INT", "exp", "special", "mute", "made on")]
    for i in ids:
        m = M.monster[i]
        lo, hi = blow(m)
        fl = "".join(ch for ch, f in (("s", M.FL_SLOW), ("f", M.FL_FLY), ("i", M.FL_INFRAVIS),
                                      ("u", M.FL_UNDEAD), ("p", M.FL_SPIRIT)) if m.flags & f)
        out.append("%-19s %2d %4d %5d %3d-%-3d %3d %7d  %-15s %4s  %s %s" % (
            m.name, m.level, m.armorclass, m.hitpoints, lo, hi, m.intelligence, m.experience,
            SPECIAL[m.attack][0], mute_ac(m) or "-", where(i), fl))
    if level is not None:
        extra = {11: "1", 12: "2", 13: "3", 14: "4", 15: "5"}.get(level)
        if extra:
            out.append("plus %s demon lord(s) I-VII%s" % (extra, ", a prince on the Eye" if level == 15 else ""))
        if level > 15:
            out.append("plus %d demon prince(s)%s" % (level - 15, ", Lucifer on the cure" if level == 20 else ""))
        out.append("first visit: rnd(12)+2+level/2 of these; every revisit level/2+1 more; "
                   "one more every %d turns" % (120 - 4 * level))
    out.append("flags: s slow (moves on even turns)  f flies (ignores pits)  i sees invisible  "
               "u undead  p spirit")
    return "\n".join(out)


def die(n, hp):
    """Chance that rnd(n) >= hp (losehp kills at HP <= 0: player.py:762-773)."""
    return F(max(0, n - hp + 1), n) if hp <= n else F(0)


def falls(hp, level):
    """Death odds at this HP: {cause: chance}.  Sources in hazards.md section 3."""
    out = {
        "pit, per fall (dungeon_obj.py:555-566)": F(82, 101) * die(3 * level + 3, hp),
        "trap door, per fall (object.py:711)": die(5 + level, hp),
        "arrow trap, per hit (object.py:674)": F(sum(1 for r in range(1, 11) if r + level >= hp), 10),
        "chest explodes, per open try (object.py:231-240)": F(39, 101) * die(10, hp),
        "shaft slip going down, 31-50 (object.py:615)": F(sum(1 for r in range(1, 21) if 30 + r >= hp), 20),
        "shaft slip going up, 16-35 (object.py:642)": F(sum(1 for r in range(1, 21) if 15 + r >= hp), 20),
        "door shock, a 7/8 door's failed open (dungeon_obj.py:149)": die(20, hp),
    }
    if level in (15, 20):
        out["pit, per fall (dungeon_obj.py:555-566)"] = F(1)
        out["trap door, per fall (object.py:711)"] = F(1)
    return out


def runs(rows, start, goal, ok=""):
    """Route from start to goal as a list of (key, (x, y)), or None: fewest squares that get
    checked for a trap, then fewest keys.

    A run, capital key (action.py:128-142), steps until the next square is a wall: it then
    stops with no turn spent on its last square, so nothing on the way or at the end is
    looked at.  If the next square is an object the run stops ON it, so runs are never
    aimed at one, except at the goal.  A small key is one ordinary step: that square is
    checked once (object.py:282, a hidden trap fires 5 times in 17).  Glyphs in `ok` are
    objects you accept to stand on (gold, an item to ignore): a run may stop on one and a
    step may enter one, with no trap check, since a square holds one object.
    """
    def kind(x, y):
        if not (0 <= x < MAXX and 0 <= y < MAXY) or y >= len(rows) or x >= len(rows[y]):
            return "#"
        ch = rows[y][x]
        if ch == "#":
            return "#"
        if ch in " .@" or (x, y) == start:
            return " "
        return "k" if ch in ok or (x, y) == goal else "o"

    def run(x, y, dx, dy):
        n = 0
        while True:
            k = kind(x + dx, y + dy)
            if k == "k":
                return (x + dx, y + dy)
            if k == "#":
                return (x, y) if n else None
            if k == "o":
                return None            # would stop on an object or hit a monster
            x, y, n = x + dx, y + dy, n + 1

    heap, seen = [((0, 0), start, [])], set()
    while heap:
        (checks, keys), pos, path = heapq.heappop(heap)
        if pos == goal:
            return path
        if pos in seen:
            continue
        seen.add(pos)
        for d, key in KEYS.items():
            end = run(pos[0], pos[1], d[0], d[1])
            if end and end not in seen:
                heapq.heappush(heap, ((checks, keys + 1), end, path + [(key, end)]))
            nxt = (pos[0] + d[0], pos[1] + d[1])
            if nxt not in seen and kind(*nxt) in " k":
                heapq.heappush(heap, ((checks + (kind(*nxt) == " "), keys + 1), nxt,
                                      path + [(key.lower(), nxt)]))
    return None


def main(argv):
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "monsters":
        print(monsters(int(argv[2]) if len(argv) > 2 else None))
    elif cmd == "fall":
        hp, level = int(argv[2]), int(argv[3]) if len(argv) > 3 else 18
        for k, v in falls(hp, level).items():
            print("%5.1f%%  %s" % (100 * float(v), k))
    elif cmd == "runs":
        rows = open(argv[2]).read().split("\n")
        path = runs(rows, (int(argv[3]), int(argv[4])), (int(argv[5]), int(argv[6])),
                    argv[7] if len(argv) > 7 else "")
        if path is None:
            print("no route")
        else:
            print("".join(k for k, _ in path))
            print(" ".join("%s>%d,%d" % (k, x, y) for k, (x, y) in path))
            floor = sum(1 for k, (x, y) in path if k.islower() and rows[y][x] in " .@")
            print("%d keys, %d floor squares checked for traps" % (len(path), floor))
    elif cmd == "test":
        assert blow(M.monster[M.REDDRAGON]) == (24, 36) and mute_ac(M.monster[M.NYMPH]) == 13
        assert made_by(16) == list(range(48, 57)) and made_by(1) == [1, 2, 3, 4, 5]
        assert where(M.NYMPH) == "DL3-5" and where(M.REDDRAGON) == "DL12-V5"
        assert die(57, 12) == F(46, 57) and falls(12, 20)["trap door, per fall (object.py:711)"] == 1
        rows = ["#" * 12, "#@     #  !#", "# #### #   #", "#      #####", "#" * 12]
        assert runs(rows, (1, 1), (6, 1)) == [("L", (6, 1))]
        assert [k for k, _ in runs(rows, (1, 1), (6, 3))] == ["J", "L"]
        assert runs(rows, (8, 1), (10, 1)) == [("L", (10, 1))]       # stops on the goal object
        assert [k for k, _ in runs(rows, (1, 1), (3, 1))] == ["l", "l"]   # no wall to stop against
        rows[1] = "#@  *  #  !#"
        assert [k for k, _ in runs(rows, (1, 1), (6, 1))] == ["J", "L", "K"]       # round the object
        assert runs(rows, (1, 1), (6, 1), "*") == [("L", (4, 1)), ("L", (6, 1))]   # or stop on it
        print("ok")
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv)

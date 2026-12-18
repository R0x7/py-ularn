#!/usr/bin/env python3
"""Level-generation helper for pyularn.  See swarm/mechanics/dungeon-generation.md.

  python3 swarm/tools/levelgen.py maps
        the 20 canned maps of pyularn/data/Umaps: cure and Eye squares, doors,
        sleeper ('.') and loot ('-') squares, and how big the door-free area round
        the cure/Eye is (small = a closet behind doors).
  python3 swarm/tools/levelgen.py show N
        map N with rulers.
  python3 swarm/tools/levelgen.py near X Y
        the maps whose cure (and Eye) lies nearest to X,Y: which V5 to steer for
        when a pit or trap door at X,Y on V4 is your way down.  First line: straight
        distance (through walls); second line: steps and doors on foot from the
        square you land on.
  python3 swarm/tools/levelgen.py scout NAME [--at N] [--keys KEYS] [--calls 40]
        LEGAL (keys only, reads only what the player sees): plays a throw-away
        copy of lab game NAME (its first N actions), presses KEYS (for example
        the keys that take the stairs), then explores until nothing is left, the
        level changes or the copy dies.  Prints the map it learned, every object
        with its square, and the canned map it matches.  The real game is not
        touched: a level is frozen when it is first entered, so everything
        printed is true in the real game if it is at (or after) the same action.
  python3 swarm/tools/levelgen.py stats LEVEL [N] [SEED] [DIFFICULTY]
        RESEARCH ONLY (calls the engine's generator and reads its state; never
        part of a counted game): N generations of level LEVEL (1-15, 16-20 =
        V1-V5), with what they hold and how far things are from the arrival.
  python3 swarm/tools/levelgen.py test
"""
import os
import sys
import heapq
from collections import Counter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, ROOT)
os.environ.setdefault("USER", "agent")
MAXX, MAXY = 67, 17
UMAPS = os.path.join(ROOT, "pyularn", "data", "Umaps")
N8 = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy]


def maps():
    rows = open(UMAPS).read().split("\n")
    return [rows[m * (MAXY + 1):m * (MAXY + 1) + MAXY] for m in range(20)]   # rund(20): map 20 is never used


def find(m, ch):
    return [(x, y) for y, row in enumerate(m) for x, c in enumerate(row) if c == ch]


def bfs(start, wall, door=lambda x, y: False, door_cost=1):
    """{square: (steps, doors crossed)} of the cheapest route over 8 directions;
    a door costs door_cost extra steps (a big number: fewest doors first)."""
    best = {start: (0, 0, 0)}
    heap = [(0, 0, 0, start)]
    while heap:
        cost, s, d, (x, y) = heapq.heappop(heap)
        if best[(x, y)][0] < cost:
            continue
        for dx, dy in N8:
            c = (x + dx, y + dy)
            if not (0 <= c[0] < MAXX and 0 <= c[1] < MAXY) or wall(*c):
                continue
            k = door(*c)
            new = (cost + 1 + door_cost * k, s + 1, d + k)
            if c not in best or new < best[c]:
                best[c] = new
                heapq.heappush(heap, new + (c,))
    return {c: v[1:] for c, v in best.items()}


def area(m, sq):
    """Squares you can walk to from sq on map m without opening a door."""
    return len(bfs(sq, lambda x, y: m[y][x] in "#D"))


def cmd_maps():
    print("'area' = squares joined to it with no door between (of ~600 open squares): 3 = a closet")
    print("map  cure(V5)  area   Eye(DL15)  area    D   .   -   row 1 (x=1..20)")
    for i, m in enumerate(maps()):
        cure, eye = find(m, "!")[0], find(m, "~")[0]
        print("%3d  %-9s %4d   %-9s %4d   %3d %3d %3d   %s" % (
            i, "%d,%d" % cure, area(m, cure), "%d,%d" % eye, area(m, eye),
            len(find(m, "D")), len(find(m, ".")), len(find(m, "-")), m[1][1:21].replace(" ", "_")))


def cmd_show(n):
    print("    " + "".join(str(x // 10) for x in range(MAXX)))
    print("    " + "".join(str(x % 10) for x in range(MAXX)))
    for y, row in enumerate(maps()[n]):
        print("%2d  %s" % (y, row))


# ---------------------------------------------------------------- scout (legal)

def cmd_scout(name, at=None, keys=None, calls=40):
    import shutil
    import tempfile
    lab = os.path.join(os.path.abspath(os.environ.get("PYULARN_LAB", "labs")), name)
    with open(os.path.join(lab, "log.jsonl"), encoding="utf-8") as f:
        lines = [ln if ln.endswith("\n") else ln + "\n" for ln in f if ln.strip()]
    tmp = tempfile.mkdtemp(prefix="scout-")
    try:
        os.environ["PYULARN_LAB"] = tmp
        os.makedirs(os.path.join(tmp, "t"))
        with open(os.path.join(tmp, "t", "log.jsonl"), "w", encoding="utf-8") as f:
            f.write("".join(lines if at is None else lines[:1 + at]))
        from pyularn.lab import Local
        from pyularn.kit import nav
        g = Local("t")
        if keys:
            g.keys(keys, stop_when_hurt=False)
        b = g.brief()
        level, turn0, why = b["level"], b["turn"], "calls used up"
        print("scouting level %s from x=%s y=%s at turn %s" % (level, b["x"], b["y"], turn0))
        for _ in range(calls):
            before = (b["turn"], b["x"], b["y"])
            r = g.call("explore", ignore_monsters=True, max_steps=2000)
            b = r["brief"]
            result = (r.get("report") or {}).get("result") or r.get("note") or ""
            if b.get("outcome") or b["level"] != level or result == "explored":
                why = "dead/over" if b.get("outcome") else "level changed" if b["level"] != level else "explored"
                break
            if (b["input"] or {}).get("kind") not in (None, "command"):
                g.keys("<esc>", stop_when_hurt=False)       # a question: refuse it and go on
                b = g.brief()
            if (b["turn"], b["x"], b["y"]) == before:
                why = "stuck: %s" % str(result)[:80]
                break
        st = g.request(op="state")["state"]
        print("stopped: %s after %d turns, hp %s" % (why, b["turn"] - turn0, b.get("hp")))
        if st["dungeon_level"] == level:
            print("    " + "".join(str(x % 10) for x in range(MAXX)))
            for y, row in enumerate(st["map"]):
                print("%2d  %s" % (y, row))
            for o in sorted(st["objects"], key=lambda o: (o["name"], o["x"], o["y"])):
                print("  %-40s x=%-2d y=%d" % (o["name"], o["x"], o["y"]))
            u = nav.umap(g)
            print("canned map: %s %s" % (u["why"], [(m["index"], "cure", m["cure"], "eye", m["eye"]) for m in u["maps"]][:3]))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


# ------------------------------------------------------------ stats (research)

def cmd_stats(level, n=500, seed=1, hard=0):
    from tests.harness import HeadlessGame
    from pyularn import dungeon, player, itm, monster, header
    g = HeadlessGame(seed=seed)
    g.send("e")
    for k in ("\r", " ", "\r", "\033"):
        if "@" in g.screen and "LV:" in g.screen:
            break
        g.send(k)
    player.c[player.HARDGAME] = hard
    info = {}
    real_canned, real_troom = dungeon.cannedlevel, dungeon.troom
    dungeon.cannedlevel = lambda lev: info.__setitem__("canned", real_canned(lev)) or info["canned"]
    dungeon.troom = lambda *a: (info.__setitem__("rooms", info["rooms"] + 1), real_troom(*a))[1]
    once = "ELVUP ELVDOWN PAD LAMP WAND DRAGSLAY NEGATE CUBEUNDEAD DEVICE TALISMAN HAND ORB ELVEN SLASH BESSMANN SLAY VORPAL STAFF LIFE_PRESERVER"
    names = {getattr(itm, k): k for k in dir(itm) if k.startswith("O") and isinstance(getattr(itm, k), int)}
    tot, per = Counter(), {1: Counter(), -1: Counter()}
    has = {1: Counter(), -1: Counter()}
    dists = {1: {}, -1: {}}
    for _ in range(n):
        for f in once.split():
            player.c[getattr(player, f)] = 0
        info.update(canned=-1, rooms=0)
        dungeon.beenhere[level] = 0
        dungeon.level = level
        player.playerx, player.playery = header.rnd(MAXX - 2), header.rnd(MAXY - 2)
        dungeon.newcavelevel(level)
        kind = info["canned"]
        tot[kind] += 1
        item, mit = dungeon.item, dungeon.mitem
        where = {}
        for x in range(MAXX):
            for y in range(MAXY):
                if item[x][y] not in (itm.ONOTHING, itm.OWALL):
                    where.setdefault(names[item[x][y]], []).append((x, y))
        mons = [mit[x][y].mon for x in range(MAXX) for y in range(MAXY) if mit[x][y].mon]
        c = per[kind]
        for k, v in where.items():
            c[k] += len(v)
            has[kind][k] += 1
        c["monsters"] += len(mons)
        c["treasure rooms"] += info["rooms"]
        has[kind]["treasure rooms"] += info["rooms"] > 0
        # arrival: DL1 the entry square; by stairs the up stairs; else where positionplayer put us
        start = (player.playerx, player.playery)                 # shaft, pit, trap door, DL14 stairs
        if level == 1 or 2 <= level <= 14 or level == 17:
            start = (33, 15) if level == 1 else where["OSTAIRSUP"][0]
        for k, arg in (("cure", 21), ("OLARNEYE", None)):
            sq = [s for s in where.get("OPOTION" if arg else k, []) if not arg or dungeon.iarg[s[0]][s[1]] == arg]
            where[k] = sq if arg else where.get(k, [])
        d = bfs(start, lambda x, y: item[x][y] == itm.OWALL, lambda x, y: item[x][y] == itm.OCLOSEDDOOR)
        for target in ("OALTAR", "OSTAIRSDOWN", "OSTAIRSUP", "OPIT", "OIVTRAPDOOR", "OVOLUP", "OCHEST", "cure", "OLARNEYE"):
            got = [d[s] for s in where.get(target, []) if s in d]
            if where.get(target):
                rec = dists[kind].setdefault(target, [])
                rec.append(min(got) if got else None)
    dungeon.cannedlevel, dungeon.troom = real_canned, real_troom
    g.close()
    print("level %d, %d generations, difficulty %d: canned %.1f%%" % (level, n, hard, 100.0 * tot[1] / n))
    for kind, label in ((1, "CANNED"), (-1, "MAZE")):
        if not tot[kind]:
            continue
        print("%s (%d)" % (label, tot[kind]))
        for k in sorted(per[kind]):
            print("  %-16s mean %5.2f   on %5.1f%% of levels" % (
                k, per[kind][k] / tot[kind], 100.0 * has[kind][k] / tot[kind] if k != "monsters" else 100))
        for target, rec in sorted(dists[kind].items()):
            ok = sorted(r for r in rec if r)
            free = [r[0] for r in ok if r[1] == 0]
            print("  arrival -> nearest %-12s median %3d steps (10%%: %d, 90%%: %d); behind a door %.0f%%; "
                  "of ALL such levels, one within 10/20/30 steps and no door: %.0f%% %.0f%% %.0f%%" % (
                      target, ok[len(ok) // 2][0], ok[len(ok) // 10][0], ok[len(ok) * 9 // 10][0],
                      100.0 * (len(ok) - len(free)) / len(rec),
                      *[100.0 * sum(f <= k for f in free) / tot[kind] for k in (10, 20, 30)]))


def cmd_near(x, y):
    """Canned maps by distance (in steps through walls) from x,y to the cure and to the Eye."""
    for what, ch in (("cure (V5)", "!"), ("Eye (DL15)", "~")):
        rows = sorted((max(abs(sq[0] - x), abs(sq[1] - y)), i, sq) for i, m in enumerate(maps()) for sq in find(m, ch))
        print("%s nearest to %d,%d: %s" % (what, x, y, "  ".join("map %d at %d,%d (%d)" % (i, sx, sy, d) for d, i, (sx, sy) in rows[:6])))
        print("  by WALKING from where you land: %s" % "  ".join(
            "map %d (%s steps, %s doors, land %d,%d)" % (i, s, d, lx, ly) for s, d, i, (lx, ly) in sorted(walk(x, y, ch))[:6]))


def walk(x, y, ch):
    """[(steps, doors, map, landing)]: the walk to glyph ch on each map after a fall or teleport to x,y.
    Landing = positionplayer's choice (player.py:830): the nearest ' ' square by straight distance, lowest x
    then y ('.' squares hold sleepers and '-' squares items on DL15/V5; random objects are not known here)."""
    out = []
    for i, m in enumerate(maps()):
        land = min((((x - lx) ** 2 + (y - ly) ** 2), lx, ly) for lx in range(MAXX) for ly in range(MAXY) if m[ly][lx] == " ")[1:]
        d = bfs(land, lambda a, b: m[b][a] == "#", lambda a, b: m[b][a] == "D")
        out.append(d.get(find(m, ch)[0], (999, 99)) + (i, land))
    return out


def main(argv):
    cmd = argv[1] if len(argv) > 1 else ""
    if cmd == "maps":
        cmd_maps()
    elif cmd == "show":
        cmd_show(int(argv[2]))
    elif cmd == "near":
        cmd_near(int(argv[2]), int(argv[3]))
    elif cmd == "scout":
        import argparse
        ap = argparse.ArgumentParser()
        ap.add_argument("name")
        ap.add_argument("--at", type=int)
        ap.add_argument("--keys")
        ap.add_argument("--calls", type=int, default=40)
        a = ap.parse_args(argv[2:])
        cmd_scout(a.name, a.at, a.keys, a.calls)
    elif cmd == "stats":
        cmd_stats(int(argv[2]), *[int(v) for v in argv[3:6]])
    elif cmd == "test":
        ms = maps()
        assert len(ms) == 20 and all(len(m) == MAXY and len(r) == MAXX for m in ms for r in m)
        assert all(len(find(m, "!")) == 1 and len(find(m, "~")) == 1 for m in ms)
        assert find(ms[0], "!") == [(64, 9)] and find(ms[4], "~") == [(32, 15)]
        assert all(m[15][33] != "#" for m in ms)                 # the DL1 entry square is open on every map
        assert area(ms[10], find(ms[10], "!")[0]) > 500 and area(ms[0], find(ms[0], "!")[0]) < 20
        grid = ["#####", "#  D#", "#####"]
        d = bfs((1, 1), lambda x, y: grid[y][x] == "#", lambda x, y: grid[y][x] == "D")
        assert d[(3, 1)] == (2, 1) and (4, 1) not in d
        assert min(walk(33, 9, "!")) == (2, 0, 3, (34, 10))      # from 33,9 map 3 is best: land at 34,10, 2 steps, no door
        assert walk(37, 7, "!")[4][:2] == (999, 99)              # map 4: 36-38,7-8 is a sealed pocket
        print("ok")
    else:
        print(__doc__)


if __name__ == "__main__":
    main(sys.argv)

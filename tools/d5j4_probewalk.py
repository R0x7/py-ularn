"""Volcano walker that never steps onto an unprobed floor square (the d5 floor rule).

    python tools/d5j4_probewalk.py GAME X Y --visited FILE [--maxsteps N] [--unknown] [--spell web]
    python tools/d5j4_probewalk.py GAME --mark --visited FILE      # just record the square you stand on

Invisible sleeping demon princes lie on volcano floor; one bump at d5 kills. Before each step
onto a square you have never stood on (per level, kept in FILE as JSON {level: [[x,y],...]}),
this casts a 1-SP directional probe (`web` by default; `sle`/`ply`/`tel` also work) at it and
steps only on "There wasn't anything there!". Squares already stood on are walked without a cast.
Plans a BFS each step with tools/ustep.path over known cells (--unknown: unseen cells too),
around visible monsters, altars, traps, pits, doors, elevators.
STOPS (exit 2): the probe finds something, a visible monster on the next square, SP 0 when a probe
is needed, any HP loss, a prompt, a step that did not move, a level change, no path,
an attack/demon message. Exit 0 on arrival.
Uses only get_state and normal keys (the cast goes through ugame.cast, direction only when asked).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402
import ustep  # noqa: E402


def load(f):
    try:
        return json.load(open(f))
    except (OSError, ValueError):
        return {}


def save(f, v):
    json.dump(v, open(f, "w"))


def main(a):
    g = a[0]
    vf = a[a.index("--visited") + 1]
    spell = a[a.index("--spell") + 1] if "--spell" in a else "web"
    maxsteps = int(a[a.index("--maxsteps") + 1]) if "--maxsteps" in a else 200
    vis = load(vf)
    s = ustep.state(g)
    lvl = str(s["dungeon_level"])
    seen = {tuple(p) for p in vis.get(lvl, [])}
    pos = (s["position"]["x"], s["position"]["y"])
    seen.add(pos)
    vis[lvl] = sorted(seen)
    save(vf, vis)
    if "--mark" in a:
        print("marked", pos, len(seen), "squares on", lvl)
        return 0
    goal = (int(a[1]), int(a[2]))
    for _ in range(maxsteps):
        s = ustep.state(g)
        pos = (s["position"]["x"], s["position"]["y"])
        if pos == goal:
            print("arrived", pos)
            return 0
        if str(s["dungeon_level"]) != lvl:
            print("level changed"); return 2
        if s["input"]["kind"] != "command":
            print("prompt", s["messages"][-2:]); return 2
        keys = ustep.path(s, goal, unknown="--unknown" in a)
        if not keys:
            print("no path from", pos); return 2
        k = keys[0]
        d = ustep.DELTA[k]
        n = (pos[0] + d[0], pos[1] + d[1])
        if any((m["x"], m["y"]) == n for m in s["monsters"]):
            print("monster on next square", n, [m["name"] for m in s["monsters"] if (m["x"], m["y"]) == n]); return 2
        hp = s["stats"]["hp"]
        if n not in seen:
            for _try in range(3):
                if s["stats"]["spells"] < 1:
                    print("no SP to probe", n); return 2
                out = ugame.cast(g, spell, k)
                s = ustep.state(g)
                last = " ".join(s["messages"][-2:])
                if "didn't work" in last and "wasn't" not in last:
                    continue
                break
            if "There wasn't anything there!" not in last:
                print("PROBE FOUND SOMETHING at", n, s["messages"][-3:]); return 2
            if s["stats"]["hp"] < hp or s["input"]["kind"] != "command":
                print("hurt/prompt after probe", s["messages"][-3:]); return 2
        r = ustep.walk(g, k)
        s = ustep.state(g)
        now = (s["position"]["x"], s["position"]["y"])
        if r != "done" or now != n:
            print(r); return 2
        seen.add(now)
        vis[lvl] = sorted(seen)
        save(vf, vis)
    print("max steps")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

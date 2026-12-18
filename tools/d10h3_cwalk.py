"""Careful goal walker for low-HP dungeon play: one key per call, re-plan each step.

    python tools/d10h3_cwalk.py GAME X Y [--near N] [--max STEPS] [--statue] [--take] [--minhp H]

BFS over known squares (tools/ustep.path rules: walls, closed doors, altars, traps, fountains,
statues, thrones avoided; --statue lets the route cross statues, which are walkable).
STOPS (exit 2) BEFORE stepping when a non-lemming monster is within --near (default 2) squares,
and AFTER any HP drop (with --minhp H: only a drop that leaves HP below H), a step that did not move, a level change, or a prompt other than an item
prompt (item prompts are answered 't' with --take, else 'i'). Exit 0 on arrival.
Why (d10, coordinator tip after 12007): a get_state between keys acknowledges the bridge's HP
guard, so the loop itself must break on HP loss or a monster within 2. Uses only get_state/send_keys.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402
import ustep  # noqa: E402


def st(g):
    t = ugame.request(g, "get_state", {})["text"]
    return json.loads(t[t.index("{"):])


def main(a):
    g, gx, gy = a[0], int(a[1]), int(a[2])
    near = int(a[a.index("--near") + 1]) if "--near" in a else 2
    mx = int(a[a.index("--max") + 1]) if "--max" in a else 200
    take = "--take" in a
    minhp = int(a[a.index("--minhp") + 1]) if "--minhp" in a else 999  # stop on HP loss only below this
    if "--statue" in a:
        ustep.AVOID_WORDS = tuple(w for w in ustep.AVOID_WORDS if w != "statue")
    s = st(g)
    lvl = s["dungeon_level"]
    for _ in range(mx):
        x, y = s["position"]["x"], s["position"]["y"]
        if (x, y) == (gx, gy):
            print("arrived", x, y)
            return 0
        if s["input"]["kind"] != "command":
            print("prompt", s["messages"][-2:])
            return 2
        close = [(m["name"], m["x"], m["y"]) for m in s["monsters"]
                 if m["name"] != "lemming" and max(abs(m["x"] - x), abs(m["y"] - y)) <= near]
        if close:
            print("monster near", close, "at", x, y)
            return 2
        p = ustep.path(s, (gx, gy))
        if not p:
            print("no path from", x, y)
            return 2
        hp = s["stats"]["hp"]
        ugame.request(g, "send_keys", {"keys": p[0]})
        s2 = st(g)
        if s2["input"]["kind"] == "prompt" and any(w in " ".join(s2["messages"][-2:]) for w in ("take it", "(t)")):
            ugame.request(g, "send_keys", {"keys": "t" if take else "i"})
            s2 = st(g)
        nx, ny = s2["position"]["x"], s2["position"]["y"]
        if s2["stats"]["hp"] < hp and s2["stats"]["hp"] < minhp:
            print("HP drop", hp, "->", s2["stats"]["hp"], s2["messages"][-2:])
            return 2
        if s2["dungeon_level"] != lvl:
            print("level changed", s2["dungeon_level"])
            return 2
        if (nx, ny) == (x, y):
            print("did not move", s2["messages"][-2:])
            return 2
        s = s2
    print("max steps")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Explore a canned (Umaps) dungeon level without ever touching a closed door.

    python tools/cexplore.py GAME MAP [--steps N] [--near R] [--notake]

At max HP <= 20 a trapped canned-level door (shock rnd(20)) can kill, and the
`explore` skill opens doors by itself. This walks, one key per call, to the
nearest square that the canned map MAP (from tools/umatch.py) says is floor
and that you have not seen yet, planning with tools/cwalk.plan (walls, doors,
known altars/traps/pits are walls; lemmings are waited out). Unseen squares
behind a door are simply never targeted.
Items you step on are taken ('t') unless --notake (then ignored).
STOPS (exit 2): a non-lemming monster within R squares (default 3), any HP loss,
an unexpected prompt (altar, stairs...), a step that did not move.
Exit 0 when every reachable unseen floor square is seen (or N steps done).
Uses only get_state plus the game's own map file.
"""
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402
import umatch  # noqa: E402
from cwalk import KEYS, plan, state  # noqa: E402


def target(s, grid):
    """Nearest canned-floor square still unseen, by BFS through walkable squares."""
    start = (s["position"]["x"], s["position"]["y"])
    # altars/traps too: plan() treats them as walls, so a target behind one was "no path" (d5j5)
    doors = {(o["x"], o["y"]) for o in s["objects"]
             if any(w in o["name"].lower() for w in ("door", "altar", "trap", "pit", "teleport", "elevator", "throne"))}
    doors |= {(m["x"], m["y"]) for m in s["monsters"] if m["name"] != "lemming"}  # a sleeper in a 1-wide corridor made "no path"
    seen = {start}
    q = deque([start])
    while q:
        c = q.popleft()
        if s["map"][c[1]][c[0]] == " " and c != start:
            return c
        for d in KEYS:
            n = (c[0] + d[0], c[1] + d[1])
            if n in seen or not (0 <= n[0] < 67 and 0 <= n[1] < 17) or n in doors:
                continue
            known = s["map"][n[1]][n[0]]
            ch = grid[n[1]][n[0]] if known == " " else known
            if ch in "#D":
                continue
            seen.add(n)
            q.append(n)
    return None


def main(a):
    g, grid = a[0], umatch.load_maps()[int(a[1])]
    steps = int(a[a.index("--steps") + 1]) if "--steps" in a else 400
    near = int(a[a.index("--near") + 1]) if "--near" in a else 3
    waits = 0
    for _ in range(steps):
        s = state(g)
        if s["input"]["kind"] != "command":
            print("prompt", s["messages"][-2:])
            return 2
        bad = [m for m in s["monsters"] if m["name"] != "lemming" and m["distance"] <= near]
        if bad:
            print("monster near", [(m["name"], m["x"], m["y"], m["distance"]) for m in bad])
            return 2
        goal = target(s, grid)
        if not goal:
            print("explored", s["position"])
            return 0
        p = plan(s, goal, grid) or plan(s, goal, grid, False)
        if not p:
            print("no path to", goal)
            return 2
        x, y = s["position"]["x"], s["position"]["y"]
        d = [d for d, kk in KEYS.items() if kk == p[0]][0]
        want = (x + d[0], y + d[1])
        if any((m["x"], m["y"]) == want for m in s["monsters"]):
            waits += 1
            if waits > 6:
                print("lemming stuck at", want)
                return 2
            ugame.request(g, "send_keys", {"keys": "."})
            continue
        waits = 0
        hp = s["stats"]["hp"]
        ugame.request(g, "send_keys", {"keys": p[0]})
        s2 = state(g)
        now = (s2["position"]["x"], s2["position"]["y"])
        if s2["stats"]["hp"] < hp:
            print("hurt", s2["stats"]["hp"], s2["messages"][-3:])
            return 2
        if s2["input"]["kind"] != "command":
            ans = s2["input"].get("answers", [])
            if "s" in ans and "d" in ans and "t" not in ans:
                ugame.request(g, "send_keys", {"keys": "s"})  # stairs on the way: stay
            elif "t" in ans and "--notake" not in a:
                ugame.request(g, "send_keys", {"keys": "t"})
                print("took", state(g)["messages"][-1:])
            elif "i" in ans and "p" not in ans:  # item, fountain, throne...: ignore (never an altar)
                ugame.request(g, "send_keys", {"keys": "i"})
            else:
                print("prompt at", now, s2["messages"][-2:])
                return 2
        if now != want:
            print("did not move to", want, s2["messages"][-2:])
            return 2
    print("steps done", state(g)["position"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

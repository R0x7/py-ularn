"""Walk to X,Y on a canned (Umaps) dungeon level without touching closed doors.

    python tools/cwalk.py GAME X Y [--map N] [--take] [--near R]

Canned-level doors carry rnd(30) traps (shock rnd(20), Aggravate, STR loss), deadly
at low max HP. This plans a BFS over the canned map N (from tools/umatch.py; default:
only the cells you have seen) where walls AND doors (map 'D' and known door objects)
are walls, plus known altars/traps. Re-plans after every step round visible monsters;
lemmings in the way are waited out (a '.' turn), up to 6 waits in a row.
--take answers 't' (take) to an item prompt at the goal; on the way items are ignored ('i').
--near R stops when within R squares of the goal (for a goal that is a wall cell).
--avoid 'X,Y;X,Y' never steps on those squares (e.g. your dropped gold pile).
STOPS (exit 2): a non-lemming monster within 2 squares (env CWALK_NEAR=N; env CWALK_IGNORE=kobold,jackal skips names), any HP loss, an unexpected prompt,
a step that did not move. Uses only get_state plus the game's own map file.
"""
import json
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

KEYS = {(0, 1): "j", (1, 0): "l", (0, -1): "k", (-1, 0): "h",
        (1, -1): "u", (-1, -1): "y", (1, 1): "n", (-1, 1): "b"}
AVOID = ("altar", "trap", "pit", "closed door", "elevator", "teleport", "throne")


def state(g):
    t = ugame.request(g, "get_state", {})["text"]
    return json.loads(t[t.index("{"):])


def plan(s, goal, grid, block_lemmings=True, avoid=()):
    start = (s["position"]["x"], s["position"]["y"])
    blocked = {(m["x"], m["y"]) for m in s["monsters"] if block_lemmings or m["name"] != "lemming"}
    blocked |= {(o["x"], o["y"]) for o in s["objects"] if any(w in o["name"].lower() for w in AVOID)}
    blocked |= set(avoid)
    blocked.discard(goal)
    prev = {start: None}
    q = deque([start])
    while q:
        c = q.popleft()
        if c == goal:
            break
        for d in KEYS:
            n = (c[0] + d[0], c[1] + d[1])
            if n in prev or n in blocked or not (0 <= n[0] < 67 and 0 <= n[1] < 17):
                continue
            known = s["map"][n[1]][n[0]]
            ch = grid[n[1]][n[0]] if grid and known == " " else known
            if ch in "#D" or ch == " " and not grid:
                continue
            prev[n] = c
            q.append(n)
    if goal not in prev:
        return None
    keys, c = [], goal
    while prev[c] is not None:
        p = prev[c]
        keys.append(KEYS[(c[0] - p[0], c[1] - p[1])])
        c = p
    return "".join(reversed(keys))


def main(a):
    g, gx, gy = a[0], int(a[1]), int(a[2])
    grid = None
    if "--map" in a:
        import umatch
        grid = umatch.load_maps()[int(a[a.index("--map") + 1])]
    near = int(a[a.index("--near") + 1]) if "--near" in a else 0
    avoid = [tuple(map(int, v.split(","))) for v in a[a.index("--avoid") + 1].split(";")] if "--avoid" in a else []
    waits = 0
    for _ in range(300):
        s = state(g)
        x, y = s["position"]["x"], s["position"]["y"]
        if max(abs(x - gx), abs(y - gy)) <= near:
            print("arrived", (x, y))
            return 0
        if s["input"]["kind"] != "command":
            print("prompt", s["messages"][-2:])
            return 2
        ign = ["lemming"] + os.environ.get("CWALK_IGNORE", "").split(",")  # harmless at your AC, e.g. kobold,jackal
        bad = [m for m in s["monsters"] if m["name"] not in ign and m["distance"] <= int(os.environ.get("CWALK_NEAR", "2"))]
        if bad:
            print("monster near", [(m["name"], m["x"], m["y"]) for m in bad])
            return 2
        p = plan(s, (gx, gy), grid, avoid=avoid) or plan(s, (gx, gy), grid, False, avoid)
        if not p:
            print("no path")
            return 2
        k = p[0]
        d = [d for d, kk in KEYS.items() if kk == k][0]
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
        ugame.request(g, "send_keys", {"keys": k})
        s2 = state(g)
        now = (s2["position"]["x"], s2["position"]["y"])
        if s2["stats"]["hp"] < hp:
            print("hurt", s2["stats"]["hp"], s2["messages"][-3:])
            return 2
        if s2["input"]["kind"] != "command":
            ans = s2["input"].get("answers", [])
            if now == (gx, gy) and "--take" in a and "t" in ans:
                ugame.request(g, "send_keys", {"keys": "t"})
                print("took", state(g)["messages"][-2:])
                return 0
            if "i" in ans and now != (gx, gy):
                ugame.request(g, "send_keys", {"keys": "i"})
            else:
                print("prompt at", now, s2["messages"][-2:])
                return 2 if now != (gx, gy) else 0
        if now != want:
            print("did not move to", want, s2["messages"][-2:])
            return 2
    print("max steps")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

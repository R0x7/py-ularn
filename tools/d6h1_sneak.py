"""Stealth explorer: door-free frontier exploring while a stealth scroll runs (d5+ opening loot).

    python tools/d6h1_sneak.py GAME [MAXSTEPS] [--minstealth N] [--home X,Y --radius R] [--noitems] [--avoid X,Y ...]

--avoid: squares never stepped on (e.g. the DL1 exit to town, which the frontier search may pick).

Under stealth only monsters that are already awake move, so sleepers can be walked past.
Same planner as tools/dexplore.py (BFS over known cells; walls, closed doors, known
altars/traps and every visible non-lemming are walls; items taken with 't'), but it does
NOT stop for a visible monster just for being near. It stops (exit 2) when:
  - a visible non-lemming changes position between two looks (it is awake),
  - a non-lemming is adjacent and was not seen on the previous look (it walked up),
  - any HP loss, a prompt it does not know, a step that did not move, a level change,
  - Stealth falls below --minstealth (default 40).
Exit 0 when nothing reachable is left. Uses only get_state and send_keys.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402
from dexplore import KEYS, AVOID, state, bfs, first_key  # noqa: E402


def mons(s):
    return {(m["x"], m["y"]): m["name"] for m in s["monsters"] if m["name"] != "lemming"}


def main(a):
    g = a[0]
    maxsteps = int(a[1]) if len(a) > 1 and a[1].isdigit() else 300
    minst = int(a[a.index("--minstealth") + 1]) if "--minstealth" in a else 40
    s = state(g)
    lvl = s["dungeon_level"]
    home = (s["position"]["x"], s["position"]["y"])
    if "--home" in a:
        home = tuple(int(v) for v in a[a.index("--home") + 1].split(","))
    radius = int(a[a.index("--radius") + 1]) if "--radius" in a else 999
    avoid = {tuple(int(v) for v in a[i + 1].split(",")) for i, w in enumerate(a) if w == "--avoid"}
    seen = mons(s)
    waits = 0
    for _ in range(maxsteps):
        st = max([v for k, v in (s.get("effect_turns") or {}).items() if "stealth" in k.lower() and v] or [0])
        if st < minst:
            print("stealth low", st)
            return 2
        if s["input"]["kind"] != "command":
            print("prompt", s["messages"][-2:])
            return 2
        now_m = mons(s)
        x, y = s["position"]["x"], s["position"]["y"]
        for p, n in now_m.items():
            moved = p not in seen and any(q not in now_m and seen[q] == n for q in seen)
            walked_up = max(abs(p[0] - x), abs(p[1] - y)) <= 1 and p not in seen and seen
            if moved or (walked_up and moved):
                print("awake monster", n, p)
                return 2
        seen = now_m
        blocked = set(now_m) | avoid
        if waits >= 2:   # a sleeping lemming on the path: plan round lemmings (they never move under stealth)
            blocked |= {(m["x"], m["y"]) for m in s["monsters"]}
        blocked |= {(o["x"], o["y"]) for o in s["objects"]
                    if any(w in o["name"].lower() for w in AVOID) and "open door" not in o["name"].lower()}
        prev, order = bfs(s, blocked)

        def inr(c):
            return max(abs(c[0] - home[0]), abs(c[1] - home[1])) <= radius
        items = set()
        if "--noitems" not in a:
            items = {(o["x"], o["y"]) for o in s["objects"]
                     if not any(w in o["name"].lower() for w in AVOID)} - {(x, y)}
        goal = next((c for c in order if c in items and inr(c)), None)
        if goal is None:
            goal = next((c for c in order[1:] if inr(c) and any(
                0 <= c[0] + d[0] < 67 and 0 <= c[1] + d[1] < 17 and s["map"][c[1] + d[1]][c[0] + d[0]] == " "
                for d in KEYS)), None)
        if goal is None:
            print("explored", (x, y))
            return 0
        k = first_key(prev, goal)
        d = [d for d, kk in KEYS.items() if kk == k][0]
        want = (x + d[0], y + d[1])
        hp = s["stats"]["hp"]
        if any((m["x"], m["y"]) == want for m in s["monsters"]):   # a lemming
            waits += 1
            if waits > 4:
                print("lemming stuck at", want)
                return 2
            ugame.request(g, "send_keys", {"keys": "."})
            s = state(g)
            continue
        waits = 0
        ugame.request(g, "send_keys", {"keys": k})
        s = state(g)
        if s["dungeon_level"] != lvl:
            print("level changed", s["dungeon_level"])
            return 2
        if s["stats"]["hp"] < hp:
            print("hurt", s["stats"]["hp"], s["messages"][-3:])
            return 2
        if s["input"]["kind"] != "command":
            ans = s["input"].get("answers", [])
            msg = " ".join(s["messages"][-2:]).lower()
            if "t" in ans and "altar" not in msg and "throne" not in msg:
                ugame.request(g, "send_keys", {"keys": "t"})
                s = state(g)
                print("took", s["messages"][-1:])
                if s["input"]["kind"] != "command":   # pack full
                    ugame.request(g, "send_keys", {"keys": "i"})
                    s = state(g)
                continue
            print("prompt at", (s["position"]["x"], s["position"]["y"]), s["messages"][-2:])
            return 2
        if (s["position"]["x"], s["position"]["y"]) != want:
            print("did not move to", want, s["messages"][-2:])
            return 2
    print("max steps")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

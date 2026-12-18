"""Door-free frontier explorer for low-HP dungeon play (the bridge refuses explore at HP <= 20).

    python tools/dexplore.py GAME [MAXSTEPS] [--near R] [--noitems] [--avoid X,Y ...]

--avoid X,Y (repeatable): never step on that square (e.g. the DL1 exit to town, which BFS routes through).

Each step: BFS over known cells (walls '#', closed doors 'D', known altars/traps/pits/
thrones/elevators/teleporters and visible non-lemmings are walls; a lemming on the next square is
waited out with '.', up to 8 turns) to the nearest item lying
on the level (taken with 't'), else to the nearest known floor cell next to an unseen cell;
take one step and re-plan. Never opens a door (canned-level doors are trapped).
STOPS (exit 2): a visible non-lemming monster within R squares (default 6), any HP loss,
an unknown prompt (altar, throne...), a step that did not move, a level change.
Exit 0 when nothing reachable is left to explore. Uses only get_state.
REFUSES to start below full SP (d5 seed 7014 died exploring at 0 SP after a fizzle); --anysp overrides.
On a dark level you only see adjacent monsters, so the --near stop rarely fires before contact.
--near is at least 2. --ignore NAME[,NAME]: don't stop for those monsters (a harmless follower),
except when one is adjacent while another monster is visible.
--harmless: with --ignore, never stop for the ignored monsters even when adjacent (only when your AC makes
their blows 0, e.g. d9 DL1 at AC 12; any HP loss still stops the run).
--radius R: only explore goals within Chebyshev distance R of where the run started (stand on the
entrance first, or pass --home X,Y). Default 6 at CL <= 2 (d5 seed 7023 died 23 squares from the DL1 entrance at T90),
otherwise unlimited.
"""
import json
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

KEYS = {(0, 1): "j", (1, 0): "l", (0, -1): "k", (-1, 0): "h",
        (1, -1): "u", (-1, -1): "y", (1, 1): "n", (-1, 1): "b"}
AVOID = ("altar", "trap", "pit", "door", "elevator", "teleport", "throne", "dungeon entrance", "staircase",
         "fountain", "mirror", "statue", "shaft")


def state(g):
    t = ugame.request(g, "get_state", {})["text"]
    return json.loads(t[t.index("{"):])


def bfs(s, blocked):
    start = (s["position"]["x"], s["position"]["y"])
    prev = {start: None}
    q = deque([start])
    order = []
    while q:
        c = q.popleft()
        order.append(c)
        for d in KEYS:
            n = (c[0] + d[0], c[1] + d[1])
            if n in prev or not (0 <= n[0] < 67 and 0 <= n[1] < 17):
                continue
            ch = s["map"][n[1]][n[0]]
            if ch in "#D " or n in blocked:
                continue
            prev[n] = c
            q.append(n)
    return prev, order


def first_key(prev, goal):
    c = goal
    while prev[c] is not None and prev[prev[c]] is not None:
        c = prev[c]
    p = prev[c]
    return KEYS[(c[0] - p[0], c[1] - p[1])]


def main(a):
    g = a[0]
    maxsteps = int(a[1]) if len(a) > 1 and a[1].isdigit() else 300
    near = int(a[a.index("--near") + 1]) if "--near" in a else 6
    near = max(near, 2)  # --near 0 walked a d6 game into a pocket beside a hobgoblin (seed 8003)
    ignore = set(a[a.index("--ignore") + 1].split(",")) if "--ignore" in a else set()  # e.g. a 0-damage follower
    s = state(g)
    lvl = s["dungeon_level"]
    if s["stats"]["spells"] < s["stats"]["spells_max"] and "--anysp" not in a:
        print("refused: SP %d/%d is not full (rest first, or --anysp)" % (s["stats"]["spells"], s["stats"]["spells_max"]))
        return 2
    home = (s["position"]["x"], s["position"]["y"])
    if "--home" in a:  # measure --radius from X,Y (e.g. the entrance) instead of the start square
        home = tuple(int(v) for v in a[a.index("--home") + 1].split(","))
    radius = int(a[a.index("--radius") + 1]) if "--radius" in a else (6 if s["stats"]["level"] <= 2 else 999)

    def inr(c):
        return max(abs(c[0] - home[0]), abs(c[1] - home[1])) <= radius
    avoid = {tuple(int(v) for v in a[i + 1].split(",")) for i, w in enumerate(a) if w == "--avoid"}
    waits = 0
    stuck = set()
    for step in range(maxsteps):
        if s["input"]["kind"] != "command":
            print("prompt", s["messages"][-2:])
            return 2
        bad = [m for m in s["monsters"] if m["name"] != "lemming" and m["distance"] <= near
               and (m["name"] not in ignore or m["distance"] <= 1 and len(s["monsters"]) > 1 and "--harmless" not in a)]
        if bad:
            print("monster", [(m["name"], m["x"], m["y"], m["distance"]) for m in bad])
            return 2
        blocked = {(m["x"], m["y"]) for m in s["monsters"] if m["name"] != "lemming" or (m["x"], m["y"]) in stuck}  # a lemming that sat 3 turns: plan round it
        blocked |= {(o["x"], o["y"]) for o in s["objects"]
                    if any(w in o["name"].lower() for w in AVOID) and "open door" not in o["name"].lower()}
        blocked |= avoid
        prev, order = bfs(s, blocked)
        items = set()
        if "--noitems" not in a:
            items = {(o["x"], o["y"]) for o in s["objects"]
                     if not any(w in o["name"].lower() for w in AVOID)} - {(s["position"]["x"], s["position"]["y"])}
        goal = next((c for c in order if c in items and inr(c)), None)
        if goal is None:
            for c in order[1:] if len(order) > 1 else []:
                if inr(c) and any(s["map"][c[1] + d[1]][c[0] + d[0]] == " " for d in KEYS
                       if 0 <= c[0] + d[0] < 67 and 0 <= c[1] + d[1] < 17):
                    goal = c
                    break
            # the player's own square can border unseen cells too
            if goal is None:
                print("explored", (s["position"]["x"], s["position"]["y"]))
                return 0
        k = first_key(prev, goal)
        x, y = s["position"]["x"], s["position"]["y"]
        d = [d for d, kk in KEYS.items() if kk == k][0]
        want = (x + d[0], y + d[1])
        hp = s["stats"]["hp"]
        if any((m["x"], m["y"]) == want for m in s["monsters"]):   # a lemming: wait for it to move
            waits += 1
            if waits >= 3:
                stuck.add(want)
            if waits > 8:
                print("lemming stuck at", want)
                return 2
            ugame.request(g, "send_keys", {"keys": "."})
            s = state(g)
            continue
        waits = 0
        ugame.request(g, "send_keys", {"keys": k})
        s = state(g)
        now = (s["position"]["x"], s["position"]["y"])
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
                    items_note = True  # noqa: F841
                continue
            print("prompt at", now, s["messages"][-2:])
            return 2
        if now != want:
            print("did not move to", want, s["messages"][-2:])
            return 2
    print("max steps")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

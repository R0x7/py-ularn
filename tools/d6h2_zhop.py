"""Press Z (innate teleport) until you land on V5 within N steps of a goal.

    python tools/d6h2_zhop.py GAME CANNED_MAP GX GY [MAXSTEPS] [MAXZ]

Distance is a BFS over the canned Umaps map (walls '#' blocked, doors passable)
from the landing square to GX,GY.  Keeps pressing Z on V3/V4 and on far V5
landings; stops on: a near V5 landing, any level above V3, an HP drop, a prompt,
or a demon/attack message.  Each Z has a 2/151 chance of death in rock unless
walk-through-walls is running.  Uses get_state and the game's data file only.
"""
import json
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402
import umatch  # noqa: E402


def st(g):
    t = ugame.request(g, "get_state", {})["text"]
    return json.loads(t[t.index("{"):])


def dist_map(m, goal):
    d = {goal: 0}
    q = deque([goal])
    while q:
        c = q.popleft()
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                n = (c[0] + dx, c[1] + dy)
                if n in d or not (0 <= n[1] < 17 and 0 <= n[0] < 67) or m[n[1]][n[0]] == "#":
                    continue
                d[n] = d[c] + 1
                q.append(n)
    return d


def main(a):
    g, mi, gx, gy = a[0], int(a[1]), int(a[2]), int(a[3])
    near = int(a[4]) if len(a) > 4 else 15
    maxz = int(a[5]) if len(a) > 5 else 20
    d = dist_map(umatch.load_maps()[mi], (gx, gy))
    s = st(g)
    for i in range(maxz):
        hp = s["stats"]["hp"]
        ugame.request(g, "send_keys", {"keys": "Z"})
        s = st(g)
        lvl = str(s["dungeon_level"])
        p = (s["position"]["x"], s["position"]["y"])
        msg = " ".join(s["messages"][-2:]).lower()
        print(i + 1, lvl, p, "dist", d.get(p) if lvl == "V5" else "-", "HP", s["stats"]["hp"])
        if s["stats"]["hp"] < hp or "demon" in msg or "hits" in msg or s["input"]["kind"] != "command":
            print("STOP", s["messages"][-2:], s["input"]); return 2
        if lvl not in ("V3", "V4", "V5"):
            print("STOP left the deep volcano"); return 2
        if lvl == "V5" and d.get(p, 999) <= near:
            print("NEAR"); return 0
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

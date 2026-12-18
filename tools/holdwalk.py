"""Walk to X,Y in the volcano with the hold-monster SPELL kept running the whole way.

    python tools/holdwalk.py GAME X Y [--maxsteps N] [--minhold N] [--known]

Why: at d5+ one bump into a sleeping invisible demon prince on unvisited floor kills.
A bump is a melee attack; a hit wakes the prince and sets Hold Monst to 1. CORRECTION (d7
seed 9005): the main loop (ularn.py) runs regen after your action and movemonst at the top of
the next turn, so the hold is already 0 when monsters next move: every hit gives awake
monsters a free move before any recast. Never strike inside an awake demon's window.
This walker recasts `hld` right after any
"hit"/"demon"/"tickles" message (and whenever Hold Monst <= --minhold, default 4),
so the woken prince stays held while you walk out of its window (5 cols / 3 rows).
Needs the hld spell and SP (with a +9 energy ring at CL16, d5: 1 SP per ~16 turns,
hold lasts rnd(10)+CL per SP, so it can be kept up indefinitely).

Plans a BFS each step: known floor cost 1, unseen cells cost 3 (unless --known),
walls, visible monsters, known traps/pits/trap doors/altars/thrones/elevators blocked
(the goal itself allowed). Never attacks a visible monster.
STOPS (exit 2): HP loss, a bump (after recasting hold), a prompt (other than item
prompts, answered 'i'), a level change, no path, SP 0 with hold low.
Uses only get_state (what the player sees).
"""
import json, os, sys
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

D = {(-1, 0): "h", (1, 0): "l", (0, -1): "k", (0, 1): "j", (-1, -1): "y", (1, -1): "u", (-1, 1): "b", (1, 1): "n"}
BAD = ("trap", "pit", "altar", "throne", "elevator", "teleport", "door")


def st(G):
    r = ugame.request(G, "get_state", {})
    return json.loads(r["text"][r["text"].index("{"):])


def hold_left(s):
    v = (s.get("effect_turns") or {}).get("Hold Monst", 0)
    return 99999 if v == "permanent" else int(v or 0)


def cast_hold(G):
    r = ugame.request(G, "send_keys", {"keys": "c"})
    r = ugame.request(G, "send_keys", {"keys": "hld"})
    s = st(G)
    if s["input"]["kind"] != "command":
        ugame.request(G, "send_keys", {"keys": "<esc>"})
    return st(G)


def plan(s, goal, known_only):
    M = s["map"]; H = len(M); W = len(M[0])
    p = (s["position"]["x"], s["position"]["y"])
    mons = {(m["x"], m["y"]) for m in s["monsters"]}
    bad = {(o["x"], o["y"]) for o in s["objects"] if any(b in o["name"] for b in BAD)}
    import heapq
    dist = {p: 0}; prev = {}
    q = [(0, p)]
    while q:
        d, c = heapq.heappop(q)
        if c == goal:
            break
        if d > dist.get(c, 1e9):
            continue
        for dd in D:
            nb = (c[0] + dd[0], c[1] + dd[1])
            if not (0 <= nb[0] < W and 0 <= nb[1] < H):
                continue
            ch = M[nb[1]][nb[0]]
            if nb != goal:
                if ch == "#" or nb in mons or nb in bad:
                    continue
                if ch == " " and known_only:
                    continue
            elif ch == "#":
                continue
            nd = d + (3 if ch == " " else 1)
            if nd < dist.get(nb, 1e9):
                dist[nb] = nd; prev[nb] = c; heapq.heappush(q, (nd, nb))
    if goal not in prev:
        return None
    c = goal
    while prev[c] != p:
        c = prev[c]
    return D[(c[0] - p[0], c[1] - p[1])], c


def main(argv):
    G, gx, gy = argv[0], int(argv[1]), int(argv[2])
    maxsteps = int(argv[argv.index("--maxsteps") + 1]) if "--maxsteps" in argv else 200
    minhold = int(argv[argv.index("--minhold") + 1]) if "--minhold" in argv else 4
    known_only = "--known" in argv
    s = st(G)
    lvl = s["dungeon_level"]
    for n in range(maxsteps):
        p = (s["position"]["x"], s["position"]["y"])
        if p == (gx, gy):
            print("arrived", p); return 0
        if hold_left(s) <= minhold:
            if s["stats"]["spells"] < 1:
                print("STOP: no SP to keep hold up"); return 2
            s = cast_hold(G)
            if hold_left(s) <= minhold:
                s = cast_hold(G)  # one retry on a fizzle
            if hold_left(s) <= minhold:
                print("STOP: hold cast failed twice"); return 2
        step = plan(s, (gx, gy), known_only)
        if not step:
            print("STOP: no path from", p); return 2
        k, nxt = step
        hp = s["stats"]["hp"]; nmsg = len(s["messages"])
        ugame.request(G, "send_keys", {"keys": k})
        s = st(G)
        msgs = " ".join(s["messages"][-4:])
        if s["dungeon_level"] != lvl:
            print("STOP: level changed to", s["dungeon_level"], msgs); return 2
        new = " ".join(s["messages"][-2:]) if "died" in s["messages"][-1] else s["messages"][-1]  # this step's own message
        if any(w in new for w in ("You hit", "You missed", "demon", "tickles")) and (s["position"]["x"], s["position"]["y"]) == p:
            if any(w in new for w in ("You hit", "tickles", "died")):  # a miss leaves the hold running: save the SP
                s = cast_hold(G)
            print("STOP: bumped something unseen at", nxt, "-> recast hold:", hold_left(s), msgs); return 2
        if s["stats"]["hp"] < hp:
            print("STOP: HP loss", hp, "->", s["stats"]["hp"], msgs); return 2
        if s["input"]["kind"] != "command":
            ans = s["input"].get("answers", [])
            if "i" in ans and ("take" in msgs or "ignore" in msgs) and "pray" not in msgs:
                ugame.request(G, "send_keys", {"keys": "i"}); s = st(G)
            else:
                print("STOP: prompt", msgs); return 2
    print("STOP: max steps", (s["position"]["x"], s["position"]["y"])); return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

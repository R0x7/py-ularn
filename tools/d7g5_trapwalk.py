"""Hold-covered volcano walk that checks for hidden trap doors with the game's own `^` key.

    python tools/d7g5_trapwalk.py GAME X Y [--state FILE] [--maxsteps N] [--minhold N] [--nohold]
                                          [--avoid X,Y ...] [--canned N] [--until-object NAME] [--kill] [--blast]

Why: V3-V5 hold invisible trap doors (on V5 a fall is death) and invisible sleeping princes.
WARNING (verified in ularn.py:502, d9 seed 11018 died on V5 using this tool): `^` names only
REVEALED traps (OTRAPDOOR, ODARTRAP, OTRAPARROW, OTELEPORTER, elevators). It never reports a
hidden OIVTRAPDOOR / OIVTELETRAP / arrow / dart trap, so "No traps are visible" does NOT clear a
cell. The only protections against V5 trap doors are carrying the wand of wonder (object.py:701)
or stepping only on cells already stood on. The checks below just avoid traps that already fired. Before stepping onto a cell that no
`^` has cleared yet, this presses `^`: "No traps are visible" clears all 9 cells; a named trap
marks every not-yet-cleared cell of that 3x3 as suspect (never stepped on) and it re-plans.
Cleared/suspect cells are kept per level in --state (JSON, default none = this run only).
--canned N plans unseen cells from Umaps map N (tools/umatch.py; walls and doors blocked);
--kill lances a VISIBLE non-demon sleeper that blocks the only known way (breaks hold; it is recast);
--blast casts lightning (`lit`, 1 SP) at a closed door that the only way goes through (no trap fires);
--until-object NAME stops (exit 0) once a known object's name contains NAME (e.g. "leading upwards").

Like tools/holdwalk.py it keeps the `hld` spell running (recast at Hold <= --minhold, default 4;
--nohold to skip), plans over known cells only (walls, visible monsters, closed doors, known
pits/traps/altars/thrones/elevators/stairs blocked, goal allowed) and STOPS (exit 2) on: a bump
(hit/miss/demon/tickles; recasts hold after a hit), HP loss, a prompt other than item prompts
(answered 'i'), a level change, no path, no SP. Uses only get_state / send_keys.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

D = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j',
     (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}
BAD = ("pit", "trap", "altar", "throne", "elevator", "teleport", "staircase", "shaft", "statue", "fountain")


def st(G):
    r = ugame.request(G, "get_state", {})
    return json.loads(r["text"][r["text"].index("{"):])


def hold_left(s):
    v = (s.get("effect_turns") or {}).get("Hold Monst", 0)
    return 99999 if v == "permanent" else int(v or 0)


def cast_hold(G):
    ugame.request(G, "send_keys", {"keys": "c"})
    ugame.request(G, "send_keys", {"keys": "hld"})
    s = st(G)
    if s["input"]["kind"] != "command":
        ugame.request(G, "send_keys", {"keys": "<esc>"})
    return st(G)


def plan(s, goal, suspect, avoid, canned=None, through=False, doors=False):
    from collections import deque
    M = s["map"]; H = len(M); W = len(M[0])
    if canned:  # unseen cells take the canned map's wall/floor (doors stay blocked)
        M = ["".join(c if c != " " else ("#" if canned[y][x] in "#D" else ".") for x, c in enumerate(row))
             for y, row in enumerate(M)]
    p = (s["position"]["x"], s["position"]["y"])
    seen = {(m["x"], m["y"]) for m in s["monsters"]}
    mons = set() if through else seen
    bad = {(o["x"], o["y"]) for o in s["objects"] if any(b in o["name"] for b in BAD)}
    prev = {p: None}; q = deque([p])
    while q:
        c = q.popleft()
        if c == goal:
            break
        for dd in D:
            nb = (c[0] + dd[0], c[1] + dd[1])
            if nb in prev or not (0 <= nb[0] < W and 0 <= nb[1] < H):
                continue
            ch = M[nb[1]][nb[0]]
            if ch in "# " or nb in mons or nb in suspect or nb in avoid:
                continue
            if nb != goal and (nb in bad or (ch == "D" and nb not in seen and not doors)):  # a 'D' with no monster is a door
                continue
            prev[nb] = c; q.append(nb)
    if goal not in prev:
        return None
    c = goal
    while prev[c] != p:
        c = prev[c]
    return D[(c[0] - p[0], c[1] - p[1])], c


def main(argv):
    G, gx, gy = argv[0], int(argv[1]), int(argv[2])
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    maxsteps = int(opt("--maxsteps", 200)); minhold = int(opt("--minhold", 4))
    nohold = "--nohold" in argv
    kill = "--kill" in argv
    blast = "--blast" in argv
    avoid = {tuple(map(int, argv[i + 1].split(","))) for i, a in enumerate(argv) if a == "--avoid"}
    sf = opt("--state", None)
    until = opt("--until-object", None)
    canned = None
    if "--canned" in argv:
        import umatch
        canned = umatch.load_maps()[int(opt("--canned", 0))]
    s = st(G); lvl = s["dungeon_level"]
    db = json.load(open(sf)) if sf and os.path.exists(sf) else {}
    rec = db.setdefault(lvl, {"cleared": [], "suspect": []})
    cleared = {tuple(c) for c in rec["cleared"]}; suspect = {tuple(c) for c in rec["suspect"]}

    def save():
        if sf:
            rec["cleared"] = sorted(cleared); rec["suspect"] = sorted(suspect)
            json.dump(db, open(sf, "w"))

    cleared.add((s["position"]["x"], s["position"]["y"]))
    try:
        for n in range(maxsteps):
            p = (s["position"]["x"], s["position"]["y"])
            if p == (gx, gy):
                print("arrived", p); return 0
            if until and any(until in o["name"] for o in s["objects"]):
                print("found", [(o["name"], o["x"], o["y"]) for o in s["objects"] if until in o["name"]]); return 0
            if not nohold and hold_left(s) <= minhold:
                if s["stats"]["spells"] < 1:
                    print("STOP: no SP to keep hold up"); return 2
                s = cast_hold(G)
                if hold_left(s) <= minhold:
                    s = cast_hold(G)
                if hold_left(s) <= minhold:
                    print("STOP: hold cast failed twice"); return 2
            step = plan(s, (gx, gy), suspect, avoid, canned)
            if not step and blast:
                step = plan(s, (gx, gy), suspect, avoid, canned, doors=True)
                if not step and kill:  # the way may need both a blast and a strike: blast first if it comes first
                    step = plan(s, (gx, gy), suspect, avoid, canned, through=True, doors=True)
                if step:
                    ch = s["map"][step[1][1]][step[1][0]]
                    if (ch == "D" or (ch == " " and canned and canned[step[1][1]][step[1][0]] == "D")) \
                            and not any((m["x"], m["y"]) == step[1] for m in s["monsters"]):
                        if ch == " ":  # see it first: step only once the door is on the map
                            pass
                        for _ in range(3):  # lightning blasts a door apart without setting off its trap
                            ugame.request(G, "send_keys", {"keys": "c"})
                            ugame.request(G, "send_keys", {"keys": "lit"})
                            ugame.request(G, "send_keys", {"keys": step[0]})
                            s = st(G)
                            if s["input"]["kind"] != "command":
                                ugame.request(G, "send_keys", {"keys": "<esc>"}); s = st(G)
                            if "blasted apart" in (s["messages"] or [""])[-1]:
                                break
                        print("blast door at", step[1], "->", (s["messages"] or [""])[-1])
                        if "blasted apart" not in (s["messages"] or [""])[-1]:
                            print("STOP: door not blasted"); return 2
                        continue
            if (not step or blast) and kill and not (step and s["map"][step[1][1]][step[1][0]] != "D"):
                step = plan(s, (gx, gy), suspect, avoid, canned, through=True, doors=blast)
                if step and any((m["x"], m["y"]) == step[1] for m in s["monsters"]):
                    m = [m for m in s["monsters"] if (m["x"], m["y"]) == step[1]][0]
                    if "demon" in m["name"] or "Hellfire" in m["name"]:
                        print("STOP: blocker is", m["name"]); return 2
                    hp = s["stats"]["hp"]
                    ugame.request(G, "send_keys", {"keys": step[0]})  # lance the visible sleeper in the way
                    s = st(G)
                    if s["input"]["kind"] != "command":
                        ugame.request(G, "send_keys", {"keys": "i"}); s = st(G)
                    print("struck", m["name"], "at", step[1], "->", (s["messages"] or [""])[-1])
                    if s["stats"]["hp"] < hp:
                        print("STOP: HP loss while striking"); return 2
                    continue
            if not step:
                print("STOP: no path from", p, "suspect:", sorted(suspect)); return 2
            k, nxt = step
            if nxt not in cleared:
                if s["input"]["kind"] != "command":  # an item prompt here would swallow the key
                    ugame.request(G, "send_keys", {"keys": "i"})
                ugame.request(G, "send_keys", {"keys": "^"})
                s = st(G)
                res = (s["messages"] or [""])[-1]
                if s["input"]["kind"] != "command":  # the item prompt comes back after every action
                    res = " ".join(s["messages"][-3:])
                    ugame.request(G, "send_keys", {"keys": "i"}); s = st(G)
                m = res
                if not any(w in res for w in ("No traps are visible", "It's")):
                    print("STOP: could not read ^ result:", m); return 2
                box = {(p[0] + dx, p[1] + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
                if "No traps are visible" in res and "It's" not in res:
                    cleared |= box
                else:
                    new = box - cleared
                    suspect |= new
                    print("trap reported near", p, "->", m, "suspect now", sorted(new))
                save()
                continue
            hp = s["stats"]["hp"]
            ugame.request(G, "send_keys", {"keys": k})
            s = st(G)
            msgs = " ".join(s["messages"][-4:])
            if s["dungeon_level"] != lvl:
                print("STOP: level changed to", s["dungeon_level"], msgs); return 2
            new = (s["messages"] or [""])[-1]
            q = (s["position"]["x"], s["position"]["y"])
            if q == p and any(w in new for w in ("You hit", "You missed", "demon", "tickles", "died")):
                if not nohold and any(w in new for w in ("You hit", "tickles", "died")):
                    s = cast_hold(G)
                print("STOP: bumped something at", nxt, "hold:", hold_left(s), msgs); return 2
            cleared.add(q)
            if s["stats"]["hp"] < hp:
                print("STOP: HP loss", hp, "->", s["stats"]["hp"], msgs); return 2
            if s["input"]["kind"] != "command":
                if any(w in new for w in ("take it", "drink it", "read it")):
                    ugame.request(G, "send_keys", {"keys": "i"}); s = st(G)
                else:
                    print("STOP: prompt", msgs); return 2
        print("STOP: max steps", (s["position"]["x"], s["position"]["y"])); return 2
    finally:
        save()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

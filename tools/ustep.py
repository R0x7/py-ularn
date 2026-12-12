"""Careful hand-walking for dangerous places (the volcano, the climb with the cure).

    python tools/ustep.py path GAME X Y [--avoid X,Y ...] [--unknown]
        Print the key path from you to X,Y (8 directions) over squares you know,
        going round walls, monsters on the map, and known altars, traps, pits,
        doors, elevators and teleporters. --unknown also crosses unseen cells.
    python tools/ustep.py walk GAME KEYS
        Send KEYS one step per call. Stops before stepping onto a monster, and
        stops after any step that did not go where expected, cost HP, left a
        prompt, or showed a hit/attack message.
    python tools/ustep.py goto GAME X Y [--avoid ...] [--unknown]
        path, then walk it.
    --through    (with path/goto) plan through visible monsters (goto still stops
        before one; tools/vgoto.py --through strikes it).
    --canned N   (with path/goto) plan over canned Umaps map N (see umatch.py)
        instead of only the cells you have seen: its walls are walls, the rest
        is floor. Use once umatch has matched the level.
    python tools/ustep.py slay GAME DIR [MAX]
        Swing at what is in direction DIR (a sleeping invisible demon, with
        Slayer wielded) up to MAX times; stop on a kill, an HP loss, a prompt
        or a move.

Uses only what get_state shows (the map as the player knows it).
"""
import json
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

KEYS = {(0, 1): "j", (1, 0): "l", (0, -1): "k", (-1, 0): "h",
        (1, -1): "u", (-1, -1): "y", (1, 1): "n", (-1, 1): "b"}
DELTA = {k: d for d, k in KEYS.items()}
AVOID_WORDS = ("altar", "trap", "pit", "door", "elevator", "teleport", "throne", "fountain", "statue")


def state(game):
    out = ugame.request(game, "get_state")
    return json.loads(out["text"])


def path(s, goal, avoid=(), unknown=False, grid=None, through=False):
    grid = grid or s["map"]
    start = (s["position"]["x"], s["position"]["y"])
    blocked = (set() if through else {(m["x"], m["y"]) for m in s["monsters"]}) | set(avoid)
    blocked |= {(o["x"], o["y"]) for o in s["objects"]
                if any(w in o["name"].lower() for w in AVOID_WORDS)}
    blocked.discard(goal)
    prev = {start: None}
    q = deque([start])
    while q:
        c = q.popleft()
        if c == goal:
            break
        for d in KEYS:
            n = (c[0] + d[0], c[1] + d[1])
            if n in prev or n in blocked or not (0 <= n[1] < len(grid) and 0 <= n[0] < len(grid[0])):
                continue
            ch = grid[n[1]][n[0]]
            if ch == "#" or (ch == " " and not unknown):
                continue
            if ch == "D" and n != goal and not any((m["x"], m["y"]) == n for m in s["monsters"]):
                continue  # a closed door (doors are not in `objects`): never path through one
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


def new_messages(before, after):
    """The lines of `after` that were not already on screen in `before` (the log scrolls)."""
    if after == before:
        return []
    for k in range(min(len(before), len(after)), 0, -1):
        if before[-k:] == after[:k]:
            return after[k:]
    return after


def walk(game, keys):
    if any(k not in DELTA for k in keys):
        return "refused: %r is not a string of direction keys (did `path` print 'no known path'?)" % keys
    for k in keys:
        s = state(game)
        if s["input"]["kind"] != "command":
            return "stopped: a prompt is pending %s" % s["input"]
        x, y = s["position"]["x"], s["position"]["y"]
        want = (x + DELTA[k][0], y + DELTA[k][1])
        if any((m["x"], m["y"]) == want for m in s["monsters"]):
            return "stopped: a monster is on the next square %s" % (want,)
        hp = s["stats"]["hp"]
        out = ugame.request(game, "send_keys", {"keys": k})
        s2 = state(game)
        now = (s2["position"]["x"], s2["position"]["y"])
        msgs = " ".join(new_messages(s["messages"], s2["messages"]))
        low = msgs.lower()
        print(k, now, "HP", s2["stats"]["hp"], s2["messages"][-1][:70] if s2["messages"] else "")
        # the bridge's lock also fires on stale screen text: stop only if this step met something
        if not out["ok"] or ("LOCK" in out["text"] and (now != want or "demon" in low or "tickle" in low)):
            return "stopped: " + out["text"][:300]
        if now != want:
            return "stopped: did not reach %s (something unseen, a door, or a trap)" % (want,)
        if s2["stats"]["hp"] < hp or s2["input"]["kind"] != "command" \
                or any(w in low for w in (" hit", "attack", "missed", "tickle", "bites", "breathes")):
            return "stopped: " + msgs
    return "done"


def slay(game, k, most):
    s = state(game)
    pos = (s["position"]["x"], s["position"]["y"])
    for i in range(most):
        hp = s["stats"]["hp"]
        ugame.request(game, "send_keys", {"keys": k})
        s2 = state(game)
        msgs = " ".join(new_messages(s["messages"], s2["messages"]))
        s = s2
        if "dies" in msgs or "died" in msgs or "destroyed" in msgs:
            return "killed after %d swings: %s" % (i + 1, msgs)
        if s["stats"]["hp"] < hp or s["input"]["kind"] != "command" \
                or (s["position"]["x"], s["position"]["y"]) != pos:
            return "stopped after %d swings: %s (HP %s)" % (i + 1, msgs, s["stats"]["hp"])
    return "no kill after %d swings" % most


def main(argv):
    cmd, game = argv[0], argv[1]
    avoid = [tuple(map(int, a.split(","))) for a in argv[argv.index("--avoid") + 1:]
             if "," in a] if "--avoid" in argv else []
    unknown = "--unknown" in argv
    if cmd == "slay":
        print(slay(game, argv[2], int(argv[3]) if len(argv) > 3 else 60))
        return 0
    if cmd in ("path", "goto"):
        grid = None
        if "--canned" in argv:
            import umatch
            s0 = state(game)
            # canned doors stay doors (blocked) unless you have seen the cell open (blasted)
            grid = ["".join("#" if ch == "#" else ("D" if ch == "D" and s0["map"][y][x] in " D" else ".")
                            for x, ch in enumerate(row))
                    for y, row in enumerate(umatch.load_maps()[int(argv[argv.index("--canned") + 1])])]
        p = path(state(game), (int(argv[2]), int(argv[3])), avoid, unknown, grid, "--through" in argv)
        if p is None:
            print("no known path")
            return 1
        print(p)
        if cmd == "goto":
            print(walk(game, p))
        return 0
    if cmd == "walk":
        print(walk(game, argv[2]))
        return 0
    print(__doc__)
    return 2


def _selftest():
    s = {"map": ["#####", "#...#", "#.#.#", "#...#", "#####"], "position": {"x": 1, "y": 1},
         "monsters": [{"x": 2, "y": 1}], "objects": [{"name": "an altar", "x": 2, "y": 3}]}
    assert path(s, (3, 3)) is None            # monster and altar plug both ways round
    s["monsters"] = []
    assert len(path(s, (3, 3))) == 3
    assert path(s, (2, 2)) is None            # a wall


if __name__ == "__main__":
    _selftest()
    sys.exit(main(sys.argv[1:]))

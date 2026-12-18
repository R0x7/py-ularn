"""Slow-monster alternation in an open room (circling version of d6g5_slowalt.py).

    python tools/d9i5_slowcircle.py GAME MONSTER_NAME N [--nodoor]

Slow monsters (hobgoblin, troglodyte, ice lizard, metamorph) act only when the game turn is even.
On an action whose resulting turn is odd: swing at the monster if adjacent, else wait ('.').
On an action whose resulting turn is even: if the monster is adjacent, step to a known floor square at
Chebyshev distance >= 2 from it (preferring squares with many free neighbours, so you circle round a
room instead of backing into a corner); if it is not adjacent, wait and let it come.
Unlike d6g5_slowalt it needs no straight corridor, only room to circle.
Stops (exit 2) on any HP drop, a prompt, another non-lemming monster within 3, no safe square, or the
monster gone (exit 0). Uses only get_state / send_keys.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

KEYS = {(0, 1): "j", (1, 0): "l", (0, -1): "k", (-1, 0): "h",
        (1, -1): "u", (-1, -1): "y", (1, 1): "n", (-1, 1): "b"}


def st(g):
    t = ugame.request(g, "get_state", {})["text"]
    return json.loads(t[t.index("{"):])


def free(s, x, y, diag=False):
    if not (0 <= y < len(s["map"]) and 0 <= x < len(s["map"][y])):
        return False
    ch = s["map"][y][x]
    if ch in " #D^" or (diag and ch == "O"):   # walls, closed doors, unknown; open doors: no diagonal moves
        return False
    if any(o["x"] == x and o["y"] == y and any(w in o["name"] for w in
           ("altar", "trap", "pit", "door", "elevator", "teleport", "throne", "fountain", "statue", "stair", "entrance"))
           for o in s.get("objects", [])):
        return False
    return not any(m["x"] == x and m["y"] == y for m in s["monsters"])


def main(a):
    g, name, n = a[0], a[1], int(a[2])
    s = st(g)
    hp = s["stats"]["hp"]
    walked = set()
    for _ in range(n):
        if s["input"]["kind"] != "command" and "i" in s["input"].get("answers", []) and "take it" in s["messages"][-1]:
            ugame.request(g, "send_keys", {"keys": "i"})   # item underfoot: ignore (no turn)
            s = st(g)
        if s["input"]["kind"] != "command":
            print("prompt", s["messages"][-1:]); return 2
        p = s["position"]; px, py = p["x"], p["y"]
        walked.add((px, py))
        ms = [m for m in s["monsters"] if m["name"] == name]
        if not ms:
            print("gone", s["messages"][-2:]); return 0
        m = min(ms, key=lambda m: max(abs(m["x"] - px), abs(m["y"] - py)))
        others = [o for o in s["monsters"] if o is not m and o["name"] != "lemming"
                  and max(abs(o["x"] - px), abs(o["y"] - py)) <= 3]
        if others:
            print("other monster near", [(o["name"], o["x"], o["y"]) for o in others]); return 2
        d = max(abs(m["x"] - px), abs(m["y"] - py))
        if d > 3:
            print("no", name, "within 3:", s["messages"][-1:]); return 0
        r = s["turns"] + 1
        if r % 2 == 1:
            key = KEYS[(m["x"] - px, m["y"] - py)] if d == 1 else "."
        else:
            if d > 1:
                key = "."
            else:
                best = None
                for (dx, dy), k in KEYS.items():
                    x, y = px + dx, py + dy
                    diag = dx != 0 and dy != 0
                    if diag and s["map"][py][px] == "O":
                        continue
                    if not free(s, x, y, diag) or max(abs(m["x"] - x), abs(m["y"] - y)) < 2:
                        continue
                    nb = sum(free(s, x + ex, y + ey) for ex, ey in KEYS) + (2 if (x, y) in walked else 0)
                    if best is None or nb > best[0]:
                        best = (nb, k)
                if best is None:
                    print("no safe square"); return 2
                key = best[1]
        ugame.request(g, "send_keys", {"keys": key})
        s = st(g)
        print(key, s["turns"], s["stats"]["hp"], s["messages"][-1][-50:])
        if s["stats"]["hp"] < hp:
            print("HP drop", s["stats"]["hp"]); return 2
        hp = s["stats"]["hp"]
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

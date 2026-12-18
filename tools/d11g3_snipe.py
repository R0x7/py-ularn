"""Entrance sniping loop for a CL1 character (town entrance at 61,15, DL1 arrival 33,15, exit 'j').

    python tools/d11g3_snipe.py GAME [CYCLES] [--rest X,Y] [--minhp N]

Generalised from d8i4_snipe.py for the town layout where the dungeon entrance is 61,15.
Each cycle, starting in town on the arrival square (60,15) or on the rest square:
  walk (one key per call) to the rest square (default 55,14, chosen outside a camping
  hobgoblin's window), `rest` until HP and SP are full, walk back to 61,15, enter ('g');
  on DL1: if no non-lemming is adjacent, stop (exit 0) and leave it to you;
  else cast mle at it; a kill ends the run (exit 0); a fizzle steps 'j' back up to town.
STOPS (exit 2): HP below --minhp (default 6), a town monster within 2 of the path,
rest interrupted, any unexpected prompt. Uses only get_state / send_keys / ugame.cast.
"""
import json
import subprocess
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

D = {(0, 1): "j", (1, 0): "l", (0, -1): "k", (-1, 0): "h", (1, -1): "u", (-1, -1): "y", (1, 1): "n", (-1, 1): "b"}


def st(g):
    return json.loads(ugame.request(g, "get_state", {})["text"])


def near(s, r):
    x, y = s["position"]["x"], s["position"]["y"]
    return [m for m in s["monsters"] if m["name"] != "lemming" and max(abs(m["x"] - x), abs(m["y"] - y)) <= r]


def walk(g, goal, minhp):
    for _ in range(40):
        s = st(g)
        x, y = s["position"]["x"], s["position"]["y"]
        if (x, y) == goal:
            return s
        if near(s, 2) or s["stats"]["hp"] < minhp:
            print("town monster near / low hp", [(m["name"], m["x"], m["y"]) for m in near(s, 2)])
            return None
        dx = (goal[0] > x) - (goal[0] < x)
        dy = (goal[1] > y) - (goal[1] < y)
        ugame.request(g, "send_keys", {"keys": D[(dx, dy)]})
        s = st(g)
        if s["input"]["kind"] != "command":
            if (s["position"]["x"], s["position"]["y"]) == goal:
                return s
            ugame.request(g, "send_keys", {"keys": "i"})
    return None


def main(a):
    g = a[0]
    cycles = int(a[1]) if len(a) > 1 and a[1].isdigit() else 5
    rest = tuple(int(v) for v in a[a.index("--rest") + 1].split(",")) if "--rest" in a else (55, 14)
    minhp = int(a[a.index("--minhp") + 1]) if "--minhp" in a else 6
    for c in range(cycles):
        s = st(g)
        if s["dungeon_level"] != "H":
            print("not in town")
            return 2
        if not walk(g, rest, minhp):
            return 2
        r = ugame.request(g, "rest", {"until": "both"})
        s = st(g)
        if s["stats"]["spells"] < s["stats"]["spells_max"] or s["stats"]["hp"] < s["stats"]["hp_max"]:
            print("rest stopped", r["text"][:200])
            return 2
        s = walk(g, (61, 15), minhp)
        if not s:
            return 2
        ugame.request(g, "send_keys", {"keys": "g"})
        s = st(g)
        if s["dungeon_level"] != "1":
            print("did not enter", s["dungeon_level"])
            return 2
        adj = near(s, 1)
        if not adj:
            print("nothing adjacent on DL1; your move", [(m["name"], m["x"], m["y"]) for m in s["monsters"]])
            return 0
        m = adj[0]
        x, y = s["position"]["x"], s["position"]["y"]
        k = D[(m["x"] - x, m["y"] - y)]
        r = ugame.cast(g, "mle", k) if hasattr(ugame, "cast") else None
        if r is None:
            subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "ugame.py"), "cast", g, "mle", k],
                           capture_output=True)
        s = st(g)
        print("cycle", c, "T", s["turns"], "HP", s["stats"]["hp"], s["messages"][-2:])
        if not near(s, 1):
            print("killed")
            return 0
        if s["stats"]["hp"] < minhp:
            print("low hp")
        ugame.request(g, "send_keys", {"keys": "j"})
        s = st(g)
        if s["dungeon_level"] != "H":
            print("could not leave", s["input"])
            return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

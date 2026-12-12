"""Tunnel through V1/V2 rock with vaporize rock (vpr), one step at a time.

    python tools/d6h2_tunnel.py GAME DIR N [--stopnear R]

Each step: if the cell in DIR is wall '#', cast vpr (repeat on fizzle, up to 4
tries), then step into it.  Stops before stepping onto a cell holding a visible
monster or a non-floor object, on HP drop, on any prompt, on a demon / missed
message, when SP is 0, or when a visible monster comes within R (default 1).
vpr never works below V2 and turns an adjacent altar into 4 demon princes:
the script refuses to cast with an altar within 1.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

D = {'h': (-1, 0), 'l': (1, 0), 'k': (0, -1), 'j': (0, 1),
     'y': (-1, -1), 'u': (1, -1), 'b': (-1, 1), 'n': (1, 1)}


def st(g):
    t = ugame.request(g, "get_state", {})["text"]
    return json.loads(t[t.index("{"):])


def main(a):
    g, d, n = a[0], a[1], int(a[2])
    near = int(a[a.index("--stopnear") + 1]) if "--stopnear" in a else 1
    s = st(g)
    hp = s["stats"]["hp"]
    for i in range(n):
        x, y = s["position"]["x"], s["position"]["y"]
        tx, ty = x + D[d][0], y + D[d][1]
        if any(o["name"].endswith("altar") and max(abs(o["x"] - x), abs(o["y"] - y)) <= 2 for o in s["objects"]):
            print("STOP altar near"); break
        if any((m["x"], m["y"]) == (tx, ty) for m in s["monsters"]):
            print("STOP monster in path"); break
        close = [m for m in s["monsters"] if m["distance"] <= near]
        if close and i > 0:
            print("STOP monster near", [(m["name"], m["x"], m["y"]) for m in close]); break
        tries = 0
        while s["map"][ty][tx] == "#" and tries < 4:
            if s["stats"]["spells"] < 1:
                print("STOP no SP"); return 1
            ugame.request(g, "send_keys", {"keys": "cvpr"})
            s = st(g)
            tries += 1
        if s["map"][ty][tx] == "#":
            print("STOP wall stays (not V1/V2?)"); break
        objs = [o for o in s["objects"] if (o["x"], o["y"]) == (tx, ty)]
        if objs:
            print("STOP object in path", objs[0]["name"]); break
        ugame.request(g, "send_keys", {"keys": d})
        s = st(g)
        msg = " | ".join(s["messages"][-2:]).lower()
        if s["stats"]["hp"] < hp or "demon" in msg or "missed" in msg or s["input"]["kind"] != "command":
            print("STOP hp/msg/prompt", s["stats"]["hp"], s["messages"][-2:], s["input"]); break
        if (s["position"]["x"], s["position"]["y"]) != (tx, ty):
            print("STOP did not move", s["messages"][-2:]); break
    p = s["position"]
    print("at", p["x"], p["y"], "HP", s["stats"]["hp"], "SP", s["stats"]["spells"], "eff", s["effect_turns"])
    print([(m["name"], m["x"], m["y"], m["distance"]) for m in s["monsters"] if m["distance"] <= 3])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

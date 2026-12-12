"""Compact status of a ugame.py game, and a quick way to send a call and see it.

    python tools/ustat.py G1                 # compact state + local map
    python tools/ustat.py G1 full            # compact state + whole known map
    python tools/ustat.py G1 call TOOL 'JSON' # run a tool, print its result line, then compact state

Only reads what get_state shows the player (no hidden state).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402


def state(name):
    r = ugame.request(name, "get_state", {})
    return json.loads(r["text"][r["text"].index("{"):])


def show(name, full=False, radius=8):
    s = state(name)
    st = s["stats"]
    p = s["position"]
    print(f"L{s['dungeon_level']} pos({p['x']},{p['y']}) T{s['turns']} mob{s['time']['mobuls_left']} "
          f"HP {st['hp']}/{st['hp_max']} SP {st['spells']}/{st['spells_max']} AC{st['ac']} WC{st['wc']} "
          f"CL{st['level']} XP{st['experience']} gold {st['gold']} bank {st['bank']} "
          f"STR{st['str']} INT{st['int']} DEX{st['dex']}")
    if s.get("effects"):
        print("effects:", s.get("effect_turns") or s["effects"])
    print("inv:", "; ".join(s["inventory"]))
    if s.get("monsters"):
        print("mon:", [(m["name"], m["x"], m["y"], m.get("distance")) for m in s["monsters"]][:12])
    if s.get("attacked_by"):
        print("attacked_by:", s["attacked_by"])
    objs = [(o.get("name"), o.get("x"), o.get("y")) for o in s.get("objects", [])]
    print("obj:", objs[:30])
    print("msg:", [m for m in s.get("messages", []) if m.strip()])
    print("input:", s.get("input"), "outcome:", s.get("outcome"))
    m = s["map"]
    if full:
        rows = range(len(m))
        cols = (0, len(m[0]))
    else:
        rows = range(max(0, p["y"] - radius // 2 - 1), min(len(m), p["y"] + radius // 2 + 2))
        cols = (max(0, p["x"] - radius * 2), min(len(m[0]), p["x"] + radius * 2 + 1))
    print("    " + "".join(str(x % 10) for x in range(*cols)))
    for y in rows:
        print(f"{y:3} " + m[y][cols[0]:cols[1]])
    return s


if __name__ == "__main__":
    name = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "call":
        args = json.loads(sys.argv[4]) if len(sys.argv) > 4 else {}
        r = ugame.request(name, sys.argv[3], args)
        t = r["text"]
        if not r.get("ok", True):
            print("ERROR:", t[:300])
            sys.exit(1)
        i = t.find("State:")
        head = t[:i] if i >= 0 else t
        # print result summary lines (skip the screen)
        for line in head.splitlines():
            if line.strip() and not line.startswith(" " * 6):
                print(line[:200])
        print("---")
        show(name)
    else:
        show(name, full=len(sys.argv) > 2 and sys.argv[2] == "full")

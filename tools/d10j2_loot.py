"""Loot walker for low-CL dungeon play when your AC already makes some monsters harmless.

    python tools/d10j2_loot.py GAME X Y [--harmless gnome,jackal,kobold,lemming] [--near N] [--max STEPS]

One key per call: re-plans a ustep BFS (known squares, round visible monsters, altars, traps,
doors) to X,Y after every step. Answers item prompts with 't' (take), gold is automatic.
STOPS (exit 2) BEFORE a step when a monster NOT in --harmless is within --near (default 4),
and AFTER any HP drop, a step that did not move, a level change, or a prompt that is not an
item take prompt. Exit 0 on arrival (an item on the goal square is taken).
Why (d10j2): at d10 AC 9 makes gnome/jackal/kobold blows 0, so stopping for them (as
d10h3_cwalk does) wastes the loot run; hobgoblins still hit 0-4 and must stop the walk.
Uses only get_state and send_keys.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame, ustep


def st(g):
    t = ugame.request(g, "get_state")["text"]
    return json.loads(t[t.index("{"):])


def main(a):
    g, x, y = a[0], int(a[1]), int(a[2])
    harmless = {"lemming"}
    near, most = 4, 200
    if "--harmless" in a:
        harmless |= set(a[a.index("--harmless") + 1].split(","))
    if "--near" in a:
        near = int(a[a.index("--near") + 1])
    if "--max" in a:
        most = int(a[a.index("--max") + 1])
    s = st(g)
    for _ in range(most):
        p = s["position"]
        if (p["x"], p["y"]) == (x, y):
            print("arrived", p, "HP", s["stats"]["hp"])
            return 0
        bad = [m for m in s["monsters"] if m["name"] not in harmless and m["distance"] <= near]
        if bad:
            print("stop: danger", [(m["name"], m["x"], m["y"]) for m in bad])
            return 2
        k = ustep.path(s, (x, y))
        if not k:
            print("no path")
            return 2
        hp, lvl = s["stats"]["hp"], s["dungeon_level"]
        ugame.request(g, "send_keys", {"keys": k[0]})
        s2 = st(g)
        msgs = " ".join(s2["messages"][-3:])
        if s2["input"]["kind"] == "prompt":
            if "staircase" in msgs and "s" in s2["input"].get("answers", []) and (x, y) != (s2["position"]["x"], s2["position"]["y"]):
                ugame.request(g, "send_keys", {"keys": "s"})  # stairs on the way: stay, walk on
                s2 = st(g)
            elif "take it" in msgs:
                ugame.request(g, "send_keys", {"keys": "t"})
                s2 = st(g)
                print("took", s2["messages"][-1])
            else:
                print("stop: prompt", msgs)
                return 2
        if s2["stats"]["hp"] < hp:
            print("stop: HP", hp, "->", s2["stats"]["hp"], msgs)
            return 2
        if s2["dungeon_level"] != lvl:
            print("stop: level changed", s2["dungeon_level"])
            return 2
        if s2["position"] == p:
            print("stop: did not move", msgs)
            return 2
        s = s2
    print("max steps")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

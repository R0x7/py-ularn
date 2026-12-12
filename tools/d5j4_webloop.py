"""Dungeon (not volcano) explore loop for a lance-of-death wielder who knows `web`.

    python tools/d5j4_webloop.py GAME [ROUNDS] [--minhp 0.6] [--take ?,B,!] [--skip X,Y;X,Y]

--skip: fetch wanted objects one at a time by position and never those squares (junk you dropped).

`web` with the lance wielded hits rnd(3)+2 times for 10,000 each, so it kills any non-demon
adjacent monster without a to-hit roll, for 1 SP (lemmings die without splitting).
Each round: web an adjacent monster (lance strike if SP is 0); else pick_up each --take kind;
else explore (doors_ok). STOPS (exit 2): HP below --minhp of max (checked after every call),
an unseen attacker, a demon name on screen, a prompt, a level change, or an odd skill result.
Exit 0 when explore reports `explored`. Never use it in the volcano (no probing).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

KEYS = {(0, 1): "j", (1, 0): "l", (0, -1): "k", (-1, 0): "h",
        (1, -1): "u", (-1, -1): "y", (1, 1): "n", (-1, 1): "b"}
OK = ("monster_appeared", "monster_adjacent", "max_steps", "attacked", "found")


def state(g):
    t = ugame.request(g, "get_state", {})["text"]
    return json.loads(t[t.index("{"):])


def skill(g, tool, args):
    t = ugame.request(g, tool, args)["text"]
    try:
        return json.loads(t[t.index("{"):t.index("\nStatus:")] if "\nStatus:" in t else t[t.index("{"):])
    except ValueError:
        return {"result": "?", "raw": t[:300]}


def bad(s, lvl, minhp):
    st = s["stats"]
    if s["input"]["kind"] != "command":
        return "prompt %s" % s["messages"][-2:]
    if s["dungeon_level"] != lvl:
        return "level changed"
    if st["hp"] < minhp * st["hp_max"]:
        return "hp %d" % st["hp"]
    if any(not x.get("seen", True) for x in s.get("attacked_by", [])):
        return "unseen attacker %s" % s["attacked_by"]
    if any("demon" in m for m in s["messages"][-4:]):
        return "demon message %s" % s["messages"][-4:]
    return None


def main(a):
    g = a[0]
    rounds = int(a[1]) if len(a) > 1 and a[1].isdigit() else 40
    minhp = float(a[a.index("--minhp") + 1]) if "--minhp" in a else 0.6
    take = (a[a.index("--take") + 1] if "--take" in a else "?,B,!").split(",")
    s = state(g)
    lvl = s["dungeon_level"]
    skip = {tuple(map(int, p.split(","))) for p in a[a.index("--skip") + 1].split(";")} if "--skip" in a else set()
    noweb = set()  # squares whose monster shrugged off web: strike it instead
    for _ in range(rounds):
        s = state(g)
        last = " ".join(s["messages"][-2:])
        if s["input"]["kind"] != "command" and "(i) ignore" in last:
            want = any(w in last for w in ("scroll", "potion", "book"))
            ugame.request(g, "send_keys", {"keys": "t" if want and "(t) take" in last else "i"})
            print("answered", "take" if want else "ignore", s["messages"][-2])
            continue
        why = bad(s, lvl, minhp)
        if why:
            print("stop:", why); return 2
        adj = [m for m in s.get("monsters", []) if m["distance"] == 1]
        if adj:
            m = adj[0]
            k = KEYS[(m["x"] - s["position"]["x"], m["y"] - s["position"]["y"])]
            if s["stats"]["spells"] >= 1 and (m["x"], m["y"]) not in noweb:
                ugame.cast(g, "web", k)
                if any((x["x"], x["y"], x["name"]) == (m["x"], m["y"], m["name"]) for x in state(g)["monsters"]):
                    noweb.add((m["x"], m["y"]))  # web did not kill it (burns/avoids/resists): melee it
            elif m["name"] in ("gelatinous cube", "rust monster", "disenchantress"):
                if s["stats"]["spells"] < 1 or "bal (fireball)" not in s["known_spells"]:
                    print("stop: web failed on", m["name"], "(melee would dull/rust the lance)"); return 2
                ugame.request(g, "send_keys", {"keys": "cbal", "multi_ok": True})  # fireball it instead
                ugame.request(g, "send_keys", {"keys": k})
            else:
                ugame.request(g, "send_keys", {"keys": k})
            print("kill", m["name"], k, state(g)["messages"][-1])
            continue
        moved = False
        if skip:  # fetch wanted objects one by one by position, never the skipped (dropped junk) squares
            want = sorted((o for o in s["objects"] if o["symbol"] in take and (o["x"], o["y"]) not in skip),
                          key=lambda o: o["distance"])
            targets = [{"x": o["x"], "y": o["y"], "doors_ok": True} for o in want[:1]]
        else:
            targets = [{"target": t, "doors_ok": True} for t in take]
        for args in targets:
            t = args.get("target", (args.get("x"), args.get("y")))
            r = skill(g, "pick_up", args)
            if r.get("result") in ("no_path", "not_found"):
                skip.add((args.get("x"), args.get("y")))
            if r.get("taken"):
                print("took", [x.get("name") for x in r["taken"]])
                moved = True
                break
            if r.get("result") in OK:
                moved = True
                break
            if r.get("result") not in ("done", "not_found", "no_path", "pack_full", "?"):
                print("pick_up", t, r.get("result"), r.get("raw", "")); return 2
            why = bad(state(g), lvl, minhp)
            if why:
                print("stop:", why); return 2
        if moved:
            continue
        r = skill(g, "explore", {"doors_ok": True})
        print("explore", r.get("result"), r.get("position"))
        if r.get("result") == "explored":
            return 0
        if r.get("result") not in OK:
            print(r.get("raw", "")); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

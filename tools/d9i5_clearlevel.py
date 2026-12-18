"""Explore-fight-loot loop for a dungeon level once your AC makes its monsters harmless.

    python tools/d9i5_clearlevel.py GAME [ROUNDS] [--minfrac 0.7] [--nolemfight]

Each round: `explore`; when it stops for a monster, `fight` (min_hp = minfrac); when the
level is explored, `pick_up` gold, gems, potions, scrolls, rings, books (one call each).
Stops (exit 2) when HP falls below minfrac of max, on any unseen-monster lock / refusal,
a level change, a prompt it did not expect, or a fight that lost HP twice in a row.
--nolemfight: when only lemmings are near, do not fight (lemming melee breeds a plague).
Use only where a blow from anything on the level cannot kill you (d9 DL2-4 at AC 24+).
Also stops when AC, WC, STR, a stat-bearing item or the inventory count drops (rust monsters,
nymph theft and ant drain silently wrecked d9 seed 11015's AC 28 kit with an earlier version).
Stops at once if a rust monster, disenchantress or nymph is visible.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

LOOT = ("gold", "ruby", "emerald", "sapphire", "diamond", "potion", "scroll", "ring", "book",
        "amulet", "chest", "belt", "orb", "lamp", "talisman", "scarab", "cube", "hammer", "slayer")


def call(g, tool, args=None):
    t = ugame.request(g, tool, args or {})["text"]
    i = t.find("{")
    if i < 0:
        return {"result": "refused", "text": t[:200]}
    try:
        return json.loads(t[i:t.rindex("}") + 1])
    except ValueError:
        return {"result": "unparsed", "text": t[:200]}


def st(g):
    return call(g, "get_state")


def main(a):
    g = a[0]
    rounds = int(a[1]) if len(a) > 1 and a[1].isdigit() else 40
    frac = float(a[a.index("--minfrac") + 1]) if "--minfrac" in a else 0.7
    nolem = "--nolemfight" in a
    s = st(g)
    lvl = s["dungeon_level"]
    bad = 0
    def kit(s):
        t = s["stats"]
        return (t["ac"], t["wc"], t["str"], len(s.get("inventory") or []))
    k0 = kit(s)
    for _ in range(rounds):
        if any(x < y for x, y in zip(kit(s), k0)):
            print("kit dropped (AC, WC, STR, items):", k0, "->", kit(s)); return 2
        bad_m = [m["name"] for m in s.get("monsters") or []
                 if any(w in m["name"] for w in ("rust monster", "disenchantress", "nymph"))]
        if bad_m:
            print("stop: item-wrecking monster visible:", bad_m); return 2
        if s["input"]["kind"] != "command":
            print("prompt", s["messages"][-1:]); return 2
        r = call(g, "explore")
        res = r.get("result")
        s = st(g)
        hp, mx = s["stats"]["hp"], s["stats"]["hp_max"]
        print("explore", res, "HP", hp, [(m["name"], m["distance"]) for m in s["monsters"][:4]])
        if s["dungeon_level"] != lvl:
            print("level changed"); return 2
        if hp < frac * mx or res in ("refused", "unparsed", "hurt", "blocked", "prompt", "teleported", "game_over"):
            print("stop:", res, r.get("text", "")); return 2
        if res in ("monster_appeared", "monster_adjacent", "no_path"):
            near = [m for m in s["monsters"] if m["distance"] <= 6]
            if nolem and all(m["name"] == "lemming" for m in near):
                if res == "no_path":
                    print("blocked by lemmings"); return 2
                continue
            h0 = hp
            f = call(g, "fight", {"min_hp": frac})
            s = st(g)
            print(" fight", f.get("result"), "HP", s["stats"]["hp"])
            bad = bad + 1 if s["stats"]["hp"] < h0 else 0
            if s["stats"]["hp"] < frac * mx or bad >= 2 or f.get("result") in ("refused", "low_hp", "hurt_at_range"):
                print("stop after fight"); return 2
            continue
        if res == "explored":
            for o in list(s["objects"]):
                if any(w in o["name"] for w in LOOT) and "mirror" not in o["name"]:
                    for _try in range(4):
                        p = call(g, "pick_up", {"x": o["x"], "y": o["y"]})
                        if p.get("result") not in ("monster_adjacent", "attacked", "monster_appeared"):
                            break
                        h0 = st(g)["stats"]["hp"]
                        f = call(g, "fight", {"min_hp": frac})
                        if st(g)["stats"]["hp"] < h0 or f.get("result") in ("refused", "low_hp", "hurt_at_range"):
                            print(" fight during pickup lost HP / refused:", f.get("result")); return 2
                    s = st(g)
                    print(" pick", o["name"], p.get("result"), "HP", s["stats"]["hp"])
                    if p.get("result") == "pack_full" or s["stats"]["hp"] < frac * mx:
                        return 2
                    if s["dungeon_level"] != lvl:
                        return 2
            print("level done"); return 0
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

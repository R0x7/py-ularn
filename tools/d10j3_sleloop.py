"""d10j3 variant of d6h2_dlloop.py: casts `sle` (not web) at adjacent monsters; with the lance wielded
sle hits rnd(3)+1 times for 10,000, no to-hit roll. Skips sle on its immune list (SLE_IMMUNE below)
and strikes those instead (dragons too: sle is fine on red/white etc.).

Original doc: Dungeon (not volcano) clear-and-loot loop for a lance wielder with high AC.

    python tools/d6h2_dlloop.py GAME [ROUNDS] [--minhp 0.7] [--noexplore] [--nopick] [--skip X,Y;..] [--nounknownpotions]

Each round, in order:
  1. a monster adjacent: if you know `web` it is cast at it (with the lance wielded, web kills any
     non-demon except dragons/cubes/ice lizards/stalkers for 1 SP, no to-hit roll, lemmings do not split);
     else a lemming is shot with `mle`; anything else is struck once with its direction key;
  2. else pick_up (everything known; junk you dropped is skipped via --skip X,Y;X,Y);
  3. else explore (doors_ok, max 200 steps).
STOPS (exit 2): HP below --minhp of max (checked after every call), an unseen attacker,
a 'demon'/'tickles'/'missed the' message for a monster the map does not show, a prompt
left open, a level change, a monster in AVOID adjacent (rust monster, disenchantress,
gelatinous cube: they dull the lance), pack full, or explore reporting `explored`
(exit 0). Never use it in the volcano.
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

DIRS = {(-1, 0): "h", (1, 0): "l", (0, -1): "k", (0, 1): "j", (-1, -1): "y", (1, -1): "u", (-1, 1): "b", (1, 1): "n"}
SLE_IMMUNE = {"floating eye", "zombie", "gelatinous cube", "violet fungus", "wraith", "xorn", "poltergeist",
              "disenchantress", "yellow mold", "water lord", "spirit naga", "silver dragon", "platinum dragon"}
AVOID = {"rust monster", "disenchantress", "gelatinous cube"}
JUNK = ("fortune cookie", "leather armor", "ring mail", "studded", "forgetfulness", "gold detection",
        "haste monsters", "undead protection", "dagger", "spear", "flail", "battle axe", "blank paper",
        "potion of water", "dizziness", "blindness", "confusion", "potion of poison", "potion of sleep",
        "monster healing", "create monster", "boulder", "ring of protection")


def main(a):
    g = a[0]
    rounds = int(a[1]) if len(a) > 1 and a[1].isdigit() else 50
    minhp = float(a[a.index("--minhp") + 1]) if "--minhp" in a else 0.7
    skip = set()
    if "--skip" in a:
        skip = {tuple(int(v) for v in p.split(",")) for p in a[a.index("--skip") + 1].split(";") if p}

    def st():
        t = ugame.request(g, "get_state", {})["text"]
        return json.loads(t[t.index("{"):])

    def skill(tool, args):
        t = ugame.request(g, tool, args)["text"]
        if "{" not in t:
            return {"result": "text", "text": t[:200]}
        return json.JSONDecoder().raw_decode(t[t.index("{"):])[0]

    s = st()
    lvl = s["dungeon_level"]
    for r in range(rounds):
        s = st()
        st_ = s["stats"]
        if s.get("outcome"):
            print("OUTCOME", s["outcome"]); return 2
        if s["dungeon_level"] != lvl:
            print("level changed", s["dungeon_level"]); return 2
        if s["input"]["kind"] != "command":
            ans = s["input"].get("answers", [])
            if "s" in ans and "stay here" in s["messages"][-1]:   # standing on stairs: the prompt comes back
                ugame.request(g, "send_keys", {"keys": "s"})
                continue
            if "t" in ans and "i" in ans and "take it" in s["messages"][-1]:   # an item under you
                ugame.request(g, "send_keys", {"keys": "i"})
                continue
            print("prompt", s["messages"][-2:], s["input"]); return 2
        if st_["hp"] < minhp * st_["hp_max"]:
            print("low hp", st_["hp"], st_["hp_max"]); return 2
        if any(not x.get("seen", True) for x in s.get("attacked_by", [])):
            print("UNSEEN attacker", s["attacked_by"]); return 2
        msg = " ".join(s["messages"][-3:]).lower()
        if "demon" in msg or "tickles" in msg:
            print("DEMON message", msg); return 2
        x, y = s["position"]["x"], s["position"]["y"]
        adj = [m for m in s["monsters"] if m["distance"] <= 1]
        if adj:
            m = adj[0]
            d = DIRS[(m["x"] - x, m["y"] - y)]
            if m["name"] in AVOID and (st_["spells"] < 1 or m["name"] in SLE_IMMUNE):
                print("AVOID adjacent", m["name"]); return 2
            webok = any(k.startswith("sle") for k in s.get("known_spells", [])) and m["name"] not in SLE_IMMUNE
            spell = "sle" if webok else ("mle" if m["name"] == "lemming" else None)
            if spell and st_["spells"] >= 1 and True:
                hp = st_["hp"]
                o = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "ugame.py"),
                                    "cast", g, spell, d], capture_output=True, text=True).stdout
                print(spell, m["name"], o.strip().split("\n")[-1][:60])
            else:
                hp = st_["hp"]
                ugame.request(g, "send_keys", {"keys": d})
                s2 = st()
                print("strike", m["name"], s2["messages"][-1][:60])
                if s2["stats"]["hp"] < hp:
                    print("  hp", hp, "->", s2["stats"]["hp"])
            continue
        if "--nopick" not in a:
            items = [o for o in s["objects"] if o.get("symbol") not in (None,)
                     and (o["x"], o["y"]) not in skip
                     and not any(w in o["name"].lower() for w in
                                 ("altar", "trap", "pit", "door", "elevator", "teleport", "throne", "staircase",
                                  "fountain", "mirror", "statue", "entrance", "shaft", "chest"))]
            items = [o for o in items if not any(j in o["name"].lower() for j in JUNK)
                     and not ("--nounknownpotions" in a and o["name"] == "a magic potion")]
            if items:
                o = min(items, key=lambda o: o["distance"])
                res = skill("pick_up", {"doors_ok": True, "x": o["x"], "y": o["y"]})
                tk = [t["name"] for t in res.get("taken", [])]
                print("pick_up", o["name"], res.get("result"), tk)
                if res.get("result") == "pack_full":
                    print("pack full"); return 2
                if res.get("result") in ("monster_appeared", "monster_adjacent", "attacked", "hurt") \
                        or (res.get("result") == "done" and tk):
                    continue
                skip.add((o["x"], o["y"]))   # could not take it: do not try again
                continue
        if "--noexplore" in a:
            print("nothing to pick up"); return 0
        res = skill("explore", {"doors_ok": True, "max_steps": 200})
        print("explore", res.get("result"), res.get("steps"), [d["name"] for d in res.get("discovered", [])][:6])
        if res.get("result") == "explored":
            return 0
        if res.get("result") not in ("monster_appeared", "monster_adjacent", "max_steps", "found", "attacked",
                                     "prompt", "blocked", "hurt"):
            print("stop on", res.get("result")); return 2
        if res.get("result") == "blocked":
            print("blocked (unseen?) stop"); return 2
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

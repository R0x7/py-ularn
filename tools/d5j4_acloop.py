"""Early dungeon loop for a character whose AC already makes the level's monsters harmless.

    python tools/d5j4_acloop.py GAME [ROUNDS] [--weak jackal,kobold,...] [--minhp 0.7]

Each round: if a monster from the WEAK list is adjacent, strike it with its direction key;
else `pick_up` (doors_ok), else `explore` (doors_ok). Use it only on random (non-canned)
levels, where doors are not trapped, and only once the monsters' blows do 0 at your AC.
STOPS (exit 2): any HP below the --minhp fraction, a visible non-WEAK monster (
lemmings are walked past, never meleed), a prompt, a level change, an unseen attacker, or a skill
result other than the routine ones. Exit 0 when explore reports `explored`.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

KEYS = {(0, 1): "j", (1, 0): "l", (0, -1): "k", (-1, 0): "h",
        (1, -1): "u", (-1, -1): "y", (1, 1): "n", (-1, 1): "b"}
WEAK = "jackal,kobold,gnome,hobgoblin,giant rat,orc,bat,troglodyte"


def state(g):
    t = ugame.request(g, "get_state", {})["text"]
    return json.loads(t[t.index("{"):])


def skill(g, tool, args):
    t = ugame.request(g, tool, args)["text"]
    try:
        return json.loads(t[t.index("{"):t.index("\nStatus:")] if "\nStatus:" in t else t[t.index("{"):])
    except ValueError:
        return {"result": "?", "raw": t[:300]}


def main(a):
    g = a[0]
    rounds = int(a[1]) if len(a) > 1 and a[1].isdigit() else 20
    weak = set((a[a.index("--weak") + 1] if "--weak" in a else WEAK).split(","))
    minhp = float(a[a.index("--minhp") + 1]) if "--minhp" in a else 0.7
    s = state(g)
    lvl = s["dungeon_level"]
    for _ in range(rounds):
        s = state(g)
        st = s["stats"]
        if s["input"]["kind"] != "command":
            print("stop: prompt", s["messages"][-2:]); return 2
        if s["dungeon_level"] != lvl:
            print("stop: level changed"); return 2
        if st["hp"] < minhp * st["hp_max"]:
            print("stop: hp", st["hp"]); return 2
        if any(not x.get("seen", True) for x in s.get("attacked_by", [])):
            print("stop: unseen attacker", s["attacked_by"]); return 2
        mons = s.get("monsters", [])
        bad = [m for m in mons if m["name"] not in weak and m["name"] != "lemming"]
        if bad:
            print("stop: monster", [(m["name"], m["x"], m["y"], m["distance"]) for m in bad]); return 2
        adj = [m for m in mons if m["name"] != "lemming" and m["distance"] == 1]
        if adj:
            # strike it with its direction key (`fight` swings at adjacent lemmings too)
            m = adj[0]
            k = KEYS[(m["x"] - s["position"]["x"], m["y"] - s["position"]["y"])]
            ugame.request(g, "send_keys", {"keys": k})
            print("hit", m["name"], k)
            continue
        r = skill(g, "pick_up", {"doors_ok": True})
        if r.get("taken") or r.get("gold_gained"):
            print("took", [t.get("name") for t in r.get("taken", [])], r.get("gold_gained"))
        if r.get("result") in ("done", "not_found", "no_path", "pack_full"):
            r = skill(g, "explore", {"doors_ok": True})
            print("explore", r.get("result"), r.get("position"), [(m["name"], m["distance"]) for m in r.get("monsters", [])])
            if r.get("result") == "explored":
                return 0
            if r.get("result") not in ("monster_appeared", "monster_adjacent", "found", "max_steps", "attacked"):
                return 2
        elif r.get("result") not in ("monster_appeared", "monster_adjacent", "max_steps", "attacked"):
            print("pick_up", r.get("result"), r.get("raw", "")); return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

"""Early-game DL1 loop: dexplore, missile adjacent lemmings, rest to full HP+SP, repeat.

    python tools/d5i5_dl1loop.py GAME [ROUNDS]

Each round: if a lemming is adjacent and SP >= 1, cast mle at it (bridge cast: the direction is
sent only on a real direction prompt). Then rest until HP and SP are full. Then run
tools/dexplore.py (door-free, items taken) for up to 60 steps.
STOPS (exit 2): any visible non-lemming monster, HP below max after a rest, a prompt,
dexplore stopping for a reason other than a lemming, or a level change. Exit 0 when dexplore
reports nothing left.
Env DEXPLORE_ARGS adds dexplore options, e.g. DEXPLORE_ARGS="--radius 99" once AC makes the level safe. Only uses get_state and normal game keys.
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

KEYS = {(0, 1): "j", (1, 0): "l", (0, -1): "k", (-1, 0): "h",
        (1, -1): "u", (-1, -1): "y", (1, 1): "n", (-1, 1): "b"}


def st(g):
    t = ugame.request(g, "get_state", {})["text"]
    return json.loads(t[t.index("{"):])


def main(g, rounds):
    lvl = st(g)["dungeon_level"]
    for r in range(rounds):
        s = st(g)
        if s["dungeon_level"] != lvl:
            print("level changed"); return 2
        if (s.get("input") or {}).get("kind") != "command":
            print("prompt", s.get("messages")); return 2
        px, py = s["position"]["x"], s["position"]["y"]
        mons = s.get("monsters", [])
        bad = [m for m in mons if "lemming" not in m["name"] and m["distance"] <= 6]
        if bad:
            print("NON-LEMMING:", bad); return 2
        adj = [m for m in mons if max(abs(m["x"] - px), abs(m["y"] - py)) == 1]
        if adj and s["stats"]["spells"] >= 1:
            m = adj[0]
            k = KEYS[(m["x"] - px, m["y"] - py)]
            out = ugame.cast(g, "mle", k)
            print("mle", k, out["text"].splitlines()[-2:])
            continue
        if s["stats"]["hp"] < s["stats"]["hp_max"] or s["stats"]["spells"] < s["stats"]["spells_max"]:
            out = ugame.request(g, "rest", {"until": "both"})
            t = out["text"]
            res = json.loads(t[t.index("{"):t.index("\n}\n") + 2]) if "{" in t else {}
            print("rest", res.get("result"), res.get("turns"))
            s = st(g)
            if res.get("result") not in ("rested",) and s["stats"]["hp"] < s["stats"]["hp_max"]:
                print("rest stopped:", res.get("result"), s.get("monsters")); return 2
            if [m for m in s.get("monsters", []) if "lemming" not in m["name"] and m["distance"] <= 6]:
                print("monster after rest", s["monsters"]); return 2
            if res.get("result") != "rested":
                continue
        p = subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), "dexplore.py"), g, "60"] + os.environ.get("DEXPLORE_ARGS", "").split(),
                           capture_output=True, text=True)
        tail = p.stdout.strip().splitlines()[-3:]
        print("dexplore", p.returncode, tail)
        if p.returncode == 0 and any("explored" in x for x in tail):
            return 0
        if p.returncode != 0 and not any("lemming" in x for x in tail):
            s = st(g)
            if [m for m in s.get("monsters", []) if "lemming" not in m["name"] and m["distance"] <= 6] or s["stats"]["hp"] < s["stats"]["hp_max"] \
                    or (s.get("input") or {}).get("kind") != "command" or s["dungeon_level"] != lvl:
                return 2
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 20))

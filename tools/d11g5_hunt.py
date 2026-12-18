"""Hunt monsters whose blows do 0 at your AC, in melee, one key per call (d11 DL1 at AC 8).

    python tools/d11g5_hunt.py GAME [MAXTURNS] [--harmless jackal,kobold,gnome] [--radius R]
                               [--home X,Y] [--danger hobgoblin,orc] [--dangerdist 7]
                               [--patrol X,Y;X,Y;...]

At d11 AC 8 makes jackal/kobold/gnome blows 0 (blow = d+rnd(d)+level-AC with d=3), but
melee hits only the ~7% floor at CL1 (2 damage), so each kill takes ~30-60 swings.
Each turn: get_state; STOP (exit 2) on any HP loss, a prompt, a visible danger monster
within --dangerdist, or a non-harmless non-lemming adjacent. If a harmless monster is
adjacent, swing at it (its direction key). Otherwise walk one step (ustep BFS over known
squares, round monsters/doors/traps) toward the nearest visible harmless monster that is
within --radius of --home (default: where you start). Exit 0 when none is left in reach,
or with --patrol, walk the waypoints in a loop (one lap) between hunts, so monsters on a dark
level come into view.
Lemmings are never struck (a miss breeds one). Uses only get_state and send_keys.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402
from ustep import state, path, KEYS  # noqa: E402


def arg(a, k, d):
    return a[a.index(k) + 1] if k in a else d


def main(a):
    g = a[0]
    maxt = int(a[1]) if len(a) > 1 and a[1].isdigit() else 400
    harmless = arg(a, "--harmless", "jackal,kobold,gnome").split(",")
    danger = arg(a, "--danger", "hobgoblin,orc,troglodyte,giant ant,floating eye,snake,centipede").split(",")
    dd = int(arg(a, "--dangerdist", "7"))
    radius = int(arg(a, "--radius", "15"))
    s = state(g)
    home = tuple(int(v) for v in arg(a, "--home", "%d,%d" % (s["position"]["x"], s["position"]["y"])).split(","))
    hp = s["stats"]["hp"]
    patrol = [tuple(int(v) for v in w.split(",")) for w in arg(a, "--patrol", "").split(";") if w]
    wp = 0
    for _ in range(maxt):
        s = state(g)
        st = s["stats"]
        if s.get("outcome"):
            print("game over", s["outcome"]); return 2
        if st["hp"] < hp:
            print("HP drop", hp, "->", st["hp"], s["messages"][-3:]); return 2
        hp = st["hp"]
        if s["input"]["kind"] != "command":
            print("prompt", s["messages"][-2:]); return 2
        x, y = s["position"]["x"], s["position"]["y"]
        mons = [m for m in s["monsters"] if m["name"] != "lemming"]
        for m in mons:
            dist = max(abs(m["x"] - x), abs(m["y"] - y))
            if any(n in m["name"] for n in danger) and dist <= dd:
                print("danger", m["name"], m["x"], m["y"], "dist", dist); return 2
            if dist <= 1 and m["name"] not in harmless:
                print("adjacent non-harmless", m["name"]); return 2
        adj = [m for m in mons if max(abs(m["x"] - x), abs(m["y"] - y)) <= 1 and (m["x"], m["y"]) != (x, y)]
        if adj:
            m = adj[0]
            k = KEYS[(m["x"] - x, m["y"] - y)]
            r = ugame.request(g, "send_keys", {"keys": k, "attack_ok": True})
            if not r.get("ok", True):
                print("refused", r.get("text", "")[:200]); return 2
            continue
        targets = [m for m in mons if m["name"] in harmless
                   and max(abs(m["x"] - home[0]), abs(m["y"] - home[1])) <= radius
                   and (m["x"], m["y"]) != (x, y)]
        best = None
        for m in sorted(targets, key=lambda m: m["distance"]):
            p = path(s, (m["x"], m["y"]))
            if p and (best is None or len(p) < len(best[1])):
                best = (m, p)
        if not best and patrol and wp < len(patrol):
            if (x, y) == patrol[wp]:
                wp += 1
                continue
            p = path(s, patrol[wp])
            if not p:
                print("no path to waypoint", patrol[wp]); wp += 1; continue
            best = (None, p)
        if not best:
            print("no target in reach at", (x, y), "XP", st.get("experience"), "CL", st["level"]); return 0
        k = best[1][0]
        r = ugame.request(g, "send_keys", {"keys": k})
        if not r.get("ok", True):
            print("refused", r.get("text", "")[:200]); return 2
        s2 = state(g)
        if (s2["position"]["x"], s2["position"]["y"]) == (x, y) and s2["turns"] == s["turns"]:
            print("step did not happen", s2["messages"][-2:]); return 2
    print("maxturns"); return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

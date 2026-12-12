"""No-breed lemming farm: melee lemmings only while they cannot breed.

    python tools/lemfarm.py GAME [MAXTURNS] [--strike jackal,kobold,gnome] [--cl N]

A hit or miss on a lemming breeds a new one 41% of the time, but the new lemming is
placed on a free square NEXT TO THE PLAYER (monster.createmonster). So stand in a
dead end / corner where every open neighbour square holds a lemming: then no breeding
is possible and missed swings cost nothing (lemmings never hurt). At d5 a CL1-3 Rogue
hits a lemming ~6% of swings (rnd(71)<5), so it is slow (~17 turns per XP) but safe.
Each turn: if every non-wall neighbour is occupied by a lemming, swing at one; else wait
('.') for the trailing plague to fill the gap. Strikes a listed weak monster when it is
adjacent (it must be one whose blows do 0 at your AC). Stops (exit 2) on any HP loss, any
other non-lemming within 3 squares, a prompt; exit 0 at CL N or MAXTURNS.
--fortress: keep farming while a non-lemming is near as long as every open neighbour holds a
lemming (a map corner in town, 3 neighbours, is such a fortress). Map edges count as walls.
--breedfill: also swing with 1-2 open neighbours while no non-lemming is within 3 (breeding refills them).
--gap N: with --breedfill, the most open (lemming-free) neighbours to still swing with (default 2).
--maxidle N: stop after N waits in a row with nothing to swing at (default 60; d8i2 lost 1,500 turns idling).
Only uses get_state.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

KEYS = {(0, 1): "j", (1, 0): "l", (0, -1): "k", (-1, 0): "h",
        (1, -1): "u", (-1, -1): "y", (1, 1): "n", (-1, 1): "b"}


def state(g):
    t = ugame.request(g, "get_state", {})["text"]
    return json.loads(t[t.index("{"):])


def main(a):
    g = a[0]
    n = int(a[1]) if len(a) > 1 and a[1].isdigit() else 500
    strike = a[a.index("--strike") + 1].split(",") if "--strike" in a else []
    cl = int(a[a.index("--cl") + 1]) if "--cl" in a else 99
    fortress = "--fortress" in a
    breedfill = "--breedfill" in a
    gap = int(a[a.index("--gap") + 1]) if "--gap" in a else 2
    maxidle = int(a[a.index("--maxidle") + 1]) if "--maxidle" in a else 60
    idle = 0
    s = state(g)
    t0 = s["turns"]
    while s["turns"] - t0 < n:
        if s["input"]["kind"] != "command":
            print("prompt", s["messages"][-2:])
            return 2
        if s["stats"].get("level", 0) >= cl:
            print("reached CL", cl)
            return 0
        x, y = s["position"]["x"], s["position"]["y"]
        mons = {(m["x"], m["y"]): m for m in s["monsters"]}
        bad = [m for m in s["monsters"] if m["name"] != "lemming" and m["distance"] <= 3]
        adjbad = [m for m in bad if m["distance"] == 1 and m["name"] in strike]
        H, W = len(s["map"]), len(s["map"][0])
        opn = [(x + dx, y + dy) for dx, dy in KEYS
               if 0 <= x + dx < W and 0 <= y + dy < H and s["map"][y + dy][x + dx] not in "#D "]
        sealed = all(c in mons and mons[c]["name"] == "lemming" for c in opn)
        # --fortress: a non-lemming further off cannot reach you while every open neighbour holds a lemming
        if [m for m in bad if m["name"] not in strike] and not (fortress and sealed):
            print("monster", [(m["name"], m["x"], m["y"]) for m in bad])
            return 2
        hp = s["stats"]["hp"]
        if adjbad:
            m = adjbad[0]
            k = KEYS[(m["x"] - x, m["y"] - y)]
        else:
            lem = [c for c in opn if c in mons and mons[c]["name"] == "lemming"]
            # --breedfill: with only lemmings near, swing even with a gap: a bred lemming fills the gap
            # (lemmings next to you never move, so a gap behind them can stay open for ever)
            if lem and (len(lem) == len(opn) or (breedfill and len(opn) - len(lem) <= gap and not bad)):
                c = lem[0]
                k = KEYS[(c[0] - x, c[1] - y)]
            else:
                k = "."
        idle = idle + 1 if k == "." else 0
        if idle > maxidle:
            print("idle", maxidle, "turns: nothing to swing at")
            return 2
        ugame.request(g, "send_keys", {"keys": k})
        s2 = state(g)
        if s2["stats"]["hp"] < hp:
            print("hurt", s2["stats"]["hp"], s2["messages"][-3:])
            return 2
        if (s2["position"]["x"], s2["position"]["y"]) != (x, y):
            print("moved?!", s2["position"])
            return 2
        s = s2
    print("turns done; CL", s["stats"].get("level"), "XP", s["stats"].get("experience"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

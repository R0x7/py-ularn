"""Walk to X,Y through a lemming plague (d3+ levels and town fill with breeding lemmings).

    python tools/lemwalk.py GAME X Y [--minsp N] [--max STEPS] [--strike]

Plans a BFS over known squares (tools/ustep.path) treating lemmings as passable and
every other visible monster, altar, trap, pit, door and throne as a wall (the goal is
always allowed). Re-plans after every step. When a lemming stands on the next square it
fires magic missile at it (the missile goes on down the line and kills several) if SP >=
--minsp (default 2), else swings at it. With --strike it also swings at a weak non-lemming
(jackal, kobold, gnome, hobgoblin, giant rat) on the next square.
STOPS (exit 2) on: any other non-lemming monster within 2 squares, an HP loss of 20% of max
in one step, an altar or unknown prompt (exit 0 if at the goal, prompt left for you), no path,
a level change. Stairs and item prompts on the way are answered stay / ignore.
Only uses get_state (what the player sees).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402
import ustep  # noqa: E402

WEAK = ("jackal", "kobold", "gnome", "hobgoblin", "giant rat")


def main(argv):
    game, gx, gy = argv[0], int(argv[1]), int(argv[2])
    minsp = int(argv[argv.index("--minsp") + 1]) if "--minsp" in argv else 2
    most = int(argv[argv.index("--max") + 1]) if "--max" in argv else 300
    strike = "--strike" in argv
    s = ustep.state(game)
    level = s["dungeon_level"]
    for _ in range(most):
        p = (s["position"]["x"], s["position"]["y"])
        if p == (gx, gy):
            print("arrived", p, "T", s["turns"])
            return 0
        if s["input"]["kind"] != "command":
            ans = s["input"].get("answers") or []
            if any("altar" in m for m in s["messages"][-3:]) or not ({"s", "i"} & set(ans)):
                print("prompt", s["messages"][-2:])
                return 2
            # stairs / item on the way: stay / ignore, then go on
            ugame.request(game, "send_keys", {"keys": "s" if "s" in ans else "i"})
            s = ustep.state(game)
            continue
        mons = {(m["x"], m["y"]): m for m in s["monsters"]}
        near = [m for m in s["monsters"] if m["name"] != "lemming" and m["distance"] <= 2
                and not (strike and m["name"] in WEAK)]
        if near:
            print("monster", [(m["name"], m["x"], m["y"]) for m in near])
            return 2
        avoid = [c for c, m in mons.items() if m["name"] != "lemming" and not (strike and m["name"] in WEAK)]
        keys = ustep.path(s, (gx, gy), avoid=avoid, through=True)
        if not keys:
            print("no path from", p)
            return 2
        k = keys[0]
        d = ustep.DELTA[k]
        nxt = (p[0] + d[0], p[1] + d[1])
        hp = s["stats"]["hp"]
        if nxt in mons:
            if mons[nxt]["name"] == "lemming" and s["stats"]["spells"] >= minsp:
                ugame.cast(game, "mle", k)
            else:
                ugame.request(game, "send_keys", {"keys": k})
        else:
            ugame.request(game, "send_keys", {"keys": k})
        s = ustep.state(game)
        if s["dungeon_level"] != level:
            print("level changed to", s["dungeon_level"])
            return 2
        if hp - s["stats"]["hp"] >= 0.2 * s["stats"]["hp_max"]:
            print("hurt", hp, "->", s["stats"]["hp"], s["messages"][-2:])
            return 2
    print("max steps", (s["position"]["x"], s["position"]["y"]))
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

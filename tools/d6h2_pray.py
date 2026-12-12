"""Altar prayer loop with no walking skills (works at max HP <= 20 and without stealth).

    python tools/d6h2_pray.py GAME N ONKEY OFFKEY [--gift G | --auto] [--near N]

--near N: stop if a non-lemming is within N squares (default 3; use 1 under stealth with a
known sleeper close by, since prayers never wake it).

Stand on the altar square (prompt up) or on the square from which ONKEY steps onto it;
OFFKEY steps back off. Each prayer: answer 'p', 'm', the gift (default 50), then step off
and on again to bring the prompt back. Before every prayer it checks with get_state:
gold is >= gift and the gift >= gold/10 (both altar checks of dungeon_obj.py pass),
no non-lemming monster within 3, HP not below the last value. Stops (exit 2) on any
HP drop, an odd message (insult, summon, aggravate, 'You have been'), a missing prompt
(an adjacent lemming suppresses it), or too little gold. Always ends OFF the altar so no
prompt is left pending. Prints each prayer's last message (blessings show the plus gained).
Unlike tools/altar_engine.py it never calls travel_to (refused at HP <= 20 / ignore_monsters
without stealth); refill gold yourself in a separate call.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402


DIRS = {"h": (-1, 0), "l": (1, 0), "k": (0, -1), "j": (0, 1), "y": (-1, -1), "u": (1, -1), "b": (-1, 1), "n": (1, 1)}
BACK = {"h": "l", "l": "h", "k": "j", "j": "k", "y": "n", "n": "y", "u": "b", "b": "u"}


def free_off(s, pref):
    """A step off the altar onto known floor with no monster on it (a lemming there would be attacked)."""
    x, y = s["position"]["x"], s["position"]["y"]
    occ = {(m["x"], m["y"]) for m in s["monsters"]}
    objs = {(o["x"], o["y"]) for o in s["objects"]}
    for k in [pref] + [k for k in DIRS if k != pref]:
        nx, ny = x + DIRS[k][0], y + DIRS[k][1]
        if 0 <= nx < 67 and 0 <= ny < 17 and s["map"][ny][nx] not in "#D " and (nx, ny) not in occ \
                and (nx, ny) not in objs:
            return k
    return None


def main(a):
    g, n, on, off = a[0], int(a[1]), a[2], a[3]
    gift = int(a[a.index("--gift") + 1]) if "--gift" in a else 50
    near = int(a[a.index("--near") + 1]) if "--near" in a else 3

    def st():
        t = ugame.request(g, "get_state", {})["text"]
        return json.loads(t[t.index("{"):])

    def keys(k):
        ugame.request(g, "send_keys", {"keys": k})
        return st()

    s = st()
    hp = s["stats"]["hp"]
    rc = 0
    for i in range(n):
        ans = s["input"].get("answers", [])
        if s["input"]["kind"] == "command":
            x, y = s["position"]["x"], s["position"]["y"]
            tgt = (x + DIRS[on][0], y + DIRS[on][1])
            if s["stats"]["gold"] < max(gift if "--auto" not in a else 50, 50):
                print("out of gold (not stepping on)", s["stats"]["gold"]); break
            if any((m["x"], m["y"]) == tgt for m in s["monsters"]):
                print("a monster stands on the altar", tgt); rc = 2; break
            s = keys(on)
            ans = s["input"].get("answers", [])
        if "p" not in ans:
            print("no altar prompt", s["messages"][-2:]); rc = 2; break
        gold = s["stats"]["gold"]
        if "--auto" in a:   # gift = max(50, gold before paying / 10, rounded up)
            gift = max(50, -(-gold // 10))
        bad = [m for m in s["monsters"] if m["name"] != "lemming" and m["distance"] <= near]
        if gold < gift or gift * 10 < gold or bad or s["stats"]["hp"] < hp:
            print("stop before prayer: gold", gold, "monsters", [(m["name"], m["distance"]) for m in bad],
                  "hp", s["stats"]["hp"]); rc = 2; break
        s = keys("p")
        if "m" not in s["input"].get("answers", []) and s["input"]["kind"] != "prompt":
            print("unexpected after p", s["messages"][-2:]); rc = 2; break
        s = keys("m")
        s = keys("%d<enter>" % gift)
        msg = " | ".join(s["messages"][-2:])
        print(i, "T", s["turns"], "gold", s["stats"]["gold"], "AC", s["stats"]["ac"], msg)
        low = msg.lower()
        if any(w in low for w in ("insult", "cheapskate", "aggravat", "summon", "appears", "angry")) \
                or s["stats"]["hp"] < hp:
            rc = 2; break
        if s["input"]["kind"] != "command":   # prompt still up after the gift: leave it with a step
            pass
        k = free_off(s, off)
        if k is None:
            print("no free square to step off to"); rc = 2; break
        s = keys(k)
        if s["input"]["kind"] != "command":
            print("prompt after stepping off", s["messages"][-2:]); rc = 2; break
        on = BACK[k]
        hp = s["stats"]["hp"]
    if s["input"]["kind"] != "command" and "p" in s["input"].get("answers", []):
        k = free_off(s, off)
        if k:
            s = keys(k)
    print("end pos", s["position"], "input", s["input"]["kind"], "gold", s["stats"]["gold"])
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

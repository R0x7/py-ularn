"""Beam search over key tokens by fork trials (swarm/tools/forklab.py) on a daemon-less game.
usage: forkbeam.py GAME play KEYS [MARK]          send keys for real, print the brief
       forkbeam.py GAME beam LEVEL X,Y TOKENS DEPTH [WIDTH] [MINHP]
             TOKENS comma separated (e.g. Z,cmle,h); finds key strings that end on LEVEL
             (H, V1..V5) with the least turn + Chebyshev distance to X,Y; only strings containing $MUST count; trials that die,
             fall under MINHP or end at a prompt are dropped."""
import json, os, random, sys
sys.path.insert(0, "/home/user/py-ularn")
from swarm.tools.forklab import ForkLab


def short(b):
    return {k: b.get(k) for k in ("turn", "level", "x", "y", "hp", "sp", "xl", "gold", "effects", "input", "messages", "monsters", "outcome")}


def beam(f, level, to, tokens, depth, width=60, minhp=1):
    front, best, seen = [""], [], set()
    for d in range(depth):
        cand = [p + t for p in front for t in tokens]
        nxt = []
        for r in f.trials(cand):
            b = r.get("brief")
            if not b or r.get("over") or b.get("outcome") or b["hp"] < minhp:
                continue
            kind = b["input"]["kind"] if isinstance(b.get("input"), dict) else b.get("input")
            if kind != "command":
                continue
            sig = (b["turn"], b["level"], b["x"], b["y"], b["hp"], r["keys"].count("Z"))
            dist = max(abs(b["x"] - to[0]), abs(b["y"] - to[1]))
            if b["level"] == level and os.environ.get("MUST", "") in r["keys"]:
                best.append((b["turn"] + dist, b["turn"], dist, b["hp"], r["keys"], (b["x"], b["y"])))
            must = os.environ.get("MUST", "") in r["keys"]
            if sig + (must,) in seen:
                continue
            seen.add(sig + (must,))
            lv = 0 if b["level"] == "H" else int(b["level"][1:])
            # not yet there: 4 turns per level of distance, 6 for the thing still to do
            nxt.append((b["turn"] + (dist / 4 if b["level"] == level else 4 * abs(lv - (0 if level == "H" else int(level[1:]))) + 8)
                        + (0 if must else 6), random.random(), r["keys"]))
        nxt.sort()
        front = [k for _, _, k in nxt[:width]]
        print("depth", d + 1, "cand", len(cand), "alive", len(nxt), "goals", len(best), flush=True)
        if not front:
            break
    return sorted(best)[:8]


if __name__ == "__main__":
    f = ForkLab(sys.argv[1], jobs=4)
    if sys.argv[2] == "play":
        b = f.keys(sys.argv[3])["brief"]
        if len(sys.argv) > 4:
            f.mark(sys.argv[4])
        print(json.dumps(short(b)))
    else:
        to = tuple(int(v) for v in sys.argv[4].split(","))
        for row in beam(f, sys.argv[3], to, sys.argv[5].split(","), int(sys.argv[6]),
                        int(sys.argv[7]) if len(sys.argv) > 7 else 60, int(sys.argv[8]) if len(sys.argv) > 8 else 1):
            print(row)

"""Run tools/cexplore.py, treating bumped invisible-prince squares as monsters (walls).

    python tools/d10j3_cxavoid.py GAME MAP --avoid X,Y[;X,Y...] [cexplore options]

cexplore plans round visible monsters only, so after a bump ("You missed the demon
prince") it walks straight back into the same square. This wraps its state() to add
each --avoid square as a fake monster (distance 99, so --near never trips on it).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cexplore  # noqa: E402

args = sys.argv[1:]
avoid = []
if "--avoid" in args:
    i = args.index("--avoid")
    avoid = [tuple(int(v) for v in p.split(",")) for p in args[i + 1].split(";") if p]
    del args[i:i + 2]
_state = cexplore.state


def state(g):
    s = _state(g)
    s["monsters"] = s["monsters"] + [{"name": "bumped prince", "x": x, "y": y, "distance": 99} for x, y in avoid]
    return s


cexplore.state = state
assert state.__name__ == "state"
sys.exit(cexplore.main(args))

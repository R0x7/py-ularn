"""Plan a key path that steps ONLY on squares you have already stood on this game (per level),
read from the run's own record (runs/.../events.jsonl), then optionally walk it with ustep.

    python tools/d9j2_walkedpath.py GAME RUNDIR X Y [--walk] [--extra X,Y ...]

RUNDIR is the recorded run folder (runs/d9/<run id>). Why: hidden traps (arrow, trap door)
are undetectable; at low HP the only safe ground is ground you already walked
(STRATEGY d8+/d9: retreat only over walked squares). --extra adds squares (e.g. the goal
frontier step). Walking is one key per call via tools/ustep.py walk (stops on any surprise).
Uses only the run record and get_state.
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ustep  # noqa: E402


def walked(rundir, lvl):
    pts = set()
    for line in open(os.path.join(rundir, "events.jsonl")):
        s = json.loads(line).get("s")
        if s and "x" in s and s.get("lvl") == lvl:
            pts.add((s["x"], s["y"]))
    return pts


def main(a):
    g, rundir, x, y = a[0], a[1], int(a[2]), int(a[3])
    extra = set()
    if "--extra" in a:
        for v in a[a.index("--extra") + 1:]:
            if v.startswith("--"):
                break
            extra.add(tuple(int(t) for t in v.split(",")))
    s = ustep.state(g)
    lvl = s["level_index"]
    ok = walked(rundir, lvl) | extra | {(x, y), (s["position"]["x"], s["position"]["y"])}
    grid = ["".join(ch if (cx, cy) in ok else "#" for cx, ch in enumerate(row)) for cy, row in enumerate(s["map"])]
    keys = ustep.path(s, (x, y), grid=grid)
    if not keys or "no known path" in str(keys):
        print("no walked path")
        return 1
    print("path", keys)
    if "--walk" in a:
        return subprocess.call([sys.executable, os.path.join(os.path.dirname(__file__), "ustep.py"), "walk", g, keys])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

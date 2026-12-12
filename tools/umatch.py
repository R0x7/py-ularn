"""Match the known map of the current level against the canned levels in
pyularn/data/Umaps (21 maps; volcano V5 and DL15 always use one, other levels
about half the time).

    python tools/umatch.py GAME            # rank maps for game GAME's current level
    python tools/umatch.py GAME --show N   # print canned map N with you (@) and its '!'/'~' squares

Uses only what the player sees: the `map` from get_state ('#' wall, '.' floor,
other symbols = something standing on floor, blank = unknown).  A known wall
must be '#' in the canned map; a known non-wall must not be '#'.  Prints each
map's index, mismatches and matched cells, best first; for the best map it
lists the '!' (cure, V5) and '~' (Eye, DL15) squares.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

UMAPS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "pyularn", "data", "Umaps")


def load_maps():
    lines = open(UMAPS).read().split("\n")
    maps, i = [], 0
    while i + 17 <= len(lines) and len(maps) < 21:
        maps.append([row.ljust(67)[:67] for row in lines[i:i + 17]])
        i += 18
    return maps


def score(known, canned):
    bad = good = 0
    for y, row in enumerate(known):
        for x, ch in enumerate(row[:67]):
            if ch == " ":
                continue
            cw = canned[y][x] == "#"
            if (ch == "#") != cw:
                bad += 1
            else:
                good += 1
    return bad, good


def main(argv):
    game = argv[0]
    st = json.loads(ugame.request(game, "get_state")["text"])
    maps = load_maps()
    if "--show" in argv:
        n = int(argv[argv.index("--show") + 1])
        p = st["position"]
        for y, row in enumerate(maps[n]):
            if y == p["y"]:
                row = row[:p["x"]] + "@" + row[p["x"] + 1:]
            print(f"{y:2d} {row}")
        print("   " + "".join(str(i % 10) for i in range(67)))
        return
    res = sorted((score(st["map"], m) + (i,) for i, m in enumerate(maps)), key=lambda t: (t[0], -t[1]))
    for bad, good, i in res[:6]:
        print(f"map {i:2d}: mismatches {bad:4d}  matched {good:4d}")
    best = maps[res[0][2]]
    specials = [(ch, x, y) for y, row in enumerate(best) for x, ch in enumerate(row) if ch in "!~"]
    print("best map", res[0][2], "specials:", specials)


if __name__ == "__main__":
    main(sys.argv[1:])

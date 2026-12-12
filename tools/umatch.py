"""Match the known map of the current level against the canned maps in
pyularn/data/Umaps (allowed: reading the game's data file), and print the
best match with the positions of its special cells ('!' cure on V5,
'~' Eye of Larn on DL15, 'D' doors).

    python tools/umatch.py GAME            # uses get_state of that game
    python tools/umatch.py GAME --show     # also print the matched map

Only wall/non-wall cells the player has seen are compared ('#' vs other),
so it uses nothing the player could not see.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def load_maps():
    lines = open(os.path.join(ROOT, "pyularn", "data", "Umaps")).read().split("\n")
    maps = []
    i = 0
    while i + 17 <= len(lines):
        block = lines[i:i + 17]
        if all(len(r) >= 67 for r in block):
            maps.append([r[:67] for r in block])
        i += 18
    return maps


def score(known, cm):
    agree = disagree = 0
    for y in range(16):  # skip the bottom border row: the DL1 exit cell (33,16) sits in it
        for x in range(67):
            k = known[y][x]
            if k == " ":
                continue
            kw = k == "#"
            cw = cm[y][x] == "#"
            if kw == cw:
                agree += 1
            else:
                disagree += 1
    return agree, disagree


def main(argv):
    game = argv[0]
    t = ugame.request(game, "get_state", {})["text"]
    s = json.loads(t[t.index("{"):])
    known = s["map"]
    maps = load_maps()
    res = sorted(((score(known, m), i) for i, m in enumerate(maps)), key=lambda r: (r[0][1], -r[0][0]))
    for (a, d), i in res[:3]:
        print("map %d: agree %d disagree %d" % (i, a, d))
    (a, d), best = res[0]
    m = maps[best]
    for ch, name in (("!", "cure"), ("~", "eye of larn")):
        pts = [(x, y) for y in range(17) for x in range(67) if m[y][x] == ch]
        if pts:
            print(name, pts)
    if "--show" in argv:
        for y, r in enumerate(m):
            print("%2d %s" % (y, r))
    return 0


assert score(["#" * 67] * 17, ["#" * 67] * 17) == (67 * 16, 0)  # bottom row skipped

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

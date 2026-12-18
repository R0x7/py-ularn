# RESEARCH SANDBOX ONLY (reads engine state of throw-away headless games, never a lab game).
# E1: at the first key of a new game: clock 0, CL 1, the start square holds nothing,
# the town holds no monster, and the shaft is at king distance >= 1 from the start.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
from tests.harness import HeadlessGame
from pyularn import player, dungeon, itm

def start(seed, cls):
    g = HeadlessGame(seed=seed); g.send(cls)
    for k in ('\r', ' ', '\r', '\033'):
        if '@' in g.screen and 'LV:' in g.screen: break
        g.send(k)
    return g

def find(it):
    return [(x, y) for x in range(67) for y in range(17) if dungeon.item[x][y] == it]

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    hist, near, bad = {}, [], 0
    for cls in 'abcdefgh':
        for seed in range(1, n + 1):
            g = start(seed, cls)
            px, py = player.playerx, player.playery
            mons = sum(1 for x in range(67) for y in range(17) if dungeon.mitem[x][y].mon)
            (sx, sy), = find(itm.OVOLDOWN)
            d = max(abs(sx - px), abs(sy - py))
            ok = (dungeon.level == 0 and player.gtime == 0 and player.c[player.LEVEL] == 1
                  and dungeon.item[px][py] == itm.ONOTHING and mons == 0 and d >= 1
                  and player.c[player.TIMESTOP] == 0 and player.c[player.HASTESELF] == 0)
            bad += not ok
            if cls == 'h':
                hist[d] = hist.get(d, 0) + 1
                if d == 1: near.append(seed)
            g.close()
    print('games', 8 * n, 'violations', bad)
    print('Rambo start->shaft king distance histogram (first 12):', sorted(hist.items())[:12])
    print('Rambo seeds with the shaft adjacent to the start:', near)

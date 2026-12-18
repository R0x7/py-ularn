import sys
sys.path.insert(0,'tests')
from harness import HeadlessGame
from pyularn import dungeon, player, itm, header, monster
import random
g = HeadlessGame(seed=21)
g.send("e"); g.send("\r")
c = player.c
def draws(keys, maxn=400):
    st = header.RNG.getstate()
    g.send(keys)
    after = header.RNG.getstate()
    r = random.Random(); r.setstate(st)
    for n in range(maxn + 1):
        if r.getstate() == after: return n
        r.getrandbits(31)
    return None
monster.rmst = 1000
dungeon.item[player.playerx][player.playery] = itm.ODEADTHRONE
for k in (".", "i", ".", "s", ".", "s", ".", "s"):
    n = draws(k)
    print(repr(k), n, "|", [l for l in g.screen.splitlines() if l.strip()][-2:], "lvl", c[player.LEVEL])
c[player.SPELLS] = 9
for k in ("i", "c", "mle", "h", ".", "i", "cmle", "j"):
    n = draws(k)
    print(repr(k), n, "|", [l for l in g.screen.splitlines() if l.strip()][-1:], "SP", c[player.SPELLS], "gt", player.gtime)
g.close()

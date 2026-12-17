# LAB test (edits engine state): altar paid prayer every turn, no step off.
import sys
sys.path.insert(0,'tests')
from harness import HeadlessGame
from pyularn import dungeon, player, itm, store
g = HeadlessGame(seed=11)
g.send("e"); g.send("\r")
c = player.c
dungeon.item[player.playerx][player.playery] = itm.OALTAR
g.send(".")
assert "pray" in g.screen
t0 = player.gtime
w = c[player.WIELD]
hist = {}
N = 3000
for i in range(N):
    c[player.GOLD] = 50
    g.send("pm50\r")
    if "pray" not in g.screen.splitlines()[-1] and "(p) pray" not in g.screen:
        pass
    g.send(".")
    hist[player.ivenarg[w]] = i + 1
print("prayers", N, "gtime", player.gtime - t0, "wielded", itm.objectname[player.iven[w]], "+", player.ivenarg[w], "value", store.item_value(player.iven[w], player.ivenarg[w]))
print("prayer index at which each plus was first held:", {k: v for k, v in sorted(hist.items())})
print("armor +", player.ivenarg[c[player.WEAR]], "ALTPRO", c[player.ALTPRO])
print(g.screen[-900:]); print("lvl", dungeon.level, "alive", g.thread.is_alive(), "gt", player.gtime, "item here", dungeon.item[player.playerx][player.playery]==itm.OALTAR, "near", player.nearbymonst()); g.close()

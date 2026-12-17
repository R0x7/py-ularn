# LAB test (edits engine state), verifier: a book, chest, gem and ring can all be wielded and altar-enchanted; a time warp read costs 2 clock ticks.
import sys
sys.path.insert(0,'tests')
from harness import HeadlessGame
from pyularn import dungeon, player, itm, store, monster
g = HeadlessGame(seed=4)
g.send("e"); g.send("\r")
c = player.c
monster.rmst = 10**6
player.iven[3] = itm.OBOOK; player.ivenarg[3] = 16
player.iven[4] = itm.OCHEST; player.ivenarg[4] = 16
player.iven[5] = itm.ODIAMOND; player.ivenarg[5] = 40
player.iven[6] = itm.OENERGYRING; player.ivenarg[6] = 0
for slot in "defg":
    g.send("w" + slot)
    i = c[player.WIELD]
    last = [l.strip() for l in g.screen.splitlines() if l.strip()][-1]
    before = player.ivenarg[i] if i >= 0 else None
    player.enchweapon(itm.ENCH_ALTAR)
    print(slot, "wield idx", i, itm.objectname[player.iven[i]], before, "->", player.ivenarg[i], "value", store.item_value(player.iven[i], player.ivenarg[i]), "ENERGY", c[player.ENERGY], "|", last)
# time warp read costs
player.iven[7] = itm.OSCROLL; from pyularn import scroll
player.ivenarg[7] = scroll.STIMEWARP; player.scrollknown[scroll.STIMEWARP] = 1
t = player.gtime; g.send("rh"); print("time warp: gtime", t, "->", player.gtime, [l.strip() for l in g.screen.splitlines() if l.strip()][-1])
g.close()

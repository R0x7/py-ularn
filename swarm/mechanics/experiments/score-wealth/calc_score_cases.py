# LAB test (edits engine state): calc_score cases
import sys
sys.path.insert(0,'tests')
from harness import HeadlessGame
from pyularn import dungeon, player, itm, store, scores
g = HeadlessGame(seed=3)
g.send("e"); g.send("\r")
c = player.c
print("start: gold", c[player.GOLD], "items", [(itm.objectname[i], a) for i, a in zip(player.iven, player.ivenarg) if i], "beenhere", dungeon.beenhere)
def sc(w): return scores.calc_score(w)
print("fresh char: nonwin", sc(0), "win", sc(1))
c[player.GOLD] = 1000000; c[player.BANKACCOUNT] = 0; c[player.EXPERIENCE] = 5000
base_items = sum(store.item_value(i, a) for i, a in zip(player.iven, player.ivenarg))
print("items sum (incl -1 per empty slot):", base_items)
print("town only: nonwin", sc(0), "win", sc(1))
dungeon.beenhere[16] = 1
print("town+V1 only: nonwin", sc(0), "win", sc(1))
dungeon.beenhere[20] = 1
print("town+V1+V5: win", sc(1))
dungeon.beenhere[1] = 1
print("town+DL1+V1+V5: nonwin", sc(0), "win", sc(1))
dungeon.beenhere[16] = 0; dungeon.beenhere[20] = 0
print("town+DL1: nonwin", sc(0))
c[player.HARDGAME] = 3
dungeon.beenhere[1] = 0; dungeon.beenhere[16] = 1
print("hard3, town+V1: win", sc(1))
dungeon.beenhere[1] = 1
print("hard3, +DL1: win", sc(1))
g.close()

import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from e2 import *
from collections import Counter

def give(it, arg):
    player, dungeon, itm, monster, scroll, potion, spell = mods()
    for i in range(player.IVENSIZE):
        if player.iven[i] == itm.ONOTHING:
            player.iven[i] = it; player.ivenarg[i] = arg
            return "abcdefghijklmnopqrstuvwxyz"[i]

print("E4 time warp")
res = Counter()
for burn in range(40):
    p = dl1()
    player, dungeon, itm, monster, scroll, potion, spell = mods()
    c = player.c
    for _ in range(burn): p.header.rand()
    L = give(itm.OSCROLL, scroll.STIMEWARP)
    player.gtime = 2000; c[player.CONFUSE] = 30; c[player.HASTESELF] = 0; c[player.STEALTH] = 10
    d0 = p.draws
    run(p, "r" + L, show=False)
    res[(player.gtime - 2000, c[player.CONFUSE], c[player.STEALTH], p.draws - d0)] += 1
    p.close()
for k in sorted(res): print("  (dgtime, confuse, stealth, draws)", k, res[k])

p = dl1()
player, dungeon, itm, monster, scroll, potion, spell = mods()
c = player.c
print("E4b time warp at small gtime, back, floors")
for burn in range(40):
    p.close(); p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
    for _ in range(burn): p.header.rand()
    L = give(itm.OSCROLL, scroll.STIMEWARP); player.gtime = 300
    o = run(p, "r" + L, show=False)
    if "back" in o[-1][3]:
        print("   burn", burn, o[-1][3], "gtime now", player.gtime); break
p.close()

print("E5 altar: prompt each turn with '.', gift draws, bump then rest")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
x, y = player.playerx, player.playery
dungeon.item[x][y] = itm.OALTAR
c[player.GOLD] = 450
run(p, ".pm50<enter>.pm50<enter>.pj.pm-1<enter>pm9999<enter>i.")
print("  gold", c[player.GOLD])
p.close()

print("E6 dead throne ladder with confusion at level 1: bump west wall then '.' then s")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
x, y = player.playerx, player.playery
dungeon.item[x][y] = itm.ODEADTHRONE
print("  neighbours:", [(dx,dy,dungeon.item[x+dx][y+dy]) for dx in (-1,0,1) for dy in (-1,0,1)], "OWALL=", itm.OWALL)
run(p, ".s.s.i.<esc>")
c[player.CONFUSE] = 40
print("  level", c[player.LEVEL])
p.close()
# search: how many sits out of 300 stream positions give raise level
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
dungeon.item[player.playerx][player.playery] = itm.ODEADTHRONE
run(p, ".", show=False)  # prompt now pending
res = Counter(); lv0 = c[player.LEVEL]
for i in range(400):
    lv = c[player.LEVEL]; lvl = dungeon.level
    o = run(p, "s", show=False)
    if dungeon.level != lvl or "teleport" in o[-1][3]:
        res["tele"] += 1; break
    res["up" if c[player.LEVEL] > lv else "nothing"] += 1
    res["draws%d" % o[-1][1]] += 1
    run(p, ".", show=False)
print("  ", dict(res), "level", c[player.LEVEL], "MAXPLEVEL", player.MAXPLEVEL)
p.close()

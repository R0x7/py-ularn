import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from e2 import *
from collections import Counter

print("E18 free (awake) mimic adjacent: draws per rest by gtime%10")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
x, y = player.playerx, player.playery
dungeon.mitem[x][y-1].mon = monster.MIMIC; dungeon.hitp[x][y-1] = 50
dungeon.stealth[x][y-1] = dungeon.STEALTH_SEEN | dungeon.STEALTH_AWAKE; dungeon.know[x][y-1] = dungeon.item[x][y-1]
c[player.HP] = c[player.HPMAX] = 99999; c[player.AC] = 0
player.gtime = 16
for i in range(8):
    g = player.gtime; o = run(p, ".", show=False); print("   gtime", g, "->", player.gtime, "draws", o[-1][1], o[-1][3][:50])
p.close()

print("E19 hand of fear carried: draws per quiet turn with one awake monster 5 squares away")
for hand in (0, 1):
    p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
    x, y = player.playerx, player.playery
    # open a corridor north (experiment)
    for k in range(1, 9): dungeon.item[x][y-k] = itm.ONOTHING
    dungeon.mitem[x][y-8].mon = monster.KOBOLD if hasattr(monster, "KOBOLD") else 2; dungeon.hitp[x][y-8] = 50
    dungeon.stealth[x][y-8] = dungeon.STEALTH_SEEN | dungeon.STEALTH_AWAKE
    if hand: player.iven[10] = itm.OHANDofFEAR
    o = run(p, "....", show=False)
    print("   hand", hand, "draws per turn", [a[1] for a in o])
    p.close()

print("E20 confusion bump cost-a-turn rate vs level in a one-exit dead end (model check)")
for L in (1, 10, 20, 29):
    p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
    x, y = player.playerx, player.playery
    c[player.LEVEL] = L; n = 0; turns = 0
    for trial in range(40):
        # reset to the dead end: walls all round except south (the entrance row below is the exit square)
        clear(p)
        player.playerx, player.playery = x, y
        for dx in (-1,0,1):
            for dy in (-1,0,1):
                if dx or dy: dungeon.item[x+dx][y+dy] = itm.OWALL
        dungeon.item[x][y-1] = itm.ONOTHING
        c[player.CONFUSE] = 1000
        for b in range(30):
            o = run(p, "h", show=False); n += 1
            if o[-1][2]: turns += 1; break
    print("   level", L, "bumps", n, "turn-costing", turns, "=> free run avg %.1f" % (n / max(turns, 1)), "model %.1f" % (1 / ((30 - L) / 30 * 2 / 9)))
    p.close()

import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from e2 import *
print("E19 hand of fear / scare monster: draws per turn, one walled-in monster 2 squares north (cannot reach)")
for label, hand, scare in (("plain", 0, 0), ("hand", 1, 0), ("scare spell", 0, 50), ("hand+scare", 1, 50)):
    p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
    x, y = player.playerx, player.playery
    for dx in (-1, 0, 1):
        for dy in (-3, -2, -1):
            dungeon.item[x+dx][y+dy] = itm.OWALL
    dungeon.item[x][y-2] = itm.ONOTHING
    dungeon.mitem[x][y-2].mon = 3; dungeon.hitp[x][y-2] = 50
    dungeon.stealth[x][y-2] = dungeon.STEALTH_SEEN | dungeon.STEALTH_AWAKE
    if hand: player.iven[10] = itm.OHANDofFEAR
    c[player.SCAREMONST] = scare
    o = run(p, "." * 10, show=False)
    print("   %-12s %s monster %s" % (label, [a[1] for a in o], monster.monster[3].name))
    p.close()

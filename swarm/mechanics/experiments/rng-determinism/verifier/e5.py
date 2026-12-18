import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from e2 import *
from collections import Counter

print("E10 mimic ^R burner")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
x, y = player.playerx, player.playery
dungeon.mitem[x][y-1].mon = monster.MIMIC; dungeon.hitp[x][y-1] = 50
dungeon.stealth[x][y-1] = dungeon.STEALTH_SEEN
dungeon.know[x][y-1] = dungeon.item[x][y-1]
c[player.HOLDMONST] = 1000  # keep it still for the experiment
player.gtime = 20
run(p, "<c-r><c-r><c-r>i<esc>D<esc>?<esc>")
run(p, ".")
print("  gtime", player.gtime); run(p, "<c-r><c-r>.")
p.close()

print("E11 teleport draws (scroll) on DL1 with all levels unseen; and in town")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
vals_before = len(p.values)
dungeon_obj = sys.modules["pyularn.dungeon_obj"]
# make levels 0..3 'seen' is not possible cheaply; just record first draws
res = Counter()
for burn in range(60):
    p.close(); p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
    for _ in range(burn): p.header.rand()
    n = len(p.values)
    player.iven[5] = itm.OSCROLL; player.ivenarg[5] = scroll.STELEPORT
    run(p, "rf", show=False)
    v = p.values[n:n+3]
    res[(v[0] % 5 + 1 + 1 - 3, dungeon.level)] += 1
    if burn < 3: print("   predicted lvl", max(0, v[0]%5+1+1-3), "x", v[1]%65+1, "y", v[2]%15+1, "-> level", dungeon.level, "pos", player.playerx, player.playery, "draws", len(p.values)-n)
print("  (rnd(5)+1-3, landed level):", sorted(res.items()))
p.close()

print("E12 cast draws")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
for i in range(spell.SPELL_COUNT): player.spelknow[i] = 1
c[player.SPELLS] = c[player.SPELLMAX] = 500; c[player.INTELLIGENCE] = 18; c[player.LEVEL] = 20
res = {}
for code in ["pro", "dex", "chm", "str", "enl", "hel", "cbl", "inv", "has", "glo", "sca", "hld", "stp", "wtw", "alt", "per", "can", "vpr", "flo"]:
    cnt = Counter()
    for i in range(25):
        o = run(p, "c" + code, show=False)
        if "direction" in p.game.screen.lower().split("\n")[-2:][0].lower(): run(p, "h", show=False)
        cnt[sum(a[1] for a in o)] += 1
    res[code] = dict(cnt)
print("  ", res)
print("  timestop", c[player.TIMESTOP], "wtw", c[player.WTW], "haste", c[player.HASTESELF])
p.close()

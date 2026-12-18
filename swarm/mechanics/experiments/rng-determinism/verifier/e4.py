import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from e2 import *
from collections import Counter

print("E6 dead throne: 600 sits")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
res = Counter(); 
c[player.HPMAX] = c[player.HP] = 100000
for i in range(600):
    clear(p)
    dungeon.item[player.playerx][player.playery] = itm.ODEADTHRONE
    o = run(p, ".", show=False)
    if "sit down" not in o[-1][3]: res["noprompt:" + o[-1][3][:30]] += 1; continue
    lv = c[player.LEVEL]
    o = run(p, "s", show=False)
    if "eleport" in p.game.screen: res["tele"] += 1
    elif c[player.LEVEL] > lv: res["up"] += 1; res["updraws%d" % o[-1][1]] += 1
    else: res["nothing"] += 1; res["ndraws%d" % o[-1][1]] += 1
    if c[player.LEVEL] > 60: c[player.LEVEL] = 1; c[player.EXPERIENCE] = 0
print("  ", dict(res), "expect up 4/101=%.1f tele 20/101=%.1f of 600" % (600*4/101, 600*20/101))
p.close()

print("E7 confusion in a real DL1 dead-end-ish cell: bumps then rest then sit; level<30")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
x, y = player.playerx, player.playery
# wall in everything around the player (experiment): a sealed cell
for dx in (-1,0,1):
    for dy in (-1,0,1):
        if dx or dy: dungeon.item[x+dx][y+dy] = itm.OWALL
dungeon.item[x][y] = itm.ODEADTHRONE
c[player.CONFUSE] = 1000
o = run(p, ".i", show=False)
o = run(p, "h" * 300, show=False)
print("  sealed cell L1: draws hist", Counter(a[1] for a in o), "turns", sum(a[2] for a in o), "msgs", Counter(a[3][:40] for a in o if a[2]))
p.close()

print("E8 remove curse ends confusion; haste/timestop gtime")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
c[player.CONFUSE] = 500
player.removecurse(); print("  after removecurse CONFUSE", c[player.CONFUSE]); run(p, "."); print("  after 1 turn", c[player.CONFUSE])
c[player.HASTESELF] = 100; g = player.gtime; d = p.draws; run(p, "." * 10, show=False); print("  haste: 10 rests ->", player.gtime - g, "gtime, draws", p.draws - d, "haste left", c[player.HASTESELF], "rmst", monster.rmst)
c[player.HASTESELF] = 0; c[player.TIMESTOP] = 5; c[player.STEALTH] = 50; g = player.gtime; r = monster.rmst
run(p, "." * 4, show=False); print("  timestop: 4 rests ->", player.gtime - g, "gtime; stealth", c[player.STEALTH], "rmst delta", monster.rmst - r, "timestop left", c[player.TIMESTOP])
p.close()

print("E9 '-' at command prompt")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
run(p, "-abc<enter>.")
print("  wizard", player.wizard)
p.close()

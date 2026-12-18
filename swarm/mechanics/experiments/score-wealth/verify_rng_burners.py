# LAB test (edits engine state), verifier: RNG draws eaten by one-turn actions on a dead throne (cast mle/sle = 3, pro/hel/lit/cbl = 2).
import sys, random
sys.path.insert(0,'tests')
from harness import HeadlessGame
from pyularn import dungeon, player, itm, header, monster, spell
g = HeadlessGame(seed=21)
g.send("e"); g.send("\r")
c = player.c
def draws(keys, maxn=2000):
    st = header.RNG.getstate(); t=player.gtime; sp=c[player.SPELLS]
    g.send(keys)
    after = header.RNG.getstate()
    r = random.Random(); r.setstate(st)
    n=None
    for k in range(maxn + 1):
        if r.getstate() == after: n=k; break
        r.getrandbits(31)
    last=[l.strip() for l in g.screen.splitlines() if l.strip()][-2:]
    print(repr(keys), "draws", n, "dt", player.gtime-t, "dSP", c[player.SPELLS]-sp, "|", last)
    return n
monster.rmst = 100000
# clear monsters
for x in range(dungeon.MAXX):
    for y in range(dungeon.MAXY):
        dungeon.mitem[x][y].mon = 0
dungeon.item[player.playerx][player.playery] = itm.ODEADTHRONE
c[player.SPELLS] = 50; c[player.SPELLMAX]=50
print("known spells", [spell.spelcode[i] for i in range(spell.SPELL_COUNT) if player.spelknow[i]])
for i in range(spell.SPELL_COUNT): player.spelknow[i]=1
draws(".")
draws("i")      # ignore prompt
draws("c")      # cast
print(g.screen[-400:])
draws("mle"); draws("h")   # magic missile west at nothing
for seq in (["i","c","pro"], ["i","c","mle","h"], ["i","c","xyz"], ["i","c","dex"], ["i","c","cld","h"], ["i","."], ["i","P"], ["i","h"], ["s"], ["l"],["i","c","\033"], ["i","c","hel"], ["i","c","lit"],["i","c","sle","h"], ["i","c","cbl","h"]):
    tot=0
    print("--", seq, "lvl", c[player.LEVEL], (player.playerx, player.playery), "here", dungeon.item[player.playerx][player.playery]==itm.ODEADTHRONE)
    for k in seq:
        n=draws(k); tot += n or 0
    print("   total", tot)
    if dungeon.item[player.playerx][player.playery]!=itm.ODEADTHRONE:
        dungeon.item[player.playerx][player.playery]=itm.ODEADTHRONE; g.send(".")
g.close()

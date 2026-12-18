# RESEARCH SANDBOX ONLY (edits engine state; never a lab game).
# E3: (a) a kill's drop can land on the killer's square; (b) a V1 drop can be a V1 book;
#     (c) stp needs CL 9: at CL 8 the cast is a lost full turn, at CL 9 it costs none;
#     (d) a cast while time is stopped does nothing but still spends a spell point.
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from e1_town_start import start
from pyularn import player, dungeon, itm, spell

g = start(1, 'h')
px, py, mx, my = 30, 8, 31, 8
player.playerx, player.playery = px, py
on_me = 0
for k in range(4000):
    dungeon.createitem(mx, my, itm.OBOOK, 16)
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dungeon.item[mx+dx][my+dy] == itm.OBOOK:
                on_me += (mx+dx, my+dy) == (px, py); dungeon.item[mx+dx][my+dy] = itm.ONOTHING
print(f'(a) createitem around the monster put the item on the player square {on_me}/4000 (1/8 = 500 expected)')
books = sum(1 for k in range(20000) if dungeon.newobject(16) == (itm.OBOOK, 16))
print(f'(b) newobject(16) gave a V1 book (arg 16) {books}/20000; readbook(16) picks rnd({spell.splev[16]-9})+9, stp = {spell.SPELL_STP}')

c = lambda: player.c
player.spelknow[spell.SPELL_STP] = 1
c()[player.INTELLIGENCE] = 40; c()[player.SPELLS] = c()[player.SPELLMAX] = 20
_rnd = spell.rnd; spell.rnd = lambda n: (lambda r: 8 if (n == 23 and r == 7) else r)(_rnd(n))
player.raiseexperience(player.skill[7] - c()[player.EXPERIENCE])
t = player.gtime; g.send('cstp')
print(f'(c) CL {c()[player.LEVEL]}: TS={c()[player.TIMESTOP]} clock +{player.gtime - t}  "inexperienced" shown: {"inexperienced" in g.screen}')
player.raiseexperience(player.skill[8] - c()[player.EXPERIENCE])
t = player.gtime; g.send('cstp')
print(f'    CL {c()[player.LEVEL]}: TS={c()[player.TIMESTOP]} clock +{player.gtime - t}')
sp, ts, t = c()[player.SPELLS], c()[player.TIMESTOP], player.gtime; g.send('cstp')
print(f'(d) cast under time stop: SP {sp}->{c()[player.SPELLS]}, TS {ts}->{c()[player.TIMESTOP]} (one action used), clock +{player.gtime - t}, msg: {"seem to work" in g.screen}')

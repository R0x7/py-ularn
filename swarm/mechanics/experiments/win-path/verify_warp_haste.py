# RESEARCH SANDBOX ONLY: edits engine state. Verifier checks for win-path.md. Run: USER=agent python3 FILE
import os, sys
sys.path.insert(0, '/home/user/py-ularn/swarm/mechanics/experiments/win-path'); sys.path.insert(0, '/home/user/py-ularn')
from sandbox import *
from pyularn import spell, scroll
g = start(1001); c = player.c
# time warp through the real read command: Rogue's scroll slot -> make it time warp
slot = [i for i in range(26) if player.iven[i] == itm.OSCROLL][0]
res = []
for t in range(12):
    player.iven[slot] = itm.OSCROLL; player.ivenarg[slot] = scroll.STIMEWARP
    player.gtime = 5000; c[player.STEALTH] = 300
    g.send('r'); g.send(chr(ord('a') + slot))
    res.append((player.gtime - 5000, c[player.STEALTH] - 300))
print('warp: (clock change, stealth timer change) per read:', res)
player.iven[slot] = itm.OSCROLL; player.ivenarg[slot] = scroll.STIMEWARP
player.gtime = 150
for t in range(40):
    player.iven[slot] = itm.OSCROLL; player.ivenarg[slot] = scroll.STIMEWARP
    player.gtime = 150
    g.send('r'); g.send(chr(ord('a') + slot))
    if player.gtime < 150: break
print('warp back from 150 ->', player.gtime)
# hld spell direct
c[player.LEVEL] = 9; c[player.INTELLIGENCE] = 40
n = 0
while c[player.HOLDMONST] == 0:
    spell.speldamage(spell.SPELL_HLD); n += 1
print('hld -> HOLDMONST', c[player.HOLDMONST], 'after', n, 'tries')
c[player.HOLDMONST] = 0
# haste self: clock and monster pace
dungeon.newcavelevel(20); clear_others()
L = find_luc()
c[player.HP] = c[player.HPMAX] = 5000
c[player.HASTESELF] = 200; c[player.STEALTH] = 0
# stand 5 east of Lucifer if we can (use WTW to ignore walls)
c[player.WTW] = 1000
player.playerx, player.playery = L[0] + 5, L[1]
t0 = player.gtime
trace = []
for i in range(4):
    g.send('.'); trace.append((find_luc()[0] - L[0], player.gtime - t0, c[player.HASTESELF], 5000 - c[player.HP]))
print('haste self, 6 waits: clock +', player.gtime - t0, 'Lucifer x offset after each wait', trace)

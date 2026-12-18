# RESEARCH SANDBOX ONLY: edits engine state to test a rule from win-path.md. Never use in a counted game.
# Run: USER=agent python3 lucifer_window_lure.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
from sandbox import *
g=start(1001)
dungeon.newcavelevel(20); clear_others()
c=player.c
c[player.WTW]=100000; c[player.HP]=c[player.HPMAX]=5000
P=find_luc()
for x in range(67):
    for y in range(17):
        if dungeon.item[x][y] not in (itm.OWALL,itm.ONOTHING) and (x,y)!=P: dungeon.item[x][y]=itm.ONOTHING
def off():
    L=find_luc(); return (L[0]-P[0],L[1]-P[1]) if L else None
def poff(): return (player.playerx-P[0],player.playery-P[1])
# Test B: window lure. start at (5,0)
player.playerx=P[0]+6; player.playery=P[1]
keys='h'+'uuuk'+'h'*10+'jjjnl'
log=[]
for k in keys:
    hp=c[player.HP]
    g.send(k)
    scr=g.screen
    if 'magic potion' in scr and 'take' in scr.split('magic potion')[-1]:
        log.append(('PROMPT at',poff(),'L',off()))
        g.send('t')
    log.append((k,'player',poff(),'L',off(),'hp-',hp-c[player.HP]))
for l in log: print(l)
print('has cure', any(player.iven[i]==itm.OPOTION and player.ivenarg[i]==21 for i in range(26)))
# flee west 6 steps
for k in 'hhhhhh':
    hp=c[player.HP]; g.send(k); print(k,'player',poff(),'L',off(),'hp-',hp-c[player.HP])
# now turn north (90 deg) -> expect hit
for k in 'kkkkjjjj':
    hp=c[player.HP]; g.send(k); print(k,'player',poff(),'L',off(),'hp-',hp-c[player.HP], 'lvl',c[player.LEVEL])

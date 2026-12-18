# RESEARCH SANDBOX ONLY: edits engine state to test a rule from win-path.md. Never use in a counted game.
# Run: USER=agent python3 z_in_town_and_dead_throne.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
from sandbox import *
g=start(1001)
c=player.c
# (b) teleport in town via Z at CL10
c[player.LEVEL]=10; c[player.WTW]=100000
pos=[]
for i in range(6):
    g.send('Z'); pos.append((dungeon.level,player.playerx,player.playery))
print('Z in town ->',pos,'gtime',player.gtime)
c[player.LEVEL]=1; c[player.EXPERIENCE]=0
# (a) dead throne on a fresh DL1 with monsters removed
dungeon.newcavelevel(1)
def clr():
    for x in range(67):
        for y in range(17):
            dungeon.mitem[x][y].mon=0
clr()
tx,ty=player.playerx,player.playery
dungeon.item[tx][ty]=itm.ODEADTHRONE
sits=tele=ups=0; t0=player.gtime
def last(g): return [l for l in g.screen.split('\n') if l.strip()][-1]
while c[player.LEVEL]<12 and sits<3000:
    if dungeon.level!=1 or (player.playerx,player.playery)!=(tx,ty):
        tele+=1
        if dungeon.level!=1: dungeon.newcavelevel(1)
        clr(); player.playerx,player.playery=tx,ty; dungeon.item[tx][ty]=itm.ODEADTHRONE
    g.send('.')
    if 'sit down' in last(g):
        g.send('s'); sits+=1
print('dead throne: sits',sits,'teleports',tele,'-> CL',c[player.LEVEL],'exp',c[player.EXPERIENCE],'turns',player.gtime-t0)

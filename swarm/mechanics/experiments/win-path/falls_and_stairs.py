# RESEARCH SANDBOX ONLY: edits engine state to test a rule from win-path.md. Never use in a counted game.
# Run: USER=agent python3 falls_and_stairs.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
from sandbox import *
g=start(1001)
c=player.c
dungeon.newcavelevel(18)
c[player.HP]=c[player.HPMAX]=5000; c[player.STEALTH]=5000
print('V3 pits',find_item(itm.OPIT),'iv trapdoors',find_item(itm.OIVTRAPDOOR),'stairs dn',find_item(itm.OSTAIRSDOWN),'up',find_item(itm.OSTAIRSUP),'tele',find_item(itm.OIVTELETRAP),'elev',find_item(itm.OELEVATORUP))
px,py=find_item(itm.OPIT)[0]
player.playerx,player.playery=px,py
print('weight',player.packweight(),'dex',c[player.DEXTERITY])
n=0
while dungeon.level==18 and n<200:
    g.send('.'); n+=1
print('light pack: waits on pit until fall:',n,'-> level',dungeon.level,'pos',(player.playerx,player.playery),'pit was',(px,py),'hp',c[player.HP])
# V4: trap door test
T=find_item(itm.OIVTRAPDOOR)[0]
player.playerx,player.playery=T
n=0
while dungeon.level==19 and n<200:
    g.send('.'); n+=1
    if 'Press' in g.screen[-200:]: break
print('waits on invisible trapdoor until fall:',n,'-> level',dungeon.level,'pos',(player.playerx,player.playery),'door was',T,'hp',c[player.HP])
# V5: stairs up -> V4 same xy?
S=find_item(itm.OSTAIRSUP)[0]
player.playerx,player.playery=S[0],S[1]
g.send('.'); 
print([l for l in g.screen.split('\n') if l.strip()][-2:])
g.send('u')
print('after up from V5 stairs',S,'-> level',dungeon.level,'pos',(player.playerx,player.playery))

# RESEARCH SANDBOX ONLY: edits engine state to test a rule from win-path.md. Never use in a counted game.
# Run: USER=agent python3 alter_reality_v5.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
from sandbox import *
from pyularn import spell
def tail(g,n=6):
    return '\n'.join([l for l in g.screen.split('\n') if l.strip()][-n:])
for seed in (1001,1002,1003):
    g=start(seed)
    dungeon.newcavelevel(20)
    c=player.c
    P=find_luc()
    c[player.HP]=c[player.HPMAX]=5000; c[player.STEALTH]=1000; c[player.SPELLS]=c[player.SPELLMAX]=50
    c[player.INTELLIGENCE]=30; c[player.LEVEL]=12
    player.spelknow[spell.SPELL_ALT]=1
    nm=sum(1 for x in range(67) for y in range(17) if dungeon.mitem[x][y].mon)
    print('seed',seed,'before: L',P,'player',(player.playerx,player.playery),'monsters',nm,'stairs up', find_item(itm.OSTAIRSUP))
    for t in range(3):
        g.send('c'); g.send('alt')
        if find_luc()!=P: break
    L=find_luc(); C=find_item(itm.OPOTION,21)
    nm=sum(1 for x in range(67) for y in range(17) if dungeon.mitem[x][y].mon)
    print('  after alt (tries %d): L'%(t+1), L, 'cure', C, 'player', (player.playerx,player.playery), 'INT', c[player.INTELLIGENCE],'knows alt',player.spelknow[spell.SPELL_ALT],'monsters',nm)
    print('  stairs up', find_item(itm.OSTAIRSUP), 'pits', find_item(itm.OPIT), 'gtime',player.gtime)
    g.close()

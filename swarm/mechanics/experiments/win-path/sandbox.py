# RESEARCH SANDBOX ONLY (edits engine state): Lucifer step/kite rules on V5
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
from tests.harness import HeadlessGame
from pyularn import player, dungeon, scores, monster, itm, potion, store, ularn_game
def start(seed):
    g = HeadlessGame(seed=seed); g.send('e')
    for k in ('\r',' ','\r','\033'):
        if '@' in g.screen and 'LV:' in g.screen: break
        g.send(k)
    return g
def find_luc():
    for x in range(67):
        for y in range(17):
            if dungeon.mitem[x][y].mon==monster.LUCIFER: return x,y
def find_item(it,arg=None):
    return [(x,y) for x in range(67) for y in range(17) if dungeon.item[x][y]==it and (arg is None or dungeon.iarg[x][y]==arg)]
def clear_others():
    for x in range(67):
        for y in range(17):
            if dungeon.mitem[x][y].mon not in (0,monster.LUCIFER):
                dungeon.mitem[x][y].mon=0
def show(g):
    rows=[]
    for y in range(17):
        r=''
        for x in range(67):
            if (x,y)==(player.playerx,player.playery): r+='@'
            elif dungeon.mitem[x][y].mon==monster.LUCIFER: r+='L'
            elif dungeon.mitem[x][y].mon: r+='m'
            elif dungeon.item[x][y]==itm.OWALL: r+='#'
            elif dungeon.item[x][y]==itm.OPOTION and dungeon.iarg[x][y]==21: r+='!'
            elif dungeon.item[x][y]==itm.ONOTHING: r+=' '
            else: r+='?'
        rows.append(r)
    return '\n'.join(rows)
if __name__=='__main__':
    g=start(1001)
    dungeon.newcavelevel(20)
    L=find_luc(); print('lucifer',L,'cure',find_item(itm.OPOTION,21),'ONOTHING',itm.ONOTHING)
    clear_others()
    print(show(g))

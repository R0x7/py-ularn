# RESEARCH SANDBOX ONLY: edits engine state to set scenes (never legal play, never a labs/ game).
# Run: cd /home/user/py-ularn; USER=agent PYTHONPATH=. python3 swarm/floor/experiments/round4/dropkill.py [n]
# Q: after a red/platinum dragon kill, where do its gold and item land?  Scene: Rambo CL1 on a fresh V1, monsters
# cleared, an open 5x5 patch, the dragon 1 east (key 'l' = the lance swing).  n RNG streams per dragon.
# Code: dropgold -> createitem(playerx, playery) (dungeon.py:903-908), dropsomething -> something(dragon x, y)
# (monster.py:314-318, dungeon.py:1229-1243); createitem tries the 8 NEIGHBOURS only (dungeon.py:1163-1172).
import sys
sys.path.insert(0, '/home/user/py-ularn'); sys.path.insert(0, '/home/user/py-ularn/swarm/floor/experiments/preamble')
from preamble import start
from pyularn import player, dungeon, monster, itm, header

n = int(sys.argv[1]) if len(sys.argv) > 1 else 400
NODROP = len(sys.argv) > 2   # 2nd arg: disable dropsomething, so only the dragon's own gold (dropgold) lands
GOLD = (itm.OGOLDPILE, itm.OMAXGOLD, itm.OKGOLD, itm.ODGOLD)
g = start(1)
if NODROP:
    monster.dropsomething = lambda *a: None
dungeon.newcavelevel(11)
ok = [(x, y) for x in range(8, 58) for y in range(4, 13) if all(dungeon.item[x + a][y + b] == itm.ONOTHING
      for a in range(-2, 3) for b in range(-2, 3))][0]
snap = [row[:] for row in dungeon.item]
c0 = player.c[:]   # CL1 start stats, restored per stream (a kill gives CL12/13)
for mon in (monster.PLATINUMDRAGON, monster.REDDRAGON):
    kills = gold_under = under = book_under = 0
    for s in range(n):
        for x in range(67):
            dungeon.item[x][:] = snap[x]
            for y in range(17):
                dungeon.mitem[x][y].mon = 0
        player.playerx, player.playery = ok
        player.c[:] = c0; c = player.c
        mx, my = ok[0] + 1, ok[1]
        dungeon.mitem[mx][my].mon = mon; dungeon.hitp[mx][my] = monster.monster[mon].hitpoints
        header.RNG.seed(5000 + s)
        monster.hitmonster(mx, my)
        if dungeon.mitem[mx][my].mon:
            continue
        kills += 1
        it = dungeon.item[ok[0]][ok[1]]
        gold_under += it in GOLD
        under += it not in GOLD and it != itm.ONOTHING
        book_under += it == itm.OBOOK
    print(monster.monster[mon].name, 'streams', n, 'one-swing kills', kills, 'gold under you', gold_under,
          'item under you', under, 'book under you', book_under)

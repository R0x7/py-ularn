"""SANDBOX (edited state, own process): which V-level kinds leave an item when killed? monster.py:1366-1386, 314-328.
For each kind 48-56: put it next to the player on V1 N times, kill it with hitm (10,000 dmg), count new items."""
import sys, os, tempfile, collections
sys.path.insert(0, "/home/user/py-ularn"); os.environ.setdefault("USER", "agent")
os.environ["PYULARN_LAB"] = tempfile.mkdtemp()
from pyularn.lab import Local
from pyularn import dungeon, itm, player, monster
g = Local("x", seed=int(sys.argv[1]) if len(sys.argv) > 1 else 7, character_class="rambo")
N = int(sys.argv[2]) if len(sys.argv) > 2 else 400
V1 = dungeon.DBOTTOM + 1
dungeon.newcavelevel(V1); player.positionplayer()
px, py = player.playerx, player.playery
def items():
    return sum(dungeon.item[x][y] != itm.ONOTHING for x in range(dungeon.MAXX) for y in range(dungeon.MAXY))
for k in range(48, 57):
    drops = books = 0
    for _ in range(N):
        for x in range(px - 1, px + 2):
            for y in range(py - 1, py + 2):
                if (x, y) != (px, py) and dungeon.item[x][y] != itm.OVOLUP:
                    dungeon.item[x][y] = itm.ONOTHING; dungeon.mitem[x][y].mon = 0
        dungeon.item[px][py] = itm.ONOTHING
        mx, my = px + 1, py
        dungeon.mitem[mx][my].mon = k; dungeon.mitem[mx][my].n = 0; dungeon.hitp[mx][my] = monster.monster[k].hitpoints
        before = items(); player.c[player.GOLD] = 0
        monster.hitm(mx, my, 10000, 0)
        new = [(x, y) for x in range(px - 2, px + 3) for y in range(py - 1, py + 2)
               if dungeon.item[x][y] not in (itm.ONOTHING, itm.OVOLUP)]
        drops += items() > before; books += any(dungeon.item[x][y] == itm.OBOOK for x, y in new)
        player.c[player.LEVEL] = 1; player.c[player.EXPERIENCE] = 0
    print(k, monster.monster[k].name, "exp", monster.monster[k].experience, "kills", N, "item drops", drops, "books", books)

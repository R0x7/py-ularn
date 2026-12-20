"""SANDBOX geometry only: regenerate V1 N times in one process (shaft arrival rule object.py:619-623)."""
import sys, os, tempfile, collections, random
sys.path.insert(0, "/home/user/py-ularn"); os.environ.setdefault("USER", "agent")
os.environ["PYULARN_LAB"] = tempfile.mkdtemp()
from pyularn.lab import Local
from pyularn import dungeon, itm, player, monster, header
g = Local("x", seed=int(sys.argv[1]), character_class="rambo")
N = int(sys.argv[2]); cnt = collections.Counter()
V1 = dungeon.DBOTTOM + 1
DR = (monster.REDDRAGON, monster.PLATINUMDRAGON)
for it in range(N):
    dungeon.level = 0; dungeon.beenhere[V1] = 0
    dungeon.newcavelevel(V1)
    player.playerx = header.rnd(dungeon.MAXX - 2); player.playery = header.rnd(dungeon.MAXY - 2); player.positionplayer()
    px, py = player.playerx, player.playery
    def M(x, y): return dungeon.mitem[x][y].mon if 0 <= x < dungeon.MAXX and 0 <= y < dungeon.MAXY else 0
    def nb(x, y): return [M(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0) and M(x + i, y + j)]
    def good(x, y): m = nb(x, y); return len(m) == 1 and m[0] in DR
    cnt["arr"] += 1
    if good(px, py): cnt["K"] += 1
    for x in range(dungeon.MAXX):
        for y in range(dungeon.MAXY):
            if dungeon.item[x][y] == itm.OBOOK:
                d = max(abs(x - px), abs(y - py))
                if d <= 2 and not nb(px, py) and good(x, y): cnt["R%d" % d] += 1
                if d <= 2 and good(px, py) and good(x, y) and nb(x,y)==nb(px,py): cnt["KR%d" % d] += 1
print(dict(cnt))

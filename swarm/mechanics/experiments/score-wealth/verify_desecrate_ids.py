# LAB test (calls engine functions), verifier: which monster a desecration makes, by level (90,000 draws each).
import sys, collections
sys.path.insert(0,'tests')
from harness import HeadlessGame
from pyularn import dungeon, player, itm, header, monster, spell
g = HeadlessGame(seed=5)
g.send("e"); g.send("\r")
c = player.c
# direct tally of the desecration monster id
for lv in (8, 9, 12, 16, 20):
    dungeon.level = lv
    t = collections.Counter(monster.makemonst(lv + 3) + 8 for _ in range(90000))
    tot = sum(t.values())
    mean = sum(monster.monster[k].experience * v for k, v in t.items()) / tot
    print("level", lv, "mean exp %.0f" % mean, {monster.monster[k].name: round(v / tot, 3) for k, v in sorted(t.items())})
dungeon.level = 0
g.close()

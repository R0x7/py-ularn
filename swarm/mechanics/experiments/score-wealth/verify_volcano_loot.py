# LAB test (edits engine state), verifier: books/chests/altars/thrones on V1-V5 over 30 seeds, with the arg of each book and chest.
import sys, collections
sys.path.insert(0,'tests')
from harness import HeadlessGame
from pyularn import dungeon, player, itm, store
tot = collections.Counter(); args = collections.Counter(); N=30
for seed in range(N):
    g = HeadlessGame(seed=seed)
    g.send("e"); g.send("\r")
    for lv in (16, 17, 18, 19, 20):
        dungeon.newcavelevel(lv)
        cnt = collections.Counter()
        for x in range(dungeon.MAXX):
            for y in range(dungeon.MAXY):
                it = dungeon.item[x][y]
                if it in (itm.OBOOK, itm.OCHEST):
                    args[(itm.objectname[it], lv, dungeon.iarg[x][y])] += 1
                if it in (itm.OBOOK, itm.OCHEST, itm.OALTAR, itm.OTHRONE, itm.OSTATUE, itm.OFOUNTAIN):
                    cnt[itm.objectname[it]] += 1
        for k, v in cnt.items():
            tot[(k, "any")] += 1; tot[(k, "sum")] += v
    g.close()
print("levels", N*5)
for k in sorted(tot): print(k, tot[k], round(tot[k]/(N*5), 2))
print(sorted(args.items()))

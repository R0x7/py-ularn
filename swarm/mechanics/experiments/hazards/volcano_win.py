# RESEARCH SANDBOX ONLY (reads engine state): volcano level statistics over 30 seeds.
#   USER=agent python3 swarm/mechanics/experiments/hazards/volcano_win.py
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sandbox as S
from pyularn import dungeon as D, itm, monster as M, player as P
from collections import defaultdict
acc=defaultdict(list); N=30
for s in range(N):
    g=S.start(seed=5000+s)
    for lv in (16,17,18,19,20):
        D.newcavelevel(lv)
        dem=[(x,y) for x in range(67) for y in range(17) if D.mitem[x][y].mon>=M.DEMONPRINCE]
        allm=[(x,y) for x in range(67) for y in range(17) if D.mitem[x][y].mon]
        fl=[(x,y) for x in range(67) for y in range(17) if D.item[x][y]==itm.ONOTHING and not D.mitem[x][y].mon]
        inw=sum(1 for (x,y) in fl if any(abs(x-a)<=5 and abs(y-b)<=3 for a,b in dem))
        anyw=sum(1 for (x,y) in fl if any(abs(x-a)<=5 and abs(y-b)<=3 for a,b in allm))
        cnt=sum(sum(1 for a,b in allm if abs(x-a)<=5 and abs(y-b)<=3) for (x,y) in fl)/len(fl)
        acc[lv].append((inw/len(fl),anyw/len(fl),cnt))
    g.close()
for lv in sorted(acc):
    a=acc[lv]; print(lv,"P(prince/Lucifer in window of a random free square)=%.2f  P(any monster)=%.2f  mean monsters in window %.1f"%(sum(x[0] for x in a)/N,sum(x[1] for x in a)/N,sum(x[2] for x in a)/N))

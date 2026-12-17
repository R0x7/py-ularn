# RESEARCH SANDBOX ONLY (reads engine state): volcano level statistics over 30 seeds.
#   USER=agent python3 swarm/mechanics/experiments/hazards/volcano_census.py
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sandbox as S
from pyularn import dungeon as D, itm, monster as M, player as P
from collections import Counter, defaultdict
tot=defaultdict(Counter); N=30
for s in range(N):
    g=S.start(seed=5000+s)
    for lv in (16,17,18,19,20):
        D.newcavelevel(lv)
        cnt=Counter()
        for x in range(D.MAXX):
            for y in range(D.MAXY):
                it=D.item[x][y]; m=D.mitem[x][y].mon
                if it==itm.ONOTHING: cnt['floor']+=1
                for n in ('OIVTRAPDOOR','OPIT','OELEVATORDOWN','OELEVATORUP','OTRAPARROWIV','OIVDARTRAP','OIVTELETRAP','OALTAR','OTHRONE','OFOUNTAIN','OCLOSEDDOOR','OSTAIRSUP','OSTAIRSDOWN'):
                    if it==getattr(itm,n): cnt[n]+=1
                if m: cnt['mon']+=1
                if m==M.DEMONPRINCE: cnt['prince']+=1
                if m and (D.stealth[x][y]&D.STEALTH_AWAKE): cnt['awake']+=1
                if m and it!=itm.ONOTHING: cnt['mon_on_object']+=1
        for k,v in cnt.items(): tot[lv][k]+=v
    g.close()
for lv in sorted(tot):
    print(lv, {k: round(v/N,2) for k,v in sorted(tot[lv].items())})

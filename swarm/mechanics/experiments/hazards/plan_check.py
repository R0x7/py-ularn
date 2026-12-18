# RESEARCH SANDBOX ONLY (edits engine state).  Replays routes from swarm/tools/hazards.py `runs` on V3
# with an invisible trap door on every floor square the plan does not mark as checked.
#   USER=agent python3 swarm/mechanics/experiments/hazards/plan_check.py
import sys, random
import os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', 'tools'))
import sandbox as S, hazards as H
from pyularn import dungeon as D, itm, monster as M, player as P
random.seed(7)
good=bad=fell=0; checks=0; keys=0
IV=(itm.OIVTRAPDOOR,itm.OIVTELETRAP,itm.OTRAPARROWIV,itm.OIVDARTRAP)
for s in range(40):
    g=S.start(seed=7000+s)
    D.newcavelevel(18)
    for x in range(D.MAXX):
        for y in range(D.MAXY):
            D.mitem[x][y].mon=0
    # make every bare floor square an invisible trap door: any checked square can fire
    rows=["".join('#' if D.item[x][y]==itm.OWALL else ' ' if D.item[x][y]==itm.ONOTHING else 'o' for x in range(D.MAXX)) for y in range(D.MAXY)]
    floors=[(x,y) for y in range(17) for x in range(67) if rows[y][x]==' ']
    a,b=random.sample(floors,2)
    path=H.runs(rows,a,b)
    if not path: continue
    chk={sq for k,sq in path if k.islower()}
    for (x,y) in floors:
        if (x,y)!=a and (x,y) not in chk: D.item[x][y]=itm.OIVTRAPDOOR
    P.playerx,P.playery=a
    S.c[P.HPMAX]=S.c[P.HP]=99999
    M.rmst=10**6
    nchk=len(chk)
    for k,_ in path: g.send(k)
    ok=(P.playerx,P.playery)==b and D.level==18
    good+=ok; bad+=(not ok)
    if not ok: print('MISMATCH',a,b,path,(P.playerx,P.playery),D.level)
    checks+=nchk; keys+=len(path)
    g.close()
print('planned routes replayed with a trap door on every square that is not a planned check: arrived %d, wrong %d; (planned checks %d keys %d)'%(good,bad,checks,keys))

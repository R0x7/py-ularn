# RESEARCH SANDBOX ONLY: edits engine state to check swarm/tools/lure.py against the engine. Never use in a counted game.
# Run: USER=agent python3 lure_solver_check.py        (all 20 canned V5 maps, doors opened, other monsters and floor objects removed)
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, here); sys.path.insert(0, os.path.join(here, '..', '..', '..', '..')); sys.path.insert(0, os.path.join(here, '..', '..', '..', 'tools'))
from sandbox import *
import lure

def run(idx):
    sol = lure.solve(lure.load(idx), doors=True)
    out = []
    for goal in ('grab', 'away', 'hold'):
        if goal not in sol:
            out.append('%s none' % goal); continue
        n, s, keys, end, luc = sol[goal]
        g = start(1001); c = player.c
        real = dungeon.rund; calls = [0]
        def forced(n_):
            calls[0] += 1
            return idx if calls[0] == 1 else real(n_)
        dungeon.rund = forced            # first rund() of a V5 build picks the map (dungeon.py:319)
        dungeon.newcavelevel(20); dungeon.rund = real
        clear_others(); P = find_luc()
        for x in range(67):
            for y in range(17):
                if dungeon.item[x][y] == itm.OCLOSEDDOOR: dungeon.item[x][y] = itm.OOPENDOOR
                elif dungeon.item[x][y] not in (itm.OWALL, itm.ONOTHING, itm.OOPENDOOR) and (x, y) != P: dungeon.item[x][y] = itm.ONOTHING
        c[player.HP] = c[player.HPMAX] = 5000; c[player.STEALTH] = 0
        player.playerx, player.playery = s
        for k in keys:
            if k == 'R': c[player.HOLDMONST] = 30; k = '.'   # stands for reading hold monsters (one turn)
            g.send(k)
            if 'take it' in g.screen.split('\n')[-1] or 'magic potion' in ''.join(g.screen.split('\n')[-3:]): g.send('t')
        has = any(player.iven[i] == itm.OPOTION and player.ivenarg[i] == 21 for i in range(26))
        ok = has and c[player.HP] == 5000 and (player.playerx, player.playery) == end and find_luc() == luc
        out.append('%s %d %s' % (goal, n, 'OK' if ok else 'MISMATCH has=%s hp=%d you=%s luc=%s want %s %s' % (has, c[player.HP], (player.playerx, player.playery), find_luc(), end, luc)))
        g.close()
    return out

for i in (range(20) if len(sys.argv) < 2 else [int(a) for a in sys.argv[1:]]):
    print('map', i, run(i))

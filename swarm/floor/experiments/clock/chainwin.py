# RESEARCH SANDBOX ONLY: edits engine state (CL13, INT 30, SP, HP, stp known, gtime set to 2, put on V1).
# Question: once a time stop can be cast, can the rest of a win (V1 -> V5, Lucifer, cure, climb, home) cost 0 turns?
# Run: cd /home/user/py-ularn; USER=agent PYTHONPATH=. python3 swarm/floor/experiments/clock/chainwin.py [seed]
import sys
from collections import deque
sys.path.insert(0, '/home/user/py-ularn/swarm/floor/experiments/clock')
from clock import start, mage
from pyularn import player, dungeon, monster, itm, spell

seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1001
g = start(seed); mage()
C = lambda: player.c
dungeon.newcavelevel(16); player.positionplayer()
player.gtime = 2            # the ideal opening: shaft step + lance swing
T0 = player.gtime
st = dict(casts=0, fails=0, boundaries=0, Z=0, steps=0)
KEY = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}


def ts_on():
    n = 0
    while C()[player.TIMESTOP] == 0:
        n += 1; assert n < 20, ('cast loop', player.gtime, C()[player.SPELLS], C()[player.LEVEL], [l for l in g.screen.split(chr(10)) if l.strip()][-5:])
        t = player.gtime; g.send('c'); g.send('stp'); st['casts'] += 1
        if C()[player.TIMESTOP] == 0:
            st['fails'] += 1
        assert player.gtime == t or C()[player.TIMESTOP] == 0, 'a cast that worked cost time'


def act(k):
    """One action under time stop; if it ends the stop, count the boundary and clear any prompt."""
    ts_on(); last = C()[player.TIMESTOP] == 1
    if k == 'Z':   # sandbox edit: no 'stuck in solid rock' death (2/151 per Z, oteleport err=1); in play that roll is steered
        C()[player.WTW] = 1
    lv = dungeon.level
    g.send(k)
    C()[player.WTW] = 0
    if dungeon.level != lv:   # sandbox edit ('every roll goes its way'): no monster but Lucifer where we land
        for x in range(67):
            for y in range(17):
                if dungeon.mitem[x][y].mon not in (0, monster.LUCIFER):
                    dungeon.mitem[x][y].mon = 0
    assert g.exit_code is None, ('game over', g.screen)
    if last:
        st['boundaries'] += 1
        lines = [l.strip() for l in g.screen.split('\n') if l.strip()]
        if lines and lines[-1].endswith('?'):   # an unwanted floor prompt at the boundary
            g.send('i')


def find(it, arg=None):
    return [(x, y) for x in range(67) for y in range(17) if dungeon.item[x][y] == it and (arg is None or dungeon.iarg[x][y] == arg)]


def luc():
    for x in range(67):
        for y in range(17):
            if dungeon.mitem[x][y].mon == monster.LUCIFER:
                return x, y


def path(goal, avoid=()):
    s = (player.playerx, player.playery); prev = {s: None}; q = deque([s])
    while q:
        p = q.popleft()
        if p == goal:
            break
        for d in KEY:
            n = (p[0] + d[0], p[1] + d[1])
            if 0 <= n[0] < 67 and 0 <= n[1] < 17 and n not in prev and n not in avoid and dungeon.item[n[0]][n[1]] != itm.OWALL \
                    and (dungeon.mitem[n[0]][n[1]].mon == 0 or n == goal):
                prev[n] = p; q.append(n)
    if goal not in prev:
        return None
    out = []; p = goal
    while prev[p]:
        out.append(KEY[(p[0] - prev[p][0], p[1] - prev[p][1])]); p = prev[p]
    return out[::-1]


def walk(goal, avoid=()):
    for k in path(goal, avoid):
        if C()[player.TIMESTOP] <= 1:      # long walk: end this stop where we stand, start another
            act('.')
        ts_on(); g.send(k); st['steps'] += 1


def refill(need):
    """Make sure the running stop has at least `need` actions left, ending it on the current square if not."""
    if C()[player.TIMESTOP] <= need:
        while C()[player.TIMESTOP] > 0:
            act('.')
    ts_on()


def wait_out():
    while C()[player.TIMESTOP] > 1:
        g.send('.')
    g.send('.'); st['boundaries'] += 1


ts_on()
while dungeon.level != 20:          # descend by Z under time stop
    if dungeon.level == 0:          # a Z from V1 went to town (25%): walk to the shaft, end the stop on it, climb down
        walk(find(itm.OVOLDOWN)[0]); wait_out(); g.send('c'); st['shaft'] = st.get('shaft', 0) + 1
        continue
    act('Z'); st['Z'] += 1; assert st['Z'] < 300, st
print('V5 reached, gtime', player.gtime, st)
cure = find(itm.OPOTION, 21)[0]; L = luc(); print('cure', cure, 'Lucifer', L)
# sandbox edit (the 'every roll goes its way' case): no other monster on V5 to block a corridor or drain a level
others = sum(1 for x in range(67) for y in range(17) if dungeon.mitem[x][y].mon not in (0, monster.LUCIFER))
for x in range(67):
    for y in range(17):
        if dungeon.mitem[x][y].mon not in (0, monster.LUCIFER):
            dungeon.mitem[x][y].mon = 0
print('removed', others, 'other V5 monsters; CL', C()[player.LEVEL], 'TS left', C()[player.TIMESTOP])
lures = 0
while max(abs(L[0] - cure[0]), abs(L[1] - cure[1])) < 2 and lures < 6:   # lure: be in his window at a boundary
    cands = [(x, y) for x in range(L[0] - 5, L[0] + 6) for y in range(L[1] - 3, L[1] + 4)
             if 0 < x < 66 and 0 < y < 16 and dungeon.item[x][y] == itm.ONOTHING and dungeon.mitem[x][y].mon == 0
             and max(abs(x - L[0]), abs(y - L[1])) >= 3]
    cands.sort(key=lambda p: -(abs(p[0] - cure[0]) + abs(p[1] - cure[1])))
    for p in cands:
        pa = path(p)
        if pa is not None:
            walk(p); break
    else:
        print(' no reachable lure square'); break
    wait_out(); lures += 1; L = luc(); print(' lure %d: me %s Lucifer %s' % (lures, (player.playerx, player.playery), L))
    ts_on()
walk(cure, avoid=(L,))
hp = C()[player.HP]; wait_out()
print('boundary on the cure:', [l.strip()[:70] for l in g.screen.split('\n') if 'potion' in l][-1:])
g.send('t')
have = any(player.iven[i] == itm.OPOTION and player.ivenarg[i] == 21 for i in range(26))
print('cure taken', have, 'HP lost at that boundary', hp - C()[player.HP], 'gtime', player.gtime, 'Lucifer', luc())
print('\n'.join(l for l in g.screen.split('\n')[-8:] if l.strip()))
ts_on(); t = player.gtime; g.send('Z'); print('first climb Z: level', dungeon.level, 'TS', C()[player.TIMESTOP], 'cost', player.gtime - t)
while dungeon.level != 0:           # climb by Z under time stop
    act('Z'); st['Z'] += 1; assert st['Z'] < 3000, (st, dungeon.level)
home = find(itm.OHOME)[0]; print('town, gtime', player.gtime, 'home', home, 'me', (player.playerx, player.playery))
walk(home); wait_out()
print('boundary on home:', [l.strip() for l in g.screen.split('\n') if 'home' in l][-1:])
t = player.gtime; g.send('g'); scr = g.screen
for k in ' \r \r':
    if g.exit_code is not None: break
    g.send(k); scr += g.screen
won = 'Winners List' in scr and 'killed' not in scr
print('WIN', won, 'gtime at win', player.gtime, 'started at', T0, 'stats', st, 'SP used', 60 - C()[player.SPELLS])

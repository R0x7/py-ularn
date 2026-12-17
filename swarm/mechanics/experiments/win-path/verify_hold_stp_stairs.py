# RESEARCH SANDBOX ONLY: edits engine state. Verifier checks for win-path.md. Run: USER=agent python3 FILE hold | stp | stairs
import os, sys
sys.path.insert(0, '/home/user/py-ularn/swarm/mechanics/experiments/win-path'); sys.path.insert(0, '/home/user/py-ularn')
from sandbox import *
from pyularn import spell
def last(g, n=3): return [l for l in g.screen.split('\n') if l.strip()][-n:]
which = sys.argv[1]
g = start(int(sys.argv[2]) if len(sys.argv) > 2 else 1001); c = player.c
c[player.HP] = c[player.HPMAX] = 5000
def free_adj(x, y):
    for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
        if dungeon.item[x+dx][y+dy] == itm.ONOTHING and dungeon.mitem[x+dx][y+dy].mon == 0: return x+dx, y+dy

if which == 'hold':
    dungeon.newcavelevel(20); clear_others()
    L = find_luc(); print('luc', L)
    player.playerx, player.playery = free_adj(*L)
    c[player.HOLDMONST] = 30
    hp = c[player.HP]
    for i in range(28): g.send('.')
    print('after 28 waits adjacent under hold: luc', find_luc(), 'hp lost', hp - c[player.HP], 'hold left', c[player.HOLDMONST])
    for i in range(4): g.send('.')
    print('after hold ends: luc', find_luc(), 'hp lost', hp - c[player.HP], 'hold', c[player.HOLDMONST])
    # hld spell
    c[player.HP] = 5000; c[player.LEVEL] = 9; c[player.INTELLIGENCE] = 30; c[player.SPELLS] = 50
    player.spelknow[spell.SPELL_HLD] = 1
    n = 0
    while c[player.HOLDMONST] == 0 and n < 10:
        g.send('m'); g.send('hld'); n += 1
    print('hld casts', n, 'HOLDMONST', c[player.HOLDMONST], last(g, 3)[0])
    L = find_luc(); hp = c[player.HP]
    k = c[player.HOLDMONST]
    for i in range(k - 1): g.send('.')
    print('held by spell', k, 'turns: luc', L, '->', find_luc(), 'hp lost', hp - c[player.HP])

if which == 'stp':
    dungeon.newcavelevel(20); clear_others()
    L = find_luc()
    px, py = free_adj(*L)
    player.playerx, player.playery = px, py
    c[player.TIMESTOP] = 6
    t0 = player.gtime
    # try to walk into Lucifer
    dx, dy = L[0]-px, L[1]-py
    key = {(1,0):'l',(-1,0):'h',(0,1):'j',(0,-1):'k'}[(dx,dy)]
    g.send(key)
    print('walk into Lucifer under stp: pos', (player.playerx, player.playery), 'was', (px,py), 'luc', find_luc(), 'TIMESTOP', c[player.TIMESTOP], 'gtime+', player.gtime - t0)
    # stand on a pit under time stop
    pits = find_item(itm.OPIT); print('pits', pits)
    c[player.TIMESTOP] = 30
    player.playerx, player.playery = pits[0]
    for i in range(25): g.send('.')
    print('25 turns on V5 pit under stp: level', dungeon.level, 'alive', g.exit_code is None, 'TIMESTOP', c[player.TIMESTOP], 'gtime+', player.gtime - t0)
    # expiry on the cure square: move Lucifer 2 squares away, stand on cure
    cure = find_item(itm.OPOTION, 21)[0]
    dungeon.mitem[L[0]][L[1]].mon = 0
    ax, ay = free_adj(*cure)
    dungeon.mitem[ax][ay].mon = monster.LUCIFER; dungeon.hitp[ax][ay] = 32767; dungeon.stealth[ax][ay] = 2
    player.playerx, player.playery = cure
    c[player.TIMESTOP] = 2; hp = c[player.HP]
    g.send('.'); print('stp=1:', last(g, 3)[0][:60], 'hp lost', hp - c[player.HP])
    g.send('.'); print('stp=0:', [l[:70] for l in last(g, 4)], 'hp lost', hp - c[player.HP])
    g.send('t'); print('took:', any(player.iven[i]==itm.OPOTION and player.ivenarg[i]==21 for i in range(player.IVENSIZE)), 'hp lost', hp - c[player.HP])

if which == 'stairs':
    dungeon.newcavelevel(16)
    sd = find_item(itm.OSTAIRSDOWN)[0]
    # pre-generate V2, put an awake monster next to its up stairs
    dungeon.newcavelevel(17)
    su = find_item(itm.OSTAIRSUP)[0]
    for x in range(67):
        for y in range(17): dungeon.mitem[x][y].mon = 0
    a = free_adj(*su)
    dungeon.mitem[a[0]][a[1]].mon = monster.DEMONPRINCE; dungeon.hitp[a[0]][a[1]] = 1000; dungeon.stealth[a[0]][a[1]] = 2
    dungeon.newcavelevel(16)
    for x in range(67):
        for y in range(17): dungeon.mitem[x][y].mon = 0
    ax, ay = free_adj(*sd)
    player.playerx, player.playery = ax, ay
    key = {(1,0):'l',(-1,0):'h',(0,1):'j',(0,-1):'k'}[(sd[0]-ax, sd[1]-ay)]
    t0 = player.gtime; hp = c[player.HP]
    g.send(key); print('on stairs prompt', last(g, 1), 'gtime+', player.gtime - t0)
    g.send('d'); print('after d: level', dungeon.level, 'pos', (player.playerx, player.playery), 'upstairs', su, 'gtime+', player.gtime - t0, 'hp lost before any key on V2:', hp - c[player.HP])

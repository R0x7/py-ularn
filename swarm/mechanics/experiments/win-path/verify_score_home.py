# RESEARCH SANDBOX ONLY: edits engine state. Verifier checks for win-path.md. Run: USER=agent python3 FILE score | home 39999 | home 40000
import os, sys
sys.path.insert(0, '/home/user/py-ularn/swarm/mechanics/experiments/win-path'); sys.path.insert(0, '/home/user/py-ularn')
from sandbox import *
from pyularn import object as obj, spell
c = None
def last(g, n=3): return [l for l in g.screen.split('\n') if l.strip()][-n:]
def find(it): return find_item(it)
which = sys.argv[1]

if which == 'score':
    g = start(1001); c = player.c
    c[player.GOLD] = 100000
    base = [0]*len(dungeon.beenhere)
    def sc(levels, exp=0, hard=0):
        for i in range(len(dungeon.beenhere)): dungeon.beenhere[i] = 0
        for l in levels: dungeon.beenhere[l] = 1
        c[player.EXPERIENCE] = exp; c[player.HARDGAME] = hard
        return scores.calc_score(1), scores.calc_score(0)
    print('volcano only 0,16..20', sc([0,16,17,18,19,20]))
    print('with DL1', sc([0,1,16,17,18,19,20]))
    print('town only', sc([0]))
    print('volcano only, exp 500000, hard 3', sc([0,16,17,18,19,20], 500000, 3))
    print('inv value sum', sum(store.item_value(player.iven[i], player.ivenarg[i]) for i in range(player.IVENSIZE)), 'empty slot', store.item_value(0,0))

if which == 'home':
    g = start(1001); c = player.c
    hx, hy = find(itm.OHOME)[0]
    print('home at', hx, hy, 'player', player.playerx, player.playery, 'gtime', player.gtime)
    # put cure in pack
    player.iven[20] = itm.OPOTION; player.ivenarg[20] = 21
    # stand left of home if free
    player.playerx, player.playery = hx-1, hy
    print('item left of home', dungeon.item[hx-1][hy])
    # monster adjacent to home square
    dungeon.mitem[hx+1][hy].mon = monster.LEMMING; dungeon.hitp[hx+1][hy] = 5
    c[player.HOLDMONST] = 50
    g.send('l')
    print('with monster adjacent:', last(g, 2), 'pos', player.playerx, player.playery)
    dungeon.mitem[hx+1][hy].mon = 0
    for xx in range(67):
        for yy in range(17): dungeon.mitem[xx][yy].mon = 0
    player.gtime = int(sys.argv[2])
    g.send('.')
    print('gtime at prompt', player.gtime, last(g, 2))
    g.send('g', timeout=30)
    print(g.screen[:600]); print('exit', g.exit_code, g.error)

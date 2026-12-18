# RESEARCH SANDBOX ONLY (edits engine state; never use for a counted game).
# Verifier experiments behind the "(verified by experiment)" tags and the Corrections in hazards.md.
#   USER=agent python3 swarm/mechanics/experiments/hazards/verify_hazards.py [refused_drop accepted_drop scare probe_wakes timestop_actions hit_run_clock arrival_square timestop_door]
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', '..', '..'))
sys.path.insert(0, HERE)
os.environ.setdefault("USER", "agent")
import sandbox as S
from pyularn import player as P, dungeon as D, monster as M, itm, spell, ularn_game

def c(): return P.c

def refused_drop():
    """d.1 on a hidden trap door: refusal, then the turn re-examines the square."""
    falls = refused = 0; n = 60
    for s in range(n):
        g = S.start(seed=5000 + s)
        D.newcavelevel(18); S.corridor()
        for x in range(6, 61): D.item[x][8] = itm.OIVTRAPDOOR
        P.c[P.HPMAX] = P.c[P.HP] = 9999; P.c[P.GOLD] = 100
        g.send('L')                      # wall-ended run: now on x=60, a hidden trap door, unexamined
        assert D.level == 18 and P.playerx == 60, (D.level, P.playerx)
        g.send('d.')
        refused += ('something here already' in g.screen)
        falls += (D.level != 18)
        g.close()
    print("refused gold drop on hidden trap door: refused %d/%d, fell on that same turn %d/%d (5/17=%.0f%%)"
          % (refused, n, falls, n, 500/17))

def accepted_drop():
    g = S.start(seed=5100)
    D.newcavelevel(18); S.corridor()
    P.c[P.GOLD] = 100
    g.send('l'); g.send('d.'); g.send('1\r')
    a = (P.c[P.GOLD], D.item[P.playerx][P.playery] == itm.OGOLDPILE)
    g.send('.')
    b = (P.c[P.GOLD], D.item[P.playerx][P.playery] == itm.OGOLDPILE)
    g.send('.')
    cc = (P.c[P.GOLD], D.item[P.playerx][P.playery] == itm.OGOLDPILE)
    print("accepted drop: after drop (gold, pile here)=%s; +1 wait %s; +2 waits %s" % (a, b, cc))
    g.close()

def scare():
    g = S.start(seed=5200)
    D.newcavelevel(16); S.corridor()
    P.playerx = 30
    res = {}
    for label, hand, sc in (("scare only", 0, 500), ("hand only", 1, 0), ("hand+scare", 1, 500)):
        for mon in (M.DEMONLORD, M.DEMONLORD + 1, M.DEMONPRINCE, M.REDDRAGON):
            hits = 0; n = 600
            P.iven[10] = itm.OHANDofFEAR if hand else itm.ONOTHING
            P.c[P.SCAREMONST] = sc
            for _ in range(n):
                for x in range(D.MAXX):
                    D.mitem[x][8].mon = 0
                S.put(mon, 31, 8)
                P.c[P.HPMAX] = P.c[P.HP] = 10**7
                P.hitflag = 0
                M.movemt(31, 8)
                hits += (P.c[P.HP] != 10**7) or P.hitflag
            print("  %-10s %-20s adjacent in a corridor: attacks %d/%d turns" % (label, M.monster[mon].name, hits, n))
    g.close()

def probe_wakes():
    """A resisted touch spell makes the target the 'last monster hit': it then moves under stealth."""
    g = S.start(seed=5300)
    D.newcavelevel(16); S.corridor()
    P.playerx = 10
    S.put(M.DEMONPRINCE, 14, 8, awake=False)   # asleep, 4 columns away
    P.c[P.STEALTH] = 1000; P.c[P.HPMAX] = P.c[P.HP] = 10**6
    for _ in range(10): g.send('.')
    pos0 = [x for x in range(D.MAXX) if D.mitem[x][8].mon]
    M.last_monst_hx, M.last_monst_hy = 14, 8   # what spell.direct does on a resisted touch spell
    for _ in range(10): g.send('.')
    pos1 = [x for x in range(D.MAXX) if D.mitem[x][8].mon]
    print("stealth, sleeping prince: 10 waits -> at x=%s; after becoming 'last monster hit', 10 waits -> x=%s, HP lost %d"
          % (pos0, pos1, 10**6 - P.c[P.HP]))
    g.close()

def timestop_actions():
    g = S.start(seed=5400)
    D.newcavelevel(18); S.corridor()
    D.item[7][8] = itm.OSTAIRSUP
    D.item[9][8] = itm.OPOTION; D.iarg[9][8] = 21
    P.c[P.TIMESTOP] = 6
    g.send('ll')
    s1 = 'staircase' in g.screen
    g.send('ll')
    s2 = 'potion' in g.screen
    print("time stop: on stairs prompt shown=%s; on cure square prompt shown=%s; timestop left %d" % (s1, s2, P.c[P.TIMESTOP]))
    g.send('.'); g.send('.')
    print("  after it ran out (still on the cure square): prompt shown=%s" % ('potion' in g.screen))
    g.close()

def hit_run_clock():
    g = S.start(seed=5500)
    D.newcavelevel(16); S.corridor()
    P.c[P.HPMAX] = P.c[P.HP] = 10**6
    t0 = P.gtime
    g.send('L')
    print("wall run of %d squares: clock +%d" % (P.playerx - 5, P.gtime - t0))
    g.close()

def arrival_square():
    """positionplayer only accepts ONOTHING squares: arrivals never land on a hidden trap."""
    bad = 0; n = 0
    for s in range(15):
        g = S.start(seed=5600 + s)
        for lev in (16, 17, 18, 19, 20):
            P.playerx = M.rnd(D.MAXX - 2); P.playery = M.rnd(D.MAXY - 2)
            D.newcavelevel(lev)
            n += 1
            bad += D.item[P.playerx][P.playery] != itm.ONOTHING
        g.close()
    print("arrivals by newcavelevel on V1-V5: %d of %d on a non-empty square" % (bad, n))

def timestop_door():
    g = S.start(seed=5700)
    D.newcavelevel(20); S.corridor()
    D.item[8][8] = itm.OCLOSEDDOOR; D.iarg[8][8] = 7
    P.c[P.TIMESTOP] = 8; hp = P.c[P.HP]
    g.send('llllll')
    print("time stop, closed trapped door at x=8: player now x=%d, door still closed=%s, HP change %d, enhance_interface=%s"
          % (P.playerx, D.item[8][8] == itm.OCLOSEDDOOR, P.c[P.HP] - hp, ularn_game.enhance_interface))
    g.close()
    g = S.start(seed=5701)
    D.newcavelevel(20); S.corridor()
    D.item[8][8] = itm.OCLOSEDDOOR; D.iarg[8][8] = 7
    g.send('L')
    print("no time stop, run 'L' toward the door: x=%d, prompt=%s" % (P.playerx, 'open' in g.screen))
    g.close()

for name in sys.argv[1:] or ['refused_drop', 'accepted_drop', 'scare', 'probe_wakes', 'timestop_actions', 'hit_run_clock', 'arrival_square', 'timestop_door']:
    print('==', name); globals()[name]()


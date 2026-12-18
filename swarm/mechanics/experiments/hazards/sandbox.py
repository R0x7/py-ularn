# RESEARCH SANDBOX ONLY (edits engine state; never use for a counted game).
# Settles the claims in swarm/mechanics/hazards.md.
#   USER=agent python3 swarm/mechanics/experiments/hazards/sandbox.py [name ...]
import os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..')
sys.path.insert(0, ROOT)
os.environ.setdefault("USER", "agent")
from tests.harness import HeadlessGame
from pyularn import player, dungeon, monster, itm, scores
P, D, M = player, dungeon, monster
c = player.c


def start(seed=1001, cls='e'):
    global c
    g = HeadlessGame(seed=seed)
    c = player.c                                   # engine.reset() rebinds it
    g.send(cls)
    for k in ('\r', ' ', '\r', '\033'):
        if '@' in g.screen and 'LV:' in g.screen:
            break
        g.send(k)
    return g


def corridor(y=8, x0=5, x1=60):
    """Empty level: walls everywhere but one corridor on row y; player at x0."""
    for x in range(D.MAXX):
        for yy in range(D.MAXY):
            D.item[x][yy] = itm.OWALL
            D.iarg[x][yy] = 0
            D.mitem[x][yy].mon = 0
            D.hitp[x][yy] = 0
            D.stealth[x][yy] = 0
    for x in range(x0, x1 + 1):
        D.item[x][y] = itm.ONOTHING
    P.playerx, P.playery = x0, y


def put(mon, x, y, awake=True):
    D.mitem[x][y].mon = mon
    D.hitp[x][y] = M.monster[mon].hitpoints
    D.stealth[x][y] = D.STEALTH_AWAKE if awake else 0


def double_attack():
    """A monster with a special attack gets the special AND a normal blow."""
    g = start()
    D.newcavelevel(16); corridor()
    put(M.REDDRAGON, 6, 8)
    for label, fr in (("no fire resistance", 0), ("fire resistance 1000", 1000)):
        c[P.FIRERESISTANCE] = fr
        c[P.MOREDEFENSES] = -c[P.AC]; P.recalc()
        lo, hi, tot, n = 10**9, 0, 0, 400
        for _ in range(n):
            c[P.HPMAX] = c[P.HP] = 100000
            M.hitplayer(6, 8)
            d = 100000 - c[P.HP]
            lo, hi, tot = min(lo, d), max(hi, d), tot + d
        print("red dragon vs AC %d, %s: loss per attack min %d max %d mean %.1f "
              "(fire alone 26-45, bite alone 24-36)" % (c[P.AC], label, lo, hi, tot / n))
    g.close()


def run_traps():
    """Running (HJKLYUBN) never calls lookforobject between steps."""
    for mode, key in (("walk 'l' x40", 'l' * 40), ("run 'L'", 'L')):
        falls = 0
        trials = 40
        for s in range(trials):
            g = start(seed=2000 + s)
            D.newcavelevel(18); corridor()         # V3: a trap door drops to V4
            for x in range(6, 46):                 # 40 invisible trap doors in a row
                D.item[x][8] = itm.OIVTRAPDOOR
            c[P.HPMAX] = c[P.HP] = 9999
            g.send(key)
            falls += (D.level != 18)
            if mode.startswith("run") and s == 0:
                print("  run ended at x=%d on level %d (wall at 61)" % (P.playerx, D.level))
            g.close()
        print("%s over 40 invisible trap doors: fell in %d of %d games" % (mode, falls, trials))


def run_ends():
    """A run that ends against a wall leaves no turn for its last square."""
    falls = waits = 0
    trials = 40
    for s in range(trials):
        g = start(seed=3000 + s)
        D.newcavelevel(18); corridor()
        for x in range(6, 61):                     # trap doors up to the end wall
            D.item[x][8] = itm.OIVTRAPDOOR
        c[P.HPMAX] = c[P.HP] = 9999
        t0 = P.gtime
        g.send('LHLHLH')                           # six full-length runs, ends on traps
        falls += (D.level != 18)
        if s == 0:
            print("  six runs: x=%d level %d clock +%d" % (P.playerx, D.level, P.gtime - t0))
        g.send('L')                                # to x=60, an invisible trap door
        n = 0
        while D.level == 18 and n < 60:
            g.send('.'); n += 1
        waits += n
        g.close()
    print("six wall-to-wall runs over 55 invisible trap doors, both ends trapped: fell in %d of %d"
          % (falls, trials))
    print("then waiting on the end square: fell after %.1f waits on average (17/5 = 3.4)"
          % (waits / trials))
    g = start(seed=3100)
    D.newcavelevel(18); corridor()
    D.item[20][8] = itm.OPIT
    D.item[30][8] = itm.OIVTELETRAP
    c[P.HPMAX] = c[P.HP] = 9999; c[P.DEXTERITY] = 3
    g.send('L')
    print("run towards a pit at x=20 with DEX 3: now at x=%d on level %d (19 = the run stopped ON the pit and fell)"
          % (P.playerx, D.level))
    g.close()


def timestop_traps():
    """lookforobject is skipped while time is stopped."""
    g = start()
    D.newcavelevel(18); corridor()
    for x in range(6, 30):
        D.item[x][8] = itm.OTRAPDOOR               # visible: always fires
    c[P.HPMAX] = c[P.HP] = 9999
    c[P.TIMESTOP] = 12
    t0 = P.gtime
    g.send('l' * 10)
    print("time stop: 10 steps over visible trap doors -> level %d x=%d clock +%d timestop left %d"
          % (D.level, P.playerx, P.gtime - t0, c[P.TIMESTOP]))
    g.send('l' * 3)
    print("after it ran out: level %d (19 = fell)" % D.level)
    g.close()


def stealth_leak():
    """Awake flags live in one global array that is not saved per level."""
    g = start()
    D.newcavelevel(16)
    first = sum(1 for x in range(D.MAXX) for y in range(D.MAXY)
                if D.mitem[x][y].mon and D.stealth[x][y] & D.STEALTH_AWAKE)
    mons16 = [(x, y) for x in range(D.MAXX) for y in range(D.MAXY) if D.mitem[x][y].mon]
    D.newcavelevel(17)                             # first visit: clears the array
    for (x, y) in mons16:                          # pretend things were awake at those x,y on V2
        D.stealth[x][y] |= D.STEALTH_AWAKE
    D.newcavelevel(16)                             # revisit V1
    awake = sum(1 for (x, y) in mons16
                if D.mitem[x][y].mon and D.stealth[x][y] & D.STEALTH_AWAKE)
    print("V1 first visit: %d awake of %d; after V2 flags set at the same x,y and return: %d awake"
          % (first, len(mons16), awake))
    g.close()


def drain_cl1():
    g = start()
    D.newcavelevel(16); corridor()
    put(M.DEMONPRINCE, 6, 8)
    c[P.HPMAX] = c[P.HP] = 100000
    before = (c[P.LEVEL], c[P.EXPERIENCE], c[P.SPELLMAX])
    for _ in range(20):
        M.spattack(6, 6, 8)
    print("CL1 drained 20 times by a prince: level/exp/spellmax %s -> %s"
          % (before, (c[P.LEVEL], c[P.EXPERIENCE], c[P.SPELLMAX])))
    P.raiseexperience(3000)
    lv = c[P.LEVEL]; hm = c[P.HPMAX]
    M.spattack(6, 6, 8)
    print("CL%d drained once: level %d exp %d, max HP %d -> %d" % (lv, c[P.LEVEL], c[P.EXPERIENCE], hm, c[P.HPMAX]))
    g.close()


def curse_cure():
    g = start()
    c[P.AGGRAVATE] = 1500; c[P.HASTEMONST] = 50; c[P.HALFDAM] = 300
    c[P.ITCHING] = 500; c[P.CLUMSINESS] = 500
    P.iven[5] = itm.OPOTION; P.ivenarg[5] = 20     # instant healing
    g.send('qf')
    print("after instant healing + 1 turn: aggravate %d haste-monst %d halfdam %d itching %d clumsy %d"
          % (c[P.AGGRAVATE], c[P.HASTEMONST], c[P.HALFDAM], c[P.ITCHING], c[P.CLUMSINESS]))
    g.close()


def naga_theft():
    """How often a naga's attack takes a carried item, and can it be the cure."""
    g = start()
    D.newcavelevel(20); corridor()
    put(M.SPIRITNAGA, 6, 8)
    n, stolen, cure = 3000, 0, 0
    for _ in range(n):
        for i in range(P.IVENSIZE):
            P.iven[i] = itm.ONOTHING
        P.iven[0] = itm.OLEATHER; P.iven[1] = itm.ODAGGER; c[P.WEAR] = 0; c[P.WIELD] = 1
        for i in range(2, 8):
            P.iven[i] = itm.OSCROLL; P.ivenarg[i] = 3
        P.iven[8] = itm.OPOTION; P.ivenarg[8] = 21
        c[P.HPMAX] = c[P.HP] = 100000; c[P.GOLD] = 0
        c[P.LEVEL] = 1; c[P.EXPERIENCE] = 0; c[P.CONFUSE] = 0
        D.mitem[6][8].n = 0
        put(M.SPIRITNAGA, 6, 8)
        M.hitplayer(6, 8)
        stolen += sum(1 for i in range(2, 9) if P.iven[i] == itm.ONOTHING)
        cure += (P.iven[8] == itm.ONOTHING)
        for x in range(D.MAXX):                     # it may have teleported: clear the level
            for y in range(D.MAXY):
                D.mitem[x][y].mon = 0
    print("naga attacks at AC %d with 7 loose items: an item stolen in %d of %d (%.1f%%), "
          "the cure in %d (%.2f%%; code says 1/10 x 1/7 = 1.43%%)"
          % (c[P.AC], stolen, n, 100.0 * stolen / n, cure, 100.0 * cure / n))
    g.close()


def itch_clumsy():
    g = start()
    c[P.ITCHING] = 50
    g.send('.....')
    print("itching, 5 turns: wear slot %d shield slot %d (-1 = taken off)" % (c[P.WEAR], c[P.SHIELD]))
    c[P.ITCHING] = 0; c[P.CLUMSINESS] = 50
    g.send('..........')
    print("clumsy, 10 turns: wield slot %d, dagger still in pack: %s, on floor here: %s"
          % (c[P.WIELD], itm.ODAGGER in P.iven, D.item[P.playerx][P.playery] == itm.ODAGGER))
    g.close()


ALL = [double_attack, run_traps, run_ends, timestop_traps, stealth_leak, drain_cl1, curse_cure,
       naga_theft, itch_clumsy]
if __name__ == '__main__':
    want = sys.argv[1:]
    for f in ALL:
        if not want or f.__name__ in want:
            print("== " + f.__name__)
            f()

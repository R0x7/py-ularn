# VERIFIER SANDBOX (edits engine state to set scenes; research only, never a counted game).
# Run: cd /home/user/py-ularn && USER=agent PYTHONPATH=. python3 swarm/mechanics/experiments/combat-growth/verify.py [e1 ... e9]
# e1 special+normal in one blow, e2 AC 45, e3 sum/flo/cld on Lucifer, e5 level perks, e6 fire resistance,
# e7 dex + course, e8 unknown spell code, e9 level drain at CL100
import sys, importlib.util
from collections import Counter
spec = importlib.util.spec_from_file_location('sb', 'swarm/mechanics/experiments/combat-growth/sandbox.py')
sb = importlib.util.module_from_spec(spec); spec.loader.exec_module(sb)
from pyularn import player, dungeon, monster as M, itm, spell
c = sb.c

def e1():
    # special + normal in one blow?
    g = sb.start(); sb.arena(16)
    for mon in (M.REDDRAGON, M.PLATINUMDRAGON, M.HELLHOUND):
        x, y = sb.put(mon, 1, 0, awake=1)
        losses = Counter()
        for _ in range(3000):
            c[player.HP] = c[player.HPMAX] = 10**6
            c[player.MOREDEFENSES] = 0; c[player.WEAR] = -1; c[player.SHIELD] = -1; player.recalc()
            M.hitplayer(x, y)
            losses[10**6 - c[player.HP]] += 1
        ks = sorted(losses)
        print(M.monster[mon].name, 'AC0 loss per blow: min', ks[0], 'max', ks[-1], 'mean %.1f' % (sum(k*v for k, v in losses.items())/3000))
        dungeon.mitem[x][y].mon = 0
    g.close()

def e2():
    # AC 45: every non-demon harmless (HP)?
    g = sb.start(); sb.arena(16)
    bad = {}
    for mon in range(1, M.DEMONLORD):
        x, y = sb.put(mon, 1, 0, awake=1)
        lost = 0; lev0 = 50
        for _ in range(1500):
            if dungeon.mitem[x][y].mon != mon:   # leprechaun/nymph vanish
                sb.put(mon, 1, 0, awake=1)
            c[player.HP] = c[player.HPMAX] = 10**6
            c[player.MOREDEFENSES] = 45; c[player.WEAR] = -1; c[player.SHIELD] = -1; player.recalc()
            M.hitplayer(x, y)
            lost += 10**6 - c[player.HP]
        if lost:
            bad[M.monster[mon].name] = lost
        dungeon.mitem[x][y].mon = 0
    print('AC45, 1500 blows from each non-demon: HP lost by kind:', bad or 'none')
    for ac in (40, 44):
        x, y = sb.put(M.PLATINUMDRAGON, 1, 0, awake=1); lost = 0
        for _ in range(3000):
            c[player.HP] = 10**6; c[player.MOREDEFENSES] = ac; player.recalc()
            M.hitplayer(x, y); lost += 10**6 - c[player.HP]
        print('platinum vs AC', ac, 'mean loss per blow %.2f' % (lost/3000))
    g.close()

def e3():
    # sum / flo / cld on Lucifer, asleep under stealth, amulet of life preservation
    g = sb.start(); sb.arena(16); sb.know('sum', 'flo', 'cld', 'bal', lev=40)
    sb.give(itm.OLIFEPRESERVER)
    c[player.STEALTH] = 10**6; c[player.HOLDMONST] = 0
    x, y = sb.put(M.LUCIFER, 1, 0)
    h0 = dungeon.hitp[x][y]; n = 0
    for _ in range(40):
        c[player.HOLDMONST] = 10**6      # keep him still so only the spell is measured
        g.send('csum')
        if 'irection' in g.screen[-400:]:
            g.send('l'); n += 1
    print('sum on Lucifer: %d casts reached the direction prompt, hp %d -> %d, level %d' % (n, h0, dungeon.hitp[x][y], c[player.LEVEL]))
    h0 = dungeon.hitp[x][y]
    for _ in range(10):
        c[player.HOLDMONST] = 10**6
        g.send('cflo')
    print('flo x10 on Lucifer at CL40: hp %d -> %d' % (h0, dungeon.hitp[x][y]))
    hp0 = c[player.HP]; h0 = dungeon.hitp[x][y]
    for _ in range(10):
        c[player.HOLDMONST] = 10**6
        g.send('ccld')
        if 'irection' in g.screen[-400:]:
            g.send('l')
    print('cld x10 at Lucifer: his hp %d -> %d, my hp lost %d' % (h0, dungeon.hitp[x][y], hp0 - c[player.HP]))
    g.close()

def e5():
    # level perks only for the level you land on
    g = sb.start(); sb.arena(16)
    c[player.LEVEL] = 93; c[player.EXPERIENCE] = player.skill[92]
    player.raiseexperience(player.skill[95] - c[player.EXPERIENCE])   # jump 93 -> 96
    print('jump 93->%d: WTW %d INVIS %d FIRERES %d' % (c[player.LEVEL], c[player.WTW], c[player.INVISIBILITY], c[player.FIRERESISTANCE]))
    c[player.LEVEL] = 97; c[player.EXPERIENCE] = player.skill[96]
    for k in (player.HASTESELF, player.STEALTH): c[k] = 0
    player.raiseexperience(10**9)
    print('jump 97->%d: HASTE %d STEALTH %d knows vpr %d' % (c[player.LEVEL], c[player.HASTESELF], c[player.STEALTH], player.spelknow[spell.SPELL_VPR]))
    g.close()

def e6():
    # fire resistance does nothing?
    g = sb.start(); sb.arena(16)
    x, y = sb.put(M.REDDRAGON, 1, 0, awake=1)
    for fr in (0, 1000000):
        tot = 0
        for _ in range(3000):
            c[player.HP] = c[player.HPMAX] = 10**6; c[player.FIRERESISTANCE] = fr
            c[player.MOREDEFENSES] = 0; c[player.WEAR] = -1; c[player.SHIELD] = -1; player.recalc()
            M.hitplayer(x, y); tot += 10**6 - c[player.HP]
        print('red dragon, fire resistance', bool(fr), 'mean loss %.1f' % (tot/3000))
    g.close()

def e7():
    # dex spell + anything that runs timers down (college course / forward time warp)
    g = sb.start(); sb.arena(16); sb.know('dex', lev=1)
    d0 = c[player.DEXTERITY]
    g.send('cdex'); d1 = c[player.DEXTERITY]
    player.adjusttime(1000)            # what a 10-mobul course does (store.py:584)
    print('dex cast then a course-sized adjusttime: DEX %d -> %d -> %d, DEXCOUNT %d' % (d0, d1, c[player.DEXTERITY], c[player.DEXCOUNT]))
    g.send('cdex'); player.adjusttime(1000)
    print('second cycle: DEX', c[player.DEXTERITY])
    g.close()


def e8():
    # unknown spell code re-prompts and eats keys
    g = sb.start(); sb.arena(16)
    x0, sp0 = player.playerx, c[player.SPELLS]
    g.send('cstph')
    print('cast of an unknown code then "h": moved', x0 - player.playerx, 'SP used', sp0 - c[player.SPELLS], '| tail:', repr(g.screen.strip().splitlines()[-1][-60:]))
    g.close()


def e9():
    # one prince blow at CL100 with a huge experience total, without and with the amulet
    for amulet in (0, 1):
        g = sb.start(); sb.arena(16)
        c[player.LEVEL] = 100; c[player.EXPERIENCE] = 5 * 10**9
        c[player.HP] = c[player.HPMAX] = 10**6
        if amulet:
            sb.give(itm.OLIFEPRESERVER)
        x, y = sb.put(M.DEMONPRINCE, 1, 0, awake=1)
        M.hitplayer(x, y)
        print('prince blow at CL100, exp 5e9, amulet of life preservation %d: level %d, exp %d' % (amulet, c[player.LEVEL], c[player.EXPERIENCE]))
        g.close()


def _main():
    for n in sys.argv[1:] or ['e1', 'e2', 'e3', 'e5', 'e6', 'e7', 'e8', 'e9']:
        print('==', n); globals()[n]()


_main()

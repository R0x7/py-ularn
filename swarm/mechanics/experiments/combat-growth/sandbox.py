# RESEARCH SANDBOX ONLY (edits engine state to set scenes; never a counted game).
# Run: cd /home/user/py-ularn && USER=agent PYTHONPATH=. python3 swarm/mechanics/experiments/combat-growth/sandbox.py [name ...]
import sys
from collections import Counter
from tests.harness import HeadlessGame
from pyularn import player, dungeon, monster, itm, spell, potion, scroll

M = monster


class _C:
    # player.c is rebuilt by engine.reset(); always look it up late
    def __getitem__(self, i): return player.c[i]
    def __setitem__(self, i, v): player.c[i] = v


c = _C()


def start(seed=7, cls='e'):
    g = HeadlessGame(seed=seed)
    g.send(cls)
    for k in ('\r', ' ', '\r', '\033'):
        if 'LV:' in g.screen or 'Lev' in g.screen:
            break
        g.send(k)
    return g


def arena(lev=16):
    """Empty 7x7 floor room on level lev with the player in the middle."""
    dungeon.newcavelevel(lev)
    for x in range(dungeon.MAXX):
        for y in range(dungeon.MAXY):
            dungeon.mitem[x][y].mon = 0
    player.playerx, player.playery = 30, 8
    for x in range(27, 34):
        for y in range(5, 12):
            dungeon.item[x][y] = itm.ONOTHING
    M.rmst = 10 ** 9
    M.last_monst_hx = M.last_monst_hy = -1


def put(mon, dx, dy, awake=0):
    x, y = player.playerx + dx, player.playery + dy
    dungeon.mitem[x][y].mon = mon
    dungeon.hitp[x][y] = M.monster[mon].hitpoints
    dungeon.stealth[x][y] = 2 if awake else 0
    return x, y


def give(item, arg=0, wield=False):
    for i in range(26):
        if player.iven[i] == itm.ONOTHING:
            player.take(item, arg)
            if wield:
                c[player.WIELD] = i
            player.recalc()
            return i


def know(*codes, lev=12, intel=40, sp=10 ** 6):
    for code in codes:
        player.spelknow[spell.spelcode.index(code)] = 1
    c[player.LEVEL] = lev
    c[player.INTELLIGENCE] = intel
    c[player.SPELLS] = c[player.SPELLMAX] = sp
    c[player.HP] = c[player.HPMAX] = 10 ** 6


def adj():
    px, py = player.playerx, player.playery
    return [(x, y, dungeon.mitem[x][y].mon) for x in range(px - 1, px + 2)
            for y in range(py - 1, py + 2) if dungeon.mitem[x][y].mon]


def e_vpr_altar():
    g = start(); arena(16); know('vpr')
    ax, ay = player.playerx + 1, player.playery
    dungeon.item[ax][ay] = itm.OALTAR
    c[player.STEALTH] = 5000
    out = []
    for n in range(3):
        g.send('cvpr')
        out.append(len([m for m in adj() if m[2] == M.DEMONPRINCE]))
    hp0 = c[player.HP]
    for _ in range(30):
        g.send('.')
    print('vpr@altar: princes adjacent after casts 1,2,3 =', out,
          '| altar still there:', dungeon.item[ax][ay] == itm.OALTAR,
          '| HP lost in 30 waits under stealth:', hp0 - c[player.HP],
          '| aggravate:', c[player.AGGRAVATE])
    g.close()


def e_sle_lance():
    g = start(); arena(16); know('sle', 'web', lev=2, intel=40)
    give(itm.OLANCE, 0, wield=True)
    res = {}
    for mon in (M.REDDRAGON, M.PURPLEWORM, M.SPIRITNAGA, M.PLATINUMDRAGON, M.SILVERDRAGON,
                M.WATERLORD, M.DEMONLORD):
        for code in ('sle', 'web'):
            for x, y, m in adj():
                dungeon.mitem[x][y].mon = 0
            c[player.EXPERIENCE] = 0; c[player.LEVEL] = 2   # web needs CL2
            c[player.HOLDMONST] = 0; c[player.STEALTH] = 10 ** 6
            put(mon, 1, 0)
            casts = 0
            while casts < 6 and c[player.EXPERIENCE] == 0:
                c[player.LEVEL] = 2
                g.send('c' + code); casts += 1
                if 'Direction' in g.screen[-300:]:      # a fizzled cast asks for no direction
                    g.send('l')
            res[M.monster[mon].name + '/' + code] = ('dead after %d cast(s)' % casts
                                                    if c[player.EXPERIENCE] else 'immune')
    print('sle/web with the lance wielded (CL2):')
    for k, v in res.items():
        print('   ', k, v)
    g.close()


def e_dex_bug():
    g = start(); arena(16); know('dex', lev=1)
    d0 = c[player.DEXTERITY]
    g.send('cdex'); d1 = c[player.DEXTERITY]
    c[player.DEXCOUNT] = 2
    for _ in range(4):
        g.send('.')
    print('dex spell: DEX', d0, '-> after cast', d1, '-> after expiry', c[player.DEXTERITY])
    h0 = list(c[0:6]); c[player.HERO] = 0
    player.iven[5] = itm.OPOTION; player.ivenarg[5] = potion.PHEROISM
    g.send('qf'); h1 = list(c[0:6]); c[player.HERO] = 2
    for _ in range(4):
        g.send('.')
    print('heroism: stats', h0, '-> drunk', h1, '-> expired', list(c[0:6]))
    g.close()


def e_cre():
    g = start(); arena(16); know('cre', lev=3)
    c[player.STEALTH] = 10 ** 6
    cnt = Counter()
    for _ in range(900):
        for x, y, m in adj():
            dungeon.mitem[x][y].mon = 0
        g.send('ccre')
        for x, y, m in adj():
            cnt[M.monster[m].name] += 1
            if dungeon.stealth[x][y] & 2:
                cnt['AWAKE'] += 1
    print('cre on V1 under stealth, 900 casts (4.3% fizzle):', dict(cnt.most_common()))
    g.close()


def e_sum():
    # Lucifer often shows "unchanged" here: the awake prince and Lucifer drain the
    # caster below CL11 and sum is then refused. A traced run on a fresh game showed
    # sum taking 150 off Lucifer (32767 -> 32617) before the drain.
    g = start(); arena(16); know('sum', 'bal', 'lit', 'cld')
    for mon in (M.DEMONLORD, M.DEMONPRINCE, M.LUCIFER):
        x, y = put(mon, 1, 0)
        h0 = dungeon.hitp[x][y]
        for _ in range(20):
            g.send('csum')
            if 'Direction' in g.screen.splitlines()[-1] or 'Direction' in g.screen[-200:]:
                g.send('l')
            if dungeon.mitem[x][y].mon == 0:
                break
        print('sum x<=20 on', M.monster[mon].name, ': hp', h0, '->',
              dungeon.hitp[x][y] if dungeon.mitem[x][y].mon else 'DEAD')
        dungeon.mitem[x][y].mon = 0
    g.close()


def e_tohit():
    g = start(seed=99); arena(16)
    give(itm.OSLAYER, 0, wield=True)
    x, y = put(M.DEMONPRINCE, 1, 0); dungeon.hitp[x][y] = 10 ** 9
    hits, n = 0, 4000
    for _ in range(n):
        h = dungeon.hitp[x][y]
        c[player.HP] = c[player.HPMAX] = 10 ** 7      # he wakes at the first hit and fights back
        g.send('l')
        hits += dungeon.hitp[x][y] != h
    print('Slayer, Rogue DEX 14 vs demon prince: %d landed of %d swings = %.4f (4/71 = %.4f)'
          % (hits, n, hits / n, 4 / 71))
    g.close()
    # lance: landed hits needed per demon lord (300 a hit); fresh game per lord
    res = {}
    for mon in range(M.DEMONLORD, M.DEMONPRINCE):
        g = start(); arena(16)
        c[player.STEALTH] = 10 ** 6
        c[player.HP] = c[player.HPMAX] = 10 ** 6
        give(itm.OLANCE, 0, wield=True)
        x, y = put(mon, 1, 0)
        hits = n = 0
        while dungeon.mitem[x][y].mon and n < 2000:
            h = dungeon.hitp[x][y]
            g.send('l'); n += 1
            if dungeon.mitem[x][y].mon == 0 or dungeon.hitp[x][y] != h:
                hits += 1
        res[M.monster[mon].name] = hits if c[player.EXPERIENCE] else 'not killed'
        g.close()
    print('lance: landed hits needed per demon lord (d0):', res)


def e_vorpal():
    g = start(); arena(16)
    c[player.HP] = c[player.HPMAX] = 10 ** 6
    c[player.STEALTH] = 10 ** 6
    c[player.DEXTERITY] = 200
    out = {}
    for slot in (0, 1):
        for i in range(26):
            player.iven[i] = itm.ONOTHING
        player.iven[slot] = itm.OVORPAL; c[player.WIELD] = slot; player.recalc()
        beheads = 0
        for _ in range(400):
            x, y = put(M.ZOMBIE, 1, 0); dungeon.hitp[x][y] = 30000
            g.send('l')
            if dungeon.mitem[x][y].mon == 0:
                beheads += 1
            dungeon.mitem[x][y].mon = 0
            c[player.EXPERIENCE] = 0; c[player.LEVEL] = 1
        out['slot ' + 'ab'[slot]] = beheads
    print('Vorpal blade beheadings in 400 hits on a 30000-HP zombie (1/20 expected):', out)
    g.close()


def e_scare():
    g = start(); arena(16); know('sca', 'hld', 'stp', lev=10)
    give(itm.OHANDofFEAR)
    vals = []
    for _ in range(6):
        g.send('csca'); vals.append(c[player.SCAREMONST])
    print('sca with the hand of fear, counter after each of 6 casts:', vals)
    c[player.HOLDMONST] = 30; c[player.TIMESTOP] = 0
    player.iven[7] = itm.OSCROLL; player.ivenarg[7] = scroll.SSPELLEXT
    g.send('rh')
    print('spell extension: hold 30 ->', c[player.HOLDMONST] + 1, '(one turn passed)')
    g.close()


def e_farm(hold=1, batches=60):
    """vpr at an altar with Slayer under stealth. hold=1: cast hld before each vpr."""
    g = start(); arena(16); know('vpr', 'hld', lev=30, intel=40)
    c[player.EXPERIENCE] = player.skill[29]
    c[player.DEXTERITY] = 200            # every swing lands, to isolate the cycle
    c[player.HP] = c[player.HPMAX] = 10 ** 6
    c[player.STEALTH] = 10 ** 6
    give(itm.OSLAYER, 0, wield=True)
    dungeon.item[player.playerx][player.playery - 1] = itm.OALTAR
    dirkey = {(0, 1): 'j', (1, 0): 'l', (0, -1): 'k', (-1, 0): 'h', (1, -1): 'u', (-1, -1): 'y', (1, 1): 'n', (-1, 1): 'b'}
    e0, t0, acts, lv0 = c[player.EXPERIENCE], player.gtime, 0, c[player.LEVEL]
    hp0 = c[player.HP]
    for _ in range(batches):
        if hold:
            g.send('chld'); acts += 1
        g.send('cvpr'); acts += 1
        while adj():
            ms = adj()
            # kill the one standing on the last-kill square first
            ms.sort(key=lambda m: (m[0], m[1]) != (M.last_monst_hx, M.last_monst_hy))
            x, y, m = ms[0]
            g.send(dirkey[(x - player.playerx, y - player.playery)]); acts += 1
    print('farm hold=%d: %d batches, %d actions, %d game turns, exp +%d (%.0f per action), HP lost %d, level %d->%d'
          % (hold, batches, acts, player.gtime - t0, c[player.EXPERIENCE] - e0,
             (c[player.EXPERIENCE] - e0) / acts, hp0 - c[player.HP], lv0, c[player.LEVEL]))
    g.close()


def e_farm_nohold():
    e_farm(hold=0)


def e_farm100(batches=150):
    """The farm as a level-100 Rogue would run it: DEX 14, Slayer +0, natural spell points,
    level-98 haste, level-99 stealth. hld, vpr, then kill; the one on the last-kill square first."""
    g = start(); arena(16); know('vpr', 'hld', lev=100, intel=22, sp=60)
    c[player.EXPERIENCE] = player.skill[99]
    c[player.HP] = c[player.HPMAX] = 400
    c[player.STEALTH] = 99999; c[player.HASTESELF] = 99999
    give(itm.OSLAYER, 0, wield=True)
    dungeon.item[player.playerx][player.playery - 1] = itm.OALTAR
    dirkey = {(0, 1): 'j', (1, 0): 'l', (0, -1): 'k', (-1, 0): 'h', (1, -1): 'u', (-1, -1): 'y', (1, 1): 'n', (-1, 1): 'b'}
    e0, t0, acts, keys, minsp, minhp = c[player.EXPERIENCE], player.gtime, 0, 0, 10 ** 9, 10 ** 9
    for _ in range(batches):
        while c[player.HOLDMONST] < 3:
            g.send('chld'); acts += 1; keys += 4
        g.send('cvpr'); acts += 1; keys += 4
        while adj():
            ms = adj()
            ms.sort(key=lambda m: (m[0], m[1]) != (M.last_monst_hx, M.last_monst_hy))
            x, y, m = ms[0]
            if c[player.HOLDMONST] < 2 and (x, y) == (M.last_monst_hx, M.last_monst_hy):
                g.send('chld'); acts += 1; keys += 4
                continue
            g.send(dirkey[(x - player.playerx, y - player.playery)]); acts += 1; keys += 1
            minsp = min(minsp, c[player.SPELLS]); minhp = min(minhp, c[player.HP])
    dt = player.gtime - t0
    print('farm at CL100 (DEX 14, Slayer +0, haste): %d batches, %d actions, %d keys, %d game turns, exp +%d'
          % (batches, acts, keys, dt, c[player.EXPERIENCE] - e0))
    print('  = %.0f exp per game turn, %.0f per key; lowest SP %d, lowest HP %d of 400, level %d'
          % ((c[player.EXPERIENCE] - e0) / dt, (c[player.EXPERIENCE] - e0) / keys, minsp, minhp, c[player.LEVEL]))
    g.close()


def e_clock():
    g = start(seed=5); arena(16); know('stp', 'has', lev=12)
    x, y = put(M.REDDRAGON, 3, 0, awake=1)
    t0, sp0 = player.gtime, c[player.SPELLS]
    g.send('cstp'); n = c[player.TIMESTOP]; acts = 1
    pos = [(i, j) for i in range(dungeon.MAXX) for j in range(dungeon.MAXY) if dungeon.mitem[i][j].mon]
    while c[player.TIMESTOP] > 1:
        g.send('h' if acts % 2 else 'l'); acts += 1
    pos1 = [(i, j) for i in range(dungeon.MAXX) for j in range(dungeon.MAXY) if dungeon.mitem[i][j].mon]
    g.send('h' if acts % 2 else 'l'); acts += 1        # the action on which it runs out
    pos2 = [(i, j) for i in range(dungeon.MAXX) for j in range(dungeon.MAXY) if dungeon.mitem[i][j].mon]
    print('stp at CL12: counter after the cast %d; %d actions with the cast; clock +%d; SP -%d'
          % (n, acts, player.gtime - t0, sp0 - c[player.SPELLS]))
    print('  awake dragon moved while it ran: %s; moved on the action it ran out, before the next key: %s'
          % (pos != pos1, pos1 != pos2))
    t1 = player.gtime
    g.send('cstp')
    print('recast on the action after it ended: clock +%d' % (player.gtime - t1))
    c[player.TIMESTOP] = 0
    for i, j in pos2:
        dungeon.mitem[i][j].mon = 0
    t0 = player.gtime
    g.send('chas'); h = c[player.HASTESELF]
    for i in range(h):
        g.send('h' if i % 2 else 'l')
    print('has at CL12: counter after the cast %d; those %d actions plus the cast cost clock +%d' % (h, h, player.gtime - t0))
    g.close()


def e_farm_parity(batches=150):
    """No hld: with haste and sure hits (DEX 16), cast vpr only when the haste counter is odd,
    so monsters skip the next pass, then kill the prince on the last-kill square first."""
    g = start(); arena(16); know('vpr', lev=100, intel=22, sp=60)
    c[player.EXPERIENCE] = player.skill[99]
    c[player.DEXTERITY] = 16
    c[player.HP] = c[player.HPMAX] = 400
    c[player.STEALTH] = 99999; c[player.HASTESELF] = 99999
    give(itm.OSLAYER, 0, wield=True)
    dungeon.item[player.playerx][player.playery - 1] = itm.OALTAR
    dirkey = {(0, 1): 'j', (1, 0): 'l', (0, -1): 'k', (-1, 0): 'h', (1, -1): 'u', (-1, -1): 'y', (1, 1): 'n', (-1, 1): 'b'}
    e0, t0, acts, minhp = c[player.EXPERIENCE], player.gtime, 0, 10 ** 9
    for _ in range(batches):
        if c[player.HASTESELF] % 2 == 0:
            g.send('.'); acts += 1               # wait one action to fix the parity
        g.send('cvpr'); acts += 1
        while adj():
            ms = adj()
            ms.sort(key=lambda m: (m[0], m[1]) != (M.last_monst_hx, M.last_monst_hy))
            x, y, m = ms[0]
            g.send(dirkey[(x - player.playerx, y - player.playery)]); acts += 1
            minhp = min(minhp, c[player.HP])
    dt = player.gtime - t0
    print('farm by haste parity, no hld (CL100, DEX 16): %d batches, %d actions, %d game turns, exp +%d = %.0f per game turn; lowest HP %d of 400, level %d'
          % (batches, acts, dt, c[player.EXPERIENCE] - e0, (c[player.EXPERIENCE] - e0) / dt, minhp, c[player.LEVEL]))
    g.close()


ALL = {k[2:]: v for k, v in list(globals().items()) if k.startswith('e_')}
if __name__ == '__main__':
    for name in (sys.argv[1:] or ALL):
        ALL[name]()

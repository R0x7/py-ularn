# Verifier sandbox (edits engine state: rules evidence only, never legal play).
import sys
sys.path.insert(0, '/home/user/py-ularn')
from tests.harness import HeadlessGame
from pyularn import player, dungeon, itm, potion, scroll, store, monster, spell

def start(seed, cls='e'):
    g = HeadlessGame(seed=seed)
    g.send(cls)
    for k in ('\r', ' ', '\r', '\033'):
        if '@' in g.screen and 'LV:' in g.screen:
            break
        g.send(k)
    return g

def clear_pack():
    for i in range(26):
        player.iven[i] = itm.ONOTHING
    player.c[player.WIELD] = player.c[player.WEAR] = player.c[player.SHIELD] = -1

def find(obj):
    for x in range(dungeon.MAXX):
        for y in range(dungeon.MAXY):
            if dungeon.item[x][y] == obj:
                return x, y

def clear_monsters():
    for x in range(dungeon.MAXX):
        for y in range(dungeon.MAXY):
            dungeon.mitem[x][y].mon = 0

def stand_on(obj):
    player.playerx, player.playery = find(obj)

def inv():
    return [(chr(97+i), itm.objectname[player.iven[i]], player.ivenarg[i]) for i in range(26) if player.iven[i] != itm.ONOTHING]

def last(g, n=4):
    return [l.strip() for l in g.screen.split('\n') if l.strip()][-n:]

def e_shop():
    print('== E1 shop: key string, cost, time')
    g = start(7); clear_monsters(); clear_pack()
    player.c[player.GOLD] = 999999
    stand_on(itm.ODNDSTORE)
    t0 = player.gtime
    g.send('.')            # one wait so the prompt comes
    t1 = player.gtime
    for k in 'gt  ttuu aacce\033':
        g.send(k)
    print('  gtime before wait', t0, 'after wait', t1, 'after shopping', player.gtime, 'spent', 999999 - player.c[player.GOLD])
    print('  pack', inv())
    print('  known scrolls', [scroll.scrollname[i].strip() for i in range(len(player.scrollknown)) if player.scrollknown[i]])
    # full pack before gold test
    g.send('i')   # stay
    for i in range(26):
        if player.iven[i] == itm.ONOTHING: player.iven[i] = itm.OCOOKIE
    g.send('.'); g.send('g'); g.send('a')
    print('  full pack msg:', [l for l in last(g, 8) if 'carry' in l or 'gold' in l.lower()][:2])
    g.send('\033')
    g.close()

def e_post():
    print('== E2 trading post: sells worn/wielded, no time; rambo lance refused')
    g = start(7); clear_monsters()
    stand_on(itm.OTRADEPOST)
    g.send('.'); t = player.gtime
    print('  before', inv(), 'wear', player.c[player.WEAR], 'wield', player.c[player.WIELD], 'AC', player.c[player.AC])
    g.send('g'); g.send('a'); g.send('y'); g.send('b'); g.send('y'); g.send('c'); 
    print('  unknown scroll:', [l for l in last(g, 6) if 'unident' in l])
    g.send('\033')
    print('  after', inv(), 'gold', player.c[player.GOLD], 'wear', player.c[player.WEAR], 'wield', player.c[player.WIELD], 'AC', player.c[player.AC], 'dt', player.gtime - t)
    g.close()
    g = start(7, 'h'); clear_monsters()
    stand_on(itm.OTRADEPOST); g.send('.'); g.send('g'); g.send('a')
    print('  rambo:', last(g, 3))
    g.send('\033'); g.close()

def e_curse():
    print('== E3 instant healing / remove curse end aggravate, haste monsters, half damage next turn')
    for what, kind in (('potion', potion.PINSTHEAL), ('scroll', scroll.SREMCURSE)):
        g = start(7); clear_monsters(); clear_pack()
        player.iven[0] = itm.OPOTION if what == 'potion' else itm.OSCROLL
        player.ivenarg[0] = kind
        c = player.c
        c[player.AGGRAVATE] = 800; c[player.HASTEMONST] = 50; c[player.HALFDAM] = 400; c[player.STEALTH] = 300; c[player.HOLDMONST] = 20
        g.send('qa' if what == 'potion' else 'ra')
        a = (c[player.AGGRAVATE], c[player.HASTEMONST], c[player.HALFDAM], c[player.STEALTH], c[player.HOLDMONST])
        g.send('.')
        b = (c[player.AGGRAVATE], c[player.HASTEMONST], c[player.HALFDAM], c[player.STEALTH], c[player.HOLDMONST])
        print('  ', what, 'agg/hastemon/halfdam/stealth/hold after use', a, 'after one more turn', b)
        g.close()

def e_books():
    print('== E8 book values at the post / shop price logic')
    store._init_itm()
    for lev in (2, 10, 15, 16, 17, 18, 19, 20):
        print('  book arg', lev, store.item_value(itm.OBOOK, lev))
    import collections
    g = start(7)
    dungeon.level = 18
    cnt = collections.Counter()
    for _ in range(37000):
        o, a = dungeon.newobject(18)
        cnt[(itm.objectname[o], a if o == itm.OBOOK else None)] += 1
    print('  newobject(18) books per 37000:', [(k, v) for k, v in cnt.items() if 'book' in k[0]])
    g.close()

def e_home():
    print('== E10 home: cure in slot e, gtime 40000 / 40001; no cure at 40001')
    for gt, cure in ((40000, 1), (40001, 1), (40001, 0), (39999, 0)):
        g = start(7); clear_monsters()
        if cure:
            player.iven[4] = itm.OPOTION; player.ivenarg[4] = potion.PCUREDIANTH
        stand_on(itm.OHOME)
        player.gtime = gt - 1
        g.send('.')
        g.send('g', timeout=30)
        txt = g.screen
        res = 'WIN' if 'recover' in txt else ('DIED(time)' if 'kill the doctor' in txt or 'Too bad' in txt else 'alive: ' + ' / '.join(last(g, 2)))
        print('  gtime at door', player.gtime, 'cure', cure, '->', res)
        try: g.close()
        except Exception: pass

def e_prompt_monster():
    print('== E11 adjacent monster: cure prompt still comes, home prompt hidden')
    g = start(7); clear_monsters(); clear_pack()
    x, y = find(itm.OHOME)
    player.playerx, player.playery = x, y
    dungeon.mitem[x+1][y].mon = monster.LEMMING; dungeon.hitp[x+1][y] = 5
    player.c[player.HOLDMONST] = 50
    g.send('.')
    print('  at home with lemming adjacent, prompt shown:', 'go inside' in g.screen)
    # potion square
    dungeon.item[x][y] = itm.OPOTION; dungeon.iarg[x][y] = potion.PCUREDIANTH
    g.send('.')
    print('  cure on floor with lemming adjacent, prompt shown:', 'drink it' in g.screen, '|', [l for l in last(g, 4) if 'potion' in l])
    g.send('t')
    print('  pack', inv())
    g.close()

def e_pump():
    print('== E7 INT pump with real keys (ring +1 and hammer on the floor)')
    g = start(7); clear_monsters(); clear_pack()
    c = player.c
    x, y = player.playerx, player.playery
    # find 2 free floor squares in a row
    for dx in (1, -1):
        if dungeon.item[x+dx][y] == itm.ONOTHING and dungeon.item[x+2*dx][y] == itm.ONOTHING:
            break
    fwd = 'l' if dx == 1 else 'h'; back = 'h' if dx == 1 else 'l'
    dungeon.item[x+dx][y] = itm.OCLEVERRING; dungeon.iarg[x+dx][y] = 1
    dungeon.item[x+2*dx][y] = itm.OHAMMER; dungeon.iarg[x+2*dx][y] = 0
    print('  INT', c[player.INTELLIGENCE], 'gtime', player.gtime)
    for cyc in range(2):
        g.send(fwd); g.send('t')       # ring
        g.send(fwd); g.send('t')       # hammer
        ring = [i for i in range(26) if player.iven[i] == itm.OCLEVERRING][0]
        ham = [i for i in range(26) if player.iven[i] == itm.OHAMMER][0]
        g.send(back)                    # back onto ring square (now empty)
        g.send('d' + chr(97+ring))
        g.send(fwd)
        g.send('d' + chr(97+ham))
        g.send(back); g.send('i'); g.send(back)   # back to start (ring prompt: ignore)
        print('  cycle', cyc+1, 'INT', c[player.INTELLIGENCE], 'DEX', c[player.DEXTERITY], 'gtime', player.gtime, 'pack', inv())
    g.close()

def e_warp():
    print('== E5 hold x2 + extension; warp effect on timers and gtime; stealth not extended; wtw not extended')
    g = start(7); clear_monsters(); clear_pack()
    c = player.c
    for i, a in enumerate((scroll.SHOLDMONST, scroll.SHOLDMONST, scroll.SSPELLEXT)):
        player.iven[i] = itm.OSCROLL; player.ivenarg[i] = a
    c[player.STEALTH] = 300; c[player.WTW] = 10; c[player.TIMESTOP] = 0; c[player.HASTESELF] = 0
    out = []
    for k in 'abc':
        g.send('r' + k); out.append((c[player.HOLDMONST], c[player.STEALTH], c[player.WTW]))
    print('  (hold, stealth, wtw) after hold, hold, extension:', out)
    g.close()

def e_speed():
    print('== E6 haste self: gtime per action; time stop: gtime per action')
    g = start(7); clear_monsters()
    c = player.c
    c[player.HASTESELF] = 100; t = player.gtime
    for _ in range(20): g.send('.')
    print('  haste: 20 actions ->', player.gtime - t, 'turns')
    c[player.HASTESELF] = 0; c[player.TIMESTOP] = 30; t = player.gtime
    for _ in range(20): g.send('.')
    print('  time stop: 20 actions ->', player.gtime - t, 'turns; TIMESTOP left', c[player.TIMESTOP])
    g.close()

if __name__ == '__main__':
    import sys
    fs = [e_shop, e_post, e_curse, e_books, e_home, e_prompt_monster, e_pump, e_warp, e_speed]
    names = sys.argv[1:]
    for f in fs:
        if not names or f.__name__ in names:
            try:
                f()
            except Exception as ex:
                import traceback; traceback.print_exc()

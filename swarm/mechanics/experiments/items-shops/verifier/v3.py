import sys, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from v1 import *
from pyularn import dungeon_obj, header

def e_warp():
    print('== time warp: timers and gtime, at gtime 0 and at gtime 5000 (several seeds)')
    for seed in (3, 7, 11, 19, 23, 31):
        for gt in (0, 5000):
            g = start(seed); clear_monsters(); clear_pack()
            c = player.c
            player.iven[0] = itm.OSCROLL; player.ivenarg[0] = scroll.STIMEWARP
            c[player.HOLDMONST] = 60; c[player.STEALTH] = 300; c[player.AGGRAVATE] = 50; c[player.HERO] = 40; c[player.TIMESTOP] = 0
            player.gtime = gt
            g.send('ra')
            msg = [l for l in last(g, 5) if 'time by' in l]
            print('  seed', seed, 'gtime', gt, '->', player.gtime, 'hold', c[player.HOLDMONST], 'stealth', c[player.STEALTH], 'agg', c[player.AGGRAVATE], 'hero', c[player.HERO], msg)
            g.close()

def e_tele():
    print('== teleport scroll: destination level distribution (pure roll, no level made)')
    g = start(7)
    for lev, f in ((16, lambda L: header.rnd(4) + L - 2), (18, None), (19, None), (20, None), (1, lambda L: header.rnd(5) + L - 3), (3, None), (15, None)):
        cnt = collections.Counter()
        for _ in range(20000):
            if lev <= 15:
                t = header.rnd(5) + lev - 3; t = min(t, 15); t = max(t, 0)
            else:
                t = header.rnd(4) + lev - 2; t = min(t, 20); t = 0 if t < 16 else t
            cnt[t] += 1
        print('  from', lev, {k: round(v / 200) for k, v in sorted(cnt.items())}, '%')
    g.close()

def e_tele_real():
    print('== teleport scroll read for real on V1 (level 16), 30 reads')
    cnt = collections.Counter()
    for seed in range(1, 31):
        g = start(seed); clear_pack()
        dungeon.newcavelevel(16)
        player.positionplayer()
        player.c[player.HP] = player.c[player.HPMAX] = 9999
        player.c[player.STEALTH] = 999; player.c[player.HOLDMONST] = 999
        player.iven[0] = itm.OSCROLL; player.ivenarg[0] = scroll.STELEPORT
        g.send('.')
        g.send('i') if 'ignore' in g.screen.split('\n')[-1] else None
        g.send('ra')
        cnt[dungeon.level] += 1
        g.close()
    print('  landed on', dict(sorted(cnt.items())))

def e_speed_rambo():
    print('== speed on a Rambo, and coke +per timing')
    g = start(7, 'h'); clear_monsters()
    c = player.c
    x, y = player.playerx, player.playery
    dungeon.item[x][y] = itm.OSPEED
    before = stats()
    g.send('.'); g.send('s')
    print('  rambo', before, '->', stats(), 'haste', c[player.HASTESELF], 'halfdam', c[player.HALFDAM], 'HP', c[player.HP])
    g.close()
    g = start(7); clear_monsters()
    c = player.c
    x, y = player.playerx, player.playery
    dungeon.item[x][y] = itm.OCOKE
    before = stats()
    g.send('.'); g.send('s')
    during = stats(); coked = c[player.COKED]
    player.spelknow[spell.SPELL_PER] = 1; c[player.SPELLS] = c[player.SPELLMAX] = 50
    g.send('c'); g.send('per')
    print('  coke', before, '->', during, 'COKED', coked, 'after per: COKED', c[player.COKED], stats(), '|', last(g, 2))
    g.close()

def stats():
    return [player.c[i] for i in range(player.ABILITY_FIRST, player.ABILITY_LAST + 1)]

def e_artifact():
    print('== create artifact read on V3 (level 18): what lies around, 40 reads')
    cnt = collections.Counter(); books = []
    for seed in range(1, 41):
        g = start(seed); clear_pack()
        dungeon.newcavelevel(18); player.positionplayer()
        player.c[player.STEALTH] = 999; player.c[player.HOLDMONST] = 999
        before = {(x, y): (dungeon.item[x][y], dungeon.iarg[x][y]) for x in range(dungeon.MAXX) for y in range(dungeon.MAXY)}
        player.iven[0] = itm.OSCROLL; player.ivenarg[0] = scroll.SCREATEITEM
        g.send('.')
        if 'ignore' in g.screen.split('\n')[-1] or 'take' in g.screen.split('\n')[-1]:
            g.send('i')
        g.send('ra')
        for (x, y), v in before.items():
            now = (dungeon.item[x][y], dungeon.iarg[x][y])
            if now != v and now[0] != itm.ONOTHING:
                cnt[itm.objectname[now[0]]] += 1
                if now[0] == itm.OBOOK: books.append(now[1])
        g.close()
    print('  made', dict(cnt), 'book args', books)

if __name__ == '__main__':
    for f in (e_warp, e_tele, e_tele_real, e_speed_rambo, e_artifact):
        try: f()
        except Exception:
            import traceback; traceback.print_exc()

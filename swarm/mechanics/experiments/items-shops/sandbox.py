# RESEARCH SANDBOX ONLY (edits engine state to set scenes; never legal play).
# Run from the repo root: USER=agent PYTHONPATH=. python3 swarm/mechanics/experiments/items-shops/sandbox.py
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
from tests.harness import HeadlessGame
from pyularn import player, dungeon, itm, potion, scroll, store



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


def stand_on(obj):
    for x in range(dungeon.MAXX):
        for y in range(dungeon.MAXY):
            if dungeon.item[x][y] == obj:
                player.playerx, player.playery = x, y
                return
    raise SystemExit('no such object on level')


def stats():
    return [player.c[i] for i in range(player.ABILITY_FIRST, player.ABILITY_LAST + 1)]


def t_start_kits():
    print('== starting kits: is the random scroll/potion identified?')
    for cls, name in zip('abcdeh', 'Ogre Wizard Klingon Elf Rogue Rambo'.split()):
        g = start(7, cls)
        inv = [(itm.objectname[player.iven[i]], player.ivenarg[i]) for i in range(26) if player.iven[i] != itm.ONOTHING]
        known = [potion.potionname[i].strip() for i in range(24) if player.potionknown[i]] + \
                [scroll.scrollname[i].strip() for i in range(24) if player.scrollknown[i]]
        print(' ', name, inv, 'known:', known, 'gold', player.c[player.GOLD])
        g.close()


def t_store_pages():
    print('== DND store pages as drawn (seed 7 Rogue, gold forced to 999999)')
    g = start(7)
    player.c[player.GOLD] = 999999
    stand_on(itm.ODNDSTORE)
    g.send('.')
    g.send('g')
    for page in range(4):
        print('-- page', page + 1)
        print('\n'.join(l for l in g.screen.split('\n')[4:18] if l.strip()))
        g.send(' ')
    g.send('\033')
    g.close()


def t_heroism():
    print('== heroism leaves +1 on every ability')
    g = start(7)
    before = stats()
    clear_pack()
    player.iven[0] = itm.OPOTION; player.ivenarg[0] = potion.PHEROISM
    g.send('qa')
    during = stats()
    n = 0
    while player.c[player.HERO] and n < 400:
        g.send('.'); n += 1
    print('  before', before, 'during', during, 'after', stats(), 'turns', n)
    g.close()


def t_hammer_pump():
    print('== Bessman hammer saves INT on pick-up and restores it on drop (ring of cleverness +1 loop)')
    g = start(7)
    clear_pack()
    print('  INT start', player.c[player.INTELLIGENCE])
    for cycle in range(3):
        player.take(itm.OCLEVERRING, 1)      # stands for picking the ring up
        player.take(itm.OHAMMER, 0)
        ring = [i for i in range(26) if player.iven[i] == itm.OCLEVERRING][0]
        ham = [i for i in range(26) if player.iven[i] == itm.OHAMMER][0]
        player.drop_object(ring); dungeon.item[player.playerx][player.playery] = itm.ONOTHING
        player.drop_object(ham); dungeon.item[player.playerx][player.playery] = itm.ONOTHING
        print('  after cycle', cycle + 1, 'INT', player.c[player.INTELLIGENCE], 'DEX', player.c[player.DEXTERITY])
    g.close()


def t_lamp(seeds=range(1, 41)):
    print('== brass lamp: rubs until the genie comes or the lamp goes (level 1 Rogue)')
    genie = gone = hurt = 0
    rubs = []
    for s in seeds:
        g = start(s)
        player.c[player.HPMAX] = player.c[player.HP] = 500
        px, py = player.playerx, player.playery
        dungeon.item[px][py] = itm.OBRASSLAMP
        n = 0
        while dungeon.item[px][py] == itm.OBRASSLAMP and n < 200:
            hp = player.c[player.HP]
            g.send('.')
            if 'rub it' not in g.screen:
                continue
            g.send('r'); n += 1
            if player.c[player.HP] < hp:
                hurt += 1; player.c[player.HP] = 500
            if 'What spell' in g.screen:
                g.send('per\r')
                genie += 1 if player.spelknow[38] else 0
                break
        else:
            gone += 1
        rubs.append(n)
        g.close()
    print('  games', len(rubs), 'genie gave permanence', genie, 'lamp vanished', gone,
          'half-HP hits', hurt, 'mean rubs', sum(rubs) / len(rubs))


def t_values():
    print('== trading post quirks')
    store._init_itm()
    for name, obj, arg in (('potion see invisible', itm.OPOTION, potion.PSEEINVIS),
                           ('potion poison', itm.OPOTION, potion.PPOISON),
                           ('potion cure dianthroritis', itm.OPOTION, potion.PCUREDIANTH),
                           ('scroll life protection', itm.OSCROLL, scroll.SLIFEPROT),
                           ('scroll annihilation', itm.OSCROLL, scroll.SANNIHILATE),
                           ('brass lamp', itm.OBRASSLAMP, 0), ('wand of wonder', itm.OWWAND, 0),
                           ('Eye of Larn', itm.OLARNEYE, 0), ('speed', itm.OSPEED, 0)):
        print('  %-28s %d' % (name, store.item_value(obj, arg)))


if __name__ == '__main__':
    for f in (t_start_kits, t_store_pages, t_heroism, t_hammer_pump, t_values, t_lamp):
        f()


def t_speed_rambo():
    print('== speed drug from the pack on a Rambo: d<slot>, one waiting turn, s')
    g = start(7, 'h')
    player.iven[1] = itm.OSPEED; player.ivenarg[1] = 0
    before = stats()
    g.send('db'); g.send('.')
    asked = 'snort it' in g.screen
    g.send('s')
    t0 = player.gtime
    for _ in range(20):
        g.send('.')
    print('  prompt after one wait:', asked, 'stats', before, '->', stats(), 'haste', player.c[player.HASTESELF],
          'halfdam', player.c[player.HALFDAM], 'gtime per 20 actions', player.gtime - t0)
    g.close()


def t_hold_stack():
    print('== hold monsters x2, spell extension, then time warp back n mobuls')
    g = start(7)
    clear_pack()
    for i, a in enumerate((scroll.SHOLDMONST, scroll.SHOLDMONST, scroll.SSPELLEXT, scroll.STIMEWARP)):
        player.iven[i] = itm.OSCROLL; player.ivenarg[i] = a
    out = []
    for k in 'abcd':
        g.send('r' + k)
        out.append(player.c[player.HOLDMONST])
    print('  HOLDMONST after each read:', out, 'gtime', player.gtime, '|', g.screen.split('\n')[-2].strip())
    g.close()


if __name__ == '__main__':
    t_speed_rambo(); t_hold_stack()

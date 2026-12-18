# RESEARCH SANDBOX ONLY: edits engine state to set scenes (never legal play, never a labs/ game).
# Run: cd /home/user/py-ularn; USER=agent PYTHONPATH=. python3 swarm/floor/experiments/clock/clock.py TEST [seed]
# Tests: basic haste stp start all
import os, sys
sys.path.insert(0, '/home/user/py-ularn/swarm/mechanics/experiments/win-path'); sys.path.insert(0, '/home/user/py-ularn')
from tests.harness import HeadlessGame
from pyularn import player, dungeon, monster, itm, potion, scroll, spell, ularn_game

# player.c is rebound by each new game: always write player.c


def start(seed, cls='h'):
    g = HeadlessGame(seed=seed); g.send(cls)
    for k in ('\r', ' ', '\r', '\033'):
        if '@' in g.screen and 'LV:' in g.screen:
            break
        g.send(k)
    return g


def cost(g, keys):
    t = player.gtime; g.send(keys); return player.gtime - t


def wall_dir():
    for k, d in zip('hjklyubn', (4, 1, 3, 2, 6, 5, 8, 7)):
        x, y = player.playerx + ularn_game.diroffx[d], player.playery + ularn_game.diroffy[d]
        if not (0 <= x < 67 and 0 <= y < 17) or dungeon.item[x][y] == itm.OWALL:
            return k


def free_dir():
    for k, d in zip('hjklyubn', (4, 1, 3, 2, 6, 5, 8, 7)):
        x, y = player.playerx + ularn_game.diroffx[d], player.playery + ularn_game.diroffy[d]
        if 0 < x < 66 and 0 < y < 16 and dungeon.item[x][y] == itm.ONOTHING and dungeon.mitem[x][y].mon == 0:
            return k


def mage():
    """Sandbox edit: a CL13 caster who knows stp and has, with spells and HP to spare."""
    player.c[player.LEVEL] = 13; player.c[player.EXPERIENCE] = player.skill[12]
    player.c[player.INTELLIGENCE] = 30; player.c[player.SPELLS] = player.c[player.SPELLMAX] = 60
    player.c[player.HP] = player.c[player.HPMAX] = 5000
    player.spelknow[spell.SPELL_STP] = player.spelknow[spell.SPELL_HAS] = 1


def cast(g, code):
    t = player.gtime; g.send('c'); g.send(code); return player.gtime - t


def t_basic(seed):
    print('== basic: what costs a turn (no haste, no time stop)')
    g = start(seed)
    print(' start gtime', player.gtime, 'start square item', dungeon.item[player.playerx][player.playery], '(itm.ONOTHING = 1)')
    print(' step', cost(g, free_dir()), '| wall bump', cost(g, wall_dir()) if wall_dir() else 'n/a',
          '| i+space', cost(g, 'i '), '| wait .', cost(g, '.'))
    dungeon.newcavelevel(16); player.positionplayer()
    print(' V1: step', cost(g, free_dir()), '| wall bump', cost(g, wall_dir()) if wall_dir() else 'n/a')
    g.close()


def t_haste(seed):
    print('== haste: drug from the floor, the spell, and both')
    g = start(seed)
    x, y = player.playerx, player.playery
    k = free_dir(); g.send(k)   # step off, put speed on the square we left, step back
    dungeon.item[x][y] = itm.OSPEED; dungeon.iarg[x][y] = 0
    back = {'h': 'l', 'l': 'h', 'j': 'k', 'k': 'j', 'y': 'n', 'n': 'y', 'u': 'b', 'b': 'u'}[k]
    t0 = player.gtime; g.send(back); t1 = player.gtime
    g.send('s'); print(' snort at floor prompt: gtime +', player.gtime - t1, 'HASTESELF', player.c[player.HASTESELF])
    seq = [cost(g, '.') for _ in range(10)]
    print(' 10 hasted waits cost', seq, 'sum', sum(seq), 'HasteStep', player.HasteStep)
    mage(); h0 = player.c[player.HASTESELF]
    print(' cast has under drug haste: cost', cast(g, 'has'), 'HASTESELF', h0, '->', player.c[player.HASTESELF])
    seq = [cost(g, '.') for _ in range(10)]
    print(' 10 waits with drug+spell haste cost', seq, 'sum', sum(seq))
    g.close()
    g = start(seed); mage(); g.send('.')
    print(' unhasted HasteStep', player.HasteStep, '| cast has from rest: cost', cast(g, 'has'), 'HASTESELF', player.c[player.HASTESELF])
    seq = [cost(g, '.') for _ in range(6)]
    print(' next 6 waits', seq)
    g.close()


def t_stp(seed):
    print('== time stop: what costs and what works')
    g = start(seed); mage()
    dungeon.newcavelevel(16); player.positionplayer()
    print(' cast stp: cost', cast(g, 'stp'), 'TIMESTOP', player.c[player.TIMESTOP], '(rnd(20)+2*13 = 27..46, minus the cast action)')
    print(' step', cost(g, free_dir()), '| wait', cost(g, '.'), '| cast again (fizzles)', cast(g, 'stp'), 'TS', player.c[player.TIMESTOP])
    player.iven[5] = itm.OPOTION; player.ivenarg[5] = potion.PHEALING
    hp = player.c[player.HP]; player.c[player.HP] = 100
    print(' quaff under stp: cost', cost(g, 'qf'), 'potion still there', player.iven[5] == itm.OPOTION, 'HP', player.c[player.HP])
    player.c[player.HP] = hp
    lv = dungeon.level; print(' Z under stp: cost', cost(g, 'Z'), 'level', lv, '->', dungeon.level, 'TS', player.c[player.TIMESTOP])
    zs = 0; t = player.gtime
    while player.c[player.TIMESTOP] > 1:
        g.send('Z'); zs += 1
    print(' %d more Zs: gtime +%d, level now %d, TS %d' % (zs, player.gtime - t, dungeon.level, player.c[player.TIMESTOP]))
    t = player.gtime; g.send('.')
    print(' last TS action: cost', player.gtime - t, 'TS', player.c[player.TIMESTOP])
    print(' next action (no TS): cost', cost(g, '.'))
    print(' chain: cast stp right at TS=0: cost', cast(g, 'stp'), 'TS', player.c[player.TIMESTOP])
    # under haste: TS wins, HasteStep frozen
    player.c[player.HASTESELF] = 50; hs = player.HasteStep
    seq = [cost(g, '.') for _ in range(5)]
    print(' TS + haste: 5 waits', seq, 'HasteStep', hs, '->', player.HasteStep, 'HASTESELF', player.c[player.HASTESELF], '(not consumed)')
    g.close()


def t_start(n):
    print('== starts: start square empty? town distance to shaft (Chebyshev), %d seeds per class' % n)
    for cls in 'abcdefgh':
        best = 99; emp = 0
        for s in range(1, n + 1):
            g = start(s, cls)
            emp += dungeon.item[player.playerx][player.playery] == itm.ONOTHING
            sx = [(x, y) for x in range(67) for y in range(17) if dungeon.item[x][y] == itm.OVOLDOWN][0]
            d = max(abs(sx[0] - player.playerx), abs(sx[1] - player.playery))
            best = min(best, d)
            assert player.c[player.HASTESELF] == 0 and player.c[player.TIMESTOP] == 0 and player.c[player.LEVEL] == 1
            assert not player.spelknow[spell.SPELL_STP] and not player.spelknow[spell.SPELL_HAS]
            g.close()
        print(' class', cls, 'empty start', emp, '/', n, 'min shaft distance', best)


def t_opening(seed):
    print('== the 2-turn opening, by parts (Rambo, real INT 3; sandbox puts a dragon next to him and a V1 book under him)')
    g = start(seed)
    sx = [(x, y) for x in range(67) for y in range(17) if dungeon.item[x][y] == itm.OVOLDOWN][0]
    player.playerx, player.playery = sx[0] - 1, sx[1]          # edit: start beside the shaft
    t = player.gtime; g.send('l'); print(' step onto the shaft: cost', player.gtime - t, '| prompt:', 'climb down' in g.screen)
    t = player.gtime; g.send('c'); print(' answer c: cost', player.gtime - t, 'level', dungeon.level)
    for x in range(67):
        for y in range(17):
            dungeon.mitem[x][y].mon = 0
    px, py = player.playerx, player.playery; dx = 1 if dungeon.item[px + 1][py] != itm.OWALL else -1
    dungeon.item[px + dx][py] = itm.ONOTHING
    dungeon.mitem[px + dx][py].mon = monster.PLATINUMDRAGON; dungeon.hitp[px + dx][py] = 9999
    dungeon.stealth[px + dx][py] = 0; player.c[player.HP] = player.c[player.HPMAX] = 5000   # edit: asleep dragon, HP to spare
    def drop_under_me(x, y, lev):   # edit: the dragon's drop is a V1 book and lands on our square
        dungeon.item[player.playerx][player.playery] = itm.OBOOK; dungeon.iarg[player.playerx][player.playery] = lev
    dungeon.something = drop_under_me
    swings = 0; t = player.gtime
    while dungeon.mitem[px + dx][py].mon and swings < 400:
        g.send('l' if dx == 1 else 'h'); swings += 1
    print(' swings until the lance landed: %d, cost %d, CL %d, SP %d' % (swings, player.gtime - t, player.c[player.LEVEL], player.c[player.SPELLS]))
    lines = [l.strip() for l in g.screen.split('\n') if l.strip()]
    print(' floor prompt after the kill:', lines[-1][:60])
    t = player.gtime; g.send('r'); print(' read the book from the floor: cost', player.gtime - t,
                                         '| learnt', [spell.spelcode[i] for i in range(39) if player.spelknow[i] and i > 5])
    player.spelknow[spell.SPELL_STP] = 1                          # edit: as if the read had rolled stp (1 in 29)
    tries = 0; t = player.gtime
    while player.c[player.TIMESTOP] == 0 and player.c[player.SPELLS] > 0:
        g.send('c'); g.send('stp'); tries += 1
    print(' casts of stp until one worked: %d, total cost %d (each failure costs 1), TS %d, SP left %d'
          % (tries, player.gtime - t, player.c[player.TIMESTOP], player.c[player.SPELLS]))
    g.close()


if __name__ == '__main__':
    which = sys.argv[1]; seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1001
    if which in ('basic', 'all'): t_basic(seed)
    if which in ('haste', 'all'): t_haste(seed)
    if which in ('stp', 'all'): t_stp(seed)
    if which in ('opening', 'all'): t_opening(seed)
    if which == 'start': t_start(seed if len(sys.argv) > 2 else 40)

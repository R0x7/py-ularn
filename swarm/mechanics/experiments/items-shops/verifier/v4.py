import sys, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from v1 import *
def stats():
    return [player.c[i] for i in range(player.ABILITY_FIRST, player.ABILITY_LAST + 1)]

print('== spell level gate: lowest CL at which each lamp-worthy spell casts')
for code in ('hld', 'stp', 'wtw', 'alt', 'per', 'has', 'glo', 'sca', 'tel', 'gen', 'sph'):
    idx = spell.spelcode.index(code)
    print('  ', code, idx, 'needs CL', next(L for L in range(1, 30) if L * 3 + 2 >= idx))

print('== coke then per at CL12 (INT forced 30 so it cannot fizzle on INT)')
for seed in (7, 8, 9, 10):
    g = start(seed); clear_monsters()
    c = player.c
    c[player.LEVEL] = 12
    x, y = player.playerx, player.playery
    dungeon.item[x][y] = itm.OCOKE
    before = stats()
    g.send('.'); g.send('s')
    during = stats()
    c[player.HERO] = 0
    player.spelknow[spell.SPELL_PER] = 1; c[player.SPELLS] = c[player.SPELLMAX] = 50
    sp = c[player.SPELLS]
    g.send('c'); g.send('per')
    print('  seed', seed, before, '->', during, 'after per: COKED', c[player.COKED], stats(), 'per known', player.spelknow[spell.SPELL_PER], 'SP used', sp - c[player.SPELLS], '|', last(g, 1))
    g.close()

print('== per at CL11 fails: is the spell point spent, is per kept?')
g = start(7); clear_monsters(); c = player.c
c[player.LEVEL] = 11; c[player.INTELLIGENCE] = 30
player.spelknow[spell.SPELL_PER] = 1; c[player.SPELLS] = c[player.SPELLMAX] = 5
c[player.STEALTH] = 100
for _ in range(3):
    g.send('c'); g.send('per')
    print('  SP', c[player.SPELLS], 'per known', player.spelknow[spell.SPELL_PER], 'stealth', c[player.STEALTH], last(g, 1))
g.close()

print('== lamp: rub at CL1, ask for per, keys only')
n_genie = 0
for seed in range(1, 13):
    g = start(seed); clear_monsters(); c = player.c
    c[player.HPMAX] = c[player.HP] = 500
    x, y = player.playerx, player.playery
    dungeon.item[x][y] = itm.OBRASSLAMP
    rubs = 0
    while dungeon.item[x][y] == itm.OBRASSLAMP and rubs < 100:
        g.send('.')
        if 'rub it' not in g.screen: continue
        g.send('r'); rubs += 1
        if 'What spell' in g.screen:
            g.send('per\r'); n_genie += 1
            break
    print('  seed', seed, 'rubs', rubs, 'per known', player.spelknow[spell.SPELL_PER], 'lamp left', dungeon.item[x][y] == itm.OBRASSLAMP, 'LAMP flag', c[player.LAMP])
    g.close()

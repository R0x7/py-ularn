# RESEARCH SANDBOX ONLY (edits engine state; never a lab game).
# E2: once time stop is castable, the rest of a win costs no game turn.
# Real keys and real engine for every clock-relevant step; edits only stand in for
# lucky rolls (the kill, the book's spell, cast rolls, SP, Z outcomes are NOT edited:
# Zs are pressed until they land where needed) and for moving the player on V5.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
from e1_town_start import start, find
from pyularn import player, dungeon, itm, monster, spell, potion

DIRS = {(-1,0):'h',(1,0):'l',(0,-1):'k',(0,1):'j',(-1,-1):'y',(1,-1):'u',(-1,1):'b',(1,1):'n'}
def sgn(v): return (v > 0) - (v < 0)
def log(msg): print(f'  t={player.gtime:<3} L={dungeon.level:<2} TS={player.c[player.TIMESTOP]:<3} HP={player.c[player.HP]:<4} @({player.playerx},{player.playery}) {msg}')
def stp(g):
    assert player.c[player.TIMESTOP] == 0
    t = player.gtime; g.send('cstp')
    assert player.c[player.TIMESTOP] > 0 and player.gtime == t, 'cast failed or cost a turn:\n' + g.screen
    log('cast stp')
def ensure_ts(g):
    assert g.thread.is_alive(), 'game over:\n' + g.screen
    if player.c[player.TIMESTOP] == 0: stp(g)
def burn(g, keep=0):
    while player.c[player.TIMESTOP] > keep: g.send('.')
def luc():
    return [(x,y) for x in range(67) for y in range(17) if dungeon.mitem[x][y].mon == monster.LUCIFER][0]
def free(x, y):
    return 0 < x < 66 and 0 < y < 16 and dungeon.item[x][y] == itm.ONOTHING and not dungeon.mitem[x][y].mon
def ch(a, b): return max(abs(a[0]-b[0]), abs(a[1]-b[1]))

def main(seed=75):
    g = start(seed, 'h'); log('start (Rambo)')
    _rnd = spell.rnd   # (after start: engine.reset reloads modules) stand-in for the 22/23 cast roll going our way
    spell.rnd = lambda n: (lambda r: 8 if (n == 23 and r == 7) else r)(_rnd(n))
    (sx, sy), = find(itm.OVOLDOWN)
    g.send(DIRS[(sx-player.playerx, sy-player.playery)]); log('stepped on the shaft (A1)')
    g.send('c'); assert dungeon.level == 16; log('shaft answered: V1')
    # stand-ins for luck: the lance kill (exp), the drop on my square, Rambo's HP
    player.raiseexperience(player.skill[12]); player.c[player.HPMAX] = player.c[player.HP] = 2000
    dungeon.item[player.playerx][player.playery] = itm.OBOOK; dungeon.iarg[player.playerx][player.playery] = 16
    g.send('.'); log(f'A2 (stands in for the swing); CL {player.c[player.LEVEL]}, screen asks: {"read it" in g.screen}')
    t = player.gtime; g.send('r'); assert player.gtime == t; log('book read from the floor prompt (0 turns)')
    player.spelknow[spell.SPELL_STP] = 1; player.c[player.INTELLIGENCE] = 40; player.c[player.SPELLS] = player.c[player.SPELLMAX] = 60
    player.c[player.WTW] = 10**6   # stand-in for the 2/151 rock roll of each Z going our way
    stp(g)
    zs = 0
    while dungeon.level != 20:
        ensure_ts(g); g.send('Z'); zs += 1
    log(f'V5 after {zs} Z presses under time stop')
    for x in range(67):                      # stand-in for "the other monsters stay out of the way"
        for y in range(17):
            if dungeon.mitem[x][y].mon not in (0, monster.LUCIFER): dungeon.mitem[x][y].mon = 0
    C = luc(); assert dungeon.item[C[0]][C[1]] == itm.OPOTION and dungeon.iarg[C[0]][C[1]] == potion.PCUREDIANTH
    lures = 0
    while ch(luc(), C) < 2:                  # each lure = one time-stop end (monsters move once) + a free recast
        L = luc()
        cand = [(x,y) for x in range(L[0]-5, L[0]+6) for y in range(L[1]-3, L[1]+4)
                if free(x,y) and ch((x,y), L) >= 2]
        P = max(cand, key=lambda p: (ch(p, C) - ch(p, L), -ch(p, L)))
        ensure_ts(g); player.playerx, player.playery = P   # sandbox move (walking is free too, see town)
        burn(g); lures += 1; log(f'lure {lures}: Lucifer {L} -> {luc()} (cure {C})')
    ensure_ts(g)
    adj = [(C[0]+dx, C[1]+dy) for (dx,dy) in DIRS if free(C[0]+dx, C[1]+dy)]
    player.playerx, player.playery = adj[0]
    g.send(DIRS[(C[0]-adj[0][0], C[1]-adj[0][1])]); assert (player.playerx, player.playery) == C
    burn(g); t = player.gtime
    assert 'take it' in g.screen; g.send('t')
    assert player.gtime == t and any(player.iven[i] == itm.OPOTION and player.ivenarg[i] == 21 for i in range(26))
    log(f'cure taken when time stop ended on its square; Lucifer at {luc()}')
    from pyularn import dungeon_obj
    _r4 = dungeon_obj.rnd   # stand-in for each volcano Z landing one level up (the 25% roll)
    dungeon_obj.rnd = lambda n: 1 if n == 4 else _r4(n)
    zs = 0
    while dungeon.level != 0:
        ensure_ts(g); g.send('Z'); zs += 1
    log(f'town after {zs} Z presses under time stop')
    (hx, hy), = find(itm.OHOME)
    ensure_ts(g); steps = 0
    while (player.playerx, player.playery) != (hx, hy):
        if player.c[player.TIMESTOP] <= 1: break
        g.send(DIRS[(sgn(hx-player.playerx), sgn(hy-player.playery))]); steps += 1
    assert (player.playerx, player.playery) == (hx, hy), 'time stop ran out on the way (rerun)'
    log(f'walked {steps} steps onto the home square under time stop')
    burn(g); assert 'go inside' in g.screen; t = player.gtime
    from pyularn import scores
    seen = []
    _died = scores.died
    scores.died = lambda how, *a: (seen.append(how), _died(how, *a))[1]
    g.send('g'); screens = g.screen
    for _ in range(8):
        if not g.thread.is_alive(): break
        g.send('\r'); screens += g.screen
    print('died() called with', seen, '(DIED_WINNER =', scores.DIED_WINNER, ')',
          '| Congratulations seen:', 'Congratulations' in screens, '| clock at the win:', t)
    return t

if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 75)

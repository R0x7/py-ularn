#!/usr/bin/env python3
"""Combat calculator for pyularn (rules read from the source tables; no game is run).

  python3 swarm/tools/combat.py tohit "demon prince" --cl 1 --dex 14 --wc 30 [--hard 0]
  python3 swarm/tools/combat.py ac [--hard 0]        # what each monster can do to you, AC to be immune
  python3 swarm/tools/combat.py spell sle            # index, level gate, which monsters resist
  python3 swarm/tools/combat.py level 500000         # character level for an experience total
  python3 swarm/tools/combat.py book 16              # spells a book made on that level can teach
  python3 swarm/tools/combat.py cre 16               # what the cre spell makes on that level
  python3 swarm/tools/combat.py test

Formulas: dossier swarm/mechanics/combat-growth.md (file:line references there).
"""
import argparse
import os
import sys
from collections import Counter
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
os.environ.setdefault('USER', 'agent')
from pyularn import monster as M, player, spell  # noqa: E402  (tables only)

MON = M.monster


def cdiv(a, b):
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


def scaled(m, hard):
    """Monster stats at a difficulty (ularn_game.py:194-209)."""
    hp = min(32767, cdiv((6 + hard) * m.hitpoints + 1, 6)) if hard else m.hitpoints
    dam = min(127, cdiv((6 + hard) * m.damage + 1, 5)) if hard else m.damage
    ac = max(-127, m.armorclass - hard)
    exp = max(1, cdiv(7 * m.experience, 7 + hard) + 1) if hard else m.experience
    return hp, dam, ac, exp


def find(name):
    hits = [i for i, m in enumerate(MON) if name.lower() in m.name.lower()]
    exact = [i for i in hits if MON[i].name.lower() == name.lower()]
    if not hits:
        sys.exit('no monster matches %r' % name)
    return (exact or hits)[0]


def tohit(mon, cl, dex, wc, hard=0):
    """Chance that one melee swing lands (monster.py:1235-1240)."""
    ac = scaled(MON[mon], hard)[2]
    tmp = ac + cl + dex + cdiv(wc, 4) - 12 - hard
    p = Fraction(min(max(tmp - 1, 0), 20), 20)
    return 1 - (1 - p) * Fraction(67, 71), tmp


def level_for(exp):
    lev = 1
    while lev < 100 and exp >= player.skill[lev]:
        lev += 1
    return lev


def gate(idx):
    """Lowest character level that can cast spell idx (spell.py:852-855)."""
    return max(1, -(-(idx - 2) // 3))


def book(lev):
    """Spell distribution of a book whose arg is lev (scroll.py:310-328)."""
    if lev <= 3:
        idx = range(0, max(spell.splev[lev], 1) + 1)
    else:
        idx = range(10, max(spell.splev[min(lev, 20)] - 9, 1) + 10)
    return list(idx)


def makemonst_ids(lev):
    """Ids makemonst(lev) can return, before the 10% dungeon lemming (monster.py:1498-1519)."""
    lev = min(max(lev, 1), 12)
    lo = 1 if lev < 5 else M.monstlevel[lev - 4] + 1
    return [i for i in range(lo, M.monstlevel[lev - 1] + 1) if i != M.WATERLORD]


def attack_table(hard):
    special = {2: 23, 3: 45, 5: 33, 7: 40, 10: 25, 13: 45, 15: 15, 16: 25}   # max before AC
    rows = []
    for i, m in enumerate(MON[1:], 1):
        hp, dam, ac, exp = scaled(m, hard)
        mx = dam + max(dam, 1) + m.level        # dam + rnd(dam) + level (monster.py:1435-1436)
        sp = special.get(m.attack, 0)
        if m.attack == 12:
            sp = 45
        rows.append((m.name, hp, ac, exp, dam + 1 + m.level, mx, sp, max(mx, sp), m.attack))
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['tohit', 'ac', 'spell', 'level', 'book', 'cre', 'test'])
    ap.add_argument('arg', nargs='?')
    ap.add_argument('--cl', type=int, default=1)
    ap.add_argument('--dex', type=int, default=14)
    ap.add_argument('--wc', type=int, default=3)
    ap.add_argument('--hard', type=int, default=0)
    a = ap.parse_args()

    if a.cmd == 'tohit':
        if not a.arg:
            ap.error('tohit needs a monster name')
        mon = find(a.arg)
        p, tmp = tohit(mon, a.cl, a.dex, a.wc, a.hard)
        hp, dam, ac, exp = scaled(MON[mon], a.hard)
        print('%s: AC %d, HP %d, exp %d' % (MON[mon].name, ac, hp, exp))
        print('tmp = %d; chance per swing %.1f%%; mean swings per hit %.1f' % (tmp, 100 * p, 1 / p))
        need = 21 - (tmp - a.cl - a.dex - cdiv(a.wc, 4))
        print('every swing lands once CL + DEX + WC/4 >= %d' % need)
    elif a.cmd == 'ac':
        print('%-20s %6s %5s %8s %9s %7s %s' % ('monster', 'HP', 'AC', 'exp', 'hit', 'special', 'AC for no damage'))
        for name, hp, ac, exp, lo, hi, sp, need, att in attack_table(a.hard):
            print('%-20s %6d %5d %8d %4d-%-4d %7s %d' % (name, hp, ac, exp, lo, hi, sp or '-', need))
        print('"hit" is before AC; the blow lands if hit + difficulty + 1 > AC (or 1 time in AC) and does hit - AC.')
        print('A monster with a special does the special and then its normal hit in the same move (AC off each).')
        print('Wielding Slayer cuts a demon\'s hit to 10-50%. Non-damage specials (drain, steal, rust) ignore AC.')
    elif a.cmd == 'spell':
        idx = spell.spelcode.index(a.arg)
        print('%s = %s, index %d, castable from CL %d' % (a.arg, spell.spelname[idx], idx, gate(idx)))
        res = [(MON[i].name, spell.spelmes[spell.spelweird[i][idx]]) for i in range(1, M.MONST_COUNT)
               if spell.spelweird[i][idx]]
        print('resisted by %d monsters:' % len(res))
        for name, msg in res:
            print('  %-20s %s' % (name, msg.replace('%s', name)))
    elif a.cmd == 'level':
        e = int(a.arg)
        lev = level_for(e)
        print('exp %d = CL %d; next level at %d' % (e, lev, player.skill[lev]))
    elif a.cmd == 'book':
        ids = book(int(a.arg))
        print('book of level %s: 1 in %d each of:' % (a.arg, len(ids)))
        print(' '.join('%s(CL%d)' % (spell.spelcode[i], gate(i)) for i in ids))
    elif a.cmd == 'cre':
        ids = [i + 8 for i in makemonst_ids(int(a.arg) + 1)]
        exp = [MON[i].experience for i in ids]
        print('cre on level %s makes one of (uniform; in DL1-15 9%% a jaculi instead):' % a.arg)
        print(', '.join('%s %d' % (MON[i].name, MON[i].experience) for i in ids))
        print('mean experience %.0f' % (sum(exp) / len(exp)))
    else:
        assert level_for(500000) == 17 and level_for(2560) == 10 and level_for(14000) == 12
        assert gate(28) == 9 and gate(36) == 12 and gate(11) == 3 and gate(20) == 6 and gate(5) == 1
        p, tmp = tohit(M.DEMONPRINCE, 1, 14, 30)
        assert p == Fraction(4, 71) and tmp == -80
        assert tohit(M.DEMONPRINCE, 100, 16, 30)[0] == 1
        assert book(16) == list(range(10, 39)) and book(1) == [0, 1, 2, 3, 4] and book(2) == list(range(8))
        assert [i + 8 for i in makemonst_ids(17)] == list(range(56, 65))
        assert Counter(len(r) for r in spell.spelweird) == {39: M.MONST_COUNT}
        assert scaled(MON[M.DEMONLORD_IV], 0)[0] == 300 and scaled(MON[M.DEMONLORD_IV], 1)[0] == 350
        print('ok')


if __name__ == '__main__':
    main()

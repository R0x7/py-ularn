# Pure computation from the engine's tables (no game is played, nothing is edited).
# Run: cd /home/user/py-ularn; USER=agent PYTHONPATH=. python3 swarm/floor/experiments/preamble/killdp.py
# Fewest attack actions for a non-Rambo class to reach CL6 / CL9 / CL10 by kills alone, if every hit lands for the
# most damage the class can do: melee rnd(fullhit(1))+1 (monster.py:1243-1246), at most 10 at CL1 (Dwarf, kits
# test); magic missile rnd(2(CL+1))+CL+3 (spell.py:868-870), at most 3CL+5. Monster HP is the table value
# (dungeon.py:841, 927). Any monster type, any number of them: a lower bound on any real fight.
from pyularn import monster, player

skill = player.skill
mons = [(m.hitpoints, m.experience, m.name) for m in monster.monster[1:] if m.experience > 0 and m.hitpoints > 0]
mons = [m for m in mons if m[2] not in ('God of Hellfire',) and 'demon' not in m[2]]   # demons: lance-proof, not CL1 kills


def cl_of(exp):
    lv = 1
    while lv < 100 and exp >= skill[lv]:
        lv += 1
    return lv


def best_dmg(exp):
    cl = cl_of(exp)
    return max(10, 3 * cl + 5)   # shortcut: Dwarf melee kept at 10 (STR/WC do not grow with CL)


for target in (6, 9, 10):
    need = skill[target - 1]
    INF = 10 ** 9; dp = {0: 0}
    frontier = [0]
    best = INF
    # BFS over exp totals, cost = actions; exp capped at need
    import heapq
    pq = [(0, 0)]; seen = {}
    while pq:
        a, e = heapq.heappop(pq)
        if e >= need:
            best = a; break
        if seen.get(e, INF) <= a:
            continue
        seen[e] = a
        d = best_dmg(e)
        for hp, ex, name in mons:
            k = -(-hp // d)
            heapq.heappush(pq, (a + k, min(need, e + ex)))
    print('CL%d (%d exp): at least %d attack actions for any non-Rambo class' % (target, need, best))

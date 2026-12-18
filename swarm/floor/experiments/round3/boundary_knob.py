# RESEARCH SANDBOX ONLY: edits engine state to set scenes (never legal play, never a labs/ game).
# Run: cd /home/user/py-ularn; USER=agent PYTHONPATH=. python3 swarm/floor/experiments/round3/boundary_knob.py [n]
# Run: ... boundary_knob.py N MON INT D   (N seeds, monster id MON placed D squares east, 0 = none)
# Q (FLOOR §6 Q1): unconfused, is a stop BOUNDARY steerable by where you stand?  Scene: Rambo CL13 on V1, TS=1,
# stp known, SP 9, an open 3x7 area.  The same RNG stream for each of 9 last ticks (stay or one step); count the
# draws taken by the boundary loop top (prompt + movemonst) and whether the recast works.
# Result (round 3): no monster or one >= 2 away after the tick: 0 draws whatever you do; a monster that ends next to
# you and attacks: 2 extra draws (bronze dragon).  So only blows (and floor prompts) give a boundary knob.
import sys
sys.path.insert(0, '/home/user/py-ularn'); sys.path.insert(0, '/home/user/py-ularn/swarm/floor/experiments/preamble')
from preamble import start
from pyularn import player, dungeon, monster, itm, spell, header

n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
MON = int(sys.argv[2]) if len(sys.argv) > 2 else 0
INT = int(sys.argv[3]) if len(sys.argv) > 3 else 3
D = int(sys.argv[4]) if len(sys.argv) > 4 else 4
steer = 0; tot = 0
for s in range(1, n + 1):
    res = {}
    for key in '.hjklyubn':
        g = start(s); c = player.c
        dungeon.newcavelevel(11)
        for x in range(67):
            for y in range(17):
                dungeon.mitem[x][y].mon = 0
        ok = [(x, y) for x in range(8, 58) for y in range(4, 13) if all(dungeon.item[x + a][y + b] == itm.ONOTHING
              for a in range(-1, 6) for b in (-1, 0, 1))]
        if not ok:
            g.close(); break
        player.playerx, player.playery = ok[0]
        mx, my = ok[0][0] + D, ok[0][1]
        dungeon.mitem[mx][my].mon = MON; dungeon.hitp[mx][my] = 90; dungeon.stealth[mx][my] |= dungeon.STEALTH_AWAKE
        c[player.INTELLIGENCE] = INT
        player.raiseexperience(30000); c[player.SPELLS] = c[player.SPELLMAX] = 9; c[player.HP] = c[player.HPMAX] = 500
        player.spelknow[spell.SPELL_STP] = 1
        header.RNG.seed(1000 + s)          # same stream for every key
        c[player.TIMESTOP] = 1
        t0 = player.gtime
        g.send(key)                       # last tick: TS 1 -> 0, then loop top + movemonst at TS 0
        st = header.RNG.getstate()
        g.send('c'); g.send('stp')
        w = c[player.TIMESTOP] > 0
        # count draws taken by the boundary: compare with a fresh stream
        r = header.random.Random(1000 + s); k = 0
        while r.getstate() != st and k < 5000:
            r.getrandbits(31); k += 1
        res[key] = (k, w, player.gtime - t0)
        g.close()
    ks = {v[0] for v in res.values()}; tot += 1; steer += len(ks) > 1
    print(s, 'distinct boundary draw counts', sorted(ks), 'recast works for', ''.join(k for k, v in res.items() if v[1]) or '-',
          'gtime cost', sorted({v[2] for v in res.values()}))
print('seeds where the stand square changes the boundary draws: %d/%d' % (steer, tot))

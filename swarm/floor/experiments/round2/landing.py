# RESEARCH SANDBOX ONLY: edits engine state to set scenes (never legal play, never a labs/ game).
# Run: cd /home/user/py-ularn; USER=agent PYTHONPATH=. python3 swarm/floor/experiments/round2/landing.py [n]
# Q: can CL1 Rambo (start kit) survive one monster phase with a V-level monster adjacent?  Scene: fresh Rambo,
# put on V1, every other monster removed, one monster of type T placed next to him (awake), then one wait.
import sys
sys.path.insert(0, '/home/user/py-ularn'); sys.path.insert(0, '/home/user/py-ularn/swarm/floor/experiments/preamble')
from preamble import start
from pyularn import player, dungeon, monster, itm

n = int(sys.argv[1]) if len(sys.argv) > 1 else 20
c0 = None
for T in list(range(48, 57)) + [monster.DEMONPRINCE]:
    dead = alive = 0; notes = set()
    for s in range(1, n + 1):
        g = start(s); c = player.c
        if c0 is None:
            c0 = (c[player.HP], c[player.HPMAX], c[player.AC], c[player.SPELLS], c[player.INTELLIGENCE])
            print('Rambo start: HP %d/%d AC %d SP %d INT %d' % c0)
        dungeon.newcavelevel(16)
        for x in range(67):
            for y in range(17):
                dungeon.mitem[x][y].mon = 0
        px, py = player.playerx, player.playery
        spot = [(px + dx, py + dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)
                and dungeon.item[px + dx][py + dy] == itm.ONOTHING]
        if not spot:
            g.close(); continue
        x, y = spot[0]
        dungeon.mitem[x][y].mon = T; dungeon.hitp[x][y] = monster.monster[T].hitpoints
        dungeon.stealth[x][y] |= dungeon.STEALTH_AWAKE
        try:
            g.send('.')
        except BaseException as e:   # game over unwinds the loop
            notes.add(type(e).__name__)
        hp = c[player.HP]
        if hp <= 0 or 'died' in g.screen.lower() or 'killed' in g.screen.lower():
            dead += 1
        else:
            alive += 1; notes.add('t%d' % player.gtime)
        g.close()
    print('%-16s dead %2d alive %2d %s' % (monster.monster[T].name, dead, alive, sorted(notes)))

# RESEARCH SANDBOX ONLY: edits engine state. Verifier checks for win-path.md. Run: USER=agent python3 FILE
import os, sys
sys.path.insert(0, '/home/user/py-ularn/swarm/mechanics/experiments/win-path'); sys.path.insert(0, '/home/user/py-ularn')
from sandbox import *
g = start(1001); c = player.c
dungeon.newcavelevel(20); clear_others(); P = find_luc()
c[player.WTW] = 100000; c[player.HP] = c[player.HPMAX] = 5000
off = lambda: (find_luc()[0]-P[0], find_luc()[1]-P[1])
# A: stealth on from the start, asleep
c[player.STEALTH] = 400; player.playerx, player.playery = P[0]+4, P[1]
for i in range(5): g.send('.')
print('asleep under stealth, 5 turns at dx=4:', off(), 'awake flag', dungeon.stealth[P[0]][P[1]] & 2)
# B: stealth off for one step, then on
c[player.STEALTH] = 0; g.send('.'); print('one turn without stealth:', off())
c[player.STEALTH] = 400
tr = []
for k in 'lll': g.send(k); tr.append(off())
print('stealth back on, walking away east 3:', tr)

"""Retreat to X,Y one key per call, never ending a step next to a non-lemming monster.

    python tools/retreat.py GAME X Y [MAXSTEPS]

Re-plans a ustep BFS every step around the squares next to visible non-lemmings; stops on any
HP drop, a prompt, a step that did not move, or no path. From d5 seed 7024 (got a CL1 Rogue at
6 HP from a gnome to the DL1 entrance with no further hits). Uses only get_state and send_keys.
"""
import sys, json
sys.path.insert(0, '/home/user/py-ularn/tools')
import ugame, ustep
g, gx, gy = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
maxn = int(sys.argv[4]) if len(sys.argv) > 4 else 80
s2 = ustep.state(g)
for i in range(maxn):
    s = ustep.state(g)
    p = (s['position']['x'], s['position']['y'])
    if p == (gx, gy): print('arrived'); break
    if s['input']['kind'] != 'command': print('prompt', s['messages'][-2:]); break
    av = set()
    for m in s['monsters']:
        if m['name'] != 'lemming':
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    av.add((m['x'] + dx, m['y'] + dy))
    k = ustep.path(s, (gx, gy), avoid=av)
    if not k: print('nopath', s['monsters']); break
    hp = s['stats']['hp']
    r = ugame.request(g, 'send_keys', {'keys': k[0]})
    s2 = ustep.state(g)
    if s2['stats']['hp'] < hp: print('HURT', s2['stats']['hp'], s2['messages'][-3:]); break
    if (s2['position']['x'], s2['position']['y']) == p: print('nomove', s2['messages'][-3:]); break
print(s2['position'], s2['stats']['hp'], s2['turns'], [(m['name'], m['x'], m['y']) for m in s2['monsters']][:5])

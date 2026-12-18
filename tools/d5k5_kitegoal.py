"""Kite toward a goal: walk to X,Y one key per call, each step ending 2+ squares from every visible non-lemming.

    python tools/d5k5_kitegoal.py GAME X Y [MAXSTEPS]

A same-speed dumb chaser that trails you never gets a blow while each of your steps ends 2+ squares
(Chebyshev) from it. Each step: among the 8 neighbours that are known floor (no wall, no monster,
no known trap), keep those at distance >= 2 from every visible non-lemming; take the one with the
smallest BFS distance to the goal (ties: the larger monster distance). Unlike d5i2_kite.py (which
only runs away and drove a d5 game into the map corner), this makes progress to a target such as
the dungeon entrance or the DL1 exit square.
STOPS (exit 2): no safe step, any HP loss, a prompt, a step that did not move, a level change.
Exit 0 on arrival (the goal square's prompt, e.g. the entrance's, is left for you).
Only uses get_state.
"""
import json
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

DIRS = {'h': (-1, 0), 'l': (1, 0), 'k': (0, -1), 'j': (0, 1),
        'y': (-1, -1), 'u': (1, -1), 'b': (-1, 1), 'n': (1, 1)}
BAD = ('trap', 'pit', 'altar', 'door', 'elevator', 'teleport', 'throne')


def state(g):
    t = ugame.request(g, 'get_state', {})['text']
    return json.loads(t[t.index('{'):])


def main(a):
    g, gx, gy = a[0], int(a[1]), int(a[2])
    maxsteps = int(a[3]) if len(a) > 3 else 60
    s = state(g)
    lvl = s['dungeon_level']
    for _ in range(maxsteps):
        p = (s['position']['x'], s['position']['y'])
        if p == (gx, gy):
            print('arrived', p)
            return 0
        m = s['map']
        bad = {(o['x'], o['y']) for o in s['objects'] if any(b in (o.get('name') or '') for b in BAD)}
        bad.discard((gx, gy))
        mons = [(x['x'], x['y']) for x in s['monsters'] if x['name'] != 'lemming']
        occ = {(x['x'], x['y']) for x in s['monsters']}

        def free(c):
            x, y = c
            return 0 <= y < len(m) and 0 <= x < len(m[0]) and m[y][x] != '#' and m[y][x] != ' ' \
                and c not in bad and c not in occ
        # BFS distance to goal over known free squares
        dist = {(gx, gy): 0}
        q = deque([(gx, gy)])
        while q:
            c = q.popleft()
            for dx, dy in DIRS.values():
                n = (c[0] + dx, c[1] + dy)
                if n not in dist and (free(n) or n == p):
                    dist[n] = dist[c] + 1
                    q.append(n)
        best = None
        for k, (dx, dy) in DIRS.items():
            n = (p[0] + dx, p[1] + dy)
            if not (free(n) or n == (gx, gy)) or n not in dist:
                continue
            md = min([max(abs(n[0] - x), abs(n[1] - y)) for x, y in mons] or [99])
            if md < 2:
                continue
            key = (dist[n], -md)
            if best is None or key < best[0]:
                best = (key, k, n)
        if best is None:
            print('no safe step', p, 'monsters', mons)
            return 2
        hp = s['stats']['hp']
        ugame.request(g, 'send_keys', {'keys': best[1]})
        s = state(g)
        q2 = (s['position']['x'], s['position']['y'])
        print(best[1], q2, 'hp', s['stats']['hp'], 'mons', mons)
        if s['stats']['hp'] < hp:
            print('hurt'); return 2
        if s['dungeon_level'] != lvl:
            print('level changed'); return 2
        if q2 == (gx, gy):
            print('arrived', q2)
            return 0
        if s['input']['kind'] != 'command':
            print('prompt', s['messages'][-2:]); return 2
        if q2 == p:
            print('did not move'); return 2
    print('max steps')
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

"""Volcano lair sweep that walks with Slayer and strikes with the lance (single steps, no travel_to).

    LANCE=c SLAYER=s python tools/d7g3_vsweep.py GAME [N] [MAXPATH] [--box X0,Y0,X1,Y1] [--skip NAME ...]

Needs the level already revealed (magic mapping / enlightenment): it never walks onto unseen
cells. Each round: if a visible monster is adjacent, wield the lance and strike it until it is
gone; otherwise wield Slayer and walk (tools/ustep.py walk, one key per call) to a free square
next to the nearest visible monster whose path is at most MAXPATH steps (default 25), optionally
only monsters inside --box. A bump into an unseen sleeping prince is then a Slayer swing: a miss
leaves him asleep, a hit kills him.
HARD STOPS (exit 2): any demon/tickles/Lucifer message, an unseen attacker, HP drop while
walking, HP below 70% (env SWEEP_MIN_HP), a prompt other than an item prompt, a level change,
or a walk that did not arrive (something unseen in the way). Then act yourself
(tools/ustep.py slay for a sleeping prince that you missed, or hold/teleport).
Uses only get_state (what the player sees).
"""
import json
import os
import sys
from collections import deque

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402
import ustep  # noqa: E402

G = sys.argv[1]
args = sys.argv[2:]
BOX = None
SKIP = []
if '--box' in args:
    i = args.index('--box'); BOX = [int(v) for v in args[i + 1].split(',')]; del args[i:i + 2]
while '--skip' in args:
    i = args.index('--skip'); SKIP.append(args[i + 1]); del args[i:i + 2]
N = int(args[0]) if args else 30
MAXPATH = int(args[1]) if len(args) > 1 else 25
LANCE = os.environ.get('LANCE'); SLAYER = os.environ.get('SLAYER')
BAD_OBJ = ('trap', 'pit', 'altar', 'elevator', 'teleport', 'door', 'stair', 'shaft', 'throne', 'statue', 'fountain', 'mirror')


def st():
    return ustep.state(G)


def call(keys):
    return ugame.request(G, 'send_keys', {'keys': keys})


def wield(s, slot):
    if slot and not any(i.startswith(slot + ')') and 'weapon in hand' in i for i in s['inventory']):
        call('w' + slot)


def danger(s, lvl):
    m = ' '.join(s.get('messages', [])[-4:]).lower()
    if s['dungeon_level'] != lvl:
        return 'level changed'
    if 'demon' in m or 'tickles' in m or 'lucifer' in m:
        return 'demon sign: ' + m
    if any(not a.get('seen', True) and a.get('turns_ago', 9) <= 1 for a in s.get('attacked_by', [])):
        return 'unseen attacker'
    if s['stats']['hp'] < s['stats']['hp_max'] * float(os.environ.get('SWEEP_MIN_HP', '0.7')):
        return 'hp low'
    return None


def item_prompt(s):
    a = s['input'].get('answers') or []
    return s['input'].get('kind') != 'command' and 'i' in a and 't' in a


def free(s, x, y):
    if not (0 <= y < len(s['map']) and 0 <= x < len(s['map'][0])) or s['map'][y][x] in '# ':
        return False
    if any((m['x'], m['y']) == (x, y) for m in s['monsters']):
        return False
    if s['map'][y][x] == 'D':
        return False  # closed door (no monster there)
    return not any((o['x'], o['y']) == (x, y) and any(b in o['name'].lower() for b in BAD_OBJ) for o in s['objects'])


def main():
    s = st(); lvl = s['dungeon_level']; skip = set()
    for _ in range(N):
        s = st()
        if item_prompt(s):
            call('i'); continue
        if s['input'].get('kind') != 'command':
            return 'STOP prompt ' + str(s['input'])
        d = danger(s, lvl)
        if d:
            return 'STOP ' + d
        px, py = s['position']['x'], s['position']['y']
        adj = [m for m in s['monsters'] if max(abs(m['x'] - px), abs(m['y'] - py)) == 1
               and (m['x'], m['y']) not in skip and m['name'] not in SKIP]
        if adj:
            m = adj[0]; key = ustep.KEYS[(m['x'] - px, m['y'] - py)]
            wield(s, LANCE)
            for _ in range(30):
                call(key)
                s = st()
                if item_prompt(s):
                    call('i'); s = st()
                d = danger(s, lvl)
                if d:
                    return 'STOP ' + d
                if (s['position']['x'], s['position']['y']) != (px, py):
                    return 'STOP moved (target vanished?)'
                if not [q for q in s['monsters'] if (q['x'], q['y']) == (m['x'], m['y']) and q['name'] == m['name']]:
                    print('killed', m['name'], 'HP', s['stats']['hp'], 'CL', s['stats']['level']); break
            else:
                skip.add((m['x'], m['y']))
            continue
        wield(s, SLAYER); s = st()
        # BFS over known floor to every reachable free square
        dist = {(px, py): 0}; q = deque([(px, py)])
        while q:
            c = q.popleft()
            for dx, dy in ustep.KEYS:
                n = (c[0] + dx, c[1] + dy)
                if n not in dist and free(s, *n):
                    dist[n] = dist[c] + 1; q.append(n)
        best = None
        for m in s['monsters']:
            if (m['x'], m['y']) in skip or m['name'] in SKIP:
                continue
            if BOX and not (BOX[0] <= m['x'] <= BOX[2] and BOX[1] <= m['y'] <= BOX[3]):
                continue
            for dx, dy in ustep.KEYS:
                t = (m['x'] + dx, m['y'] + dy)
                if t in dist and dist[t] <= MAXPATH and (best is None or dist[t] < best[0]):
                    best = (dist[t], t, m['name'])
        if not best:
            return 'nothing reachable'
        keys = ustep.path(s, best[1])
        if not keys:
            return 'no path to %s' % (best[1],)
        print('to', best[2], best[1], keys)
        r = ustep.walk(G, keys)
        s2 = st()
        if item_prompt(s2) and s2['stats']['hp'] >= s['stats']['hp']:
            call('i'); continue  # an item on the walked square: leave it
        if r != 'done' and 'monster is on the next square' not in r:
            return 'STOP walk ' + r
    return 'done'


if __name__ == '__main__':
    r = main()
    print(r)
    sys.exit(2 if r.startswith('STOP') else 0)

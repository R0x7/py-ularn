"""Kite: walk away from adjacent/near monsters, keeping every step 2+ squares from them, until SP is full.

    python tools/d5i2_kite.py GAME [MAXTURNS] [--hp]   # --hp: also wait for full HP

A same-speed dumb chaser that trails you never attacks while each of your steps ends
2+ squares (Chebyshev) from it. Each turn: among the 8 neighbours that are known floor
('.' in get_state map, no object, no monster), pick one whose distance to every visible
non-lemming monster is >= 2, preferring the largest such distance, then keeping the
previous direction, then staying away from the map edge. If no monster is within 3,
it waits ('.') instead. Stops (exit 2) on any HP loss, no safe step, a prompt, a level
change; exit 0 when SP (and HP with --hp) are full, then you can missile the chaser.
Only uses get_state.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

DIRS = {'h': (-1, 0), 'l': (1, 0), 'k': (0, -1), 'j': (0, 1),
        'y': (-1, -1), 'u': (1, -1), 'b': (-1, 1), 'n': (1, 1)}


def state(g):
    t = ugame.request(g, 'get_state', {})['text']
    return json.loads(t[t.index('{'):])


def main():
    g = sys.argv[1]
    maxt = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 300
    needhp = '--hp' in sys.argv
    s = state(g)
    lvl = s['dungeon_level']
    last = None
    t0 = s['turns']
    while s['turns'] - t0 < maxt:
        st = s['stats']
        if st['spells'] >= st['spells_max'] and (not needhp or st['hp'] >= st['hp_max']):
            print('full', s['turns'], st['hp'], st['spells'])
            return 0
        if s['input'].get('kind') != 'command' or s['dungeon_level'] != lvl:
            print('prompt/level', s['input'], s['dungeon_level'])
            return 2
        p = s['position']
        px, py = p['x'], p['y']
        mons = [(m['x'], m['y']) for m in s['monsters'] if m['name'] != 'lemming']
        occ = {(m['x'], m['y']) for m in s['monsters']}
        objs = {(o['x'], o['y']) for o in s.get('objects', [])}
        m = s['map']
        near = [q for q in mons if max(abs(q[0]-px), abs(q[1]-py)) <= 3]
        if not near:
            key = '.'
        else:
            best = None
            for k, (dx, dy) in DIRS.items():
                x, y = px+dx, py+dy
                if not (0 <= y < len(m) and 0 <= x < len(m[0])) or m[y][x] != '.':
                    continue
                if (x, y) in occ or (x, y) in objs:
                    continue
                d = min(max(abs(q[0]-x), abs(q[1]-y)) for q in mons)
                if d < 2:
                    continue
                edge = min(x, len(m[0])-1-x, y, len(m)-1-y)
                score = (min(d, 3), k == last, min(edge, 3))
                if best is None or score > best[0]:
                    best = (score, k)
            if best is None:
                print('no safe step', px, py, near)
                return 2
            key = best[1]
            last = key
        hp = st['hp']
        ugame.request(g, 'send_keys', {'keys': key})
        s = state(g)
        if s['stats']['hp'] < hp:
            print('hurt', s['stats']['hp'], s['messages'][-3:])
            return 2
    print('maxturns', s['turns'])
    return 0


if __name__ == '__main__':
    sys.exit(main())

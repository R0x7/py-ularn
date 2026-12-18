"""Kite: walk away from adjacent/near monsters, keeping every step 2+ squares from them, until SP is full.

    python tools/d5i2_kite.py GAME [MAXTURNS] [--hp]   # --hp: also wait for full HP

A same-speed dumb chaser that trails you never attacks while each of your steps ends
2+ squares (Chebyshev) from it. Each turn: among the 8 neighbours that are known floor
('.' in get_state map, no object, no monster), pick one whose distance to every visible
non-lemming monster is >= 2, preferring the largest such distance, then keeping the
previous direction, then staying away from the map edge. If no monster is within 3,
it waits ('.') instead. With no 2+ step and HP > 5 it takes the best 1-distance step (one blow). Stops (exit 2) on any HP loss, no safe step, a prompt, a level
change; exit 0 when SP (and HP with --hp) are full, then you can missile the chaser.
Never steps into a dead end when it has another choice: a candidate square must reach 15+ known
floor squares without passing the player's square or a monster (d5 seed 7032 was kited into a
1-wide dead end with a hobgoblin on the only exit).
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


def reach(m, start, blocked, cap=15):
    """How many known floor squares start reaches (up to cap) without crossing blocked."""
    seen = {start}
    todo = [start]
    while todo and len(seen) < cap:
        x, y = todo.pop()
        for dx, dy in DIRS.values():
            c = (x+dx, y+dy)
            if c in seen or c in blocked or not (0 <= c[1] < len(m) and 0 <= c[0] < len(m[0])):
                continue
            if m[c[1]][c[0]] == '.':
                seen.add(c)
                todo.append(c)
    return len(seen)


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
                if d < 2 and st['hp'] <= 5:
                    continue
                edge = min(x, len(m[0])-1-x, y, len(m)-1-y)
                free = sum(1 for (ex, ey) in DIRS.values()
                           if 0 <= y+ey < len(m) and 0 <= x+ex < len(m[0]) and m[y+ey][x+ex] == '.'
                           and (x+ex, y+ey) not in occ)
                # stay off edges and out of lemming pockets: both trap you; a d=1 step (one blow) beats a trap
                openn = reach(m, (x, y), set(mons) | {(px, py)}) >= 15
                # off the edge (3+) before free space: d5 seed 7033 was pinned at town's west edge (0,4)
                cx = sum(q[0] for q in mons) / len(mons)
                cy = sum(q[1] for q in mons) / len(mons)
                spread = max(abs(x - cx), abs(y - cy))  # away from the pack, not only the nearest
                # a blow-free step always beats openness: on a dark level few cells are known, so
                # 'openn' is often False everywhere and ranked first it chose a d=1 step (d9 seed 11002 died)
                score = (d >= 2, openn, min(d, 3), min(edge, 3), min(free, 5), spread, k == last)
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


def _selftest():
    m = ["#####", "#...#", "#####"]
    assert reach(m, (1, 1), set()) == 3
    assert reach(m, (1, 1), {(2, 1)}) == 1


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']:
        _selftest()
        print('ok')
        sys.exit(0)
    sys.exit(main())

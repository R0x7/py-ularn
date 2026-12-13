"""Circle-kite ONE same-speed chaser round the middle of town until SP (and optionally HP) is full.

    python tools/d9g4_circlekite.py GAME [MAXTURNS] [--hp] [--cx 33 --cy 8] [--multi]

--multi: keep >= 2 squares from EVERY non-lemming within 6 instead of stopping on a second one.

Why: tools/d5k1_townkite.py ran a d9 Rogue into the bottom edge (no safe step). This one only
steps where the chaser ends at Chebyshev distance >= 2 (so it must move, not hit), keeps 2+
squares off every map edge, avoids building squares, and prefers the tangent of a circle
round (cx, cy) so it never runs into a corner. One key per call, get_state after each.
STOPS (exit 2): HP loss, no safe step, prompt, level change, 2+ non-lemmings within 6.
Exit 0 when SP (and HP with --hp) is full. Only get_state / send_keys.
"""
import json
import math
import sys

import ugame

DIRS = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}


def st(g):
    r = ugame.request(g, 'get_state', {})
    return json.loads(r['text'][r['text'].index('{'):])


def main(a):
    g = a[0]
    maxt = int(a[1]) if len(a) > 1 and not a[1].startswith('--') else 300
    want_hp = '--hp' in a
    cx = int(a[a.index('--cx') + 1]) if '--cx' in a else 33
    cy = int(a[a.index('--cy') + 1]) if '--cy' in a else 8
    multi = '--multi' in a
    s = st(g)
    lvl = s['dungeon_level']
    for _ in range(maxt):
        st_ = s['stats']
        if st_['spells'] >= st_['spells_max'] and (not want_hp or st_['hp'] >= st_['hp_max']):
            print('full', st_['hp'], st_['spells']); return 0
        p = s['position']; px, py = p['x'], p['y']
        mons = [m for m in s['monsters'] if m['name'] != 'lemming'
                and max(abs(m['x'] - px), abs(m['y'] - py)) <= 6]
        if len(mons) > 1 and not multi:
            print('2+ chasers', [(m['name'], m['x'], m['y']) for m in mons]); return 2
        objs = {(o['x'], o['y']) for o in s['objects']}
        occ = {(m['x'], m['y']) for m in s['monsters']}
        best = None
        tx, ty = -(py - cy), (px - cx)  # tangent (counter-clockwise)
        n = math.hypot(tx, ty) or 1
        for (dx, dy), k in DIRS.items():
            nx, ny = px + dx, py + dy
            if not (2 <= nx <= 64 and 2 <= ny <= 14):
                continue
            if (nx, ny) in objs or (nx, ny) in occ or s['map'][ny][nx] == '#':
                continue
            dmin = min([max(abs(m['x'] - nx), abs(m['y'] - ny)) for m in mons] or [9])
            if dmin < 2:
                continue
            r = math.hypot(nx - cx, ny - cy)
            score = (dx * tx + dy * ty) / n - abs(r - 5) * 0.5
            if mons:
                score += 0.5 * min(dmin, 4)
            if best is None or score > best[0]:
                best = (score, k)
        if best is None:
            print('no safe step', px, py); return 2
        hp = st_['hp']
        if not mons:
            k = '.'
        else:
            k = best[1]
        ugame.request(g, 'send_keys', {'keys': k})
        s = st(g)
        if s['stats']['hp'] < hp:
            print('HP loss', hp, '->', s['stats']['hp']); return 2
        if s['input']['kind'] != 'command' or s['dungeon_level'] != lvl:
            print('prompt/level', s['input'], s['dungeon_level']); return 2
    print('maxturns'); return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

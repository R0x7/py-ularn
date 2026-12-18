"""Dungeon clear loop for a lance wielder at high AC: d9i5_clearlevel plus lemming handling.

    python tools/d9j4_dive.py GAME [CYCLES] [--minfrac 0.7]

Runs tools/d9i5_clearlevel.py (explore / fight / loot, with its own AC, WC, STR and item
guards). When it stops because lemmings block the way or stand adjacent, this missiles each
adjacent lemming (magic missile kills without breeding; never melee them), waiting '.' for SP
when needed (stops if HP drops while waiting). Any other stop reason (low HP, level change,
item-wrecking monster, unseen attacker, prompt) ends the run with exit 2 so you decide.
Exit 0 when clearlevel reports the level done. Uses only get_state / send_keys / ugame.cast.
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

K = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}


def st(g):
    t = ugame.request(g, 'get_state', {})['text']
    return json.loads(t[t.index('{'):])


def adj_lemmings(s):
    x, y = s['position']['x'], s['position']['y']
    return [m for m in s['monsters'] if m['name'] == 'lemming' and max(abs(m['x'] - x), abs(m['y'] - y)) == 1]


def main(a):
    g = a[0]
    cycles = int(a[1]) if len(a) > 1 and a[1].isdigit() else 10
    minfrac = a[a.index('--minfrac') + 1] if '--minfrac' in a else '0.7'
    here = os.path.dirname(os.path.abspath(__file__))
    for c in range(cycles):
        s = st(g)
        lvl = s['dungeon_level']
        out = subprocess.run([sys.executable, os.path.join(here, 'd9i5_clearlevel.py'), g, '40',
                              '--minfrac', minfrac, '--nolemfight'], capture_output=True, text=True).stdout
        tail = out.strip().splitlines()[-3:]
        print('clearlevel:', ' | '.join(tail))
        s = st(g)
        if s['dungeon_level'] != lvl:
            print('level changed to', s['dungeon_level'])
            return 2
        if 'explored' in out.splitlines()[-1] or 'done' in out.splitlines()[-1].lower():
            return 0
        lems = adj_lemmings(s)
        others = [m for m in s['monsters'] if m['name'] != 'lemming' and m['distance'] <= 2]
        if not lems or others:
            print('stopped for something else; you decide')
            return 2
        hp = s['stats']['hp']
        for m in lems:
            x, y = s['position']['x'], s['position']['y']
            waits = 0
            while s['stats']['spells'] < 1 and waits < 150:
                ugame.request(g, 'send_keys', {'keys': '.'})
                s = st(g)
                waits += 1
                if s['stats']['hp'] < hp:
                    print('hurt while waiting')
                    return 2
            if s['stats']['spells'] < 1:
                return 2
            ugame.cast(g, 'mle', K[(m['x'] - x, m['y'] - y)])
            s = st(g)
            if s['stats']['hp'] < hp:
                print('hurt')
                return 2
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

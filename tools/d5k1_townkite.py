"""Kite chasers in open ground (town) away from map edges, one key per call, until SP/HP full.

    python tools/d5k1_townkite.py GAME [MAXTURNS] [--hp] [--goal X,Y] [--multi]

--goal X,Y pulls toward X,Y (env KITE_GOALW, default 0.3/square); stepping onto it with a (g)o
prompt answers 'g' (e.g. the dungeon entrance 43,7 in town) and exits 0. --multi kites several chasers.

Each turn: candidate steps are the 8 neighbours that are known floor, not an object square
(buildings, entrance) and not a monster; keep those at Chebyshev distance >= 2 from every
visible non-lemming (a same-speed chaser then never gets a blow). Score = distance from the
map edge (capped at 4, the key fix over d5i2_kite which ran into the bottom edge) + 0.3 for
keeping direction + optional pull toward --goal. If no chaser within 3, waits ('.').
STOPS (exit 2): HP loss, no safe step, prompt, level change, a new non-lemming within 6
that is not the one being kited (more than one chaser). Exit 0 when SP (and HP with --hp) full.
Only uses get_state.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

D = {'h': (-1, 0), 'l': (1, 0), 'k': (0, -1), 'j': (0, 1), 'y': (-1, -1), 'u': (1, -1), 'b': (-1, 1), 'n': (1, 1)}


def st(g):
    t = ugame.request(g, 'get_state', {})['text']
    return json.loads(t[t.index('{'):])


def main():
    g = sys.argv[1]
    maxt = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 200
    wanthp = '--hp' in sys.argv
    goal = None
    if '--goal' in sys.argv:
        goal = tuple(int(v) for v in sys.argv[sys.argv.index('--goal') + 1].split(','))
    last = None
    GW = float(os.environ.get('KITE_GOALW', '0.3'))
    s = st(g)
    for _ in range(maxt):
        p = s['position']; x, y = p['x'], p['y']; hp = s['stats']['hp']
        lvl = s['dungeon_level']
        if s['stats']['spells'] >= s['stats']['spells_max'] and (not wanthp or hp >= s['stats']['hp_max']):
            print('full'); return 0
        mons = [(m['x'], m['y']) for m in s['monsters'] if m['name'] != 'lemming']
        near = [m for m in mons if max(abs(m[0]-x), abs(m[1]-y)) <= 6]
        if len(near) > 1 and '--multi' not in sys.argv:
            print('two chasers', near); return 2
        objs = {(o['x'], o['y']) for o in s.get('objects', [])}
        allm = {(m['x'], m['y']) for m in s['monsters']}
        rows = s['map']
        if not any(max(abs(m[0]-x), abs(m[1]-y)) <= 3 for m in mons):
            key = '.'
        else:
            best = None
            for k, (dx, dy) in D.items():
                nx, ny = x+dx, y+dy
                if not (0 <= ny < len(rows) and 0 <= nx < len(rows[0])) or rows[ny][nx] != '.':
                    continue
                if ((nx, ny) in objs and (nx, ny) != goal) or (nx, ny) in allm:
                    continue
                if any(max(abs(m[0]-nx), abs(m[1]-ny)) < 2 for m in mons):
                    continue
                edge = min(nx, len(rows[0])-1-nx, ny, len(rows)-1-ny, 4)
                sc = edge + (0.3 if k == last else 0)
                sc += min(max(abs(m[0]-nx), abs(m[1]-ny)) for m in mons) * 0.1
                if goal:
                    sc -= GW * max(abs(goal[0]-nx), abs(goal[1]-ny))
                    if (nx, ny) == goal:
                        sc += 100
                if best is None or sc > best[0]:
                    best = (sc, k)
            if best is None:
                print('no safe step', x, y, mons); return 2
            key = best[1]; last = key
        ugame.request(g, 'send_keys', {'keys': key})
        s2 = st(g)
        if s2['stats']['hp'] < hp:
            print('hurt', s2['stats']['hp'], s2['messages'][-2:]); return 2
        if goal and (s2['position']['x'], s2['position']['y']) == goal and 'g' in s2['input'].get('answers', []):
            ugame.request(g, 'send_keys', {'keys': 'g'})
            print('entered goal'); return 0
        if s2['dungeon_level'] != lvl or s2['input']['kind'] != 'command':
            print('level/prompt', s2['input']); return 2
        s = s2
    print('maxturns'); return 0


if __name__ == '__main__':
    sys.exit(main())

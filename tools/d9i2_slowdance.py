"""Melee one slow monster (hobgoblin, troglodyte...) in an open room without taking blows.

    python tools/d9i2_slowdance.py GAME MONSTER_NAME N [--cx X --cy Y] [--ignore jackal,kobold]

--ignore: monsters whose blows do 0 at your AC; back steps may end next to them.

Like d6g5_slowalt.py, but the back step is chosen each time instead of fixed: on actions whose
resulting turn is even (the slow monster acts) it steps to a known floor square at Chebyshev
distance >= 2 from the monster and from every other non-lemming (preferring squares near cx,cy,
default the current position) and with the most open floor within 2 squares, so it never
backs into a corner (the first version did, and took a blow);
on odd-result actions it swings at the monster if adjacent, else waits '.'.
Stops on any HP drop, a prompt, the monster gone, or no safe back step. Only get_state/send_keys.
A back step must open onto 6+ cells reachable without passing next to a monster (no dead ends).
"""
import sys, json
sys.path.insert(0, '/home/user/py-ularn/tools'); import ugame
a = sys.argv[1:]; name, mon, N = a[0], a[1], int(a[2])
def st():
    t = ugame.request(name, 'get_state', {})['text']; return json.loads(t[t.index('{'):])
def pocket(rows, x, y, others, need=6):
    """True if fewer than `need` cells are reachable from x,y without passing next to a monster."""
    seen, todo = {(x, y)}, [(x, y)]
    while todo and len(seen) < need:
        cx_, cy_ = todo.pop()
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                nx, ny = cx_ + dx, cy_ + dy
                if (nx, ny) in seen or not (0 <= ny < len(rows) and 0 <= nx < len(rows[ny])): continue
                if rows[ny][nx] in '# D^' or rows[ny][nx].isalpha(): continue
                if any(max(abs(q['x'] - nx), abs(q['y'] - ny)) < 2 for q in others): continue
                seen.add((nx, ny)); todo.append((nx, ny))
    return len(seen) < need
assert pocket(['###', '#.#', '###'], 1, 1, []) and not pocket(['.....', '.....'], 0, 0, [])
D = {'h': (-1, 0), 'l': (1, 0), 'k': (0, -1), 'j': (0, 1), 'y': (-1, -1), 'u': (1, -1), 'b': (-1, 1), 'n': (1, 1)}
s = st(); hp = s['stats']['hp']
cx = int(a[a.index('--cx') + 1]) if '--cx' in a else s['position']['x']
cy = int(a[a.index('--cy') + 1]) if '--cy' in a else s['position']['y']
IGN = a[a.index('--ignore') + 1].split(',') if '--ignore' in a else []
for i in range(N):
    ms = [m for m in s['monsters'] if m['name'] == mon]
    if not ms: print('gone', s['messages'][-2:]); break
    m = min(ms, key=lambda q: q['distance'])
    px, py = s['position']['x'], s['position']['y']
    rows = s['map'] if isinstance(s['map'], list) else s['map'].split('\n')
    if (s['turns'] + 1) % 2 == 1:
        if m['distance'] == 1:
            k = [k for k, (dx, dy) in D.items() if (px + dx, py + dy) == (m['x'], m['y'])][0]
        else:
            k = '.'
    else:
        others = [q for q in s['monsters'] if q['name'] != 'lemming' and q['name'] not in IGN]
        best = None
        for k2, (dx, dy) in D.items():
            x, y = px + dx, py + dy
            if not (0 <= y < len(rows) and 0 <= x < len(rows[y])) or rows[y][x] in '# D^' or rows[y][x].isalpha(): continue
            if any(max(abs(q['x'] - x), abs(q['y'] - y)) < 2 for q in others): continue
            if pocket(rows, x, y, others): continue   # d10g1 died backing into a 2-square dead end
            room =sum(1 for yy in range(y - 2, y + 3) for xx in range(x - 2, x + 3)
                       if 0 <= yy < len(rows) and 0 <= xx < len(rows[yy]) and rows[yy][xx] in '.@')
            sc = 0.3 * (abs(x - cx) + abs(y - cy)) - room   # stay in open floor, never a corner
            if best is None or sc < best[0]: best = (sc, k2)
        if not best: print('no safe step'); break
        k = best[1]
    ugame.request(name, 'send_keys', {'keys': k})
    s = st()
    if any(mon + ' died' in x for x in s['messages'][-1:]): print('killed'); break
    if s['stats']['hp'] < hp: print('HP drop', s['stats']['hp']); break
    if s['input']['kind'] != 'command': print('prompt'); break
    print(s['turns'], k, (s['position']['x'], s['position']['y']), [(x['name'], x['x'], x['y']) for x in s['monsters'] if x['distance'] < 4], s['messages'][-1:])

"""Kill one slow monster (hobgoblin, troglodyte...) with magic missile using turn parity, no blows taken.

    python tools/d10h5_slowcast.py GAME MONSTER_NAME [MAXTURNS] [--goal X,Y] [--minhp N] [--ignore gnome,jackal] [--boxed-ok]

Slow monsters act only when the game turn is even. Each action:
  - monster adjacent, turn even (action ends odd: it cannot act), SP > 0: cast mle at it;
  - monster adjacent otherwise: step to a known floor square at Chebyshev distance >= 2 from it and
    from every other non-lemming (prefer squares nearer --goal, e.g. the stairs, then more open floor);
  - monster not adjacent: wait '.' and let it come (it moves only on even turns, so it never gets a blow).
With 0 SP it just keeps stepping away (toward --goal), and stops when it reaches the goal.
--boxed-ok: when lemmings box you in, keep casting through the blows (stop only below --minhp).
--ignore: monsters whose blows do 0 at your AC (they do not stop the run; any HP loss still does).
STOPS (exit 2): any HP loss, a prompt, a fizzle with 0 SP left, no safe step, another non-lemming
within 2. Exit 0 when the monster is dead. Uses only get_state, send_keys and ugame.py cast.
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

K = {(0, -1): 'k', (0, 1): 'j', (-1, 0): 'h', (1, 0): 'l', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}


def st(g):
    t = ugame.request(g, 'get_state', {})['text']
    return json.loads(t[t.index('{'):])


def cheb(a, b):
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


def main(a):
    g, name = a[0], a[1]
    n = int(a[2]) if len(a) > 2 and a[2].isdigit() else 200
    goal = tuple(int(v) for v in a[a.index('--goal') + 1].split(',')) if '--goal' in a else None
    minhp = int(a[a.index('--minhp') + 1]) if '--minhp' in a else 0
    ign = a[a.index('--ignore') + 1].split(',') if '--ignore' in a else []
    s = st(g)
    hp = s['stats']['hp']
    for _ in range(n):
        p = (s['position']['x'], s['position']['y'])
        T = s['turns']
        tg = [m for m in s['monsters'] if m['name'] == name and cheb(p, (m['x'], m['y'])) <= 8]
        if not tg:
            print('none within 8 (dead/gone)', s['messages'][-2:]); return 0
        m = min(tg, key=lambda m: cheb(p, (m['x'], m['y'])))
        mp = (m['x'], m['y'])
        others = [(o['x'], o['y']) for o in s['monsters'] if o['name'] not in ['lemming', name] + ign]
        if any(cheb(p, o) <= 2 for o in others):
            print('other monster near', others); return 2
        d = cheb(p, mp)
        if d <= 1 and T % 2 == 0 and s['stats']['spells'] > 0:
            r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ugame.py'),
                                'cast', g, 'mle', K[(mp[0] - p[0], mp[1] - p[1])]], capture_output=True, text=True).stdout
            print('cast T', T, r.strip().splitlines()[-2:])
        elif d <= 1 or (s['stats']['spells'] == 0 and goal and p != goal):
            occ = {(o['x'], o['y']) for o in s['monsters']}
            objs = {(o['x'], o['y']) for o in s['objects']}
            best = None
            for (dx, dy), k in K.items():
                q = (p[0] + dx, p[1] + dy)
                if not (0 <= q[0] < 67 and 0 <= q[1] < 17) or s['map'][q[1]][q[0]] != '.' or q in occ or q in objs:
                    continue
                if cheb(q, mp) < 2 or any(cheb(q, o) < 2 for o in others):
                    continue
                free = sum(1 for (ex, ey) in K if 0 <= q[0] + ex < 67 and 0 <= q[1] + ey < 17
                           and s['map'][q[1] + ey][q[0] + ex] == '.')
                sc = (-(cheb(q, goal) if goal else 0), free)
                if best is None or sc > best[0]:
                    best = (sc, k)
            if best is None and d <= 1 and s['stats']['spells'] > 0:
                # boxed in (lemmings behind you): the blow comes anyway, so cast now
                r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ugame.py'),
                                    'cast', g, 'mle', K[(mp[0] - p[0], mp[1] - p[1])]], capture_output=True, text=True).stdout
                print('boxed cast T', T, r.strip().splitlines()[-2:])
                best = (None, None)
            elif best is None:
                print('no safe step'); return 2
            if best[1]:
                ugame.request(g, 'send_keys', {'keys': best[1]})
                print('step', best[1], 'T', T)
        else:
            ugame.request(g, 'send_keys', {'keys': '.'})
        s = st(g)
        if s['stats']['hp'] < minhp or (s['stats']['hp'] < hp and '--boxed-ok' not in a):
            print('HURT', s['stats']['hp'], s['messages'][-2:]); return 2
        hp = s['stats']['hp']
        if s['input']['kind'] != 'command':
            print('PROMPT', s['messages'][-2:]); return 2
        if (s['position']['x'], s['position']['y']) == goal and s['stats']['spells'] == 0:
            print('at goal with 0 SP'); return 2
    print('max turns'); return 2


if __name__ == '__main__':
    r = main(sys.argv[1:])
    s = st(sys.argv[1])
    print('HP', s['stats']['hp'], 'SP', s['stats']['spells'], 'T', s['turns'], 'XP', s['stats']['experience'], s['position'],
          [(m['name'], m['x'], m['y']) for m in s['monsters']][:4])
    sys.exit(r)

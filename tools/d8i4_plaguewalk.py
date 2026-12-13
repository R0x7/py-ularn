"""Walk to X,Y through a lemming plague: re-plan every step with ustep.path(through=True); when a
lemming stands on the next square, wait ('.') for 1 SP and magic-missile it (a missile kills the
whole line of lemmings, no breeding); when a weak monster (kobold, jackal, gnome by default) stands
there, melee it; anything else adjacent or on the route stops the walk.

    python tools/d8i4_plaguewalk.py GAME X Y [--steps N] [--weak a,b,c] [--minhp H] [--cross fountain,door] [--unknown]

--unknown: the route may cross cells not yet seen (dark levels).

--cross WORDS: let the route cross objects ustep normally avoids (e.g. a fountain in a 1-wide
corridor); their prompts are answered 'i' (ignore) / 'o' (open) as the walk goes.

For an AC at which the weak monsters do (almost) no damage (d8 DL1: AC 10+). Stops (exit 2) on an HP
drop below --minhp (default: 70% of max), a prompt, no path, a non-weak monster within 2 squares,
or a step that did not move with nothing in the way. Only get_state / send_keys (and ustep.path).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame
import ustep

DIRS = {'h': (-1, 0), 'l': (1, 0), 'k': (0, -1), 'j': (0, 1), 'y': (-1, -1), 'u': (1, -1), 'b': (-1, 1), 'n': (1, 1)}


def st(g):
    r = ugame.request(g, 'get_state', {})
    return json.loads(r['text'][r['text'].index('{'):])


def main():
    a = sys.argv
    g, tx, ty = a[1], int(a[2]), int(a[3])
    steps = int(a[a.index('--steps') + 1]) if '--steps' in a else 200
    weak = a[a.index('--weak') + 1].split(',') if '--weak' in a else ['kobold', 'jackal', 'gnome']
    if '--cross' in a:
        cross = a[a.index('--cross') + 1].split(',')
        ustep.AVOID_WORDS = tuple(w for w in ustep.AVOID_WORDS if w not in cross)
    s = st(g)
    minhp = int(a[a.index('--minhp') + 1]) if '--minhp' in a else int(s['stats']['hp_max'] * 0.7)
    for _ in range(steps):
        p = s['position']
        if (p['x'], p['y']) == (tx, ty):
            print('arrived', s['turns']); return 0
        if s['stats']['hp'] < minhp:
            print('low hp', s['stats']['hp']); return 2
        if s['input']['kind'] != 'command' and any('fountain' in m or 'closed door' in m for m in s['messages'][-2:]):
            ugame.request(g, 'send_keys', {'keys': 'o' if 'door' in s['messages'][-1] else 'i'})
            s = st(g)
            continue
        if s['input']['kind'] != 'command' and any(w in ' '.join(s['messages'][-2:]) for w in ('staircase', 'You find')):
            # passing over stairs or an item: stay / ignore and keep walking
            ugame.request(g, 'send_keys', {'keys': 's' if 'staircase' in s['messages'][-2] + s['messages'][-1] and 's' in s['input'].get('answers', []) else 'i'})
            s = st(g)
            if s['input']['kind'] == 'command':
                continue
        if s['input']['kind'] != 'command':
            print('prompt', s['input'], s['messages'][-2:]); return 2
        strong = [m for m in s['monsters'] if m['name'] != 'lemming' and m['name'] not in weak
                  and max(abs(m['x'] - p['x']), abs(m['y'] - p['y'])) <= 2]
        if strong:
            print('monster near', [(m['name'], m['x'], m['y']) for m in strong]); return 2
        keys = ustep.path(s, (tx, ty), through=True, unknown='--unknown' in a)
        if not keys:
            print('no path'); return 2
        k = keys[0]
        nx, ny = p['x'] + DIRS[k][0], p['y'] + DIRS[k][1]
        mon = [m for m in s['monsters'] if (m['x'], m['y']) == (nx, ny)]
        if mon and mon[0]['name'] == 'lemming':
            w = 0
            while s['stats']['spells'] < 1:
                t, hp = s['turns'], s['stats']['hp']
                ugame.request(g, 'send_keys', {'keys': '.'})
                s = st(g); w += 1
                q = s['position']
                if s['stats']['hp'] < hp or s['turns'] == t or w > 300 or [m for m in s['monsters'] if m['name'] != 'lemming'
                        and m['name'] not in weak and max(abs(m['x'] - q['x']), abs(m['y'] - q['y'])) <= 2]:
                    print('wait interrupted', s['stats']['hp'], s['messages'][-2:]); return 2
            t = ugame.request(g, 'send_keys', {'keys': 'cmle'}).get('text', '')
            if 'Direction' in t:
                ugame.request(g, 'send_keys', {'keys': k})
            s = st(g)
            continue
        ugame.request(g, 'send_keys', {'keys': k})  # a step, or a melee swing at a weak monster
        s2 = st(g)
        if s2['position'] == p and not mon and s2['input']['kind'] == 'command':
            print('did not move', s2['messages'][-2:]); return 2
        s = s2
    print('steps used', s['position']); return 0


if __name__ == '__main__':
    sys.exit(main())

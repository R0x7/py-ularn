"""Altar-engine supervisor that keeps the pumped item wielded and swaps to the lance only to kill.

    python tools/d10j4_altarpump.py GAME CYCLES STANDX,STANDY ONKEY OFFKEY TO_PILE FROM_PILE ITEM [--lance L] [--weak a,b]

Like tools/d10i2_altarsuper.py (runs tools/d8g1_altarloop.py, 50 rounds per run), but:
  - before every run it checks you stand on STANDX,STANDY; if you are on the altar with its prompt up it
    prays once (gift max(50, gold//10+1)) and steps OFFKEY; anywhere else it stops (the old supervisor
    once walked through the altar into the pocket behind it);
  - an adjacent weak non-lemming is killed by wielding the lance (slot L), striking until it is gone,
    then re-wielding ITEM (the slot being pumped: a ring, a chest...). Lemmings get magic missile
    (no breeding), or '.' at 0 SP;
  - each run prints the wielded line, so you can see the plus climb (rings show it in the inventory).
Stops (exit 2): HP loss, a non-weak monster within 3, an odd prompt, a wrong position. Exit 0: pile empty.
Uses only get_state / send_keys / ugame.py cast.
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

K = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}
HERE = os.path.dirname(os.path.abspath(__file__))


def st(g):
    t = ugame.request(g, 'get_state')['text']
    return json.loads(t[t.index('{'):])


def keys(g, k, **kw):
    a = {'keys': k}
    a.update(kw)
    return ugame.request(g, 'send_keys', a)


def wielded(s):
    return next((i for i in s['inventory'] if 'weapon in hand' in i), '')


def main(a):
    g, cycles = a[0], int(a[1])
    sx, sy = (int(v) for v in a[2].split(','))
    on, off, to_pile, from_pile, item = a[3], a[4], a[5], a[6], a[7]
    lance = a[a.index('--lance') + 1] if '--lance' in a else None
    weak = set((a[a.index('--weak') + 1] if '--weak' in a else
                'kobold,jackal,gnome,giant centipede,giant ant,hobgoblin,snake,jaculi,troglodyte,orc').split(','))
    loop = [sys.executable, os.path.join(HERE, 'd8g1_altarloop.py'), g, '50', on, off, to_pile, from_pile]
    for c in range(cycles):
        s = st(g)
        hp0 = s['stats']['hp']
        for _ in range(120):
            s = st(g)
            if s['input']['kind'] == 'prompt':
                ans = s['input'].get('answers', [])
                if 'p' in ans and 'd' in ans:
                    gold = s['stats']['gold']
                    if gold < 50:
                        print('on altar, no gold'); return 2
                    for k in ('p', 'm', '%d<enter>' % max(50, gold // 10 + 1)):
                        keys(g, k)
                    keys(g, off)
                    continue
                if 'i' in ans and 't' in ans:
                    keys(g, 'i'); continue
                print('odd prompt', s['messages'][-2:]); return 2
            if s['stats']['hp'] < hp0:
                print('HP loss', s['stats']['hp']); return 2
            x, y = s['position']['x'], s['position']['y']
            near = [m for m in s['monsters'] if m['distance'] <= 3]
            bad = [m['name'] for m in near if m['name'] not in weak and m['name'] != 'lemming']
            if bad:
                print('non-weak monster near', bad); return 2
            adj = [m for m in near if m['distance'] == 1]
            if adj:
                m = adj[0]
                d = K[(m['x'] - x, m['y'] - y)]
                if m['name'] == 'lemming':
                    if s['stats']['spells'] > 0:
                        subprocess.run([sys.executable, os.path.join(HERE, 'ugame.py'), 'cast', g, 'mle', d],
                                       capture_output=True, text=True)
                    else:
                        keys(g, '.')
                else:
                    if lance:
                        keys(g, 'w' + lance)
                    keys(g, d, attack_ok=True)
                    if lance:
                        keys(g, 'w' + item)
                continue
            if near:
                keys(g, '.'); continue
            break
        else:
            print('could not clear monsters'); return 2
        s = st(g)
        if (s['position']['x'], s['position']['y']) != (sx, sy):
            print('not on stand square', s['position']); return 2
        if item not in wielded(s)[:2] and not wielded(s).startswith(item + ')'):
            keys(g, 'w' + item)
        out = subprocess.run(loop, capture_output=True, text=True).stdout.strip().splitlines()
        rounds = [ln for ln in out if ln.startswith('round')]
        s = st(g)
        print('run', c, len(rounds), 'rounds; T', s['turns'], 'gold', s['stats']['gold'], 'AC', s['stats']['ac'],
              '|', wielded(s), '|', (out[-1] if out else ''), flush=True)
        if any('pile empty' in ln or 'no gold' in ln for ln in out):
            print('pile empty'); return 0
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

"""Long altar-engine supervisor (d10i2): runs tools/d8g1_altarloop.py again and again and clears
interruptions, missiling lemmings instead of meleeing them (melee on a lemming breeds a plague).

    python tools/d10i2_altarsuper.py GAME CYCLES ONKEY OFFKEY TO_PILE FROM_PILE [--weak a,b] [--log FILE]

Stand on the square next to the altar (ONKEY steps on, OFFKEY back), gold pile reached by TO_PILE
(FROM_PILE walks back), exactly as for d8g1_altarloop.py. After each run of 50 rounds stops:
  - altar prompt up: one safe prayer (gift max(50, gold//10+1)) and step off;
  - item prompt: 'i';
  - adjacent lemming: cast mle at it (ugame.py cast), or wait '.' at 0 SP;
  - other adjacent --weak monster (default kobold,jackal,gnome,hobgoblin,giant ant,snake,giant centipede):
    melee it with its direction key;
  - anything else within 3, any HP loss, an odd prompt, or an empty pile: stop (exit 2 / 0).
Use it only where your AC makes the weak monsters harmless. Prints one line per altarloop run.
Why: pumping a ring of protection past +9 (10% per enchant, ~40 prayers per +1) takes thousands of
prayers; lemmings wander in and must die by missile. Uses get_state/send_keys/ugame.py cast only.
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


def altar_pray(g, s, off):
    ans = s['input'].get('answers', [])
    if 't' in ans and 'i' in ans and 'p' not in ans:
        ugame.request(g, 'send_keys', {'keys': 'i'}); return True
    if not ('p' in ans and 'd' in ans):
        print('odd prompt', s['messages'][-1]); return False
    gold = s['stats']['gold']
    if gold < 50:
        print('on altar with no gold'); return False
    for k in ('p', 'm', '%d<enter>' % max(50, gold // 10 + 1)):
        ugame.request(g, 'send_keys', {'keys': k})
    ugame.request(g, 'send_keys', {'keys': off})
    return True


def main(a):
    g, cycles = a[0], int(a[1])
    weak = set((a[a.index('--weak') + 1] if '--weak' in a else
                'kobold,jackal,gnome,giant centipede,giant ant,hobgoblin,snake').split(','))
    loop = [sys.executable, os.path.join(HERE, 'd8g1_altarloop.py'), g, '50'] + a[2:6]
    for c in range(cycles):
        out = subprocess.run(loop, capture_output=True, text=True).stdout.strip().splitlines()
        rounds = [l for l in out if l.startswith('round')]
        s = st(g)
        print('run', c, len(rounds), 'rounds; T', s['turns'], 'gold', s['stats']['gold'], 'AC', s['stats']['ac'],
              (out[-1] if out else ''), flush=True)
        hp0 = s['stats']['hp']
        if any('pile empty' in l for l in out):
            print('pile empty'); return 0
        for _ in range(80):
            s = st(g)
            if s['input']['kind'] == 'prompt':
                if not altar_pray(g, s, a[3]):
                    return 2
                continue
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
                        ugame.request(g, 'send_keys', {'keys': '.'})
                else:
                    ugame.request(g, 'send_keys', {'keys': d})
                continue
            if not near:
                break
            ugame.request(g, 'send_keys', {'keys': '.'})
        else:
            print('could not clear monsters'); return 2
        if s['input']['kind'] != 'command':
            print('prompt after clearing', s['messages'][-1]); return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

"""Supervisor for tools/d8g1_altarloop.py: keeps the altar engine going through weak-monster interruptions.

    python tools/d8h3_altarrun.py GAME CYCLES ONKEY OFFKEY TO_PILE FROM_PILE [--weak a,b,c]

Runs d8g1_altarloop.py (same arguments). When it stops, it:
  - if standing ON the altar with its prompt up: prays once (p, m, gift = max(50, gold//10 + 1)) if gold >= 50,
    else answers nothing and stops; then steps OFFKEY;
  - if a --weak monster (default kobold,jackal,gnome,giant centipede,lemming,giant ant,hobgoblin,snake) is
    adjacent: strikes it until gone (stops on any HP loss);
  - if one is within 3 but not adjacent: waits '.' up to 6 turns for it to come;
  - anything else (non-weak monster within 3, HP loss, pile empty, odd prompt): stops (exit 2).
Only for an AC that makes the weak monsters harmless (d8 DL2: AC 17+). Uses get_state/send_keys only.
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

K = {(0, 1): 'j', (1, 0): 'l', (0, -1): 'k', (-1, 0): 'h', (1, -1): 'u', (-1, -1): 'y', (1, 1): 'n', (-1, 1): 'b'}


def st(g):
    t = ugame.request(g, 'get_state')['text']
    return json.loads(t[t.index('{'):])


def altar_pray(g, s, off):
    """On the altar with its prompt up: pray once with a safe gift, then step off. False if not possible."""
    ans = s['input'].get('answers', [])
    if 't' in ans and 'i' in ans and 'p' not in ans:   # item prompt (a drop on the square): leave it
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
                'kobold,jackal,gnome,giant centipede,lemming,giant ant,hobgoblin,snake').split(','))
    loop = [sys.executable, os.path.join(os.path.dirname(__file__), 'd8g1_altarloop.py'), g, '50'] + a[2:6]
    for c in range(cycles):
        p = subprocess.run(loop, capture_output=True, text=True)
        out = p.stdout.strip().splitlines()
        print('\n'.join(l for l in out if l.startswith('round'))[-200:])
        s = st(g)
        hp0 = s['stats']['hp']
        if any('pile empty' in l for l in out):
            print('pile empty'); return 0
        for _ in range(60):
            s = st(g)
            if s['input']['kind'] == 'prompt':
                if not altar_pray(g, s, a[3]):
                    return 2
                continue
            if s['stats']['hp'] < hp0:
                print('HP loss', s['stats']['hp']); return 2
            x, y = s['position']['x'], s['position']['y']
            near = [m for m in s['monsters'] if m['distance'] <= 3]
            bad = [m['name'] for m in near if m['name'] not in weak]
            if bad:
                print('non-weak monster near', bad); return 2
            adj = [m for m in near if m['distance'] == 1]
            if adj:
                ugame.request(g, 'send_keys', {'keys': K[(adj[0]['x'] - x, adj[0]['y'] - y)]})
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

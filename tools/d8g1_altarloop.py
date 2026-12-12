"""Altar engine with FIXED, hand-checked walking routes (no travel_to, so it never wanders onto an
unknown trap door like the one that dropped d8g1 to DL2 while altar_engine.py stepped off its pile).

    python tools/d8g1_altarloop.py GAME ROUNDS ONKEY OFFKEY TO_PILE FROM_PILE [--per N]

Stand on the square next to the altar from which ONKEY steps onto it (OFFKEY steps back).
TO_PILE is the key string from that square to the gold pile; FROM_PILE is the way back
(its first key steps off the pile). Use only squares you have already walked on.
Each round: N prayers (default 9) via tools/d6h2_pray.py (gift 50, both altar checks verified),
then a refill: walk TO_PILE one key per call, drop all gold but 450 (gift 50 needs gold <= 500), walk FROM_PILE.
Stops (exit 2) on any HP drop, a prompt it does not expect, a step that did not move, a level
change, a pile with no gold left, or a non-lemming within 3. Prints the wielded item's message.
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

D = {'h': (-1, 0), 'l': (1, 0), 'k': (0, -1), 'j': (0, 1), 'y': (-1, -1), 'u': (1, -1), 'b': (-1, 1), 'n': (1, 1)}


def st(g):
    t = ugame.request(g, 'get_state')['text']
    return json.loads(t[t.index('{'):])


def walk(g, keys):
    s = st(g)
    for k in keys:
        if s['input']['kind'] != 'command':
            a = s['input'].get('answers', [])
            if 'i' in a and 't' in a and 'p' not in a:
                ugame.request(g, 'send_keys', {'keys': 'i'}); s = st(g)
            else:
                return 'prompt ' + s['messages'][-1], s
        x, y = s['position']['x'], s['position']['y']; hp = s['stats']['hp']; lv = s['dungeon_level']
        ugame.request(g, 'send_keys', {'keys': k}); s = st(g)
        if s['stats']['hp'] < hp or s['dungeon_level'] != lv:
            return 'HURT/level ' + ' | '.join(s['messages'][-2:]), s
        if (s['position']['x'], s['position']['y']) != (x + D[k][0], y + D[k][1]):
            return 'nomove ' + s['messages'][-1], s
    return 'ok', s


def main(a):
    g, rounds, on, off, to, back = a[0], int(a[1]), a[2], a[3], a[4], a[5]
    per = int(a[a.index('--per') + 1]) if '--per' in a else 9
    s0 = st(g); home = (s0['position']['x'], s0['position']['y'])
    for r in range(rounds):
        s = st(g)
        bad = [m for m in s['monsters'] if m['name'] != 'lemming' and m['distance'] <= 3]
        if bad:
            print('monster near', [(m['name'], m['distance']) for m in bad]); return 2
        if 50 <= s['stats']['gold'] <= 509:
            p = subprocess.run([sys.executable, os.path.join(os.path.dirname(__file__), 'd6h2_pray.py'), g, str(per), on, off],
                               capture_output=True, text=True)
            print(p.stdout.strip().splitlines()[-2:] if p.stdout.strip() else p.stderr[-300:])
            if p.returncode not in (0,):
                s = st(g)
                if not (s['stats']['gold'] < 50 and s['input']['kind'] == 'command'):
                    print('pray stopped'); return 2
        s = st(g)
        print('round', r, 'gold', s['stats']['gold'], 'AC', s['stats']['ac'], 'T', s['turns'])
        if (s['position']['x'], s['position']['y']) != home:
            print('not on the start square after praying', s['position']); return 2
        res, s = walk(g, to)
        if res != 'ok':
            print('to pile:', res); return 2
        if s['stats']['gold'] <= 509:
            print('pile empty? gold', s['stats']['gold']); walk(g, back); return 2
        ugame.request(g, 'send_keys', {'keys': 'd.'})
        ugame.request(g, 'send_keys', {'keys': '%d<enter>' % (s['stats']['gold'] - 450)})
        res, s = walk(g, back)
        if res != 'ok' or not 50 <= s['stats']['gold'] <= 509:
            print('back:', res, 'gold', s['stats']['gold']); return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

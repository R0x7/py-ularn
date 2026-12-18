"""Volcano/V1 sleeper sweep with `sle` (lance wielded): walk next to each sle-able visible monster and cast sle.

    python tools/d10j3_slesweep.py GAME [N] [MAXPATH] [--names a,b] [--box X0,Y0,X1,Y1] [--exclude X0,Y0,X1,Y1]

With the lance of death wielded, sle smashes the target rnd(3)+1 times for 10,000 with no to-hit roll,
so any non-immune sleeper dies for 1 SP (a fizzle just costs a turn; it is retried). Immune monsters
(spirit naga, platinum/silver dragon, demons, xorn, ...) are skipped and treated as walls.
Each round: pick the nearest visible sle-able monster (optionally only --names / inside --box) whose
ustep path (over known squares, monsters as walls) to a free adjacent square is <= MAXPATH (default 30);
walk there with tools/ustep.py walk (one key per call; it stops on any surprise); cast sle at it.
HARD STOPS (exit 2): ustep walk stopping early, HP loss, any 'demon'/'tickles'/'missed the' message,
an unseen attacker, a prompt left open, stealth under 40, SP 0. Uses only get_state/send_keys/cast.
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
K = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}
IMMUNE = {"floating eye", "zombie", "gelatinous cube", "violet fungus", "wraith", "xorn", "poltergeist",
          "disenchantress", "yellow mold", "water lord", "spirit naga", "silver dragon", "platinum dragon",
          "demon prince", "God of Hellfire", "lemming"}


def st(g):
    t = ugame.request(g, 'get_state', {})['text']
    return json.loads(t[t.index('{'):])


def path(g, x, y):
    o = subprocess.run([sys.executable, os.path.join(HERE, 'ustep.py'), 'path', g, str(x), str(y)],
                       capture_output=True, text=True).stdout.strip()
    return None if (not o or 'no' in o) else o.split()[-1]


def main(a):
    g = a[0]
    n = int(a[1]) if len(a) > 1 and a[1].isdigit() else 20
    maxp = int(a[2]) if len(a) > 2 and a[2].isdigit() else 30
    names = set(a[a.index('--names') + 1].split(',')) if '--names' in a else None
    box = [int(v) for v in a[a.index('--box') + 1].split(',')] if '--box' in a else None
    exb = [int(v) for v in a[a.index('--exclude') + 1].split(',')] if '--exclude' in a else None
    s = st(g)
    for _ in range(n):
        hp = s['stats']['hp']
        stl = (s.get('effect_turns') or {}).get('Stealth', 0)
        if s['level_index'] > 15 or True:
            if stl != 'permanent' and (not stl or stl < 40):
                print('stealth low', stl); return 2
        if s['stats']['spells'] < 1:
            print('SP 0'); return 2
        if s['input']['kind'] != 'command':
            print('prompt', s['messages'][-2:]); return 2
        if any(not x.get('seen', True) and x.get('turns_ago', 9) <= 1 for x in s.get('attacked_by', [])):
            print('unseen attacker', s['attacked_by']); return 2
        px, py = s['position']['x'], s['position']['y']
        occ = {(m['x'], m['y']) for m in s['monsters']}
        cands = []
        for m in s['monsters']:
            if m['name'] in IMMUNE or 'demon' in m['name']:
                continue
            if names and m['name'] not in names:
                continue
            if box and not (box[0] <= m['x'] <= box[2] and box[1] <= m['y'] <= box[3]):
                continue
            if exb and (exb[0] <= m['x'] <= exb[2] and exb[1] <= m['y'] <= exb[3]):
                continue
            if max(abs(m['x'] - px), abs(m['y'] - py)) == 1:
                cands.append((0, m, ''))
                continue
            best = None
            for (dx, dy) in K:
                q = (m['x'] + dx, m['y'] + dy)
                if not (0 <= q[0] < 67 and 0 <= q[1] < 17) or q in occ:
                    continue
                if s['map'][q[1]][q[0]] in '# ':
                    continue
                p = path(g, *q)
                if p and len(p) <= maxp and (best is None or len(p) < len(best)):
                    best = p
            if best:
                cands.append((len(best), m, best))
        if not cands:
            print('no target'); return 0
        cands.sort(key=lambda c: c[0])
        _, m, keys = cands[0]
        if keys:
            o = subprocess.run([sys.executable, os.path.join(HERE, 'ustep.py'), 'walk', g, keys],
                               capture_output=True, text=True).stdout
            s = st(g)
            ans = s['input'].get('answers', []) if s['input']['kind'] != 'command' else []
            if 'i' in ans and 't' in ans and 'p' not in ans and s['stats']['hp'] >= hp:
                ugame.request(g, 'send_keys', {'keys': 'i'})  # item on the route: ignore, re-plan
                s = st(g)
                continue
            if (s['position']['x'], s['position']['y']) == (px, py) or 'done' not in o:
                print('walk stopped:', o.strip().split('\n')[-2:]); return 2
            if s['stats']['hp'] < hp:
                print('HP loss on walk'); return 2
        px, py = s['position']['x'], s['position']['y']
        d = K.get((m['x'] - px, m['y'] - py))
        if not d:
            print('not adjacent after walk', m); return 2
        for _try in range(4):
            # attack_ok: at low HP the bridge guard reads the 'l' in "sle" (and an 'l'
            # direction) as a melee move and refuses the keys (V1, HP 39).
            o = ugame.request(g, 'send_keys', {'keys': 'csle', 'attack_ok': True})['text']
            if 'REFUSED' in o:
                print('cast refused:', o[:160]); return 2
            if (st(g).get('input') or {}).get('answers') == list('hjklyubn'):
                o = ugame.request(g, 'send_keys', {'keys': d, 'attack_ok': True})['text']
            s = st(g)
            msg = ' '.join(s['messages'][-3:])
            if "didn't work" not in o:
                break
        if s['input']['kind'] != 'command' and 'i' in s['input'].get('answers', []) and 't' in s['input'].get('answers', []):
            ugame.request(g, 'send_keys', {'keys': 'i'}); s = st(g)
        print(m['name'], m['x'], m['y'], '->', msg[-70:], 'CL', s['stats']['level'], 'HP', s['stats']['hp'], s['stats']['hp_max'])
        if any(w in msg for w in ('demon', 'tickles', 'missed the')):
            print('DEMON SIGN'); return 2
        if s['stats']['hp'] < hp:
            print('HP loss'); return 2
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

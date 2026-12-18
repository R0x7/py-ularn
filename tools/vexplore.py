"""Explore a level under (permanent) stealth with the lance, killing only what blocks you.

    python tools/vexplore.py GAME [ROUNDS] [--until TARGET]

Each round: if a visible non-demon monster is adjacent, strike it once with its
direction key (the lance kills any non-demon); otherwise call explore (max 80 steps,
ignore_monsters so sleepers do not stop it every step; `until` stops when TARGET,
e.g. "staircase", is known).
HARD STOPS (exit 2): the ugame.py unseen-monster lock, any 'demon'/'tickles'/'missed the'
message for a monster the map does not show, an unseen attacker in attacked_by,
HP below 70% (env VEXPLORE_MIN_HP=0.5 to change), a prompt left open, a level change, or (in the
volcano) Stealth under 40 turns (env VEXPLORE_MIN_STEALTH). Then act yourself
(hold monsters / teleport), do not re-run.
On no_path behind visible sleepers it lances the nearest one (tools/lance_sweep.py).
Stops (exit 0) when explore reports explored/found.
Env LANCE=<slot> SLAYER=<slot>: wield the lance only for strikes on visible monsters and Slayer
again right after (so a bump into an unseen sleeping prince is a Slayer hit, not a lance 'tickle').
Env STOP_ON=pit,trap door: stop (exit 0) as soon as an object whose name contains one of these is known.
"""
import json
import subprocess
import os
import sys

sys.path.insert(0, '/home/user/py-ularn/tools')
import ugame  # noqa: E402

G = sys.argv[1]
ROUNDS = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else 20
UNTIL = sys.argv[sys.argv.index('--until') + 1] if '--until' in sys.argv else None
KEYS = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}


def st():
    t = ugame.request(G, 'get_state', {})['text']
    return json.loads(t[t.index('{'):])


def bad(s, lvl):
    m = ' '.join(s['messages'][-4:]).lower()
    if s['dungeon_level'] != lvl:
        return 'level changed'
    if any(w in m for w in ('demon', 'tickles', 'lucifer')):
        return 'demon sign: ' + m
    if any(not a.get('seen', True) for a in s.get('attacked_by') or []):
        return 'unseen attacker'
    if s['stats']['hp'] < float(os.environ.get('VEXPLORE_MIN_HP', '0.7')) * s['stats']['hp_max']:
        return 'hp low'
    if s['input']['kind'] != 'command':
        return 'prompt open'
    # game d4g4 died on V2 with the cure: explore ran on after stealth expired and a prince woke
    left = s.get('effect_turns', {}).get('Stealth', 0)
    if str(s['dungeon_level']).startswith('V') and left != 'permanent' and int(left or 0) < int(os.environ.get('VEXPLORE_MIN_STEALTH', '40')):
        return 'stealth low (%s): renew it (read stealth) before exploring on' % left
    return None


LANCE = os.environ.get('LANCE'); SLAYER = os.environ.get('SLAYER')
STOP_ON = [w for w in os.environ.get('STOP_ON', '').split(',') if w]


def wield(slot):
    if slot:
        ugame.request(G, 'send_keys', {'keys': 'w' + slot})


s = st()
lvl = s['dungeon_level']
for i in range(ROUNDS):
    s = st()
    why = bad(s, lvl)
    if why:
        print('STOP', why); sys.exit(2)
    found = [o for o in s['objects'] if any(w in o['name'] for w in STOP_ON)]
    if found:
        print('FOUND', [(o['name'], o['x'], o['y']) for o in found]); break
    px, py = s['position']['x'], s['position']['y']
    adj = [m for m in s['monsters'] if max(abs(m['x'] - px), abs(m['y'] - py)) == 1]
    if adj:
        m = adj[0]
        wield(LANCE)
        ugame.request(G, 'send_keys', {'keys': KEYS[(m['x'] - px, m['y'] - py)]})
        wield(SLAYER)
        s2 = st()
        print('hit', m['name'], s2['messages'][-1])
        continue
    args = {'max_steps': 80, 'ignore_monsters': True}
    if UNTIL:
        args['until'] = UNTIL
    t = ugame.request(G, 'explore', args)['text']
    if 'LOCK' in t:
        print('STOP lock:', t[:300]); sys.exit(2)
    try:
        r, _ = json.JSONDecoder().raw_decode(t[t.index('{'):])
    except ValueError:
        print('STOP odd reply', t[:300]); sys.exit(2)
    print('explore', r.get('result'), [d['name'] for d in r.get('discovered', [])][:8])
    if r.get('result') == 'no_path' and r.get('blocked_by'):
        # a visible sleeper plugs the way: lance it (lance_sweep has its own demon stops)
        dist = min(b['distance'] for b in r['blocked_by'])
        wield(LANCE)
        rc = subprocess.run(['python', '/home/user/py-ularn/tools/lance_sweep.py', G, '1', str(dist + 2)]).returncode
        wield(SLAYER)
        if rc == 2:
            print('STOP lance_sweep hard stop'); sys.exit(2)
        continue
    if r.get('result') in ('explored', 'found', 'no_path'):
        break
print('done')

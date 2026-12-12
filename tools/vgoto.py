"""Walk to X,Y with tools/ustep.py, handling the routine interruptions.

    python tools/vgoto.py GAME X Y [--through] [--avoid X,Y ...] [--nokill]

Loops ustep.py goto. On an item prompt on the way it answers 'i' (ignore) and goes on;
when a VISIBLE non-demon monster stands on the next square it strikes it once with
its direction key (lance), unless --nokill. Stops (exit 2) on: demon/tickles/
'missed the' a monster the map does not show, HP below 70%, level change,
(env VGOTO_MIN_HP=0.5 to change the 70%), an unexpected prompt at the goal (stairs, altar... left for you), or no path.
Uses only get_state (what the player sees).
"""
import json
import os
import subprocess
import sys

sys.path.insert(0, '/home/user/py-ularn/tools')
import ugame  # noqa: E402

G, X, Y = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
rest = sys.argv[4:]
NOKILL = '--nokill' in rest
avoid = [a for a in rest if a != '--nokill']  # '--through' passes on to ustep.py: plan through visible sleepers and lance them
KEYS = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}


def st():
    t = ugame.request(G, 'get_state', {})['text']
    return json.loads(t[t.index('{'):])


s = st()
lvl = s['dungeon_level']
sys.path.insert(0, '/home/user/py-ularn/tools')
from ustep import new_messages  # noqa: E402
for i in range(40):
    before = s['messages']
    out = subprocess.run(['python', '/home/user/py-ularn/tools/ustep.py', 'goto', G, str(X), str(Y)] + avoid,
                         capture_output=True, text=True).stdout
    s = st()
    m = ' '.join(new_messages(before, s['messages'])).lower()  # only lines this step added (old demon lines are stale)
    p = (s['position']['x'], s['position']['y'])
    if s['dungeon_level'] != lvl:
        print('STOP level changed'); sys.exit(2)
    if any(w in m for w in ('demon', 'tickles', 'lucifer')) or any(not a.get('seen', True) for a in s.get('attacked_by') or []):
        print('STOP demon sign', s['messages'][-3:]); sys.exit(2)
    if s['stats']['hp'] < float(os.environ.get('VGOTO_MIN_HP', '0.7')) * s['stats']['hp_max']:
        print('STOP hp', s['stats']['hp']); sys.exit(2)
    if p == (X, Y):
        print('arrived', p, s['messages'][-1], s['input']['kind']); sys.exit(0)
    if s['input']['kind'] == 'prompt':
        if 'take it' in m or 'read it' in m or 'drink it' in m or 'ignore it?' in m and 'door' not in m:
            ugame.request(G, 'send_keys', {'keys': 'i'}); continue
        print('STOP prompt', s['messages'][-2:]); sys.exit(2)
    if 'monster is on the next square' in out and not NOKILL:
        adj = [mm for mm in s['monsters'] if max(abs(mm['x'] - p[0]), abs(mm['y'] - p[1])) == 1]
        if adj:
            mm = adj[0]
            ugame.request(G, 'send_keys', {'keys': KEYS[(mm['x'] - p[0], mm['y'] - p[1])]})
            print('hit', mm['name'], st()['messages'][-1]); continue
    print('STOP', out.strip().splitlines()[-1] if out.strip() else 'no output'); sys.exit(2)
print('STOP too many tries'); sys.exit(2)

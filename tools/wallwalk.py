"""Walk a straight-segment route through walls with walk-through-walls (wtw), recasting it as needed.

    python tools/wallwalk.py GAME X1,Y1 X2,Y2 ...    # waypoints; moves in straight/diagonal steps between them
    options: --nokill  (stop instead of striking a visible monster on the next square)
             --minwtw N (recast wtw when Wall-Walk turns left <= N before entering a wall cell; default 2)

Each step: if the next cell is a wall ('#' in get_state map) and Wall-Walk is low, cast wtw first
(two calls, the bridge's `cast` sends no direction). If a VISIBLE monster stands on the next cell,
strike it with the step key until it dies (lance), unless --nokill. Answers 'i' to item prompts.
HARD STOPS (exit 2): demon/tickles/'missed the' message for an unseen monster, an unseen attacker,
HP below 70%, unexpected prompt, a step that did not move (something unseen), level change.
Only uses what get_state shows. Meant for V5 where floor steps risk invisible trap doors.
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

G = sys.argv[1]
args = [a for a in sys.argv[2:]]
NOKILL = '--nokill' in args
MINW = 2
if '--minwtw' in args:
    MINW = int(args[args.index('--minwtw') + 1]); args.remove(str(MINW))
pts = [tuple(map(int, a.split(','))) for a in args if ',' in a]
KEY = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}


def call(tool, a=None):
    return ugame.request(G, tool, a or {}).get('text', '')


def st():
    t = call('get_state'); return json.loads(t[t.find('{'):])


def stop(msg):
    print('STOP', msg); sys.exit(2)


def check(s, lvl):
    m = ' '.join(s['messages'][-3:])
    if 'demon' in m or 'tickles' in m or 'Lucifer' in m:
        stop('demon sign: ' + m)
    if any(not a.get('seen', True) and a.get('turns_ago', 9) <= 1 for a in s.get('attacked_by', [])):
        stop('unseen attacker')
    if s['stats']['hp'] < 0.7 * s['stats']['hp_max']:
        stop('hp low')
    if s['dungeon_level'] != lvl:
        stop('level changed')


s = st(); lvl = s['dungeon_level']
for tx, ty in pts:
    while True:
        s = st()
        if s['input'].get('kind') != 'command':
            ans = s['input'].get('answers', [])
            if 'i' in ans and 't' in ans and 'p' not in ans:
                call('send_keys', {'keys': 'i'}); continue
            stop('prompt ' + str(s['messages'][-2:]))
        x, y = s['position']['x'], s['position']['y']
        if (x, y) == (tx, ty):
            break
        dx = (tx > x) - (tx < x); dy = (ty > y) - (ty < y)
        nx, ny = x + dx, y + dy
        mon = [m for m in s['monsters'] if (m['x'], m['y']) == (nx, ny)]
        if mon:
            if NOKILL:
                stop('monster on next square ' + mon[0]['name'])
            call('send_keys', {'keys': KEY[(dx, dy)]}); s2 = st(); check(s2, lvl)
            print('strike', mon[0]['name'], s2['messages'][-1]); continue
        wall = s['map'][ny][nx] == '#'
        if wall:
            w = s.get('effect_turns', {}).get('Wall-Walk', 0)
            if not isinstance(w, int) or w <= MINW:
                if w == 'permanent':
                    pass
                else:
                    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ugame.py'), 'cast', G, 'wtw'], capture_output=True)
                    s = st()
                    w = s.get('effect_turns', {}).get('Wall-Walk', 0)
                    if not w:
                        stop('wtw cast failed')
        call('send_keys', {'keys': KEY[(dx, dy)]})
        s2 = st(); check(s2, lvl)
        if (s2['position']['x'], s2['position']['y']) == (x, y) and s2['input'].get('kind') == 'command':
            stop('did not move (unseen monster?) ' + str(s2['messages'][-2:]))
        print('at', s2['position']['x'], s2['position']['y'], 'HP', s2['stats']['hp'], 'wtw', s2.get('effect_turns', {}).get('Wall-Walk'))
print('arrived')

"""Climb out of the volcano with the innate teleport (Z, CL10+) while walk-through-walls is running.

    python tools/zclimb.py GAME [STOP_LEVELS] [MAXZ]     # e.g. STOP_LEVELS=V2,V1,H (default), MAXZ=400

Volcano Z goes to level-1 .. level+2 (capped at V5) with equal odds, from V1 level-1 is town.
With Wall-Walk active the 2% "trapped in solid rock" death cannot happen, and you always land on an
empty square (never on a trap door), so with a permanent hold (cast permanence over hold monsters)
this is a safe way off V3-V5 when their up stairs are unknown (expected ~44 presses from V4 to V2).
Stops when the level is in STOP_LEVELS, or at once on: HP drop, a prompt, Wall-Walk not running,
Hold Monst not running, or any demon/attack message. Reads only get_state.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

G = sys.argv[1]
STOP = (sys.argv[2] if len(sys.argv) > 2 else 'V2,V1,H').split(',')
MAXZ = int(sys.argv[3]) if len(sys.argv) > 3 else 400


def st():
    t = ugame.request(G, 'get_state', {})['text']; return json.loads(t[t.find('{'):])


s = st()
for i in range(MAXZ):
    lvl = str(s['dungeon_level'])
    if lvl in STOP:
        print('reached', lvl, 'after', i, 'Z'); break
    eff = s.get('effect_turns', {})
    if not eff.get('Wall-Walk') or not eff.get('Hold Monst'):
        print('STOP wtw/hold not running', eff); sys.exit(2)
    if s['input'].get('kind') != 'command':
        print('STOP prompt', s['messages'][-2:]); sys.exit(2)
    hp = s['stats']['hp']
    ugame.request(G, 'send_keys', {'keys': 'Z'})
    s = st()
    m = ' '.join(s['messages'][-2:])
    if s['stats']['hp'] < hp or 'demon' in m or 'hits' in m or 'hit you' in m:
        print('STOP', s['stats']['hp'], m); sys.exit(2)
    print(i, s['dungeon_level'], s['position'])
else:
    print('maxz')

"""Ride the innate teleport (Z, CL10+) under walk-through-walls until a target volcano level.

    python tools/d7g1_zdown.py GAME TARGETS [MAXZ] [MIN_STEALTH]   # e.g. TARGETS=V5 or V2,V1,H

Before each Z it (re)casts wtw when Wall-Walk has < 2 turns left (with Wall-Walk running a
teleport cannot kill in rock and always lands on an empty square), and it stops at once on:
an HP drop, a prompt, a demon/attack message, a failed wtw cast, Stealth below MIN_STEALTH
(default 40), or reaching a level in TARGETS. Unlike zclimb.py it does not need Hold running
(for the way down, or a climb where Lucifer is left far behind). Reads only get_state.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

G = sys.argv[1]
TARGETS = sys.argv[2].split(',')
MAXZ = int(sys.argv[3]) if len(sys.argv) > 3 else 60
MINST = int(sys.argv[4]) if len(sys.argv) > 4 else 40


def st():
    t = ugame.request(G, 'get_state', {})['text']
    return json.loads(t[t.find('{'):])


s = st()
for i in range(MAXZ):
    lvl = str(s['dungeon_level'])
    if lvl in TARGETS:
        print('reached', lvl, s['position'], 'after', i, 'Z'); sys.exit(0)
    eff = s.get('effect_turns', {})
    if s['input'].get('kind') != 'command':
        print('STOP prompt', s['messages'][-2:]); sys.exit(2)
    if not isinstance(eff.get('Stealth'), str) and (eff.get('Stealth') or 0) < MINST:
        print('STOP stealth low', eff); sys.exit(2)
    if (eff.get('Wall-Walk') or 0) < 2:
        ugame.cast(G, 'wtw')
        s = st()
        if (s.get('effect_turns', {}).get('Wall-Walk') or 0) < 2:
            print('STOP wtw cast failed', s['messages'][-2:], s['stats']['spells']); sys.exit(2)
    hp = s['stats']['hp']
    ugame.request(G, 'send_keys', {'keys': 'Z'})
    s = st()
    m = ' '.join(s['messages'][-3:])
    print(i, s['dungeon_level'], s['position'], 'HP', s['stats']['hp'], 'wtw', s['effect_turns'].get('Wall-Walk'))
    if s['stats']['hp'] < hp or 'demon' in m or 'hits' in m or 'hit you' in m or 'Lucifer' in m:
        print('STOP', s['stats']['hp'], m); sys.exit(2)
print('MAXZ reached', s['dungeon_level'])

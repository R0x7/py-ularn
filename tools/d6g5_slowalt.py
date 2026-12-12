"""Slow-monster alternation: melee a FL_SLOW monster (hobgoblin, troglodyte, ice lizard, metamorph) without taking blows.

    python tools/d6g5_slowalt.py GAME MONSTER_NAME BACKKEY ATTACKKEY N

Slow monsters act only when the game turn is even (monster.movemt: gtime & 1). So swing (ATTACKKEY,
the direction of the monster) on actions whose resulting turn is odd, and step one square away
(BACKKEY) on actions whose resulting turn is even: the monster spends its move following you and
never attacks. Needs a straight run of free squares behind you (one square per two turns), and the
back step must leave you 2+ squares from the monster (a diagonal step that stays adjacent costs a blow).
Stops on any HP drop, a prompt, the monster gone, or the monster not adjacent on an attack turn.
d6 seed 8005 killed a troglodyte and a hobgoblin this way at CL2-3 with no damage. Only get_state/send_keys.
"""
import sys, json
sys.path.insert(0, '/home/user/py-ularn/tools'); import ugame
name, mon, back, att, N = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5])
def st():
    t = ugame.request(name, 'get_state', {})['text']; return json.loads(t[t.index('{'):])
s = st(); hp = s['stats']['hp']
for i in range(N):
    ms = [m for m in s['monsters'] if m['name'] == mon]
    if not ms: print('gone'); break
    m = ms[0]
    T = s['turns']
    if (T + 1) % 2 == 1:   # next result odd -> monster idle
        if m['distance'] != 1: print('not adjacent on odd', m); break
        ugame.request(name, 'send_keys', {'keys': att})
    else:
        ugame.request(name, 'send_keys', {'keys': back})
    s = st()
    if s['stats']['hp'] < hp: print('HP drop', s['stats']['hp']); break
    if s['input']['kind'] != 'command': print('prompt'); break
    print(s['turns'], s['position'], [(x['name'], x['x'], x['y']) for x in s['monsters']], s['messages'][-1:])

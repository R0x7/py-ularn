"""Cast magic missile (mle) at a named monster in a straight line until it dies.

    python tools/d11g4_mle.py GAME NAME MINHP

Each round: answers a pending take/ignore item prompt with 'i' (standing on an item
re-raises it every turn and swallows the spell keys), then sends c,m,l,e + direction.
Stops when NAME is gone, is not in a straight line, SP is 0 or HP < MINHP.
At d11 mle loses ~8 damage per square travelled, so only cast when adjacent
(CL7: 10-25 a hit; two casts killed a 25-HP zombie). Only uses get_state/send_keys.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

D = {(-1, -1): 'y', (0, -1): 'k', (1, -1): 'u', (-1, 0): 'h', (1, 0): 'l',
     (-1, 1): 'b', (0, 1): 'j', (1, 1): 'n'}


def sg(a):
    return (a > 0) - (a < 0)


def main():
    g, name, mh = sys.argv[1], sys.argv[2], int(sys.argv[3])
    st = lambda: json.loads(ugame.request(g, 'get_state', {})['text'])  # noqa: E731
    for _ in range(10):
        s = st()
        if s['input']['kind'] != 'command':
            ugame.request(g, 'send_keys', {'keys': 'i'})
            s = st()
        x, y = s['position']['x'], s['position']['y']
        t = [m for m in s['monsters'] if m['name'] == name]
        if not t:
            print('gone'); return
        dx, dy = t[0]['x'] - x, t[0]['y'] - y
        if not (dx == 0 or dy == 0 or abs(dx) == abs(dy)):
            print('not aligned', dx, dy); return
        if s['stats']['hp'] < mh or s['stats']['spells'] < 1:
            print('stop: hp/sp'); return
        for k in 'cmle' + D[(sg(dx), sg(dy))]:
            ugame.request(g, 'send_keys', {'keys': k})
        s = st()
        print(s['turns'], s['stats']['hp'], s['stats']['spells'], s['messages'][-2:])


if __name__ == '__main__':
    main()

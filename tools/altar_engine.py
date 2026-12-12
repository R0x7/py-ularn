"""Altar money engine driver (follows the STRATEGY.md altar invariant).

    python tools/altar_engine.py GAME ROUNDS ITEM AX AY ADJX ADJY PILEX PILEY [WEAPON]

Stand next to the altar at ADJX,ADJY (one step from AX,AY) wielding ITEM, with a
gold pile dropped at PILEX,PILEY (4+ squares away, not routed over the altar).
Each round: up to 10 prayers of 50 gold (gold checked <= 509 and position checked
before every prayer; step off/on between prayers), then a refill from the pile
(walk there, drop all but 500, step off, walk back). It always ends OFF the altar,
so no altar prompt is left pending (a pending prompt turns a later 'd' into
'desecrate'). Monsters within 3 are fought with WEAPON (slot letter), then ITEM is
re-wielded. Stops on any odd message, prompt or failed refill.
Env ALTAR_DOORS_OK=1 passes doors_ok to travel_to (needed at max HP <= 20; only on random levels,
whose doors are not trapped).
To see the item's plus afterwards: wield something else, then ITEM again.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

G = sys.argv[1]


DOORS_OK = os.environ.get('ALTAR_DOORS_OK') == '1'  # random levels only: lets travel_to run at max HP <= 20


def call(tool, args=None):
    args = dict(args or {})
    if DOORS_OK and tool == 'travel_to':
        args['doors_ok'] = True
    r = ugame.request(G, tool, args)
    t = r.get('text', '') if isinstance(r, dict) else str(r)
    if tool == 'travel_to' and args.get('ignore_monsters') and t.startswith('REFUSED'):
        # the bridge refuses ignore_monsters without stealth below 40 max HP: walk normally
        args.pop('ignore_monsters')
        r = ugame.request(G, tool, args)
        t = r.get('text', '') if isinstance(r, dict) else str(r)
    return t


def st():
    t = call('get_state')
    return json.loads(t[t.find('{'):])


def pos(s):
    return s['position']['x'], s['position']['y']


def pray(n, a, adj):
    s = st()
    off = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}[(adj[0] - a[0], adj[1] - a[1])]
    back = {'h': 'l', 'l': 'h', 'k': 'j', 'j': 'k', 'y': 'n', 'n': 'y', 'u': 'b', 'b': 'u'}[off]
    if not 50 <= s['stats']['gold'] <= 509:
        return 'gold'
    if s['input'].get('kind') == 'command' and pos(s) != a:
        call('send_keys', {'keys': back})
    for _ in range(n):
        s = st()
        if pos(s) != a:
            return 'not on altar'
        g = s['stats']['gold']
        if s['input'].get('kind') == 'command':
            call('send_keys', {'keys': off})
            if st()['input'].get('kind') != 'command':
                return 'prompt after step off'
            call('send_keys', {'keys': back})
            s = st()
        if 'p' not in s['input'].get('answers', []):
            return 'no altar prompt'
        if not 50 <= g <= 509:  # prompt is up: a free prayer clears it without insulting anyone
            call('send_keys', {'keys': 'p'}); call('send_keys', {'keys': 'j'})
            break
        hp = s['stats']['hp']
        call('send_keys', {'keys': 'p'})
        if 'm' not in st()['input'].get('answers', []):
            return 'unexpected prompt'
        call('send_keys', {'keys': 'm'}); call('send_keys', {'keys': '50<enter>'})
        s = st(); m = ' '.join(s['messages'][-3:])
        if any(w in m for w in ('insult', 'Cheapskate', 'aggravat')):
            return 'BAD: ' + m
        if s['stats']['hp'] < hp or s['input'].get('kind') != 'command' or [x for x in s['monsters'] if x['distance'] <= 1]:  # adjacent only: dist-2 ones are often behind a wall
            break
    s = st()
    if pos(s) == a and s['input'].get('kind') == 'command':
        call('send_keys', {'keys': off})
    return 'ok' if st()['input'].get('kind') == 'command' else 'WARNING prompt pending'


def refill(pile, adj, keep=500):
    s = st()
    for _ in range(6):  # a far monster coming into view stops travel_to: go on unless one is adjacent or HP fell
        hp = s['stats']['hp']
        call('travel_to', {'x': pile[0], 'y': pile[1], 'ignore_monsters': True})
        s = st()
        if pos(s) == pile or s['stats']['hp'] < hp or [x for x in s['monsters'] if x['distance'] <= 1]:
            break
    if pos(s) != pile:
        return 'did not reach pile'
    g = s['stats']['gold']
    if g > keep:
        call('send_keys', {'keys': 'd.'}); call('send_keys', {'keys': f'{g - keep}<enter>'})
    # step off towards the altar side, so the walk back never crosses the pile again
    dirs = {'h': (-1, 0), 'l': (1, 0), 'k': (0, -1), 'j': (0, 1), 'y': (-1, -1), 'u': (1, -1), 'b': (-1, 1), 'n': (1, 1)}
    for k in sorted(dirs, key=lambda k: max(abs(pile[0] + dirs[k][0] - adj[0]), abs(pile[1] + dirs[k][1] - adj[1]))):
        call('send_keys', {'keys': k})
        if pos(st()) != pile:
            break
    call('travel_to', {'x': adj[0], 'y': adj[1], 'ignore_monsters': True})
    s = st()
    return 'ok' if pos(s) == adj and 50 <= s['stats']['gold'] <= 509 else 'refill problem (pile empty?)'


def clear(item, weapon, adj):
    s = st()
    if s['stats']['hp'] < s['stats']['hp_max'] * 0.6 or s['input'].get('kind') != 'command':
        return False
    call('send_keys', {'keys': 'w' + weapon})
    call('fight', {'reach': 3, 'min_hp': 0.5, 'max_turns': 60})
    call('travel_to', {'x': adj[0], 'y': adj[1], 'ignore_monsters': True})
    call('send_keys', {'keys': 'w' + item})
    s = st()
    return pos(s) == adj and s['input'].get('kind') == 'command'


if __name__ == '__main__':
    rounds, item = int(sys.argv[2]), sys.argv[3]
    a, adj, pile = tuple(map(int, sys.argv[4:6])), tuple(map(int, sys.argv[6:8])), tuple(map(int, sys.argv[8:10]))
    weapon = sys.argv[10] if len(sys.argv) > 10 else 'b'
    for r in range(rounds):
        if [m for m in st()['monsters'] if m['distance'] <= 3 and m['name'] != 'lemming'] and not clear(item, weapon, adj):  # never swing at lemmings: misses breed them
            print('could not clear monsters'); break
        res = pray(10, a, adj)
        s = st()
        print('round', r, res, 'gold', s['stats']['gold'], 'AC', s['stats']['ac'])
        if res not in ('ok', 'gold'):
            break
        if 50 <= s['stats']['gold'] <= 509:
            continue
        # too little gold: refill from the pile; too much (e.g. picked up on the way): drop the surplus there
        res = refill(pile, adj)
        if res != 'ok':
            print(res); break

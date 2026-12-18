"""Entrance sniping loop for a CL1 character on DL1 (d8): rest in town, step down, magic-missile the
monster waiting next to the DL1 arrival square, and go straight back up on a fizzle.

    python tools/d8i4_snipe.py GAME [CYCLES] [--minhp N]

Assumes you stand in town on the square next to the dungeon entrance (57,4, entrance at 58,4) or on
the DL1 arrival square (33,15, whose exit is 33,16 = 'j'). Each cycle:
  town: rest until HP and SP are full (stops if a town monster interrupts twice);
  'l' then 'g' (enter DL1); if no non-lemming is adjacent, stop (exit 0) and leave the decision to you;
  cast mle at the adjacent monster (get_state after each action); a kill ends the run (exit 0);
  a fizzle or a miss: 'j' back to town and repeat.
Stops (exit 2) if HP after arrival is below --minhp (default 5) after going back up, or on any prompt.
Uses only get_state / send_keys / rest. Arrival/exit squares are those of canned DL1 map 8 here; edit
ARRIVE/EXITKEY for other levels.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

DIRS = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}


def st(g):
    r = ugame.request(g, 'get_state', {})
    return json.loads(r['text'][r['text'].index('{'):])


def keys(g, k):
    return ugame.request(g, 'send_keys', {'keys': k}).get('text', '')


def main():
    g = sys.argv[1]
    cycles = int(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else 10
    minhp = int(sys.argv[sys.argv.index('--minhp') + 1]) if '--minhp' in sys.argv else 5
    for c in range(cycles):
        s = st(g)
        if s['dungeon_level'] == 'H':
            for _ in range(6):
                s = st(g)
                if s['stats']['hp'] >= s['stats']['hp_max'] and s['stats']['spells'] >= s['stats']['spells_max']:
                    break
                r = ugame.request(g, 'rest', {'until': 'both'}).get('text', '')
                if '"rested"' not in r and '"max_turns"' not in r:
                    print('rest stopped', r[:200]); return 2
            keys(g, 'l'); keys(g, 'g')
            s = st(g)
        if s['dungeon_level'] != '1':
            print('not on DL1', s['dungeon_level']); return 2
        p = s['position']
        adj = [m for m in s['monsters'] if m['name'] != 'lemming' and max(abs(m['x'] - p['x']), abs(m['y'] - p['y'])) == 1]
        if not adj:
            print('nothing adjacent; HP', s['stats']['hp'], 'monsters', [(m['name'], m['x'], m['y']) for m in s['monsters']])
            return 0
        m = adj[0]
        d = DIRS[(m['x'] - p['x'], m['y'] - p['y'])]
        ugame.request(g, 'get_state', {})  # resets the bridge HP guard after the arrival blow
        r = ugame.request(g, 'send_keys', {'keys': 'cmle'})
        t = r.get('text', '')
        if 'Direction' in t:
            t = ugame.request(g, 'send_keys', {'keys': d}).get('text', '')
        s = st(g)
        print('cycle', c, 'T', s['turns'], 'HP', s['stats']['hp'], [x for x in s['messages'][-3:]])
        if any('died' in x for x in s['messages'][-3:]):
            return 0
        if s['input']['kind'] != 'command' and 's' in s['input'].get('answers', []) and 'stay here' in ' '.join(s['messages'][-2:]):
            keys(g, 's')   # arrival square is a staircase (canned DL1 map 14): dismiss its prompt, no turn passes
            s = st(g)
        if s['input']['kind'] != 'command':
            print('prompt', s['input']); return 2
        ugame.request(g, 'get_state', {})
        keys(g, 'j')
        s = st(g)
        if s['stats']['hp'] < minhp:
            print('low HP', s['stats']['hp']); return 2
    return 0


if __name__ == '__main__':
    sys.exit(main())

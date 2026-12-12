"""Lance sleepers under stealth (V1 levelling), with a hard stop on demon signs.

    python tools/lance_sweep.py GAME [N] [MAXDIST]

Each step: if a visible monster is adjacent, attack it with its direction key until
it dies (answering 'ignore' to item prompts on your square); otherwise walk
(travel_to, ignore_monsters) next to the nearest visible monster within MAXDIST.
Wield the lance first. Walking is NOT exploring: reveal cells with explore or
enlightenment, then sweep.
HARD STOPS (exit code 2) on: 'missed the demon'/'hit the demon'/'tickles', an
attacked_by entry that the map does not show, HP below 70%, any other prompt, or
stealth under 25 turns. Env LANCE=<slot> SLAYER=<slot>: wield the lance only to strike an adjacent
visible monster and Slayer for every walk (a bump into an unseen prince is then a Slayer hit or a
harmless miss, never a lance 'tickle'). After a demon sign do not send another walk/explore/fight:
read hold monsters or cast time stop, wield Slayer, and route round it.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame

G = sys.argv[1]
N = int(sys.argv[2]) if len(sys.argv) > 2 else 30
MD = int(sys.argv[3]) if len(sys.argv) > 3 else 8
DIRS = {(-1, 0): 'h', (1, 0): 'l', (0, -1): 'k', (0, 1): 'j', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}
ITEM_PROMPTS = (['<esc>', 'i', 't'], ['<esc>', 'i', 'r', 't'], ['<esc>', 'd', 'i', 't'], ['<esc>', 'e', 'i', 't'])


def call(tool, args=None):
    r = ugame.request(G, tool, args or {})
    return r.get('text', '') if isinstance(r, dict) else str(r)


def st():
    t = call('get_state')
    return json.loads(t[t.find('{'):])


def danger(s):
    m = ' '.join(s.get('messages', [])[-4:])
    if 'demon' in m or 'tickles' in m or 'Lucifer' in m:
        return 'demon sign: ' + m
    if any(not a.get('seen', True) and a.get('turns_ago', 9) <= 1 for a in s.get('attacked_by', [])):
        return 'unseen attacker'
    if s['stats']['hp'] < s['stats']['hp_max'] * float(os.environ.get('SWEEP_MIN_HP', '0.7')):  # env SWEEP_MIN_HP=0.4 to sweep sleepers at lower HP
        return 'hp low'
    return None


BAD_OBJ = ('trap', 'pit', 'altar', 'elevator', 'teleport', 'door', 'stair', 'shaft', 'throne', 'statue', 'fountain')


def standable(s, x, y):
    """Floor, or a square holding a harmless item (cookie, gold, potion...): not a monster, wall or hazard."""
    if s['map'][y][x] == '#' or any((m['x'], m['y']) == (x, y) for m in s['monsters']):
        return False
    if s['map'][y][x] == '.':
        return True
    return any((o['x'], o['y']) == (x, y) and not any(b in o['name'] for b in BAD_OBJ) for o in s['objects'])


LANCE = os.environ.get('LANCE'); SLAYER = os.environ.get('SLAYER')


def wield(s, slot):
    """Wield inventory slot unless it is already in hand (costs a turn)."""
    if slot and not any(i.startswith(slot + ')') and 'weapon in hand' in i for i in s['inventory']):
        call('send_keys', {'keys': 'w' + slot})


def main():
    skip = set()
    for _ in range(N):
        s = st()
        if s['input'].get('kind') != 'command':
            if sorted(s['input'].get('answers', [])) in ITEM_PROMPTS:
                call('send_keys', {'keys': 'i'}); continue
            return 'prompt ' + str(s['input'])
        d = danger(s)
        if d:
            return 'STOP ' + d
        stl = s.get('effect_turns', {}).get('Stealth', 0)
        if isinstance(stl, int) and stl < 25:
            return 'stealth low'
        px, py = s['position']['x'], s['position']['y']
        adj = [m for m in s['monsters'] if max(abs(m['x'] - px), abs(m['y'] - py)) == 1 and (m['x'], m['y']) not in skip]
        if adj:
            m = adj[0]; key = DIRS[(m['x'] - px, m['y'] - py)]
            wield(s, LANCE)
            for _ in range(30):
                call('send_keys', {'keys': key})
                s = st()
                if s['input'].get('kind') != 'command' and sorted(s['input'].get('answers', [])) in ITEM_PROMPTS:
                    call('send_keys', {'keys': 'i'}); s = st()
                d = danger(s)
                if d:
                    return 'STOP ' + d
                if (s['position']['x'], s['position']['y']) != (px, py):
                    return 'STOP moved (target vanished?)'
                if not [x for x in s['monsters'] if (x['x'], x['y']) == (m['x'], m['y']) and x['name'] == m['name']]:
                    print('killed', m['name']); break
            else:
                skip.add((m['x'], m['y']))
            continue
        moved = False
        if SLAYER:
            wield(s, SLAYER); s = st()
        for m in sorted((m for m in s['monsters'] if (m['x'], m['y']) not in skip and m['distance'] <= MD), key=lambda m: m['distance']):
            for dx, dy in DIRS:
                tx, ty = m['x'] + dx, m['y'] + dy
                if 0 <= ty < len(s['map']) and 0 <= tx < len(s['map'][0]) and standable(s, tx, ty):
                    call('travel_to', {'x': tx, 'y': ty, 'ignore_monsters': True})
                    s2 = st()
                    if danger(s2):
                        return 'STOP ' + danger(s2)
                    if (s2['position']['x'], s2['position']['y']) != (px, py):
                        moved = True; break
            if moved:
                break
            skip.add((m['x'], m['y']))
        if not moved:
            return 'nothing reachable'
    return 'done'


if __name__ == '__main__':
    r = main()
    print(r)
    sys.exit(2 if r.startswith('STOP') else 0)

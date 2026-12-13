"""Melee a slow monster (hobgoblin) from the DL1 arrival square, ducking out to town on its turns.

    python tools/d11g5_exitdance.py GAME [MAXACTIONS] [--name hobgoblin] [--harmless jackal,kobold,gnome]

Stand on the DL1 arrival square (33,15; exit 33,16 below it). Slow monsters act only when an
action ends on an even turn. Each decision (T = turns now):
  - on DL1, the slow monster adjacent: T even (the action ends odd) -> swing at it;
    T odd -> take the exit 'j' to town (the even turn passes while you are away);
  - on DL1, it is not adjacent: swing at an adjacent harmless monster, else wait '.';
  - in town next to the entrance (20,14, entrance 21,14 east): T odd -> 'l' then 'g' (arrive on DL1
    at an even T, so your first action there ends odd); T even -> '.'.
Melee at CL1 d11 hits ~7% for 2, so a d11 hobgoblin (8 HP) takes ~50 swings, ~150 turns.
STOPS (exit 2): any HP loss, a prompt it does not expect, another non-harmless monster within 2,
no visible slow monster for 40 waits. Exit 0 when it is dead. Only get_state/send_keys.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402

K = {(0, -1): 'k', (0, 1): 'j', (-1, 0): 'h', (1, 0): 'l', (-1, -1): 'y', (1, -1): 'u', (-1, 1): 'b', (1, 1): 'n'}


def st(g):
    t = ugame.request(g, 'get_state', {})['text']
    return json.loads(t[t.index('{'):])


def send(g, k):
    r = ugame.request(g, 'send_keys', {'keys': k, 'attack_ok': True})
    if not r.get('ok', True):
        print('refused', r.get('text', '')[:300]); sys.exit(2)


def main(a):
    g = a[0]
    n = int(a[1]) if len(a) > 1 and a[1].isdigit() else 300
    name = a[a.index('--name') + 1] if '--name' in a else 'hobgoblin'
    harmless = (a[a.index('--harmless') + 1] if '--harmless' in a else 'jackal,kobold,gnome').split(',')
    s = st(g)
    hp = s['stats']['hp']
    xp0 = s['stats'].get('experience')
    seen_dead = False
    waits = 0
    for _ in range(n):
        s = st(g)
        if s.get('outcome'):
            print('over', s['outcome']); return 2
        if s['stats']['hp'] < hp:
            print('HP drop', hp, s['stats']['hp'], s['messages'][-3:]); return 2
        hp = s['stats']['hp']
        T = s['turns']
        x, y = s['position']['x'], s['position']['y']
        lvl = s['dungeon_level']
        if any(('%s died' % name) in m for m in s['messages'][-3:]) and not seen_dead:
            print('killed', name, 'T', T, 'XP', s['stats'].get('experience')); return 0
        if s['input']['kind'] != 'command':
            if lvl == 'H' and s['input'].get('answers') and 'g' in s['input']['answers']:
                send(g, 'g'); continue
            print('prompt', s['messages'][-2:]); return 2
        if lvl == 'H':
            if (x, y) != (20, 14):
                print('town but not at 20,14', x, y); return 2
            if any(m['distance'] <= 2 for m in s['monsters']):
                print('town monster near', s['monsters'][:3]); return 2
            send(g, 'l' if T % 2 == 1 else '.')
            continue
        if lvl != '1' or (x, y) != (33, 15):
            print('not on the arrival square', lvl, x, y); return 2
        mons = [m for m in s['monsters'] if m['name'] != 'lemming']
        slow = [m for m in mons if m['name'] == name and m['distance'] <= 1]
        for m in mons:
            if m['distance'] <= 2 and m['name'] != name and m['name'] not in harmless:
                print('other monster', m); return 2
        if slow:
            m = slow[0]
            send(g, K[(m['x'] - x, m['y'] - y)] if T % 2 == 0 else 'j')
            continue
        adj = [m for m in mons if m['distance'] <= 1 and m['name'] in harmless]
        if adj:
            m = adj[0]
            send(g, K[(m['x'] - x, m['y'] - y)])
            continue
        waits += 1
        if waits > 40:
            print('no slow monster came; T', T); return 2
        send(g, '.')
    print('max actions'); return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))

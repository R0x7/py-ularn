# RESEARCH SANDBOX ONLY: edits engine state to set scenes (never legal play, never a labs/ game).
# Run: cd /home/user/py-ularn; USER=agent PYTHONPATH=. python3 swarm/floor/experiments/preamble/preamble.py TEST [n]
# Tests: kits town arrive lucifer drug hp
import sys
sys.path.insert(0, '/home/user/py-ularn')
from tests.harness import HeadlessGame
from pyularn import header, player, dungeon, monster, itm, potion, scroll, spell, ularn_game

CLS = 'abcdefgh'
NAMES = dict(zip(CLS, 'Ogre Wizard Klingon Elf Rogue Adventurer Dwarf Rambo'.split()))
DIRS = list(zip('hjklyubn', (4, 1, 3, 2, 6, 5, 8, 7)))


def start(seed, cls='h'):
    g = HeadlessGame(seed=seed); g.send(cls)
    for k in ('\r', ' ', '\r', '\033'):
        if '@' in g.screen and 'LV:' in g.screen:
            break
        g.send(k)
    return g


def find(obj):
    return [(x, y) for x in range(67) for y in range(17) if dungeon.item[x][y] == obj]


def cheb(a, b):
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


def state():
    c = player.c
    return dict(t=player.gtime, cl=c[player.LEVEL], hs=c[player.HASTESELF], ts=c[player.TIMESTOP],
                gold=c[player.GOLD], lev=dungeon.level, under=dungeon.item[player.playerx][player.playery])


def t_kits(n):
    """Every first action a class can take without moving: does any set haste/stop, change level or give CL>2?"""
    print('== kits: start state and every non-move first action (quaff/read each kit slot, cast each known spell)')
    for cls in CLS:
        worst = dict(t=99, cl=0, hs=0, ts=0, gold=0, lev=0); kinds = set(); acts = 0; floor_objs = set()
        for s in range(1, n + 1):
            g = start(s, cls); st = state()
            assert st['t'] == 0 and st['cl'] == 1 and st['hs'] == 0 and st['ts'] == 0 and st['gold'] == 0, st
            assert st['under'] == itm.ONOTHING and dungeon.level == 0
            known = [spell.spelcode[i] for i in range(spell.SPELL_COUNT) if player.spelknow[i]]
            slots = [(chr(97 + i), player.iven[i], player.ivenarg[i]) for i in range(26) if player.iven[i] != itm.ONOTHING]
            fh = monster.fullhit(1)
            g.close()
            todo = ['q' + l for l, o, a in slots if o == itm.OPOTION] + ['r' + l for l, o, a in slots if o == itm.OSCROLL] \
                + ['c' + k for k in known]
            for a in todo:
                g = start(s, cls); g.send(a)
                if 'irection' in g.screen:
                    g.send('l')
                st = state(); acts += 1
                if st['under'] != itm.ONOTHING:
                    floor_objs.add((itm.objectname[st['under']] or str(st['under'])).strip())
                worst['t'] = min(worst['t'], st['t'])
                for k in ('cl', 'hs', 'ts', 'gold', 'lev'):
                    worst[k] = max(worst[k], st[k])
                g.close()
            kinds |= {(itm.objectname[o] or '').strip() + ('' if o not in (itm.OPOTION, itm.OSCROLL) else '#%d' % a)
                      for l, o, a in slots}
        print(' %-10s known %-10s fullhit(1)=%-3d | %d first actions: min gtime %d, max CL %d, max HASTE %d, max STOP %d,'
              ' max gold %d, max level %d | objects left under you: %s | kit: %s'
              % (NAMES[cls], ','.join(known), fh, acts, worst['t'], worst['cl'], worst['hs'], worst['ts'], worst['gold'],
                 worst['lev'], sorted(floor_objs) or '-', sorted(kinds)))


def t_town(n):
    print('== town: Chebyshev distances from the start square (best over %d seeds), and Z in town' % n)
    for cls in CLS:
        best = dict(shaft=99, post=99, store=99, ent=99); adj = 0; chain = 99
        for s in range(1, n + 1):
            g = start(s, cls); p = (player.playerx, player.playery)
            sh, po, ds, en = (find(o)[0] for o in (itm.OVOLDOWN, itm.OTRADEPOST, itm.ODNDSTORE, itm.OENTRANCE))
            for k, q in (('shaft', sh), ('post', po), ('store', ds), ('ent', en)):
                best[k] = min(best[k], cheb(p, q))
            adj += cheb(p, sh) == 1
            chain = min(chain, cheb(p, po) + cheb(po, sh))
            g.close()
        print(' %-10s shaft %d (adjacent in %d/%d) post %d store %d entrance %d | start->post->shaft min %d'
              % (NAMES[cls], best['shaft'], adj, n, best['post'], best['store'], best['ent'], chain))
    g = start(1); player.c[player.LEVEL] = 10; player.c[player.WTW] = 99999
    lv = set()
    for _ in range(200):
        g.send('Z'); lv.add(dungeon.level)
    print(' 200 Z in town (CL10 edit): levels seen', sorted(lv), 'gtime', player.gtime)
    g.close()


def t_arrive(n):
    """Z from every volcano level, and the up elevator: where they land; the arrival square never holds an object."""
    print('== arrive: %d fresh games per level (edit: CL10, walk-through-walls so no rock death, HP 5000, no monsters)' % n)

    def scene(seed, lev):
        g = start(seed); c = player.c
        c[player.LEVEL] = 10; c[player.WTW] = 10 ** 6; c[player.HP] = c[player.HPMAX] = 5000
        dungeon.newcavelevel(lev); player.positionplayer()
        for x in range(67):
            for y in range(17):
                dungeon.mitem[x][y].mon = 0
        return g

    bad = 0
    for lev in range(16, 21):
        seen = {}
        for s in range(1, n + 1):
            g = scene(s, lev); t = player.gtime; g.send('Z'); cost = player.gtime - t
            seen[dungeon.level] = seen.get(dungeon.level, 0) + 1
            bad += dungeon.item[player.playerx][player.playery] != itm.ONOTHING
            g.close()
        print(' Z from %d (cost %d) -> %s' % (lev, cost, dict(sorted(seen.items()))))
    print(' Z arrivals on a square holding an object:', bad)
    for lev in (17, 18, 19):
        seen = {}; bad = 0
        for s in range(1, n + 1):
            g = scene(s, lev)
            for k, d in DIRS:
                x, y = player.playerx + ularn_game.diroffx[d], player.playery + ularn_game.diroffy[d]
                if 0 < x < 66 and 0 < y < 16 and dungeon.item[x][y] == itm.ONOTHING:
                    dungeon.item[x][y] = itm.OELEVATORUP; break
            t = player.gtime; g.send(k); cost = player.gtime - t
            seen[dungeon.level] = seen.get(dungeon.level, 0) + 1
            bad += dungeon.item[player.playerx][player.playery] != itm.ONOTHING
            g.close()
        print(' up elevator from %d (step cost %d) -> %s, arrival on an object %d' % (lev, cost, dict(sorted(seen.items())), bad))


def t_lucifer(n):
    """V5: Lucifer starts on the cure; adjacent he hits and stays; at distance 2 he steps next to you, cure still 2 away."""
    print('== lucifer: %d seeds (edit: player placed on V5, other monsters removed, HP 5000)' % n)
    on = adjstay = far2 = 0
    for s in range(1, n + 1):
        g = start(s); c = player.c; c[player.HP] = c[player.HPMAX] = 5000
        dungeon.newcavelevel(20)
        cure = [(x, y) for x, y in find(itm.OPOTION) if dungeon.iarg[x][y] == potion.PCUREDIANTH]
        assert len(cure) == 1, cure
        C = cure[0]; on += dungeon.mitem[C[0]][C[1]].mon == monster.LUCIFER
        for x in range(67):
            for y in range(17):
                if (x, y) != C and dungeon.mitem[x][y].mon:
                    dungeon.mitem[x][y].mon = 0
        sq1 = [(C[0] + ularn_game.diroffx[d], C[1] + ularn_game.diroffy[d]) for d in range(1, 9)]
        sq1 = [q for q in sq1 if dungeon.item[q[0]][q[1]] == itm.ONOTHING]
        if sq1:
            player.playerx, player.playery = sq1[0]; hp = c[player.HP]
            for _ in range(3):
                g.send('.')
            adjstay += dungeon.mitem[C[0]][C[1]].mon == monster.LUCIFER and c[player.HP] < hp
        c[player.HP] = 5000; c[player.HOLDMONST] = 0
        sq2 = [(C[0] + dx, C[1] + dy) for dx in range(-2, 3) for dy in range(-2, 3) if max(abs(dx), abs(dy)) == 2]
        sq2 = [q for q in sq2 if 0 < q[0] < 66 and 0 < q[1] < 16 and dungeon.item[q[0]][q[1]] == itm.ONOTHING
               and dungeon.mitem[q[0]][q[1]].mon == 0]
        if sq2:
            # put him back on the cure, player 2 away; one monster phase (a wait)
            for x in range(67):
                for y in range(17):
                    if dungeon.mitem[x][y].mon == monster.LUCIFER:
                        dungeon.mitem[x][y].mon = 0
            dungeon.mitem[C[0]][C[1]].mon = monster.LUCIFER; dungeon.hitp[C[0]][C[1]] = 32767
            dungeon.stealth[C[0]][C[1]] |= dungeon.STEALTH_AWAKE
            player.playerx, player.playery = sq2[0]; g.send('.')
            L = [(x, y) for x in range(67) for y in range(17) if dungeon.mitem[x][y].mon == monster.LUCIFER][0]
            P = (player.playerx, player.playery)
            far2 += L != C and cheb(P, L) == 1 and cheb(P, C) == 2
        g.close()
    print(' Lucifer on the cure at creation: %d/%d | adjacent: hits and stays on the cure %d | from 2 away: he steps'
          ' off, next to you, cure still 2 away %d' % (on, n, adjstay, far2))


def t_drug(n):
    """The pad sells speed to the pack; it works only from the floor, after a drop and a turn that stays."""
    print('== drug (edit: a pad next to a V1 landing, 1000 gold)')
    for variant in ('stay', 'step'):
        g = start(n); c = player.c; c[player.HP] = c[player.HPMAX] = 5000; c[player.GOLD] = 1000
        dungeon.newcavelevel(16); player.positionplayer()
        for x in range(67):
            for y in range(17):
                dungeon.mitem[x][y].mon = 0
        free = [(k, d) for k, d in DIRS if dungeon.item[player.playerx + ularn_game.diroffx[d]][player.playery + ularn_game.diroffy[d]] == itm.ONOTHING]
        (k1, d1), (k2, d2) = free[0], free[1]
        back = {'h': 'l', 'l': 'h', 'j': 'k', 'k': 'j', 'y': 'n', 'n': 'y', 'u': 'b', 'b': 'u'}
        px, py = player.playerx + ularn_game.diroffx[d1], player.playery + ularn_game.diroffy[d1]
        dungeon.item[px][py] = itm.OPAD
        t0 = player.gtime; g.send(k1); pad = 'McDope' in g.screen
        g.send('ca\033')
        slot = [i for i in range(26) if player.iven[i] == itm.OSPEED]
        t1 = player.gtime
        g.send(back[k1]); t2 = player.gtime
        g.send('d' + chr(97 + slot[0])); t3 = player.gtime
        g.send('.' if variant == 'stay' else k2)
        prompt = 'snort' in g.screen
        if prompt:
            g.send('s')
        print(' %s: step onto pad %d (shop %s), buy %d, speed in pack %s, step off %d, drop %d, then %s -> snort prompt %s,'
              ' HASTESELF %d; pad step to haste: %d turns'
              % (variant, t1 - t0, pad, t1 - t1, bool(slot), t2 - t1, t3 - t2, variant, prompt,
                 c[player.HASTESELF], player.gtime - t0))
        g.close()


def t_hp(n):
    """Rambo's HP after one platinum-dragon kill (25,000 exp) against Lucifer's smallest hit."""
    print('== hp: %d Rambo starts given 25,000 exp' % n)
    best = 0
    for s in range(1, n + 1):
        g = start(s); player.raiseexperience(25000)
        best = max(best, player.c[player.HPMAX]); cl = player.c[player.LEVEL]; g.close()
    m = monster.monster[monster.LUCIFER]
    print(' CL %d, max HPMAX %d; Lucifer damage field %d level %d -> smallest hit %d before AC'
          % (cl, best, m.damage, m.level, m.damage + 1 + m.level))


if __name__ == '__main__':
    w = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    {'kits': t_kits, 'town': t_town, 'arrive': t_arrive, 'lucifer': t_lucifer, 'drug': t_drug, 'hp': t_hp}[w](n)

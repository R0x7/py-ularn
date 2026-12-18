# RESEARCH SANDBOX ONLY (calls the generator, reads and edits engine state): never part of a counted game.
# 1. DL1 entry square occupied?  2. what a treasure room holds  3. volcano lairs  4. re-entry adds monsters, stairs cost
# 5. sleep flags are per square and not saved with the level
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
os.environ.setdefault('USER', 'agent')
from tests.harness import HeadlessGame
from pyularn import dungeon, player, itm, monster, header
g = HeadlessGame(seed=11); g.send('e')
for k in ('\r', ' ', '\r', '\033'):
    if '@' in g.screen and 'LV:' in g.screen: break
    g.send(k)
X, Y = range(67), range(17)
def gen(lv):
    dungeon.beenhere[lv] = 0; dungeon.level = lv
    player.playerx, player.playery = header.rnd(65), header.rnd(15)
    dungeon.newcavelevel(lv)
def mons(): return [(x, y) for x in X for y in Y if dungeon.mitem[x][y].mon]
# 1
occ = mon = 0
for _ in range(2000):
    gen(1); occ += dungeon.item[33][15] != itm.ONOTHING; mon += dungeon.mitem[33][15].mon != 0
print('DL1 entry square (33,15): object on it %.1f%%, monster on it %.1f%%' % (occ / 20, mon / 20))
# 2
real = dungeon.troom; rooms = []
def troom(lv, xs, ys, tx, ty, glyph):
    real(lv, xs, ys, tx, ty, glyph)
    inside = [(x, y) for x in range(tx + 1, tx + xs - 1) for y in range(ty + 1, ty + ys - 1)]
    rooms.append((xs, ys, sum(dungeon.item[x][y] != itm.ONOTHING for x, y in inside), sum(dungeon.mitem[x][y].mon != 0 for x, y in inside),
                  sum(dungeon.item[x][y] == itm.OBOOK for x, y in inside)))
dungeon.troom = troom
for lv in (5, 16):
    rooms.clear()
    for _ in range(600): gen(lv)
    n = len(rooms)
    print('level %d: %d treasure rooms in 600 mazes+canned; per room: items %.1f (max %d), monsters %.1f (max %d), books %.2f' % (
        lv, n, sum(r[2] for r in rooms) / n, max(r[2] for r in rooms), sum(r[3] for r in rooms) / n, max(r[3] for r in rooms), sum(r[4] for r in rooms) / n))
dungeon.troom = real
# 3 exp of the volcano / deep sleeper pool
pool = [monster.monster[i] for i in range(48, 57)]
print('level-12 pool (lairs, "." squares): mean exp %.0f, mean gold %.0f' % (sum(m.experience for m in pool) / 9, sum(m.gold for m in pool) / 9))
# 4 re-entry: counted with real keys on a stair square (player put there by hand)
dungeon.beenhere[16] = dungeon.beenhere[17] = 0
dungeon.newcavelevel(16); dungeon.newcavelevel(17)
def stairs(it): return [(x, y) for x in X for y in Y if dungeon.item[x][y] == it][0]
dungeon.newcavelevel(16); player.playerx, player.playery = stairs(itm.OSTAIRSDOWN)
for x, y in mons(): dungeon.mitem[x][y].mon = 0          # empty V1 so nothing interferes
player.c[player.HOLDMONST] = 10000                           # nothing moves: only the counting matters
t0 = player.gtime; out = []
for i in range(3):
    g.send('.'); g.send('d'); out.append(('V2', len(mons()), player.gtime - t0))
    g.send('.'); g.send('u'); out.append(('V1', len(mons()), player.gtime - t0))
print('stair bounce V1<->V2 (level, monsters there, turns since start):', out)
# 5 sleep flags
dungeon.stealth[5][5] |= dungeon.STEALTH_AWAKE
g.send('.'); g.send('d')
print('flag set on V1 square (5,5) is still set after arriving on V2 (a level seen before):', bool(dungeon.stealth[5][5] & 2))
g.close()

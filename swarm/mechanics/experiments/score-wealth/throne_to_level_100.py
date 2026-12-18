# LAB test (edits engine state): dead-throne sits to level 100. Teleports are undone by
# putting the player back (a real run must steer round them). HP is topped up (town monsters).
import sys
sys.path.insert(0,'tests')
from harness import HeadlessGame
from pyularn import dungeon, player, itm, scores
for seed in (5, 6):
    g = HeadlessGame(seed=seed)
    g.send("e"); g.send("\r")
    c = player.c
    tx, ty = player.playerx, player.playery
    dungeon.item[tx][ty] = itm.ODEADTHRONE
    g.send(".")
    t0 = player.gtime
    sits = tele = 0
    marks = {}
    while c[player.LEVEL] < 100 and sits < 20000:
        c[player.HP] = c[player.HPMAX]
        if "sit down" not in g.screen:
            g.send("."); continue
        g.send("s"); sits += 1
        if (player.playerx, player.playery) != (tx, ty):
            tele += 1
            player.playerx, player.playery = tx, ty
        for L in (20, 25, 50, 71, 91, 96, 98, 100):
            if c[player.LEVEL] >= L and L not in marks:
                marks[L] = (sits, c[player.EXPERIENCE])
        g.send(".")
    print("seed", seed, "sits", sits, "teleports", tele, "gtime", player.gtime - t0, "level", c[player.LEVEL],
          "exp", c[player.EXPERIENCE], "HPmax", c[player.HPMAX], "SPmax", c[player.SPELLMAX],
          "haste", c[player.HASTESELF], "score(win)", scores.calc_score(1))
    print("  (sits, exp) on reaching level:", marks)
    g.close()

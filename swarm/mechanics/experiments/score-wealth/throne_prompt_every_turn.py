# LAB test (edits engine state: not legal in real runs) - does the object prompt come back every turn?
import sys
sys.path.insert(0,'tests')
from harness import HeadlessGame
from pyularn import dungeon, player, itm
g = HeadlessGame(seed=7)
g.send("e"); g.send("\r")
c = player.c
# dead throne under the player
dungeon.item[player.playerx][player.playery] = itm.ODEADTHRONE
t0 = player.gtime
g.send(".")           # one wait -> loop top -> lookforobject
print("after wait, prompt?:", "sit down" in g.screen, "gtime", player.gtime - t0)
n = 0; raises = 0; lv0 = c[player.LEVEL]
pos = (player.playerx, player.playery, dungeon.level)
sits = 0
while sits < 300 and (player.playerx, player.playery, dungeon.level) == pos:
    if "sit down" in g.screen.splitlines()[-1] or "sit down" in g.screen:
        g.send("s"); sits += 1     # answer prompt: no time passes for the answer itself
        if (player.playerx, player.playery, dungeon.level) != pos: break
        g.send(".")
    else:
        g.send(".")
print("sits", sits, "level", lv0, "->", c[player.LEVEL], "exp", c[player.EXPERIENCE], "gtime used", player.gtime - t0, "moved:", (player.playerx, player.playery, dungeon.level) != pos)
g.close()

import sys, os
sys.path.insert(0, "/home/user/py-ularn"); sys.path.insert(0, "/home/user/py-ularn/swarm/tools")
os.environ["USER"] = "agent"
from rngprobe import Probe
from pyularn.mcp_server import parse_keys

def run(p, keys, show=True):
    out = []
    for k in parse_keys(keys):
        d, t, msg = p.step(k)
        out.append((k, d, t, msg))
        if show: print("   %-7r draws %2d turns %d | %s" % (k, d, t, msg[:75]))
    return out

def mods():
    from pyularn import player, dungeon, itm, monster, scroll, potion, spell
    return player, dungeon, itm, monster, scroll, potion, spell

print("E0 start draws per class, seed 42 & -42 screen equal")
for cls in "abcdefgh":
    p = Probe(42, cls); s1 = p.game.screen; d1 = p.start_draws; p.close()
    p = Probe(-42, cls); s2 = p.game.screen; p.close()
    print("  class", cls, d1, "neg seed same:", s1 == s2)

print("E1 quiet turns in town: 60 rests")
p = Probe(42)
player, dungeon, itm, monster, scroll, potion, spell = mods()
o = run(p, "." * 79, show=False)
print("  draws over 79 rests:", sum(x[1] for x in o), "turns", sum(x[2] for x in o), "rmst", monster.rmst, "gtime", player.gtime)
o = run(p, "..")
print("  monsters in town after tick:", sum(1 for x in range(67) for y in range(17) if dungeon.mitem[x][y].mon))
p.close()

print("E2 confused bump at town edge / level 1 and level 30")
p = Probe(42)
player, dungeon, itm, monster, scroll, potion, spell = mods()
print("  pos", player.playerx, player.playery)
player.c[player.CONFUSE] = 50
# walk to left edge deterministically by engine edit (experiment)
player.playerx = 0; player.playery = 8
o = run(p, "h" * 12)
print("  conf left", player.c[player.CONFUSE], "pos", player.playerx, player.playery)
p.close()
p = Probe(42)
player, dungeon, itm, monster, scroll, potion, spell = mods()
player.c[player.CONFUSE] = 50; player.c[player.LEVEL] = 30
player.playerx = 0; player.playery = 8
o = run(p, "h" * 30, show=False)
print("  L30: draws", [x[1] for x in o], "turns", sum(x[2] for x in o), "pos", player.playerx, player.playery, "conf", player.c[player.CONFUSE])
player.c[player.LEVEL] = 29
o = run(p, "h" * 200, show=False)
from collections import Counter
print("  L29: draw histogram", Counter(x[1] for x in o), "turns", sum(x[2] for x in o))
p.close()

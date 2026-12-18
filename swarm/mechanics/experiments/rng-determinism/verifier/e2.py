import sys, os
sys.path.insert(0, "/home/user/py-ularn"); sys.path.insert(0, "/home/user/py-ularn/swarm/tools")
sys.path.insert(0, os.path.dirname(__file__))
os.environ["USER"] = "agent"
from rngprobe import Probe
from pyularn.mcp_server import parse_keys

def run(p, keys, show=True):
    out = []
    for k in parse_keys(keys):
        d, t, msg = p.step(k)
        out.append((k, d, t, msg))
        if show: print("   %-7r draws %2d turns %d | %s" % (k, d, t, msg[:90]))
    return out

def mods():
    from pyularn import player, dungeon, itm, monster, scroll, potion, spell
    return player, dungeon, itm, monster, scroll, potion, spell

def dl1(seed=42, cls="e", diff=0):
    """Probe standing on DL1 just inside the entrance, monsters removed, quiet."""
    p = Probe(seed, cls, diff)
    player, dungeon, itm, monster, scroll, potion, spell = mods()
    for x in range(67):
        for y in range(17):
            if dungeon.item[x][y] == itm.OENTRANCE:
                player.playerx, player.playery = x, y
    run(p, ".g", show=False)
    assert dungeon.level == 1, dungeon.level
    for x in range(67):
        for y in range(17):
            dungeon.mitem[x][y].mon = 0
    return p

def clear(p):
    player, dungeon, itm, monster, scroll, potion, spell = mods()
    for x in range(67):
        for y in range(17):
            dungeon.mitem[x][y].mon = 0

if __name__ == "__main__":
    p = dl1()
    player, dungeon, itm, monster, scroll, potion, spell = mods()
    c = player.c
    print("at", player.playerx, player.playery, "level", dungeon.level, "turn", player.gtime)
    print("E3 aborted commands (Esc) and misc keys")
    for keys in ["w<esc>", "W<esc>", "r<esc>", "q<esc>", "d<esc>", "e<esc>", "c<esc>", "T", "^", "P", "C", "g", "v", "i<esc>", "<c-r>", "<space>", "Z", "cxyz<esc>", "cxyzmle", "D<esc>"]:
        print(" ", keys); 
        try: run(p, keys)
        except Exception as e: print("   ERR", e)
    p.close()

import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from e2 import *
from collections import Counter

print("E13 mimic redraw draws in ordinary play (mimic seen, held, adjacent)")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
x, y = player.playerx, player.playery
dungeon.mitem[x][y-1].mon = monster.MIMIC; dungeon.hitp[x][y-1] = 50
dungeon.stealth[x][y-1] = dungeon.STEALTH_SEEN; dungeon.know[x][y-1] = dungeon.item[x][y-1]
c[player.HOLDMONST] = 1000
player.gtime = 18
for keys in [".", ".", "<c-r>", "<c-r>", "<c-r>", "i", "<esc>", "g", ".", "<c-r>"]:
    print("  gtime before", player.gtime, end=""); run(p, keys)
# not held: mimic moving/attacking
c[player.HOLDMONST] = 0; player.gtime = 29; c[player.HP] = c[player.HPMAX] = 9999
for keys in [".", ".", "."]:
    print("  (free mimic) gtime before", player.gtime, end=""); run(p, keys)
print("  mimic first appears at makemonst level:", [i+1 for i, m in enumerate(monster.monstlevel) if m >= monster.MIMIC][:1], "monstlevel", monster.monstlevel)
p.close()

print("E14 closed door: i answer")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
x, y = player.playerx, player.playery
print("  start", x, y, "north item", dungeon.item[x][y-1])
dungeon.item[x][y-1] = itm.OCLOSEDDOOR; dungeon.iarg[x][y-1] = 0
run(p, "kikokoko")
print("  pos", player.playerx, player.playery)
p.close()

print("E15 pit standing draws")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
dungeon.item[player.playerx][player.playery] = itm.OPIT
cnt = Counter()
c[player.HP] = c[player.HPMAX] = 9999
for i in range(300):
    lv = dungeon.level
    if lv != 1: break
    o = run(p, ".", show=False); cnt[o[-1][1] if dungeon.level == lv else "fell"] += 1
print("  ", dict(cnt), "DEX", c[player.DEXTERITY], "weight", player.packweight())
p.close()

print("E16 gift at +9 weapon; level-up draws; lamp")
p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
dungeon.item[player.playerx][player.playery] = itm.OALTAR
c[player.GOLD] = 400
w = c[player.WIELD]; print("  wield", w, player.iven[w], player.ivenarg[w])
player.ivenarg[w] = 9
cnt = Counter()
for i in range(400):
    c[player.GOLD] = 400; a0 = player.ivenarg[w]
    run(p, ".", show=False); o = run(p, "pm50<enter>", show=False)
    cnt[(o[-1][1], player.ivenarg[w] - a0)] += 1
print("  (draws, plus gained):", sorted(cnt.items()), "final plus", player.ivenarg[w])
p.close()

p = dl1(); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
d = p.draws; player.raiselevel(); print("  raiselevel draws", p.draws - d, "level", c[player.LEVEL])
dungeon.item[player.playerx][player.playery] = itm.OBRASSLAMP
cnt = Counter(); c[player.HP] = c[player.HPMAX] = 10**9
for i in range(500):
    dungeon.item[player.playerx][player.playery] = itm.OBRASSLAMP
    run(p, ".", show=False); o = run(p, "r", show=False)
    s = p.game.screen
    if "What spell" in s:
        cnt[("genie", o[-1][1])] += 1; run(p, "stp", show=False)
    elif "very upset" in "\n".join(s.split("\n")[-6:]): cnt[("upset", o[-1][1])] += 1
    else: cnt[("nothing", o[-1][1])] += 1
print("  lamp:", sorted(cnt.items()), "knows stp", player.spelknow[spell.SPELL_STP] if hasattr(spell, "SPELL_STP") else "?")
p.close()

print("E17 start kit per class")
for cls in "abcdefgh":
    p = Probe(42, cls); player, dungeon, itm, monster, scroll, potion, spell = mods(); c = player.c
    inv = [(itm.objectname[player.iven[i]], player.ivenarg[i]) for i in range(26) if player.iven[i] != itm.ONOTHING]
    sp = [spell.spelcode[i] for i in range(spell.SPELL_COUNT) if player.spelknow[i]]
    print("  ", cls, player.char_class.strip(), "spells", sp, "SP", c[player.SPELLS], "INT", c[player.INTELLIGENCE], [(n, scroll.scrollname[a] if "scroll" in n else potion.potionname[a] if "potion" in n else a) for n, a in inv])
    p.close()

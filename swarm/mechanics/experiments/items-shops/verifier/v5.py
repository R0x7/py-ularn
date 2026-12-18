# Sandbox: per on Haste Self, and the hammer keeping a heroism INT bonus.
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from v1 import *
g = start(9); clear_monsters()
c = player.c
c[player.LEVEL] = 12; c[player.INTELLIGENCE] = 30
player.spelknow[spell.SPELL_PER] = 1; c[player.SPELLS] = c[player.SPELLMAX] = 50
c[player.HASTESELF] = 50
g.send('c'); g.send('per')
t = player.gtime
for _ in range(40): g.send('.')
print('per on haste: HASTESELF', c[player.HASTESELF], '| 40 actions ->', player.gtime - t, 'turns |', last(g, 1))
g.close()

g = start(7); clear_monsters(); clear_pack()
c = player.c
print('hammer + heroism: INT', c[player.INTELLIGENCE], end=' ')
player.iven[0] = itm.OPOTION; player.ivenarg[0] = potion.PHEROISM
g.send('qa')
x, y = player.playerx, player.playery
dx = 1 if dungeon.item[x + 1][y] == itm.ONOTHING else -1
dungeon.item[x + dx][y] = itm.OHAMMER; dungeon.iarg[x + dx][y] = 0
g.send('l' if dx == 1 else 'h'); g.send('t')
print('-> with potion and hammer', c[player.INTELLIGENCE], end=' ')
c[player.HERO] = 2
g.send('.'); g.send('.'); g.send('.')
print('-> heroism over', c[player.INTELLIGENCE], 'HERO', c[player.HERO], end=' ')
ham = [i for i in range(26) if player.iven[i] == itm.OHAMMER][0]
g.send('d' + chr(97 + ham))
print('-> hammer dropped', c[player.INTELLIGENCE])
g.close()

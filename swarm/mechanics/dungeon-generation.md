# Dungeon and volcano level generation

Read from the source (`D` = `pyularn/dungeon.py`, other files by name, all under `pyularn/`) and measured with `swarm/tools/levelgen.py stats` (1,000-1,500 generations per level; a research sandbox that reads engine state, never part of a counted game). Levels: 0 town, 1-15 dungeon, 16-20 = V1-V5 (`D:30-34`). The map is 67 x 17, x 0-66, y 0-16; the border is always wall (`D:37-38`). `rnd(n)` = 1..n, `rund(n)` = 0..n-1. Level transitions and the cure are in `win-path.md`; steering the stream is in `rng-determinism.md`. This file does not repeat them.

**Checked by a second agent** (code read again; sandbox scripts regenerated every level 400 times and replayed seed 42). "(verified)" = the code says so; "(verified by experiment)" = also measured. What was changed is listed under Corrections at the end.

Tools (new): `python3 swarm/tools/levelgen.py maps | show N | near X Y | scout NAME | stats LEVEL | test`. `near` now prints two lines per target: straight distance, and steps + doors on foot from the landing square. `scout` is legal play (keys in, screen out, on a throw-away copy). Sandbox script: `swarm/mechanics/experiments/dungeon-generation/gen_probe.py`.

## 1. When and in what order a level is built

A level is built **once, at the action that first enters it** (`newcavelevel`, `D:1053-1120`), in this order, each step reading the shared random stream:

1. `makemaze` (`D:790-850`): canned map or maze (section 2).
2. On DL1 only: the exit square (33,16) is opened (`D:1099-1101`).
3. `makeobject` (`D:555-718`): every object (section 3).
4. `sethp(1)` (`D:721-779`): the first monsters, all asleep (section 4).
5. `positionplayer` (`player.py:830-862`): if your square holds an object, a wall or a monster, you go to the nearest square (straight distance, lowest x then y on ties) that has **no object and no monster**. **Walls and doors are ignored in "nearest"**: a fall or teleport can put you inside a closet, a treasure room or a sealed pocket. Stairs then move you onto the matching stairs (`dungeon_obj.py:417-425, 449-457, 472-480`); the dungeon entrance puts you on (33,15) with no check at all (`object.py:584-590`). (verified)

The **first draw of the build** (for stairs, the entrance and the shaft: the first draw after the key) decides the shape: `rnd(100) < 50` means maze (49%), else canned (`D:298`). On DL15 and V5 that draw is skipped and the first draw is the map number `rund(20)` (`D:293-299, 319`). (verified; measured 49-52% canned on every level 1-14 and V1-V4)

Draws between the key and the build (verified): stairs and the entrance 0; the shaft 0 (1 if you slip), and its two landing draws come **after** V1 is built (`object.py:620-623`); a teleport or elevator draws the level, x and y **before** the build (`dungeon_obj.py:512-530, 584-614`); a pit 3-5 (`dungeon_obj.py:542-568`); a trap door 1-2 (`object.py:694-713`).

## 2. The two shapes

### Maze (49% of DL1-14 and V1-V4)

- All wall, then `eat(1,1)` digs a perfect maze: corridors 1 wide on odd x / odd y, every odd-odd square open, everything joined (`D:933-973`). Rooms, highway and treasure rooms are then cut into it. (verified by experiment: one piece on 100% of 3,000 mazes; on level 5+ a treasure-room wall covers some odd-odd squares on 70% of mazes)
- `rnd(3)+3` = **4-6 rooms** (`D:818-841`). Dungeon: 5-19 wide, 2-4 high, empty. **Volcano: 2-4 x 2-4, and every square holds a sleeper of one species** (`makemonst(level)`): 4-6 lairs of 4-16 monsters, about 41 lair monsters a level after overlaps. (verified) Objects can lie under lair sleepers (`fillroom` checks only for an object).
- **One row `rnd(15)` is cleared from x=1 to x=65** (`D:843-846`): a highway across the whole level. (verified) On DL1-4 it is always whole. **On level 5+ a treasure-room box is built afterwards and cuts the highway on about 30% of mazes** (measured); the ring of floor round the box carries you past it.
- Level 5 and deeper: treasure rooms (`D:849-850, 439-457`). 5 or 6 slots, 10 columns apart, 20% each: at least one on 70% of mazes, mean 1.1. Each is a walled box 4-9 x 4-6 with a ring of floor round it and **one closed door** (may be in a corner). Inside, per second column, 2-7 times (2-5 at difficulty 3+): one `newobject(level+2)` and one `makemonst(level+2)` (`level+4` at difficulty 3+) (`D:375-436`). Measured: **about 8.3 items (max 17), 8.2 monsters (max 17), 0.9 books per room** (verified by experiment on levels 5, 13, 14, 16, 18). **V4 is the exception: its treasure rooms hold monsters only, no items** (`something` refuses level 19+2 = 21 > 20, `D:1235`; measured 0.0 items in 233 rooms).
- Never canned-style doors: the only doors on a maze are treasure-room doors. (verified by experiment: doors = treasure rooms on every maze)

### Canned (51% of DL1-14 and V1-V4; always on DL15 and V5)

One of maps 0-19 of `data/Umaps`, used as it is (never mirrored); map 20 in the file is never used (`D:319`). Glyphs (`D:343-364`):

| Glyph | Becomes |
|---|---|
| `#` | wall |
| `D` | closed door, trap code `rnd(30)` |
| `.` | **from DL11 down and in the volcano only**: a sleeper `makemonst(level+1)`. Empty floor on DL1-10 |
| `-` | on every level: an item `newobject(level+1)` (section 3) |
| `~` | on DL15 only: the Eye of Larn with a demon prince on it. Empty floor elsewhere |
| `!` | on V5 only: the cure with Lucifer on it. Empty floor elsewhere |

(Glyph table and the map table below: verified, the map table by an independent parse of `data/Umaps`.)

No treasure rooms, no highway, no lairs. Every map has (33,15) open, so DL1 always works. With every door open each map is one piece, except **map 4's sealed pocket: (36,7), (37,7), (37,8), (38,8)**. A fall or teleport aimed nearer to those squares than to any other empty square lands you inside; the ways out are another teleport, walk through walls, or digging (no digging on V3-V5). "Area" below is the number of squares you can reach from that square without opening a door: small = a closet behind doors, 400+ = it stands in the open main area.

| Map | Cure x,y (V5) | area | Eye x,y (DL15) | area | `D` | `.` | `-` |
|---|---|---|---|---|---|---|---|
| 0 | 64,9 | 15 | 62,9 | 15 | 17 | 53 | 6 |
| 1 | 57,7 | 103 | 57,8 | 103 | 3 | 59 | 10 |
| 2 | 28,13 | 16 | 34,13 | 16 | 16 | 79 | 18 |
| 3 | 32,8 | 29 | 32,9 | 29 | 8 | 76 | 12 |
| 4 | 32,14 | 26 | 32,15 | 26 | 11 | 77 | 12 |
| 5 | 3,3 | 15 | 5,3 | 15 | 10 | 34 | 9 |
| 6 | 24,7 | 13 | 34,5 | 8 | 12 | 44 | 6 |
| 7 | 5,3 | 11 | 11,6 | 14 | 8 | 62 | 7 |
| 8 | 40,4 | 9 | 30,7 | 45 | 8 | 56 | 6 |
| 9 | 48,4 | 21 | 53,5 | 15 | 5 | 53 | 3 |
| 10 | 33,9 | **553** | 51,6 | 42 | 2 | 51 | 6 |
| 11 | 50,4 | 16 | 21,12 | 20 | 6 | 50 | 8 |
| 12 | 15,6 | 61 | 16,6 | 61 | 15 | 52 | 14 |
| 13 | 44,5 | 9 | 1,15 | 44 | 10 | 43 | 11 |
| 14 | 34,5 | 8 | 24,7 | 13 | 11 | 58 | 8 |
| 15 | 5,15 | 22 | 4,15 | 22 | 10 | 73 | 9 |
| 16 | 14,13 | **450** | 41,7 | 9 | 7 | 56 | 14 |
| 17 | 26,6 | 32 | 9,6 | **474** | 5 | 55 | 3 |
| 18 | 51,6 | 42 | 13,3 | 3 | 2 | 50 | 5 |
| 19 | 52,13 | 20 | 17,3 | 76 | 20 | 72 | 9 |

**Recognising the shape.** Maze: the squares at odd x / odd y round you are all floor and corridors are 1 wide. Canned: `pyularn.kit.nav.umap(g)` (`kit/nav.py:279`) matches the squares you know against the 20 maps and returns the whole layout, doors, lairs, loot squares, cure and Eye; `levelgen.py show N` prints a map with rulers. A handful of squares away from the arrival is usually enough to leave one map.

**Doors** (`dungeon_obj.py:130-158`): an attempt opens 5 times in 11. Only a **failed** attempt fires the trap, once, then the door is safe: code 6 = Aggravate +`rnd(400)`, 7 or 8 = shock `rnd(20)`, 9 = STR -1. Canned doors are trapped 4 times in 30; **treasure-room doors 4 times in 9** (code `rnd(9)`, `D:456`). The code is fixed at creation. (verified) So a trapped door fires on 6 visits in 11 (when the first attempt fails), and Aggravate sits on 1 canned door in 30 and 1 treasure-room door in 9.

## 3. Objects (`makeobject`, `D:555-718`)

Every object is dropped by `fillroom` (`D:460-482`): a uniform random square in x 1-65, y 1-15, then a random walk (through walls) until the square is empty floor. So positions do not depend on the arrival, and two objects never share a square; an object can land inside a treasure room or behind canned doors. (verified) **Not quite uniform: the walk starts on walls too, so squares beside rock get more.** Measured on DL3, objects per 100 floor squares: maze 4.4 in the middle of open rooms (no wall neighbour) against 8.0 in corridors (5+ wall neighbours); canned 7-8 against 9.8. Look in corridors and along walls first.

| Object | Where | Count / chance |
|---|---|---|
| Stairs down | DL1-14, V1, V2 | exactly 1 (`D:578-579`) |
| Stairs up | DL2-14, V1-V5 (V1's is a dead end) | exactly 1 (`D:581-582`) |
| Shaft up | V1 | exactly 1 (`D:571-572`) |
| **Nothing to leave by** | **DL15: no stairs at all** | only a teleport leaves it |
| Elevator up / down | up: DL4-14, V2-V4; down: DL1-10, DL15, V5 | 15% per new level until one of that kind exists in the game (`D:584-596`) |
| Book (level = this level) | all | 0, 1, 2: 1/3 each (`D:599`) |
| Cookie, **altar**, statue, fountain | all | 0, 1, 2: 1/3 each, so **an altar on 2/3 of levels** (`D:600-603`) |
| Throne, mirror | all | 0 or 1: 1/2 each (`D:604-605`) |
| Pit | all | 0-2 (2/3 have one); **V3-V5: 1-3** (`D:609-611`) |
| Trap door, invisible | all | 0-1; **V3-V5: 1-2** (`D:614-616`) |
| Arrow trap; teleport trap; dart trap (all invisible) | all | 1/2; 1/3; 1/3 (`D:617-619`) |
| **Chest** (level = this level) | **DL1: exactly 1.** Others: 1/2 | (`D:621-624`) **V1 has a chest only half the time** |
| Diamond, ruby, emerald, sapphire | **DL1-15 only** | 1/2 each; value `rnd(10L+1)+10`, `rnd(6L+1)+6`, `rnd(4L+1)+4`, `rnd(3L+1)+2` (`D:626-630`) |
| Potions; scrolls; gold piles | all | 4-7; 4-8; 12-23 piles of `12*rnd(L+1)+8L+10` (`D:632-642`) |
| Bank branch | DL8 | always (`D:644-645`) |
| Dealer McDope's pad | level 4+ | 25% per new level until made (`D:647-650`) |
| Common gear, `froom(n)` = (n-1)/151 | all | spear 6, shield/long sword/flail 4, regen ring 3, splint 2, ring mail/battle axe/strength ring/extra regen 1 in 151. **Studded leather and ring of protection: never** (`froom(1)`) (`D:491-494, 652-663`) |
| Deep gear | level 4+; at difficulty 3+ only if `rnd(4)==3` (25%) | 2-handed sword 4, plate 3, **sunsword 2**, belt 2, energy ring 2 in 151 (`D:711-718`) |

(Table above: verified line by line; counts verified by experiment on all 20 levels.)

**Uniques** (`D:501-534, 669-705`), each made at most once per game (verified; measured Slayer 14% on DL10, 18% on DL15, 20-22% in the volcano, hammer 3-8%):
- Group 1, checked in this order, **at most one per level**: brass lamp, wand of wonder, orb of dragon slaying, spirit scarab, cube of undead control, device of no theft, talisman of the sphere, hand of fear, orb, elven chain. Each 7/120. A new level has one of them 45% of the time while all ten are unmade; the lamp 5.8%, the wand 5.5%. The lamp can be made again once it is used up (`object.py:404`).
- Independent rolls on every new level: sword of slashing 7/120, Bessman's hammer 7/120, vorpal blade 7/120; **Slayer on level 10+: (4+L)%**, so DL10 14%, DL15 19%, V1 20% ... V5 24%; staff of power on level 8+: (6+L)%; life preserver on level 5+: 14%.
- Slayer on at least one of V1-V5 when DL10-15 were never entered: 71%.

**`newobject(lev)`** (loot squares, treasure rooms; `D:1257-1328`): one entry of a table, uniform. Levels 0-3: 32 entries (scroll 4, potion 4, gold 4, book 4, dagger 3, leather 3, and 1 each of regen, protection, energy, dexterity, strength ring, spear, belt, ring mail, studded leather, shield); levels 4-6 add flail, chain mail, 2-handed sword (35); 7+ add plate, long sword (37). A book has level `lev`; ring plusses grow with `lev` (`D:1307-1320`). (verified) In a treasure room only, 7 times in 101 a second item follows (`something`, `D:1242`); a canned `-` square is always exactly one item (`D:364`).

**Guaranteed, whatever the stream says:**

| Level | Always there |
|---|---|
| Town | the 8 buildings, on random squares; no altar, no objects |
| DL1 | exit at (33,16), stairs down, **one chest** |
| DL2-14 | stairs up and down; DL8 also the bank branch; DL11-14 also 1-4 demon lords |
| DL15 | canned; the Eye under a demon prince; 5 demon lords; no stairs |
| V1 | shaft up, stairs down, dead-end stairs up, 1 demon prince |
| V2 | stairs up and down, 2 demon princes |
| V3, V4 | stairs up, a pit, an invisible trap door, 3 / 4 demon princes; no stairs down |
| V5 | canned; the cure under Lucifer; 5 demon princes; stairs up; a deadly pit and trap door |
| every level 1-20 | 4-7 potions, 4-8 scrolls, 12-23 gold piles |

Everything else, the altar included, is a roll. (table verified by experiment: 400 generations of every level, no exception found; altar on 61-73%)

## 4. Monsters

- `makemonst(lev)` (`monster.py:1498-1528`, table `:167`): uniform over a species window; `lev` is capped at 12, so **DL12-15 and the whole volcano share one pool**: bronze dragon, green dragon, purple worm, xvart, spirit naga, silver dragon, platinum dragon, green urchin, red dragon (1/9 each; mean 10,722 experience, 344 gold). On DL1-15 and in town any pick becomes a lemming 9% of the time.
- **New level** (`D:738-779`): `rnd(12)+2+level/2` monsters on random empty squares (10 tries each): 3-14 on DL1, 11-22 on V1, 13-24 on V5. Plus `level-10` demon lords on DL11-15, plus `level-15` **demon princes on V1-V5 (1, 2, 3, 4, 5)**, plus the map's own: lairs, `.` squares, treasure rooms, the Eye's prince, Lucifer.
- Measured totals at creation: DL1 8.5; DL5 10 canned / 19 maze; DL12 73 canned / 26 maze; V1 76 canned / 69 maze; V5 82.
- **Every re-entry of a level seen before adds `level/2 + 1` monsters** (`D:741-746`): 1 on DL1, 9 on V1 and V2, 10 on V3 and V4, 11 on V5. No new lords or princes. None in town.
- **Wanderer**: one global counter, first at action 80, then every `120 - 4*level` time-taking actions (the level you are on when it fires): 116 on DL1, 56 on V1, 40 on V5, 120 in town (`ularn.py:722-726`, `monster.py:1531-1542`). It is not reset by changing level.
- All of these start asleep and unseen on a new level (`D:728-732, 926`). (verified by experiment, treasure-room vampires and poltergeists included: `sethp(1)` wipes the flags after the map is built) **"Asleep" only means something while you have Stealth and no Aggravate**: without Stealth every monster inside the 11 x 7 window moves, sleeper or not (`monster.py:1665-1678`).
- (Section verified: pool and its 10,722 mean by the table, counts by experiment: DL1 8.3, DL5 10.4 canned / 18.3 maze, DL12 74 / 26, V1 75 / 68, V5 82; lords and princes exact.)

## 5. Saving and restoring a level

- Leaving a level stores `hitp`, `mitem` (monster and what it stole), `item`, `iarg`, `know` (`D:219-227, 976-985`). Coming back restores them, adds the re-entry monsters, removes genocided species and places you (`D:1079-1088`). Nothing moves, heals or decays while you are away.
- **Kept**: walls (dug ones too), doors and whether opened, every object and its hidden kind, what you dropped, monster positions and hit points, your map memory.
- **Not kept: the asleep/awake/seen flags** (`stealth[][]`). They live in one global array that is wiped only when a brand-new level is built. Moving a monster sets "awake" on its new square and never clears the old one (`monster.py:685`), so "awake" is a property of squares, a trail. On a level you return to, the flags are whatever the levels you just walked left behind (sandbox: a flag set on V1 was still set after arriving on a seen V2). It matters only under Stealth, when only monsters on flagged squares act (`monster.py:1665-1678`), and for which sleepers the map shows.
- **Fixed at creation**: layout, objects, potion and scroll kinds, gem values, gold, door trap codes, first monsters. **Decided later**: chest contents (opening), the spell of a book (reading), altar, throne, fountain and statue results, everything monsters do.
- Alter reality rebuilds the maze as a maze (even a canned level), keeps objects and monsters but scatters them, and wipes your map (`spell.py:1164-1237`). (verified) The new maze has the highway but no rooms and no treasure rooms; closed doors come back as loose door squares.
- Genocide re-enters the level you stand on (`spell.py:815`): it also adds the `level/2+1` re-entry monsters. (verified)
- (Section verified; the flag trail by the reader's sandbox run, repeated.)

## 6. Measured: how far things are (steps by the shortest route, 8 directions)

Arrival = (33,15) on DL1, the up stairs on DL2-14 and V2, a random square on V1 (shaft) and after a fall.

| Level, shape | To stairs down (median; 10%-90%) | To nearest altar, when there is one | Target behind a door |
|---|---|---|---|
| DL1 maze | 23; 10-43 | 21; 9-38 | 0% |
| DL1 canned | 40; 12-102 | 33; 12-88 | 55-60% |
| DL2-3 maze | 27; 8-55 | 21; 6-48 | 0% |
| DL2-3 canned | 50; 12-115 | 37; 8-100 | 56-62% |
| V1 maze | 28; 9-55 (shaft up 29) | 22; 6-54 | 5% |
| V1 canned | 53; 11-122 (shaft up 50) | 40; 10-103 | 53-64% |
| V2 maze / canned | 30 / 50 | 23 / 39 | 4% / 60% |
| V3-V4 maze / canned, to nearest pit | 20-21 / 31-34 | 23 / 38-45 | 5% / 55% |
| DL15, to the Eye | 66; 16-138 | 40 | Eye 91% |
| V5, to the cure | 55; 17-120 | 38 | cure 87% |

Share of all levels of that shape with the thing within 10 / 20 / 30 steps and no door on the way:

| | maze | canned |
|---|---|---|
| DL1 stairs down | 11 / 41 / 67% | 7 / 14 / 23% |
| DL1 altar | 11 / 33 / 54% | 5 / 13 / 20% |
| DL1 chest | 12 / 41 / 69% | 5 / 14 / 22% |
| V1 stairs down | 13 / 32 / 51% | 7 / 13 / 20% |
| V1 altar | 13 / 29 / 41% | 6 / 11 / 15% |
| V4 pit | 21 / 46 / 64% | 13 / 21 / 27% |

Exploring a whole level with the `explore` skill cost 444 turns on one DL1 (and nearly the character's life); the direct route is 20-50.

(Both tables verified by experiment: `levelgen.py stats` with another seed gave the same medians within 1-2 steps for DL1, V4 and V5. Also measured there: V4 to its up stairs 27 maze / 50 canned; V5 to its up stairs 49, behind a door 60%.)

## Exploitable for SPEED

1. **Scout, rewind, walk straight.** A level is frozen at the action that enters it. `python3 swarm/tools/levelgen.py scout NAME [--at N] [--keys 'KEYS']` plays a throw-away copy, explores with monsters ignored until done or dead, and prints the map and every object with x,y (8-13 s for a DL1; verified by experiment on seed 42). Rewind the real game to any point **after** the entering action and walk the route: 20-50 steps instead of 300-450 turns. Also learned for free in the scout branch: every invisible trap and door trap that fired there, and (by drinking and reading there) the kind of every potion and scroll on the floor.
2. **Shop for the level at its door** (method in `rng-determinism.md`, exploit 4). What to ask for, per stream position: a maze 49%; DL1 with stairs down within 10 steps about 9% (20 steps: 27%); DL1 with an altar within 10 steps 8% (20 steps: 23%); V4 with a pit within 10 steps 17%. Mazes are twice as fast as canned levels and have no doors on the way.
3. **Choose the V5 map by where you fall.** V5 is entered by pit, trap door or teleport; a fall keeps x,y. Its first draw is the map number. `levelgen.py near X Y` lists the maps whose cure is nearest. **Corrected distances** (verified by experiment over all 975 squares): the best of the 20 maps has the cure 3 squares away in a **straight line through walls** (median; 90%: 5; worst: 9), which is what counts with walk through walls. **On foot from the square you land on it is 7 steps with doors opened (median; 90%: 16; worst: 26), and 12 steps if no door may be touched (90%: 48)**; a random map is 55 on foot. The map that is nearest in a straight line is often not the nearest on foot: read the second line of `near`. One position in 20 gives a named map. Maps 10 and 16 have the cure in the open main area (no door); on the others it is in a closet of 8-103 squares. On map 10 the cure's only neighbours are `.` squares, so sleepers stand between you and it. Land 3-5 squares from Lucifer only with Stealth running (he is asleep on arrival: `D:728-732`).
4. **The same for the Eye**: DL14's down stairs put you on DL15 at their own x,y (`win-path.md`), and `near X Y` names the map with the Eye nearest (median 3 squares in a straight line; **6 steps on foot with doors opened, 90%: 16**). Map 17 has the Eye in the open. (verified)
5. **Pits and trap doors are second stairs** with a known landing: the nearest empty square to the same x,y. 2/3 of levels have a pit, 1/2 a trap door; on a maze the nearest pit is nearer than the stairs (median 19-22 against 23-30). (verified) **A pit is not a sure drop**: it acts on 81 turns in 101 and then drops you only if `rnd(70) > 9*DEX - pack weight` (else 4%), so a light pack almost never falls (`dungeon_obj.py:542-545`); a hidden trap door fires 5 times in 17 per step and always once seen (`object.py:694-698`); a carried wand of wonder stops both.
6. **On a maze, find the highway row first**: one row is open from x=1 to x=65 (cut by a treasure-room box on 30% of level 5+ mazes) and carries all east-west travel. The rest is a perfect maze (one route between two squares, apart from rooms and the highway), so a route guessed by eye dead-ends: plan with `nav.path` on scouted squares.
7. On a canned level, `nav.umap` gives the full layout after a few squares: plan with `nav.path(layout=...)` and count doors: each costs 2.2 attempts on average and 13% (canned) or 44% (treasure room) carry a trap that fires only on a failed attempt. Steer the open (5/11) when Aggravate would matter.
8. DL1 always has a chest (median 24 steps on a maze): the first thing to enchant at an altar or sell.
9. **First altar**: 2/3 on DL1, 8/9 by DL2, 26/27 by DL3; none in town. For a volcano-only game the same odds hold for V1, V2, V3.

## Exploitable for SCORE

1. **Re-entry is an unlimited monster supply.** Standing on V1's down stairs: `d`, `.`, `u`, `.` adds 9 sleepers on V2 and 9 on V1 for 2 turns (sandbox: 93, 9, 102, 18, 111, 27 monsters over three round trips, 1 turn per transit). They come from the dragon pool (mean 10,722 experience each, about 96,000 per transit), asleep, on random squares. Under Stealth with the lance each dies to one hit. No cap but floor space. (verified by experiment: the reader's sandbox run repeated, same counts; one turn per transit: `.` to raise the stair prompt, then `d` or `u`)
2. **Steer the big levels canned on maps 2, 4, 3, 15 or 19**: 79, 77, 76, 73, 72 sleepers on the `.` squares (from DL11 down and V1-V5) against about 41 in a maze's lairs, plus 9-18 loot items of `newobject(level+1)`. Map 2 on V1 is about 850,000 experience standing asleep, before the princes. One of the five: 1 position in 8; map 2 itself: 1 in 39. (verified)
3. **Books that can teach permanence need level 15+** (`rng-determinism.md`): every volcano book (0-2 a level, plus 11% of loot squares and treasure-room items), DL14 loot squares (level 15), treasure rooms on DL13, DL14 and V1-V3 (level+2; **V4's treasure rooms hold no items**). A treasure room averages 0.9 books. (verified by experiment: book levels 15 on DL13, 16 on DL14, 18 on V1, 20 on V3)
4. **Treasure rooms** (mazes, level 5+, 70% have one): about 8 items of level+2 (none on V4) and 8 monsters of level+2 behind one door. Recognise the box with a ring of floor round it.
5. **Each new level is a new roll for the uniques**: Bessman's hammer and sword of slashing 5.8% each (prices in `score-wealth.md`), Slayer 20-24% on each volcano level, a group-1 unique 45%. Visiting more levels for one step each (teleports, elevators) collects rolls; a steered entry makes one certain (Slayer on V1: 1 position in 5; Slayer and a chest: 1 in 10).
6. **Seed 42, Rogue, difficulty 0, entering DL1 before turn 80 with no draw spent: Bessman's hammer at (51,8) and a sword of slashing at (48,13)** on a maze DL1, stairs down at (59,15), chest at (62,1) (found by `levelgen.py scout`, keys only). (verified by experiment: the scout repeated, and the same level after 20 rests in town and for an Adventurer; after 60 rests, entering at turn 93, it is a different level; a Klingon gets a different level) Any class of the Rogue group gets the same level (`rng-determinism.md` section 2).
7. Gems exist only on DL1-15 and grow with depth (a DL15 diamond is worth up to 161); the volcano has none. A game that keeps the volcano-only bonus gives up every gem.
8. Corrections to STRATEGY.md: V1's chest exists on half of V1s only; at difficulty 3+ it is the five "deep gear" items that appear 1 time in 4, the uniques (Slayer, hammer, slashing) are unaffected (`D:711`); studded leather and the ring of protection are never placed by the level builder, only by loot tables.

## Traps for the unwary

- **DL15 has no stairs.** You leave by teleport only (scroll, `Z`, trap, throne): 20% DL13, 20% DL14, 60% DL15 again. Its pits and any down elevator are bottomless (`dungeon_obj.py:551-553`).
- **V5 always has 1-3 pits and 1-2 invisible trap doors, all deadly**, and a down elevator 15% of the time when none was made earlier. Canned DL15 and V5 hold about 80 monsters at creation.
- **The DL1 entry square is not checked**: 6.5% of DL1s have an object on (33,15) (measured: 9% of mazes, 2% of canned levels); 1% have a monster there. **Corrected: nothing happens on arrival.** The object acts only if you spend a turn on the square (`.`, or any command that takes time without moving); step away as your first key and it never fires (verified by experiment with an altar, a pit, stairs, a chest and an arrow trap put there). It can be a gift: stairs down or the chest on (33,15) cost one `.`.
- **Re-entry is not free.** Each return adds `level/2+1` monsters; "stepping out to reset" on V4 adds 10 dragons-pool monsters each time.
- **Knowledge survives a rewind only on the far side of the entering action.** Rewind to before it and change one draw (a swing, a cast, a wanderer tick at a different turn) and the level is a different level; so is every level below it.
- A chest's contents and a book's spell are not part of the level: a scout branch does not tell you what the real branch will get.
- Treasure-room doors are trapped 44% of the time; on 1 door in 9 a failed open (6 in 11) adds up to 400 turns of Aggravate next to 8 packed monsters.
- Objects can lie inside treasure rooms and canned closets: on canned levels the stairs are behind at least one door about 60% of the time.
- Under Stealth a sleeper standing on a square that an awake monster crossed (on this level, or on the level you came from when you arrive on a level seen before) acts as awake. A brand-new level starts with every flag cleared. (verified)
- Canned DL1-10 look rich (3-18 loot squares, double the books) but cost twice the walking and many doors.
- A maze level's wanderer and re-entry monsters land anywhere, also on the stairs' neighbours; a monster on the arrival stairs moves you to the nearest empty square instead (`dungeon_obj.py:452-457`).

## Open questions

1. Stair-bounce farm in a real game: how many of the 9 new sleepers per transit can a lance holder reach per 100 turns on a mapped V1/V2, and does the level fill up?
2. Stealth and the flag trail: does leaving a level and returning under Stealth reliably put pursuers back to sleep in play (the code says yes unless they stand on a flagged square)?
3. Does seed 42's DL1 hold an altar? The scout stopped ("no_path" after 444 turns, hp 5) with the west side unexplored; a second scout from a different first direction settles it. (The verifier's sandbox run read the engine and is not a legal source: its answer was left out on purpose.)
4. A monster on (33,15) when you enter DL1 (1%): you share its square. What happens on the first turn was not tried (the verifier's one try was not a clean test).
5. How many burner offsets are worth scouting per level at 13 s each? A cheaper legal evaluator would be the arrival screen only (`steer.py --screen`), which sees a few squares.
6. Whether picking a seed by scanning generated levels offline is allowed (same ruling as open question 1 of `rng-determinism.md`).

## Corrections (second agent)

1. **Cure and Eye "3 squares away" was a straight line through walls**, not a walk. On foot from the landing square the best of 20 maps is 7 steps (cure) or 6 (Eye) with doors opened, 90%: 16; with no door touched 12 (cure). `near` ranked by the straight line only; it now prints the walk too. Why: an independent script over every landing square.
2. **DL1 entry square**: "its prompt opens at once" was wrong. Nothing fires unless you spend a turn standing there. Why: sandbox test with five kinds of object.
3. **V4 treasure rooms hold no items** (monsters only): `something()` rejects level 21. The "DL13+ treasure rooms" source of permanence books is DL13, DL14, V1-V3 only. Why: code, and 0 items in 233 rooms.
4. **Object placement is not uniform**: corridors and wall-side squares get up to 1.8 times the objects of open-room interiors (maze). Why: measured.
5. **The 7% second item** applies to treasure rooms only, not to canned `-` squares. Why: `cannedlevel` calls `newobject` directly.
6. **The highway is cut by a treasure-room box on about 30% of level 5+ mazes** (still passable round the box). Why: measured.
7. Maze lairs hold about 41 monsters, not 45; treasure-room averages are 8.3 / 8.2 / 0.9, not 8.5 / 8.4 / 0.93 (sample noise).
8. Added: `positionplayer` ignores walls (closets, treasure rooms, map 4's sealed pocket at 36-38,7-8); the draws that come before a build for each way of entering; "asleep" matters only under Stealth; pits are not a sure drop; a door trap fires only when the first attempt fails; alter reality makes no rooms; genocide counts as a re-entry.
9. Everything else checked held: shape odds, glyph table, all 20 cure and Eye squares, object and unique odds, guaranteed contents of every level, monster counts, the re-entry supply (9 a transit on V1/V2), the stealth-flag trail, the distance tables, and the seed-42 DL1 (hammer, sword of slashing, stairs, chest).

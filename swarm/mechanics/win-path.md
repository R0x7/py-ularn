# Win path and level transitions (source-verified)

Paths are under `pyularn/`. Levels are internal numbers: 0 town, 1-15 dungeon (DBOTTOM=15), 16-20 = V1-V5 (VBOTTOM=20) (`dungeon.py:30-34`). `rnd(n)` is 1..n, `rund(n)` is 0..n-1 (`header.py:43-52`). "Sandbox" means a headless test with edited state, done for research only, never for a counted game; the scripts are in `swarm/mechanics/experiments/win-path/` and rerun with `USER=agent python3 FILE`.

Tool: `python3 swarm/tools/winpath.py odds|cure|match|test` prints the tables below, the cure square of each canned V5 map, and matches a screen dump to a canned map. `python3 swarm/tools/lure.py all|MAP|test` searches a canned V5 map for the shortest way to take the cure without Lucifer getting a swing (section 5).

Checked by a second agent. `(verified)` = re-read against the source and found right. `(verified by experiment)` = also run headless. No tag = not re-checked. What changed is listed under Corrections at the end.

## 1. What winning requires

- **The only cure** is the `!` square of the canned V5 map: `OPOTION` arg 21 with Lucifer standing on it (`dungeon.py:353-358`). Random potions never roll it (`potion.py:101-125`). V5 is always canned, map index `rund(20)` (maps 0-19; map 20 is never used) (`dungeon.py:293-299, 319`). The map is chosen when V5 is first entered, so it depends on the RNG state at that moment. (verified)
- **Win check** (`store.py:1298-1346`): step on the home square, answer `g`. If any pack slot holds potion 21: `gtime > 40000` gives death ("killed his family"), otherwise `died(DIED_WINNER)`. Nothing else is checked: no level, no kills, no Eye. (verified by experiment)
- **The home prompt does not appear while a monster stands on any of the 8 squares next to you** (`object.py:732-734`, `player.py:1232`). Step off and on again once it is gone. The dungeon entrance and the two volcano shafts have no such check. (verified by experiment: a lemming beside the home square, no prompt)
- **Time limit**: `TIMELIMIT = 40000` (`ularn_game.py:26`), 400 mobuls. It is the same at every difficulty, and it is read **only inside the home** (`store.py:1317, 1353`). Entering home after 40000 kills you even without the cure. Sandbox: entering at clock 39990 wins ("399 Mobuls"); with the clock set to 40000 the step onto the door makes it 40001 and you die. (verified by experiment: 40000 at the prompt wins, 40001 dies)
- **Clock** (`player.py:1430-1453`): +1 per action that takes a turn. Under haste self it advances every second action. Under time stop it does not advance at all (and `regen` returns early, so no effect timer runs down). Under haste self the monsters also move only on every second action (`monster.py:1602-1604`). (verified by experiment)
- **Time warp** (`scroll.py:207-221`): `i = cdiv(rnd(1000)-850, 100)`, 0 becomes +1. Exact odds: +1 mobul 25%; -1 to -7 mobuls 10% each; -8 mobuls 5% (mean -2.95). `gtime += 100*i`, floored at 0, **then +2**: the scroll runs one extra `regen` and the read is a turn (sandbox: a read at 150 leaves the clock at 2; "back 6 mobuls" is -598). Every running effect gets `-100*i` turns (going back extends them, even when the clock was already at 0) (`player.py:1602-1614`). (verified by experiment)
- **College courses** add 5-20 mobuls each (`store.py:396, 566-569`). (verified)
- **Winner's board** stores `cdiv(gtime, 100)` mobuls (`scores.py:425`); the MCP state field `turns` is `player.gtime` (`mcp_server.py:416`). (verified, board only)

## 2. Score at the win (`scores.py:185-227`)

```
gold_value = GOLD + BANK + sum(trading-post value of each pack slot)   # empty slot = -1
winner:  gold_value += 100000 * difficulty
if V1 was visited and no dungeon level 1-15 ever was, and winner:  gold_value *= 2
gold_value = cdiv(gold_value, 2)      # stupidity_penalty starts at 1 and is never cleared
score = gold_value + EXPERIENCE       # "deepest * 50" is always 0
```

Sandbox, 100,000 gold: win after visiting DL1 = 50,292; win with volcano only = 100,585; plus 500,000 exp = 600,585; at difficulty 3 = 900,585. The cure itself is removed before scoring. (verified by experiment: the four numbers reproduced with `scores.calc_score`)

## 3. Turn order (decides who acts first after every move) (`ularn.py:692-728`)

1. `lookforobject()` on your square: stairs, pit, trap, shaft, home and item prompts happen here. **A level change or a pickup happens before monsters move.** It is skipped under time stop (`object.py:288-290`). (verified by experiment)
2. `movemonst()` (twice under haste monsters).
3. Your key. 4. `regen()` (clock, timers). 5. Random monster every `120 - 4*level` turns.

Consequences: the square you stand on is processed again **every turn** (pits, invisible traps, thrones re-roll each turn you stay). A monster that is 2 squares away after your move only closes to 1; it attacks only if it was already adjacent when its turn came. (verified)

**After a level change, the monsters of the new level move before your first key** (the prompt is step 1; step 2 then runs where you landed). Sandbox: an awake demon prince next to the V2 up stairs hit for 154 on arrival by stairs. The step onto the stairs costs its usual turn; the answer to the prompt costs none. (verified by experiment)

## 4. Every level transition

Arrival rule for all of them: `newcavelevel()` ends with `positionplayer()`, which puts you on the nearest square with no object and no monster to your current x,y (`dungeon.py:1053-1107`, `player.py:830-862`). A new level is generated at first entry. A revisit adds up to `level/2 + 1` new monsters (`dungeon.py:737-742`). A teleport that lands on the level you are on does not count as a revisit. (verified)

| Mechanic | Where it exists | Rule | Lands | Source |
|---|---|---|---|---|
| Dungeon entrance | town | prompt `g` | DL1 at (33,15) | `object.py:576-594` |
| DL1 exit | DL1 | walk onto (33,16) | town beside the entrance | `player.py:632-647` |
| Stairs down `d` | DL1-14, V1, V2 only | no turn cost; not on DL15, V3-V5 | the up stairs below; DL14 to DL15 keeps x,y (DL15 has no up stairs) | `dungeon.py:577-582`, `dungeon_obj.py:464-485` |
| Stairs up `u` | DL2-14, V1-V5 | **V1's up stairs are a dead end**; DL15 has none | the down stairs above; V5 to V4 and V4 to V3 keep x,y because V3 and V4 have no down stairs (sandbox: V5 to V4 kept x,y) | `dungeon_obj.py:442-462` |
| Volcano shaft down `c` | town | weight > 45 + 3*(STR+STREXTRA): 31-50 damage, you still arrive | V1, random x,y | `object.py:598-626` |
| Volcano shaft up `c` | V1 (one per game) | weight > 40 + 5*(DEX+STR+STREXTRA): 16-35 damage and **you stay** | town beside the shaft | `object.py:628-663` |
| Pit | 0-2 per level; 1-3 on V3-V5 | each turn on it: 80.2% x [p1 + (1-p1) x 4/101], p1 = clamp(70 - (9*DEX - weight), 0, 70)/70. Damage `rnd(3*level+3)` (1-57 on V3, 1-60 on V4), 0 in 18.8% of falls | level+1, same x,y | `dungeon_obj.py:537-569`, `dungeon.py:607-611` |
| Trap door | 0-1 per level; 1-2 on V3-V5; invisible | each turn on it 5/17 = 29.4% until seen, then always. Damage `rnd(5+level)` (1-23 on V3, 1-24 on V4) | level+1, same x,y | `object.py:694-716`, `dungeon.py:613-616` |
| Teleport trap | one on 1/3 of levels, invisible | each turn on it 6/11 = 54.5% until seen, then always | teleport table | `object.py:457-472`, `dungeon.py:618` |
| Teleport scroll | store 2 (2000 gp), floor 3/81 | no rock risk | teleport table | `scroll.py:226-227` |
| `Z` | character level >= 10 | 2/151 = 1.32% death in rock unless walk-through-walls is running; takes a turn | teleport table | `ularn.py:462-483`, `dungeon_obj.py:497-502` |
| Throne, sit `s` | 50% of levels | live throne 5/101 teleport; throne after its gnome king 34/101; dead throne 20/101 (and 4/101 raise level) | teleport table | `dungeon_obj.py:279-336` |
| Elevator up | DL4-14, V2-V4; 15% per new level until one exists in the game | no prompt | dungeon: uniform 0..level-1; V2: town 50%, V1 50%; V3: town/V1/V2 1/3 each; V4: town/V1/V2/V3 1/4 each; random x,y | `dungeon.py:584-589`, `dungeon_obj.py:578-595` |
| Elevator down | DL1-10, DL15, V5; 15% per new level until one exists | no prompt; **on DL15 and V5: HELL, dead** | level + rnd(15 - level) | `dungeon.py:591-596`, `dungeon_obj.py:596-614` |
| Genocide spell | any | re-enters the same level (adds monsters) | same level | `spell.py:815` |
| Alter reality `alt` | any | rebuilds the maze, re-scatters every object and monster | same level | `spell.py:1164-1237` |

Every row above was re-read against the source (verified); stairs, the falls and `Z` were also run (the reader's scripts re-run, plus a stairs test). Two additions: the prompts of a live or used throne do not appear with a monster adjacent, the dead throne's always does (`object.py:331-346`); and a closed door you walk into opens on 5/11 a try, each try a turn (`dungeon_obj.py:137`).

**Teleport table** (`dungeon_obj.py:508-532`), new x,y always random (verified):

| From | Result |
|---|---|
| town | town (random square) |
| DL L | `rnd(5)+L-3`, clamped to 0..15. DL1: town 40%, DL1/2/3 20% each. DL15: DL13 20%, DL14 20%, DL15 60% |
| V1 | town 25%, V1 25%, V2 25%, V3 25% |
| V2 | V1, V2, V3, V4 25% each |
| V3 | V2, V3, V4, V5 25% each |
| V4 | V3 25%, V4 25%, V5 50% |
| V5 | V4 25%, V5 75% |

Nothing else moves you between levels: spheres, potions and monsters do not.

## 5. Lucifer and the cure

- Stats at difficulty 0 (`monster.py:237`): level 20, AC -120, 32,767 HP, intelligence 100, 1,000,000 exp. A hit does `100 + rnd(100) + 20 - AC` = 121-220 before AC (`monster.py:1435-1436, 1481-1491`); at difficulty 1+ the base damage is capped at 127, so 148-274. Special attack: 2 levels, 2 spell slots, -1 to STR..DEX (`monster.py:499-512`). (verified)
- He and demon princes **walk through walls and closed doors** (`monster.py:862-864`). Five princes spawn on V5, plus 13-24 random monsters, plus one per `.` of the canned map (`dungeon.py:721-778`). Sandbox count on V5: 87-99 monsters. (verified; the count seen again on re-run)
- Invisible without the Eye of Larn (`gfx.py:69`): his square shows what you know to be on it, so the `!` shows once the square has been seen. (verified)
- Your melee hits him only on `rnd(71) < 5` = 5.6% a swing (`monster.py:1236-1241`). Slayer does 10,000 a hit to demons, the lance 300 (`monster.py:1356-1360`), so Slayer needs 4 hits. The better roll, `rnd(20) < CL + DEX + WC/4 - 132 - difficulty`, gives nothing until that sum reaches 134. A hit wakes him and ends any hold (`monster.py:1329-1336`); a miss does neither. (verified)
- Immune to the adjacent-target spells sle, web, ply, tel, drl and fgr: the cast is wasted and he becomes the "last monster hit" (`spell.py:415-430, 627-630`). Missile spells bounce back at you (`spell.py:1314-1319`). **Polymorph does not work on any demon** (spelweird "resists"/"isn't affected"). (verified: the `spelweird` rows of all demons were dumped)
- The global hold timer does stop him: hold scroll +30 turns (`scroll.py:272-273`), `hld` spell +rnd(10)+CL (`spell.py:1093-1096`); `movemonst` returns early (`monster.py:1606-1607`). `spelweird` lists `hld` as "isn't affected" for him, but the spell never looks at that table. (verified by experiment: with the timer at 30 he stood next to the player for 28 turns without a swing, then did 539 in 3 turns when it ran out)
- **When he moves** (`monster.py:1609-1679`): only if he is inside your window, x within 5 and y within 3 (10 and 5 under aggravate), and you have no stealth or he is already awake. The "last monster hit" moves every turn whatever the window and stealth (`monster.py:1650-1662`). His step is the first of S, E, N, W, NE, NW, SE, SW that is one step nearer (`monster.py:958-987`, `ularn_game.py:97-98`); "nearer" is max(|dx|,|dy|), since no wall counts for him. (verified by experiment: the squares `swarm/tools/lure.py` predicts for him matched the engine at the end of every line it found, on 18 canned maps)
- **One step wakes him for good** (`monster.py:685`). Asleep under stealth he never moves; once he has taken a step with no stealth running, reading stealth no longer stops him, while everything still asleep stays asleep. (verified by experiment)

### Ways to get the potion, cheapest first

1. **Window lure, no items.** He must be awake or no stealth running. The principle holds (verified by experiment): he stops the moment he is outside your window, the window is wider (5) than tall (3), and he prefers a straight step, so putting 4 rows between you freezes him; walking straight away he trails and cannot hit. The reader's fixed recipe (enter at P+(5,0), NE x3, N, along row P.y-4, down the far side) was run only with walk-through-walls on an emptied level, never on a real map, where the cure sits in a cell, a vault or a dead end. Use `python3 swarm/tools/lure.py MAP [--doors]` for the shortest hit-free keys on a given map. Its answers were replayed in the engine on all 20 maps (`experiments/win-path/lure_solver_check.py`; other monsters and floor objects removed, so it is the geometry that is checked):
   - closed doors left shut: only maps 10 and 16 can be done (11 and 14 turns);
   - doors already open: 15 of 20 maps (8-36 turns inside his window, 143 on map 7). Not 1, 6, 11, 12, 14. On 0, 2, 9 and 19 you can take it but not shake him off on foot, so leave by `Z` or a teleport scroll on the next key;
   - the search leaves out the other 90 monsters, pits and trap doors: read the map first, and keep everything else asleep (the "one step wakes him" rule above is how).
2. **One hold** (scroll 5000 gp or `hld`): he must be off the square first, and not in the only way in. `lure.py` prints lure + read + walk: 5-27 turns on 18 of 20 maps with doors open (52 on map 7). On maps 1 and 14 no walking line works even with a hold (the search tries every line, rests included): land inside by teleport (`lure.py MAP --doors --anywhere`), or use walk-through-walls, alter reality or Slayer. The scroll gives about 29 free turns; `hld` gives rnd(10)+CL. (verified by experiment)
3. **Time stop** (`stp`, CL 9): free movement with clock and monsters frozen for rnd(20)+2*CL turns, but no pickup, stairs, read, quaff or attack while it runs, and **he does not move either, so it cannot get him off the cure and you cannot walk into his square** (the step is lost). Use it after he has been lured off. Traps do not fire while it runs: 25 turns on a V5 pit did nothing. When it ends the square under you is processed at once, before monsters move: on the cure the prompt comes first (he then hit for 162 from the next square), **on a V5 pit or trap door you die**. (verified by experiment)
4. **Alter reality** (`alt`, CL 12, one cast per book): on V5 it moved the cure and Lucifer to unrelated random squares in 3 of 3 sandbox seeds (5, 21 and 42 columns apart, so he can still end up inside your window). It also moves stairs, pits and all 90 monsters; costs 1 INT. An object that finds no free square in 100 tries is dropped for good (`spell.py:1203-1212`); with 1,000 squares that is not a real risk. (verified by experiment: the reader's script re-run)
5. **Kill him** with Slayer: 4 hits at 5.6% each, worth 1,000,000 exp. (verified)

Pickup prompt: `t` takes; **`d` drinks it** ("You don't seem to be affected") and the game is unwinnable (`object.py:29-45`, `potion.py:295-297`). (verified)

## 6. Spell gates used above

A spell works only if `3*CL + 2 >= spell index` (`spell.py:852-855`); every cast also fails on `rnd(23)==7` or `rnd(18) > INT` (`spell.py:848`). Minimum CL: has 6, hld 9, stp 9, tel 10, sph 11, wtw 12, alt 12, per 12. Books of level 4+ give `rnd(splev-9)+9` (`scroll.py:310-327`): a V1-V5 book is uniform over spells 10-38 (1/29 each: has, hld, stp, wtw, alt, per...). The spell is rolled when the book is read. (verified; spell numbers counted from `spelcode`: has 18, hld 28, stp 29, tel 30, sph 33, wtw 36, alt 37, per 38. The index comments in `spell.py:89-94` are off.)

## 7. Shortest route and what gates it

Turn-taking key presses, assuming steered rolls:

| Leg | With `Z` (CL 10+) | Without teleports |
|---|---|---|
| Town start to shaft | walk (seed 1001: 7 steps) | same |
| V1 to V5 | 2 presses (V1 to V3 to V5) | walk to stairs on V1 and V2, walk to a pit or trap door on V3 and V4 |
| Reach the cure | `Z` on V5 re-rolls your square (75%) | walk |
| Take it | by map, from `lure.py`: lure 8-36 turns (doors open), or lure + 1 hold 5-27 | same |
| V5 to town | 5 presses | walk to 4 up stairs, then the V1 shaft |
| Town to home | 1 more `Z` beside home, 1 step | walk (seed 1001: shaft to home 16 steps) |
| Total (paper estimate, not run) | about 40-50 turns after CL 10 | a few hundred |

Gates, in the order they bite:

1. **CL 10 for `Z`** (2,560 exp). The cheapest source found is a dead throne (section 4, sandbox: CL 1 to CL 12 in 321 unsteered sits, 55 teleports). A throne is on 50% of levels, V1 included, and the level is rolled when first entered. Prying can instead produce a gnome king (15/101); while it stands adjacent the throne prompt is blocked (`object.py:338-342`), so steer the pry to the 24/101 result. (verified; the dead-throne sandbox re-run gave CL 12 after 321 sits and 55 teleports)
2. **Surviving the volcano at low level.** Without stealth everything in the 11x7 window walks at you; a prince does 100-179 a hit. Stealth (Rogue starts with one scroll) keeps every unhit monster asleep.
3. **Lucifer off the square** without a hit landing (section 5). He must be awake for any lure, and asleep under stealth he never is. Gate 2 wants stealth, so: enter his window with no stealth running, let him take one step, then read stealth (it then holds back only what is still asleep). Anything else that moved in that one turn is awake too.
4. **Teleport scrolls** do the `Z` job at CL 1 but the store has 2 and each is 2,000 gp; a visible teleport trap or throne on the level is free.
5. **The price of steering**: each re-roll costs the keys spent to change the RNG state.

## Exploitable for SPEED

Ranked. "Steer" means choosing earlier keys so the roll comes out as wanted.

1. **The clock can be rewound.** If speed is judged by the game clock (`turns`, or mobuls on the winners' board), read time warp just before the home door: 75% of reads go back 100-800 turns, floor 0. A winner whose last warp lands at 0 is logged with the 2 turns of the read plus the steps walked after it. (verified by experiment) Haste self halves clock cost; time-stop steps cost none. **The coordinator must decide whether clock time or key presses is the metric.**
2. **Teleport chain instead of walking** (table in section 4). Down: V1 to V3 to V5 is two teleports at 25% each. Up: V5, V4, V3, V2, V1, town is five at 25% each. On V5 a teleport re-rolls your position 75% of the time, so it can drop you beside the cure. `Z` gives this for free from CL 10 (1 turn each); scrolls give it at any level (store has 2).
3. **A teleport in town lands on a random town square** (level 0 always maps to 0; sandbox: six `Z` presses gave six different town squares, 1 turn each). After the last volcano teleport (V1 to town, 25%), or with one more Z, steer to land next to home: 1-2 turns instead of a walk.
4. **Visible teleport trap, used throne, dead throne = unlimited teleports**: 100%, 33.7% and 19.8% per turn spent on the square, no scroll, no CL 10.
5. **Dead throne raises level without fighting**: 4/101 per sit, one sit per turn (a turn-taking key, then `s` at the prompt). Nine successes give CL 10 and `Z`. Make one by prying a throne (`p`: 24/101 dead throne plus gems, 15/101 gnome king once).
6. **Stand still to fall.** A pit or invisible trap door re-rolls every turn you stay (sandbox: fell after 9 waits at 3.2%, after 2 waits on a trap door). No need to drop the DEX ring; weight only changes the rate. Trap doors do far less damage than volcano pits (max 24 against 60).
7. **Falls keep x,y**, and V5's layout is known per canned map, so choose the V4 pit or trap door nearest the V5 cure (or re-roll the V5 map by changing the turn you fall).
8. **Stairs and shafts cost no turn**, and resolve before monsters move: stepping onto stairs with a monster 2 behind is safe. What waits at the other end moves before you do (section 3). (verified by experiment)
9. **No dungeon is needed.** The win check wants only the potion. Fastest skeleton: town, shaft, V1 to V5 (stairs V1-V2, falls V3-V4, or teleports), lure, take, V5 to V1 by stairs (same x,y twice) or teleports, shaft up or teleport to town, home.
10. **Up elevator on V2** is a 50% ticket to town (33% from V3, 25% from V4); only one exists per game and it is rolled when a level is first entered.
11. **Rogue starts with a stealth scroll** (251-500 turns, `scroll.py:257-258`): under stealth nothing asleep ever moves (`monster.py:1665-1679`), and every monster placed with the level or by the spawn timer starts asleep (`dungeon.py:911-928`). One scroll can cover V1-V4. It must be over (or he must be awake) for the window lure. (verified)

## Exploitable for SCORE

`score-wealth.md` covers the economy and reached the same score formula and throne rule independently; only what touches the win path is listed here.

1. **Experience is added to the score 1:1 and dwarfs gold.** Dead throne: 4/101 per sit to gain a level, with no limit up to CL 100 = 340,000,000 exp (`player.py:679-682`, skill table `player.py:211-224`). About 2,500 sits unsteered; each sit also has a 19.8% teleport to steer away from. (verified)
2. **Demons are worth far more than gold**: demon prince 500,000 exp (15 exist on V1-V5; insulting an altar summons more), Lucifer 1,000,000, demon lords 50,000-200,000. Slayer kills a prince in one hit (1,000 HP), at 5.6% a swing until `CL + DEX + WC/4` reaches 104; each point from there adds 5%, a sure hit at 123 (Lucifer: 134 and 153). At difficulty k monster exp is x7/(7+k) (`ularn_game.py:211`).
3. **Never enter DL1-15 and the gold half of the score doubles** (section 2). Any dungeon visit, even one step into DL1, halves gold, items and the difficulty bonus for good. (verified by experiment)
4. **Difficulty bonus**: +100,000 x difficulty for a winner (halved, or not, by rule 3). Difficulty is `last win + 1`, or the `-d N` start option if larger (`ularn_game.py:184-192`); the coordinator must rule on `-d`.
5. **Time is not a score term.** Use all 400 mobuls; time warps going back give more.
6. **Carried items count at trading-post value** (x1.4 per plus, up to about 700,000 an item, `store.py:903-944`); empty slots cost 1 point each. Bank and carried gold count the same.
7. Side effects of rule 1: CL 12 makes every spell castable (section 6); CL 94 gives permanent walk-through-walls, 98 permanent haste, 99 permanent stealth (`player.py:710-722`). (verified) Permanent stealth means a Lucifer who has never stepped never will: take the cure, or at least make him step once, before CL 99. Permanent haste halves the clock and the monsters' moves.

## Traps for the unwary

- **V5 and DL15: pits, trap doors and the down elevator are instant, unrevivable deaths** (`dungeon_obj.py:551-553, 598-604`, `object.py:704-708`, `scores.py:769-787`). V5 has 1-3 pits and 1-2 invisible trap doors. A carried wand of wonder cancels pits and trap doors, not the elevator. Elevators have no prompt.
- **Volcano pit damage uses the internal level number**: up to 57 on V3 and 60 on V4, capped at your HP, which still kills (`dungeon_obj.py:559-566`). STRATEGY.md's "3 x level + 3" reads as 12-15; it is not.
- **Pressing `d` at the cure prompt, or quaffing it, destroys the cure.**
- **A sphere of annihilation erases the object on every square it enters**, and a sphere blast clears a 5x5 area (`sphere.py:100-103, 266`). Never roll one over the cure.
- **Hitting anything, or casting a resisted spell at a monster, makes it the "last monster hit"**: it then moves every turn, through stealth and from any distance, until you hit something else or change level.
- **Home after turn 40000 is death**, with or without the cure. Nothing warns you outside the home. (verified by experiment)
- **A monster next to the home square hides the home prompt.** Do not arrive with something on your heels.
- **Overweight on the V1 shaft up** costs 16-35 HP per try and does not lift you.
- **DL15 has no stairs and no up elevator** (a down elevator can be there, and it is HELL): the only exits are teleports (60% of them stay on DL15). (verified)
- **Time stop ending on a V5 pit or trap door is death**: nothing fires while it runs, everything fires the turn it ends.
- **`ONOTHING` is 1, not 0** (`itm.py:10`). A sandbox script that tests `item == 0` for an empty square is wrong.
- **`Z` kills 2 times in 151**, including in town. Scrolls, traps and thrones never do.
- **Teleporting from V1 goes down as often as it goes home** (V2 25%, V3 25%).
- **Alter reality on V5 also re-scatters the invisible trap doors and pits**, and it is forgotten after one cast.
- **Revisiting a level adds monsters** (9 on V1-V2, 10 on V3-V4, 11 on V5), so a climb that re-enters levels meets more than the descent did.
- STRATEGY.md's pit rule is not an on/off threshold: from weight 9 x DEX - 70 the chance per turn rises in a straight line from 3.2% to 80.2% at weight 9 x DEX. It is per turn on the square, so waiting on a pit with a light pack still drops you in the end.

## Open questions (need an in-game experiment)

1. Answered for the geometry by `swarm/tools/lure.py` (section 5). Still open: the same lines with the other monsters present, on a real seed, with the doors to open on the way.
2. How many turns does the no-dungeon skeleton take on a given seed (town distances, V1 landing, stair positions)? Nobody has run it.
3. Can a CL 1 character survive V1-V4 on the Rogue's one stealth scroll, given sleepers that block corridors?
4. Which key presses consume RNG without costing a turn? That sets the price of every "steer" above. `score-wealth.md` measured that waiting and walking on a quiet level use no draws and a spell cast uses 2-3; nothing free has been found yet.
5. How early can a throne be had on V1 (or DL1) for a given seed, and how many keys does steering each sit cost in practice?
6. How many `Z` presses does it take in practice to land next to home, and next to the cure on V5?
7. Which metric counts for SPEED: clock (`gtime`), mobuls on the winners' board, or key presses? Time warp, haste and time stop only help the first two.

## Corrections (verifier pass)

Experiments: `experiments/win-path/lure_solver_check.py` (new), the reader's five scripts re-run, and `verify_score_home.py`, `verify_hold_stp_stairs.py`, `verify_warp_haste.py`, `verify_stealth_wake.py` in the same folder. All edit engine state: research only.

1. **Window lure rewritten.** The fixed recipe was only ever run with walk-through-walls on an emptied level. The per-map answer now comes from `swarm/tools/lure.py`, replayed in the engine on all 20 maps. Without opening a door only maps 10 and 16 allow it; with doors open 15 maps do; no hit-free walking line without a hold on 1, 6, 11, 12, 14.
2. **Time stop cannot take the cure by itself.** Lucifer does not move under it and his square cannot be entered. Added: traps do not fire under time stop and all fire the turn it ends (death on a V5 pit).
3. **One hold** needs him off the square and out of the way in; not possible on foot on maps 1 and 14. `spelweird` lists `hld` for Lucifer but the spell ignores it: the hold does work (run).
4. **Home prompt**: the old wording could be read either way. It is blocked while a monster is adjacent (run).
5. **Time warp** leaves the clock 2 turns later than the dossier said (extra `regen` plus the read's own turn): a warp to 0 reads 2.
6. **Gate 3 / stealth**: "stealth must be over" was too strong. He only has to be awake, and one step wakes him for good; stealth read after that step is compatible with the lure (run).
7. **Demon to-hit**: "passes 104" made exact (prince 104 to 123, Lucifer 134 to 153).
8. **DL15**: "no elevator" corrected to "no up elevator"; a down elevator there is HELL.
9. **Revisit monsters** are "up to" level/2+1 (each placement gives up after 10 tries), and a same-level teleport adds none.
10. Source line for the college course times corrected (`store.py:396`).
11. `experiments/win-path/sandbox.py` `show()` tested `item == 0` for empty squares; `ONOTHING` is 1. Fixed (display only, no result depended on it).

Added (missed by the reader): monsters of the new level move before your first key after a level change; under haste self monsters move on every second action only; closed doors open on 5/11 a try; throne prompts need no monster adjacent but the dead throne's does not care; permanent stealth at CL 99 freezes a Lucifer who never stepped.

Not re-checked: the store prices and floor odds in the teleport-scroll row, `-d` handling, trading-post item values, the "about 40-50 turns" route estimate (still a paper estimate).

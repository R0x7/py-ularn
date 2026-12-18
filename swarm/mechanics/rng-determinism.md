# The random number generator and how to steer it

Read from the source (`pyularn/`, file:line given) and measured with `swarm/tools/rngprobe.py`, a research tool that counts draws on throw-away headless games (not legal in play). "Probe" marks a measured result; the key logs behind them are in `swarm/mechanics/experiments/rng-determinism/`. `swarm/tools/steer.py` is the legal counterpart for play: it searches by replaying a copy of a lab game and reading only the screen.

## 1. The generator

- One shared `random.Random()` (Mersenne Twister) for the whole game: `header.py:18`. `rand()` = `RNG.getrandbits(31)` (:38-40), `rnd(x)` = `rand() % x + 1` (:43-45), `rund(x)` = `rand() % x` (:51-53). Every call is **one draw** whatever `x` is. Nothing else in the engine is random. (verified: no engine module imports `random` or touches `RNG` outside header.py; only mcp_server.py and learn.py use `SystemRandom`, for picking a seed)
- Seeding: `header.set_seed(seed)` seeds and pins `forced_seed` (:29-35), so the clock-based `srand` in `ularn_game.newgame` (ularn_game.py:179-181) re-seeds with the same value. The lab and MCP server always call it (mcp_server.py:208-210; lab.py replays `new_game` each time).
- The state is only "how many draws have been made". Combat, level building, prayers and teleports all read the same stream in order, so **one extra draw anywhere changes everything after it**.
- Seeds `n` and `-n` are the same game (Python seeds an int by its absolute value). (verified by experiment: seeds 42 and -42 gave the same opening screen for all 8 classes)

## 2. What else affects a game (replays stay deterministic if these hold)

Probe (`rngprobe.py det`): two key logs replayed in 4 fresh processes with different `USER`, `PYULARN_HOME`, `PYTHONHASHSEED` and start second gave identical screen + RNG state + turn.

| Input | Effect | Reference |
|---|---|---|
| seed, class, difficulty, the keys | the game | |
| class | draws before the first command: Ogre/Wizard 20, Klingon/Elf 19, Rogue/Adventurer/Dwarf/Rambo 18. Classes in one group get the same town and the same stream (probe) (verified by experiment: the draw counts, seed 42) | player.py:496-499, 581-582; dungeon.py:560-568 |
| difficulty | none until the first dungeon level: the town is built before `sethard` runs (probe: same town at d0 and d3). Later it changes draws (dungeon.py:196, 206, 216, 711) | ularn.py:272-281 |
| score file in `PYULARN_HOME` | a past win by the same **uid** (`os.getuid()`, not the name) forces difficulty = last + 1 and a tax bill (verified) | scores.py:659-677; ularn_win.py:1985-1987 |
| `ularn_<USER>.sav` in `PYULARN_HOME` | restored instead of a new game | ularn.py:263-267 |
| `$HOME/ularn.opt` | can set name, class (skips the class key), `enhanced_interface` (changes door and `o`/`O` keys). Absent here; keep it absent | ularn.py:183; ularn_game.py:215-320 |
| `USER` unset | the game asks "Who are you?" and eats the first keys | ularn_win.py:1985-1994 |
| wall clock, nap delays, hash seed | none (`nap` is a no-op on the virtual terminal; no type-ahead flush; no checkpoint file is written during play). Only Python 3.13 was tested; the Mersenne Twister and integer seeding are the same in every CPython 3 | term_virtual.py:156 |

The lab gives every replay a fresh `home/` and sets `USER` (lab.py:97-101), so lab games are safe. In a hand-written script, `HeadlessGame(seed=None)` after a seeded game in the same process silently reuses the old seed (`header` is never reloaded: engine.py:16-17).

## 3. What is decided when

| Decided | When | Reference |
|---|---|---|
| Town layout, start square, random starting potions/scrolls (Ogre, Wizard, Klingon, Elf) | before the first key | player.py:499, 581; dungeon.py:560-568 |
| Shop stock and prices, bank, trading post, college | never random (no `rnd` in store.py) | |
| A level: canned map or maze (51% canned, map `rund(20)`), walls, stairs, every object and its kind/plus, door traps, first monsters | **at first entry**, from the stream position at that moment. DL1 cost 329-543 draws in 6 probes | dungeon.py:298, 319, 555-718, 740-779, 1087-1104 |
| Extra monsters on a level you return to | at each re-entry: `(level>>1)+1` monsters, ~4 draws each (3 in the volcano, which skips the lemming roll); the town gets none (verified) | dungeon.py:742-746, 734-736; monster.py:1518-1526 |
| Wandering monster | every `120 - 4*level` time-taking actions (the level you are on when it fires sets the next gap), the first at action 80 counted from game start: >= 4 draws (>= 3 in the volcano). **It fires in town too and puts a real monster there** (verified by experiment: seed 42, the 80th rest drew 4 and a monster stood in town). Actions under Time Stop do not count | monster.py:245; ularn.py:723-727 |
| Potion/scroll kind of a floor item | level creation (`iarg`) | dungeon.py:632-638 |
| Spell taught by a book, and its +1 INT (1 in 10; the code comment says 40%) | **when read** (verified) | scroll.py:310-337 |
| Altar, throne, fountain, chest, lamp, door, trap, pit results | when you answer the prompt / step on it | dungeon_obj.py:137-390, 542-565; object.py:231, 361-401, 459, 667-696 |
| Teleport: rock death (Z only), target level, landing x,y, then the new level if unseen | at the key, in that order (verified by experiment: 60 scroll reads on DL1, level and square predicted from the next three draws). In town there is no level draw: a teleport there only moves you inside the town | dungeon_obj.py:498-528 |
| Time warp amount | when read: one draw (verified by experiment) | scroll.py:212 |
| To-hit, damage, monster damage, special attacks | at each blow | monster.py:1240-1246, 1436-1481 |
| Kill gold and drops, chest contents | at the kill / opening | monster.py:1379-1386; object.py:266-277 |
| HP and spell gain of a level-up | when the level is gained: 3 draws per level (verified by experiment) | player.py:694-699 |
| Monster movement and pathing | **not random** (except lemmings, scared monsters, traps) (verified). Only monsters inside the window around you move at all: 5 columns and 3 rows each way, 10 and 5 under Aggravate (monster.py:1609-1621). **Carrying the Hand of Fear or running Scare Monster makes every monster in that window draw when it moves** (1 with the Hand alone, +2 when it flees; 2 under the spell; verified by experiment) | monster.py:701, 1058-1059, 755-758, 1091-1114 |

## 4. Draw ledger (probed, except shop transactions and rows that cite only code)

The main loop is: object prompt of your square, monsters move, your key, `regen`, spawn timer (ularn.py:691-727). A key that sets `nomove` loops back for another key without any of the rest.

**0 draws, 0 turns:** `i`, `\`, `?`, `g`, `v`, `Q` then `n`, `^R`, space, any unbound key, a step into a wall or off the town map, every shop/bank/trading-post transaction, and any object prompt itself (it belongs to the turn already spent). `pm-1<enter>` or a gift larger than your gold at an altar returns to the altar prompt with no draw (dungeon_obj.py:198-203). (verified by experiment: `i`, `g`, `v`, `^R`, space, both altar cases; the shops by reading: store.py has no `rnd`) An unknown spell code draws nothing but does not leave the spell prompt: it asks again, and the only ways out are a known spell or Esc, which costs the turn (spell.py:1485-1509; verified by experiment).

**0 draws, 1 turn on a quiet level:** `.`, a step, `w`/`W`/`r`/`q`/`d`/`e`/`c` followed by **Esc (an aborted command still costs the turn)**, wield, wear, `T`, drop, `Z` below level 10, `^`, `P`, `C`, `c` with no spell points left. Regeneration draws nothing; a monster walking toward you draws nothing. 52 turns of exploring DL1 used 6 draws. (verified by experiment: every Esc case, `T`, `^`, `P`, `C`, `Z`, and 79 rests in town with 0 draws)

**Draws:**

| Event | Draws | Reference |
|---|---|---|
| Monster hits or misses you | 1 (damage roll) +1 each for: you invisible, charm, Slayer vs demon, each AC check it fails (`rnd(AC)`), plus the special attack's own. **A lemming's attack draws nothing** (it returns before any roll, monster.py:1418-1419) (verified) | monster.py:1423-1481 |
| Your swing | 1 if `rnd(20)` hits, else 2; +1 damage (none with the lance); +1 Vorpal; +1 vs a lemming that survives (+1 if it breeds) (verified). Under Time Stop a swing does nothing and draws nothing | monster.py:1240-1298, 1350 |
| A kill | +1 gold and +1 direction if the monster has gold; +3 or more for a drop (object, its plus, direction, the 7% repeat roll); +3 per level gained (verified) | monster.py:1379-1386; dungeon.py:1164, 1242, 1293 |
| Lemming moves | 1 each | monster.py:701 |
| Spell cast (1 turn, 1 spell point) | 1 if `rnd(23)==7` (fizzle), else 2 (fizzle if `rnd(18) > INT`), then the spell's own: 0 for pro/dex/chm/hel/cbl/inv/enl/has/glo/can/per, 1 for mle/ssp/sle/web/str/hld/sca/stp/wtw (verified by experiment: 25 casts each of pro, dex, chm, str, enl, hel, cbl, inv, has, glo, sca, hld). Aimed spells roll their damage **before** the direction prompt (`cmle` showed 3 draws before "In What Direction?"), so the direction key cannot change those rolls. After the fizzle draws comes a level check: a spell numbered above `3*level + 2` does nothing (has needs level 6, hld and stp 9, tel 10, wtw and per 12; spell.py:852-855). While Time Stop runs every cast draws 0, does nothing and still spends the spell point (spell.py:843-846) | spell.py:843-1160 |
| Read stealth, time warp, haste monster, spirit/undead protection | 1 | scroll.py:212-258 |
| Read a book | 2 | scroll.py:317-334 |
| Eat a cookie | 1 | fortune.py:73 |
| Altar: just pray `pj` | 1 (+1 per enchant at +9 or armour, more for a monster) (verified by experiment) | dungeon_obj.py:183-193 |
| Altar: gift of 50 with <= 509 gold | 2 (`rnd(50)`, `rund(16)`), +2 for armour, +1 per weapon call at +9 or more (verified by experiment: 400 gifts with a +9 dagger drew 2 or 4) | dungeon_obj.py:211-249; player.py:1156, 1197 |
| Altar: ignore or Esc | 1 (29% a monster: `rnd(100) < 30`) (verified by experiment) | dungeon_obj.py:267-273 |
| Dead throne sit; throne sit or pry | 1 (+gems); a level gained adds its 3 (verified by experiment: 600 sits, 437 "nothing" at 1 draw, 34 levels at 4 draws, 129 teleports) | dungeon_obj.py:287-325 |
| Closed door, `o` | 1, +1 if a trap fires on the failure; `i` draws 0 and puts you back (verified by experiment) | dungeon_obj.py:137-158 |
| Standing on an unseen arrow/dart trap or trap door, each turn | 1 until it fires (verified) | object.py:667, 680, 696 |
| Pit, each turn you stand on it | 1 to 5: 1 if the first roll spares you (20/101), else 2-3, +1 or 2 if you fall (verified by experiment: with a light pack 1 or 3 a turn) | dungeon_obj.py:542-560 |
| Itching with armour on; clumsiness with a weapon on bare floor | 1 per turn each | player.py:1566-1583 |
| Wandering-monster tick | 4 typical (3 in the volcano; +2 for each failed placement try) | monster.py:1519-1525; dungeon.py:918-920 |
| **Step into a wall while confused** | **2 draws, 0 turns** (1 draw when `rnd(30) <= level`) (verified by experiment) | player.py:605-620 |
| `^R` with a seen mimic on the map on a turn divisible by 10 | 1 per mimic per `^R`, 0 turns (verified by experiment: 3 presses, 3 draws, turn unchanged). The roll is in the tile drawing code, so **any** redraw of that mimic's square on such a turn draws too (it moving, a level redraw); a mimic that only stands and hits you added nothing | ularn_win.py:1113-1118; ularn.py:664-668 |

## 5. Burners: shifting the stream

**Waiting changes nothing.** If the next sit, prayer, door or level is bad, it stays bad for as many quiet turns as you like, until the next wandering-monster tick. Probe: DL1 of seed 87 was identical after 0, 5 and 48 turns of waiting at the entrance and changed only after the tick (turn 80, 4 draws). To change an outcome you must burn draws. (verified by experiment: 79 rests, 0 draws) Three things break the rule, so check them before trusting a "quiet" wait: a monster inside the movement window that attacks you, is a lemming, or is scared (you carry the Hand of Fear or Scare Monster runs); a hidden trap or a pit under you; itching or clumsiness.

1. **Confused wall bump: free.** `moveplayer` rolls `rnd(30)` and, if it exceeds your level, `rund(9)` for a random direction *before* it checks for a wall; hitting a wall sets `nomove`, so no turn passes and the confusion timer does not run down (player.py:605-620, 1447). Probe (seed 87, Rogue level 1): 15 bumps in a row, 30 draws, 0 turns; a DL1 book read after 0..8 bumps taught mle, web, pro, sle, ssp, chm, web, ssp, str.
   - Below level 30 the random direction may be open floor (you move, or attack a monster there: 1 turn) or direction 0 (you stay: 1 turn, and the square's prompt comes back). In a dead end 7 of 9 directions are free: 1 bump in 9 walks you out **and 1 in 9 is a "stay" that also costs a turn**. The chance that a bump costs a turn is `(30 - level)/30 * (open neighbours + 1)/9`, so the free run before a turn is spent averages only 4.7 bumps at level 1 in a one-exit dead end, 6.8 at level 10, 13.5 at level 20 and 135 at level 29 (verified by experiment: 4.6, 6.3, 13.3 and 105 measured over 40 runs each). In an open room (8 open neighbours) nearly every bump below level 30 is a step. **From level 30 the roll never exceeds your level: every bump is exactly 1 draw, free, and never moves you** (verified by experiment: 30 bumps, 30 draws, 0 turns, same square; at level 29, 200 bumps cost 4 turns).
   - At level 1-29 a bump is 2 draws, so k bumps test stream offsets 0, 2, 4, ...; the odd offsets are reached only by the 1-in-30 single-draw bumps or by adding a 1-draw burner.
   - The town has no walls at all: there the only free bump is a step off the map edge (verified by experiment), so in town the burner needs an edge square, and below level 30 most random directions from an edge are open ground.
   - Played legally in a lab game (seed 47, Rogue, DL1: time warp scroll from 58,8, potion of confusion drunk in the dead end at 5,12, turn 127): `steer.py c47 --burn h --then rd` read the scroll after 0..8 bumps as -2, -4, -2, -4, -2, -5, -6, -5, +1 mobuls. Each backward read left the game at turn 2 (floor 0, plus 2). The third bump cost a turn and moved the player; from the ninth on the player had wandered onto another potion, whose prompt ate the keys. (verified by experiment: the same command on the saved log `experiments/rng-determinism/c47.jsonl` gave the same nine results in 1.2 seconds)
   - Not yet tried: a cell whose only non-wall neighbour is a closed door. A random step onto the door costs a turn, and answering `i` puts you back with no draw (object.py:556-561), so nothing can walk you away.
   - Sources: potion of confusion (shop: 350 gold, 2 in stock, store.py:156; 1 in 41 random potions; lasts `20 + rnd(9)` turns, potion.py:254); shrooms (pad, 1,000; 31-40 turns, object.py:795); umber hulk and type IV demon lord hits (monster.py:586). Timers add up.
   - Confusion is in the list of timed effects (player.py:288): each mobul a time warp goes back adds 100 turns of it and permanence adds 99,999 (player.py:1602-1612; spell.py:1242). (verified by experiment: confusion 30 became 828 after a -8 read)
   - The timer runs down once per action that takes a turn, hasted or not, and not at all under Time Stop or during free bumps (player.py:1435-1483) (verified).
   - While confused, directional spells are refused (spell.py:407-412) and below level 30 walking is mostly random: at level L a step goes where you aim only L/30 of the time, plus 1 in 9 of the rest. Use it standing still. From level 30 confusion does not affect walking at all.
2. One-turn burners: `pj` at an altar (1, but 12% of positions bring a monster), eating a cookie (1; shop 100 gold, 3 in stock), the Rogue's stealth scroll (1), a closed door (`o` 1 or `i` 0), `cpro` (2), `cstr` (3). The cast counts hold only when the spell works: any cast is 1 draw at the 1 position in 23 where the first roll fizzles, and `cstr` is 2 when INT fails, so below INT 18 a cast's count is known only by trying it. Mixing 2- and 3-draw casts reaches any offset >= 2.
3. Passive: an attacking monster next to you (>= 1 a turn), an untriggered trap square (1 a turn), itching or clumsiness (1 a turn).
4. Coarse: leave and re-enter a level (~4 draws per added monster, and it adds monsters), or wait for the tick.

## 6. Odds per stream position (what a steered player gets every time)

| Outcome | Chance at a random position | Reference |
|---|---|---|
| Time warp back 8 mobuls / back 6 or more / any back / forward 1 | 5% / 25% / 75% / 25% (verified; 40 probed reads: 1 at -8, 30 back in all, 9 forward) | scroll.py:212-214 |
| Teleport target, dungeon: `level-2 .. level+2` (below 0 = town, above DL15 = DL15) | 20% each; from DL1 the town is 40% (verified by experiment) | dungeon_obj.py:512 |
| Teleport target, volcano: `level-1 .. level+2` (V1-1 = town, above V5 = V5) | 25% each; V4 to V5 is 50% (verified) | dungeon_obj.py:519-525 |
| `Z` kills in rock (no wtw) | 2/151 (verified) | dungeon_obj.py:498 |
| Up elevator in the volcano lands in town from V2 / V5; in the dungeon from DL k | 1/2 / 1/5; 1/k (uniform over town..DL k-1) (verified) | dungeon_obj.py:588-592 |
| Closed door opens | 5/11 (verified) | dungeon_obj.py:137 |
| Unseen trap door, arrow, dart fires / teleport trap fires | 5/17 / 6/11 (verified) | object.py:459, 667-696 |
| Pit drops a light pack (`9*DEX - weight >= 70`); with 0 damage | 3.2% a turn; 0.6% (verified; 1 fall in 80 turns probed at DEX 14) | dungeon_obj.py:542-555 |
| Spell works | `22/23 * min(1, INT/18)`. INT 18+ still fizzles 1 time in 23 (STRATEGY says never) (verified by experiment: 8 one-draw fizzles in 250 casts at INT 18) | spell.py:848 |
| Your blow lands | `rnd(20) < AC_m + level + DEX + WC/4 - 12 - HARD`, else 4/71 (verified) | monster.py:1235-1240 |
| Gift prayer: weapon twice / armour twice / +3 AC / nothing | 1/8, 1/8, 1/2, 1/4; at +9 or more each weapon call also needs `rnd(10) = 10` (verified by experiment: 400 gifts with a +9 dagger: 11 gave +1, 1 gave +2) | dungeon_obj.py:239-249; player.py:1197 |
| Just pray: monster / weapon / armour / AC | 12%, 5%, 5%, 5% (verified) | dungeon_obj.py:183-193 |
| Dead throne: level / teleport | 4/101, 20/101 (verified by experiment: 34 and 129 in 600 sits) | dungeon_obj.py:325-333 |
| Lamp rub (the floor prompt) grants a spell you name | about 18% at low level (`rnd(100) <= 90`, then `rnd(100) + level/2 > 80`) (verified). The other 10% is an angry genie that takes half your HP + 1; a rub that grants nothing removes the lamp 14% of the time. A granted spell still needs the level to cast it (section 4) | object.py:361-390 |
| Book of level `a`: `a <= 3`: spell `rund(splev[a]+1)` (a=1: 0-4, 2: 0-7, 3: 0-11); `a >= 4`: `rnd(splev[a]-9)+9` (4: 10-15, 8: 10-30, 13: 10-36 incl. wtw, 15+: 10-38 incl. per) | uniform in the range (verified) | scroll.py:314-325; spell.py:81-95 |
| New level: canned; exactly k altars (k = 0, 1, 2); a throne; a given unique | 51%; 1/3 each; 1/2; 7/120 (verified; DL15 and V5 are always canned) | dungeon.py:298, 601-604, 685 |

Searching costs about `1/p` bumps, not turns.

## 7. Tools

- `python3 swarm/tools/steer.py NAME --burn l --then 'rd' --want 'Spell "(hld|wtw)"' [--avoid R] [--max 40] [--at N] [--screen] [--all]`: for k = 0..max, replays a copy of lab game NAME, presses the burner k times, does the action, and matches what the game prints. Reports turns spent and whether the burner moved you. Legal play (keys in, screen out); the real game is untouched. 13 trials of a 60-key game: 1 second.
- `python3 swarm/tools/rngprobe.py keys|det|start|test`: draws and turns per key, determinism check, draws before the first command. Research only. `--log FILE [--at N]` starts from a lab log.

## Exploitable for SPEED

1. **A free burner makes every roll a choice.** Buy the 2 potions of confusion (700 gold), stand in a dead end, and search with `steer.py`. Everything below follows from it. Below level 30 the free run is short: about 5 bumps at level 1 in a one-exit dead end before one costs a turn (half of those walk you off, half are a "stay"), 14 at level 20 (section 5). That is enough for outcomes of 20% or better at low level; rarer ones need level 30, a door cell, or a few turns. (verified by experiment) Before you have a potion, a cast (2-3 draws) or `pj` (1 draw) does the same at one turn each.
2. **Time warp: 5% of positions give -800 turns, and `turns` is `gtime`** (mcp_server.py:416; lab `verify` reports it). Steered, each scroll is -800 +2 (the read and an inner `regen`, player.py:1614); `gtime` floors at 0 (scroll.py:217-219). (verified by experiment: turn 2000 became 1202 at a -8 position; turn 300 became 102 on a -2 read) Shop: 2 at 5,000; 4 in 81 random scrolls. A game of under 1,600 turns then ends near turn 2 plus the walk home.
   - **Where to read.** A read loses nothing while `gtime` is 800 or more, so in a game longer than 1,600 turns read both scrolls wherever the burner works best (a dungeon dead end) and do not wait for the house. In a shorter game the floor at 0 swallows part of the read, so read as late as you can. But the town has no walls: the last square with a free burner is the last dungeon or volcano square beside a wall, or a town map-edge square from level 30. Every turn from there to the house counts in full. Without a burner a read in town is still a 5% position; a one-turn burner there costs what it saves only once.
   - Mind the timer trap below: the read adds 800 turns of confusion.
3. **Teleports go where you choose.** Any teleport (scroll, `Z` from level 10, trap, throne) picks its level with one draw: V1 to V3 and V3 to V5 are 25% outcomes, as is each single level up from V5 to town. Seven teleports replace all stair and pit hunting; the rock death of `Z` is steered away. The landing square is two more draws (`rnd(65)`, `rnd(15)`, then the nearest empty square, player.py:830-862), so on a level you have already seen you can also pick where you land (on an unseen one too, by looking at each trial's arrival screen). (verified by experiment: level, then x, then y, from three consecutive draws) A teleport in town never leaves the town, so the way into the volcano is still the shaft; the seven are V1-V3-V5 and five single levels up.
4. **Re-roll a level at its door.** A level does not exist until you first enter it. Burn one draw before answering the stairs/entrance/shaft prompt and it is a different level: canned or not, stairs near or far, 0-2 altars. `steer.py --screen` shows the arrival view of each variant. At turn 0 a Rogue can reach DL1 with offsets 0, 1 (stealth scroll) or 2-3 (missile cast): 3-4 different DL1s per seed before any other burner. (verified: the level is built from the stream position at entry; the Rogue starts with one stealth scroll, `mle` and 1 spell point) Waiting in town for the action-80 tick gives one more.
5. Doors open first time (5/11), trap doors and pits drop you on demand (5/17; 3.2%), spells never fizzle, blows always land, monster damage rolls low. Each is a search of 2 to 30 bumps.
6. Altar: steer every 50-gold prayer to "weapon twice": +2 a turn below +9, and the prompt returns every turn (`.`). (verified by experiment; STRATEGY section 4 says the prompt needs a step off and on, which is wrong) The burner goes before the `.`: once the prompt is up it takes only its own answer keys, and every answer except a refused gift draws.
7. Under Time Stop a turn costs 0 `gtime`, under Haste Self half (player.py:1435-1454). (verified by experiment: 4 rests under Time Stop, 0 turns; 10 rests hasted, 5 turns) Neither draws anything itself, but both change on which of your actions the monsters act, so a fight's draws shift.
   - **Time Stop is free walking and nothing else.** `stp` lasts `rnd(20) + 2*level` actions and the cast itself is free too (the turn's `regen` already sees the timer). While it runs: no `gtime`, no timers, no monster moves, no wandering-monster count. But the square under you does nothing (no stairs, shaft, shop, house, pickup, altar or trap: object.py:288-290), reading, quaffing, dropping and eating are refused (ularn.py:392-436), a swing does nothing, and no spell works, `stp` included, so it cannot be renewed before it ends. Needs level 9 and a book of level 8+ or the genie.
   - Haste Self: `gtime` moves every second action; monsters move only on actions where the haste left is odd (monster.py:1598-1600); every timer and the wandering-monster count still run per action.

## Exploitable for SCORE

1. **The dead-throne ladder: one level per turn from level 30, slower below.** A sit is 1 draw; 4 of 101 positions raise a level (20 teleport you away: skip those trials). The sequence is: bumps, then `.` (the prompt returns), then `s`. The dead throne's prompt is the one that is **not** hidden by an adjacent monster (object.py:344-346). From level 30 that is about 25 key presses and 1 turn per level instead of ~25 turns and 5 teleports: 70 levels in about 70 turns, level 100 = 340M points (see score-wealth.md). (verified by experiment: odds, draw counts, the prompt every turn, free bumps at level 30)
   - **Below level 30 it is not one level per turn** (the first version of this dossier said one potion gives 21-29 levels; it does not). A level-up position is 25 bumps away on average and the free run is 5 bumps at level 1, 14 at level 20, 135 at level 29. The chance to get the level before a bump costs a turn is about `p/(p+q)` with `p = 4/101` and `q = (30-level)/30 * (open neighbours+1)/9`: 16% a turn at level 1, 35% at level 20, 52% at level 25, 84% at level 29, in a one-exit dead end and before counting the confused walk back after a bump that steps you off. Expect 4-6 levels from one potion at low level. Reach the high 20s by other means (kills, raise level, plain sits at 4% a turn) and start the steered ladder there.
   - Keep confusion alive with a steered backward time warp (+800 turns of it, and of Haste) or permanence (needs level 12).
2. **Plusses at one prayer each.** Below +9 a steered gift prayer is always +2. At +9 or more, "weapon twice with at least one success" is 1 position in 42 and two successes 1 in 800: one turn and 50 gold per plus instead of ~40 prayers. A sunsword reaches its cap (+12) in about 8 prayers, a dagger (+23) in about 19 (the caps are value caps from score-wealth.md; the enchant code itself has no limit). (verified: odds and draw counts) A 1-in-42 search needs a long free run: level 30, or several turns of it at lower level.
3. Desecration and the cheapskate insult make demons to order (score-wealth.md): steer the monster roll to a prince (500,000 experience) and away from the 11% crumble. (verified: desecration makes monster `makemonst(level+3) + 8`, which is a prince only when the roll is the top monster of table 12, so only on DL9 or deeper and in the volcano: about 6% of positions; the cheapskate insult is a prince at 29 positions in 60)
4. Books teach what you choose: per from a book of level 15+, wtw from 13+, stp/tel from 8+, hld from 7+, has (Haste Self) from 5+; and every book can also give +1 INT (1 position in 10). The lamp genie gives any spell by name: steer the two rolls. (verified) A spell above your level does nothing when cast: has needs level 6, hld and stp 9, tel 10, wtw and per 12.
5. Level-up rolls: `rnd(3) + rnd((CON-HARD)/2)` HP and `rund(3)` spell points per level (player.py:694-699) can be steered to the maximum when levels come one at a time. (verified: 3 draws a level)
6. Each backward time warp is 800 more turns before the 40,000 limit.

## Traps for the unwary

- **Resting does not re-roll.** A fork that shows a bad result will show it again after any number of quiet turns.
- **Esc is not free.** An aborted `w`, `W`, `r`, `q`, `d`, `e` or `c` costs a turn; at an altar Esc means ignore (1 draw, 29% a monster and Aggravate). (verified by experiment)
- **Butterfly effect.** Changing any earlier key that draws (one more swing, a different spell) invalidates every steering result after it. Steer late, never edit before a steered step, and re-search after any rewind.
- The wandering-monster tick lands in the middle of long sessions and shifts the stream by ~4; `steer.py` replays it correctly, mental arithmetic does not.
- A confused bump below level 30 can walk you off the altar or throne, or swing at a sleeping monster beside you (that also ends Hold). Take trials whose report says 0 burn turns. A "stay" bump brings the square's prompt back: do not use `p`, `d`, `i`, `s`, `o` or `t` as burner keys. If a bump walks you onto an item, its prompt takes your next keys as answers (in the seed-47 trial `rd` then drank an unknown potion).
- **A backward time warp lengthens every running timer, bad ones too**: confusion, Aggravate, haste monster, half damage, itching, blindness all gain 100 turns per mobul (player.py:261-289, 1602-1612). Read it confused below level 30 and you are confused for up to 800 more turns and cannot walk straight. Carry remove curse (shop 2,200, 3 in stock; it ends confusion at the next turn, player.py:1593-1599), or do it at level 30+. (verified by experiment) A forward read (25% of positions) cuts every timer by 100 and ends short ones at once.
- Leaving and re-entering a level adds `(level>>1)+1` monsters every time (9 on V1).
- An adjacent monster hides the altar/throne/fountain prompt, and your answers run as commands. The dead throne, stairs, doors and items still prompt. (verified)
- A prompt that is up takes only its own keys, so a burner cannot go between the prompt and its answer. Burn first, then spend the turn that brings the prompt (`.` or the step onto the square). The answers that get you out of an altar prompt all draw (ignore 1, just pray 1, a gift 2+).
- With the Hand of Fear in your pack, or Scare Monster running, nearby monsters draw every time they move: quiet turns are no longer neutral. (verified by experiment)
- The wandering-monster tick fires in town too: the 80th action of the game puts a monster in town if you are still there, and shops refuse you while it is adjacent. (verified by experiment)
- `-` at the command prompt opens the wizard password prompt, which swallows keys up to Enter (probe: `pm-1<enter>` without a pending altar prompt; verified by experiment: `-abc<enter>` printed "Sorry.", 0 draws, 0 turns). The password would switch on wizard mode, which is not allowed. Send `-` only inside a number prompt.
- `S` saves and ends the game; a restore re-seeds the stream from the start (savegame.py stores no RNG state). (verified by reading; not played)
- Lines of different class groups on one seed are different games (section 2). Compare like with like.
- Never play a record game on a shared `PYULARN_HOME`: all agents have the same uid, so one win there raises everyone's difficulty and closes the shops with a tax bill.

## Open questions

1. Is predicting the stream offline allowed? `random.Random(seed).getrandbits(31)` outside the game reproduces every draw, and the count can be synchronised from visible outcomes. It would replace trial forks by arithmetic, but it reconstructs engine state the player cannot see. This dossier assumes it is **not** allowed; the coordinator should rule. The same goes for choosing a seed with a scan that reads level contents.
2. Does the SPEED goal count `gtime` at the home door? If so, time warp steering dominates everything else.
3. Played only in the small (section 5): a time warp steered to -6 out of 9 positions. Not yet played in a real line: a -8 read and the +800 confusion that comes with it, teleport steering from V1 to V5 and back, landing-square steering next to the cure, and the dead-throne ladder under confusion.
4. Answered for the rule (section 5: `1 / ((30-level)/30 * (open neighbours+1)/9)` bumps on average, measured). Still open: what the squares around real altars and thrones look like. In a room with 8 open neighbours nearly every bump at level 1 is a step, and a confused step toward the square goes astray too, so below level 30 steering at an altar or throne needs one that itself stands in a corridor or dead end.
5. The mimic `^R` burner now works in a probe (section 4): 1 draw per press, no turn, but only on a turn divisible by 10 with a seen mimic on the map, and mimics come only from the monster tables of DL9-DL11 (DL7-DL9 for altar monsters). Not played legally. Under Haste Self each such turn lasts two actions.
6. `explore`, `travel_to` and `fight` choose keys from what they see; the same tool call can press different keys after a re-roll. Logs store the keys, so replays are safe, but a "same plan, different offset" comparison is not like for like.

## Added by the verifier

- **Order inside a turn** (ularn.py:691-727): the prompt of your square and its answer, then monsters move, then your key(s), then `regen` and the wandering-monster count. So the draws of an answer come *before* the monsters' draws of the same pass, and a free bump comes after both.
- **A run key** (`H`, `J`, ...) is several steps, each with its own monster move, tick count and `regen` (action.py:128-142); confused, every step of it rolls a direction.
- Slow monsters move only on even `gtime` and trolls regenerate on even `gtime` (monster.py:719, 1088): under Haste Self or Time Stop the parity stays put for several actions.
- A backward time warp sets the clock behind the bank's last visit: the next visit sees negative elapsed time, pays no interest for the stretch since that last visit, and restarts its clock from the new time (store.py:856-869). Visit the bank before the read if the interest matters.
- `alt` (alter reality) rebuilds the maze of the level you stand on from the stream (424 draws in one probe) and keeps the objects and monsters, scattered to new random squares (spell.py:1164-1238): a layout re-roll without leaving. Not explored further here.
- The college ends confusion as remove curse does (store.py:582-584), but a course costs game time.

## Corrections

Made by the adversarial verifier after reading the code and running throw-away headless probes (engine state set by hand, draws counted with `rngprobe.Probe`; the scripts are in `experiments/rng-determinism/verifier/`). Tags "(verified)" mean read in the code; "(verified by experiment)" mean also measured.

1. **Dead-throne ladder (SCORE 1): "one potion covers 21-29 sits, level 22-30" was wrong.** Below level 30 a free run of bumps averages 4.7 at level 1 (measured 4.6), not the ~25 a level-up needs. Rewritten with the formula and per-level chances; the one-level-per-turn claim now starts at level 30.
2. **Free-run length (section 5, SPEED 1): "about 9 bumps before one walks you off" understated the cost.** A "stay" bump (direction 0) costs a turn as often as a walk-off; the measured free run in a one-exit dead end is 4.6 / 6.3 / 13.3 / 105 bumps at level 1 / 10 / 20 / 29. Formula added. Also added: a bump below level 30 is 2 draws, so bumps alone reach only even offsets.
3. **"Read the time warps standing next to home" (SPEED 2) cannot be steered as written:** the town has no walls, so the free burner does not work beside the house. Replaced by where-to-read rules (no loss while `gtime` >= 800; otherwise the last wall before leaving).
4. **Time Stop (SPEED 7): "neither changes the stream" was too strong and the limits were missing.** Under Time Stop no object, read, quaff, drop, eat, swing or spell works; it is free walking only. Haste and Time Stop shift which actions monsters act on. Both measured.
5. **"Unknown spell code: 0 draws, 0 turns" was misleading:** the prompt asks again and the only free exit is a known spell; Esc costs the turn. Moved out of the free list.
6. **Cast burners "with a known count":** the count holds only when the spell works (1 draw at 1 position in 23; `cstr` 2 when INT fails). Reworded.
7. Numbers: altar ignore brings a monster at 29%, not 30%; a pit draws 1 to 5, not 1 to 4, and drops a light pack 3.2% of turns; a monster drop is +3 draws or more, not +2; the wandering-monster tick and re-entry monsters are 3 draws each in the volcano (no lemming roll); mimics come from DL9-DL11 tables, not "from DL8".
8. The mimic `^R` burner was "not probed": now measured (1 draw per press, 0 turns, turn divisible by 10), and the roll was found to sit in the tile drawing code, so other redraws of a seen mimic draw too.
9. Added what was missing: the Hand of Fear / Scare Monster draws on monster moves; the lemming attack draws nothing; the tick spawns a monster in town; aimed spells roll before the direction prompt; the spell level gate (`3*level + 2`); the prompt-order rule (burn before the turn that brings the prompt); the dead throne is not blocked by adjacent monsters; teleports in town stay in town; the dungeon up-elevator odds.
10. Left as the reader wrote them and not re-checked here: the shop stock counts other than confusion, time warp, remove curse and cookies; the 1-in-41 and 4-in-81 item frequencies; the `ularn.opt` row; the 4-process determinism probe (not re-run; nothing in the code contradicts it).

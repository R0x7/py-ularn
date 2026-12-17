# The random number generator and how to steer it

Read from the source (`pyularn/`, file:line given) and measured with `swarm/tools/rngprobe.py`, a research tool that counts draws on throw-away headless games (not legal in play). "Probe" marks a measured result; the key logs behind them are in `swarm/mechanics/experiments/rng-determinism/`. `swarm/tools/steer.py` is the legal counterpart for play: it searches by replaying a copy of a lab game and reading only the screen.

## 1. The generator

- One shared `random.Random()` (Mersenne Twister) for the whole game: `header.py:18`. `rand()` = `RNG.getrandbits(31)` (:38-40), `rnd(x)` = `rand() % x + 1` (:43-45), `rund(x)` = `rand() % x` (:51-53). Every call is **one draw** whatever `x` is. Nothing else in the engine is random.
- Seeding: `header.set_seed(seed)` seeds and pins `forced_seed` (:29-35), so the clock-based `srand` in `ularn_game.newgame` (ularn_game.py:179-181) re-seeds with the same value. The lab and MCP server always call it (mcp_server.py:208-210; lab.py replays `new_game` each time).
- The state is only "how many draws have been made". Combat, level building, prayers and teleports all read the same stream in order, so **one extra draw anywhere changes everything after it**.
- Seeds `n` and `-n` are the same game (Python seeds an int by its absolute value; checked).

## 2. What else affects a game (replays stay deterministic if these hold)

Probe (`rngprobe.py det`): two key logs replayed in 4 fresh processes with different `USER`, `PYULARN_HOME`, `PYTHONHASHSEED` and start second gave identical screen + RNG state + turn.

| Input | Effect | Reference |
|---|---|---|
| seed, class, difficulty, the keys | the game | |
| class | draws before the first command: Ogre/Wizard 20, Klingon/Elf 19, Rogue/Adventurer/Dwarf/Rambo 18. Classes in one group get the same town and the same stream (probe) | player.py:496-499, 581-582; dungeon.py:560-568 |
| difficulty | none until the first dungeon level: the town is built before `sethard` runs (probe: same town at d0 and d3). Later it changes draws (dungeon.py:196, 206, 216, 711) | ularn.py:272-281 |
| score file in `PYULARN_HOME` | a past win by the same **uid** (`os.getuid()`, not the name) forces difficulty = last + 1 and a tax bill | scores.py:659-677; ularn_win.py:1985-1987 |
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
| Extra monsters on a level you return to | at each re-entry: `(level>>1)+1` monsters, ~4 draws each; the town gets none | dungeon.py:742-746, 734-736 |
| Wandering monster | every `120 - 4*level` time-taking actions, the first at action 80 counted from game start (town included): >= 4 draws | monster.py:245; ularn.py:723-727 |
| Potion/scroll kind of a floor item | level creation (`iarg`) | dungeon.py:632-638 |
| Spell taught by a book, and its +1 INT (1 in 10; the code comment says 40%) | **when read** | scroll.py:310-337 |
| Altar, throne, fountain, chest, lamp, door, trap, pit results | when you answer the prompt / step on it | dungeon_obj.py:137-390, 542-565; object.py:231, 361-401, 459, 667-696 |
| Teleport: rock death (Z only), target level, landing x,y, then the new level if unseen | at the key, in that order | dungeon_obj.py:498-528 |
| Time warp amount | when read: one draw | scroll.py:212 |
| To-hit, damage, monster damage, special attacks | at each blow | monster.py:1240-1246, 1436-1481 |
| Kill gold and drops, chest contents | at the kill / opening | monster.py:1379-1386; object.py:266-277 |
| HP and spell gain of a level-up | when the level is gained: 3 draws per level | player.py:694-699 |
| Monster movement and pathing | **not random** (except lemmings, scared monsters, traps) | monster.py:701, 1058-1059, 755-758 |

## 4. Draw ledger (probed, except shop transactions and rows that cite only code)

The main loop is: object prompt of your square, monsters move, your key, `regen`, spawn timer (ularn.py:691-727). A key that sets `nomove` loops back for another key without any of the rest.

**0 draws, 0 turns:** `i`, `\`, `?`, `g`, `v`, `Q` then `n`, `^R`, space, any unbound key, a step into a wall or off the town map, an unknown spell code, every shop/bank/trading-post transaction, and any object prompt itself (it belongs to the turn already spent). `pm-1<enter>` or a gift larger than your gold at an altar returns to the altar prompt with no draw (dungeon_obj.py:198-203).

**0 draws, 1 turn on a quiet level:** `.`, a step, `w`/`W`/`r`/`q`/`d`/`e`/`c` followed by **Esc (an aborted command still costs the turn)**, wield, wear, `T`, drop, `Z` below level 10, `^`, `P`, `C`. Regeneration draws nothing; a monster walking toward you draws nothing. 52 turns of exploring DL1 used 6 draws.

**Draws:**

| Event | Draws | Reference |
|---|---|---|
| Monster hits or misses you | 1 (damage roll) +1 each for: you invisible, charm, Slayer vs demon, each AC check it fails (`rnd(AC)`), plus the special attack's own | monster.py:1423-1481 |
| Your swing | 1 if `rnd(20)` hits, else 2; +1 damage (none with the lance); +1 Vorpal; +1 vs a lemming (+1 if it breeds) | monster.py:1240-1298, 1350 |
| A kill | +1 gold and +1 direction if the monster has gold; +2 or more for a drop; +3 per level gained | monster.py:1379-1386; dungeon.py:1164, 1242 |
| Lemming moves | 1 each | monster.py:701 |
| Spell cast (1 turn, 1 spell point) | 1 if `rnd(23)==7` (fizzle), else 2 (fizzle if `rnd(18) > INT`), then the spell's own: 0 for pro/dex/chm/hel/cbl/inv/enl, 1 for mle/ssp/sle/web/str/hld/sca/stp/wtw | spell.py:848-1160 |
| Read stealth, time warp, haste monster, spirit/undead protection | 1 | scroll.py:212-258 |
| Read a book | 2 | scroll.py:317-334 |
| Eat a cookie | 1 | fortune.py:73 |
| Altar: just pray `pj` | 1 (+1 per enchant at +9 or armour, more for a monster) | dungeon_obj.py:183-193 |
| Altar: gift of 50 with <= 509 gold | 2 (`rnd(50)`, `rund(16)`), +2 for armour, +1 per weapon call at +9 or more | dungeon_obj.py:211-249; player.py:1156, 1197 |
| Altar: ignore or Esc | 1 (30% a monster) | dungeon_obj.py:267-273 |
| Dead throne sit; throne sit or pry | 1 (+gems) | dungeon_obj.py:287-325 |
| Closed door, `o` | 1, +1 if a trap fires on the failure; `i` draws 0 | dungeon_obj.py:137-158 |
| Standing on an unseen arrow/dart trap or trap door, each turn | 1 until it fires | object.py:667, 680, 696 |
| Pit | 1 to 4 | dungeon_obj.py:542-560 |
| Itching with armour on; clumsiness with a weapon on bare floor | 1 per turn each | player.py:1566-1583 |
| Wandering-monster tick | 4 typical | monster.py:1519-1525; dungeon.py:918-920 |
| **Step into a wall while confused** | **2 draws, 0 turns** (1 draw when `rnd(30) <= level`) | player.py:605-620 |
| `^R` with a mimic in view on a turn divisible by 10 | >= 1 per mimic, 0 turns (not probed) | ularn_win.py:1113-1118; ularn.py:664-668 |

## 5. Burners: shifting the stream

**Waiting changes nothing.** If the next sit, prayer, door or level is bad, it stays bad for as many quiet turns as you like, until the next wandering-monster tick. Probe: DL1 of seed 87 was identical after 0, 5 and 48 turns of waiting at the entrance and changed only after the tick (turn 80, 4 draws). To change an outcome you must burn draws.

1. **Confused wall bump: free.** `moveplayer` rolls `rnd(30)` and, if it exceeds your level, `rund(9)` for a random direction *before* it checks for a wall; hitting a wall sets `nomove`, so no turn passes and the confusion timer does not run down (player.py:605-620, 1447). Probe (seed 87, Rogue level 1): 15 bumps in a row, 30 draws, 0 turns; a DL1 book read after 0..8 bumps taught mle, web, pro, sle, ssp, chm, web, ssp, str.
   - Below level 30 the random direction may be open floor (you move, or attack a monster there: 1 turn) or direction 0 (you stay: 1 turn, and the square's prompt comes back). In a dead end 7 of 9 directions are free, so about 1 bump in 9 walks you out. **From level 30 the roll never exceeds your level: every bump is exactly 1 draw, free, and never moves you.**
   - Played legally in a lab game (seed 47, Rogue, DL1: time warp scroll from 58,8, potion of confusion drunk in the dead end at 5,12, turn 127): `steer.py c47 --burn h --then rd` read the scroll after 0..8 bumps as -2, -4, -2, -4, -2, -5, -6, -5, +1 mobuls. Each backward read left the game at turn 2 (floor 0, plus 2). The third bump cost a turn and moved the player; from the ninth on the player had wandered onto another potion, whose prompt ate the keys.
   - Not yet tried: a cell whose only non-wall neighbour is a closed door. A random step onto the door costs a turn, and answering `i` puts you back with no draw (object.py:556-561), so nothing can walk you away.
   - Sources: potion of confusion (shop: 350 gold, 2 in stock, store.py:156; 1 in 41 random potions; lasts `20 + rnd(9)` turns, potion.py:254); shrooms (pad, 1,000; 31-40 turns, object.py:795); umber hulk and type IV demon lord hits (monster.py:586). Timers add up.
   - Confusion is in the list of timed effects (player.py:288): each mobul a time warp goes back adds 100 turns of it and permanence adds 99,999 (player.py:1602-1612; spell.py:1242).
   - While confused, directional spells are refused (spell.py:407-412) and below level 30 walking is mostly random. Use it standing still.
2. One-turn burners with a known count: `pj` at an altar (1), eating a cookie (1; shop 100 gold, 3 in stock), the Rogue's stealth scroll (1), a closed door (`o` 1 or `i` 0), `cpro` (2), `cstr` (3). Mixing 2- and 3-draw casts reaches any offset >= 2.
3. Passive: an attacking monster next to you (>= 1 a turn), an untriggered trap square (1 a turn), itching or clumsiness (1 a turn).
4. Coarse: leave and re-enter a level (~4 draws per added monster, and it adds monsters), or wait for the tick.

## 6. Odds per stream position (what a steered player gets every time)

| Outcome | Chance at a random position | Reference |
|---|---|---|
| Time warp back 8 mobuls / back 6 or more / any back / forward 1 | 5% / 25% / 75% / 25% | scroll.py:212-214 |
| Teleport target, dungeon: `level-2 .. level+2` | 20% each | dungeon_obj.py:512 |
| Teleport target, volcano: `level-1 .. level+2` (V1-1 = town, above V5 = V5) | 25% each | dungeon_obj.py:519-525 |
| `Z` kills in rock (no wtw) | 2/151 | dungeon_obj.py:498 |
| Up elevator in the volcano lands in town from V2 / V5 | 1/2 / 1/5 | dungeon_obj.py:588-592 |
| Closed door opens | 5/11 | dungeon_obj.py:137 |
| Unseen trap door, arrow, dart fires / teleport trap fires | 5/17 / 6/11 | object.py:459, 667-696 |
| Pit drops a light pack (`9*DEX - weight >= 70`); with 0 damage | 3.1%; 0.6% | dungeon_obj.py:542-555 |
| Spell works | `22/23 * min(1, INT/18)`. INT 18+ still fizzles 1 time in 23 (STRATEGY says never) | spell.py:848 |
| Your blow lands | `rnd(20) < AC_m + level + DEX + WC/4 - 12 - HARD`, else 4/71 | monster.py:1235-1240 |
| Gift prayer: weapon twice / armour twice / +3 AC / nothing | 1/8, 1/8, 1/2, 1/4; at +9 or more each weapon call also needs `rnd(10) = 10` | dungeon_obj.py:239-249; player.py:1197 |
| Just pray: monster / weapon / armour / AC | 12%, 5%, 5%, 5% | dungeon_obj.py:183-193 |
| Dead throne: level / teleport | 4/101, 20/101 | dungeon_obj.py:325-333 |
| Lamp rub grants a spell you name | about 18% at low level (`rnd(100) <= 90`, then `rnd(100) + level/2 > 80`) | object.py:361-390 |
| Book of level `a`: `a <= 3`: spell `rund(splev[a]+1)` (a=1: 0-4, 2: 0-7, 3: 0-11); `a >= 4`: `rnd(splev[a]-9)+9` (4: 10-15, 8: 10-30, 13: 10-36 incl. wtw, 15+: 10-38 incl. per) | uniform in the range | scroll.py:314-325; spell.py:81-95 |
| New level: canned; exactly k altars (k = 0, 1, 2); a throne; a given unique | 51%; 1/3 each; 1/2; 7/120 | dungeon.py:298, 601-604, 685 |

Searching costs about `1/p` bumps, not turns.

## 7. Tools

- `python3 swarm/tools/steer.py NAME --burn l --then 'rd' --want 'Spell "(hld|wtw)"' [--avoid R] [--max 40] [--at N] [--screen] [--all]`: for k = 0..max, replays a copy of lab game NAME, presses the burner k times, does the action, and matches what the game prints. Reports turns spent and whether the burner moved you. Legal play (keys in, screen out); the real game is untouched. 13 trials of a 60-key game: 1 second.
- `python3 swarm/tools/rngprobe.py keys|det|start|test`: draws and turns per key, determinism check, draws before the first command. Research only. `--log FILE [--at N]` starts from a lab log.

## Exploitable for SPEED

1. **A free burner makes every roll a choice.** Buy the 2 potions of confusion (700 gold), stand in a dead end, and search with `steer.py`. Everything below follows from it. Below level 30 expect about 9 bumps before one walks you off, which is enough for outcomes of 10% or better; rarer ones need level 30, a door cell, or a few turns. Before you have a potion, a cast (2-3 draws) or `pj` (1 draw) does the same at one turn each.
2. **Time warp: 5% of positions give -800 turns, and `turns` is `gtime`** (mcp_server.py:416; lab `verify` reports it). Steered, each scroll is -800 +2 (the read and an inner `regen`, player.py:1614); `gtime` floors at 0 (scroll.py:217-219). Read them standing next to home with the cure (mind the timer trap below). Shop: 2 at 5,000; 4 in 81 random scrolls. A game of under 1,600 turns then ends near turn 2-10.
3. **Teleports go where you choose.** Any teleport (scroll, `Z` from level 10, trap, throne) picks its level with one draw: V1 to V3 and V3 to V5 are 25% outcomes, as is each single level up from V5 to town. Seven teleports replace all stair and pit hunting; the rock death of `Z` is steered away. The landing square is two more draws (`rnd(65)`, `rnd(15)`, then the nearest empty square, player.py:830-862), so on a level you have already seen you can also pick where you land.
4. **Re-roll a level at its door.** A level does not exist until you first enter it. Burn one draw before answering the stairs/entrance/shaft prompt and it is a different level: canned or not, stairs near or far, 0-2 altars. `steer.py --screen` shows the arrival view of each variant. At turn 0 a Rogue can reach DL1 with offsets 0, 1 (stealth scroll) or 2-3 (missile cast): 3-4 different DL1s per seed before any other burner.
5. Doors open first time (5/11), trap doors and pits drop you on demand (5/17; 3.1%), spells never fizzle, blows always land, monster damage rolls low. Each is a search of 2 to 30 bumps.
6. Altar: steer every 50-gold prayer to "weapon twice": +2 a turn below +9, and the prompt returns every turn (`.`).
7. Under Time Stop a turn costs 0 `gtime`, under Haste Self half (player.py:1435-1454); neither changes the stream.

## Exploitable for SCORE

1. **The dead-throne ladder at one level per turn.** A sit is 1 draw; 4 of 101 positions raise a level. With free bumps that is about 25 key presses and 1 turn per level instead of ~25 turns and 5 teleports: level 100 (340M points, see score-wealth.md) in about 100 sits. One potion covers 21-29 sits; by then you are level 22-30 and from 30 bumps cost nothing and cannot move you. Keep confusion alive with a steered backward time warp (+800 turns of it, and of Haste) or permanence.
2. **Plusses at one prayer each.** Below +9 a steered gift prayer is always +2. At +9 or more, "weapon twice with at least one success" is 1 position in 42 and two successes 1 in 800: one turn and 50 gold per plus instead of ~40 prayers. A sunsword reaches its cap (+12) in about 8 prayers, a dagger (+23) in about 19.
3. Desecration and the cheapskate insult make demons to order (score-wealth.md): steer the monster roll to a prince (500,000 experience) and away from the 11% crumble.
4. Books teach what you choose: per from a book of level 15+, wtw from 13+, stp/tel from 8+, hld from 7+, has (Haste Self) from 5+; and every book can also give +1 INT (1 position in 10). The lamp genie gives any spell by name: steer the two rolls.
5. Level-up rolls: `rnd(3) + rnd((CON-HARD)/2)` HP and `rund(3)` spell points per level (player.py:694-699) can be steered to the maximum when levels come one at a time.
6. Each backward time warp is 800 more turns before the 40,000 limit.

## Traps for the unwary

- **Resting does not re-roll.** A fork that shows a bad result will show it again after any number of quiet turns.
- **Esc is not free.** An aborted `w`, `W`, `r`, `q`, `d`, `e` or `c` costs a turn; at an altar Esc means ignore (1 draw, 30% a monster and Aggravate).
- **Butterfly effect.** Changing any earlier key that draws (one more swing, a different spell) invalidates every steering result after it. Steer late, never edit before a steered step, and re-search after any rewind.
- The wandering-monster tick lands in the middle of long sessions and shifts the stream by ~4; `steer.py` replays it correctly, mental arithmetic does not.
- A confused bump below level 30 can walk you off the altar or throne, or swing at a sleeping monster beside you (that also ends Hold). Take trials whose report says 0 burn turns. A "stay" bump brings the square's prompt back: do not use `p`, `d`, `i`, `s`, `o` or `t` as burner keys. If a bump walks you onto an item, its prompt takes your next keys as answers (in the seed-47 trial `rd` then drank an unknown potion).
- **A backward time warp lengthens every running timer, bad ones too**: confusion, Aggravate, haste monster, half damage, itching, blindness all gain 100 turns per mobul (player.py:261-289, 1602-1612). Read it confused below level 30 and you are confused for up to 800 more turns and cannot walk straight. Carry remove curse (shop 2,200, 3 in stock; it ends confusion at the next turn, player.py:1593-1599), or do it at level 30+.
- Leaving and re-entering a level adds `(level>>1)+1` monsters every time (9 on V1).
- An adjacent monster hides the altar/throne/fountain prompt, and your answers run as commands.
- `-` at the command prompt opens the wizard password prompt, which swallows keys up to Enter (probe: `pm-1<enter>` without a pending altar prompt). The password would switch on wizard mode, which is not allowed. Send `-` only inside a number prompt.
- `S` saves and ends the game; a restore re-seeds the stream from the start (savegame.py stores no RNG state).
- Lines of different class groups on one seed are different games (section 2). Compare like with like.
- Never play a record game on a shared `PYULARN_HOME`: all agents have the same uid, so one win there raises everyone's difficulty and closes the shops with a tax bill.

## Open questions

1. Is predicting the stream offline allowed? `random.Random(seed).getrandbits(31)` outside the game reproduces every draw, and the count can be synchronised from visible outcomes. It would replace trial forks by arithmetic, but it reconstructs engine state the player cannot see. This dossier assumes it is **not** allowed; the coordinator should rule. The same goes for choosing a seed with a scan that reads level contents.
2. Does the SPEED goal count `gtime` at the home door? If so, time warp steering dominates everything else.
3. Played only in the small (section 5): a time warp steered to -6 out of 9 positions. Not yet played in a real line: a -8 read and the +800 confusion that comes with it, teleport steering from V1 to V5 and back, landing-square steering next to the cure, and the dead-throne ladder under confusion.
4. How long is a free run of bumps at level 1-29 on real altar and throne squares (it depends on the walls around them)? If short, dig in with the nearest dead end and accept a few turns.
5. The mimic `^R` burner is read from the code only (mimics appear from DL8).
6. `explore`, `travel_to` and `fight` choose keys from what they see; the same tool call can press different keys after a re-roll. Logs store the keys, so replays are safe, but a "same plan, different offset" comparison is not like for like.

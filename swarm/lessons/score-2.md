# score-2: lessons

## Leg 1

Line: main game `score-2` = fork of score-volcano at its mark farm-spot (action 2404, turn 924, V3 (26,1),
level 100). Idea: more clock from FLOOR time-warp scrolls, harvested from levels made to order.

### Mechanics (read in the source, checked in play)
- The 40,000-turn limit is only checked at the house door (store.py: gtime > TIMELIMIT there = the daughter is
  dead). A time warp is `cdiv(rnd(1000) - 850, 100)` mobuls (0 becomes +1): -8 needs rnd <= 50 (5%). gtime floors
  at 0, so a read only pays in full with gtime >= 800. score-volcano read its two at turn ~400: half was lost.
- At level 100 every scroll and potion type is known (player.py ~line 725), so stepping on a floor scroll prints
  its name ("You find a magic scroll of time warp"); from afar it is only "a magic scroll".
- Every new level has rnd(5)+3 scrolls, each time warp with 4/81, create artifact with 5/81. A level is built at
  first entry from the stream: k x `cpro` (1 action = half a turn under haste, 2 draws, SP stays at 97 at
  level 100 whatever k) before the `Z` that enters it gives another level. Trials over k (forklab) with an enl
  tour and a walk over every scroll find a level with 2 time warps in ~30-60 variants (V4 k=34, V5 k=32 here).
- Create artifact = `something()`: 4/37 scroll x 4/81 time warp = 0.55% per read, but steerable: k x cpro before
  the read, trial, step on the new adjacent scroll. First test: a time warp at k=3. So every create-artifact
  scroll is worth a time warp too (carry them, steer them: labs/score-2/scripts/steer_ca.py).
- Z (level >= 10): dungeon level L goes to L-2..L+2 (clamped to 0..15, 0 = town); volcano V(n) to n-1..n+2
  (V5 only to V4/V5; V1 can reach town). Town Z stays in town. All steerable by k x cpro (zto.py).
- V5 invisible trapdoors are death ("fell through a trap door to HELL"), the amulet of life preservation did not
  save it: on V5 only play keys a trial walked.
- The pack holds 26 items: drop junk early (one item per square: step, drop; a read on a square with an item
  leaves its prompt up and the next keys are eaten).
- Farm rate check (volcano farm.py, NOHLD=1 DEX=1, 600 batches on a fork at farm-spot): 776,000-780,000 exp per
  turn (2.57 turns a batch) against 726,000 without dex.
- vpr on an altar makes 4 princes per altar in the 3x3 around you (spell.py vaporize_rock): with TWO altars in
  reach (stand on one altar next to the other) a cast makes 8, which fill all 8 neighbours (createmonster needs a
  non-wall square without a monster). DL levels have rund(3) altars; the harvest found a level 7 with altars at
  (32,11),(33,11) (k=61). Untested as a farm yet.

### Tools (labs/score-2/scripts/, all on swarm/tools/forklab.py)
- `harvest.py GAME KMAX`: automatic "levels made to order for time warps": per level 4 `scan_z.py` workers try
  k = 0..KMAX burners + Z (or the walk to the town entrance + g), survey each variant that lands on an unvisited
  level (enl tour + walk onto every scroll, in trials), then `apply.py` plays the best for real (TW + 0.9 CA).
  ~2-4 minutes a level; resumable through visited.json. Results: 1-2 TW per level.
- `collect()` in h.py walks onto squares through walls by trial chains and routes around monsters the map does not
  show (a step into one is a hit: blocked square, re-route). Use it for any "walk there blind" job.
- `zto.py GAME LEVELS`: the least k x cpro + Z that lands on one of LEVELS, played for real.
- `readtw.py`, `steer_ca.py`: steered time-warp reads (-8) and create-artifact -> time warp.
- Pitfalls: a lab action is one keys() call (a whole level's walk can be one log line); a prompt on your square
  eats burner keys and "cpro" READS a scroll there ('r'); compare inventory entries with their slot letters;
  4 ForkLab processes on one game are fine but start them seconds apart (Local() races on makedirs(home)).
- Speed: a variant survey costs 2-60 s (longer prefixes and blocked walks cost more); the prefix is replayed
  in every forked child, so keep k moderate (<= 100) and use more processes rather than longer k.
- Main-game farm (score-2, V3 (26,1), NOHLD=1 DEX=1 volcano farm.py in 280 s chunks, labs/score-2/scripts/farmloop.sh):
  779,968 exp per turn over 14,400 turns (5,622 batches per 280 s chunk); turn 1,454 -> 39,000 in ~13 minutes of
  wall clock. The farm is not the bottleneck of a score line; the clock is.
- steer_ca.py found no hit in k <= 200-300 at the V3 farm square (26,1) or inside the rock of DL13 (1,1)-(1,2):
  `something()` only puts an item on a neighbour that is not wall and holds no item. Steer create-artifact scrolls
  standing on open floor with free neighbours (the one hit came at k=36 with an open neighbour).
- Harvest numbers: turn 924 -> 1,454 (530 turns incl. two trips town <-> V3 and all burners) gave 17 time warps
  in the pack (+3 create-artifact) = up to 13,600 more farm turns (~10.6 billion exp). Ratio ~25:1.
- PITFALL (cost a rewind): the lab's brief "messages" keeps old lines. readtw.py first matched the previous
  read's "backward in time by 8 mobuls" and read every second scroll unsteered (-2..-7). Judge a trial by a state
  change (here: the clock fell by >= 700) and by the LAST message only. Rewound the main game to the mark farm-ok
  (action 77,543, turn 39,000) and read all 15 again: every one -8 (k = 1..25 cpro burners, one needed k=132).
- Result of leg 1: at turn 39,000 the main game had 29.64 billion exp (already above the record if won then),
  then 15 time warps took the clock to ~27,000 for a second farm to 39,000 (~ +9.4 billion).

## Leg 2

Result: verified wins 38,900,220,079 (turn 39,090), 48,744,246,637 (turn 39,864) and **54,902,268,909** (turn 39,911), both in forks of the
main game; record in swarm/records/score-2.json (+ .log.jsonl.gz, gzip: the log is 20+ MB).

### Mechanics and numbers (checked in play)
- Endgame from the V3 farm spot to the win in 64-88 turns (`labs/score-2/scripts/eg.py`): steered Z (k x cpro) to
  V5 directly from V3, `calt` (moves Lucifer off the cure), enl tour, trial-walk onto every potion, steered Z
  V5->V4->V3->V2->V1->town (each 0-15 burners), go home. So farm to 39,800 or later, not 39,300.
- Every DL level (1-15) can be made to order once; leg 1 + 2 took 2-3 TW from most levels. DL15 (canned map) still
  has random objects: 2 TW + 1 CA at k=46. All DL levels are now visited in this game.
- Create-artifact -> time warp: `createitem` puts the item on a random NON-WALL, ITEM-FREE neighbour; with none
  free nothing is made. Gold piles count as items: on the farm spot (26,1) the steering failed 500 times until the
  gold on (25,1), (27,1), (27,2) was walked over (picked up); then 7 of 7 CA hit within k <= 270 (311 turns total).
- Timed effects run per ACTION and a farm turn is 2 actions under haste: after 16 more time warps (+12,800 to every
  effect) the level-94..99 perks had 22,000 actions left for 12,600 farm turns (25,000 actions). `cper` made them
  permanent (a single cast; per is then forgotten). Check effect_turns before a long farm.
- RENEWABLE TIME WARPS: monsters orc, nymph, elf, troglodyte, troll, rothe, violet fungus, platinum dragon, gnome king
  and red dragon ALWAYS drop something(level) when killed (monster.py dropsomething): 4/37 scroll x 4/81 time warp =
  0.53% per kill (0.62% on DL1-3, where 4 in 32 objects are scrolls), steerable by burners before the killing swing.
  The drop also needs a free non-wall item-less neighbour of the dead monster's square: the sleeping dragons around
  the V3 spot sit among walls and gold and 3 of 4 gave nothing in 400 tries. At V3 `cre` makes makemonst(12):
  ids 47-56, 2 of 9 are dragons that drop.
- V3 after a long absence is full of sleeping wanderers (dragons, nagas, worms): walking back to the spot cost
  73-96 turns of hits on sleepers.

### Tools (labs/score-2/scripts/)
- At 100k+ actions every game load (daemon or ForkLab) costs ~2 minutes: put many steps in ONE process.
  `zchain.py GAME STEP...` (steered Z to level lists, DUNGEON, VOLCANO, SPOT, KEYS:.., CA/CAHERE:K, TW, MARK:x),
  `harv2.py` (whole DL harvest in one process: 6 levels in ~25 min), `eg.py` (endgame), `droptw.py` (drop TW),
  `cycle.sh` (droptw -> spot + reads -> farm, in rounds).
- To fork a game whose daemon is busy (farm running), call `Game.fork` on an object made with Game.__new__ and
  .dir set: fork only reads log.jsonl.
- A Bash tool call is cut at ~2 minutes: nohup everything longer and poll.
- THE DROP FACTORY (best clock source found): on DL1 stand on open floor, steer `cre` (k x cpro, k 0-10) until
  it makes a troglodyte or nymph next to you (cre = makemonst(level+1)+8: ids 9-19 on DL1, 2 in 11 drop; at V3 it
  makes ids 55-64, mostly invisible demons: useless there), then steer k x cpro + the killing swing (one swing at
  level 100) + a step into its square; a new scroll on a neighbour, step + `t`, the trial checks the pack's
  time-warp count. Measured: 10 time warps in ~600 turns on DL1 (~60 turns each, 61-862 keys), each worth 800 farm
  turns (~620 million). Wall clock ~30-60 s a time warp. `labs/score-2/scripts/droptw.py GAME N KMAX`.
  The area fills with junk drops: move on to fresh open floor (droptw does; an item square's neighbours are useless).
- PITFALL that cost a pipeline: standing ON an item square, every turn-taking key brings its take-prompt back and
  the NEXT key is eaten (so k x "cpro" + "Z" or + "r?" steers garbage: "no -8 within 400", "zto: none"). Step off
  item squares before any steering (zchain.py and droptw.py now do a check trial and step off).

## Leg 3
- RECORD 85,155,805,830 (turn 39,922, fork score-2-win4, verified): one more round of the drop factory, 56 time warps
  made IN TOWN (clock 41,674 -> 985), farm 1,016 -> 39,800 at ~779,000 exp a turn, endgame 121 turns.
- THE PACK HOLDS 26 ITEMS (player.IVENSIZE) and scrolls do not stack: with a full pack the drop factory cannot pick
  up its time warp and every target fails "no TW within 400" (~3 min wall clock each).  Read the time warps in
  batches of <= 20 (labs/score-2/scripts/round3.sh loops: droptw <= 20, read at -8, until the clock is spent).
- The drop factory works in TOWN: cre there makes troglodytes too, and the town has large open floor.  DL1 is a maze
  (little open floor around the stairs): only 3 TW there before "no open floor reached".  Use town.
- cre in town leaves lots of small monsters about (lemmings, kobolds, gnomes, hobgoblins, jackals).  The kit's town
  walks (enter_volcano, enter_dungeon, go_home) refuse with monster_adjacent / stop with monster_appeared: kill the
  adjacent monster (one swing at level 100) and call the walk again, in a loop (zchain.py, eg.py do it now, <= 25
  tries; the walk to the volcano took 27 turns, go_home 6 tries).
- A platinum dragon can wander next to the farm spot and stop farm.py ("no kill with n"); a restart clears it.
- Wall clock per round (~55 TW): drops ~1-1.5 h, farm ~40 min, fork + endgame + verify ~15 min.  Each round adds
  ~30 billion; the number of rounds is limited only by wall clock.

## Leg 4
- RECORD 86,756,308,837 (turn 13,678, fork score-2-alt, verified): a short test fork of the main game (town, turn 11,630,
  85.16 billion) went to DL7, farmed 400 batches with two altars and went home: the farm test itself beat the record.
- TWO-ALTAR FARM, measured: on DL7 (altars at (32,11),(33,11)) stand at (32,12), a wall square next to BOTH altars
  (wall walk).  The first vpr vaporizes the walls around (dungeon levels allow it; V3-V5 do not), and each altar in the
  3x3 makes 4 princes: 8 sleeping invisible princes on all 8 neighbours.  878,638 exp a turn (400 batches, 4.55 turns
  a batch of 8 = vpr + 8 swings + dex upkeep) against 779,968 at the V3 spot: +12.6%, ~+3.8 billion a 38,800-turn farm.
  Do not stand ON the altar: its pray/desecrate prompt comes back after every action and eats keys.
  labs/score-2/scripts/farm2.py = score-volcano farm.py with SPOT/FKEYS from the environment (8 directions).
- That farm is near the ceiling: 9 actions per 8 princes (1.125 actions a prince), DEX makes every swing land, haste
  gives 2 actions a turn.  The only lever left is the clock (time warps = wall clock).
- Home from DL7 costs ~150 turns (steered Z 7->5/6->3/4->1/2->town, the town walk to the volcano through the cre
  leftovers, then eg.py from V1): zchain.py G 5,6 3,4 1,2 H VOLCANO, then eg.py (labs/score-2/scripts/t_eg7.sh).
- The order of drops and farm does not matter for the final score: every time warp read at >= 800 adds 800 farm turns
  (~700 million at 878k) whenever it is made.  So bank a win whenever a farm stretch ends; drops can wait.
- Wall clock under load (the box at load 9-10): a game load of 220k actions takes 2-5 min, a drop-factory time warp
  ~6-9 min (was ~1 min).  The town walk to the dungeon ran out of 25 tries once in the crowded town: now 60.
- Tools: never edit a running bash script (bash reads it as it runs): copy it under a new name, kill the old parent shell,
  and have the new one wait (pgrep) for the old one's running python step.  record.py writes the record only if verified
  and higher.  zchain.py has WALK:x,y.
- RECORD 115,183,302,559 (turn 39,923, fork score-2-win5, verified): 9 more drop TW (clock 12,627 -> 5,524), then the
  DL7 two-altar farm from turn 5,569 to 39,802: 877,491 exp a turn over 34,233 turns (+30.0 billion), endgame 121 turns.
- Under a lighter load the two-altar farm did 3,269 batches (~15,000 turns) in one 280 s chunk.
- A collect()/WALK onto a wall square next to an altar can end ON the altar (the walk stops at the prompt square): check
  the position after any walk before farming; (33,12) works as well as (32,12) (both touch both altars).
- eg.py once arrived on V5 where the potion walk was blocked at the first step ("blocked at (50,6)", no cure).  Rewinding
  the fork to the action before that Z and pressing one `cpro` burner gave another V5 arrival and a 51-turn cure walk
  (labs/score-2/scripts/eg_retry.sh).  Keep >= 150 turns of margin for the endgame from DL7 (used 121).
- Drop factory in the much-used west of town: 9 TW vs 33 failures ("no TW within 400"); leg 3's batches there ran
  18-20 vs 8-12.  An area gets used up: move to fresh floor.
- Round 6 (started end of leg 4, east town x 50-62): 5 TW vs 12 failures in the first 45 min at load ~10.  The drop
  factory's success rate fell from ~70% (legs 2-3) to ~30-45% this leg in both town halves; the cause is not found (pack
  had room; hp full).  Worth a look: log the k-range and whether any scroll appeared at all in the failed 400 trials.

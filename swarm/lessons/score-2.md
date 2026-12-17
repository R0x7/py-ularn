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

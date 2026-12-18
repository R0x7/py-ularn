# Lessons of the line speed-4

## Leg 1

Result: verified win in **17 turns** (swarm record was 36), Rambo seed 21053, 251 keys, 0 rewinds, score 66225,
game labs/speed-4-d.  Record swarm/records/speed-4.json.  FLOOR.md's A1 played to the end: once the first
Time Stop runs (t17), the cure, the climb and the home cost **0 turns**.

What made it work
- **The V5 map is a choice.**  The first arrival on V5 draws its canned map (rund(20)).  Under the stop, the
  descent Zs are steered by free bumps, so try many descents and identify the map from the V5 views (merge
  the known map over a few probe Zs that stay on V5, keep maps with 0 wall mismatches).  The FLOOR S3 descent
  gave map 4, which is a trap (below).  `hhhhhhZhhhhhhhhhZ` gave map 12 with 35 ticks left.
- Good maps for a stop chain: the cure in a door-sealed room with no monster next to it: 6, 12, 13
  (map 12: 61-square room, 3 monsters, none within 3 of the cure).  Smart monsters behind closed doors never
  move (no path); only Lucifer (walks through walls) and dumb ones (greedy, blocked by walls) do.
- Lucifer is invisible (no Eye of Larn) and never shows in the monster list: track him by his rule.  Two
  boundaries from a square 4 away (19,9) put him at (17,7), 2 from the cure, off the approach.
- Order at a boundary: floor prompt first (take the cure with `t`), then the monsters move, then the recast.
  So the cure is taken before anyone can hit you.
- Steering a recast: the bump key does not matter (all keys draw the same numbers); only how many draws.
  If the first bump strays at a square, use walk-back prefixes (2-3 keys that come back to the same square;
  each costs ticks, not turns) to shift the stream.  Each boundary search found a 39-44 tick recast.
- Confused walks under the stop: a beam over single keys (8 directions, depth 14) reaches a target ~5-8
  squares away in ~10-13 ticks.  Greedy one-step search gets stuck when every first key strays the same way.
- Climb: from V5 each Z goes up 1/4; 31 bump counts per level always held an up-Z.  From V1 the town Z can
  be chosen by landing distance to home (8,10): (10,8) found with a 2-Z chain.
- Ticks were never short: 4 casts (t17 stop + 3 recasts) for the whole game, 6 SP left of 9.

Map 4 (what not to do): cure (32,14) is a dead end with 3 open neighbours on a door-sealed ring of 26
squares holding 9 monsters (red dragon and silver dragon on two neighbours, two xvarts frozen at odd gtime).
The ring's smart monsters move only while you stand in the ring; a model of movemonst (ringsim.py) found no
lure sequence that clears the neighbours without a dragon breath (26-45 vs 35 HP).

Pitfalls: the cure is listed as "a magic potion" (unidentified); the town level is named "H"; slow monsters
(xvart) never move when gtime is odd, which is the whole chain at t17.

## Leg 2

Angle R1 (seed scan for the acid recipe).  No new win; the record stays 17 (21053).
- **21053 is the only known pad seed.**  The 37 book-kill seeds of speed-2's scans (kill by t16): a look-around
  by forks (every move string <= 4 keys after the kill) shows no pad within 4 of the kill for any other seed.
  New scan (labs/speed-4/scripts/scan4.py, shaft <= 6, kill by t9, look-around <= 3 keys): 39 kills in
  ~16k seeds, 0 pads near a kill.  Pad near a kill is ~1 in 40+ kills; with a book or lamp as well, rarer.
- **Lamp = free stp.**  Seed 1010589: `uuuulcl` bronze dragon at t6 (CL10), brass lamp next to the kill, `h r`
  genie at the first rub, name `stp` (free), casts fail, fail, work: **first Time Stop at turn 9**.  The genie
  skips the 1/29 of a book entirely.  But no pad: unconfused, the rest of the chain cannot be steered (below).
- **Under the stop nothing draws but Zs** (unconfused): hitmonster returns at once under the stop
  (monster.py:1223), so swings at frozen monsters are NOT burners (swinging 0-22 times gave identical Z
  landings); casts are refused before drawing.  The Z chain after an unconfused stop is one fixed sequence.
  Each innate Z also has 2/151 death in rock (it calls oteleport(1)).  Confusion is what makes the chain.
- Before the stop, with no monster near, nothing draws between casts either: each cast attempt (or cmle) eats
  the same draws whatever you do between, so the turn of the first working cast is fixed by the opening.
- Drop + stay for a pad drug is forced: blocked moves never reach the loop top (ularn.py:711-714), so they
  cannot clear dropflag.  Floor-prompt answers (`i`, `r`, `d`) are free.
- LSD raises INT by 2 (casts 26.6% for Rambo), cocaine by 33 (casts ~96%).  The pad rolls on every new level
  of index >= 4 until placed.  Potions near kills were charisma, fire resistance, monster detection.
- 21053's floor-book order (pad first, read the book at its floor prompt after 2 confused steps) also gives 16
  on paper, but free bumps are rare on (31,9)/(30,10); the search found only `gen` reads by t16.

## Leg 3

Result: verified win in **9 turns** (record was 17), Rambo seed 1040499, 0 rewinds, 293 keys, score 50325,
game labs/speed-4-w, swarm/records/speed-4.json (the old 17 is in labs/speed-4/out/record17.json).
- **Confusion is for sale.**  The DND store stocks two potions of confusion at 350 (page 3 `a`).  Under the first
  stop a Z from V1 reaches town 1/4 of the time; stand on the store at the boundary, buy (shop time is free),
  recast.  The potion is then in the pack: quaff is refused under the stop and costs a turn at TS 0, so this
  route wins at t_stop + 1.  Gold came free on the kill-to-book path (700).  FLOOR.md's confusion list (floor
  potion, pad, blows) missed the store.
- Book-kill reads: of 34 book/lamp kills only 1040499 (stp, stop t8) and 1010589 (lamp, t9) give an early stop.
  The read is the same spell whatever the waits; the failed casts before the stop are fixed too.
- Unsteered recasts: pick the number of Zs before the boundary (each Z draws); only n=3 of 4 worked at the store.
- **Lure through a wall.**  Monsters move only inside x+-5, y+-3 of you.  Stand at (18,4) on map 12, the corridor
  above the cure room (6 walls: free bumps), 3 from Lucifer: two boundaries move him 2 steps off the cure; then
  Z into the room and walk onto the cure.  Room monsters with no path to you do not move.
- Boundary squares need walls: at TS 0 a confused bump that strays onto floor is a real turn (and here, death).
  Confused walks and Z landings coalesce: search by draw count (long bump runs, prefixes) not by key choice.
- HP 3 was enough: nothing adjacent at any boundary start; a monster arriving next to you does not hit before
  the recast.  SP was exact (5 after the first stop: store, V1, lure, lure, cure).

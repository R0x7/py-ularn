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

## Leg 4

Result: verified win in **8 turns** (record was 9), Rambo seed 1040499, 0 rewinds, 298 keys, score 50675, game
labs/speed-4-n2, swarm/records/speed-4.json (the 9 is in labs/speed-4/out/record9.json).
- **A spirit naga at a boundary is free confusion.**  Under the first (unconfused) stop, walk next to a spirit naga
  and run the stop out: at the boundary the naga attacks before your recast; its special 11 confuses you for 0
  turns.  On 1040499 the first try of ztree + naga probe (ztreen.py) found it on V1 (19,5) after the heroism
  boundary: confused, HP 2, the plain recast worked.  No store, no pack potion, no quaff: the win is at t_stop.
  FLOOR.md's family N assumed the naga blow before the stop; it works after the stop too, at any boundary.
- The rest is the leg-3 chain: steered Zs to V5 map 12, two lure boundaries at (18,4), the cure, the climb.
  SP was exact again (5 after the first stop: heroism boundary, naga boundary, lure, lure, cure).
- Pick descents by the TS left at the lure square, not just by the map: the first map-12 descent left TS 13 and no
  Z reached row 4 west of x=29.  desc12.py (descent + Z into the corridor) found `hZhhhhhZZ` + `Z` with TS 14 at
  (24,4).  Confused walks coalesce (h, y, b give the same squares): a 2-key beam (move + wall bump) found the path.
- Monster movement draws nothing; hits, swings, kills (level-up rolls), casts and Zs draw.  So the read and the
  pre-stop casts are fixed per seed only when no monster fights you: on 22319 killing a green dragon first turned
  the stp read into vpr.  On 1040499 every one-turn action before the cast (33 tried) leaves the stop at t8.
- Book/lamp pools (near-bg3, near-bg, scan4, kills): only 7 CL>=9 kills with a book within reach by t7, all dead.
  bookpipe.py (kill, BFS, read/rub, casts) is the scan; ~140-190 seeds/min per process, ~1 kill per 550 seeds.

## Leg 5

No new record (line and swarm stay at 8).  But the scan found the first t7 stop, and that stop has free confusion
at t7: Rambo seed **10655512**, game `labs/speed-4-s7` (marks conf7, stop2; keys in labs/speed-4/NOTES.md).
- `kch`: lance kill at t2, 5 steps to a book, read `stp` at t7, the first `cstp` works (TS 38).  Nine Zs
  reach V4, a walk + stays put you on a floor potion at the boundary: `d` is confusion (family B, 0 turns), the
  plain recast works.  At t7: TS 24, confused, HP 25, SP 10.  A 7-turn win needs only the 0-turn remainder now.
- **Trap: the unconfused Z chain passed V5 at Z6, so V5 is built, and it is map 4** (cure in a sealed ring,
  dragons).  Under the first stop only Zs draw, so every route that crosses V5 before its confusion inherits
  that map.  Look for a confusion (boundary 2, or a naga) reached with fewer than 6 Zs: ztreen TMAX 7 (zt7b).
- Faster scan (A2): fasttown.py rebuilds the start (makeplayer + town, level cells allocated once) in-process
  and reads start + shaft from know[] (the town is all known at turn 0: the start screen).  0.7 ms a seed
  instead of 0.24 s; the scan went from 250 to ~2,500 seeds/min per process (scan.one on the 9% with the shaft
  <= 5 is the cost).  MAXD 4 drops the s1 = 5 seeds (kill at t7: nearly worthless) for a 1.5x rate.
- N11 + cast tree over 1.3M seeds: 7 stp reads by t7, one stop by t7 (10655512, plain, no knob needed).
  The others die to an adjacent dragon or fail every cast stream.
- A failed `cstp` and an untargeted `cmle` draw the same count: Z landings after any order of them coincide.
  So without a monster, the casts after the read are one stream and all cmle directions coalesce; only Z and
  monster attacks make new streams.  N11 gives exactly one read per draw-making turn.
- Don't pick seeds on V1 contents from the engine (README).  A sandbox count (deleted) said a dragon/naga/worm/
  urchin is within 2 of the V1 arrival in 55% of shaft <= 5 seeds: such a filter would not have paid anyway.

## Leg 6

No new record (line and swarm stay at 8).  10655512 (the only t7 stop known) is settled: its first stop has no
7-turn finish, in practice.  The next 7 needs a new t7 stop from the scans.
- **Boundary streams coalesce by draw count.**  On a fixed (unconfused) stop the recast at a boundary depends only
  on k (Zs so far) and d (draws made at the boundary).  zends.py tried every end for k <= 5 (plain, every prompt
  answer on every potion, scroll and closed door in reach, every square next to a monster): ONE stream works,
  k=5 + one draw, reached three ways that give the identical node (TS 25, same chain): poison `d`, spirit
  protection `r`, any closed door `o`.  Water, gold detection, dizziness, identify, `t` and `i` fail like plain.
- **Closed doors are free one-draw knobs at a boundary.**  Under the stop you can stand on a closed door (the
  prompt waits); at TS 0 it runs: `o` draws rnd(11) (dungeon_obj.py:137); a failed open puts you back on your
  last square.  Doors are common, so most boundaries have a d=1 end even with no item in reach.
- **A child node's chain can build V5 at once.**  The k=5 node (game speed-4-p5) Zs to V5 at its Z1, map 14.
  Map 14 is a trap like map 4: the cure (34,5) shares an 8-square room with 7 '.' squares, and every '.' of a
  canned V5 map holds a monster (dungeon.py:348-364), so 5 monsters stand next to the cure.  Its boundary 2
  with k=0 (22 ends): every recast fails.  So the whole tree under 10655512's stop leads to map 4 or map 14.
- Map 4 leftover (A3): the cure's two monster neighbours (31,15), (33,15) were never seen; both slow (xvart) is
  ~1/81.  Confused bumps in open rooms move you (ticks), so V5 landing hunts need wall-locked squares.
- stopeval.py does the whole N12 settlement of a new stop (chain, first V5 index and map, every boundary end,
  recursion on working recasts).  Run it on every t7 hit before playing anything.
- Rough odds per t7 stop: ~8 distinct streams below the first V5 arrival, each ~16%; a child's V5 map is good
  3/20, else it needs a confusion end before its V5.  So about 1 stop in 5-10 gives a 7: 5-20M seeds.
- Cure neighbours by map (Umaps, '.' = a monster on V5): 0 monster squares next to the cure on maps 1, 5, 6,
  12, 13; 5 on maps 11 and 14, 2-3 on most others.  Maps 1 (57,7) and 5 (3,3) have map 6's shape (a pocket
  with one empty neighbour, guardians two squares off): under a stop chain those guardians step next to you at
  the cure boundary but do not hit before the recast, so 1 and 5 should be good too (not yet played).
- Scan: ~650k more seeds this leg (bookpipe2 a, b, c up to 12108000), no new t7 stop; one new stp read
  (10672764, t5, dead).  Total since leg 5: ~2M seeds, one t7 stop.

## Leg 7

No new record (line 8, swarm 6).  Angle A1 (scan for t_stop <= 5, tuned): all three FLOOR changes are in
labs/speed-4/leg7/bp3.py (MAXD 4 TMAX 6; n11 with every KINDS combo to c=2, c=3 for t2 reads, lamps 'r'+'rstp';
kills below CL10 dropped).  No stop by t5 yet (seeds scanned and hits: see the end of this section).
- **Maps 1 and 5 are not "good" like map 6** (curemaps.py, static from Umaps and the landing code).  A Z lands at
  (rnd(65), rnd(15)) moved to the closest empty square.  Walk-in maps (no monster next to or 2 from the cure, big
  cure region): 6, 12, 13, where a Z lands in the cure region 43%, 30%, 46% of the time.  Map 1's cure has one
  open neighbour (57,8), walled in by 4 monster squares (P 0.8% a Z); map 5's is a 7-square room with 7
  monsters (P 2.1% a Z).  Both need a steered landing hunt plus a 2-boundary Lucifer lure from outside the room.
  Count good maps as 3/20 easy + 2/20 hard, not 5/20.
- The scan's cost is the Local start + state() in scan.one (0.27 s on ~7% of seeds); patching skills.E's
  import_module saves only ~10%.  ~2,500-2,800 seeds/min a process on a quiet box.
- restart.sh now walks ranges c..h (12M-18M) and keeps <= 2 running; keep.sh reruns it every 2 min.
- **bp4.py: the scan is ~6x faster (14k seeds/min a process).**  speed-5's opening gate (faststart.opening on the
  cheap start, in a fork child of a never-played parent) between the fasttown prefilter (now in a helper process)
  and bookpipe2.work; CL < 10 and late kills dropped in the child.  Rows identical to bp3 on 11k seeds.  A game
  started in a fork child cannot be forked again (its game thread is gone: S.send hangs).
- **First stops by t5: 16780459 (t4!) and 16887484 (t5)**, ~1.5M seeds after the speed-up.  16780459: kill t2,
  book at t4, stop t4 TS 43, but its chain builds V5 at Z2 = map 0 and no boundary before that works (also with
  fail+retry): cure guarded by a silver dragon, a spirit naga and an urchin.  16887484: kill t4, book t5, stop t5;
  its chain reaches V5 only at Z7, and at k=2 a floor potion of confusion on V2 gives a free confusion; 2 free
  wall bumps steer the recast: **a confused stop at t5 with V5 unbuilt** (game speed-4-t5).  Map 13 chosen,
  Lucifer lured twice (sitting on the cure; t5, SP 5 at mark lure2).  Unfinished: a third lure off the door
  and the cure/climb/home (labs/speed-4/NOTES.md has the exact plan).
- **Stealth silences sleeping monsters for good** (sandbox labs/speed-4/leg7/sandbox/stealth.py, 30 seeds): with
  STEALTH > 0 movemonst moves only STEALTH_AWAKE monsters (monster.py:1665-1680); AWAKE is set only by moving
  (685), being hit (1329) or rothe/poltergeist/vampire creation.  A never-moved monster next to you over 20 turns:
  0 damage with stealth, 300-4,500 without.  A floor scroll of stealth read at a boundary (0 turns) would make
  "trap" V5 maps (monster squares next to the cure) safe, but also freezes Lucifer on the cure.
- Green dragons did 0 damage in 3 of 3 sandbox trials (adjacent, 20 turns, no stealth).

## Leg 8
**SWARM RECORD 5** (verified, 0 rewinds, 11 actions, 352 keys, score 54169): Rambo seed 16887484, game
labs/speed-4-t5, swarm/records/speed-4.json + speed-4.log.jsonl.  Finished from mark lure2 in ~45 tool calls.
- **Under a confused stop a walk is an exact DP.**  Each confused move key draws rnd(30) and, if 12 < it, rund(9),
  whatever the key's direction, so the state is (square, TS, key count) and nothing else.  hk.py's dedupe was right;
  its beam was just shallow.  labs/speed-4/leg8/walk.py G MAP TX TY DEPTH (BFS distance on the Umaps map) finds
  every arrival and tests each one's boundary (stays + ANS + cstp).  The cure boundary worked at 1 of 19 arrival
  counts, so search deep (44 keys).
- **Closed doors do not block you under the stop**: lookforobject returns at once while TIMESTOP is set, so you stand
  on the door square with no prompt (object.py:286-288; moveplayer blocks doors only with enhance_interface).
- **You can see where an invisible monster is.**  Under the stop a move into a monster does nothing and prints
  nothing (hitmonster returns at monster.py:1223).  At (41,7), 7 of 7 'l' tries failed to enter (42,7), where a free
  step gets in 47% of the time, so Lucifer was there.  It is legal: you only use what you see in forks.
- **Confusion does not run down under the stop** (Confused 21 from the potion to the win), so steering lasts the
  whole endgame.
- **A town recast makes the trip home cost nothing.**  Town has no monsters, so every town boundary is safe.  Extra
  keys while TS > 0 (offs.py, bump 'l' at the east edge) pick a working cstp: 8 of 41 offsets worked, best TS 42.
  Then townbeam.py (beam over hjklyubnZ, keyed on (square, TS, Z count)) reaches home: `llZZZbhb` gets there with
  TS 35.  So you do not need the climb's town landing near home, only SP >= 1 left when you reach town.
  SP used: lure 3, cure, town = 3 casts (SP 5 -> 2).
- Plain climb.py arrivals were all at (65,14) with TS <= 13 (34 squares from home): don't hunt landings with V1 bumps
  (slow, ~100 s a depth); recast in town instead.
- Scans restarted with TMAX 5 (only t_stop <= 4 can beat 5): restart.sh now runs `bp4.py FIRST LAST 4 5`.

## Leg 9
No new record (5 stands).  Scans moved to bp5 (speed-4 owns 60M-70M; 60M-63M done, no stop by t4).
- **Hit 55404287 (speed-5's 55M range): a t4 stop** (`nulcbrcstp`: shaft at 3, a red dragon dies on V1 at t4 on a
  book, read = stp, cast works; TS 41 SP 11 HP 33).  Z1 stays on V1, Z2 goes to town, so the root chain never
  reaches V5, but the stop tree is rich: V1 boundaries with door `o` and scroll `r` answers, and the town line's shaft
  `c` (hub.py) give new V1 nodes.  First-V5 maps over distinct nodes: 10, 10, 8/16, 3, 4, 3, 17, 13, 12, 6.
- **A good map is not enough: look inside the cure pocket first.**  The map-13 build here had a potion of confusion
  on V5 (15,15), and tree13.py reached a confused stop at t4 (TS 42, SP 6, HP 5) and two lures.  But random monsters
  sat in the cure pocket (one door): a spirit naga (43,4) and a platinum dragon (44,6) next to the cure, a naga at
  (43,7).  **Smart monsters (intelligence > 10: nagas, dragons) do not move when a closed door cuts every path**
  (smart_move finds no path and returns; valid_monst_move blocks closed doors), so no lure moves them, and every
  pocket square is next to one of them.  The cure boundary died at all 12 arrival counts.  curemaps.py only knows
  the canned '.' squares; a fork's Z landing in the pocket shows the real occupants (cheap: zland.py).
- **Lucifer on map 13 needs only 2 lures**: from any (41,3..7) he steps (44,5)->(43,5); from (41,4..6) then ->(42,5),
  two squares from the cure and off the door path.  (Under the stop he moves once per boundary, not per turn:
  lure.py's per-turn plans do not apply.)
- **Fast subtree search once V5 is built** (leg9/tree13.py): children = plain boundary + cstp after k = 0..14 Zs;
  walk to a known floor potion by BFS on the canned map; drink at TS 0; then the free-bump count line + cstp.
  ~10x faster than stopeval (which walks every square by forks and re-evaluates nodes with the same Z chain).
- With HP 5 every boundary next to an awake monster is death; a naga hit (26-40 dmg) leaves 33-HP Rambo at 0-7.
- `python3 -m pyularn.lab keys` stops at the first HP loss (stop_when_hurt): send the rest of the string after it.
- Leg 9 ended with stopeval2 on the map-12 and map-6 nodes of 55404287 (labs/speed-4/leg9/se_m12m6.out).

## Leg 10

No new record (swarm 5).  Angle A1 (finish 55404287; new t4 stop found).
- **55404287 map-12/6 subtrees are near dead.**  Every potion seen at a Z landing of the map-12 tree (leg10/potscan.py
  lists them; leg10/drink.py walks there by BFS on the shown map and drinks at the boundary, forks only) is not
  confusion: V5 (5,11) (34,13) (46,5) (55,13) (47,13) (35,10) strength, (4,15) gold detection, (14,7) giant
  strength; V2 x4, V3 x2.  V5 (64,9) and V4 (42,8) kill at every boundary tried; V3 (60,4) has no walk.  Many of its
  nodes are at HP 3 (a purple worm hit) with INT 4 (cstp works 4/18).  Map-6 node: Z6 lands IN the cure region
  (23,5), nothing seen next to the cure, but a failed recast there kills (HP -212).  stopeval2 on it: 7 nodes in 2 h,
  no FOUND; stopped to free the slot.
- **Without confusion the climb is impossible in practice**: Z from V5 goes level-1 only 1/4 (5 ups needed); stairs
  are floor prompts (one boundary = one SP + a 3/18-4/18 cast each).  Unconfused, nothing under the stop draws for
  free: attacks (hitmonster returns under TIMESTOP), door opening ("Nothing can be moved"), quaff/read/drop all
  refuse; only Z (moves you) and casts (SP) draw.  So L5 needs confusion (or a burner item), as FLOOR says.
- **NEW t4 stop 63884086** (bp5, speed-4's 63M range): `jjcu` kills a red dragon at t3 (CL12) on V1 (53,5) on a
  book; c=0 read gives `has`; `ikr` (ignore, kill the purple worm: CL13, HP 18, read at t4) gives stp; cstp: TS 40,
  SP 12, INT 3.  Zalone: Z1 V3, Z2 V5 = map 0 (canned monsters at the cure: bad).  stopeval2 (leg10/se_638.*):
  builds seen 0, 17, [0/12], 10, 19, **[6/14]** (nodes 13-18, V5 at Z1 (46,7); walking next to (34,5) shows no
  potion there, so map 6, not 14).  The map-6 world: V5 potion (42,7) = dizziness, a book (41,6); bronze/silver
  dragons and a naga around (44-47, 7-9).  A potion of CONFUSION lies on V5 (58,12) in a map-10 build (node 50,
  k 9): drinking at the boundary kills (HP 18 -> -12).
- Map 0 and map 12 differ only near the cures (0: (64,9) with canned monsters; 12: (15,6)), so the fit says [0, 12]
  until you see one of the two cure rooms; 6 and 14 likewise (cure (24,7) vs (34,5)).
- 63884086's first stopeval2 (40 nodes, ~6 h) ended with 0 FOUND and 447 queued children; builds include map 6
  twice (nodes 13-18 at Z1; node 23 at Z7) and map 12 once (node 39 at Z2, no Z landing in the cure region), none
  with a confusion source found.  A continuation runs (leg10/se_638b, roots = leg10/cont638.txt).
- **66889443** (bp5_66, t4 stop `njc.hrcstp`, SP 6, Z2.. town): dead, none of 48 boundaries recasts.
- Yield update: 3 t4 stops in the 60M-67M bp5 band so far (63884086, 66889443 here; 55404287 elsewhere); the
  bottleneck is not the stop but L5(b): a free confusion before (or after a walk-in) build.  0 of ~60 evaluated
  nodes over three t4 trees had one, against 1 of ~20 for 16887484 (the record).  The swarm should weigh trees by
  their number of distinct pre-build levels and potions (potscan.py lists them in minutes) before a 6-hour stopeval2.

## Leg 11

**NEW RECORD 4** (verified: labs/speed-4/verify4.json; swarm/records/speed-4.json + speed-4.log.jsonl(.gz); game
labs/speed-4-r777; old 5-turn record kept in labs/speed-4/record5_backup.*).  Seed 77732926 (Rambo, family R t4
stop, speed-5's h10 tree), FOUND row 1 of labs/speed-5/h10/found_777.jsonl: V3 (49,15), a spirit naga's blow at a
boundary confused us (HP 1, TS 25, SP 4).  speed-5 reached 4 the same evening on 63884086 (heroism, unconfused).
- **Confusion does not tick down under the stop** (Confused 18 all the way from V3 to home).
- v5id (DEP 3 K 16) from the confused stop found map 12 at `hZ` and map 6 at `hhhZhZZ` in 2 minutes.
- **Map 6's cure (24,7) is a dead end** (only open neighbour (24,8), pocket x22-24 y8-11, door (21,9)); Lucifer
  (34,5) is outside the x+-5 window, so no Lucifer lure.  But a RANDOM monster sat on the cure: a confused key into
  it costs a tick and never moves you (hitmonster returns under the stop), and no string reaches (24,7).
- **Any monster can be lured, asleep or not**: movemonst moves EVERY monster in the window when you are not
  stealthed (monster.py:1665-1678; sleep only matters under stealth).  Two lures from (22,10) (distance >= 2 from
  it each time) moved it (24,7)->(24,8)->(23,9); then walk past it under the stop onto the cure; at the cure
  boundary it steps next to you (distance 2 -> 1): a monster that STEPS next to you does not hit in that move.
- **A failed boundary cast costs a turn and gives every monster a second move**: the "boundary deaths" at (22,9),
  (23,9) were the step-adjacent at the boundary followed by the blow after the failed cast.  With HP 1 only the
  squares where some offset gives a working cast matter; offs.py (bump offsets before the stays) found one each time.
- SP 4 was enough: lure, lure, cure = 3 casts; **no town recast**: the cure cast gave TS 32, the climb
  `hhZZhZjZllZ` reached town (8,14) at TS 25, and a beam (leg11/hw.py, keys hjklyubnZ, one state per square, best
  TS, W 60) found home (52,3) with TS 5 left after 24 keys; stays to the boundary, `g`.
- Town beams: townbeam.py prunes every state with distance > TS, which kills all states before the first Z; walk.py
  (one state per square, no width cap) is slow in town (2 min a depth); hw.py with Z in the keys found home in ~10 min.
- Tools (labs/speed-4/leg11): look.py, cline.py (free count line + a probe key), lure6.py (short strings to target
  squares + the boundary test), zland.py (MAPN env), hw.py (town beam to home), tz.py (slower beam).
- Scans: leg11/keep.sh runs bp6 (family R too) at MAXD 3 **TMAX 4** (only a stop by t3 beats 4) on 38M-40M, then 30M-36M and 10M-20M after
  the bp4 leftovers 36.905M-37M, 37.628M-38M.  60M-70M were scanned at TMAX 5: no stop by t3 there.

## Leg 12

No new record (swarm 4).  Angle A1 (scan for a stop by t3).  0 stops by t3 in ~40M scanned seed-passes.
- **bp7.py** (labs/speed-4/leg12; wraps speed-5's bp6.py read-only): MAXD 2 TMAX 4 (shaft 3 cannot kill before t4:
  leg 11's MAXD 3 was waste), the L1 prefilter (bookpipe2.work only when a red/platinum dragon is among the swing's
  neighbours or a book is seen within 1 step; same rows otherwise), and three new families (below).
- **Towns prefilter 5x faster: leg12/fasttown2.py** (makeplayer + makemaze(0) + makeobject(0) + positionplayer; skips
  newcavelevel's no-draw loops, AnalyseWalls, sethp, checkgen).  0 diffs on 30k seeds and a 10k towns block.  bp7
  runs ~100-125k seeds/min a process (bp6 MAXD 2: ~70k); the radj mode ~210k.  speed-5's bp6/bpr/bpl call bp4's
  towns: swapping in fasttown2 (G4["towns"] = a towns2 that runs leg12/fasttown2.py towns A B MAXD) would speed them too.
- **R-adj (new family, from speed-5's lamp rule): nothing has moved at the V1 arrival** (the shaft 'c' is a free
  prompt), so a monster next to the t1 arrival does NOT hit if your first action steps away: it follows and a
  monster that steps next to you does not hit (seen: 91038047 `lc`+`k`, a platinum dragon follows, HP 1 kept; one
  more `.` and it kills).  bp6/bpr skipped every arrival with a monster next to you (~40% of shaft-1 arrivals).
  R-adj = a book next to you on a square no monster touches: read at t2 with a mover in hand (every R-adj read got a
  swing: 86 swings per 81 reads, vs 184 swings per 1066 plain R reads).  Rescan mode BP7_MODE=radj MAXD 1 (shaft 1
  only) did 30M-40M and 10M-15M: 81 reads, 3 stp reads, 4+3 kills at CL >= 10 (R and R').
- **Closest t3 miss so far: 37586282 (R-adj)**: `y` onto the book with a monster next to you, read = stp at t2, it
  steps in at `n`; the swing on the read stream misses (dead); R' (ignore, swing) kills at t3 (CL10) but the
  free read under you then gives fgr.  Both are fixed rolls (nothing free draws between).  Dead.
- **Lamp-R (FLOOR A2) in the scan, and a rule: a rub that does nothing LEAVES the lamp, which re-prompts at every
  loop top: each action on it is a fresh rub** (the rub's own draws move the stream).  Within t3 that is 2 tries
  (on the step at t2, and free after the t3 kill).  Seen: 30704558 genie on the 2nd rub (t3, nobody near);
  34008928 (green dragon, CL9 anyway), 35721640 (silver dragon), 13821968 (2 movers): genie stp at t2 with a mover
  next to you, every swing missed.  88+8 lamp rows, 12 genie stp by t2, 24 swings, 1 CL >= 10 kill (no stp then).
- **Family A (approach)**: shaft 1, a red/platinum dragon within 3 (seen at arrival or after the first wait in a
  scouting fork): step instead of waiting, swing at t3.  Stepping INTO adjacency is death; steps draw nothing, so
  the A swing rolls the same number as the plain swing at that victim.  185 kills at CL >= 10 over 24.6M, ~3% with
  a book under you, no stp.
- Rates over bp7's 24.6M seeds: K-type rows 1365, K reads 100 (no stp: unlucky, expected ~3.4), R reads 1066 (36
  stp, 184 swings, 7 kills CL >= 10), A 185 kills, lamp 88 rows.  Estimate: ~1 stop by t3 per 100-200M seeds (the
  FLOOR guess holds); a t3 win needs ~300M+ seeds: a multi-leg grind at ~15M/hour on 2 processes.
- V1 makes only kinds 47-56 (makemonst clamps lev to 12; water lord skipped), so the gnome king (a dropsomething
  kind) never appears there: FLOOR L1 (red/platinum only) holds.  hitplayer at AC 0 always lands except spattack's
  steal (returns 1): N1 holds.
- Dead for t3 (stp read, nobody next to you by t2): 38355911, 31055551, 30744423 (R).
- Ops: the watcher (leg12/watch.sh) now ignores stp reads with no swing by t3 (always dead); stats: leg12/stats.py.
  Two restart scripts started a 3rd process once (a race with dying processes after pkill): check pgrep after.

## Leg 13 (angle: t3 grind on fresh seeds, all families) -- no new record yet, but A WORKING STOP AT gtime 2
- **Rambo seed 155597545, keys `lcjrcstp`: Time Stop working at t2** (TS 43, SP 15, HP 8, CL13, INT 3).  `l` onto
  the shaft (s=1), `c` V1 arrival (12,4) at t1, `j` lance kills a platinum dragon at t2, its book lands under you, `r`
  reads stp (free), `cstp` works.  The FLOOR's t2 chain (s1 v1, family K) exists in play.  Game labs/speed-4-t2
  (mark stop2); a win at gtime 3 beats 4, at gtime 2 it meets the floor.  Found by bp8 after ~4.5M fresh seeds
  (150M-155M) -- lucky: leg 12 saw no t3 stop in 40M.
- From it (stopeval2 labs/speed-4/leg13/se_155.jsonl, lure12 lure1.jsonl): node 4
  `lcjrcstpZZlllllllllllllukkkkkulllllllllln..........ocstp` (t2, TS 31, SP 14) builds V5 as canned map 12 at its
  Z1 (cure (15,6)); many working recasts at t2 (about 1 boundary in 3-5 works); Z chains from V1/V2 nodes reach
  town (children in town with TS 28-43): the climb is not the hard part.  **Healing at a boundary**: node
  `...ocstpZZZ............................cstpZZnnllllllllllllll...................dcstp` drinks a floor potion
  of healing on V2 (17,4) at the boundary and the recast works: t2, HP 35, TS 37, SP 12.
- The hard part is map 12's cure room: a red dragon sits at (19,8) inside it and xvarts/a spirit naga are in the
  row-4 corridor; walks under the stop are blocked by unseen monsters (lure12 'walkfail'), and boundaries next to
  the dragon kill at HP 8 (drink the healing first).  **Moving into a monster under the stop costs 1 TS and does
  nothing** (8 `k`s at the red dragon: TS -8, no attack, it stays): you cannot clear monsters under the stop.
- bp8 (labs/speed-4/leg13/bp8.py) = bp7 + fastv1.py: the shaft's V1 is built in-process right after fasttown2
  (newcavelevel(V1) + the arrival rnds), keeping only seeds with a red/platinum dragon within 3 (s=2: 2) or a
  book/lamp within 2 (s=2: 1) of the arrival.  2-3x faster (~175k seeds/min a process), same rows (0 of ~8k leg-12
  row seeds dropped; rows identical on a 100k block).  Replica pitfalls: put the player on the shaft square before
  newcavelevel (fillmonst avoids your square: 3 of 6 test seeds differed without it) and clear mitem between seeds.
- V1 monsters move once in the arrival action (151020243: build squares -> one step toward you at the t2 state),
  and after a kill swing the floor prompt comes before that turn's monster moves: an adjacent naga hits after `r`.
- Dead t3 rows: 99857160 (first K stp read at t3: cstp fails), 151020243, 150606814 (lamp genie stp t2, swing dies).
- Ranges: speed-4 claims **150M-199M** (bp8; 150M-154.99M done, 155M running; files labs/speed-4/leg13/bp7_NN.jsonl).
- Map 12 lure square: (13,9) (west arm of the cure room, out of the x=19 dragons' window, Lucifer (15,6) in it)
  survives boundaries at HP 35; 3 casts tried there all failed (t3).  A failed boundary cast followed by a second
  cstp gives a t3 stop 1 time in 3 but lets Lucifer and the room's monsters take a second step (2 of 3 died to
  Lucifer, HP -126).  Plain stays cannot steer a roll; a Z away + walk back can.  Next: lure12 with a double cast
  and a second lure goal; or steer V5's map (built at the first V5 landing) to 6 or 13 from nodes before node 4.

## Leg 14 (angle: finish 155597545 from its gtime-2 stop) -- no win yet; the cure was TAKEN at gtime 3
- **The cure in the pack at gtime 3** (labs/speed-4/leg14/cure3.txt, t3, TS 43, SP 1, HP 2): dead end (SP 1: the
  one recast gives two V4 nodes with SP 0 whose Z chains never reach town).  A win needs a cure node with SP >= 2.
- **Map 12 cure pocket, mapped.**  Cure (15,6) has two neighbours (16,6),(16,7).  The west ARM (13,6..9),
  (14..16,9),(16,8) is entered only by the door (13,5) from the row-4 corridor, which an xvart (15,4) and a spirit
  naga (17,4) block (unseen in the dark).  The east POCKET (east room x18-20 y6-9 with platinum (19,6),(19,7), red
  (19,8); gap (19,10); row-11 corridor x1-20; west rooms) joins the rest only through the cure.  So lures need a Z
  landing IN the arm (18 of 975 landing cells, player.py:830 nearest-empty rule), the cure a landing in the pocket.
- **Monster moves are predictable** (monster.py smart_move): window x+-5, y-3..+3; first neighbour in the order
  S,E,N,W,NE,NW,SE,SW whose BFS distance is one less (Lucifer ignores walls).  Lure 1 at (13,9): Lucifer (15,6)->
  (15,7), green dragon (17,6)->(16,7); lure 2 at (13,9): Lucifer ->(14,8), green ->(16,8).  Every pocket lure pulls
  Lucifer next to the cure and the green dragon onto (17,6), which seals it: (13,9) is the only lure square.
- **The t3 double lure (new):** a FAILED lure-1 cast at (13,9) gives the monsters a second move, which IS lure 2
  (Lucifer (15,7)->(14,8), a step-in, no hit); a working second cstp then stands at the lure-2 state at gtime 3.
  Seen 3 of 3 on the first tries, ~1 in 3 later.  At lure 2 a failure kills (Lucifer adjacent).
- Under the stop wall bumps cost nothing, moves into monsters 1 TS; Z rock death 2/151 a Z (one family dies at Z7).
- **The t2 tree is tiny** unless towns are used: with RNG dedupe the whole V-level tree under the stop (SP >= 4) is
  ~76 distinct nodes (s1e).  Town boundaries on the volcano shaft (55,3) are free prompts (`c` = climb down) to a
  random V1 arrival, and each Z count before the walk gives a new arrival and roll: stage.py adds them (s1g), which
  makes the tree supercritical (26 children in the first 26 nodes).
- Tools: labs/speed-4/leg14/stage.py (generic best-first stage search: goals, T3 second cast, exact trial walks in
  a box TBOX, walkfail retry, AVOID box, RNG dedupe, town shaft children), driver.py (chains stages), probe.py,
  walkpeek.py, win.sh (fork speed-4-t2, play, verify).
- **Cure at t3 with SP 5** (labs/speed-4/leg14/cure3b.txt: t3, TS 40, SP 5, HP 8), found again from a second lure
  family (driver b204, same k=16 cure family).  Its climb died: 17 safe rolls (with STEPAWAY: step off a landing
  next to a monster; steps keep the roll) -> 1 child V4 (43,7) TS 38 SP 4, whose 37 boundaries gave 0 working
  casts (36 deaths = cast fail + the second monster move).  On crowded V4/V5 at HP 8 the per-boundary success
  is far below 16%: the climb, not the cure, is now the bottleneck.  Climb from V1-V3 nodes or with HP 35.
- Pitfall: `os.system("pkill -STOP -f NAME")` stops its own `sh -c` (the pattern is in its command line): use
  `pkill -f 'NAM[E]'`.  Lure-row families: many lure attempts from different nodes share one RNG state (same
  first Z landings): dedupe by the landing chain, not by keys.
- bp8 restarted at leg end (MAXP=2; 160M-162.99M scanned this leg, run watch.sh on 160-164).

## Leg 15 (angle: 155597545 at gtime 3 from the HP-35 line) -- WON AT GTIME 3, record 4 -> 3
- **Verified win at gtime 3** (swarm/records/speed-4.json, game labs/speed-4-t3w, 594 keys, 0 rewinds, replays from
  the record log in a fresh lab).  Route: t2 stop `lcjrcstp`; floor healing at a boundary (HP 35); double lure at
  (13,9) (failed cast t2->t3 = Lucifer's second step, working second cstp: s1g GOAL3 node 97); cure stage
  (TT 3) -> cure in the pack (TS 40, SP 4, HP 8); climb V5 -> V3 -> V3 -> V2 with three working recasts, ZZZZ to
  town, walk home (32,11), stays, `g`.  The climb took 5 tree nodes once boundaries next to monsters were allowed.
- **Why leg 14 missed it:** its driver deduped GOAL3 rows by the first Z landings, so HP-35 node 97 was skipped as
  a twin of HP-8 node 83 (same RNG, different HP).  Dedupe on (landings, HP bucket), not landings alone.
- **NEARHP** (stage.py): at HP >= 20 also try the boundary on a square next to a monster (a trial death costs
  nothing).  The leg-14 rule "no visible monster within 1" was what starved the climb trees.
- **labs/speed-4-t2's log holds only `lcjr`** (send_keys stop_when_hurt cut the cstp).  Playing a line on it needs
  `call NAME send_keys keys=KEYS[4:] stop_when_hurt=false`; `lab keys` stops when hurt and lost a game.
- No floor prompt while TIMESTOP > 0 (object.py:287): items are taken only at a boundary (after stays, before the
  movemonst and the cast).  Short Z chains (rock death 2/151 per Z) killed two HP-35 cure nodes at once (9, 6 Zs).
- Untested lever for t2: HASTEMONST (floor haste-monster scroll read at a boundary prompt, mushrooms; ularn.py:698
  runs movemonst twice) would make one working lure cast give lure 2.

## Leg 16 (angle A1: steer the first V5 build of 155597545 to map 6/13) -- WON AT GTIME 2, record 3 -> 2 = FLOOR
- **Verified win at gtime 2** (swarm/records/speed-4.json, game labs/speed-4-t2win, 334 keys, 0 rewinds, score
  85274; replays from the record log in a fresh lab).  8 working casts at t2 (stop, 1 pre-V5 recast, lure 1, lure 2,
  cure, 3 climb recasts), SP 15 -> 8, HP 8 the whole way.  Keys: labs/speed-4/leg16/win2.txt; trace in NOTES.md.
- **The lever that opened A1: floor prompts reached by LONG walks under the stop.**  The seen map at a landing shows
  only the next squares, so item/door targets must come from a trial BFS of the level (walks draw nothing; the
  prompt answer at the boundary draws).  Without it every pre-V5 t2 node (root, node 4/22 = map 12, node 44 = map
  16) had only dead or failing boundaries (~120 rolls: k, steps, monster-adjacent squares, far squares, seen items).
  With it the root gave 4 working children; the k=0 child `jjnllllnjjjjnlll...t` (item at V1 (22,13)) builds map 6.
- **Map 6 has Lucifer on the cure (24,7), invisible** (the step onto it is refused, no monster listed).  Two lures
  from inside the cure pocket: (22,9) -> SW (23,8); (20,11) -> SW (22,9) (two from the cure, off the path
  door (21,9) -> (22,10) -> (23,9) -> (24,8)).  The pocket's other monsters (silver dragon (20,7)) never moved: closed
  doors cut smart monsters' paths, and (20,11) is out of its window.  Walking through closed doors is free under
  the stop and leaves them closed.
- Map-6 world on this seed: 3 lure-1 GOALs in 3 stage nodes; lure 2 at k=0 worked; cure k=0 failed (Lucifer kills
  after the failed cast), Z1 + `kk` back onto the cure worked; the climb tree (NEARHP 20, STEPAWAY) won at node 8.
- Node 44's build is map 16 (cure (14,13) at the end of a 1-wide corridor with a random monster in front): worse.

# FLOOR: the fewest game turns a SPEED win can take

Synthesis of `bound-movement.md`, `bound-clock.md`, `bound-preamble.md` and the play lines, every step attacked.
**Proven lower bound: 2 turns** (gtime at the win, any class, seed or roll, time warp forbidden). **Unchanged in
rev 9 (after play round 8): not lowered, not raised.** No round-8 evidence breaks P1-P6 (§1); none raises it (§2).
**Record: 5** (speed-4 leg 8, Rambo seed 16887484, family B at t5, swarm/records/speed-4.json): stop at t5, floor
potion of confusion before the first V5 arrival, every later turn free. **To beat it: t_stop <= 4 plus a 0-turn
remainder (L5).** Both known t4 stops are dead (16780459, 42411260); none is live.

## 1. The bound: gtime >= 2 at every win (survived every attack)

| Step | Claim | Code | Experiment |
|---|---|---|---|
| P1 | `gtime` moves only in `regen`: +1, or +1 every 2nd call under haste, and nothing while TIMESTOP > 0. The only other writers are the start (0), school (+) and time warp (forbidden). | player.py:587, 1430-1454; store.py:569; scroll.py:216 | clock E: waits 1, hasted 0/1, stopped 0 |
| P2 | One `regen` per action that leaves `nomove` 0. `nomove` comes only from UI keys and blocked moves (ESC-cancelled commands do not set it: a full turn). Floor prompts run at the loop top, so they are paid for by the action before. | ularn.py:690-721, 373-668; player.py:605-629 | shaft `c` 0, floor read 0 |
| P3 | Start: CL1, gold 0, no haste or stop, on an empty town square, no monster in town, no class knows `has` or `stp`. | player.py:351-423, 541-590; dungeon.py:734-736 | E1: 2,400 starts, all 8 classes |
| P4 | The cure exists only on V5. The win is the home prompt with the cure in the pack. | dungeon.py:353-358; potion.py:41,102-130; store.py:1298-1346; object.py:732-741 | win-path dossier |
| P5 | The volcano is entered only by the town shaft, never the start square. So a1 exists, and nothing can stop or haste its regen: the only writers of HASTESELF/TIMESTOP are the drug, `has`, `stp`, CL98, extension and `per`. | object.py:598-626, 760-769; spell.py:1014-1016, 1098-1100; player.py:718 | E1: shaft distance >= 1 |
| P6 | After a1 you have CL <= 2, no cure, and stand on an empty arrival square. So a2 exists. Its regen is free only under stop (CL9), `has` (CL6) or the drug (pad, buy, drop, stay). None is possible yet. **gtime >= 2.** | player.py:830-861; spell.py:852; dungeon.py:646-650 | preamble `kits 15` |

**Round-8 evidence vs P1-P6.** The shaft prompt at a TOWN boundary (0 turns, town -> random V1 square) is P2/N7, a
loop-top prompt paid by the tick before it; the first volcano entry still needs a1 (P5). Town recasts, doors under
the stop (object.py:286-288), undecaying confusion, map 0's demon prince: all after the stop, no clock writes.

## 2. Why 2 cannot be raised (rev 9: no new wall; two more walls tried and refuted)

**Search cannot raise it.** `header.set_seed` passes any Python int to `random.Random.seed` (header.py:29-35):
the seed space is unbounded, so only an event of probability exactly 0 would. The t2 chain, link by link:
- **L1-L3 the t2 kill with the book under you** (5108723 `kck`; 12021973 `lcy`, 10672764 `kch`, 7783626 `ncy`,
  11074993 `lck`, 42411260 `hch`: ~1 per 1M seeds). CL 12-13 from a red/platinum dragon (>= 10: Z works, N13).
  **Anatomy (rev 9):** the shaft drops you by `positionplayer` on a square with NO item and no monster
  (object.py:619-623, player.py:830-861), so at t2 the book is the dragon's own drop (`dropsomething` ->
  `something` -> `createitem`, monster.py:314-318, dungeon.py:1151-1177: a random start direction around the
  DRAGON, first square with no item; yours qualifies). L1-L3 at t2 = one swing: hit 4/71, kill, drop = book (~4/37
  of V-level objects), drop lands on you (>= 1/8). All nonzero; seen.
- **L3' the read is 1/29 for `stp`** (scroll.py:310-328: `i = rnd(splev[arg]-9)+9` for arg > 3). At t2 c = 0 is
  forced (a burner is a paid turn), so it is one fixed draw per seed. Seen at c=0: 8254860, 8351989 (t5).
- **L4 the cast at the read's own turn** (`rnd(23)!=7`, `rnd(18)<=INT`, `3CL+2 >= 29`, spell.py:846-852; 16% at
  INT 3): seen (16780459 t4, 42411260 t4, 10655512 t7, 7570577 t6, 16887484 t5).
- **L5 the 0-turn remainder, seen end to end twice** (7570577 t6, 16887484 t5). Rev 9 decomposition: (a) the fixed
  Z1 from V1 does not land in town (`rnd(4)+level-2`: town 1/4; 42411260 died there, N15); (b) a confusion before
  the first V5 arrival in some node of the stop tree, or a walk-in fixed map (N5); (c) SP >= lures + 2. The home
  leg needs NO lucky town landing (N15). Doors and confusion decay are no obstacle. Seen 1 of 3 t<=5 stops.
**What would raise it:** a code fact making L3'-L5 jointly impossible at t2 (none in nine revisions), or a rule
change. Families P, S, B', D, R cannot reach 2 (§4); U, B, N, N' can. Per seed: ~1e-6 x 1/29 x 0.16 x L5 (~1/3).
**Walls tried, all refuted:** (i, rev 8) the read-cast window is 3-4 CONSECUTIVE MT19937 outputs (one
`getrandbits(31)` a draw, header.py:39-53); MT is 623-distributed: no pattern is impossible. (ii, rev 9) free
confused bumps loop inside `while nomove` (ularn.py:715-717), after the loop-top `lookforobject` (ularn.py:694):
they never re-run a read, but they DO steer the cast after them (N6): that helps, it removes no route. (iii, rev 9)
the item-free arrival forces the drop route above: a probability factor, not a zero.

## 3. Rules (code, play lines, sandbox)

- **N1 CL1 Rambo dies to any blow** (HP 1, AC 0; player.py:413-420); the swing hits a red/platinum dragon 4/71
  (monster.py:1236-1239). **N2 Every confusion before the kill is a death**; after it CONFUSE comes from a potion
  of confusion (potion.py:254; floor 1/41; DND store 2), pad LSD/shrooms (object.py:795,816), naga special 11.
- **N3 Lamp:** `rnd(120) < 8` a level; genie `rnd(100)+CL/2 > 80` NAMES stp (no 1/29), angry `> 90`
  (object.py:360-404); floor prompt only; lamp-first ~1e-7 a seed. **N4 Haste parity** (monster.py:1597-1600).
- **N5 The V5 map.** Drawn (`rund(20)`, dungeon.py:319) at the FIRST V5 arrival and kept. A choice only if
  confusion comes before that arrival, in ANY node of the stop tree (a child's chain can build V5 at its Z1).
  Every '.' of a canned V5 map holds a monster (dungeon.py:348-364). Easy: 6, 12, 13 (walk-in; 12 and 13 won);
  hard: 1, 5 (sealed pocket); traps (monster squares next to the cure): 0, 4, 11, 14 and most others.
- **N5b Stealth.** With STEALTH > 0 `movemonst` moves only STEALTH_AWAKE monsters (monster.py:1665-1680); a floor
  stealth scroll read at a boundary freezes never-moved guardians (labs/speed-4/leg7/sandbox/stealth.py) but also
  Lucifer on the cure. **Map 0 is closed (rev 9):** its cure (64,9) has FOUR neighbours, urchin (63,8), naga
  (64,8), silver dragon (63,9) and a demon prince (65,9) that walks through walls; a lure BFS (depth 3, 402
  states, labs/speed-5/scripts/a3lure.py) finds no sequence that moves Lucifer and leaves all four unmoved.
- **N6 What draws.** Prompt answers (read, rub, drink, door `o`), confused move keys (`rnd(30)` each, maybe
  `rund(9)`, player.py:605-607), casts at TS 0, Zs (landing + new level), your swings and kills (level-ups,
  drops), monster attacks. No draw: monster movement, walks, stays, UI keys, unconfused bumps, swings and casts
  under the stop (monster.py:1223, spell.py:843); a failed `cstp` = an untargeted `cmle`. **Under a confused stop
  the draw state depends only on the COUNT of confused move keys**: every recast and every confused walk is an exact
  DP over (square, TS, key count) (labs/speed-4/leg8/walk.py; the record's cure boundary worked at 1 of 19 counts).
- **N7 Floor prompts never run under the stop** (object.py:288-290); drop/quaff/read are refused there
  (ularn.py:392-438). At a boundary the prompt runs, then `movemonst`: a floor potion or gold costs 0 turns, a
  pack potion 1, a pad 2. Shaft prompts are floor prompts: under the stop only Zs change level, but **at a town
  boundary the shaft `c` re-enters V1 on a random square for 0 turns** (object.py:619-623; 42411260).
- **N8 Pad** 25% a new level of index >= 4 (dungeon.py:647-650). **N9 stp sources:** book, genie, CL100, wizard.
- **N10 Monster window** x+-5, y+-3 (monster.py:1617-1620); Lucifer walks through walls. V-levels use
  makemonst(12), ids 47-56: the spirit naga is the only volcano confuser; one attack at HP 37 confuses and leaves
  you alive 8.3%. A naga next to you at any boundary attacks before the recast: 0-turn confusion (record 6).
  The blow depends on your square. Under the stop a move into a monster is silent: it locates invisible Lucifer.
- **N11 Read knob:** ignore the book, burn c turns: a fresh 1/29 read per count of draw-making burners (2-5 kinds
  with a monster adjacent). **N12** Unconfused, the Z chain is fixed; a boundary's recast and child chain depend
  only on (k, d), d = draws there (door `o` d=1): stopeval.py settles a stop. **N13** Z needs CL >= 10 (player.py:36).
- **N14 Before the kill (rev 9 correction).** CL1 Rambo has 0 SP and dies to any blow: with no item prompt on the
  way nothing draws from the V1 arrival to the swing (walkkill.py). But a draw-making prompt on the approach (a
  book read: rnd(29)+rnd(10)) re-rolls the swing AND teaches the spell before the kill: **family R (read-first),
  t_stop = t_kill** (the cast right after the kill is free). Sandbox (experiments/round8/bookfirst2.py, 50k V1
  arrivals): dragon-only next to the arrival 3.5%; book 1 step away with a dragon-only next to the BOOK and nothing
  next to the arrival 1.2e-4, 2 steps 3.4e-4; same dragon next to both 1.4e-4 / 1.8e-4. vs plain kill + book
  within a step ~1.4e-3: R adds ~10-30% to the t<=4 yield. Not in any scanner (scan.one waits, walkkill ignores).
- **N15 Town (rev 9).** Town has no monsters, items or gold under the stop: every town boundary is safe, a town
  recast (SP 1, offs.py bump offsets) + a Z beam (townbeam.py) reaches home from ANY town arrival. But a stop
  whose fixed Z1 goes to town lives on ONE draw line (k Zs + recasts merge, ~16 units before rock death); its only
  exits are shaft `c` re-entries to random V1 squares (42411260: all died or failed). Doors: walk through.
- Kept: confusion does not wear off under the stop; `stp` lasts `rnd(20)+2CL`, 1 SP; a cast under the stop is
  refused but costs the SP; failed casts at TS 0 cost SP and a turn. Volcano Z: `rnd(4)+level-2`, below V1 =
  town (dungeon_obj.py:518-525); 2/151 death in rock per Z. Dragons (special 3) breathe >= 26 at AC 0: a dragon
  next to the cure kills at the cure boundary unless lured off (records 6, 5).

## 4. Floors by route family (t_kill >= 2; d = paid steps; c = N11 burners; f = failed casts before the stop)

| Family | Confusion from | Win turn | Floor |
|---|---|---|---|
| U: unconfused, fixed chain | none | t_stop = t_kill + d(book) + c + f | 2 (a lottery; V5 map fixed, N5) |
| N: naga blow before the stop | blow, 0 turns | t_stop | 2 (~1/400 a seed) |
| N': naga blow at a boundary (record 6) | blow, 0 turns (N10) | t_stop | 2 (before first V5, N5) |
| **B: floor confusion potion at a boundary (record 5)** | potion, 0 turns (N7) | t_stop | 2 (before first V5, N5) |
| R: read-first, then any of U/N/N'/B | as that family | t_stop = t_kill + f | 3 (arrival is item-free) |
| P: floor confusion potion before the stop | potion at its prompt | t_kill + d(potion) + d(book) | 3 |
| S: store potion bought at a boundary | pack potion, 1 turn | t_stop + 1 | 3 |
| B': pad at a boundary | LSD, drop + stay | t_stop + 2 | 4 |
| D: the pad recipe (records 17, 36) | LSD | t_kill + gold + pad + off + drop + stay + book | 8 |

**Beating 5 needs U/N/N'/B/R with t_stop <= 4 (S: <= 3).** **Seeds:** 16887484 = 5 (met). **16780459 >= 6** (t4
stop, map 0 closed). **42411260 >= 5** (t4 stop, Z1 in town). 7570577 = 6. 23665472 >= 5 (t5 stop). **>= 5 (stp by t4,
casts fail):** 24718720, 25296963, 46584508, 20832850, 51066113 (genie). **Rate:** t_stop <= 4: 2 in ~35M seeds, dead.

## 5. Attacks for play round 9, ranked (self-contained briefs)

**A1. Keep the t_stop <= 4 scans running, all on bp5, with an early L5 gate.** speed-5's bp5 (labs/speed-5/scripts/
bp5.py FIRST LAST 3 5, keeper bp4keep.sh; 53M-60M in progress) is ~2x speed-4's bp4 (two bp4 processes still on
36M-38M via labs/speed-4/leg7/keep.sh): move those to bp5 on fresh ranges (claim 60M+ in the NOTES first; 4 cores,
keep <= 4 scan processes). On a hit, in order: zalone.py SEED KEYS 14 (Z1 in town = N15, near dead: one
hub2.py check, then drop); stopeval.py SEED KEYS OUT 4 60 4 (need confusion before the first V5 or map 6/12/13);
then the record's endgame (labs/speed-4/NOTES.md: v5id, lure.py + offs.py lures, walk.py DP to the cure, offs ANS=t
cure boundary, climb.py, town recast, townbeam.py, stays, g). Gate: ~1 finishable t4 stop per ~40-60M seeds.

**A2. Read-first (family R) in the scanner: +10-30% t<=4 stops for little cost.** In bp5's opening, when a
'book' is visible within 1-2 steps of the V1 arrival and a red/platinum dragon is the ONLY monster next to the
book square (or next to both you and the book), fork: walk there, answer `r` (the read is free and shows the
spell), then swing. A stp read + kill gives t_stop = t_kill (cast at once: free). The read also re-rolls the swing
(new 4/71) and may add INT (rnd(10)==4: cast 4/18 not 3/18). Cost: one fork per visible book on close seeds.
Verify first on any seed whose arrival shows a book next to a dragon (in-game forks only, no sandbox state).

**A3. Re-mine near misses for a 0-turn confusion BEFORE the first cast (N6 + N10).** On 24718720, 25296963,
46584508, 20832850 (stp read by t4, casts fail): if a spirit naga can stand next to you at the read square's
boundary (blow = confusion, 8.3% survive at HP 37), free confused wall bumps before `cstp` steer the cast (as at
every recast). Check with look.py / probe.py forks: monsters within reach at the read turn, a wall next to you.
Cheap (4 seeds, ~10 forks each); low odds; any success is a t4 stop with confusion before V5 = A1's endgame.

## 6. Open: L5 yield per t_stop <= 5 stop (1 of 3: 16887484 yes; 16780459, 42411260 no).
## History of bound changes
- Round 0: bound 2, proven three ways (`bound-*.md`). Rounds 1-5: 2 kept; unbounded seed space (header.py:35);
  records 36 -> 17 -> 9 -> 8; t2 opening seen (5108723). Rev 6-7: 2 kept; record 6 (7570577); N5, N6, N11-N13.
- Rev 8: 2 kept. Stealth (N5b); L1-L4 at t4 (16780459); B before V5 at t5 (16887484); N14; read-cast window.
- Rev 9 (after play round 8, this file): **2 kept, neither lowered nor raised.** Record 6 -> 5 (16887484, B at
  t5). Town-boundary shaft = P2/N7. t2 anatomy (arrival item-free: the book is the dragon's drop); bumps steer
  casts, never reads. New: N15 (town line, free home leg), map 0 closed, family R (floor 3, +yield), L5 split.

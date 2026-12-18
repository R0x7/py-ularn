# Floor through the clock: no win can beat 2 game turns

Lens: everything that changes what an action costs on `gtime`. Result: **every win ends at gtime >= 2**,
for every class, seed and roll (time warp forbidden). The bound is **tight in the rules**: a time-stop chain
makes everything after the first two turns cost 0, shown end to end in a sandbox. Reaching 2 in play needs a
string of lucky rolls (about 1 seed in 10^8 to 10^9), so the practical target is a time-stop route of about 10-14.

Experiments (sandbox, separate process, edited state; never a labs/ game):
`swarm/floor/experiments/clock/clock.py basic|haste|stp|opening|all [seed]`, `clock.py start N`,
`chainwin.py [seed]`. Run from the repo root with `USER=agent PYTHONPATH=.`.

## 1. How the clock moves (PROVEN: code + experiment)

- `gtime` is written in four places only: set to 0 at `makeplayer` (player.py:587); `+1` in `regen`
  (player.py:1446-1454); `+time` for a school course (store.py:568-569); time warp (scroll.py:212-218, forbidden).
  (player.py:1657 is the save loader.) Nothing else lowers or raises it.
- `regen()` runs once per main-loop pass after a parse that did not set `nomove` (ularn.py:715-721), once per
  step of a run (action.py:131-138), in `parse2` when you are out of action (monster.py:1682-1690) and in
  `adjusttime` (player.py:1602-1614, used only by warp, school and `per`).
- `nomove` (no regen, cost 0) comes only from the UI keys in `parse` (inventory, spell list, help, version,
  redraw, pack weight, ACTION_NONE: ularn.py:373-668) and from a blocked move: off the map, into a wall, into a
  closed door with the enhanced interface (player.py:611-629). Exp.: wall bump 0, `i`+space 0, step 1, `.` 1.
- **Floor prompts cost 0.** `lookforobject` runs at the top of the loop before input (ularn.py:693-694), so a
  pick-up, reading a book or drinking a potion from the floor, snorting a drug, every shop, the shafts, stairs
  and the home door are paid for by the action that put or kept you on the square, never again. Exp.: shaft step 1,
  answer `c` 0; book `r` from the floor 0; speed `s` from the floor 0. Arrival squares are empty
  (`positionplayer`, player.py:830-861; shaft object.py:621-623; Z dungeon_obj.py:527-531); the dungeon entrance
  is the exception (object.py:584-586 puts you on (33,15) without a check).
- **Haste** (any `HASTESELF > 0`): `HasteStep` counts regens and `gtime` moves on every second one
  (player.py:1446-1454). `HasteStep` starts at 0 and is kept across haste spells, so after n hasted actions
  `gtime` has grown by floor((HasteStep0 + n)/2): **the first hasted action is free**. Exp.: 10 hasted waits
  cost 0,1,0,1,... = 5; casting `has` from rest cost 0, the next 6 waits 1,0,1,0,1,0.
- **Two haste sources do not stack**: the counters add (drug 201 + spell 19 = 210) but the rate stays 1/2
  (exp.: 10 waits with both = 5). Sources: the drug, `200 + CL` actions (object.py:760-769, floor only, the pad
  sells it to the pack, store.py:1156); the spell `has`, `7 + CL` (spell.py:1014-1016, needs CL 6 because
  `3*CL+2 >= 18`, spell.py:852-854); CL 98 (player.py:718-719); spell extension doubles a running one
  (scroll.py:128-140); `per` makes it 99,999 (spell.py:1242). No potion or artifact gives haste.
- **Time stop** (`stp`, spell 29, needs CL 9, `rnd(20) + 2*CL` actions, spell.py:1098-1100): `regen` returns
  before the clock line (player.py:1435-1440), so **every action under it costs 0**, haste or not (HasteStep and
  the haste counter freeze; exp. 5 waits 0,0,0,0,0, HASTESELF unchanged). The cast itself is free (the stop is
  set before the regen of that action: exp. cost 0, TS 42 at CL13); the action that runs it out is free (exp. 0);
  **recasting on the next action is free** (exp. 0), so stops chain while spell points last. A failed cast
  (`rnd(23)==7` or `rnd(18) > INT`, spell.py:847-849) costs 1 (exp.: Rambo INT 3, 4 casts cost 3).
- What works under a stop: walking, `Z` (no check in ularn.py:476-481; exp. 37 Zs, V1 -> V5, cost 0), waiting.
  What does not: read/quaff/drop/eat are skipped (ularn.py:390-406, 434-437; exp. quaff left the potion, cost 0),
  spells fizzle but eat a point (spell.py:843-846, 1496), melee does nothing (monster.py:1223), no floor prompt
  (object.py:288-290), monsters frozen and no spawns (monster.py:1536, 1594), spell points and HP do not
  regenerate (they are below the early return). **At the boundary** (the loop pass after the stop ends) the floor
  prompt of your square comes, then monsters move once (ularn.py:693-700): that is when you pick up the cure,
  take a shaft or stairs, enter a shop, or the home.
- School courses add time (store.py:569); nothing else in town costs time beyond the step onto the building.

## 2. The lower bound: gtime >= 2 at every win (PROVEN)

1. Start (player.py:541-590, ularn.py:272-274): gtime 0, CL 1, `HASTESELF = TIMESTOP = 0`, gold 0 (every
   attribute zeroed, player.py:546-548), in town on an empty square (`positionplayer` after the town is built,
   dungeon.py:1112-1113), no monster in town (dungeon.py:734-736). No class knows `stp` or `has`
   (player.py:351-423: known spells are pro, mle, chm, ssp). Exp. `clock.py start 150`: 8 classes x 150 seeds,
   start square empty every time, CL 1, no stop, no haste, neither spell known.
2. The cure exists only on V5 (win-path.md section 1: dungeon.py:353-358, potion.py:101-125) and the win is the
   home prompt with it in the pack (object.py:732-741, store.py:1298-1346). So the player must leave town.
3. Every way to change level (callers of `newcavelevel`/`oteleport`): Z needs CL 10 (player.py:36,
   ularn.py:478), the entrance and the shaft need you to stand on them (object.py:576-625), traps, stairs,
   thrones are not in town, a teleport scroll is not in any starting kit (scrolls and potions there are types
   0-5, player.py:489-497: enchant armour .. create artifact, sleep .. strength). From the empty start square,
   standing on the shaft or the entrance needs a move: a parse without `nomove`, hence **regen #1**. Nothing can
   set haste or a stop before it (no spell known, no drug on any floor: OSPEED exists only by being dropped from
   the pack). So regen #1 adds 1.
4. After one action you are in town, on DL1 or on V1, at CL <= 3 (one starting raise-level potion, plus at most
   one free floor event: a raise-level potion, throne, altar or fountain under the DL1 entrance square, each
   at most one level; the fountain, dungeon_obj.py:63-115, gives at most 20 exp on DL1). Getting to V5 needs more actions,
   hence **regen #2** before the win. It cannot be under a stop (casting `stp` needs CL 9, spell.py:852-854,
   whatever a lamp or book taught) and cannot be hasted (`has` needs CL 6; a drug needs a dropped OSPEED under
   you, and none exists yet). So regen #2 adds 1.
5. Hence gtime >= 2 at any win. Haste after that can only halve, and a stop can only freeze, what comes later.

What could break it, checked: zero-turn actions (only UI keys and blocked moves; they change no position, level,
CL or spell); runs (one regen per step, action.py:131-138); monster actions before the first key (no monsters
in town at start); the entrance square not being checked (at most one free floor event, CL <= 3); class
starting kits (no haste, stop, teleport, or CL >= 2 without a quaff); school (adds time); save/restore (a save
ends the game). Time warp is the only clock decrease and is forbidden.

## 3. The bound is reachable in the rules: the 2-turn ideal (PROVEN by parts in the sandbox)

The route, if every roll goes its way:
1. Rambo, a seed whose start square touches the volcano shaft (exp. `clock.py start`: distance 1 occurs for
   Rambo within 150 seeds; visible in town at turn 0, so choosing the seed this way is allowed).
   Step onto it: **turn 1**; `c` at the prompt, free. Land on V1 next to a sleeping monster worth >= 1,280 exp.
2. Swing the lance: **turn 2**. It lands (about 5.6% at CL1) and kills (any non-demon): CL 10-13, spell points
   from `rund(3)` per level (exp.: CL13 with SP 12, 14, 15). The drop (platinum or red dragon, `something`,
   monster.py:314-318) is a V1 book placed by `createitem` on one of the 8 squares around the dragon, which
   includes yours (dungeon.py:1151-1180).
3. Loop top: book prompt, `r` (free): one of spells 10..38, `stp` 1 in 29 (scroll.py:318-328, spell.py:81-86).
4. `c stp` (free if it works; Rambo INT 3 succeeds (22/23)(3/18) = 16% a try, each failure +1).
5. Everything else under chained stops at 0 turns: Z to V5 (or walk to stairs and end a stop on them), lure
   Lucifer off the cure with boundaries spent inside his window (he steps one square toward you per boundary;
   two boundaries put him 2 off the cure), walk onto the cure, run the stop out on it, `t` at the boundary
   (he is 2 away, steps next to you, no blow), recast, Z or stairs up, Z or the V1 shaft to town, walk home,
   run the stop out on the home square, `g`.

Sandbox evidence, `chainwin.py` (edits: CL13, INT 30, 60 SP, HP 5000, gtime set to 2 on V1, no monster but
Lucifer where it lands, no rock death on Z): 4 seeds, all **WON at gtime 2, or 3 when a cast failed once**
(rnd(23)==7); 12-17 casts, 12-17 boundaries, 51-167 steps, 169-371 Zs per run, cure taken with 0 HP lost.
`clock.py opening` (real Rambo INT 3, dragon placed next to him, its drop forced under him, stp granted
after the read): shaft step 1, prompt 0, each swing 1, floor read 0, casts: failures 1 each, the working one 0.

Odds of the full 2-turn opening on one seed, unsteered: shaft adjacent ~0.8% x monster adjacent on landing
~20% x worth CL 9 ~50% x lance lands 5.6% x drop is a book ~11% x under you ~1/8 x stp 1/29 x cast 16%
~ 3e-9; and the chain then needs ~10+ spell points. So 2 is the floor, not a plan.

## 4. The target for play lines (ASSUMED estimates, not played)

Every extra turn buys a lot of luck back. A time-stop route on the record's own opening (seed 21053,
`uukkkkc.u` kills the platinum dragon at t8, CL13; the book lies one step away at (30,11)):
- `j` onto the book (t9) and `r` it instead of `t` (free). It teaches stp 1 time in 29: fork variants of the
  opening that keep the kill turn (`.` vs `c` burners draw 0 vs 2 numbers at the same cost) and read each.
- `c stp` until it works: 16% a try for Rambo, each failure 1 turn and 1 SP; steer with the same forks.
- Then 0 turns to the end, on about 12 SP: budget the boundaries. Unsteered Z walks under a stop are long
  (the climb drifts down: 25% up a level, 50% down on V2-V4), so climb by stairs (V2-V5 have up stairs,
  V1 the shaft: one boundary each) or steer Zs. Under a stop the only random draws are Z itself and confused
  moves; confusion does not wear off under a stop, so a confused hero has free burners for every Z.
- Expected: **t10-t14** on 21053 if a variant teaches stp; t3-t6 on a seed with the shaft near the start and
  a book-dropping kill on landing. The haste route (36) is beaten by any stop route that keeps 6+ SP.
- Gold, hold scrolls and the town trip are no longer needed: under a stop Lucifer never acts except at
  boundaries you place outside his reach.

## 5. Facts for haste lines (if a stop route fails)

- Pair non-stop actions: with haste, only every second action costs. Put the costly ones (quaff, read, drop,
  failed cast) where HasteStep is 0 -> 1 and they are free. Two haste sources never make it faster than 1/2.
- `has` from CL 6 (7+CL actions) is free to cast on an odd half; the drug is 200+CL for 100 gold plus the
  drop and one turn on the square (3 turns before haste, measured by speed-2/3).

## 6. PROVEN vs ASSUMED

PROVEN (code + experiment): the clock rules of section 1; the bound (section 2, by code; start conditions by
experiment); every step of the 2-turn route works and costs what is said (section 3, by parts).
ASSUMED: the cure-only-on-V5 fact (win-path.md, verified there, not re-run here); that no monster can move
the player between levels (read from the callers of `newcavelevel`, not tested one by one); the odds in
sections 3-4 (rough products, not measured); that a real seed with the whole 2-turn chain exists (not found);
that Lucifer luring by boundaries holds on every canned map (4 sandbox maps only).

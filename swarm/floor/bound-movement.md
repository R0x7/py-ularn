# Floor for SPEED, through movement: **2 game turns**

Lower bound: **no win can end with the clock below 2**, for any class, seed or roll
(section 4). Ideal: **2 turns**, reached by **time stop** (`stp`). Time stop is allowed
(README rulings), and while it runs *every* action is free, level changes and the cure
pickup included (section 3). The full chain was run in a sandbox and won with the clock
at 2 (E2). Movement is not what limits SPEED. What limits it is how early time stop can
be cast: you need CL 9, the spell `stp` and a spell point. Paths are under `pyularn/`.
Every experiment is in `experiments/movement/`, runs with
`USER=agent PYTHONPATH=/home/user/py-ularn python3 FILE`, and edits state only in its
own process (E4 uses a scratch lab dir).

## 1. The clock
- `gtime` starts at 0 (`player.py:587`). It is raised only in `regen()`
  (`player.py:1430-1454`): +1 per call, or +1 every second call under haste self
  (`HasteStep`). If `c[TIMESTOP]` is non-zero when regen starts, it takes 1 off the stop,
  returns early and the clock does not move (`player.py:1435-1440`). Only two other
  writes exist: time warp (`scroll.py:216`, forbidden) and college courses
  (`store.py:569`, which add time).
- Main loop (`ularn.py:692-721`): `lookforobject()` on your square, then the monsters
  move, then keys until an action keeps `nomove == 0`, then `regen()`. So: (a) two loop
  tops always have a `regen()` between them; (b) every object event is handled inside a
  loop top and costs 0 turns: shaft, stairs, elevator, pit, trap door, home, pickup, a
  book read or a potion drunk from the floor; (c) keys that set `nomove` (a wall bump,
  the inventory) cost nothing and start no new loop top. `action.run` calls `regen()`
  once per step (`action.py:128-139`).
- Under time stop: `lookforobject` is skipped (`object.py:288-290`), monsters do not move
  (`monster.py:1594-1596`) and no random monster is made (`ularn.py:723`). Read, quaff,
  drop and eat are blocked (`ularn.py:388-436`), and so is casting
  (`spell.py:843-846`; the spell point is still spent, E3d). Walking and `Z` are **not**
  blocked (`ularn.py:462-481`).
- The only source of time stop is the spell (`spell.py:1098-1100`): +rnd(20)+2*CL
  actions. Casting it needs `SPELLS > 0` (`spell.py:1481`), 3*CL+2 >= 29, so **CL >= 9**
  (`spell.py:852-855`; E3c: at CL 8 a lost full turn, at CL 9 free), and passing
  `rnd(23) != 7 and rnd(18) <= INT` (`spell.py:848`; Rambo, INT 3: 15.9%).
- Haste self comes from three places only: the drug from Dealer McDope's pad, snorted at
  a floor prompt (`object.py:769`); the `has` spell at CL 6 (`spell.py:1016`); and CL 98
  (`player.py:719`). The pad exists only on levels of index 4 or more (`dungeon.py:646-650`).
  The town never has one (`dungeon.py:559-569`).

## 2. The cure, the win, and every way to change level
- **Cure**: the canned V5 map's `!` square, potion 21 with Lucifer on it
  (`dungeon.py:353-358`). V5 picks one of maps 0-19. The cure squares, from
  `swarm/tools/winpath.py cure`: (64,9) (57,7) (28,13) (32,8) (32,14) (3,3) (24,7) (5,3)
  (40,4) (48,4) (33,9) (50,4) (15,6) (44,5) (34,5) (5,15) (14,13) (26,6) (51,6) (52,13).
  No other source exists: random potions, the store and the trading post never make it
  (`potion.py:102-130`, `store.py:139-150`). Alter reality moves it within V5.
- **It must be carried.** The win is `store.ohome` (`store.py:1298-1346`): it searches
  the *pack* for potion 21. `ohome` runs only from the home prompt (`object.py:732-741`).
  That prompt needs no monster on the 8 squares around you (`player.py:1232`), and it is
  the only call of `died(DIED_WINNER)`. The pickup is the `t` at the floor prompt, inside
  a loop top, 0 turns (`object.py:29-45`). `d` drinks the cure.
- **Arrival squares are empty.** The game starts, and every `newcavelevel` and teleport
  ends, with `positionplayer()` (`ularn.py:272-274`, `dungeon.py:1088/1120`,
  `dungeon_obj.py:532`, `player.py:830-862`). That puts you on a square with no object
  and no monster, so no object event fires at the first loop top after an arrival (E1:
  2400 starts, all 8 classes).

| Change | Range per use | Cost | Prerequisite | Under time stop |
|---|---|---|---|---|
| Town shaft `c` (`object.py:598-626`) | town to V1, random x,y | the step onto it; the answer is free | none (slip damage if heavy) | fires when the stop ends on it |
| V1 shaft up (`object.py:628-663`) | V1 to town, beside the shaft | step | weight | same |
| Stairs (`dungeon_obj.py:442-485`) | +1 (down only on V1, V2); -1 (V2-V5; V1's are a dead end) | step | none | same |
| Pit / trap door (`dungeon_obj.py:537-569`, `object.py:694-716`) | +1, same x,y; death on V5 | each loop top on it rolls | luck | same |
| Elevator up (`dungeon_obj.py:578-595`) | V4: town 1/4; V3: 1/3; V2: 1/2 | step | 15% per new level, once per game, only on V2-V4 (`dungeon.py:584-589`) | same |
| Elevator down | not on V1-V4; on V5 it is death (`dungeon.py:591-596`) | | | |
| `Z` (`ularn.py:462-481`, `dungeon_obj.py:497-533`) | volcano rnd(4)+L-2 (2 up to 1 down, V5 floor, above V1 = town); town to town | 1 action | CL >= 10; 2/151 rock death | **works, 0 turns** (E2) |
| Teleport scroll or trap | same table | read action, or a loop top on the trap | scroll or trap | the scroll is blocked; the trap fires when the stop ends |

Nothing else changes level. The 17 calls of `newcavelevel` were checked one by one.
`object.py:620` (the town shaft) is the only way into the volcano from outside it.
Dungeon teleports clamp to 0-15, and a fall from DL15 is death.

**Fewest level changes.** Down: 1 shaft, then 2 more (V1 to V3 to V5), since no move goes
deeper than +2. Up: V5 has no up elevator and nothing climbs more than 1 from V5 (Z gives
V4 at best, the stairs V4). So you need 2: V5 to V4, then the V4 elevator to town (1/4,
if V4 rolled one). Without an elevator it takes 5 Zs or stairs. In all, at least 5 level
changes. You also need 1 step onto the cure (arrival squares are empty) and 1 step onto
home. Without time stop each of these is at least a half turn under haste.

## 3. Why time stop takes movement out of the count
One **cycle** costs 0 turns:
1. Cast `stp` while the stop is at 0. It sets `TIMESTOP`, and the regen of that same
   action sees it, so the clock does not move.
2. Walk or `Z` freely.
3. The action that brings the stop to 0 is also free.
4. At the next loop top: one object event on your square (stairs, shaft, elevator, cure,
   home), then **the monsters move once**.
5. Recast.

So every level change, every Lucifer lure step and the pickup cost one spell point and
no turn. A failed cast is the only full turn: it is cast with the stop at 0.
**E2 (`e2_timestop_chain.py`, output `e2_output.txt`), seed 75, Rambo:**
- Start t0. Step onto the shaft: t1. `c`: V1, t1. One action (the swing): t2.
- A V1 book on my square, read from the floor: still t2.
- `cstp`: t2. 6 `Z` presses: V5, t2.
- Two stop ends: Lucifer steps (5,3) to (4,2), then to (3,2), two squares off the cure.
- Walked onto the cure and let the stop end there: prompt, `t`, t2. Lucifer steps next
  to me and does not hit (HP unchanged).
- Recast. 5 `Z`s to town, 14 steps onto home, the stop ends there: `g`.
  `died(DIED_WINNER)` with the clock at **2**. That took 4 casts.

Stand-ins, edited because they are rolls that the ideal needs to go its way: the kill (exp
and the drop on my square), the spell the book teaches, INT 40 (Rambo has 3),
`rnd(23) != 7`, 60 SP, wall-walk against the 2/151 rock death, each climbing `Z` landing
1 level up, the other V5 monsters removed, and my position for each lure. Not edited:
the clock, the loop, every key, Lucifer's steps, the pickup and the win check.

## 4. Proof: every win has gtime >= 2
1. The cure is on V5 (section 2). The only way into the volcano is a town loop top on
   the shaft. The start square is empty, so at least one action and its `regen()` come
   before any loop top on the shaft. Call that regen R1.
2. R1 counts a full turn. Time stop at R1 needs a `stp` cast in action A1 at CL >= 9.
   CL starts at 1 (`player.py:567`). Experience comes only from kills (an action),
   floor objects at a loop top, or quaffs and reads (actions) (`raiseexperience`
   callers: `monster.py:1365`, `spell.py:1435`, `dungeon_obj.py:115/259/327/359`,
   `potion.py:180`; the rest are wizard or restore paths). Before A1 there is only loop
   top L0, on an empty square. Haste at R1 needs the drug (no pad in town, and a floor
   prompt) or CL 6. No class starts with `stp`, `has` or a high level
   (`player.py:351-421`; E1 checked CL 1, clock 0, no stop, no haste, a monster-free
   town (`dungeon.py:734-736`), and the shaft at king distance >= 1). So gtime >= 1
   after R1.
3. If two or more regens come before the arrival on V1, both count (same argument: no
   way to make CL 9 or have haste in town without an earlier counted action), and we
   are done. If there is exactly one, A1 was the step onto the shaft and the experience
   is still 0. The loop top that arrives on V1 used its single object event on the shaft
   (`object.py:620-626` returns), and you land on an empty square.
4. You are now on V1 without the cure, so another action A2 with its regen R2 must come.
   R2 is free only if time stop or haste is running. Time stop needs the cast in A2 at
   CL >= 9, but CL is still 1. Haste needs CL 6 or the drug, and no loop top has offered
   a pad. So R2 counts, and **gtime >= 2**. QED.
5. Two turns is reachable mechanically (E2): A1 is the shaft step and A2 is the kill.
   The kill puts the book on your square, you read it from the floor (0 turns), you cast
   `stp`, and everything after that is free.

**Tricks checked.** Zero-turn actions start no loop top (1b, 1c). `Z` and teleports skip
levels but need CL 10 or a read, and land on an empty square. Falls, stairs, shaft and
home fire only at a loop top, never on the start square. HasteStep's free odd action
needs haste already running. Monster moves and deaths give no exp. The store's book is
level 2 (`store.py:133`). Time warp, wizard and cheat exp (`ularn.py:515-567`) are out.

## 5. Facts the ideal relies on (E3, `e3_rules.py`)
- A kill's drop goes to a random neighbour of the **monster's** square
  (`monster.py:1386`, `dungeon.py:1151-1179`), and that neighbour can be your own square:
  512 of 4000 drops (1/8). Platinum and red dragons drop through
  `something(x,y,level)` (`monster.py:316-318`).
- `newobject(16)` is a V1 book (arg 16) 10.6% of the time. `readbook(16)` teaches
  rnd(29)+9, which gives `stp` (29) 1 time in 29 (`scroll.py:310-327`). The read happens
  at the floor prompt, inside the loop top: 0 turns (`object.py:78-100`; seen in E2).
- Platinum dragon 25,000 exp gives CL 13; red dragon 14,000 gives CL 12
  (`player.py:211-213`). Each level gives rund(3) SP (`player.py:807-810`): Rambo had 10
  SP at t8 on 21053.

## 6. The ideal route (2 turns) and a play target
**Ideal, every roll its way (2 turns):**
1. A seed whose start square touches the shaft (E1: Rambo seeds 75 and 280 among 300).
2. Step onto the shaft (t1), `c`. A dragon walks up next to you in V1's first monster
   move.
3. Swing the lance and hit (t2): CL 12-13. The drop lands on your square and is a V1
   book.
4. `r` reads it: `stp`. Cast `stp`, and it must pass.
5. Under the stop: `Z Z` to V5, and `Z` until you are inside Lucifer's 11x7 window.
   Then two stop ends let him take two steps off the cure.
6. Walk onto the cure and let the stop end there: `t`. Recast.
7. `Z` x5 to town, then `Z` or walk to beside home, step on, and let the stop end:
   `g`. Win at t2.

It needs at least 4 casts, so 4 SP. The rolls before the kill can only be steered by
choosing the seed: about 0.7% of seeds have the shaft next to the start, a hit is 5.6%,
the book lands on your square 1/8 x 10.6%, and the book teaches `stp` 1/29. So the
2-turn ideal is a lottery of roughly 1 in 10^8 seeds or worse.

**Target for the play lines: about t9 to t12 on a known kill seed.**
- Any time stop at turn T gives a win at T, plus one turn for each cast that fails with
  the stop at 0. On 21053 the record has CL 13 and 10 SP at t8, and a V1 book next to
  the kill.
- E4 (`e4_book_21053.py`, fork trials in a scratch lab) read that book from the floor
  at t9. It teaches `sph`, not `stp`, and waiting first (`.jr`) did not change the
  draw. Changing what the book teaches needs actions that draw random numbers before
  the read.
- Other ways in: other books on V1-V5 (0-2 per level, the same 1/29 for `stp`), other
  kill seeds from `lootscan`, or `has` (also 1/29).
- Rambo's casts pass only 15.9% of the time. Steer them, under the stop, with free `Z`s,
  or with confused steps (they draw rnd(30)) if confusion was quaffed earlier.
- Lucifer still hits for 121-220 if the stop ends with him next to you. Lure him two
  squares off first, as in E2. Never let a stop end on a V5 pit or trap door.
- **Without time stop** (paper only, not proven): at least shaft 1 + kill 1, then about 7
  hasted actions (2 Z down, step onto the cure, Z up, step onto the elevator, step onto
  home, and the cast). That is about 5 turns at best.

## 7. Proven or assumed
- **PROVEN (code plus experiment):** the clock rules in section 1 (E2, E3c/d); time stop
  cycles cost no turn, level changes, pickup and home included (E2); start conditions for
  all 8 classes (E1); drops on your own square, V1 books and their spell range (E3a/b);
  the bound gtime >= 2 (section 4: code reading, with E1 and E3 for the facts it uses).
- **ASSUMED (not run end to end):** that one seed lines up every pre-kill roll for the
  2-turn ideal (each roll shown possible alone, not all together in one real game); that
  fork trials let a play line steer the `stp` casts in practice; the no-time-stop
  estimate of about 5; that no forbidden-mode path (wizard, save restore) is open to a
  legal player.

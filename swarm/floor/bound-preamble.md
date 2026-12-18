# Floor through the preamble: no win can beat 2 game turns

Lens: what must be had before the descent can be fast (character level for `Z`/`stp`/`has`, the kill, gold,
the drug pad, Lucifer), what each costs at best, and the floor of each route class. Result:

- **Overall lower bound: gtime >= 2 at every win**, every class, seed and roll (time warp forbidden). Proved
  here from the preamble, independently of `bound-clock.md`, which reached the same 2 through the clock.
- The 2 is only reachable by a **time-stop route played by Rambo**. Every other route class has a higher floor:

| Route class | Floor (turns) | What sets it |
|---|---|---|
| time stop (`stp`, CL9, Rambo) | **2** | leave town + the kill; then everything free (clock §3) |
| time stop, any other class | 8 | CL9 needs >= 7 attacks (§4); assumed no mix beats it |
| haste from the spell `has`, no stop | 5 (6 if C = 2 and the CL is a kill) | 2 unhasted actions, then >= 6 hasted at half cost |
| haste from the drug, no stop | 8 | >= 6 unhasted actions before the snort |
| the record's class: drug + town trip for a hold scroll | 12 | the trip adds 4 hasted actions, the read 1 |
| no haste, no stop, `Z` from a kill | 8 (9 if C = 2) | L + kill + D 2 + C + U 2 + H 1 |
| no haste, no stop, traps/elevator only (no CL) | 7 (8 if C = 2) | the travel floor T |

Experiments (sandbox: fresh headless games in a separate process, state edited to set scenes; never a labs/ game):
`swarm/floor/experiments/preamble/preamble.py kits|town|arrive|lucifer|drug|hp [n]` and `killdp.py` (pure tables).
Run from the repo root with `USER=agent PYTHONPATH=.`.

## 1. Facts used (PROVEN: code + experiment)

Terms: a **costed action** is a key whose parse leaves `nomove` 0, so `regen` runs once (ularn.py:711-718);
UI keys and blocked moves are not (bound-clock §1). The loop runs `lookforobject` once per pass, before monsters
and before the key (ularn.py:692-700): every floor prompt (shaft, stairs, pit, book, drug, shop, home) is paid
for by the costed action that put or kept you on the square, never again.

- **F1 Start.** gtime 0, CL1, gold 0, HASTESELF = TIMESTOP = 0, on an empty town square (player.py:541-590:
  `c[]` zeroed, no class sets gold; position 580-583). Kits (player.py:351-423, args 470-500): potions and
  scrolls of types 0-5 (sleep..strength; enchant armour..create item), the Rogue's stealth, the Wizard's treasure
  finding; known spells pro, mle, chm, ssp only. Exp. `kits 15`: all 8 classes, 15 seeds, every quaff, read and
  cast as the first action: min gtime 1, max CL 2 (raise level), haste 0, stop 0, gold 0, never off level 0,
  nothing ever lies under you after it (create item puts its object on a neighbour: dungeon.py:1151-1180).
- **F2 What can make an action free.** Only `regen` moves the clock (bound-clock §1). It is skipped while
  TIMESTOP > 0 (player.py:1435-1440); under HASTESELF > 0 it ticks on every second regen, HasteStep starting at
  0 (player.py:1446-1454), so n hasted regens cost floor(n/2) and the first is free. The only writers of a
  positive HASTESELF or TIMESTOP (grep of all assignments): the drug from the floor (object.py:760-769), the
  spells `has` and `stp` (spell.py:1014-1016, 1098-1100), CL98 (player.py:718-719), spell extension and `per`
  (multiply a running effect / need CL12). `has` needs CL6, `stp` CL9 (`3*CL+2 >= index`, spell.py:852-855).
- **F3 The drug.** Speed exists only as the pad's ware, sold into the pack (store.py:1156); no level generator
  or monster drop makes it (grep: OSPEED is created nowhere else). It works only from the floor (object.py:760).
  The pad is placed only on new levels of index >= 4 (dungeon.py:649), never in town. Exp. `drug`: step onto
  the pad 1, buy 0, step off 1, drop 1, a turn that stays 1, snort 0 (HASTESELF 201); a step instead of the stay
  leaves the speed behind with no prompt. (Side find: trying to drop on the pad square costs a turn.)
- **F4 Arrival squares are empty.** Every level change ends in `positionplayer` (dungeon.py:1088, 1119), which
  moves you to the nearest square with no object and no monster (player.py:830-862); Z lands by
  `positionplayer` too (dungeon_obj.py:527-531). Exp. `arrive 100`: 500 Zs and 300 up-elevator rides, 0 arrivals
  on an object. So no trap, shaft, stairs, book or cure fires on arrival: **one costed action makes at most one
  level change**, and reaching any object square after an arrival is a further costed step.
- **F5 How far one action moves you** (exp. `arrive 100` matches the code). Volcano teleport `rnd(4)+L-2`,
  clamped, above V1 = town (dungeon_obj.py:521-526): at most 2 levels down, 1 up (V5: V4 24%, V5 76%; V1: town
  24%). Stairs down only on V1, V2 (dungeon.py:577-582); pits and trap doors +1; down elevators only on DL1-10,
  DL15, V5 (dungeon.py:591-596; V5 = death); up elevators on V2-V4 among volcano levels (dungeon.py:584-589):
  V4 reaches town 20/100 in the exp. Z in town stays in town (exp. `town`: 200 Zs, level 0 only). Dungeon levels
  never lead to the volcano (teleports clamp to 0..15, elevators stay in 0..15): V1 is entered only by the
  town shaft (object.py:598-626), whose square is not the start square (F1).
- **F6 Lucifer.** He stands on the cure when V5 is made (dungeon.py:353-358; exp. `lucifer 20`: 20/20). An
  adjacent monster's move is an attack and it stays (monster.py:664-670; exp.: 19/19 seeds, he hit and stayed on
  the cure). From 2 away he steps next to you and the cure is still 2 away (exp.: 20/20). He leaves the cure only
  by his own move; a random (scared) move needs both the Hand of Fear and scare monster, and then half the time
  (monster.py:1108-1114). He cannot be genocided (only monsters < DEMONLORD, spell.py:804). Rambo at CL13 has at
  most 44 HP (exp. `hp 30`) against his smallest hit of 121 (damage 100 + rnd(100) + level 20, monster.py:1434-1435).
- **F7 The kill.** The lance does 10,000 (monster.py:1189-1190): any non-demon dies to one landed swing (to-hit
  4/71 at CL1, monster.py:1236-1241). Exp needed: CL6 160, CL9 1,280, CL10 2,560 (player.py:211-224). Every
  monster worth >= 1,280 has >= 80 HP (green dragon 80 HP/2,500 exp gives CL9 only; bronze dragon 90/4,000 the
  first CL10+). Other classes hit for at most 10 at CL1 (exp. `kits`: fullhit(1) <= 9, damage `rnd(fullhit)+1`,
  monster.py:1243-1246); magic missile `rnd(2(CL+1))+CL+3` (spell.py:868-870). `killdp.py`: by kills alone a
  non-Rambo class needs >= 4 attacks for CL6, >= 7 for CL9 and for CL10, even with every hit at maximum.

## 2. The bound: gtime >= 2 (PROVEN)

1. **Travel floor T >= 7 costed actions** in any win (8 unless Lucifer is scared):
   leave town L >= 1 (F1, F5: a step onto the shaft); V1 to V5 D >= 2 (F4, F5: +2 levels per action at most);
   the cure C >= 1 (F4: you never arrive on it), and >= 2 unless scared (F6: on the first V5 arrival he is on it;
   if you are adjacent he stays, if not the cure is >= 2 away; a second V5 visit costs >= 2 actions more);
   V5 to town U >= 2 (F5: one action reaches V4 at best, V5 has no up elevator); home H >= 1 (F4).
2. **a1 costs 1.** At the start nothing is hasted or stopped (F1), and no first action can set either before its
   own regen: no class knows `has`/`stp`, no kit item hastes, the start square is empty (F1, F2).
3. **a2 exists** (T >= 7) **and costs 1.** It is free only if haste or stop is running at its regen (F2). Before
   that regen the player has done one costed action plus free prompts on one square: (a) the drug needs to have
   been bought on a pad, dropped and stayed on (F3: >= 3 costed actions on a level of index >= 4); (b) a `has` or
   `stp` cast as a2 needs CL >= 6 and the spell known, but after a1 the CL is at most 2 (F1: a kit potion, or one
   floor object reached by a1's step; town holds no CL source, and a step out of town lands on an empty square, F4);
   (c) CL98, extension, `per` are out of reach. So gtime >= 2 after a2. QED.

Tightness: Rambo, shaft next to the start (a1, t1), lands next to a sleeping V1 monster worth >= 1,280, the swing
lands (a2, t2), the kill's drop (dungeon.py:1151-1180 places it around the monster, your square included) is a
book under you, read from the floor (free), it teaches `stp` (1/29, scroll.py:310-327), the cast works (free,
F2), and the rest runs under chained stops at 0 (bound-clock §3, sandbox win at gtime 2 on 4 seeds).

## 3. Floors per route class (PROVEN from §1-2, counting costed actions)

- **Stop**: 2 (§2). Non-Rambo: CL9 needs >= 7 attacks (F7), so the stop starts no earlier than t8.
- **Haste only, `has`**: a1, a2 unhasted (§2 shows no haste can run at a2's regen), so gtime >= 2 + floor(n/2)
  with n = N - 2 hasted regens. N >= T + 1 (the cast, free as the first hasted regen) >= 8, n >= 6 -> **5**. If
  the CL comes from a kill (the only fast source, F7), the kill is a2 and not travel: N >= T + 2, n >= 7 (8 with
  C = 2) -> **5-6**. Rambo: shaft, kill with the book under you, `c has`, then Z Z, step step, Z, elevator, step.
- **Haste only, drug**: before the snort, >= 6 unhasted actions: L, a gold source (kit gold is 0 and the lance
  cannot be sold: items-shops.md; a pile step, a kill, or the trading post), the step onto the pad, off it, the
  drop, the stay (F3). Four of them are not travel (the step off may be), so N >= T + 4 >= 11 and
  n = N - 6 >= 5 -> 6 + 2 = **8** (9 with C = 2).
- **The record's class** (drug, then a town trip for hold scrolls, `Z` from the lance kill): 6 unhasted
  (the kill can be the stay; on seed 21053 it came first, 7), then hasted: Z to town, post, store, shaft, D 2, read hold, C 2,
  U 2, H 1 = 12 -> 6 + 6 = **12**. The record (36) sits 24 turns above its own class floor.
- **No haste, no stop**: gtime = N >= T = **7** (8 with C = 2); with `Z` the kill adds 1 -> **8** (9). A trap-only line (visible
  teleport traps next to each landing, an up elevator on V4) needs no CL at all, so any class reaches it on paper.

Minimum over classes: **2**.

## 4. The preamble, segment by segment (best case, PROVEN floors)

| Prerequisite | Earliest gtime it can be held | Notes |
|---|---|---|
| standing on V1 | 1 | shaft adjacent to the start: 1-2 seeds in 300 per class (exp. `town 300`) |
| first kill done | 2 | town has no monsters (dungeon.py:734-736); a kill is a costed action, never free before a3 |
| CL9 (`stp`, `hld`) / CL10 (`Z`) | 2 Rambo; >= 8 others | F7; one landed lance swing on a >= 1,280 / >= 2,560 monster |
| a V1 spell book | 2 (under you) / 3 (next to you) | only a kill's drop can lie under you (F4) |
| `has` running | 2 (cast as a3, free) | needs the book to roll `has` (1/29) or a lamp wish (items-shops.md) |
| `stp` running | 2 (cast as a3, free) | as above with `stp`; Rambo's cast works 16% a try, failures cost 1 |
| 100 gold (the drug) | 1 (trading post next to start) / 2 (a V1 pile) | Rambo has nothing sellable: the V1 pile or a drop |
| drug haste running | 6 (hasted from the 7th action) | F3; seed 21053 has it from t15 |
| a hold scroll in the pack | 5 | L, kill + book, Z to town, post, store (5,000 a scroll); reading it is 1 more |
| Lucifer off the cure, no hit | stop: free at boundaries; else a hold, the lure or haste parity | F6: one hit kills Rambo |

Is the hold needed? **No route needs it in principle**: under stop he never acts except at boundaries you place
(bound-clock §3); without stop a hit-free lure exists on 15 of 20 canned maps with doors open (win-path §5,
8-36 turns, not re-run here). In practice a non-stop Rambo line needs the hold (or `hld`) because the lure costs
more turns than the trip. Is `Z` needed? No: the stop route walks free, and a trap-only line has floor 7-8 on paper;
but `Z` makes the non-stop lines shorter and costs nothing beyond the kill the stop route makes anyway.

## 5. Tricks checked against the argument

- Zero-turn actions: prompts, shops, UI keys, blocked moves are free but change no level and give no CL (F1, §1).
  Confused bumps burn RNG only. A `Z` below CL10 is a costed no-op (seen in the sandbox: "You don't know how to
  teleport yet" costs a turn).
- Level skips: one action moves at most 2 levels down and 1 up from V5, and never chains (F4, F5). No route
  from the dungeon reaches the volcano. The town Z never leaves town.
- Clock stops: only TIMESTOP, and nothing sets it before a3 (§2). Haste cannot make a1 or a2 free (§2).
- Start conditions: no class starts hasted, above CL1, with gold, knowing `has`/`stp`, or on an object (F1).
- Lucifer avoidance: not genocidable, scared only with the Hand of Fear plus scare monster (F6); counted as C >= 1
  in the proven bound, so even that escape is covered.
- The win check needs only the cure in the pack on the home prompt (store.py:1298-1346): no other preamble item.

## 6. The ideal route and practical targets

**Ideal: 2 turns** (rolls: shaft adjacent ~0.5%; a >= 1,280-exp monster adjacent on the V1 landing; the 4/71
swing; the drop is a book (~4/37 of `something` slots, items-shops.md) placed on your square (~1/8); it teaches
`stp` (1/29); Rambo's cast works (16%); enough SP for the chain (12 level-ups x rund(3))). Keys: step, `c`,
swing, `r`, `c stp`, then Z/walks under chained stops as in bound-clock §3.
**One turn worse, far likelier: 3** - the book (or a brass lamp: wish for `stp`) lies next to you: step onto it
(t3), read or rub (free), cast (free). Every failed `stp` cast adds 1.
**Target for the play lines on seed 21053**: the record opening `uukkkkc.u` kills the platinum dragon at t8 (CL13)
and its book is one step away (t9). Read it instead of taking it: it teaches `stp` 1 time in 29, rolled at the
read, so fork the waits of the opening (`.` against a `c` burner at equal cost) until it does, then cast until it
works. **t10-t12** if a variant teaches `stp`, with no gold, no town trip, no hold, no drug. Below that needs a
seed with the shaft near the start and the kill on landing (scan kill seeds by playing their opening).

## 7. PROVEN vs ASSUMED

PROVEN (code + sandbox experiment): F1-F7; the travel floor T >= 7 (8 without a scared Lucifer); gtime >= 2;
the class floors of §3 given T; the segment floors of §4 except where marked below.

ASSUMED (not checked by experiment here):
- That no monster attack or spell moves the player between levels (win-path §4 says so; callers of
  `newcavelevel` read, not each tested).
- That for non-Rambo classes no mix of raise-level potions, thrones and kills reaches CL9 in fewer than 7 actions
  (`killdp.py` covers kills only; each potion or throne sit gives at most 1 level per action).
- The lure numbers (8-36 turns), the lamp-wish rule, the store prices and the book odds: taken from win-path.md and
  items-shops.md, not re-run.
- The odds in §6 (rough products), and that a seed with the whole 2-turn chain exists (none found).
- The 2-turn chain's later part (free Z travel, boundary lure, free home) is bound-clock's sandbox result on 4 seeds.

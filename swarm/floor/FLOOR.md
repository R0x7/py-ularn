# FLOOR: the fewest game turns a SPEED win can take

Synthesis of `bound-movement.md`, `bound-clock.md`, `bound-preamble.md` and the play lines, every step attacked.
**Proven lower bound: 2 turns** (gtime at the win, any class, seed or roll, time warp forbidden). **Unchanged in
rev 8 (after play round 7): not lowered, not raised.** No round-7 evidence breaks P1-P6 (§1); nothing raises it (§2).
**Record: 6** (speed-5 leg 6, Rambo seed 7570577, family N' at t6, swarm/records/speed-5.json): stop at t6, naga
confusion before the first V5 arrival, every later turn free. **To beat it: t_stop <= 5 plus a 0-turn remainder;
one is live: 16887484, confused stop at t5, V5 map 13 chosen, game speed-4-t5 mark `lure2` (A1).**

## 1. The bound: gtime >= 2 at every win (survived every attack)

| Step | Claim | Code | Experiment |
|---|---|---|---|
| P1 | `gtime` moves only in `regen`: +1, or +1 every 2nd call under haste, and nothing while TIMESTOP > 0. The only other writers are the start (0), school (+) and time warp (forbidden). | player.py:587, 1430-1454; store.py:569; scroll.py:216 | clock E: waits 1, hasted 0/1, stopped 0 |
| P2 | One `regen` per action that leaves `nomove` 0. `nomove` comes only from UI keys and blocked moves (ESC-cancelled commands do not set it: a full turn). Floor prompts run at the loop top, so they are paid for by the action before. | ularn.py:690-721, 373-668; player.py:605-629 | shaft `c` 0, floor read 0 |
| P3 | Start: CL1, gold 0, no haste or stop, on an empty town square, no monster in town, no class knows `has` or `stp`. | player.py:351-423, 541-590; dungeon.py:734-736 | E1: 2,400 starts, all 8 classes |
| P4 | The cure exists only on V5. The win is the home prompt with the cure in the pack. | dungeon.py:353-358; potion.py:41,102-130; store.py:1298-1346; object.py:732-741 | win-path dossier |
| P5 | The volcano is entered only by the town shaft, never the start square. So a1 exists, and nothing can stop or haste its regen: the only writers of HASTESELF/TIMESTOP are the drug, `has`, `stp`, CL98, extension and `per`. | object.py:598-626, 760-769; spell.py:1014-1016, 1098-1100; player.py:718 | E1: shaft distance >= 1 |
| P6 | After a1 you have CL <= 2, no cure, and stand on an empty arrival square. So a2 exists. Its regen is free only under stop (CL9), `has` (CL6) or the drug (pad, buy, drop, stay). None is possible yet. **gtime >= 2.** | player.py:830-861; spell.py:852; dungeon.py:646-650 | preamble `kits 15` |

**Round-7 evidence vs P1-P6.** Stealth (N5b) acts on V5 after a2 and writes no clock (scroll.py:257-259). The t4
and t5 stops use free prompts, free casts and stopped ticks (P1/P2). N14 is P6/N1 seen in play. "A c=0 read's cast
is one fixed draw" is per seed. None touches a1, a2 or the start. **The bound stays 2; nothing lowers it.**

## 2. Why 2 cannot be raised (rev 8: no new wall; every link of the t2 chain seen, L1-L4 on one seed)

**Search cannot raise it.** `header.set_seed` passes any Python int to `random.Random.seed` (header.py:29-35):
the seed space is unbounded, so only an event of probability exactly 0 would. The t2 chain, link by link:
- **L1-L3 the t2 kill with the book under you** (5108723 `kck`; now also 12021973 `lcy`, 10672764 `kch`, 7783626
  `ncy`, 11074993 `lck` in the scans: ~1 per 1M seeds). CL 12-13 from a red/platinum dragon (>= 10: Z works, N13).
- **L3' the read is 1/29 for `stp`** (scroll.py:310-328: `i = rnd(splev[arg]-9)+9` for arg > 3). At t2 c = 0 is
  forced (a burner is a paid turn), so it is one fixed draw per seed. Seen at c=0: 8254860, 8351989 (t5).
- **L4 the cast at the read's own turn** (`rnd(23)!=7`, `rnd(18)<=INT`, `3CL+2 >= 29`, spell.py:846-852; 16% at
  INT 3): seen (16780459 t4, 10655512 t7, 7570577 t6). Fails on 8254860, 8351989, 10672764 (one fixed draw each).
- **L5 the 0-turn remainder: seen end to end in a record** (7570577: naga N' at Z8, V5 first built at Z9 after it).
**What would raise it:** a code fact making L3'-L5 jointly impossible at t2 (none in eight revisions), or a rule
change. Families P, S, B', D cannot reach 2 (§4); U, B, N, N' can. Per seed: ~1e-6 (L1-L3) x 1/29 x 0.16 x L5 (~1/2).
**Seen together (rev 8):** L1-L4 at t4 on 16780459 (kill t2, 2 steps, c=0 stp, cast works; L5 failed: V5 = map
0 at Z2); L4 + family B before V5 at t5 on 16887484. **Attack tried (rev 8): a coupling in the read-cast window.**
`rand()` is one `getrandbits(31)` = exactly one MT19937 output per draw (header.py:39-53), and nothing runs between a
floor read and the next command, so L3' + L4 are 3-4 CONSECUTIVE outputs (`rnd(29)`, `rnd(10)`, scroll.py:324-336;
`rnd(23)`, `rnd(18)`, spell.py:846). MT19937 is 623-distributed at 32 bits, so no pattern of them is impossible. A
zero coupling would have to span town + level generation (>> 623 outputs) to the kill or to L5: none known.

## 3. Rules (code, play lines, sandbox)

- **N1 CL1 Rambo dies to any blow** (HP 1, AC 0; player.py:413-420, monster.py:1461,1481). Your swing hits a red
  or platinum dragon 4/71 (`rnd(71)<5`, monster.py:1236-1239); a miss is death.
- **N2 Every confusion before the kill is a death.** After the kill the writers of CONFUSE are: potion of
  confusion (potion.py:254; floor 1/41 of potions; the DND store sells 2, store.py:156), pad LSD/shrooms
  (object.py:795,816), naga/umber hulk special 11 (monster.py:586); store.py:584 only shortens it.
- **N3 Lamp:** `rnd(120) < 8` on a new level; genie `rnd(100)+CL/2 > 80`, angry `> 90` (object.py:360-404). Only
  the floor prompt rubs; the genie lets you NAME stp (no 1/29). Lamp-first (rub at CL1) is ~1e-7 a seed.
- **N4 Haste parity:** monsters move only when HASTESELF is 0 or odd (monster.py:1597-1600); frozen in a chain.
- **N5 The V5 map (rev 7).** Drawn (`rund(20)`, dungeon.py:319) at the FIRST V5 arrival and kept. A choice only
  if confusion comes before that arrival, in ANY node of the stop tree (a child's chain can build V5 at its Z1).
  Every '.' of a canned V5 map holds a monster (dungeon.py:348-364). Easy: 6, 12, 13 (walk-in); hard: 1, 5 (sealed
  pocket, landing hunt + outside lure); traps (monster squares next to the cure): 0, 4, 11, 14 and most others.
- **N5b Stealth (rev 8).** With STEALTH > 0 `movemonst` moves only STEALTH_AWAKE monsters (monster.py:1665-1680);
  AWAKE comes from moving (monster.py:685), being hit, or some births. A floor stealth scroll read at a boundary (0
  turns, one draw, scroll.py:258) leaves never-moved guardians inert (labs/speed-4/leg7/sandbox/stealth.py, 30/30).
  But Lucifer sits ON the cure (dungeon.py:353-358) and every lure moves all monsters in YOUR window (N10): a trap
  map needs a lure square whose window holds Lucifer but no movable cure neighbour. **Map 0 fails** if the silver
  dragon (63,9) can step: it shares the cure's row, and a window with x=64 but not 63 needs px=69 > MAXX-1.
- **N6 What draws.** Prompt answers (read, rub, drink, door `o`), confused move keys (`rnd(30)` each, maybe
  `rund(9)`, player.py:605-607), casts at TS 0, Zs (landing + new level), your swings and kills (level-ups),
  monster attacks. No draw: monster movement, walks, stays, UI keys, unconfused bumps, swings and casts under the
  stop (monster.py:1223, spell.py:843); a failed `cstp` = an untargeted `cmle`. **Under a confused stop the boundary
  draw state depends only on the COUNT of confused move keys** (speed-5 leg 6, offs.py): every recast is steerable.
- **N7 Floor prompts never run under the stop** (object.py:288-290); drop/quaff/read are refused there
  (ularn.py:392-438). At a boundary the prompt runs, then `movemonst`: a floor potion or gold costs 0 turns, a
  pack potion 1, a pad 2. Shaft prompts are floor prompts: **under the stop only Zs change level.**
- **N8 The pad** rolls 25% on every new level of index >= 4 (dungeon.py:647-650). Potions `rnd(4)+3` a level.
- **N9 Spell sources:** book read, lamp genie, CL100, wizard mode. The DND book is arg 2: never `stp` or `has`.
- **N10 Monster window** x+-5, y+-3 (monster.py:1617-1620); Lucifer walks through walls. V-levels use
  makemonst(12), ids 47-56: the spirit naga is the only volcano confuser; one attack at HP 37 confuses and leaves
  you alive 8.3%. A naga next to you at any boundary attacks before the recast: 0-turn confusion (records 8, 6).
  **The blow depends on your square** (same naga: HP -1, -11, 35 or confusion from different adjacent squares).
- **N11 The read knob, with kinds.** Ignore the book prompt and burn c turns; each burner count gives a fresh 1/29
  read of the same book. No monster in reach: one stream per count of draw-making burners (stays add none). A
  monster adjacent: cmle / stay / swing / attacked step differ: 2-3 reads at c=1, 3-5 at c=2, 4-5 at c=3
  (experiments/round7/deep3.py, 4 t2 kills: only 10672764 reads `stp`, at c=3 = t5, and its casts fail).
- **N12 A fixed first stop is a finite search (rev 7).** Unconfused, the Z chain is fixed; at a boundary the recast
  and child chain depend only on (k, d), d = draws made there, whatever made them. **Closed doors give d=1** (`o`
  draws rnd(11), dungeon_obj.py:137). Search = (first-V5 index) x (distinct d). stopeval.py settles a stop.
- **N13 A CL9 kill cannot finish at t_stop.** The innate Z needs CL >= 10 (player.py:36; ularn.py:476-482); under
  the stop only Z changes level (N7) and nothing raises CL. Prune green-dragon kills.
- **N14 No knob before the kill (rev 8).** CL1 Rambo has 0 SP and dies to any blow: nothing draws from the V1
  arrival to the swing; only the KIND struck matters (walkkill.py). Free prompts on kill-to-book walks: 4 of 79
  rows, none drew (a2walk.py): N11 stands. A floor heroism/learning potion before the cast raises the INT threshold.
- Kept: confusion does not wear off under the stop; `stp` lasts `rnd(20)+2CL`, 1 SP; a cast under the stop is
  refused but costs the SP; a recast works only at TS 0; failed casts at TS 0 cost SP and a turn. Volcano Z:
  `rnd(4)+level-2`, below V1 = town (dungeon_obj.py:518-525); 2/151 death in rock per Z.
- **Dragon blows at AC 0.** Special 3 (bronze, silver, red) always breathes: `rnd(20)+25-AC` >= 26
  (monster.py:1463-1470, 475-482). A dragon next to the cure kills at the cure boundary unless lured off (record 6).

## 4. Floors by route family (t_kill >= 2; d = paid steps; c = N11 burners; f = failed casts before the stop)

| Family | Confusion from | Win turn | Floor |
|---|---|---|---|
| U: unconfused, fixed chain | none | t_stop = t_kill + d(book) + c + f | 2 (a lottery; V5 map fixed, N5) |
| N: naga blow before the stop | blow, 0 turns | t_stop | 2 (~1/400 a seed) |
| **N': naga blow at a boundary (record 6)** | blow, 0 turns (N10) | t_stop | 2 (before first V5, N5) |
| B: floor confusion potion at a boundary | potion, 0 turns (N7) | t_stop | 2 (before first V5, N5) |
| P: floor confusion potion before the stop | potion at its prompt | t_kill + d(potion) + d(book) | 3 |
| S: store potion bought at a boundary | pack potion, 1 turn | t_stop + 1 | 3 |
| B': pad at a boundary | LSD, drop + stay | t_stop + 2 | 4 |
| D: the pad recipe (records 17, 36) | LSD | t_kill + gold + pad + off + drop + stay + book | 8 |

**Beating 6 needs U/N/N'/B with t_stop <= 5 (S: t_stop <= 4).** **Seed floors:** **16887484 = 5, open** (B at k=2
before V5 at Z7; A1). **16780459 >= 6 in practice** (t4 stop; every node maps 0, no live confusion; N5b vs stealth).
**7570577 = 6, met.** 10655512 = 8 in practice (maps 4/14). 1040499 = 8. 5058123 >= 8. **>= 6 (no stop by t5):**
8254860, 8351989, 10512399, 11136982 (c=0 t5 reads, cast fails), 10672764, 13139695, 12021973, 7783626, 11074993.
**Rates:** book read by t7 ~1/20k; t2 kill + book ~1/1M; **t_stop <= 5: 2 in ~12M seeds** (scans STOPPED now).

## 5. Attacks for play round 8, ranked (self-contained briefs)

**A1. Finish 16887484 = a 5-turn win.** Game labs/speed-4-t5, mark `lure2`: t5, V5 map 13, (41,8), TS 27, SP 5,
HP 35, confused; Lucifer (invisible) predicted on the door (42,7) of the cure pocket (x44 y3-8 + (43,3),(43,4),(43,7)).
Plan (labs/speed-4/NOTES.md top): lure 3 from (41,5) (NOT (41,6)) so he steps N to (42,6); walk (41,7)->(42,7)->
(43,7)->(44,6)->(44,5); cure boundary `t` + cstp (labs/speed-5/leg6/offs.py, ANS=t: extra confused keys steer each
recast); climb.py, home, stays, home prompt. SP 5: lure, cure, ~2 climb boundaries. Confirm Lucifer's square by a
seen move first. Fallbacks: `lure1`/`confstop`; from `confstop` map 12 `hhZhhhhhZhZ` or map 6 `hhZhZhhhhhhhZ`.

**A2. Restart the scans (t_stop <= 5; <= 4 once A1 lands).** Both are stopped. speed-4: labs/speed-4/leg7/restart.sh +
keep.sh (exact line in labs/speed-4/NOTES.md, Background jobs; bp4 ~14k seeds/min a process); speed-5:
fprestart.sh on 22M-30M, better with bp4's opening gate. On a hit: zalone.py, stopeval.py SEED KEYS OUT 4 40 5;
need a confusion node before the first V5 or an easy map, then the A1 endgame. ~1 finishable stop per 6-12M seeds.

**A3. Stealth on trap maps (cheap static check; could revive 16780459, a t4 stop).** With swarm/tools/lure.py and
the map-0 walls (labs/speed-4/leg7/hit, look.py): can the silver dragon (63,9) step when Lucifer is lured? List
stealth scrolls at boundaries of 16780459's tree (se_/zt2_ files); repeat for maps 4, 11, 14. Gate: a lure square
that moves Lucifer off (64,9) and leaves all three cure neighbours unmoved, then a stealth read before the cure.

## 6. Open question: L5 yield per t_stop <= 5 hit (1 of 2 so far: 16887484 yes-so-far, 16780459 no).

## History of bound changes
- Round 0 (`bound-*.md`): bound 2, proven three ways (clock, movement, preamble). Ideal 2 as a lottery.
- Rounds 1-5: 2 kept. Read-steering by waits refuted; unbounded seed space (header.py:35): search cannot raise it;
  records 36 -> 17 -> 9 (S) -> 8 (N'); t2 drop measured (round4/dropkill.py); t2 opening seen (5108723); N11, N6.
- Rev 6: 2 kept. L4 and family B seen at t7 (10655512). N5 corrected, N6 (cstp = cmle draws), N11 kinds, N12.
- Rev 7: 2 kept. Record 8 -> 6 (7570577, N' at t6: L5 seen end to end). V5 map classes; N12 (k, d) + door knob;
  N13 (CL9 kills cannot Z); N11 checked at c=3 on four t2 kills.
- Rev 8 (after play round 7, this file): **2 kept, neither lowered nor raised.** Stealth (N5b) breaks only the old
  "trap maps are fatal" reading of N5, not P1-P6. L1-L4 seen together at t4 (16780459); B before V5 at t5
  (16887484, live: A1). N14 (no knob before the kill). Read-cast window: consecutive MT outputs, no zero coupling.

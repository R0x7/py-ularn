# FLOOR: the fewest game turns a SPEED win can take

Synthesis of `bound-movement.md`, `bound-clock.md`, `bound-preamble.md` and the play lines, every step attacked.
**Proven lower bound: 2 turns** (gtime at the win, any class, seed or roll, time warp forbidden). **Rev 12 (after
play round 11): not lowered, not raised.** Round 11 broke two assumptions of the L5 *raise* argument (§2: confusion
is not required; SP needs lures + 1), and this revision found L1 over-widened (§2: only red/platinum dragons drop a
book). None of them touches P1-P6, the proof of 2 (§1). **Record: 4**, twice: 63884086 (speed-5, unconfused, heroism
INT 14) and 77732926 (speed-4, family R, naga confusion). **To beat it: t_stop <= 3 plus a 0-turn remainder.**

## 1. The bound: gtime >= 2 at every win (survived every attack)
| Step | Claim | Code | Experiment |
|---|---|---|---|
| P1 | `gtime` moves only in `regen`: +1, or +1 every 2nd call under haste, and nothing while TIMESTOP > 0. The only other writers are the start (0), school (+) and time warp (forbidden). | player.py:587, 1430-1454; store.py:569; scroll.py:216 | clock E: waits 1, hasted 0/1, stopped 0 |
| P2 | One `regen` per action that leaves `nomove` 0. `nomove` comes only from UI keys and blocked moves (ESC-cancelled commands do not set it: a full turn). Floor prompts run at the loop top, so they are paid for by the action before. | ularn.py:690-721, 373-668; player.py:605-629 | shaft `c` 0, floor read 0 |
| P3 | Start: CL1, gold 0, no haste or stop, on an empty town square, no monster in town, no class knows `has` or `stp`. | player.py:351-423, 541-590; dungeon.py:734-736 | E1: 2,400 starts, all 8 classes |
| P4 | The cure exists only on V5. The win is the home prompt with the cure in the pack. | dungeon.py:353-358; potion.py:41,102-130; store.py:1298-1346; object.py:732-741 | win-path dossier |
| P5 | The volcano is entered only by the town shaft, never the start square. So a1 exists, and nothing can stop or haste its regen: the only writers of HASTESELF/TIMESTOP are the drug, `has`, `stp`, CL98, extension and `per`. | object.py:598-626, 760-769; spell.py:1014-1016, 1098-1100; player.py:718 | E1: shaft distance >= 1 |
| P6 | After a1 you have CL <= 2, no cure, and stand on an empty arrival square. So a2 exists. Its regen is free only under stop (CL9), `has` (CL6) or the drug (pad, buy, drop, stay). None is possible yet. **gtime >= 2.** | player.py:830-861; spell.py:852; dungeon.py:646-650 | preamble `kits 15` |

**Round-11 evidence vs P1-P6 (rev 12, checked).** Heroism, lures, unconfused recasts, the town walk: all after the
stop, no clock write. **Haste note confirmed** (clock.py haste, rerun): `HasteStep` is a global that starts at 0 and
changes only while hasted (player.py:257, 1447-1454): a `has` cast from rest costs 0, the next action 1, then 0/1.
That is P1's "every 2nd call"; P6 still holds (`has` needs a book and CL6, impossible by a2). Z rock death is
**2/151** (`rnd(151) < 3`, rnd = 1..x: header.py:43, dungeon_obj.py:497), not 3/151 as a play line said.

## 2. Why 2 cannot be raised (rev 12: L1 narrowed, L5 rewritten, t <= 3 enumerated)
**Search cannot raise it.** `header.set_seed` passes any Python int to `random.Random.seed` (header.py:29-35):
the seed space is unbounded, so only an event of probability exactly 0 would.
**Every stop by t3 (rev 12, from P1/P2).** t_stop = s + v: s >= 1 paid town steps, v >= 1 paid V1 actions before
the working `cstp` (swing, step, burner, failed cast, wait for a step-in). Town walks draw nothing (P3), so V1 and
the arrival square are FIXED per seed; s only shifts parity and `rmst` (shift lemma). Cases: **t2** = s1 v1: K (the
first V1 action kills, the drop is a book under you, c=0 read stp, c=0 cast). **t3** = s2 v1: K; s1 v2: K+d (a step
to the drop), K+c, K+f, wait-or-miss then K, R, R', lamp-R (step onto a lamp, rub at the free prompt: genie 18% at
CL1, upset 10% = death at HP 1, object.py:359-371; then K). H (`has` read first) adds nothing: its cast is free but
the next action ticks, so stp must still come from a second source, and the `has` book needs the same early kill.
- **L1 (rev 12, narrowed; code + sandbox).** On death a V kind leaves an item only via `dropsomething`, which makes
  one for **red and platinum dragons only** (monster.py:314-328); others leave gold (dragons, worm) or nothing, and only
  leprechauns carry items (monster.py:705-715, 1366-1386). `round11/dropkinds.py` (400 lance kills per kind): books
  45 red, 55 platinum, 0 for the other 7. So **K needs a red (14000 -> CL12) or platinum (25000 -> CL13) victim**;
  R/R'/lamp-R (book already on the floor) take any of the 7 kinds with CL >= 10 (player.py:211). The "worm drop"
  in 76488987 was a floor book. Hit = 4/71 at CL1 (monster.py:1235-1239). K at t2 seen ~1 per 1M seeds
  (5108723, 12021973, 10672764, 7783626, 11074993, 42411260); L2 lands on you >= 1/8 (dungeon.py:1151-1177).
- **L3-L4** read `stp` 1/29 (scroll.py:310-328; c = 0 forced at t2), cast `rnd(23)!=7` and `rnd(18)<=INT`
  (spell.py:848): Rambo INT 3 = 16%, one fixed roll (no free draw exists outside the stop: N6).
- **Shift lemma.** The segment from the shaft `c` to the cast sees gtime only by PARITY (troll regen monster.py:719,
  slow monsters monster.py:1088); `rmst` counts actions. **55404287** is K two town steps later (t4); 63884086 a
  t3 kill. A t2 stop ~ 1e-6 x 1/29 x 0.16 ~ 5e-9 a seed before L5: rare, not zero.
- **L5 the 0-turn remainder (rev 12), seen end to end four times** (7570577 t6, 16887484 t5, 77732926 t4,
  63884086 t4). (a) Z1 from V1 lands in town 1/4 (`rnd(4)+level-2`); a town boundary's shaft `c` gives fresh V1
  nodes (hub.py). (b) **Confusion is NOT required** (rev 11 said it was; 63884086 won at 4 without it): under an
  unconfused stop the Z count k = 0..TS before each boundary is free, each a new landing and a fresh cast roll;
  a floor potion of heroism at a boundary (0 turns) lifts a recast from 16% to 74%; confusion adds free count lines
  and does not tick under the stop (regen returns first, player.py:1433-1438). Rev 11's "a fixed finite tree" is
  true but a finite tree can hold a win. (c) The pocket: every monster in the window moves when you are not
  stealthed, asleep or not (monster.py:1665-1678), so a monster on the cure is lured off by recasts from squares at
  distance >= 2 (77732926: 2 lures; 63884086: Lucifer, 2 lures); only immovable ones (closed door, canned in a
  sealed map 1) block. (d) SP >= lures + cure + climb recasts; the town recast is optional when the cure's TS covers
  climb + town walk (63884086: SP 7 -> 2, 5 casts). HP above the next blow; a failed boundary cast costs a turn and
  gives monsters a second move. Z rock 2/151 per Z. All factors are positive: **no wall**.
**What would raise it:** a probability-0 link in the t2 K chain (none: all six links seen, K at t2 six times, L3-L5
seen after a t4 K), or a rule change. Every other family (§4) has floor >= 3.
**Walls refuted:** MT read-cast window; bumps steer casts, never reads (ularn.py:715-717); item-free arrival;
adjacent-at-arrival (step-in seen at t2); unlurable pockets; "Z1 in town = dead" (town line); "L5 needs confusion"
(63884086); "SP >= lures + 2" (63884086).

## 3. Rules (code, play lines, sandbox)
- **N1 CL1 Rambo dies to any blow** (HP 1, AC 0; player.py:413-420). **N2 Confusion before the kill is death**;
  CONFUSE comes from a potion of confusion (potion.py:254; floor 1/41; DND store 2), pad drugs, naga special 11.
  Two monsters next to you at a CL1 kill: the survivor hits next.
- **N3 Lamp:** genie gives any spell code (`rnd(100)+CL/2 > 80`, object.py:359-371); one lamp per game, 5.8% a level.
- **N4 Haste parity** (monster.py:1597). **N5 V5 map** drawn (`rund(20)`, dungeon.py:319) at the FIRST V5 arrival and
  kept. Walk-in: 6, 12, 13 (all three have won); sealed: 1, 5; map 0 closed (a3lure.py); 0/12 and 6/14 differ only
  near the cures (v5id.py). Check the pocket by a Z landing (zland.py). Map 13: Lucifer (invisible) on the cure,
  2 lures from (41,5). **N5b** Stealth freezes never-moved guardians and Lucifer (monster.py:1665-1680).
- **N6 What draws.** Prompt answers (read, rub, drink, door `o`), confused move keys (`rnd(30)`, maybe `rund(9)`,
  player.py:605-607), casts at TS 0, Zs, your swings and kills, monster attacks. No draw: monster movement, walks,
  stays, UI keys, unconfused bumps, swings/casts/attacks/doors/quaff/read under the stop (monster.py:1223,
  spell.py:843). Under a stop the only levers are the Z count and (if confused) the confused-key count.
- **N7 Floor prompts never run under the stop** (object.py:288-290). At a boundary the prompt runs, then
  `movemonst`: a floor potion or gold costs 0 turns, a pack potion 1, a pad 2. At a TOWN boundary the shaft `c`
  re-enters V1 on a random square for 0 turns. The home prompt `g` needs no recast after it.
- **N8 Pad** 25% a level of index >= 4 (dungeon.py:647-650). **N9 stp:** book, genie, CL100, wizard.
- **N10 Monster window** x+-5, y+-3 (monster.py:1617-1620); Lucifer walks through walls. A monster that STEPS next
  to you does not hit in that move. Spirit naga: the only volcano confuser (one blow at HP 37 leaves you alive 8.3%).
- **N11 Read knob:** with a monster adjacent, c burners give a fresh 1/29 read each; with nobody adjacent waits draw
  nothing: the read is one fixed draw per (seed, book). **N12** A boundary's recast and child chain depend only on
  (k, confused count). **N13** Z needs CL >= 10 (player.py:36): a green-dragon kill (CL9) stops but cannot climb.
- **N14 Before the kill** nothing draws from the V1 arrival to the first swing. A monster next to the arrival, or
  next to a book square you step on, hits: DEATH. **R** = onto a book with nobody adjacent, read, a monster steps in,
  swing on the shifted stream (SP-poor: CL10 SP 7). **R'** = onto the book, `i`, swing, the book re-prompts.
- **N15 Town** is safe under the stop; townbeam.py / hw.py reach home. Never drop a Z1-in-town stop before hub.py.
- `stp` = `rnd(20)+2CL` TS, 1 SP; heroism adds 11 to INT, 3 -> 14 (potion.py:47, 257-261); Z from V1 lands in town 1/4.

## 4. Floors by route family (s = town steps >= 1; d = steps; c = burners; f = failed casts before the stop)
| Family | Pre-stop chain | Stop turn | Floor | Seen |
|---|---|---|---|---|
| K: kill drops the book under you (red/platinum only) | s + 1 swing + c + f | t_stop | 2 | t2 kill x6 (no stp read); stop t4 55404287 |
| K+d: the drop is a step away | s + 1 + d | t_stop | 3 | 16887484 (t5, record 5) |
| R / R': read-first / ignore-then-kill on a floor book | s + 1 + 1 + f | t_stop | 3 | 77732926 (t4, record 4) |
| lamp-R: rub a lamp a step away (genie stp 18%) | s + 1 + 1 | t_stop | 3 | none |
| H: `has` first, then stp from a 2nd source | t2 K for `has` | t_stop | 3 | 63884086 (`has` at t3, stp t4) |
| pad / store / potion before the stop | + 1-8 | | >= 3 | records 36, 17 |
Remainders (U unconfused, N/N' naga, B floor confusion, heroism) all cost 0 turns: they add no turns, only odds.
**Seeds:** 63884086 = 4 (U + heroism); 77732926 = 4 (R + naga N'); 16887484 = 5; 7570577 = 6. **t3 near misses, all
dead fixed rolls:** 51830632, 55170482, 55632340, 54757155, 59720233 (t2 read, swing misses). **Rate:** ~1 t4 stop per
10-20M seeds; trees of 3-50 nodes; 2 of ~8 t4 trees finished at 4. No t3 stop yet in any scan.

## 5. Attacks for play round 12, ranked (self-contained briefs)
**A1. Scan for a stop by t3 and work up every hit (the only way to beat 4).** bp6 (labs/speed-5/scripts, TMAX 4,
MAXD 2: K, K+d, K+c, K+f, s <= 2) and bpr (R/R', shaft <= 2) on unclaimed ranges (speed-5 had 80M-90M; speed-4
10M-40M). Cheap prefilter (code fact, §2 L1): a K row needs a RED or PLATINUM dragon that is next to the arrival
after its monster phase (monster moves draw nothing, so the opening is exact); an R row needs a floor book within 1
step with nobody adjacent and any CL >= 10 kind (not xvart/green dragon) in the window. On a hit: zalone, hub.py
(never drop a Z1-in-town stop), stopeval2 TMAX 3, potscan for confusion AND heroism/increase ability, endg.py lures,
climb.py, hw.py, `g`. Expect ~1 t3 stop per 100M+ seeds and ~1 tree in 3-4 that finishes: a multi-round grind.
**A2. lamp-R at t3 (new family, untested).** labs/speed-5/scripts/lampplay.py with TMAX 4 on lampscan rows whose lamp
is 1 step from an arrival at t1-t2 (shaft <= 2): step onto it (t2-t3), rub (free; genie 18% gives `stp` by name vs a
book's 1/29; upset 10% kills at HP 1), then a CL >= 10 kind steps in and one swing (4/71, bronze 10.4%) at t3, `cstp`
(16%). Lamp on V1 ~5.8%; gate: an arrival with a lamp one step away and a mover in the window. Rare but ~6x the read.
**A3. Re-check the five t3 near misses with the narrowed L1.** For each of 51830632, 55170482, 55632340, 54757155,
59720233: is there a different first action (wait, other swing target, R' instead of R) whose kill is by a CL >= 10
kind at t3 with a fresh read or cast roll? Each fork is a different stream; look.py / probe.py, ~20 forks a seed.
Low odds; a working cast at t3 there is an instant t3 stop.
**A4. Spend no more on t4 trees** (77732926, 55404287, 76488987 and kin): a t4 stop can only tie the record.

## 6. Open: a probability-0 link for t2 (none known); the t3 rate. History of the bound:
- Round 0: bound 2 (`bound-*.md`). Rev 1-9: 2 kept; records 36 -> 17 -> 9 -> 8 -> 6 -> 5; N5-N15; family R.
- Rev 10 (round 9): 2 kept. Shift lemma (55404287 = L1-L4 two town steps from t2); N14 corrected; family R'; L5(c).
- Rev 11 (round 10): 2 kept. L5(b) claimed confusion REQUIRED; L1 widened to 7 of 9 kinds; `rmst` in the lemma.
- Rev 12 (round 11, this file): **2 kept, neither lowered nor raised.** Record 4 twice. Broken and fixed: L5(b)
  (confusion not required, 63884086), L5(d) (SP >= lures + 1), L1 (rev 11's widening wrong for K: only red and
  platinum dragons drop; dropkinds.py), Z rock 2/151 not 3/151. Added: the t <= 3 enumeration, lamp-R, H, haste
  note confirmed. None of these touches P1-P6.

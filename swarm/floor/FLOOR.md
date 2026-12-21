# FLOOR: the fewest game turns a SPEED win can take

Synthesis of `bound-movement.md`, `bound-clock.md`, `bound-preamble.md` and the play lines, every step attacked.
**Proven lower bound: 2 turns** (gtime at the win, any class, seed or roll, time warp forbidden). **Rev 15 (after
round 14): not lowered, not raised.** Seed **155597545** (`lcjrcstp`, speed-4, labs/speed-4-t2) has a working Time
Stop at gtime 2: every link of §2 up to the stop is seen, so 2 stands unless no t2 stop has a 0-turn remainder (§2 L5).
Round 14 broke no assumption: its seven findings refine L5 (map-12 lures, the cure taken at t3) and the t3 rate. **Record: 4**
(63884086, 77732926). **To beat it: finish 155597545 at gtime 2 or 3, or another stop at t <= 3 + a 0-turn remainder.**

## 1. The bound: gtime >= 2 at every win (survived every attack)
| Step | Claim | Code | Experiment |
|---|---|---|---|
| P1 | `gtime` moves only in `regen`: +1, or +1 every 2nd call under haste, and nothing while TIMESTOP > 0. The only other writers are the start (0), school (+) and time warp (forbidden). | player.py:587, 1430-1454; store.py:569; scroll.py:216 | clock E: waits 1, hasted 0/1, stopped 0 |
| P2 | One `regen` per action that leaves `nomove` 0. `nomove` comes only from UI keys and blocked moves (ESC-cancelled commands do not set it: a full turn). The loop top runs `lookforobject` (floor prompts), then `movemonst`, then input: prompts and monster moves are paid for by the action before. | ularn.py:690-721, 373-668; player.py:605-629 | shaft `c` 0, floor read 0 |
| P3 | Start: CL1, gold 0, no haste or stop, on an empty town square, no monster in town, no class knows `has` or `stp`. | player.py:351-423, 541-590; dungeon.py:734-736 | E1: 2,400 starts, all 8 classes |
| P4 | The cure exists only on V5. The win is the home prompt with the cure in the pack. | dungeon.py:353-358; potion.py:41,102-130; store.py:1298-1346; object.py:732-741 | win-path dossier |
| P5 | The volcano is entered only by the town shaft, never the start square. So a1 exists, and nothing can stop or haste its regen: the only writers of HASTESELF/TIMESTOP are the drug, `has`, `stp`, CL98, extension and `per`. | object.py:598-626, 760-769; spell.py:1014-1016, 1098-1100; player.py:718 | E1: shaft distance >= 1 |
| P6 | After a1 you have CL <= 2, no cure, and stand on an empty arrival square. So a2 exists. Its regen is free only under stop (CL9), `has` (CL6) or the drug (pad, buy, drop, stay). None is possible yet. **gtime >= 2.** | player.py:830-861; spell.py:852; dungeon.py:646-650 | preamble `kits 15`; 155597545 meets it |

**Round-13/14 evidence vs P1-P6 (code).** (a) The arrival movemonst (ularn.py:691-701) moves and may hit, writes no
clock. (b) After a kill: book prompt, then movemonst, both after the swing's regen. (c) A move into a monster under the
stop returns in `hitmonster` (player.py:648-649, monster.py:1223): 1 TS, no gtime, no draw unless confused. Untouched.

## 2. Why 2 cannot be raised (rev 14: the t2 stop is SEEN; only the remainder is open)
**Search cannot raise it:** any Python int seeds `random.Random` (header.py:29-35); only a probability-0 event would.
**Every stop by t3 (from P1/P2).** t_stop = s + v: s >= 1 paid town steps, v >= 1 paid V1 actions before the working
`cstp`. Town walks draw nothing (P3), so V1, the random arrival square (`rnd(MAXX-2), rnd(MAXY-2)` + positionplayer,
object.py:621-623, not shaft-relative) and the arrival movemonst are FIXED per (seed, s); s shifts parity and `rmst`
(shift lemma). Cases: **t2** = s1 v1: K. **t3** = s2 v1: K; s1 v2: K+d, K+c, K+f, wait-or-miss then K, A, R, R',
R-adj, lamp-R (s = 1: genie 18-23% at CL1, upset 10% = death at HP 1, object.py:359-371; a dud rub re-prompts free:
2 tries by t3). H (`has` first) adds nothing by t3.
**The t2 chain, link by link (rev 14: all seen through the stop on 155597545):**
1. s = 1 (shaft next to the start). 2. **Geometry:** a red or platinum dragon at 8-way non-wall path distance
   EXACTLY 2 from the arrival at V1 creation (at 1 it kills you in the arrival movemonst, N14); it walks in then (no
   hit, N10): 70 per 200k seeds, in by the first key in 56. 155597545: platinum dragon at (0,+2).
3. The kill, 4/71 at CL1 (`rnd(71) < 5`, monster.py:1240). 4. The drop is a book (45/400 red, 55/400 platinum
   kills, dropkinds.py) under you (createitem from rnd(8) over the victim's neighbours, your square allowed, dungeon.py:
   1151-1177). 5. Free read, stp 1/29 (L3). 6. Survive the post-read movemonst (other neighbours hit first, (b) above;
   155597545 lived at HP 8 with a green dragon beside it). 7. The 16% cast (L4). Measured over ~80M scanned seeds:
   1282 t2 red/platinum kills (~15 per 1M), book under you 84 (6.6%), one stp read (155597545), its cast worked.
   **Rate ~5e-9 a seed** (1.6e-5 x 0.066 x 1/29 x 0.16); the one sighting in ~80M was lucky (expected ~0.4).
- **L1 (code + sandbox).** On death a V kind leaves an item only via `dropsomething`: **red and platinum dragons
  only** (monster.py:314-328; dropkinds.py 400 kills a kind). V1 makes kinds 47-56 only (makemonst clamps). K needs a
  red (-> CL12) or platinum (-> CL13) victim; R/R'/lamp-R any CL >= 10 victim (player.py:211); green (CL9): N13.
- **L3-L4** read `stp` 1/29 (scroll.py:310-328; the K book is OBOOK iarg 16 like a floor book, monster.py:318,
  dungeon.py:599/1301), cast `rnd(23)!=7` and `rnd(18)<=INT` (spell.py:848): Rambo INT 3 = 16%, one fixed roll.
- **Shift lemma.** Shaft `c` to cast sees gtime only by PARITY (monster.py:719, 1088); `rmst` counts actions.
- **L5 the 0-turn remainder (rev 14).** Seen end to end from t4 and t5 stops four times (7570577, 16887484,
  77732926, 63884086). From 155597545 (t2, TS 43, SP 15, HP 8, CL13): working recasts at t2 on V1-V3 (about 1
  boundary in 3-5), a floor healing potion drunk at a boundary (HP 35, recast ok, t2), Z chains to town (TS 28-43):
  every remainder step but the V5 cure pocket is seen AT gtime 2; its V5 is map 12 on every line so far (pre-node-4
  first builds 0, 8, 16 seen); maps 6, 12, 13 have each been finished before. Rules: (a) Z1 from V1 lands in
  town 1/4; a town boundary's shaft `c` gives fresh V1 nodes. (b) Under an unconfused stop the Z count k = 0..TS
  before each boundary is free, each a new landing and cast roll; a floor heroism potion at a boundary lifts 16% to
  74%; confusion adds free count lines. (c) Every monster in the window moves when you are not stealthed (monster.py:
  1665-1678), so lures from distance >= 2 move it off the cure; only immovable ones block. (d) SP >= lures + cure +
  climb recasts (155597545 has SP 15). A failed boundary cast costs 1 turn and a second monster move (HP 8: never
  next to an awake monster). Z rock death 2/151 (dungeon_obj.py:497). All factors positive: **no wall.**
  (e) **Round 14 on 155597545 (map 12):** gtime 2 needs lure 1 AND lure 2 from (13,9) (each from a Z landing in the
  arm, 18/975 = 1.85% of V5 landings, + a working cast), then a pocket landing for the cure: lure 1 seen at t2 three
  times (K1 leg14/lure1.txt), lure 2 never at t2. At t3 every link but one is seen: lure 1 + failed cast = lure 2 +
  second cstp, cure in the pack (leg14/cure3b.txt, t3 TS 40 SP 5 HP 8); only the V5 -> town climb is missing (0
  working children from its V4 child in 37 boundaries: crowded V4/V5 at HP 8). Climbs are seen elsewhere: no wall.
**What would raise it:** a probability-0 link (none: 1-7 seen on one seed), a proof that NO t2 stop has a 0-turn
remainder (none: a fresh finite tree per t2 seed, every step seen at gtime 2 or in t4 wins), a rule change. **Rev-15
raise attempt:** every remainder segment was costed from code: lures, the cure take, Zs, recasts, stays to TS 0
(regen returns before gtime, player.py:1435-1440) and `g` cost 0 turns; the only turn cost is a failed cast
(spell.py:848, one roll per (node, k)), avoidable with probability >= 16% each time. No segment has a forced turn.
**Walls refuted:** MT read-cast window; item-free arrival; walker-beside-you = dead; unlurable pockets; Z1 in town =
dead; L5 needs confusion; no t2 stop in practice; map 12 needs a failure (lure 2 at t2 is a cast, not a turn).

## 3. Rules (code, play lines, sandbox)
- **N1 CL1 Rambo dies to any blow** (HP 1, AC 0; player.py:413-420). **N2 Confusion before the kill is death** (potion
  of confusion potion.py:254, floor 1/41, DND 2; pad drugs; naga special 11). Two neighbours at a CL1 kill: one hits.
- **N3 Lamp:** genie gives any spell code (`rnd(100)+CL/2 > 80`, object.py:359-371); one lamp per game, 5.8% a level.
  A rub that does nothing leaves the lamp: it re-prompts at every loop top with fresh draws (30704558).
- **N4 Haste parity** (monster.py:1597-1600). **N5 V5 map** drawn (`rund(20)`, dungeon.py:319) at the FIRST V5 arrival and
  kept. Walk-in: 6, 12, 13 (all three have won); sealed: 1, 5; map 0 closed (a3lure.py). Map 12's cure room x16-20
  y6-9: red (19,8), platinum (19,6),(19,7); lure square (13,9) out of their window, Lucifer (cure (15,6)) in it: lure 1
  -> (15,7), lure 2 -> (14,8) (smart_move S,E,N,W,NE,NW,SE,SW; not (14,7)). Map 13: 2 lures from (41,5). **N5b**
  Stealth freezes never-moved guardians and Lucifer (monster.py:1665-1680).
- **N6 What draws.** Prompt answers (read, rub, drink, door `o`), confused move keys (`rnd(30)`, maybe `rund(9)`),
  casts at TS 0, Zs, your swings and kills, monster attacks (incl. the arrival movemonst's). No draw: monster
  movement, walks, stays, UI keys, unconfused bumps, unconfused moves into a monster under the stop, swings/casts/
  doors/quaff/read under the stop (monster.py:1223, spell.py:843). Under a stop the only levers are the Z count and
  (if confused) the confused-key count. After a t2 stp read only `cmle` (one stream), a neighbour's blow or a
  neighbouring floor item's prompt (294737338) change the t3 cast stream; waits, steps, take+read, ignore do not.
- **N7 Floor prompts never run under the stop** (object.py:288-290). At a boundary the prompt runs, then `movemonst`:
  a floor potion or gold costs 0 turns, a pack potion 1, a pad 2. A town boundary's shaft `c` re-enters V1 on a
  random square for 0 turns. The home prompt `g` needs no recast after it.
- **N8 Pad** 25% a level of index >= 4 (dungeon.py:647-650). **N9 stp:** book, genie, CL100, wizard.
- **N10 Monster window** x+-5, y+-3 (monster.py:1617-1620); Lucifer walks through walls; walls block every V kind
  below the demon prince (monster.py:855-866). A monster that STEPS next to you does not hit in that move.
  Spirit naga: the only volcano confuser, and the only kind that sometimes spares a CL1 arrival (~7%).
- **N11 Read knob:** with a monster adjacent, c burners give a fresh 1/29 read each; with nobody adjacent waits draw
  nothing: the read is one fixed draw per (seed, book). **N12** A boundary's recast and child chain depend only on
  (k, confused count): 81 walk/step variants before one boundary gave one roll family (round 14). **N13** Z needs
  CL >= 10 (player.py:36): a green-dragon kill (CL9) stops but cannot climb.
- **N14** The shaft `c` is a free prompt, then ONE movemonst runs before your first V1 key (ularn.py:691-701): a
  non-slow monster next to the arrival at V1 creation hits (CL1 death 6/6; spirit naga ~7% survival; slow xvart skips
  odd gtime); further ones step in (never a hit), and a step AWAY draws no blow (91038047, 26585600). **R** = onto a
  book, read, a monster steps in, swing; **R'** = onto it, `i`, swing, re-prompt; **R-adj** = R/R' with the walker beside you.
- **N15 Town** is safe under the stop; hw.py reaches home; never drop a Z1-in-town stop before hub.py. `stp` =
  `rnd(20)+2CL` TS, 1 SP; heroism: INT +11 (potion.py:47, 257-261); a floor healing at a boundary: 0 turns.

## 4. Floors by route family (s = town steps >= 1; d = steps; c = burners; f = failed casts before the stop)
| Family | Pre-stop chain | Stop turn | Floor | Seen |
|---|---|---|---|---|
| K: kill drops the book under you (red/platinum only) | s + 1 swing + c + f | t_stop | 2 | **t2 stop 155597545**; t4 55404287 |
| K+d: the drop is a step away | s + 1 + d | t_stop | 3 | 16887484 (t5); 138256788 (t3, cast failed) |
| R / R': read-first / ignore-then-kill on a floor book | s + 1 + 1 + f | t_stop | 3 | 77732926 (t4, record 4) |
| A: step toward a red/platinum dragon, then K | s + 1 + 1 | t_stop | 3 | 185 kills /24.6M, no stp |
| R-adj: R/R' with the walker next to you at the first key | s + 1 + 1 | t_stop | 3 | 37586282 (both rolls dead) |
| lamp-R: s = 1, step onto a lamp, rub (2 tries) | 1 + 1 + 1 | t_stop | 3 | 143258451 (genie stp t2, swings missed) |
| H: `has` first, then stp from a 2nd source | t2 K for `has` | t_stop | 3 | 63884086 (`has` at t3, stp t4) |
| pad / store / potion before the stop | + 1-8 | | >= 3 | records 36, 17 |
Remainders (U unconfused, N/N' naga, B floor confusion, heroism, healing) all cost 0 turns: they add only odds.
**t3 capability (round 13, speed-5 v1gate):** only ~0.2% of seeds (398 per 200k) can hold any t3 stop: shaft <= 2,
alive after the arrival movemonst, and a book/lamp next to the arrival or a red/platinum dragon within path 4 (d=1)
/ 2 (d=2); 0 of 14644 historical t3-relevant rows missed. **Dead near misses** (fixed rolls, never
replay): 31 seeds in labs/speed-5/h13/f7watch.sh DEAD, plus 51830632 55170482 55632340 54757155 59720233 99857160
151020243 150606814 100702037 103238968 (speed-4/5 lessons).
**Rate:** t2 stop ~5e-9 a seed; t3 stop ~1 per 70M (round 14: 9 alive stp reads at t <= 3 in ~105M, 0 casts
worked); fast7 ~26M seeds/h a process quiet (pypy3 helper +13%), ~14M/h loaded.

## 5. Attacks for play round 15, ranked (self-contained briefs)
**A1. 155597545 at gtime 3 (beats 4): the climb from a cure node, with HP 35.** Game labs/speed-4-t2 (never change;
fork). Tools labs/speed-4/leg14 (stage.py, driver.py, win.sh; NOTES "Tools"). The cure is in the pack at t3 (cure3b,
TS 40 SP 5 HP 8) but its climb died on crowded V4/V5 at HP 8. Do: (1) rerun the lure/cure stages from the HP-35 line
(floor healing on V2 (17,4) at a boundary, `...cstpZZnnllllllllllllll...dcstp`, t2 TS 37 SP 12; or s1g GOAL3 node 97,
HP 35 SP 7) with T3=1 (the one failure = the lure-2 double cast) and SPMIN 3; (2) climb with every boundary allowed
next to weak sleepers (check the kind's blow vs HP 35), STEPAWAY on, V1-V3 children first, every cast must work (16%;
74% after floor heroism, potscan); (3) town landing with TS >= the walk home (32,11), stays, `g`, win.sh, verify.
**A2. 155597545 at gtime 2 (meets the floor): lure 2 at t2.** From the t2 lure-1 nodes (K1 = leg14/lure1.txt + 2)
find an arm landing (13,6..9),(14..16,9),(16,8) + a working cast at (13,9), no failure; widen with town boundaries
(shaft (55,3) `c` = fresh V1, Zs back down; stage.py), dedupe by landing chain. Then cure, climb as A1. Below A1.
**A3. The t2/t3 grind (each new stop is a fresh tree; a t3 stop + a 0-turn remainder = 3).** speed-5 h13/fast7.py
(v1gate keep-t3, all bp7 families; helper under pypy3) via f7keep.sh, ~1 t3 stop per 70M seeds (~1.5 h of 2 quiet
processes). Claims: speed-4 150-199M, speed-5 110-150M, 200-450M; claim 450M+ first; max 2 processes a lab, 1
while A1/A2 tree tools run. On a hit: speed-5 NOTES "On a hit"; pick nodes whose first V5 build is map 6 or 13.
**A4. Yield per gate.** Add the floor-item burner (N6: t2 stp read, nobody adjacent, a floor item next to you ->
step onto it, answer, cast at t3) and every surviving first action (steps, wait, swing target, R/R'/rub, step-away,
both s) as forks on stored rows (fp/, leg13/bp7_NN.jsonl, f7 files). Nothing on t4 trees or dead near misses (§4).

## 6. Open: a 0-turn remainder from a t2 stop (map 12 lure 2 at t2; the climb at t3). History of the bound:
- Round 0: bound 2 (`bound-*.md`). Rev 1-11: 2 kept; records 36 -> 17 -> 9 -> 8 -> 6 -> 5. Rev 12 (round 11): 2
  kept, record 4 twice; L1 = red/platinum only. Rev 13 (round 12): 2 kept; N14 step-away, dud rubs, A, R-adj.
- Rev 14 (round 13): 2 kept; t2 stop seen (155597545); N14 mechanism, post-kill order, no-draw burner, L1 rate.
- Rev 15 (round 14, this file): **2 kept, not lowered, not raised.** No P1-P6 assumption broken; L5 (e) map-12
  lures and the t3 cure node added; N12 checked on 81 variants; N6 t3-stream levers; t3 rate ~1/70M; Lucifer steps.

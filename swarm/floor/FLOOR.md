# FLOOR: the fewest game turns a SPEED win can take

**FLOOR REACHED (round 16): won at gtime 2 twice on Rambo 155597545 (`records/speed-4.json`, `records/speed-5.json`), both
verified by the coordinator in a fresh lab. The record equals the proven bound, so the minimum is exactly 2.** The rest of
this file is rev 16 as written after round 15.

(Synthesis of `bound-*.md` and the play lines, every step attacked.) **Proven lower bound: 2 turns** (gtime at the win, any class, seed or roll, time warp forbidden). **Rev 16 (after
round 15): not lowered, not raised.** **Record: 3** (155597545, speed-4.json: t2 stop, one failed lure cast t2->t3,
then a 0-turn remainder to the win). Round 15 broke no P1-P6 assumption (checked below); its nine findings refine L5
and add N16 (effects never decay in a 0-turn remainder). **The only improvement left is a win at gtime 2 = the floor:
finish 155597545 with lure 2 by a working cast at t2, or find another t2 stop (§2 chain) + a 0-turn remainder.**

## 1. The bound: gtime >= 2 at every win (survived every attack)
| Step | Claim | Code | Experiment |
|---|---|---|---|
| P1 | `gtime` moves only in `regen`: +1, or +1 every 2nd call under haste, and nothing while TIMESTOP > 0. The only other writers are the start (0), school (+) and time warp (forbidden). | player.py:587, 1430-1454; store.py:569; scroll.py:216 | clock E: waits 1, hasted 0/1, stopped 0 |
| P2 | One `regen` per action that leaves `nomove` 0. `nomove` comes only from UI keys and blocked moves (ESC-cancelled commands do not set it: a full turn). The loop top runs `lookforobject` (floor prompts), then `movemonst`, then input: prompts and monster moves are paid for by the action before. | ularn.py:690-721, 373-668; player.py:605-629 | shaft `c` 0, floor read 0 |
| P3 | Start: CL1, gold 0, no haste or stop, on an empty town square, no monster in town, no class knows `has` or `stp`. | player.py:351-423, 541-590; dungeon.py:734-736 | E1: 2,400 starts, all 8 classes |
| P4 | The cure exists only on V5. The win is the home prompt with the cure in the pack. | dungeon.py:353-358; potion.py:41,102-130; store.py:1298-1346; object.py:732-741 | win-path dossier |
| P5 | The volcano is entered only by the town shaft, never the start square. So a1 exists, and nothing can stop or haste its regen: the only writers of HASTESELF/TIMESTOP are the drug, `has`, `stp`, CL98, extension and `per`. | object.py:598-626, 760-769; spell.py:1014-1016, 1098-1100; player.py:718 | E1: shaft distance >= 1 |
| P6 | After a1 you have CL <= 2, no cure, and stand on an empty arrival square. So a2 exists. Its regen is free only under stop (CL9), `has` (CL6) or the drug (pad, buy, drop, stay). None is possible yet. **gtime >= 2.** | player.py:830-861; spell.py:852; dungeon.py:646-650 | preamble `kits 15`; 155597545 meets it |

**Rounds 13-15 vs P1-P6 (code).** The arrival movemonst (ularn.py:691-701) and the post-kill book prompt + movemonst
write no clock; a move into a monster under the stop returns in `hitmonster` (player.py:648-649, monster.py:1223);
HASTEMONST's second movemonst (ularn.py:698-701) moves monsters only. No regen, no gtime: P1-P6 untouched.
Remainders (unconfused, naga, floor confusion, heroism, healing, haste) cost 0 turns: they change only odds.

## 2. Why 2 cannot be raised (rev 16: the t2 stop is SEEN, the t3 remainder WON; one link of t2 is open)
**Search cannot raise it:** any Python int seeds `random.Random` (header.py:29-35); only a probability-0 event would.
**Every stop by t3 (P1/P2).** t_stop = s + v: s >= 1 paid town steps, v >= 1 paid V1 actions before the working
`cstp`; V1, the arrival square (object.py:621-623) and the arrival movemonst are FIXED per (seed, s). **t2** = s1 v1:
K only. t3 (now only a tie): s2 v1 K; s1 v2 K+d, K+c, K+f, A, R, R', R-adj, lamp-R (§4). H adds nothing by t3.
**The t2 chain, link by link (all seen through the stop on 155597545):**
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
- **L5 the 0-turn remainder.** Seen end to end from t4/t5 stops four times and from the t3 stop of the record. From
  155597545's t2 stop: recasts at t2 on V1-V3 (~1 boundary in 3-5), floor healing at a boundary (HP 35, t2), Z
  chains to town (TS 28-43) are all seen AT gtime 2. Rules: (a) Z1 from V1 lands in town 1/4; a town boundary's
  shaft `c` gives fresh V1 nodes. (b) The Z count k = 0..TS before a boundary is free, each a new landing and cast
  roll; floor heroism lifts 16% to 74%; confusion adds free count lines. (c) Unstealthed, every monster in the
  window moves (monster.py:1665-1678): lures from distance >= 2 move it off the cure. (d) SP >= lures + cure + climb
  recasts. A failed cast costs 1 turn and a second monster move. Z rock death 2/151 (dungeon_obj.py:497). **No wall.**
  (e) **Map 12 on 155597545 (rounds 14-15).** Cure (15,6) under Lucifer; arm (13,6..9),(14..16,9),(16,8) reached
  only by Z landings (18/975; (16,9) took 0 of ~3400 steered Zs); lure-2 squares (14..16,9),(13,9),(19,10) (the
  last only while the green dragon holds (16,7)) all leave Lucifer 2 from the cure; (13,9) is the only one out of the
  east-room dragons' window. **Round 15: the t3 remainder is seen end to end and verified (record 3):** after the
  t3 double lure (failed cast = Lucifer's 2nd step), cure, climb V5->V3->V3->V2, Z to town, walk, stays, `g`: every
  segment 0 turns. So **gtime 2 on this seed = one link: lure 2 by a working cast at t2.** Its unconfused tree is
  near exhausted at the SP budget (lure-2 trees from all 6 lure-1 nodes died at ~14 nodes; 4 arm landings + 6 k=0
  rolls failed), but confusion (naga boundary, seen at t2: Confused 12, TS 42, SP 7; burns steered a landing and a
  working lure-1 cast) and heroism open new free rolls: a fact about one tree, not a wall in the bound. Strong
  wakers (purple worm, xvarts dam 14) beside every arm square after lure 1 on some lines: per line, not forced (K1
  stays clean). **HASTEMONST does not save a cast here** (N16): it persists to the win, a hasted lure leaves Lucifer
  <= 2 from (15,6), and a hasted cure boundary then gives him step + blow, so a second lure (to >= 3, starting >= 3
  from that lure square) is still needed: same 3 casts (lure, lure, cure), other lure squares. Untested.
**What would raise it:** a probability-0 link (none: 1-7 seen on one seed), a proof that NO t2 stop has a 0-turn
remainder (none: a fresh finite tree per t2 seed; every remainder segment seen at 0 turns, the whole t3 one in the
record), a rule change. **Rev-16 raise attempt (code):** every remainder segment costs 0 turns: lures, the cure
take (boundary prompt, object.py:287), Zs, recasts (regen under TS returns before gtime, player.py:1435-1440; sandbox:
3 regens at TS 3 -> TS 0, gtime +0), stays, `g`. The only turn is a failed cast (spell.py:848, one roll per (node, k,
confused count)), avoidable with probability >= 16% each time; SP caps the boundaries (15 on 155597545), never at 0.
Map 12 wants 2 lures (after 1 Lucifer stands by the cure and swings at its boundary): casts, not turns. No forced turn.
**Walls refuted:** MT read-cast window; item-free arrival; walker-beside-you; unlurable pockets; Z1 in town; L5 needs
confusion; no t2 stop in practice; map 12 needs a failure; mid-stop item takes (none: each take is a boundary).

## 3. Rules (code, play lines, sandbox)
- **N1 CL1 Rambo dies to any blow** (HP 1, AC 0; player.py:413-420). **N2 Confusion before the kill is death** (potion
  of confusion potion.py:254, floor 1/41, DND 2; pad drugs; naga special 11). Two neighbours at a CL1 kill: one hits.
- **N3 Lamp:** genie gives any spell code (`rnd(100)+CL/2 > 80`, object.py:359-371); one lamp per game, 5.8% a level.
  A rub that does nothing leaves the lamp: it re-prompts at every loop top with fresh draws (30704558).
- **N4 Haste parity** (monster.py:1597-1600). **N5 V5 map** drawn (`rund(20)`, dungeon.py:319) at the FIRST V5 arrival and
  kept. Walk-in: 6, 12, 13 (all three have won); sealed: 1, 5; map 0 closed (a3lure.py). Map 12: L5 (e). Map 13:
  2 lures from (41,5). **Map 6: Lucifer (34,5) is out of the cure's window: 0 Lucifer lures** (a random monster may
  sit on the cure (24,7): lure it from (22,10)). Lucifer smart_move order S,E,N,W,NE,NW,SE,SW. **N5b**
  Stealth freezes never-moved guardians and Lucifer (monster.py:1665-1680).
- **N6 What draws.** Prompt answers, confused move keys, casts at TS 0, Zs, swings, kills, monster attacks. No
  draw: monster movement, walks, stays, UI keys, unconfused bumps or moves into a monster under the stop, actions
  under the stop (monster.py:1223, spell.py:843). Under a stop the only levers are the Z count and (confused) the
  burn count. After a t2 stp read only `cmle`, a neighbour's blow or a neighbouring floor item's prompt move the stream.
- **N7 Floor prompts never run under the stop** (object.py:288-290). At a boundary the prompt runs, then `movemonst`:
  a floor potion or gold costs 0 turns, a pack potion 1, a pad 2. A town boundary's shaft `c` re-enters V1 on a
  random square for 0 turns. The home prompt `g` needs no recast after it.
- **N8 Pad** 25% a level of index >= 4 (dungeon.py:647-650). **N9 stp:** book, genie, CL100, wizard. **N10 Monster window** x+-5, y+-3 (monster.py:1617-1620); Lucifer walks through walls; walls block every V kind
  below the demon prince (monster.py:855-866). A monster that STEPS next to you does not hit in that move.
  Spirit naga: the only volcano confuser, and the only kind that sometimes spares a CL1 arrival (~7%).
- **N11 Read knob:** with a monster adjacent, c burners give a fresh 1/29 read each; with nobody adjacent waits draw
  nothing: the read is one fixed draw per (seed, book). **N12** A boundary's recast and child chain depend only on
  (k, confused count): 81 walk/step variants gave one roll family; stand squares flip none (bcmp.py, round 15).
  **N13** Z needs CL >= 10 (player.py:36): a green-dragon kill (CL9) stops but cannot climb.
- **N14** After the shaft `c`, ONE movemonst runs before your first V1 key (ularn.py:691-701): a non-slow monster
  next to the arrival hits (CL1 death; naga ~7% survival); further ones step in (no hit). **R** = onto a book, read,
  swing at the walker; **R'** = `i` first, swing, re-prompt; **R-adj** = R/R' with the walker beside you.
- **N15 Town** is safe under the stop; hw.py reaches home; never drop a Z1-in-town stop before hub.py. `stp` =
  `rnd(20)+2CL` TS, 1 SP; heroism: INT +11 (potion.py:47, 257-261); a floor healing at a boundary: 0 turns.
- **N16 Nothing decays in a 0-turn remainder** (round 15, code + sandbox). The countdowns (HASTEMONST, CONFUSE,
  STEALTH, HERO, ...) tick only after regen's TIMESTOP branch (player.py:1434-1440), and a 0-turn remainder has no
  unstopped regen: sandbox 3 regens at TS 3, HASTEMONST 40 and CONFUSE 12 unchanged, gtime +0. So a haste-monster
  scroll/mushroom/pad drug (scroll.py:235, object.py:794/844) doubles EVERY later boundary's movemonst to the win
  (ularn.py:698-701: two moves, the 2nd a blow if the 1st stepped in); "a haste that ends first" cannot exist.

## 4. Floors by route family (s = town steps >= 1; d = steps; c = burners; f = failed casts before the stop)
| Family | Pre-stop chain | Stop turn | Floor | Seen |
|---|---|---|---|---|
| K: kill drops the book under you (red/platinum only) | s + 1 swing + c + f | t_stop | 2 | **t2 stop 155597545 (won at t3, record)**; t4 55404287 |
| K+d: the drop is a step away | s + 1 + d | t_stop | 3 | 16887484 (t5); 138256788 (t3, cast failed) |
| R / R': read-first / ignore-then-kill on a floor book | s + 1 + 1 + f | t_stop | 3 | 77732926 (t4) |
| A: step toward a red/platinum dragon, then K | s + 1 + 1 | t_stop | 3 | 185 kills /24.6M, no stp |
| R-adj: R/R' with the walker next to you at the first key | s + 1 + 1 | t_stop | 3 | 37586282 (both rolls dead) |
| lamp-R: s = 1, step onto a lamp, rub (2 tries) | 1 + 1 + 1 | t_stop | 3 | 143258451 (genie stp t2, swings missed) |
| H: `has` first, then stp from a 2nd source | t2 K for `has` | t_stop | 3 | 63884086 (`has` at t3, stp t4) |
| pad / store / potion before the stop | + 1-8 | | >= 3 | records 36, 17 |
**t3 stops now only tie the record (3).** v1gate keeps ~0.2% of seeds for t3; the t2 subset (s = 1, a red/platinum
dragon at path exactly 2, §2 link 2) is 70 per 200k. Dead near misses (never replay): labs/speed-5/h13/f7watch.sh
DEAD plus the speed-4/5 lessons lists.
**Rate:** t2 stop ~5e-9 a seed; t3 ~1 per 70M; fast7 ~26M seeds/h a process quiet, ~14M/h loaded.

## 5. Attacks for play round 16, ranked (only gtime 2 beats 3; all fork labs/speed-4-t2, never change it)
**A1. 155597545: steer the FIRST V5 build to map 6 (no Lucifer lure) or 13.** The map is drawn at the first V5
arrival (N5) and every line so far went through node 4 (`lcjrcstpZZlllllllllllllukkkkkulllllllllln..........ocstp`),
whose Z1 builds map 12. Roots: t2 nodes whose keys reach no V5 yet (pre-node-4 builds 0, 8, 16 seen; ~1/10 a fresh
stream is 6 or 13), widened by town boundaries (shaft (55,3) `c` = fresh V1, stage.py s1g) and k. Identify the map
from the seen layout (v5id). Map 6: cure (24,7), check for a monster on it (lure from (22,10)), cure boundary, climb
(leg15 stage.py climb settings: NEARHP, STEPAWAY, upper levels first), walk home, `g`. ~4 working casts, HP 8 ok.
**A2. 155597545 map 12, lure 2 at t2 by confusion** (speed-5 h15/cs.py): HP 35 first (V2 (17,4) healing at a
boundary), then a spirit-naga boundary OUTSIDE the cure-room window (x9-22, y2-11), SP >= 6 (lure 2 + cure + 2-3
climb casts). Then burns steer an arm landing and the (13,9) cast (`look` every boundary: worm/xvart beside the arm
= dead line), cure from a pocket landing, climb as the record (homeC). Confusion persists to the win (N16): fine.
**A3. 155597545 map 12, unconfused widening.** leg15 driver/lureD (running at round end) with dedupe on (landings,
HP bucket), POT for floor heroism (74% casts), and unknown floor scrolls read at boundaries (reject time-warp lines).
A haste-monster scroll lasts to the win (N16): a hasted (13,9) lure leaves Lucifer 2 from the cure, so plan a 2nd
lure to >= 3 (start >= 3 from that square; e.g. SW toward the row-10/11 corridor) before a hasted cure boundary.
**A4. A fresh t2 stop (each is a new tree).** Gate fast7/v1gate to the t2 subset only (s = 1, red/platinum at
path 2, book under you) ~1 stop per 200M seeds (~4 h of 2 quiet processes); claims speed-5 now 336M+, speed-4
150-199M. Drop t3 rows (they only tie). On a hit: settle the tree (stopeval2) and prefer a first V5 build of 6 or 13.

## 6. Open: a 0-turn remainder from a t2 stop. History of the bound:
- Round 0: bound 2 (`bound-*.md`). Rev 1-11: 2 kept; records 36 -> 17 -> 9 -> 8 -> 6 -> 5. Rev 12-13: 2 kept,
  record 4; L1, N14. Rev 14: 2 kept; t2 stop seen (155597545). Rev 15: 2 kept; map-12 lures, t3 cure node.
- Rev 16 (round 15, this file): **2 kept, not lowered, not raised.** Record 3 (155597545). No P1-P6 assumption
  broken (HASTEMONST moves monsters only); N16 added (effects persist through a 0-turn remainder; sandbox); map 6
  needs no Lucifer lure; the t2 question on 155597545 is one link (lure 2 by a working cast at t2) or a new V5 map.

# FLOOR: the fewest game turns a SPEED win can take

Synthesis of `bound-movement.md`, `bound-clock.md`, `bound-preamble.md` and the play lines, every step attacked.
**Proven lower bound: 2 turns** (gtime at the win, any class, seed or roll, time warp forbidden). **Unchanged in
round 4.** The round-3 play evidence (the DND store as a confusion source, family S, family N, the stp-source
list) breaks no step of P1-P6 or the t2 chain: it all acts after the first stop or on route families. Nothing
lowers it; nothing raises it (§2). **Record: 9** (speed-4 leg 3, Rambo seed 1040499, family S: stop t8 + quaff).
Shown in play: **the win turn is the turn of the first `stp` cast that works, plus 1 if the confusion comes from
the pack** (§4). Experiments play keys in scratch dirs or edit state in a separate sandbox process
(`swarm/floor/experiments/`, never a labs/ game).

## 1. The bound: gtime >= 2 at every win (survived every attack)

| Step | Claim | Code | Experiment |
|---|---|---|---|
| P1 | `gtime` moves only in `regen`: +1, or +1 every 2nd call under haste, and nothing while TIMESTOP > 0. The only other writers are the start (0), school (+) and time warp (forbidden). | player.py:587, 1430-1454; store.py:569; scroll.py:216 | clock E: waits 1, hasted 0/1, stopped 0 |
| P2 | One `regen` per action that leaves `nomove` 0. `nomove` comes only from UI keys and blocked moves. Floor prompts run at the loop top, so they are paid for by the action before. | ularn.py:692-721, 373-668; player.py:605-629 | shaft `c` 0, floor read 0 |
| P3 | Start: CL1, gold 0, no haste or stop, on an empty town square, no monster in town, no class knows `has` or `stp`. | player.py:351-423, 541-590; dungeon.py:734-736 | E1: 2,400 starts, all 8 classes |
| P4 | The cure exists only on V5. The win is the home prompt with the cure in the pack. | dungeon.py:353-358; potion.py:41,102-130; store.py:1298-1346; object.py:732-741 | win-path dossier |
| P5 | The volcano is entered only by the town shaft, which is never the start square. So a1 exists, and nothing can stop or haste its regen: the only writers of HASTESELF/TIMESTOP are the drug, `has`, `stp`, CL98, extension and `per`. | object.py:598-626, 760-769; spell.py:1014-1016, 1098-1100; player.py:718 | E1: shaft distance >= 1 |
| P6 | After a1 you have CL <= 2, no cure, and stand on an empty arrival square. So a2 exists. Its regen is free only under stop (CL9), `has` (CL6) or the drug (pad, buy, drop, stay). None is possible yet. **gtime >= 2.** | player.py:830-861; spell.py:852; dungeon.py:646-650 | preamble `kits 15` |

Rounds 1-3 attacks (see history) did not break it. **Round 4 evidence vs P1-P6:** store confusion (a town trip
needs the stop), quaff/drop refused under the stop, lures and failed casts costing SP, the stp sources (all need
CL9, so after a2), the naga blow, the V-level monster cap: none touches a1 or a2. **The bound stays 2.**

## 2. Why 2 cannot be raised (round 4: rechecked, with the drop measured)

**Search cannot raise it.** `header.set_seed` passes any Python int to `random.Random.seed` (header.py:29-35).
The seed space is unbounded, so no scan can prove that no seed gives t2; only an event of probability exactly 0
would. The t2 chain, link by link:
- **L1 shaft next to the start:** exists (E1: seeds 75, 280).
- **L2 a red or platinum dragon next to you at a2** (stepped in during a1's loop-top `movemonst`, or already there
  and missed you). Dragons are not FL_SLOW (monster.py:225-228, 1086-1089), so they move at odd gtime too. Only
  these two drop an item on a V-level (monster.py:314-318). **Round 4, exp. `round4/dropkill.py`** (CL1 Rambo,
  dragon 1 east, 3,000 streams each): the lance swing kills 169/3000 = 4/71 (it is your hit roll, N1); the
  item lands on your square 23/169 (platinum) and 22/169 (red), a book 5/169 and 0/169 (book = 4/37 of
  `newobject` on V-levels, dungeon.py:1293, 1257-1267). `something()` places around the DRAGON and may pick
  your square; `dropgold` places around YOU, on the 8 neighbours only (dungeon.py:903-908, 1163-1172): the
  dragon's own gold is never under you (0/106 kills with the item drop disabled). No zero found.
- **L3 the read at the prompt** after a2 (free; 1/29 for `stp`, scroll.py:313-322). **L4 the cast at a3**
  (`rnd(23)!=7`, `rnd(18)<=INT`, then `3CL+2 >= 29`, spell.py:846-852). Red CL12, platinum CL13; innate Z at
  CL10; SP `rund(3)` per level (player.py:699): 0-22. Needed SP: the first stop, >= 1 lure boundary (Lucifer
  sits on the cure, dungeon.py:353-358, and moves only at boundaries; 2 lures in play on map 12), the cure
  recast: >= 3 (4 in play). Satisfiable.
- **L5 the 0-turn remainder.** Unconfused it is one fixed stream per seed (N6): the only knob is how many Zs you
  make (walks draw nothing). Fixed outcomes cost probability, not turns. Rough odds of the opening alone per
  dragon contact: 4/71 x 0.13 x 4/37 x 1/29 x 0.159 = 4e-6; the remainder is far rarer, but not 0.
**The bound stays 2.** What would raise it: a code fact that makes L2-L5 jointly impossible (none found), or a rule
change. Families P and S cannot reach 2 (§4), but U, B and N can, so they do not raise the global bound.

## 3. Rules (rounds 1-4: code, play lines, sandbox)

- **N1 CL1 Rambo dies to any blow** (HP 1, AC 0; player.py:413-420, monster.py:1461,1481; exp. `landing`).
  Before the kill no monster but an xvart may be next to you at a loop top. Your swing hits a red or platinum
  dragon 4/71 (`rnd(71)<5`, monster.py:1236-1239; round 4 measured 169/3000); a miss is death.
- **N2 Every confusion before the kill is a death** (naga special, then the blow). After the kill the writers of
  CONFUSE are: potion of confusion (potion.py:254), pad LSD/shrooms (object.py:795,816), naga/umber hulk special
  11 (monster.py:586); store.py:584 only shortens it. **Sources of the potion:** floor (1/41 of potions), and
  **the DND store, 2 for sale** (store.py:156, shown at 350; bought for 0 turns at a boundary; speed-4 leg 3).
  The round-3 claim "no store sells a confusion potion" (speed-5 lessons) is **wrong**: the record used it.
- **N3 Lamp:** the first unique item, on a new level with `rnd(120) < 8` (dungeon.py:516-534, 669-688): 7/120
  that V1 has one. A free rub at its prompt; genie when `rnd(100)+CL/2 > 80`, then you name the spell
  (object.py:360-404). Shown in play: 1010589 named `stp`, stop at t9.
- **N4 Haste parity:** monsters move only when HASTESELF is 0 or odd (monster.py:1597-1600); HASTESELF is frozen
  in a stop chain, so an even value freezes every boundary (no lure; a flip costs an unstopped action).
- **N5 The V5 map is a choice** of the steered descent (`rund(20)` at the first arrival, dungeon.py:319).
  Maps 6, 12, 13 are good, 4 is a trap.
- **N6 What draws for free.** Prompt answers at a loop top (read, rub, drink) and *confused* blocked moves
  (`rnd(30)`, player.py:605-607). Nothing else free draws: UI keys, unconfused bumps, swings and casts under the
  stop (monster.py:1223, spell.py:843), walks and stays. Zs draw but move you (rock death 2/151). Unconfused with
  no monster moving nothing draws (307174 reads `vpr` in 11 sequences): **the read and every pre-stop cast are
  fixed per seed, and so is the whole unconfused stop chain up to the Z count.**
- **N7 Floor prompts never run under the stop** (object.py:288-290) and drop/quaff/read are refused there
  (ularn.py:392-438). A boundary (TS hits 0 on the last tick, paid by no turn) runs the prompt, then movemonst.
  So a **floor potion** can be drunk at a boundary for 0 turns, and **gold is picked up there** for 0 turns
  (`ogold`, no question, object.py:299). A **pack potion** costs 1 turn (quaff at TS 0). A **pad** at a boundary
  costs 2 (drop and a stay that eats are real actions, ularn.py:711-714).
- **N8 The pad** rolls 25% on every new level of index >= 4 until placed (dungeon.py:647-650). **Potions:**
  `rnd(4)+3` per new level (dungeon.py:633), ~13% that a level holds a confusion potion. Levels V2-V5 are made at
  first arrival, so their contents change with the draw count before (a knob for B); V1's are fixed at a1.
- **N9 Spell sources** are exactly a book read, the lamp genie, CL100, wizard mode (player.py:487,729;
  scroll.py:310-328; object.py:381; ularn.py:573). V-level books teach `rnd(29)+9` (stp 1/29); the DND store's
  book has arg 2 (store.py:133): spells 0-7 only, never `stp` or `has`.
- **N10 Monster window and lures:** monsters move only inside x+-5, y+-3 (monster.py:1617-1620); Lucifer walks
  through walls, so a lure costs boundaries (SP), not turns. V-levels make monsters with makemonst(12), ids 47-56
  (monster.py:1502-1514): the spirit naga (spsel index 7, 1 in 10) is the only volcano confusion monster; at HP 37 one
  attack confuses you and you live 8.3% (speed-5 sandbox `naga_blow.py`).
- Kept: confusion does not wear off under the stop (player.py:1435-1440); `stp` lasts `rnd(20)+2CL`, 1 SP; a
  cast attempt under the stop is refused but costs the SP; a recast works only at TS 0; failed casts at TS 0 cost
  SP and a turn; bump chains coalesce.

## 4. Floors by route family (t_kill >= 2; d = paid steps; f = failed casts before the stop, fixed per seed)

| Family | Confusion from | Win turn | Floor |
|---|---|---|---|
| U: unconfused, fixed chain | none | t_stop = t_kill + d(book) + f | 2 (the bound; a lottery) |
| N: naga blow after the read | blow, 0 turns | t_stop | 2 (= U; ~1/400 a seed, N10) |
| B: unconfused stop, then a floor confusion potion at a boundary | potion, 0 turns (N7) | t_stop | 2 |
| P: floor confusion potion before the stop | potion at its prompt | t_kill + d(potion) + d(book) | 3 (only one item fits under you) |
| S: store potion bought at a boundary (record 9) | pack potion, 1 turn | t_stop + 1 | 3 (book drop under you, gold at a boundary) |
| B': pad at a boundary | LSD, drop + stay | t_stop + 2 | 4 |
| D: the pad recipe (records 17, 36) | LSD | t_kill + gold + pad + off + drop + stay + book | 8 |

S is the only family with a shown record. Its gold costs 0 turns when it is on the way to the book (1040499) or
picked up at a boundary (N7); red/platinum gold (800-2000) always lands next to you (§2 L2). 1040499 is fixed at
t_stop = 3 + 3 + 2 = 8 (N6), so **S below 9 needs another seed with t_kill + d(book) + f <= 7**. B saves the
quaff but needs a floor confusion potion within reach at boundary 1 or 2 (SP: 5 after 1040499's stop; lure 2 +
cure 1 + the drink recast leave room for one extra boundary). On 1040499 the B tree (`labs/speed-4/scripts/
ztree.py`, ztree1.jsonl) drank heroism (V1), instant healing (V2), increase ability, healing, charisma, wisdom
(V4): no confusion; V1's reachable potions are exhausted.

## 5. Attacks for round 5, ranked (self-contained briefs)

**A1. S/B seed scan for t_stop <= 7 (target 7-8; expected 8).** Pool: `labs/speed-5/near-bg3.jsonl` (nearpipe,
running, seed = 41000 + `#done N`), `near-bg.jsonl`, `labs/speed-4/out/scan4.jsonl`, kills.json. Take every
CL >= 9 kill with a book or lamp in `probe.found` (or `probe.under`) at step s with t_kill + s <= 6, write
`{seed: [keys, t_kill, "book", X, Y, CL]}` and run `labs/speed-4/scripts/bookscan.py CANDS.json 1`: the read and
the casts to the first stop are fixed per seed (N6), so one fork answers it. Round 4 checked the 5 new ones in
near-bg3 (73920 drl, 49917 sph, 43943 mle, 48627 and 78532 no stp): dead. Rate: 6 book kills per 116 CL9 kills
(42k seeds), stp 1/29, f <= 1 for 29%: one candidate per ~700k seeds, so add the read to nearpipe itself (read
every reached book in a fork, rub every lamp; log `stp`) and give it the 4th core. A floor heroism potion in
reach before the first cast makes it 74% (INT 14): count it in f. Gate met: play S (speed-4 leg 3: storen.py,
descent.py, bnd3.py, curepipe.py, drive.py climb) and first try B (ztree.py) on the same stop.

**A2. Lamp seeds (target 6-8; expected 8).** A lamp near an early kill skips the 1/29 (genie ~25% at CL12, name
`stp`); nearpipe rubs every reached lamp (`grep genie`). Gate: genie at t_kill + s <= 6 (1010589: S = 10, no).

**A3. Family N on early naga kills (target 4-7; expected none).** A spirit naga next to you right after the read
of an stp book: confused for 0 turns, then the cast is bump-steered (no fixed f!), so win = t_kill + d(book).
Run `labs/speed-5/scripts/nagaconf.py SEED KEYS 4` on any A1 candidate whose read gives stp and has a naga within
2. Odds ~8% per naga attack you survive; offsets coalesce (171043), so it is a by-catch of A1.

**A4. Background lottery for U/B (t2-t6).** Shaft <= 1 away, a red or platinum dragon next to you after the
descent, the swing hits (4/71), a book lands under you (~1.5%), read, cast. ~4e-6 per dragon contact: spare cores
only, and only after A1 has its core.

## 6. Open questions
- How far does a first stop reach (walks plus the fixed Zs, 21-46 ticks)? Is there a pre-stop knob (a monster
  that moves and draws without hitting)? Either decides how often B beats S on a new seed.

## History of bound changes
- Round 0 (`bound-*.md`): bound 2, proven three ways (clock, movement, preamble). Ideal 2 as a lottery.
- Round 1: 2 kept. Refuted read-steering by waits, Zs at stop 0 as burners, "no gold/pad". Record 36 -> 17.
- Round 2: 2 kept. Unbounded seed space (header.py:35): search cannot raise it. Closed landing confusion (N1, N2).
- Round 3: 2 kept. Swings inert under the stop (N6); pad on V2-V5 (N8). Added family floors (§4) and family B.
- Round 4 (this file): bound 2 kept, neither lowered nor raised. Record 9 (family S, the store's confusion
  potion, missing from round 3's N2). Measured the t2 drop (exp. `round4/dropkill.py`: hit 4/71, item under you
  ~13%, book ~1.5%, dragon gold never under you). Added families S and N with floors 3 and 2, P's floor 3,
  the stp-source list (N9) and the lure window (N10). Corrected: the DND store does sell confusion.

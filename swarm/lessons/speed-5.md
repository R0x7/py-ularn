# speed-5 lessons

## Leg 1
- WON at t17 on 21053 (record speed-5.json): book first, buy SPEED + ACID, snort, eat LSD on a cmle stay,
  read stp from the pack at t16 (hasted), Time Stop at t16. V5 by steered Zs, cure, climb, home under chained stops.
- HASTE PARITY GATES MONSTERS: movemonst skips every action with HASTESELF even (monster.py:1598). HASTESELF does not
  change inside a stop chain, so with an even value every boundary is frozen: no monster moves or hits. Good for
  safety, but Lucifer never leaves the cure. Flip it with one unstopped action (monsters move once: a 1-step lure
  is enough), flip back with a second (the cure boundary is then frozen too). Under haste the pair costs 1 turn.
- No 2-boundary lure is needed with the parity trick: Lucifer may stand next to the cure when you take it.
- Read spells depend only on the RNG offset; bump chains coalesce, so equal-cost knobs repeat the same spells.
  New spells come only from actions that draw numbers (cmle, snort, eat). Search with the prefix, not the bumps.
- V5 map follows the Z route (maps 12, 1, 3/4/5, 15 seen from one stop). Map 12's cure pocket is door-sealed:
  reach it by Z under the stop (hhZ jjjjZ landed at (20,6)). Lure square (15,9), 3 S of the cure, has 5 walls.
- Under the stop a moving bump costs a tick only; plan ticks, not turns. The climb V5->town took 5 Zs, 8 ticks.
- Town has no walls: confused walking there is a random walk (13 ticks for 5 squares); land closer by Z instead.

## Leg 2
- No new record (17 stands). Angle R2 (brass lamp instead of the book): the gate is not met on 21053. Every square
  within 2 steps of the pad route is known (corridor x30-31, y8-15, and y8 east). No lamp. The only unknown
  squares near are behind closed doors.
- The lamp shows as '.' on the screen, like floor. The state's object list names it "a brass lamp" once its square
  is seen (sandbox), so a scan can find lamps with the object list.
- Near-scan (1- and 2-step forks after the kill) of the 33 known kill seeds at t<=10: no lamp within Chebyshev 3,
  and a pad within 3 only on 21053. A depth-7 BFS found no pad near 117445/121125/307174, and 99094/208718 die on
  every walk. Background scan labs/speed-5/near-bg.jsonl (nearpipe.py, restart line in NOTES) keeps looking.
- DROP, quaff, read and eat are refused under the time stop (ularn.py:392-438), and floor prompts are suppressed
  (object.py:289). So off and drop of the pad's LSD can never go under the first stop. Only the eat can move to
  the first boundary, and only if the first stp read and cast work unconfused.
- Unconfused reads coalesce hard. From kill8, 1,700 sequences (0-2 extra stays or cmle, rb anywhere, off/drop
  variants) read only sph, gen and dry. Hasted n=2 (eat at the boundary, HASTESELF odd) read mkw and cld. So
  before confusion the read is a fixed lottery per turn count, not something you can steer.
- Opening a door draws rnd(11) and costs a turn, but it sets dropflag, which suppresses the next floor prompt.
  So it cannot double as the stay that eats.
- A book prompt right after the kill is free to answer, but monsters next to you hit in the same loop top
  (90274: kill t2, dead on r, t and i). A floor potion near a book-kill (307174) was heroism: all stats 14, which
  makes the cast 75%. A confusion potion (1/41) at a free prompt would replace gold+pad+off+drop+eat.

## Leg 3
- No new record (17 stands). Angle: family P (a confusion potion before the stop). Gate NOT met.
- drinkbfs.py (fork BFS around the kill, then drink every reached potion at its prompt, rub every lamp) over
  216 kills with CL >= 9 (depth 6) and the 11 best early book/lamp kills (depth 12): 25 potions drunk, 0
  confusion. Heroism twice (1040499 at 6 steps from a t3 kill, 307174 at 3 steps from a t5 kill).
- Rates from 241 probed kills: a book or lamp reachable 35, a potion reachable 26, both 5 (2%). With confusion
  1/41 per potion, a P candidate needs about 2,000 kills, about 700k seeds, about 27 h of nearpipe (425
  seeds/min). P is a background lottery, not a play angle. nearpipe.py now probes every CL >= 9 kill.
- BFS reach in the volcano is small: 6-46 squares within 12 steps (dark mazes, monsters that kill on a step).
- New family N: the spirit naga is the only monster that can confuse you in the volcano (V-levels use
  makemonst(12): ids 47-56, so no umber hulk). Sandbox (labs/speed-5/sandbox/naga_blow.py, 400 RNG streams, CL13,
  HP 37, AC 0): one naga attack confuses you and you live 8.3%, confuses and kills 1.5%, other blow-only
  outcomes kill 50%. Only special 8 (no gold: the naga vanishes) and 14 (non-empty pack: it steals and
  teleports away) skip the blow: 6.8% with an empty pack, 16.5% with something in it.
- In play the naga's choice does not vary: on 171043 (book 1 step from a t5 kill, naga adjacent) 11,110
  sequences of up to 4 actions gave special 14 at every live attack. Offsets coalesce.
- Unconfused, with no monster moving, nothing draws at all: on 307174 the book reads `vpr` whether it is read
  at the kill prompt, after 1-4 walks or waits, or after drinking the potion. The read is fixed for the seed.
- stp sources (code): the book (V-level 1/29), the lamp genie (7/120 that V1 has a lamp), CL100, wizard mode.
  The DND store's book has arg 2: spells 0-7 only, never stp or has. No store sells a confusion potion.

## Leg 4

No new record (line 17; swarm 8 by speed-4).  Angle A2 (lamp seeds), played as LAMP FIRST: rub a lamp next to the
V1 arrival at CL1 before the kill, so the stop could come at t_kill + f.  Gate not met.
- lampscan.py (shaft <= 5, lamp seen from the arrival or a 1-step fork): 20 lamps in ~391k seeds (1 per 20k).
  lampplay.py fork BFS (moves, swings, waits, r/i, genie -> `stp`, casts) to t7: 5 genies at CL1 by t6-t7
  (3238753, 3353144, 3390348 at t6), 0 kills, 0 stops.  Output labs/speed-5/lamp4.jsonl, lampplay4.jsonl.
- Sandbox (lamprate.py, engine state, seeds never played): V1 lamp 6.8% of arrivals; within Chebyshev 2 of the
  arrival 0.45%, within 5 1.35%.
- CL1 rub: angry genie (rnd(100) > 90) kills at HP 1; genie 18% a rub; after 'nothing happened' 15% the lamp
  is gone.  A wait on the lamp re-prompts for 1 turn.  With no fight the rub results are one fixed list per seed
  (3031929: rubs 1-4 nothing, 5 genie; `i` draws nothing).
- Lamp-first dies to the kill: 15 of 20 lamps had no monster in reach; the other 5 killed you at CL1 (missed
  fixed swing; a dragon reaching you in the same loop top as the genie, since the floor prompt runs before
  movemonst; green dragon breath from 3 squares, HP -145).  Joint odds about 1e-7 a seed: not a route.
- Kill-first lamps (A2 proper) are covered by the speed-4 line's bookpipe; nearpipe is stopped (next 92501); lampscan stopped at #done 393000 (next 3393001).

## Leg 5

No new record (line 17; swarm 8 by speed-4).  Angle A2 (faster scan): **gate met, ~11x**.  labs/speed-5/scripts/
fastpipe.py runs the speed-4 leg-4 bookpipe.work unchanged behind two cheap filters in a forked child per seed.
- Where bookpipe's 0.24 s went: every seed paid a full Local start = module reloads (engine.reset, ~15 ms),
  21 level allocations (init_cells: 25k struct_mitem objects, ~40 ms), the welcome help page (~100 ms of
  Printc/wrefresh), state() (~16 ms: skills goes through importlib on every attribute), log/home/scoreboard
  files; the 12% with a close shaft paid a second start in scan.one.
- faststart.town (19-22 ms): the MCP start (ms.SESSION.start + the intro keys of tool_new_game) with the game's
  own `-n` flag (no welcome page), one home, and in a fork of a parent that imported every module (mcp_server,
  skills and scan too: importing them in each child cost ~13 ms) and allocated the levels once but never played,
  so the child skips reset and init_cells.  Start square = the cursor, shaft = the 'V' on the screen.
- faststart.opening: scan.one's own opening (walk, `c`, <= 7 waits, one swing) on that same cheap game, read
  from what the screen shows (visible monsters, level name, HP, XL).  Only 1-2% of seeds (a swing that levels
  you, or >= 2 adjacent: kept) reach bookpipe.work.  Checks: town vs Local 0 diffs / 600 seeds; opening vs
  scan.one 0 missed kills / 388 close shafts (4000 seeds, 8 kills); whole output identical to bookpipe.py on
  7000001-7001000; `fastpipe.py test` -> stop t8 on 1040499.
- Rates: bookpipe 3.9 seeds/s a process; fastpipe v3 44.6 seeds/s a process over 30 min (80,200 and 80,600 seeds,
  4 busy cores).  1000-seed bench: 216 s -> 33 s.  What is left: the game start (thread, ULarnSetup, makeplayer's
  screen draws) ~19 ms, bookpipe.work on the 1-2%.
- This is the compliant way per the README ruling ("choosing a seed by playing its opening is fine", not by
  reading level contents from the engine): every filter plays keys on a real start and reads the screen.  The
  speed-4 leg-5 fasttown (makeplayer + newcavelevel called directly, 0.7 ms; its v1() reads V1 monsters) rebuilds
  the town outside the game; the coordinator may want to rule on it.  faststart.opening would give their
  bookpipe2 the same cut (scan.one on 1-2% of seeds instead of 12%).
- FP_N11=1 adds N11 lines (c = 1..7-t `cmlehi` burners before the read) and a one-turn-token cast tree after
  any stp read (tree(): 1040499 limit 8 -> t8, limit 7 -> none, as FLOOR).  5058123: c=1 stp t6, no stop by 7.
- Background (fp/fpA.jsonl, fpB.jsonl, seeds 7.0M-9.0M): ~180k seeds by 09:47, 8 kills with a book read by t7,
  0 stp, 0 stops.  Book read by t7 ~1 per 22k seeds; with N11 and 1/29 stp, t_stop <= 7 stays ~1 per 1-2M seeds.
- **FLOOR open question 2 answered: burner KINDS matter.**  On 5058123 (green dragon kill t5, book under you,
  burnkinds.py): at c=1 cmle -> stp, stay -> drl (no draw), a step onto gold with the dragon's attacks -> none;
  at c=2 the reads are pha (cmle+cmle), stp (cmle+stay, stay+cmle), hld (cmle+swing l), alt (stay+swing l), drl
  (stay+stay): 5 streams where cmle counts give 3.  Monster attacks and swings draw differently from a cast, so
  with a monster next to you each extra turn buys several reads (each costs HP: the dragon hit for 22-35).
  Over the 15 read rows of this leg (n11kinds.jsonl) c=1 gives 2-3 distinct reads and c=2 3-5.  fastpipe's n11
  now tries every combination of KINDS (cmleh, stay, 8 moves/swings) for c <= 2.  No stp at t <= 7 among them
  except 5058123 (stp at t7 by cmle+stay: the t7 cast fails, HP 2).
- End of leg 5 (10:30): ~413k seeds scanned (7.0M-7.21M, 8.0M-8.21M), 761 CL>=9 kills by t7, 21 book reads by t7,
  0 stp, 0 stops.  The two fastpipe scans keep running (restart: labs/speed-5/scripts/fprestart.sh).

## Leg 6

Result: verified win in **6 turns** (swarm record was 8), Rambo seed 7570577, 0 rewinds, 14 actions, 366 keys,
score 65173, game labs/speed-5-m12, swarm/records/speed-5.json (+ speed-5.log.jsonl).  Found by the fastpipe
scan (A2 + N11 burner kinds); the whole chain was played the same day with fork searches.
- **N11 paid off**: the c=0 read was `tel`; one `cmleh` burner turn made it `stp` at t6, and the first cast worked.
  Kill at t5 (shaft 4), so the seed floor is 6 and the win meets it.
- **Family N' before V5 (FLOOR N5/N12) exists in play**: the fixed chain first enters V5 at Z9; a spirit naga on V4
  at Z8 confused you at the boundary (HP 35 -> 9), so V5 was still a choice.  ztreen (2 7 12 60) found it in ~10 min.
- **The boundary RNG depends only on the COUNT of confused move keys** (each draws rnd(30), maybe rund(9), whatever
  the direction).  At TS 0 the free-bump chain is short where floor is near (a corridor gave 1 free bump); instead
  press j extra keys under the stop before the stays (offs.py): every j is a new recast draw, keep those that leave
  you on the boundary square.  Every recast in the win (6 of them) was found this way in 1-40 keys.
- **Identify V5 by probing**: a 5-wall fit confused map 0 with map 12 (identical around the cure room's top).  Union
  the walls seen by a dozen probe Zs from each arrival (v5id.py): unique fits, ~15 map-12 arrivals out of ~300.
- **Clear the cure's neighbours**: a red dragon next to the cure kills at the cure boundary.  One extra lure boundary
  from (16,9) moved it one step out of the cure's 8 neighbours (1 SP).  SP used after the first stop: 5 of 11.
- The climb to town and the walk home are routine (climb.py beam: 13 keys; home in 21 keys + 18 stays).

## Leg 7

No new record (line and swarm stay at 6).  Angle A2 (zero-turn knobs before the read): **gate not met; closed.**
- a2walk.py (labs/speed-5/scripts): all 79 logged rows with a CL>=10 kill and a book readable by t5 (fpA, fpB,
  speed-4's bp2a/b/c, bp8, bp8b, bp1).  Every walk of one-turn tokens (8 moves, '.', cmleh) that can still reach
  a book by t5; at every floor prompt on the way, ignore and every other answer; every read logged; stp reads ->
  fastpipe.tree().  2 s for all rows (labs/speed-5/a2walk2.jsonl).
- Only 4 of 79 rows have any prompt object on a usable walk (3 potions, 1 scroll, all ON the kill square or one
  step off it); no door, altar, fountain, throne or chest anywhere on those walks.  None of the 4 uses drew
  (treasure finding; an unnamed potion; a scroll; one row dies to the read anyway): reads with and without the
  use are identical.  Code: ~15/41 potion kinds and ~half the scroll kinds draw, so items add <= 2% more streams.
- Walk paths add nothing over fastpipe's N11 burner kinds (identical distinct reads on every fp row).
- stp by t5 among the 79: the known 8254860, 8351989, 10512399, 11136982 (c=0, fixed), 10672764, 11385279;
  every t5 cast fails.  No new stop.
- Side test (walkkill.py): CL1 Rambo has 0 SP and dies to any blow, so nothing draws between the V1 arrival and
  the swing: the swing's rolls are a fixed sequence per seed, and only the KIND of monster swung at changes the
  outcome (to-hit uses the monster's AC, the kill its HP).  A walk BFS before the swing on 397 close-shaft seeds
  (7000001-7006000): 6 kills by t5 by waiting (scan.one), 7 with walks (7005407: bronze dragon t4 via `ll`).
  ~+15% kills at ~7x the per-seed cost: not worth it in the scan.
- Replay rows only inside fastpipe.run (fresh PYULARN_HOME): a plain Local start with the default home replayed
  8084915 to a different V1 (a silver dragon at (25,7), not the row's red dragon at (35,11)).
- Scans: A (7.0M-8.0M) finished, B ends at 8999999 (~1.6M seeds since leg 5 between them), C 20M-21M started,
  D 21M-22M starts when B ends (scripts/startD.sh).  fastpipe.n11 now tries every burner kind to c=3 on t2 reads.
  Throughput (24 ms a seed) is the only lever left: faststart.town is ~22 ms, ~40% of it screen drawing.
- Throughput ~1.4x (FP_LAZY=1, faststart.lazy_town): defer ularn_win.wrefresh during the start, flush each window
  once (last-refresh order) before every screen read, and do ClearText's 1,920 mvwaddch calls as direct cell
  writes (the last cell through mvwaddch for the cursor).  Start 21-23 -> 14-15 ms; whole fastpipe 43.5 -> 29.6 s
  per 1000 seeds; rows identical to bookpipe's on 7000001-7001000; `fastpipe.py same` 0 bad on 800 seeds.  Still
  plays keys and reads the screen (only the drawing is batched).

## Leg 8 (angle: restart the scans; record went 6 -> 5 by speed-4 during the leg)
- fastpipe C (20M-21M) and D (21M-22M) finished: no stop by t5.  speed-4's own scans were left alone (its files,
  and it was playing A1 live); speed-5 scanned its 22M-30M and the unclaimed 40M-60M instead.
- **bp5.py (labs/speed-5/scripts) = speed-4's bp4 rows ~2x faster (3.5x at MAXD 3).**  Profile of bp4 per 10k
  seeds: town prefilter 3 s, cheap opening of ~700 close seeds 19 s, bookpipe2.work 22 s on ~35 seeds, ~26 of them
  wasted: the opening ends with SEVERAL monsters adjacent and every scan.one swing dies or kills a CL<10 kind.
  bp5 plays each adjacent swing on the cheap opening (one fork each, ~20 ms) and calls work only if one leaves
  you alive at CL >= 10 by TMAX-1.  The gate child also skips dungeon.savelevel (copy + checksum, no draws) and
  caches the skills.E module lookups.  Same rows as bp4 (`bp5.py same`, 28 = 28 on 30k seeds).
- When the record became 5 the scan moved to MAXD 3 TMAX 5 (a kill by t4 needs the shaft <= 3 steps): ~50k seeds
  a minute a process.  Kills at TMAX-1 can still read a book lying under the kill square ('r' reads at t5 exist
  in 35 logged rows), so the probe on them is not wasted.
- **A t4 stop whose fixed Z1 lands in town is (nearly) dead: 42411260** (red dragon at t2 on a book, n11 c=2
  `ijicmlehr` reads stp at t4, cstp works: TS 35, SP 16).  From V1 a Z is rnd(4)+level-2, and below V1 is town,
  where Z only teleports inside town.  Every V1 boundary end failed (stopeval TMAX 4).  In town under the stop only
  Z draws (no items, monsters or gold), so all town nodes lie on ONE draw line (k Zs + recasts = units; nodes
  reached by different k merge), ~16 units before a Z kills in rock.  At a town boundary on the shaft the prompt
  `c` re-enters V1 at a random square for 0 turns (new fact: the shaft is a free level change at a boundary), but
  each arrival there either died to dragons or lived with a failing recast.  Scripts labs/speed-5/h4/hub2.py.
- Near misses: stp reads at t3 that fail every cast by t4 (24718720, 25296963); a t5 stop 23665472 (useless at 5).
  Rambo starts with the lance only and knows mle, so fastpipe.X1 already holds every distinct 1-turn draw stream.
- A3 (sandbox, labs/speed-5/scripts/a3lure.py) on 16780459's map 0: the cure's neighbours are a green urchin, a
  spirit naga, a silver dragon AND a demon prince (65,9) (not in the canned map; it walks through walls like
  Lucifer).  No lure sequence (depth <= 3, no monster next to you) moves Lucifer off the cure while all four stay
  unmoved and asleep; the one square that keeps them asleep, (64,7), is next to the urchin and the naga.
- More near misses at MAXD 3 TMAX 5: 46584508 (stp at t3, casts fail by t4), 51066113 (a brass lamp at t4: the
  genie names stp, cast fails).  Scanned in leg 8: 22M-30M and 40M-52.9M (~19M seeds incl. ~2M at TMAX 6): one t4
  stop (42411260, dead), no other stop by t4.  Yield now ~1 t4 stop per ~20M seeds, and that one was dead.

## Leg 9 (angle A2: read-first, family R, in the scanner)
- **Loop order kills the sandbox's R condition.** ularn.py:690-701 runs lookforobject (the floor prompt), THEN
  movemonst, then your key.  Step onto a book: the read runs, then every monster next to you hits (CL1 Rambo, 1 HP:
  death).  So "a dragon is the only monster next to the book square" (FLOOR N14, bookfirst2.py) is a DEATH, seen in
  play 13 times (e.g. 56078910: platinum dragon at (12,4) next to the book (13,5), dead after the read).  The live R
  case is a dragon 2 squares off that steps next to you in the movemonst after the read (or while you wait on the
  book).  Same for K: a monster next to the arrival after positionplayer hits at the arrival's movemonst.
- **Waits with nobody next to you draw nothing**, so a book's read is one fixed draw per (seed, book) whatever path
  or wait count reaches it (60007576 bal at w=0,1,2; 60109198 stp from 4 paths).
- **New family R' (kill ON the book):** step onto the book, ignore it ('i', again at each re-prompt), swing with the
  plain stream; the dragon's drop cannot land on the book square (createitem wants a square with no item), so the
  book is still under you and re-prompts at the next loop top: 'r' and cstp are both free, t_stop = t_kill.  This is
  K with a certain book under you (K: drop is a book under you ~1.35%).  Seen: 56023465 `kih` CL12 t4, 56028324
  `lik` CL13 t4, 56048246 `kiy` CL10 t4 (reads lit/cld/cre, no stop).  R and R' are independent tries per book.
- **Forks of forks do not work** with the lab session: the game runs on a thread and os.fork copies only the caller,
  and the child's engine is already played.  Every branch must fork from the never-played parent and replay its
  path (bpr.at).  My first bpr version branched inside children: its swing results were silently empty.
- Scripts (labs/speed-5/scripts): bpr.py (R + R' alone), bp6.py (bp5 rows + R rows; `bp6.py same` = bp5 rows on
  53.00M-53.02M), rhits.py (summary), rrestart.sh/rkeep.sh (bpr rescan of 22M-56M at MAXD 2), bp4restart.sh now
  1 bp6 (55.6M on, then 56-59, 70-79: claimed 70M-80M).  bp6 costs ~+15% user time over bp5.
- Rates (~0.5M seeds): ~150 book reads, 17 R swings (2 kills, CL < 10), 12 R' swings (3 kills on 56.0-56.08M),
  13 deaths on the read, 3 stp reads at t3 with no monster by t4 (55170482, 55632340: dead, the cast needs CL >= 9).
  R + R' look like +20-40% on K's t4-stop yield (~1/20M seeds): not a game changer.  No record this leg.
- R' is correlated with K, not independent: nothing draws between the V1 arrival and the first swing, so the R'
  swing hits iff a K swing at the same monster kind would.  R' turns some K kills into kills with a certain book
  under you (+1 step); R's swing (after the read's draws) is the only fresh roll.  Later data (r_55, ~0.4M seeds):
  R 17 swings / 5 kills (CL < 10), R' 17 swings / 0 kills.
- The bp5 scan (speed-5's range 55M) found **55404287, a t4 stop** (`nulcb`, red dragon at t4, drop = book under
  you, c=0 read stp, cstp TS 41; Z1 V1, Z2 town).  speed-4 took it over at once; speed-5 did not duplicate it.

## Leg 10 (angle A2: keep the t_stop <= 4 scans running, act on hits)
No new record (5 stands).  bp6 scanned 59.2M-77.0M, the bpr rescan 51M-28M.
- **New t4 stop 76488987 (bp6, speed-5's 76M range), near dead.**  `ykch`: a PURPLE WORM dies on V1 at t3 (15000
  exp: CL12, but HP 5), its drop is a book one step away, `l` + c=0 read = stp at t4, cstp: TS 36, SP 12.  stopeval2
  closed the tree at 14 nodes (no FOUND, nothing queued); first-V5 builds 3, 1, 10/18, 11/19, 17; no town landing.
  potscan + drink over 72 node landings: one potion of CONFUSION (V5 (55,13)), but only inside a map-1 build.
- **Map 1 is dead even with confusion**: the cure (57,7) has one open neighbour, (57,8), which holds an item; the
  square after it, (57,9), holds a canned monster.  A Z landing needs a square with no item and no monster, so you
  never land inside, and under the stop you cannot pass the monster.  Check the pocket's squares, not only the walls.
- **The kill need not be a dragon**: purple worm (15000), green urchin (5000), gnome king (3000), bronze dragon (4000)
  all give CL >= 10 from CL1.  Green dragon (2500) gives CL9: stp casts (needs CL*3+2 >= 29) but Z needs CL 10.
- **Two adjacent monsters at a CL1 kill are death**: the survivor hits at the next monster phase (70258233: two
  xvarts, kill one -> CL8, the other hits 25 > HP 24; 51830632: a 2nd green urchin steps in during the read's
  monster phase and kills you after the failed cast).
- **INT 3 is the hidden tax**: Rambo's stp cast works 22/23 x 3/18 = 16%; an R' kill at t3 with an stp read
  (51830632) still died on the cast.  A CL1 stp reader has no burner (0 SP: cast() returns before any draw; the
  door 'o' command is NULL without the enhanced interface), so an R swing is one fixed roll.
- Ops: the leg-9 watcher matched R rows by the R' "ignore" kills (false hits); fixed.  The 2-process limit means
  pausing the bpr rescan while stopeval2 runs and pausing bp6 for potscan/drink.  The whole hit workup took ~1.5 h:
  zalone (1 min), stopeval2 (~45 min, 14 nodes), potscan (~10 min), drink (~10 min a potion).
- **Second t4 stop 77937153 (bp6, 77M), dead.**  `bhhch`: a red dragon dies at t4 on a book (K with the book under
  you), c=0 read stp, cstp TS 25 (short), SP 12, HP 35.  Z2 builds V5 = map 11/19; stopeval2 closes the tree at 3
  nodes (builds 11/19, 14), no potion at any landing.  Two t4 stops in ~19M bp6 seeds (76M, 77M), both dead in
  ~1 h each: the yield matches ~1 stop per 10-20M, and small trees (3-14 nodes) are the common case, unlike
  55404287's rich one.  A stop's tree size is the second filter after zalone; most die there.
- **FIRST FAMILY-R STOP: 77732926 (t4).**  `hh` + shaft + `l` onto a book at t3, read at CL1 = stp, a monster steps
  next to you in the read's monster phase, `l` swing kills it at t4 (CL10), cstp works at once: TS 33, SP 6.  So
  read-first is real in play (stp learned at CL1, cast right after the level-up kill).  But every Z lands in town;
  hub.py's town-shaft re-entries give 3 V1 nodes (SP 5): stopeval2 on them was running at leg end.  Note that R's
  kill came with SP 7 (CL10) vs 12-13 for a dragon kill: R stops are SP-poor.
- Watcher bug: I piped it through `head -1`, which hid a second hit line (77732926 sat behind 77937153 for 20 min).
  Read the whole output.
- **77732926 has CONFUSED STOPS BEFORE V5 (leg-10 end):** from the town-shaft V1 node (28,7), Z1 lands on V3 and a
  boundary next to a spirit naga confuses you: confused stop at t4, TS 25, SP 4, HP 1 (V3 (49,15)).  From the V1
  node (3,4), a floor potion of confusion on V2 (16,8) drunk at a boundary: confused, HP 6, SP 4 (that cstp failed;
  the free-bump count line should fix it).  V5 is unbuilt in both, so the build is steerable.  The town line
  (hub.py) turned an "all Zs land in town" stop into live V1 nodes: never drop a Z1-in-town stop before hub.py.
  The SP budget (4) and HP (1-6) are now the binding constraints, not the map.

## Leg 11 (angle A2: judge 63884086's walk-in builds) -- NEW SWARM RECORD 4
**Verified 4-turn win** (Rambo seed 63884086, game labs/speed-5-w4, swarm/records/speed-5.json): no confusion anywhere.
- se_638b (speed-4's stopeval2 continuation) only re-did se_638's nodes (same chains, same order: a restarted
  stopeval2 has no cross-run dedupe); stopped per the angle.  Its nodes 25 (map 12), 14 (map 6), 22 ([5,13]) =
  se_638 nodes 39, 23, 36.  potscan over them and their 17 post-build children: no confusion potion.
- peek on node 22: its Z7 lands on V5 (30,6), TS 28, and a 24-step walk reaches (44,6) beside the cure (44,5): map 13,
  pocket empty except the invisible Lucifer ON the cure (a step onto it is blocked, its boundary kills: HP -195).
- **The unlock: node 22 had drunk a potion of heroism (V2 (4,11), at a boundary, 0 turns): INT 3 -> 14, so every
  recast works 22/23 x 14/18 = 74%.**  Then the plain endgame worked first try (labs/speed-5/h11/endg.py, climb.py):
  ZZZZZZZ + walk to (41,5), boundary + cstp = lure 1; stay, boundary + cstp = lure 2 (Lucifer (44,5)->(43,5)->(42,5));
  walk j n l u k through the door (42,7) onto the cure, stays, `t`, cstp (TS 40, SP 4, HP 1); ZZZZZ -> V2 (18,9)
  boundary + cstp; ZZZZ -> town (17,13) boundary + cstp (SP 2); ZZ taxi -> (48,5), walk uullllll onto home (56,3),
  28 stays, `g`: won at gtime 4 (5 recasts in a row, all worked).
- **FLOOR L5(b) is wrong in practice: confusion is not required.**  Under an unconfused stop nothing draws on walks,
  stays or monster moves, so the cast roll at a boundary depends only on the Z count before it (and prompts/attacks)
  -- but the Z count IS a free choice (k = 0..TS at every boundary, each landing a different square), and the climb's
  plain Z chain from V5 often reaches V2/V1/town (rnd(4)+level-2; town from V1 1/4).  Best-first on level with
  boundaries only at landings with no monster within 1: town reached with SP 2 to spare (80 town landings with home
  within TS).  At INT 3 (16%) the same search needs ~5x more tries per boundary: harder, not impossible.
- An INT boost (potion of heroism: only INT counts for the cast roll) is worth as much as a
  confusion source: potscan rows for heroism matter.  HP 1 does not matter if no boundary is next to an awake monster.
- Z kills: oteleport(err) puts you in solid rock 3/151 per Z (seen from (41,5) on V5): check every Z landing.
- To beat 4: a working stop at t <= 3.  bp6 now runs TMAX 4 MAXD 2 (t_stop <= 3 only).  No t3 stop exists yet.

## Leg 12 (angle A2: lamp-R at t3) -- no new record (4 stands); the family is real but ~1 stop per 600M seeds
- **lamp-R at t3 needs s = 1 exactly**: the shaft one step from the start (arrival t1, ~1% of seeds).  A t2 arrival
  puts the lamp step at t3 and the swing at t4; the arrival square is always empty (P6), so no lamp under you.
  So "lamp 1 step from an arrival at t1-t2" in FLOOR A2 is really "at t1".
- New scanner labs/speed-5/scripts/bpl.py (bpr's in-process harness, forks only, known map only; ~12M seeds/h with
  speed-4's fasttown2 prefilter, read-only): lamp next to the t1 arrival -> R ('r', genie -> stp, swing; after a
  CL >= 10 kill a free re-rub at CL >= 10 ~22%) and R' ('i', swing, then the free rub) -> cstp.  It also runs bpr's
  try_book for books next to the t1 arrival (R/R' at t3), now including arrivals WITH a monster next to you (step
  away onto the book/lamp, it follows without a blow; bpr skipped these).
- **Measured over 52M seeds** (20M-29M, 40M-59M, 70M-89M, 7M-8M): lamp gates 130 (1 per 400k); first rub: genie 23%;
  a CL >= 10 kind next to you by t2 in 9% of gates; both streams dead on the rub/step 13%.  **Genie stp at CL1 + a
  CL >= 10 step-in by t2: 22006183 (platinum), 40280069 and 52607956 (spirit naga)** -- every non-roll link of
  lamp-R seen in play; the t3 swing missed on both streams each time (4/71).  Book gates 2970 (1 per 17.5k): stp
  read 2.6%, step-in 15%, 39 kills at t3 with CL >= 10, 2 of them with stp (known dead 51830632, 70258233).
- **Per seed lamp-R is ~0.4x the R family, not 6x**: the genie names stp 1 in 5 vs a book's 1 in 29, but a lamp
  next to a t1 arrival is ~23x rarer than a book.  Estimates: lamp-R ~1 t3 stop per 600M seeds, R ~1 per 250M.
- CL9 casts stp (sandbox h12/cl9cast.py: CL9 TS 28-34; CL8 "inexperienced"); a green dragon kill gives exactly CL9,
  but N13 (Z needs CL10) leaves a CL9 stop no 0-turn remainder.  The scripts' CL >= 10 gate is right.
- bp6 (t <= 3) finished all of speed-5's 22M-29M, 40M-59M, 70M-89M: no t3 stop.  New claim **110M-150M**: bp6f.py
  (= bp6 + fasttown2, rows identical on a 20k check) at ~5M/h, plus bpl lamps-only there.  bp6f 110M-128.6M: no hit.
- **t3 near miss 132369780 (bp6f, R', dead):** shaft 1, `y` onto a floor book, 'i', a green urchin steps in, `j` kills
  at t3 (CL10, SP 5), the free re-prompt read gives stp, but the single cstp roll fails (84%) with a platinum dragon
  next to you -> killed.  R' reached "stp known at CL10 at t3" in play; only the cast roll stood between it and a t3 stop.
- **136447890 (bp6f, R, dead):** `h` onto a book, read stp at t2 (CL1), a monster steps in, `h` kills at t3 (CL11,
  SP 8), cstp fails (t4, alive: a tie at best).  Two R/R' rows in ~27M bp6f seeds reached "stp + CL >= 10 at t3";
  both lost the single 16% cast.  So t3 stops are ~1 per 100M+ seeds across R + R' + K, as FLOOR estimated.
- Background at leg end: bp6fkeep.sh (bp6f at 136.9M of 110M-150M) and blkeep.sh (bpl lamps-only at 131M); restart
  both after a container restart (commands in labs/speed-5/NOTES.md).

## Leg 13 (angle A2: throughput) -- no new record (4 stands); scanner ~4.5x faster per process, all bp7 families
- **Profile (bp6f, 20k seeds):** towns helper 10%, the per-close-seed gate fork 72% (~18 ms: 8 ms session start,
  4 ms 'c' + V1 + screen, 2 ms fork), bookpipe2.work 15%.  bp7/bpl have the same shape: the forks are the cost.
- **labs/speed-5/h13/v1gate.py** builds V1 in a helper process (no fork): town (fasttown2's draws; makemaze(0) as a
  slice fill and the shaft by column: 45 us/seed vs 75, 0 diffs on 40k), then newcavelevel(V1) and the arrival
  **playerx/y = rnd(MAXX-2), rnd(MAXY-2) + positionplayer (object.py:621-623): the arrival is random per seed, not
  next to where the shaft was.**  Clear mitem after each build or the next town differs (positionplayer reads it).
- **'keep t3' gate** (necessary for any bp7 t3 row): shaft <= 2; not dead at arrival; a book/lamp next to the arrival
  or a red/platinum dragon within an 8-way non-wall path of 4 (d=1, incl. A) / 2 (d=2).  Walls block every V kind
  below the demon prince (monster.py:855-866).  It keeps 398 of 4663 close seeds per 200k (Chebyshev alone 1531).
- **One movemonst runs between the shaft 'c' and your first V1 key** (ularn.py:691-701).  A non-slow monster next to
  the arrival square at V1 creation hits you there: 6/6 dead in a test (dragon, urchin, demon prince).  Exception:
  a spirit naga spends the blow on a spattack spell ~7% (8/110 survived; monster.py:1466); slow xvart skips odd
  gtime.  Monsters you see next to you at your first key walked in (walking in never hits), so R-adj still works.
- **Checks:** fast7 (bp7 + gate) vs plain bp7: ROWS SAME on 3 x 100k (bp7 57 s, fast7 16 s per 100k); fastl vs bpl
  SAME on 100k (23 s -> 5 s).  histcheck.py: all 14644 t3-relevant seeds in the old bp6f / bpl / speed-4 bp7 files
  (R 5400, A 5253, K 3704, L 287) pass the gate (a first death rule without the naga exception missed 40).
- **h13/fast7.py** (speed-4's bp7 exec'd read-only + the gate, one helper call per 100k): ~26M seeds/h a process on a
  quiet box (bp6f 5.7M/h); under full load (4 cores, speed-4's 2 bp8) less.  Runs 2 processes via h13/f7keep.sh on
  138M-149M, then 200M-249M (claimed this leg), then 110M-137M (A, R-adj, lamp there).  speed-4 claimed 150M-199M
  (leg13/bp8 = bp7 + its own Chebyshev fastv1 gate, ~1/3 kept): v1gate's t3 mode would cut its forks ~4x more.
- Dead near miss: **138256788** (K, kill at t2, book step at t3, stp read, the single cast fails).
- Dead lamp near miss **143258451** (fast7): `n` onto a lamp, rub = genie stp at t2, two movers next to you, both
  swings missed.  Rates over ~80M scanned seeds (all lines' files): red/platinum kills at t2 ~15 per 1M seeds, a book
  under you after 6.6% of them, so a t2 stop ~5e-9 a seed (FLOOR's figure holds); speed-4's 155597545 is that event.
- Leg-13 end: my scan runs at 1 process (labs/speed-5/h13/maxp = 1) while speed-4 evaluates its t2 stop; rm the file
  to go back to 2.

## Leg 14 (angle: t2/t3 grind on fresh seeds) -- 200M-296M scanned with fast7, no t <= 3 stop; record stays 4
- **Claims: speed-5 now 250M-450M** (plus 110-150M, 200-250M).  f7keep order 296..449, then 110..137.
- Throughput: `apt-get install -y pypy3` (Ubuntu PyPy 7.3.15) and run ONLY the v1gate helper under it (fast7 HELPER):
  43 -> 27 us/seed, same seeds and rows, fast7 +13%.  The forking parent under PyPy is 4.5x slower.  FP_LAZY gives
  nothing here.  Forks are 70% of the time (arrive = town + 'c' 17.6 ms per fork); nested forks cannot work (the
  session's game thread dies in a fork of a fork), so each branch replays the arrival.  f7keep polls every 20 s now
  (120 s left a slot idle ~30%).  2 quiet processes ~48M seeds/h; 1 under speed-4's tree tools ~18M/h.
- f7restart caps itself at 1 while speed-4's A1 tree tools run (pgrep stage|lure|endg|climb|stopeval|zalone|potscan).
- Rate measured over f7's ~105M seeds: 9 stp reads alive at t <= 3 with a cast to try (7 K, 2 R), 0 casts worked
  (0.84^9 = 21%): **expect ~1 t3 stop per ~70M seeds**, a little better than FLOOR's 100-200M.  Six more stp reads at
  t <= 3 died to a neighbour right after the read (the read's movemonst; FLOOR §1 (b)).
- Dead (fixed rolls, never replay): 209870078 217618645 285975335 294221824 (t3 K read, cast fails), 269107882 (K+d),
  234063387 (t2 read sum, ignore + cmle stream reads stp at t3, cast fails), 245310043 290970241 (R stp t2, kill t3,
  cast fails), 206532353 205692937 253122291 290547834 (neighbour kills after the read), 222756546 242606631 (lamp
  genie stp t2, swing dies), 265668576 (read-first misses the kill, ignore-first kills but reads flo), 294737338.
- **294737338** (t2 K `nch r` = stp, HP 36): a red dragon walked in during the read's movemonst; the t2 cast fails and
  it kills.  Trick tried: step onto the adjacent floor scroll (`h`): its prompt runs before movemonst, so `r` is a
  free draw and the dragon only follows; the t3 cast used the new stream but also failed.  A floor item next to you
  is therefore a burner + escape for a t2 stp read with a walker beside you (not in any scanner yet).
- Book prompt (t)ake + pack read gives the same spell as the floor read (no draw in between); with nobody adjacent
  only `cmle` changes the stream on the book square (all 8 directions one stream); Z teleports you off it.

## Leg 15 (angle: FLOOR A2 = 155597545 at gtime 2, lure 2 at t2) -- no win; record stays 4
- **Faster trees:** h15/stage2.py = speed-4's leg14/stage.py with every trial relative to the popped node (f.keys(node)
  once, then suffix trials): identical rows on a test node, a 400-key trial 1.3 s -> 0.18 s, a node ~90 s -> ~21 s.
  ForkLab trials replay the whole key string in the child, so long nodes dominate: always rebase.
- **The k=0 lure 2** (stay on (13,9) after a working lure-1 cast, cstp) was never tried by leg 14's stage.py (k starts
  at 1): 6 distinct lure-1 nodes, 6 failures.  Lure-2 trees from them die at ~14 nodes (branching ~0.6 at HP 7-8);
  4 arm landings, 4 failed casts.  Unconfused, A2 needs ~1/0.16 more lure-1 nodes per lure 2, then the cure and climb.
- **Potions on this seed's V1-V5** (13 identified by drinking at boundaries in forks): learning, increase ability x2,
  strength, giant strength, charisma, treasure x2, poison x2, blindness, fire resistance, healing (V2 (17,4)).  No
  heroism, no confusion; 10 more died at the drink boundary (HP 8), unknown.
- **Spirit nagas are common on V2-V5 here** and a naga boundary is the only other confusion source: of ~1000 tries
  (walk next to a naga, run the stop out) ~95% die at HP 6-8; one family survived confused with a working cast:
  V5 (19,4) between nagas (18,4),(20,4) -> t2 Confused 12 HP 6 TS 42 SP 7 (h15/conf1.txt).  Lesson: get HP 35 first
  (V2 healing) and keep the naga boundary out of the cure-room window (x9-22, y2-11).
- **Confused steering works at t2 on V5** (h15/cs.py): wall-bump burns change each Z landing (an arm landing after
  30 burns) and each boundary roll (the lure-1 cast at (13,9) worked after 12 burns), all at gtime 2.  But a boundary
  inside the cure-room window moves Lucifer (model: to (16,6)) and wakes the room: after lure 1 a purple worm stood
  on (13,8) and a xvart on (15,9), so every arm square had a neighbour: 74 steered lure-2 casts died; (16,9) took no
  landing in 3400 steered Zs (no wall square maps to it).  Unseen monsters (the green dragon) show only as walks that
  fail ((16,7) unreachable).
- Background at leg end: h15/nagachain.sh and h15/healchain.sh (CONF rows in naga1/naga2/nagaH.jsonl); the fast7
  grind is paused (h13/maxp = 0).  NOTES.md "Next" has the confused remainder recipe with cs.py.
- Lure-2 squares (model, Lucifer on (15,7)): (14..16,9) send him S to (15,8), (13,9) SW to (14,8), the gap (19,10) SE
  to (16,8) only while the green dragon holds (16,7); all leave him 2 from the cure.  (13,9) stays the only one out
  of the east-room dragons' window.  V-level xvarts are not weak (dam 14, monster.py:223): one adjacent at a
  boundary killed HP 6 on every one of 29 steered rolls.

## Leg 16 (angle: FLOOR A2 on 155597545, confusion route) -- WON AT GTIME 2 = THE FLOOR (record speed-5.json, game labs/speed-5-t2)
- **Confused wall bumps are free at TS 0 too**, not only under the stop (player.py:605-623 + ularn.py:711-716: the
  rnd(30) [+rund(9)] is drawn before the wall test, a blocked move sets nomove, so no regen and no movemonst).  So at a
  confused boundary a failed cstp is NOT forced: bump, try cstp, bump, try cstp ... (h16/cs0.py, cs16.py cast0).  This
  rescued confused naga boundaries whose first cast failed, and steered the cure-take cast (stays, t, bumps, cstp).
- A bump chain is ONE deterministic chain per state: every wall key draws the same (1 or 2 draws, decided by the
  stream).  Distinct rolls come only from different pre-boundary paths/squares/Z counts.  Six walk arrivals x ~20
  rolls on (15,6) all failed (they shared ~15 draw offsets); a second pocket landing worked at once.
- nagascan2 (every square next to each naga is a try): ~2400 tries on 68 HP-35 t2 nodes, 3.5% confused, 0.5%
  confused+alive (naga dam 26-40 vs HP 35), 0 working first casts -- the TS-0 re-roll is what made it work.
- Confused walking: keep several RNG states per square (walkb CAP); CAP 1 falsely showed squares as blocked.  In
  town (no walls) use a goal-directed beam over move keys.  A stay '.' draws nothing: burns need a wall or an unseen
  square to bump into (the V1 chain was stuck on one Z landing until the fallback).
- Climb V5 -> town needed NO recast: steered Zs V5->V4->V3->V2->V1->town (TS 35 -> 19), beam to home at TS 2, `..g`.
- Lucifer (>= DEMONPRINCE) walks through walls and is never shown without the Eye (gfx.py:69, monster.py:863): his
  square is known only by the smart_move model (luc.py); the model held (cure boundary survived).

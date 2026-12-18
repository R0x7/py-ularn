# Lessons of the line speed-2

## Leg 1

Result: verified win in **68 turns** (record; was 70), Rambo seed 178, 122 keys: a fork of speed-teleport's record
game at its action 12 (cure taken, turn 54) with a re-searched climb. Record files swarm/records/speed-2.json/.log.jsonl.

What gave the 2 turns
- The climb V5 -> town is a lottery that a WIDER beam wins: labs/speed-teleport/scripts/zsearch.py up with width
  200 (was 80) and depth 11, scoring turns + distance to home: `qgkkkZjZZZlllllZZkkkkkkZ` lands in town at (48,5),
  2 squares from home (50,6), at turn 65 (the old climb: (51,1), 5 squares, turn 64). Then `ro ln g` = 68.
  Town at dt 7 (V5 -> town in 7 turns) exists in that tree too, but far from home ((60,14)); score by
  turns + distance, never by turns alone. 15 minutes on 4 cores for depth 9.
- labs/speed-2/scripts/finish.py: from the town landings of zsearch up, a beam over the 8 step keys with and
  without remove curse first; confused steps are kept when they land nearer.

The no-town / no-hold idea (dropped, with numbers)
- Kill seeds: 2552 kills at turn 2 (`ych`, bronze dragon, L10, HP 26, SP 12) and reaches V5 at turn 4 (`ZZ`);
  1620 t3, 482 t5, 5847 t5 (speed-free's scan lists; labs/speed-2/scripts/mkseed.py rebuilds any as a game).
  Seed 1536's turn-9 kill is a trap: a silver dragon is adjacent, every key but Z dies, Z lands dead on V2.
- Without stealth or hold EVERY monster inside the 11x7 window walks at you (monster.py movemonst: the
  not-stealthed branch moves all of them, awake or not). On V5, trials that the Lucifer model called safe died
  to 140-166 hits from nothing visible (princes are invisible without the Eye).
- Walking/waiting draw nothing, so the landing of each Z is fixed by the Z/cmle string alone: an "RNG tree"
  (labs/speed-2/scripts/tree.py) can be built by trials and walks planned between its tokens offline. But each
  first V5 entry rolls its own map (plan per subtree), only 1-3% of V5 landings fall inside Lucifer's window,
  and the lure needs two such landings: no plan in trees of 2,400 (2552) and 3,000 (5847) nodes. Without free
  burners (confusion) the no-hold cure is out of reach; with hold, the town trip is needed.
- Rambo's `cmle` does NOT always fizzle: about 1 in 6 casts works and asks a direction; a token string must
  answer it (s2.trials2 appends `k`).
- The climb tree from the record's cure state converges: width 400 / depth 10 (19 min) found the same best town
  landing (dt 11, 2 squares from home) as width 200; three different key strings reach it. Another root
  (`Z` or `cmle` before the quaff) is a new tree: that is the way to look for another lottery ticket.
- Confusion on the way DOWN (quaff on V1, zsearch down width 150 depth 9) gives V5 window landings at
  dt 11 + walk 6 (= 1 turn better than the record's 12 + 6) or dt 9 + walk 9, but the walk to the cure is then
  confused: a bump+step beam (labs/speed-2/scripts/cw.py) made no progress in 7 plies (rooms around the cure
  have few walls to bump, half the steps go astray). Not worth it unless remove curse is spare.
- A confused step in town cannot be steered (no walls; only map-edge bumps are free): reading remove curse
  (1 turn) and walking straight was always as good as or better than a confused walk of 2 squares.
- Why wider climb beams stop paying: bump strings re-converge on the same RNG offsets, so the square a Z lands on
  in town is a function of the stream offset at that Z. Width 200, width 400 and a different first token (`Z`
  before the quaff) all found the same town squares ((48,5) at dt 11, (60,14) at dt 7, (47,9), (51,1)). To get
  new tickets change the state at the cure (descent, turn, draws), not the climb search.
- Record files: a speed-2.log.jsonl copied to swarm/records shows up gzipped (speed-2.log.jsonl.gz), same content.

Next for this line: a new cure state. Options in order: (1) unconfused descent re-search from speed-2-r (V1, turn 35)
with wider beams over Z/cmle/cookies (speed-teleport's bfs.py/v5search.py), aiming at landing dt <= 11 with a walk
<= 6, then the climb search again (12-20 min); (2) a different seed with a book drop at the kill and a compact
town (scan2.py), re-running every stage with these scripts.
- The record's unconfused descent is also the best of a width-600 depth-15 BFS over Z/cmle/cookies/scrolls from V1
  (labs/speed-2/scripts/v5s.py wraps speed-teleport's v5search.py with the record game's pack letters; NOTE its
  defaults read `rm` for the map trial, which in that pack is hold monsters, not magic mapping `rl`). Seed 178
  from V1 on is close to exhausted: below 68 needs a new opening (seed or kill square) or a new idea.

## Leg 2

Result: verified win in **56 turns** (was 68; swarm record before this line 70), Rambo **seed 4653**, 111 keys,
0 rewinds, game labs/speed-2-w56, record swarm/records/speed-2.json. A 58-turn win came first (unconfused descent).

What gave the 12 turns
- A NEW SEED beat every search on seed 178. speed-free's loot.jsonl (kill seeds whose kill shows a book) had
  4653: one swing kills a platinum dragon on V1 at turn 12 with the book UNDER you (`t`, no turn), and the
  trading post (62,6), store (63,14) and home (65,5) sit together in the east of town. Nobody had played it.
  Seed 6116 (kill turn 9, book 1 step away) looked better on paper but its town is spread (post NE, store S,
  shaft NW): V1 again only at turn 49. Judge a seed by the town pipeline, not by the kill turn.
- Town pipeline per seed in 3 minutes: labs/speed-2/scripts/town2.py (speed-teleport's town.py with the
  town as arguments, walks always tried, gold-drop variants). 4653: post t18, store t24, V1 t33.
- **Gold weight with STR 3:** Rambo's limit is 45 + 3 x STR = 54 lb; the lance (15) and 14 one-pound items
  leave 25 lb for gold, so 105,727 gold always slips (31-50 HP). Store items cannot soak it up (most expensive
  light items ~60k). Drop ALL gold one step before the shaft: `d.<amount><enter>` (1 turn). A drop typed ON a
  building square re-opens its question, which eats the next key (the drop silently does not happen).
- **Confused descent pays when the walk is short:** quaff confusion on V1 (`qg`), then zsearch down
  (bump-steered Z, labs/speed-2/scripts/zs.py sets the 2nd potion to `qf`): V5 window at turn 44 (dt 11 with
  the quaff), hold, 2 confused steps steered by free bumps (scripts/cw2.py: bumps in every wall direction,
  rejects any outcome that loses HP or the hold), cure at turn 47 (unconfused best: 49). The confusion then
  lasts through the climb: no `qg` turn there.
- Climb (zsearch up width 200) from both cure states landed on the SAME town square (65,6) at dt 8, one step
  below home; from there every confused key (all 8) reached the home square. Win = cure + 9.

Mechanics and tool corrections (evidence: trials on seed 4653)
- zsearch/bfs `landing()` can misplace Lucifer: for a map-8 landing at (42,5) it said (41,4); he was invisible
  at (41,5) and `h` attacked him ("You missed the God of Hellfire"). Trial the walk before trusting a landing.
- A confused step that randomizes into a wall costs no turn and does not move you; random steps into a held
  monster attack it (and a hit would end the hold). cw2.py filters both.
- Reading remove curse to walk the cure unconfused costs 2 turns overall (the read and the re-quaff for the
  climb): only worth it if the confused walk cannot be steered at all.
- labs/speed-free/scripts/loot.py's one(seed) scans a seed in ~0.15 s/core; labs/speed-2/scripts/lootscan.py
  runs it over a range (book-drop kills are ~0.1% of seeds). It leaves a /tmp/loot-* dir per seed.
- Later in leg 2 (no further gain): a wider confused descent (width 300) on 4653 gave a dt-10 landing and a cure
  at turn 46, but the climb from it was worse (best town square 4 from home: 58). Two climb trees (cure t49 and
  t47) reached the same town square (65,6) at dt 8: the climb is a lottery per cure state, about cure + 9 at best.
- The landing model put Lucifer on the wrong square twice (seeds 4653 and 13478, dt 6 and dt 8 landings): he
  stood invisible on the first square of the walk. A landing with a short walk is only real after a trial.
- Kill-book scan of seeds 7000-15000 (labs/speed-2/out/loot2.jsonl): 5 hits, 8295 (t23), 12181 (t8),
  13478 (t8), 14332 (t47), 14436 (t14). None beats 4653 through the town: 12181's store is far west (store
  t30), 14436 reaches V1 only at t50 despite a compact post/shaft/home, 13478 reaches V1 at t35.
  The town pipeline (town2.py, 3-5 min) is the filter to run first on any new kill seed.

## Leg 3

Result: verified win in **52 turns** (was 56), Rambo **seed 21053**, 126 keys, 0 rewinds, game labs/speed-2-w21053,
record swarm/records/speed-2.json.  Split: kill + book 9, town 21 (V1 t30), descent 11 (cure t41), climb 8 (town
t49), finish 3 (`ro hh`, prompt t52, `g`).

What gave the 4 turns
- A NEW SEED again.  labs/speed-2/scripts/lootscan.py over 15000-31000 (2-3 jobs, ~45 min on a loaded box) gave
  6 book/chest kills; only 21053 was good: platinum dragon at turn 8, book 1 step away (`jt`, t9).  Its town
  (post (18,7), store (9,4), shaft (46,8)) still costs 21 turns (town2.py, K=30 and K=60 ZD=6 agree), but the
  early kill puts V1 at turn 30 (4653: 33).  Rate: about 1 useful seed per 15-20k scanned.
- **Lucifer cannot step onto a square that holds another monster** (monster.py smart_move: `mitem[xl][yl].mon ==
  MONST_NONE`); he then takes the next square of the order S,E,N,W,NE,NW,SE,SW at the right distance.  That is
  why leg 2's model put him on the wrong square (he was "invisible on the path").  lure.py/bfs.landing ignore it.
- labs/speed-2/scripts/zd2.py: confused descent beam that carries Lucifer's square from one V5 landing to the
  next (bfs.landing assumes he is on the cure at every landing).  It finds landings where an earlier landing
  already pulled him off the cure.  On 21053 the best (dt 8, walk 2) was a first landing anyway; on 4653 it gave
  nothing new.  best.py ranks its rows by dt + 1 + walk; cw2.py trials the walks.

Dead ends (with evidence)
- **The no-town route cannot be steered.**  Rambo has 0 gold, so no confusion potion before the store: the only
  RNG burners are Z and cmle (1 turn each), SP 8, SP regen every 100 - 4*level turns (48 at level 13).  The
  beam from the 4653 book (Z / cmle / read book, scripts/hb.py) died out by depth 7: Z from V1 goes to town 25%
  of the time and there is nothing else to branch on.  Reading the V1 book does teach a 10-38 spell (rb gave
  `per` at turn 13), and `hld` would replace the hold scroll, but casts fail 5 times in 6 at INT 3
  (`rnd(18) > INT`).  The window lure without hold (scripts/hb2.py grab(), lure model) has hit-free walks from
  any landing on only 6 of 20 maps and needs 6-14 steps.
- multi.py (free bumps in up to 3 wall directions per node instead of the first one): both a climb (width 150)
  and a descent (width 200) came out WORSE than the plain beams at the same width: the extra children are
  mostly the same level at the same dt and crowd the beam.  Widen the beam instead.
- lastz.py (hundreds of bump variants before the last Z of the climb, from each V1 parent): 14 parents in 40
  min, nothing better than the beam's dt 8 dist 2.  Too slow on a shared machine.
- A town landing 2 from home: none of the confused 2-step walks reached home (finish.py); `ro` + 2 steps (3).

Seed notes
- 33399 (lootscan 31000+): red dragon t12, book 1 step (`kt`, t13), the most compact town seen (store (20,11),
  shaft (23,9), post (25,14)): V1 at turn **27** via `ZcmleZlgby<esc>yyyybg<space>...<esc>uu ec d.105727<enter> l c`
  (eating a cookie at (22,9) changed the arrival; without it the arrival square was next to a silver dragon and
  you die).  But the descent from there is poor (zd2 width 300: best cure at about turn 45, HP 4 after green
  dragons on V3).  Games speed-2-t33399, speed-2-d33399 (mark v1).
- 17974: kill t16, V1 at t41.  30274 t17, 24805 t21 (xvart), 16666 t31: no.
- The V1 arrival square from the shaft is not fixed: on 33399 it was (36,13) on one RNG state and (65,1) on others.
- UNEXPLAINED, worth a check by another line: on 33399, three different town endings (cookie c, cookie d,
  cmle + cookie; V1 at turn 27, 27 and 28) gave IDENTICAL trial results afterwards (`qgkkZ` -> V3 (57,11) HP 4,
  `qgZ` -> V2 (27,5) dead) and identical zd2 trees, while the same walk without the cookie arrived on a
  different square (36,13).  So the RNG state at the V1 arrival did not depend on the burner used in town.
  If arrivals really converge, burners in town cannot re-roll the descent; only the arrival turn/square does.
- 36973 (red dragon t8, book under you) and 33740 (t10, HP 7): the book pickup is a turn for the monsters next
  to you: `t` with a silver dragon adjacent killed at once (36973); 33740 reaches V1 only at t33 with HP 8.

## Leg 5

Result: no new record (52 stands). Leg 4 was killed by a container restart; its scans and town2 runs were folded
into labs/speed-2/NOTES.md.  This leg scanned ~90k+ more seeds and triaged 12 kill+loot hits: none reaches V1
before turn 33 alive, so none can beat the record's V1 at turn 30.

What the hits died of (it is rarely the kill): a monster adjacent to the loot square.
- The book/chest step is a turn for every monster next to you: silver dragon (36973, 132886), red dragon + spirit
  naga (90274, kill at turn 2!), red dragon (106920, 57174).  Answering the loot prompt with `i` also costs that
  turn; every 1-3 key answer died (trial sweeps).  A spirit naga next to you STEALS the book on the take and
  teleports (171043; it took slot b, the inventory then held only the lance) and every lance swing at it missed
  and died (DEX 3).  A cheap filter: after the take, `Z` must survive (labs/speed-2/scripts/triage.py does it).
- CHESTS COUNT AS BOOKS: a V1 chest sells for ~275-307k (137290: drop of 275,519 after shopping).  Its weight
  (30 + arg = 46) only matters at the town shaft (drop the gold anyway).  Two chest hits (110138, 19121) had bad
  towns; 110138 also showed that the first Z from some kill squares has no town outcome within 5 tokens.
- Town is the real filter: post at dt 12-16 from V1 is typical, store +6..8, shaft +7..10 -> V1 23-30 turns after
  the take.  The record's 21 and 33399's 14 were lucky first landings.  The town2 runs of this leg: 117445 V1 t30,
  121125 t35 (fast shaft arrivals all land beside a red dragon at (44,2)), 137290 t33, 208718 t39, 210242 t37.

Mechanics observations (evidence: trials, seed 33399, labs/speed-2/scripts/v1var.py)
- The V1 arrival from the town shaft is not a simple function of the draws spent in town: with 0, 2 (cmle) or
  4 draws (cmle cmle) before the shaft the arrival was (36,13) every time; with a cookie (1 draw) or cookie+cmle
  (3 draws) it was (65,1).  The `c` itself takes 48 draws (sandbox draw count).  Burners in town give very few
  distinct V1 states: do not count on them to re-roll a descent.
- Climb trees converge on very few town squares: zu21053 + zuw21053 (5,666 town landings) hold about 25 distinct
  squares; (10,10) at dt 8 is reached by 28 strings, at dt 9 by 87.  Same square, same state.
- V1 is dark: after the kill the player sees only the 8 squares around him, so V1's up shaft (which lands next to
  the town shaft, weight limit 70 lb) cannot be planned for without exploring.

Tools (labs/speed-2/scripts)
- lootscan3.py FIRST LAST JOBS OUT [MAXD 7] [MAXS 30]: lootscan2 + town spread filter (post->store + store->shaft,
  Chebyshev).  ~600-700 seeds/min on 3 jobs when the box is not saturated; ~1 kill+loot hit per 15k seeds.
- triage.py LOOT.jsonl [POLL]: per hit: mkseed, take the loot, check a Z survives, town2 (TOKS with cmleh/cmlej),
  one summary line in out/triage.log.  Run it next to the scan and only read triage.log.
- killbfs2.py GAME DEPTH: killbfs that only counts a book/chest take at level >= 10 that survives the next Z and
  was not stolen.
- town2.py: a seed whose cmle can succeed needs TOKS=Z,cmle,cmleh,cmlej, else 'candidates 0'.
- WHY TOWN ROUTES CONVERGE (sandbox check, RNG state hashed in a copy of the games, not in play): two town
  routes of seed 226535 with different walks and turn counts (V1 at turn 30 and 31: `cmleZ yyyhbbbb ... ZZZ unn`
  and `cmleZZ bbjnnnnnn ... ZZ unn`) arrive on V1 with the IDENTICAL Mersenne state (md5 of getstate equal).
  Walking in town draws nothing and each town Z/cmle draws a fixed count, so the V1 state depends only on how
  many draw-taking tokens the route used, never on their order or the walks.  zd2 from both gave the same tree
  (same keys, same landings).  Consequence: a town search finds at most one V1 "ticket" per token count; to get
  a new descent lottery you must spend a different number of Z/cmle (or a cookie), i.e. usually another turn.
- CORRECTION / STRONGER: it is not the token count either.  Seed 21053 town routes with 6, 8 and 10 Z/cmle
  tokens (V1 at turn 30, 30 with the slip, 31) all reach V1 with the identical RNG state (md5 equal, sandbox
  copies) and zd2 gives the same tree.  Nothing reseeds (srand only at new game).  Explanation that fits every
  observation: the shaft arrival (`c`, ~48 draws on V1 revisit) contains rejection loops that draw (x, y) PAIRS
  until a free square; V1 is mostly rock, so two streams whose offsets differ by an EVEN number of draws fall
  into the same accepted pair and continue identically.  33399 fits: 0/2/4 extra draws -> arrival (36,13), 1/3
  (a cookie = 1 draw) -> (65,1).  So per seed there are only TWO V1 tickets: even and odd parity of the town's
  draws.  Flip the parity with one cookie (`ec` off any building square, 1 turn).  21053's odd ticket lands at
  (61,8) next to a spirit naga: dead.  The same resync surely explains why Z landings and climb trees converge
  (a Z on a rocky level also rejects squares): steering by bumps mostly moves between a few parity classes.
- Pitfall (226535, trials): a turn spent on the square where you just dropped your gold picks the gold up again
  (`d.105727<enter>` then `ec` then the shaft: slip, dead in town).  Burn the cookie BEFORE the drop.
  226535's odd-parity ticket `...n ec d.105727<enter> n c` arrives at V1 (41,5) at t31, HP 33 (game
  labs/speed-2-d226535c, zd2 started at the end of leg 5).
- Pitfall: `lab keys` and Game.keys default to stop_when_hurt=True: a long key string stops at the first hit
  without an error.  For forks use ForkLab(name).keys(k, stop_when_hurt=False) and check the turn afterwards.

## Leg 6

Result so far: no new record (52 stands).  The scan (lootscan3 + triage) kept running; one hit beat the record's V1
arrival (271953: V1 at turn 27) and still lost on the descent and the climb.

- **V1 tickets are not just parity (correction of Leg 5).**  Seed 271953, town routes from the same store state:
  `...<esc>ZcmleZj d nc` -> V1 (27,15) t27 (also with cmleh/cmlej, and with TWO cookies at t29); the same with ONE
  cookie -> (56,6) t28; a walk-only route `...<esc>bbbbb d nc` -> (19,6) t28 with 0, 1 or 2 cookies (no flip);
  `ZcmleZk d uc` / `ZZZbb d jc` -> (22,10) t32.  So the last Z's landing / the approach also selects the ticket.
  Seeds have a handful of tickets, not 2.  Tool: labs/speed-2/scripts/ticket.py lists the distinct V1 arrival
  squares from store-state prefixes (tokens x cookie x every approach square of the shaft).  For 21053 it finds only
  (3,6) at <= t31, so the record's V1 is still final.
- 271953 descent (zd2 depth 9 width 300 on 3 tickets): realized cure t42 at best.  Its best landing, map 16 (14,9)
  dt 5 'jjjj', has a demon prince unseen in the dark corridor: the confused step bumps into him, which is an attack,
  which ends hold monsters (monster.py:1331: any hit sets HOLDMONST to 1), and he kills for 117.  A model landing
  with a free walk is not a free walk: check the corridor in a trial.  Another landing had a purple worm in the walk.
- Cure-state variants (scripts/roots.py: 0-3 free bumps before each confused step): 21053's cure at t41 has 394
  variants in exactly 3 RNG classes, and they are shifts of each other by one bump (class 2's `Z` = class 1's `kZ`),
  so zs up from them re-finds the same climb (best dt 8 dist 2 again).  Climb roots do not multiply that way.
- Climbs from the two 271953 cure states (different tickets, same cure square and turn) gave IDENTICAL climb trees:
  more resync evidence.
- The town filter is CPU-bound (0.14 s CPU per seed for Local(...).state()); with the score line busy the scan does
  ~400 seeds/min on 3 workers.  Pausing it with kill -STOP / -CONT lends CPU to a descent search without losing work.
- The big untested lever (needs a seed with a book AND a chest/second book near the kill): read one book steering
  for `has` (haste self: the clock moves every second action, 7+CL = 19 turns, spell extension doubles) or `stp`,
  sell the other for the store gold.  INT 3 makes a cast succeed 3/18, so the cast needs steering too.  Rambo cannot
  sell the lance ("You don't *really* want to sell that") and knows only mle; the store book teaches no haste.
  No 2-loot seed was found in ~320k scanned seeds.
- 331327 (kill t4, V1 t27, HP 15): the model's best landings were all blocked (dragons/xvart on the walk; every
  confused key attacked the monster at (28,7): "You missed the xvart"), yet cw2 over the top 60 rows (spare 3)
  realized a cure at t40 through closed doors (`rmkkkkluykhyt`, map 12 (14,9)); cw2 top 8 had missed it.  Then the
  climb (home at (65,1), far east) was hopeless: zs up 10 200 best dt 14 dist 8.  The climb depends on the seed's
  home: the record's home (8,10) happened to sit beside a converged climb landing.  Two V1-t27 seeds in a row died
  on descent+climb: V1 is only a third of the lottery.
- auto.py (labs/speed-2/scripts) now runs ticket -> zd2 -> cw2 top 40 -> zs up for every triage hit with V1 <= t29
  and writes one line per ticket with the estimated win turn: the scan pipeline is unattended end to end.

## Leg 7

Result: **verified win in 36 turns** (was 52; 37 first), Rambo seed 21053, 142 keys, 0 rewinds, game
labs/speed-2-w36, record swarm/records/speed-2.json (+ .log.jsonl, .gz; the 52's files are in
labs/speed-2/out/record52.*).  Split: kill 8, pre-haste shopping 7 (haste at t15), town 10 (V1 t25), descent 5
(cure t30), climb 4 (town t34), finish 2 (home prompt t36).  speed-3 found the same pad in parallel (38).

HASTE FROM DEALER McDOPE'S PAD (store.py opad, object.py OSPEED) - the lever that took 16 turns off
- The pad is generated (25%) on the first new level of index >= 4 that rolls it (dungeon.py:647), so for a
  shaft-first route it is V1's.  Seed 21053's V1 has it at (31,8), two squares from the kill, and a 1500-gold
  pile at (31,10) on the way (V1 piles: 1500 here).  Found by explore(until="dealer") in a throw-away fork
  (labs/speed-2/scripts/padhunt.py): that is play, not engine reading.
- Buying: step on the pad (a turn), `c`, `a` (Killer Speed, 100 gold), Esc: 0 turns.  It goes to the pack and
  can only be used from the floor: step off (1), `d<letter>` (1), then ONE more turn on that square (the drop
  sets dropflag, which skips the next lookforobject), then the prompt "(s) snort" -> `s` (0 turns).
- Snort: HASTESELF += 200 + CL (213 at CL 13), HALFDAM += 300+rnd(200); STR/INT/WIS/CON/DEX -2 but they stick at
  3 (adjust_ability), so a Rambo with 3s loses nothing.  Timers (haste, confusion, hold) run down per ACTION,
  the clock per 2 actions: 213 actions covered the whole rest of the game (~45 actions).
- Remove curse ends Half Damage but not Haste Self (the record's `ro` before the last steps is safe).
- RESYNC AGAIN: under haste the 52 record's town keys (from the post on) and its whole descent replayed to the
  SAME squares (post (18,7), store (9,4), V1 (3,6), V5 map 12 (17,6), cure) though monsters move every 2nd
  action; only the climb diverged (re-searched with zs.py up 10 200: town (10,10) at dt 4, the record's square).
  So on a hasted seed, first replay the unhasted route's keys, then re-search only what diverges.
- The town shaft slip (gold not dropped) did 34 to a 35-HP hasted character (V1 at t24 with HP 1, the odd
  ticket (61,8) beside a spirit naga, which then only steals a scroll and teleports): Half Damage did not halve it.

Tools (labs/speed-2/scripts): padhunt.py (explore a fork for the pad), hpost.py (town2 stage 1 after several
pre-haste prefixes), hrest.py (stages 2-3 from hpost rows; its shaft stage ranks the slipping no-drop endings
first and returned 0 rows: use hshaft.py), hshaft.py (shaft stage ranked for haste, both endings), writerec.py.
- Searches for 35 (all failed, numbers for the next try): 28 pre-haste variants -> post t19 every time; shaft
  stage -> V1 t24 only by slipping to HP 1 at (61,8), whose best descent (zd2 d5 w300 + cw2) also gives cure t30
  (map 0, `qgjjZyZhZkkkkkkkkkZrmjuubt`); zd2 d5 w300 from the record's V1 t25 under haste: only the record's
  descent realizes (dt-3 landings on maps 3 and 0 are blocked); climb zs up d9 w200: best (10,10) dt 4 dist 2.
- For other seeds: a SPEED seed now wants a pad (25% of V1s) within a few squares of the kill plus a gold pile;
  find it by exploring the fork, then replay the unhasted route and re-search what diverges.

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

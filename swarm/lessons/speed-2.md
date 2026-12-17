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

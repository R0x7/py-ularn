# SCORE playbook: win with the highest score

Record: **115,183,302,559** (Rogue, seed 14, won at turn 39,923,
`records/score-2.json`): score-volcano's game forked at level 100, then about
105,000 clock turns of prince farm bought with time warps. The first 24
came from floor scrolls on levels made to order. The rest came from the
**drop factory**: in town, a steered `cre` makes a troglodyte or nymph (they
always drop something), and a steered killing swing makes the drop a time
warp, read steered to -8 mobuls (+800 turns). About 60 game turns per time
warp; each round of about 55 adds about 30 billion. The last stretch farmed on DL7 between two altars
(see below), at 877,000 a turn. Earlier: 85.2, 54.9 and 38.9 billion (same
line), 27,964,263,926 (`records/score-volcano.json`),
14,207,115,981 (`records/score-free.json`). Lessons, numbers and tools:
`lessons/score-2.md`.

## What the score is

`score = experience + (gold + bank + item values) / 2` at difficulty 0 (the
gold part is doubled instead if dungeon levels 1-15 were never entered).
Experience has no cap and dwarfs everything else: the record's gold part is
under 1,000,000. **The score is experience per clock turn times the clock.**

## The route

1. **Opening.** Pick a seed by playing its opening: a throne close to where
   you arrive (seed 14 had one on V1 near the shaft landing; seed 18 on DL1 in
   a dead end). Rogue: read the stealth scroll in town, go down, sell a chest
   or a book for the shopping.
2. **Shopping.** Lance of death, 2 potions of confusion, 2 time warp scrolls,
   stealth, hold monsters, remove curse.
3. **Dead throne.** Pry the throne until it is dead (try burner counts on
   forks to avoid the gnome king). A sit on a dead throne raises a level 4
   times in 101, at any level.
4. **Clock back.** Confused (a free burner) and stealthed, read both time
   warps steered to -8 mobuls: the clock goes back to 0 and every running
   effect gains 800 turns.
5. **The ladder.** Sit on the throne with every sit steered by confused wall
   bumps on forks (`swarm/tools/forklab.py`): level 100 (340,000,000
   experience) by turn 300-500. From level 94 a bump walks into the rock (wall
   walk): bump off the map edge instead. Levels 94-99 give near-permanent
   stealth, haste and wall walk; `per` (permanence) stretches them further.
6. **Order the next levels.** Stand on the stairs of a level not yet made,
   try `>` on a fork, look round with `enl`, burn one draw and try again
   until the level has what you want: Slayer, an altar, the amulet of life
   preservation.
7. **The prince farm** (no Eye of Larn needed): with wall walk, stand inside a
   wall square next to the altar that has exactly 4 open neighbours. `vpr`
   puts 4 sleeping demon princes on them; one Slayer swing each (swing again
   until experience rises by 500,000). **2,000,000 experience per 2.75 clock
   turns.** Without `hld` the rate is 726,000 a turn; under stealth the new
   princes stay asleep. Cast `hel` when HP is under 300.
8. **Endgame** (about 150-300 turns; leave 600): plain `Z` until V5, `alt`
   (moves the cure off Lucifer), find it with `enl`, take it, `Z` until town,
   home. Do it on a fork so the main game can keep farming.

## Rules learned

- **Level drain at level 100 wipes all experience above the level-99 mark**
  (one fork lost 4.4 billion). Never let an awake prince act: in score-free's
  farm a plain `vpr` without hold drained on the same action, while
  score-volcano's 4-neighbour wall square under stealth never drained.
- Time stop does not help the farm: no melee or spell works while it runs.
- Without the Eye, princes are not shown; find them by swinging on a fork.
- Slayer does not one-shot non-demons and a hit wakes them: keep the lance for
  sleepers.
- Wandering monsters come to the farm spot; kill them.
- Plain `Z` drifts down in the volcano: V3 to V5 is quick, V5 to town took
  146-285 turns.

## What would beat the record

The clock is no longer the limit: the drop factory turns about 60 game turns
into 800, so the score grows with wall-clock time (about 30 billion a round
of roughly 2.5 hours). What raises it faster:

- **More clock per wall-clock hour**: faster drop steering, reads in
  batches (the pack holds 26 items and scrolls do not stack: at most 20
  time warps at a time), fewer trips between town and the farm.
- **Two altars**: standing on a wall square next to two altars (DL7 (33,12),
  altars (32,11) and (33,11) in seed 14's levels), one `vpr` makes 8
  princes, not 4: 877,000 experience a turn against 780,000 at the V3 spot.
- **More experience a turn**: haste parity (two actions a turn), fewer missed
  Slayer swings (enchant it at the altar), more princes per `vpr`, or a
  better spot.
- **Start the farm earlier**: score-free started it at clock turn 927.

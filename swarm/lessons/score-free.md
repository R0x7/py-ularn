# score-free: lessons

## Leg 1

Result: verified wins on seed 18 Rogue d0: 741,010,481 (turn 992), then 4,719,010,481 (turn 6,410), both from
copies of the main game; the main game went on farming (see `labs/score-free/NOTES.md`, "Last state").

### Route (numbers)
- Seeds 1-32 tried for a DL1 throne: seeds 2, 8, 17, 18, 25, 26, 28 have one. Seed 18: throne (5,5) in a dead
  end, dead on the first pry, a time warp scroll lying on DL1. Two confusion potions from the shop.
- Confused on the throne: time warp steered to -8 (clock back to 2, confusion +800), then the throne ladder on
  forks: level 26 at turn 89, 95 at 214, 100 at clock turn 302.
- Leaving through walls, then 42 map-border bumps in town (0 turns, 1 draw each while confused) at the shaft:
  each count gives another V1; one `cenl` on arrival and `state["objects"]` show it. Picked the V1 with Slayer
  and an altar 4 squares from the landing. `per` after the ladder makes all level-94..99 perks last ~198,000 actions.
- Prince farm from clock turn 927: 2,000,000 exp per batch, 2.73 clock turns and 0.24 s a batch
  (`scripts/farm.py`), 735,000 exp per clock turn.
- Endgame from the farm spot costs 65-70 clock turns (`scripts/endgame.py`): steered Z V1-V3-V5 (or V1-V5),
  Lucifer killed with 3-4 Slayer hits under hold (+1,000,000), cure, steered Z up, home.

### Mechanics corrections and additions (with evidence)
- Time stop is no farm: `stp` costs 0 clock, but melee does nothing and no spell works while it runs
  (monster.py:1223, spell.py:843; fork trial: 16 swings at 4 princes, exp unchanged).
- Plain `vpr` at the altar without hold can end in "The demon prince drains you of your life energy" on the
  same action: level 100 -> 99 wipes everything above 339,999,999 exp (fork trial showed -4,378,000,001).
  Hold must be recast for every batch: any hit you land cuts hold to its last turn (51 stacked casts, hold 4915,
  were gone after one batch).
- Without the Eye the princes are not in `state["monsters"]`; names shown for them are random.
  Detect them by one swing per direction on a fork (+500,000 = prince).
- Wandering monsters (spirit naga, green urchin, xvart) come to the farm spot, take prince squares and hit;
  Slayer needs ~12 swings for them. With Cancel running their special attacks do nothing; HP comes back 1 a move.
- A resisted `sle` on Lucifer under stealth does not wake or move him (the "walks to you" lure did not happen).
  Lucifer hits landed far more often than 5.6% a swing at level 100, DEX 20 (3 hits in ~10 swings).
- From level 94 (wall-walk) a confused wall bump walks into the rock: only border bumps and casts burn draws.
  Bumps cost 1 draw (not 2) from about level 26.
- Unidentified scrolls and potions: read/quaff them on a fork to learn what they are, for free.
- A backward time warp read while confused adds 100 turns of confusion per mobul (30 -> 817).
- The shop's time warp (5,000 gold, 2 in stock) is worth 800 clock turns = ~590,000,000 exp at the farm rate.

### Tool advice
- `swarm/tools/forklab.py` (new, self-test `python3 swarm/tools/forklab.py test`): trials by `os.fork` of the
  live in-process game, about 5 ms a trial plus 1 ms a game turn, 4 in parallel; nothing is logged or rewound.
  `ForkLab(name).trials([keys, ...], view="brief"|"state"|"screen")`, `.keys()` plays for real.
  It made the ladder, the farm (8 + 24 trials a batch) and every risky step cheap. `r["over"]` is False right
  after a win: test `r["brief"].get("outcome")`.
- Only one process may hold a game. A background farm must be stopped (STOP file) before anything else opens it.
- Do the win on a copy of the game directory (log.jsonl, meta.json, home/) and keep the main game farming.
- Skills stop with `effect_ended` when stealth runs out without doing their job: check the level/position after.
- No kit, lab or engine file was changed by this leg.

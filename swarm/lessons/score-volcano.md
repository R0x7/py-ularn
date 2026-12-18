# score-volcano: lessons

## Leg 1

Result: verified wins, seed 14 Rogue d0, never in DL1-15: 340,799,624 at turn 569 (level 100 only), then
10,327,111,632 at turn 17,797, 23,852,594,428 at turn 39,447 (farm with `hld`), and the record
27,964,263,926 at turn 39,586 (main rewound to the farm start, farm without `hld` to turn 39,301; 9 rewinds).
Record file `swarm/records/score-volcano.json`; see the end of this section for the last state.

### What the score is made of (measured)
- Experience is added 1:1, is a Python int with no cap in play or on the scoreboard (10.3 billion verified).
- The whole gold/item part of this game is under 1,000,000. The "never in DL1-15" doubling is therefore worth
  less than 0.01% of the score. It costs nothing on this route, but it is not a reason to choose the route.
  The reason to stay in the volcano is that everything needed is there: throne, altar, Slayer, princes, cure.
- Level 100 = 340,000,000 exp. One demon prince = 500,000. The farm gives 2,000,000 per batch of 3.3 game turns
  (615,000 exp per game turn with `hld`, 726,000 without; 20 batches per wall-clock second): the whole clock
  from turn 924 to 39,300 is 23.5 billion with `hld` and about 27.9 billion without.

### Route that worked (numbers)
1. Opening picked by playing seeds 1-32 for 30 actions each (`scripts/try_seed.py`): seed 14 has on V1 a throne (19,15),
   altars (17,9) and (47,3), a chest and a book next to the shaft landing (39,8).
2. Rogue reads his stealth scroll in town, takes the shaft at turn ~1: chest 307,519 + book 137,727 sold in town.
   Pry the throne (4 prys made it dead without a gnome king: found by trying burner counts 0-7 on forks).
   A dead throne's sit: 4/101 level, 20/101 teleport (25% of V1 teleports end in town: free ride home at turn 203).
3. Town: lance of death, 2 confusion, 2 time warp, stealth, hold monsters, 200,000 left in the bank.
4. Lance under stealth: a miss does not wake a sleeper, a landed hit kills any non-demon: level 15 from V1 sleepers.
5. Both time warps steered to -8 mobuls while confused and stealthed: clock back to 0 and +1600 turns on every
   running effect. One confusion potion can run out during the search: quaff two and check effect_turns at the read.
6. Throne ladder with a scout fork (`scripts/ladder.py`, `scripts/steerlib.py`): level 15 to 100 in 500 game turns.
   Burner = confused wall bump (0 turns, 1 draw at level >= 30). From level 94 (wall-walk) a bump walks into the
   rock: burn at the edge row instead (step to row 16, bump off the map, step back).
   Level 94-99 perks last ~99,999 actions = ~50,000 turns under haste: stealth, haste, wall-walk, cancel, invisible.
7. New level to order (`scripts/newlevel.py "want1,want2"`): stand on the stairs of an unvisited level, try `>` on
   the scout, look with `enl` sweeps, burn one draw and retry. Slayer on V2 came on try 5, "altar + amulet of life
   preservation" on V3 on try 12. This is legal steering by trial and replaces all luck with items.
8. PRINCE FARM WITHOUT THE EYE (the line's question: yes, workable, and better than a one-open-neighbour altar):
   `vpr` on V3-V5 does not eat walls. With wall-walk stand INSIDE a wall square next to the altar that has exactly
   4 non-wall neighbours (here V3 (26,1): neighbours h, l, b, n). `hld`, then `vpr`: the 4 princes must be on those
   4 squares. One Slayer swing per square (swing again until exp rises by 500,000; Slayer kills a demon in one landed
   hit). Princes never act: held, and stealth keeps new ones asleep. 5,000 batches: no level drain, HP loss only
   from spell failures; `hel` when HP < 300. Script: `scripts/farm.py GAME BATCHES SECONDS TURN_LIMIT` (resumable).
   No Eye, no `mkw`, no altar with one neighbour needed. Level 100 knows every spell and regains SP fast enough.
9. Endgame from the farm (about 150 turns; the clock ends at 40,000): plain `Z` until V5, `alt` (moves the cure off
   Lucifer, who sleeps for ever under stealth), `enl` sweep walking inside walls (`scripts/sweep.py`), take the
   potion, `Z` until town, home. Done in a fork, so the main game stays at the farm.
10. `hld` in the batch is NOT needed: the new princes are asleep under stealth and a Slayer miss does not wake them.
   Without it (`NOHLD=1 farm.py ...`): 726,000 exp per turn against 615,000 (600 batches on a fork, no drain; the
   only HP loss is from spawned sleepers that wake when Slayer hits them: about 160 HP per 600 batches, `hel` covers it).
11. Time stop (`stp`) does not help as tried: with the stop running, `vpr` at the spot made no princes at all
   (about 70 batches, 0 exp, every swing walked into an empty square). `vpr` first and `stp` after it is untested.

### Mechanics corrections / additions (with evidence)
- `Z` (teleport at level >= 10): in the volcano the new level is the old one -1, 0, +1 or +2 (25% each, V5 is the
  floor, above V1 is town); in TOWN it only moves you inside town. So plain Z drifts DOWN: V3 to V5 took 2 presses,
  no steering needed. Up to town is a random walk against the drift: mean ~320 presses (160 turns under haste),
  seen 235 and 268. One early loop of 600 presses from V3 ended in town without ever reporting V5 (not explained).
- Wandering monsters do appear in town after ~900 turns there (a gnome blocked `town.go_home` with
  "monster_adjacent"): kill it and call go_home again.
- Slayer does not one-shot non-demons and a hit wakes them (two bronze dragons woke, 17 HP lost). Keep the lance
  for sleepers, Slayer for demons.
- The shaft landing on V1 did not vary as the dossier suggests: 8 burner variants gave only (45,8) and (61,10).
- Level drain at level 100 would wipe all exp above the level-99 mark: never fight an awake prince; the farm
  script stops on any level change (never happened).

### Tool advice
- A question waiting on your square (throne, altar, item) eats command keys silently: answer `i` first.
- Scripts are killed at about 5 minutes: write loops that resume from the game's state, run them under `timeout 285`.
- A fork copies the rewind count; a scout rewind at 70,000 keys costs ~30 s, so at farm depth steer as little as
  possible (Z only). Do the win in a fork and keep the main game alive: "fork from before the win" then costs nothing.
- `nav.walk` refuses while confused (read remove curse first). `act.read(g, "stealth")` fails on an unidentified
  scroll: pass the slot ("c)").
- No kit, lab or engine file was changed by this leg.

### State at the end of leg 1 and what would still raise the score
- Main game: alive at mark `farm-end`, turn 39,301, V3 (26,1), 27.96 billion exp. The win is in a fork and on record.
- The clock (40,000 turns) is the only limit; the rate is 726,000 exp per turn (2.75 turns per batch of 4 princes).
  To beat the record: rewind the main game to mark `farm-spot` (turn 924) and either gain turns (time warps steered to
  -8 = +800 turns = +580 million each, only cheap to steer while the log is short) or kills that cost no clock
  (time stop: see point 11) or fewer missed swings (Slayer enchanted at the altar, untested).
- The trip up by plain Z took 146, 146 and 285 turns: leave at least 600 turns after the farm.
- `Game.fork(name, at=)` takes an action number, not a mark name.

# SPEED playbook: win in the fewest game turns

Record: **3 turns** (Rambo, seed 155597545; `records/speed-4.json`, route in
its `how` field: Time Stop at turn 2, a deliberate failed cast at turn 2->3
lures Lucifer off the cure). Runner-up 4 (seed 63884086, `records/speed-5.json`).
Proven floor: **2 turns** (`floor/FLOOR.md`).
Everything since 17 turns comes from **Time Stop**: gtime does not move while
TIMESTOP > 0, so get `stp` as early as possible (lance kill for CL9+, a
dropped book read at once) and recast it at each boundary. Floor prompts at a
boundary are free (drink confusion or heroism, pick up the cure); confused wall
bumps re-roll `Z`; without confusion the Z count before each boundary is the
lever (a potion of heroism makes Rambo's recasts 74%, not 16%). To beat 3 you
need a stop at turn 2 and no failed cast after it (scan with
`labs/speed-5/h13/fast7.py`; the next steps are in `floor/FLOOR.md` and
`lessons/speed-4.md`).

The haste route below (36 turns) is how the record stood before Time Stop.

## Before Time Stop: 36 turns

The 36-turn record (Rambo, seed 21053; `records/speed-2.json` and
`records/speed-3.json`, two lines that found it independently). It is the
52-turn route below plus **haste**. Seed 21053's V1 also holds Dealer
McDope's pad, two squares from the kill, with a 1,500-gold pile on the way:

- `uk` (gold), `k` (onto the pad, turn 12), `c a <esc>`: buy the drug
  speed for 100 gold (0 turns).
- Step off, drop it (`dc`), spend one more turn on that square (`cmle` or
  `.`; the drop skips the floor question once), then `s` to snort it.
- Haste Self runs for 213 actions from turn 15: the clock moves only every
  second action, and monsters act only every second action.
- The 52-turn route's town and descent keys replay to the same squares
  under haste, at half the cost: V1 at turn 25, cure at turn 30. The climb
  was searched again: town at turn 34, home at 36.

Earlier: 52 (seed 21053 without haste), 56 (seed 4653), 68 and 70 (seed
178). How each was found is in `lessons/speed-2.md` and `lessons/speed-3.md`.

**Look for the pad.** V1 is the first level of index 4 or more that a
shaft-first route makes, so it gets the pad 25% of the time. V1 is dark: the
pad shows only from an adjacent square, so explore a throw-away fork
(`explore(until="dealer")`). Haste parity is a free lever: swapping `.` for a
`cmle` on a waiting turn changes which actions Lucifer acts on.

**Seeds win turns.** Before haste, every big gain came from a new seed, not a deeper
search on the old one: `labs/speed-2/scripts/lootscan.py` finds about one
useful book-kill seed per 15-20k scanned, and `town2.py` (the town in 3-5
minutes) is the filter to run on each hit. Judge a seed by its town, not by
its kill turn.
Time warp is not allowed on this goal (see the rulings in `README.md`).

## The route that holds the record

1. **Rambo, and one lance swing for character level 10.** The lance of
   death kills any non-demon it hits. A V1 dragon, worm or naga is worth
   4,000-25,000 experience, so one landed swing gives level 10-13 and with it
   the innate teleport `Z`. To-hit at level 1 is about 5.6%, so the seed is
   the steering wheel: play the opening of many seeds with a script (walk to
   the shaft, `c`, wait for a monster to come next to you, swing). About 2-3.5%
   of seeds get the kill; 27% die on landing.
2. **One volcano book pays for everything.** An unread V1 book sells for
   137,727-192,911 at the trading post. A monster's drop is placed on or
   beside *your* square, and the placement draws shift the stream: of four
   kill squares, two dropped the book.
3. **`Z` is a taxi in town.** In town it only moves you to a random town
   square, one turn each. Try 1-5 `Z`s on forks and walk the rest.
4. **Shopping** (DND store): hold monsters, potions of confusion (2 in stock),
   remove curse, cookies and anything else that makes a cheap burner. Drop
   surplus gold before the shaft (1 lb per 1,000; the slip costs 31-50 HP),
   or take the slip if HP allows.
5. **Descent by search.** A beam search over key strings (`Z`, a fizzled
   `cmle`, a cookie, a scroll) with each candidate tried on a fork
   (`swarm/tools/forklab.py`, 10-30 ms a trial) finds a route from the shaft
   to V5 that is never touched. No stealth needed.
6. **Lucifer.** Without stealth he steps one square towards you in the monster
   move after you land, through walls. Land inside his window (5 columns, 3
   rows, not adjacent) on a square from which the cure can be walked to once
   he has stepped off it; read hold monsters; walk; `t`.
7. **Climb under the same hold** (30 turns): quaff confusion, and steer every
   `Z` with confused wall bumps (1-2 draws, mostly no turn). V5 to town in 10
   turns. Read remove curse, walk home, `g`.

## Rules learned

- Walking and waiting draw no random numbers. A change early in the game that
  only moves when things happen (an earlier kill) keeps the rest of the keys
  valid, if the draws at that moment are the same.
- Plain `Z` in the volcano lands 1 level up to 2 down (25% each); V5 is the
  floor and above V1 is town.
- Rambo's `cmle` fizzles 5 times in 6: 1 turn, 2 draws, no direction asked.
  Do not queue a direction after it.
- A confused bump into a wall draws 1-2 numbers and usually costs no turn
  (about 60% free at level 13; from level ~26 always 1 draw).
- A monster next to the home, a shop or the shaft hides its question, held
  or not. Kill it first.
- A lance hit on anything ends hold monsters.
- The pure walk (no levelling, Rogue's stealth scroll) fails: V5's corridors
  are blocked by sleepers. A single scroll of pulverization on a sleeping
  purple worm also gives level 12 (`records/speed-walk.json`, 178 turns).

## Where the remaining turns are

From `labs/speed-teleport/NOTES.md`: the town trip (turns 20-35), the descent
(35-47) plus the cure (7), the climb (54-64) and the walk home (6). speed-2
cut the climb and walk to 54-68; a width-400 beam from the same cure state
found nothing better, so a new climb needs a new root (`Z` or `cmle` before
the quaff). Ideas not
yet played:

- A seed with the trading post, store, shaft and home close together.
- Skip the town trip: lure Lucifer 3+ squares off the cure, leave his window,
  `Z` back next to the cure on the far side (he needs 2 moves to return).
  One hit from him kills Rambo.
- Hybrid tokens (`Z`, bumps, `cmle`, cookies) in one beam for the descent and
  the climb; a confused walk that re-plans after a wrong step.

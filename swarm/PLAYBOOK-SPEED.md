# SPEED playbook: win in the fewest game turns

Record: **52 turns** (Rambo, seed 21053, 126 keys, `records/speed-2.json`):
the route below on a better seed. One swing kills a platinum dragon on V1 at
turn 8 with its book one step away; town by beam (21 turns); a confused
descent that tracks Lucifer across V5 landings, so hold and two steered
confused steps take the cure at turn 41; a confused climb lands 2 squares
from home at turn 49. Earlier: 56 (seed 4653), 68 and 70 (seed 178). How each
was found is in `lessons/speed-2.md`.

**Seeds win turns.** Every big gain came from a new seed, not a deeper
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

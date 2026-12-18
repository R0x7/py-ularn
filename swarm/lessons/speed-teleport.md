# Lessons of the line speed-teleport

## Leg 1

Result: verified win in 70 turns (seed 178, Rambo, 132 keys, score 176,169), record in
swarm/records/speed-teleport.json. Earlier wins of the same leg: 127, 82, 75, 73 turns. Key-by-key route and
the list of where the remaining turns are: labs/speed-teleport/NOTES.md.

The route (all of it is in labs/speed-teleport/scripts/):
1. **Rambo gets Z with one swing.** The lance of death kills any non-demon it hits; a V1 kill is worth
   4,000-25,000 exp = character level 10-13 at once (innate teleport `Z` from level 10). To-hit at level 1 is
   ~5.6% (10% on a bronze dragon), so the seed is the steering wheel: scan seeds by playing the opening with a
   policy script (scan2.py, 2.3 seeds/s on 4 cores). Of 1,800 seeds: 27% die on arrival on V1 (a monster is
   adjacent to the random landing square and acts first), ~3.5% get the kill, 3 came back to town with loot.
2. **One volcano book or chest is all the money a speed game needs.** The trading post paid 137,727 for an
   unread V1 book (confirmed in play). A policy "kill, step to a visible book/chest, t, Z until town" finds it.
3. **Z is a taxi in town**: 1 turn, random town square, no level change. Fork-try 1-5 Z's (and a fizzled cast
   between them to re-roll) and walk the rest: 31, 17 and 45 steps became 6, 3 and 6 turns.
4. **Unprotected descent by search.** A Z landing is safe ~70% of the time; a BFS over key strings (Z, fizzled
   cast, cookie, protection scroll), each tried by an os.fork of the live game (swarm/tools/forklab.py), finds
   a route shaft -> V5 that is never touched. No stealth and no hold needed on the way down.
5. **Lucifer by landing in his window.** Without stealth he takes one step towards you in the monster move
   that follows your landing (through walls). Land (by Z, found by the same BFS) on a square inside his window
   (|dx|<=5, |dy|<=3, not adjacent) from which the cure can be walked to with him one step off it; read hold
   monsters the same turn; walk; `t`. bfs.landing(map, square) computes the walk on the canned map; the map
   index is read in a trial by reading magic mapping (the real game does not read it). 6-10 good squares
   exist on most maps, 20-34 on maps 4, 10, 12, 19.
6. **Climb under the same hold** (30 turns): beam search over Z + burners, 14 turns from V5 to town.
7. A frozen/wandering town monster next to the home door hides the home question: kill it (lance) first.

Mechanics corrections and numbers (all seen in play):
- `Z` takes one turn; in town it re-rolls your square (never leaves town). Draws >= 4.
- Rambo has INT 3: `cmle` fizzles 5 times in 6 ("It didn't work!"), costs 1 turn, 1 spell point, 2 draws, and
  asks no direction. That makes it the cheapest unlimited burner Rambo has (15 spell points at level 13). Do NOT
  append a direction key: after a fizzle it is a step.
- Cookie = 1 draw, 1 turn. Hold read = 0 draws. Eating a slot that is already empty wastes a turn with no draw.
- Gold weighs 1 per 1,000: with 100k gold Rambo (STR 3, limit 54) slips in the shaft for 31-50. Either drop it
  (`d.100000<enter>`, 1 turn, bare square only) or take the slip if HP allows (HP 42 -> 8 in play); every
  later hit would have killed anyway.
- kit.town.buy when already standing on the store costs 2 turns (steps off and on). Raw keys cost 0:
  `g<space>...<esc>` from `swarm/tools/shop.py keys ...` (its spaces are page turns).
- A shaft/building question comes back by itself after every turn spent on the square: burners there are
  `i` + burner, then the answer; a second `i` makes the answer key a command.
- lure.py without --doors says 7 V5 maps have no hold solution; with a Z landing inside the window all 20 do
  (he walks into the wall, you walk round), though some walks are 25+ steps and need a door.
- Monsters frozen by hold still block the home/shop questions when adjacent.

Tool advice:
- forklab.py is the workhorse: 10-30 ms per trial, any key string. Wrap it in a BFS (scripts/bfs.py,
  v5search.py, climb.py) and let dead branches fall away; 500-wide beams of depth 10-15 run in 2-6 minutes.
  Run them with nohup and poll (a tool call is cut at 120 s).
- Never test `hp == x` across turns in a script that then plays for real: regeneration changes HP.

Added at the end of leg 1 (127 -> 70 turns):
- **Walking and waiting draw nothing, so the opening can be shortened without losing the rest.** The kill
  was moved from turn 28 to 21 to 19 and every later key (about 105 of them) replayed unchanged. Check the stream by
  replaying the old tail in a fork trial before searching anything again.
- **A kill's drop depends on where YOU stand** (the item is placed on your square or next to it, and the
  placement draws shift the stream): of four kill squares two dropped the book, two only 1,200 gold.
  The "book lying next to the landing" of the first write-up was the dragon's drop.
- **Confused wall bumps steer Z almost for free** (rng-determinism.md section 5; potion of confusion, 350 gold
  at the DND store, 22 turns): at level 13 about 60% of bumps cost no turn. `bump^n Z` for n = 0..12 gives 13
  different Z results for 0-3 turns. The climb V5 -> town fell from 13 turns to 10, and the search (scripts/
  zsearch.py up, width 80) took 9 minutes. Cost: 1 turn to quaff, and walking while confused fails half the
  time, so read remove curse (2,200 gold, 1 turn) before the walk home. On the way DOWN it did not pay in this
  leg: the confused walk to the cure broke (no wall to bump, monster on the path).
- A lance hit on anything ends hold monsters; do not walk into a monster under hold.
- The cure takes the first free pack letter (a cookie's old slot): never eat/quaff that letter afterwards.
- town.py (beam: Z/cmle strings + BFS walk + fixed shop keys) confirmed that the hand-made town leg
  (7 + 3 + 6 turns) is far ahead of every other option of that RNG stream (next best 24).
- Shell trap: `sh -c "while pgrep -f 'X'; do sleep; done; next"` waits for ever, because pgrep -f matches the
  sh command line itself.

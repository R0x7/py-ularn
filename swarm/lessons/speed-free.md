# Lessons of the line speed-free

## Leg 1

Result: no win yet. A Rambo game on seed 1536 (game `speed-free-b`) stands on the volcano shaft at
**turn 37** with 2 hold monsters, spell extension, 2 confusion and 2 instant healing bought
(speed-teleport's record game stood there at turn 88). Keys so far (8 actions):
`uuuuukkkcy` `btZZZ` `nuZZZbbbj` `gby<esc>` `bbjjjjj` `g  aagg cce<esc>` `ZZZZd.165000<enter>uuu`.

Route and numbers
- Seed choice in two filters, both by playing openings with keys only: (1) scan.py: walk to the shaft,
  `c`, wait for an adjacent monster, one lance swing: 2.2% of 6,000 seeds kill (129 seeds);
  (2) loot.py: of those, 5 show a book or chest on a square next to the kill (1536, 6116, 4653, 2414,
  2380). Seed 1536: kill at turn 9, book 1 step away, trading post 4 steps from a town landing.
- An unread V1 book sold for **192,911** gold here (137,727 in speed-teleport's game): the price varies
  with the book, both are far more than a speed game can spend.
- Town legs by beam search over {8 directions, Z}: V1 -> trading post in 9 turns (turn 22), store at 29,
  store -> shaft (29 squares) in 8 turns including the gold drop. Z in town is a taxi; 3-4 Z's then a
  3-step walk is typical. Walking 7 squares beat every taxi for the post -> store leg.
- Gold weight: drop the surplus (`d.165000<enter>`, 1 turn, on a bare square) before the shaft.

Mechanics corrections with evidence
- Confused movement into a wall is a free RNG burner: `if c[LEVEL] < rnd(30): dir = rund(9)`; when the
  final direction is a wall no turn passes but 1-2 draws are taken. Measured at level 12: about 60% of
  bumps are free with 3 walls around, 80% in a corridor. It re-rolls the next Z without spending a turn
  (seed 545: V1 -> V2 -> V4 -> V5 in turns 28-31 with 5 bumps). Town has no walls, only the map edge.
- The DND store stocks only 2 potions of confusion (350 each, 26-27 turns each) and 2 hold scrolls.
- The trading post refuses Rambo's lance (store.py:994), so the lance is no money.
- Rambo cannot afford to be hit below V1: a green dragon hit is 30-34 HP, a V3 hit took 49 from 42 HP.
  Instant healing (3700) does not buy a second chance on V3+.
- Gold from a lance kill: red dragon 800-1600 (seed 545: piles of 246, 800, 270 around the kill; seed
  1536: 1265). A green dragon (2,500 exp) or xvart (1,000) kill does not reach level 10.
- V5 without hold or stealth is not practical for a 36 HP Rambo: on map 13, ~400 teleport trials found
  no landing from which Lucifer could be parked; guardians ('.' squares) wake within 5 columns/3 rows.
  Only maps 6, 12, 13 are even feasible in the geometric model (scripts/v5plan.py).
- nav.umap cannot tell the twin maps 5/13 and 6/14 apart from a few squares; walk a few steps in a trial.

Tool advice
- swarm/tools/forklab.py trials (10-30 ms) beat daemon rewinds (300 ms) by an order of magnitude; my
  bumpsteer.py/hopsearch.py (daemon based) are obsolete. labs/speed-free/scripts/fl.py is a 60-line beam
  on forklab: `fl.py GAME beam LEVEL X,Y TOKENS DEPTH WIDTH MINHP`, env MUST=substring the keys must hold.
- Beam order matters: turn + 4 per level still to go + a penalty for the errand not yet done, random
  tie-break. Sorted by key string the same search found nothing in 7 plies; reordered it found town in 8.
- Never dedupe free bumps on (turn, level, x, y, hp): they differ only in the RNG. Use composite tokens
  "k bumps then Z" (descend.py `Z*5`) and dedupe on what the Z gives.
- A dead trial reports over=False with hp < 0 at a prompt: filter on hp and on input kind.
- Run searches longer than 100 s with nohup and poll a log file; do not pipe them to tail.

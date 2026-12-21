# Run 20261220-235519-s178

**Won, turn 70**

| | |
|---|---|
| Class | Rambo |
| Difficulty | 0 |
| Seed | 178 |
| Strategy | none given |
| Started | 2026-12-20T23:55:19+0000 |
| Actions | 15 |
| Progress | won (50.325) |
| Game score | 176169 |
| Deepest level | V5 |
| Character level | 13 |
| Time left | 399 mobuls |

## Hypotheses under test

_None given._

## Post-mortem

_Not written yet: the agent adds it with the `summarize_run` tool._

## What happened

Worked out from the event log.

- Route: H (turn 0) → V1 (turn 5) → H (turn 20) → V1 (turn 35) → V5 (turn 47) → H (turn 64)
- Character level: reached 13 at turn 19
- Lowest HP: 8 of 42 at turn 35 on level V1
- At the end: HP 10 of 42, AC 0, WC 20, 105727 gold, 0 in the bank
- Active effects at the end: Hold Monst
- Spells known: mle (magic missile)

### Run sheet

What the character was on first reaching each level, for setting one game beside another.

| First on | Turn | Char level | HP | AC | WC | Gold | Spells | Wearing and wielding |
|---|---|---|---|---|---|---|---|---|
| H | 0 | 1 | 1 | 0 | 20 | 0 | 1 | a lance of death |
| V1 | 5 | 1 | 1 | 0 | 20 | 0 | 1 | a lance of death |
| V5 | 47 | 13 | 42 | 0 | 20 | 105727 | 1 | a lance of death |


### Final inventory

- a)   a lance of death (weapon in hand)
- b)   a book
- e)   a fortune cookie
- f)   a magic potion of confusion
- h)   a magic scroll of spirit protection
- i)   a magic scroll of undead protection
- j)   a magic scroll of stealth
- k)   a magic scroll of stealth
- l)   a magic scroll of magic mapping
- m)   a magic scroll of hold monsters

### Last thoughts

- turn 5: speed-teleport record: 70 turns, score 176169.
Rambo: town start -> shaft in 5 steps; on V1 walk 7 steps to (28,3) (this wakes a platinum dragon), wait for it at (28,2), one lance swing kills it at turn 19 (first RNG draw of the level; CL 13 = innate Z); it drops a book under you; Z to town (turn 20).
Z-taxi to the trading post (book sold for 137,727), Z-taxi to the DND store (hold monsters, cookies, 2 potions of confusion, remove curse, burner scrolls), Z-taxi to the shaft; slip down it with the gold (HP 42 -> 8), V1 at turn 35.
Unprotected descent by Z + burners (fizzled casts, cookies) found by fork-trial BFS, landing on V5 (map 12) inside Lucifer's window at turn 47; he steps off the cure, read hold monsters, walk 6 steps, take the cure (turn 54).
Climb under the same hold: quaff confusion, then every Z is steered by confused wall bumps (1-2 RNG draws, mostly no turn; scripts/zsearch.py): V5 to town in 10 turns instead of 13 (turn 64).
Read remove curse (ends the confusion), walk 5 steps home, g (turn 70). Meta rewinds 1 in this game (back to the V1 mark after a trial descent); earlier games of the line: 1 rewind + forks. All steering by fork trials (swarm/tools/forklab.py), which the meta does not count.

### Final screen

```
---------------------------------------------------------------
                 U L A R N    S C O R E S
---------------------------------------------------------------
Score: 176169  Diff: 0  Level:  apprentice warlord  Char: Rambo
        Agent a winner

---------------------------------------------------------------
Press return to continue
```

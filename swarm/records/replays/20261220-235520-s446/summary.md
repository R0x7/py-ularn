# Run 20261220-235520-s446

**Won, turn 178**

| | |
|---|---|
| Class | Rogue |
| Difficulty | 0 |
| Seed | 446 |
| Strategy | none given |
| Started | 2026-12-20T23:55:20+0000 |
| Actions | 116 |
| Progress | won (50.3) |
| Game score | 47376 |
| Deepest level | V5 |
| Character level | 12 |
| Time left | 398 mobuls |

## Hypotheses under test

_None given._

## Post-mortem

_Not written yet: the agent adds it with the `summarize_run` tool._

## What happened

Worked out from the event log.

- Route: H (turn 0) → V1 (turn 2) → H (turn 38) → V1 (turn 79) → V2 (turn 87) → V3 (turn 127) → V5 (turn 153) → H (turn 166)
- Character level: reached 12 at turn 139
- At the end: HP 78 of 78, AC 0, WC 0, 27283 gold, 0 in the bank
- Active effects at the end: Stealth
- Spells known: mle (magic missile)

### Run sheet

What the character was on first reaching each level, for setting one game beside another.

| First on | Turn | Char level | HP | AC | WC | Gold | Spells | Wearing and wielding |
|---|---|---|---|---|---|---|---|---|
| H | 0 | 1 | 12 | 2 | 3 | 0 | 1 | leather armor, a dagger |
| V1 | 2 | 1 | 12 | 2 | 3 | 0 | 1 | leather armor, a dagger |
| V2 | 87 | 2 | 23 | 0 | 0 | 26933 | 1 | nothing |
| V3 | 127 | 2 | 23 | 0 | 0 | 27283 | 1 | nothing |
| V5 | 153 | 12 | 78 | 0 | 0 | 27283 | 1 | nothing |


### Final inventory

- a)   a magic scroll of hold monsters
- b)   a magic potion of confusion
- c)   a magic potion of confusion
- d)   a magic potion of instant healing
- e)   a magic potion of instant healing
- j)   a magic scroll of stealth
- l)   a magic scroll of hold monsters
- n)   a magic scroll of remove curse
- o)   a magic scroll of remove curse

### Last thoughts

- turn 2: speed-walk record: 178 turns, score 47376.
Rogue, seed 446, never in DL1-15, no time warp. Read the stealth scroll, shaft 2 steps from the start, V1 book at (23,3), shaft up: town at turn 38.
Trading post: book 137,727. Store: raise level, 2 teleport, 2 stealth, 2 hold, 3 remove curse, 2 confusion, 2 instant healing, aggravate. Dropped 70,000 gold (weight), shaft at turn 79.
V1 stairs (turn 87), V2 stairs (turn 127), V3: floor scroll of pulverization at (16,3), one ray kills a sleeping purple worm at (21,7): level 12, innate Z, 8 spell points (turn 139).
Z and missile casts as steering, chosen by fork trials: cmlel Z cmlel cmlel Z lands on V5 (map 19) next to the cure at turn 144.
Three steps away, aggravate (Lucifer steps off the cure), hold, walk between the frozen lair monsters, take the cure, remove curse: turn 153.
Beam search over Z / cmlel / teleport scroll / stealth read: V5 to town in 13 turns (turn 166), 12 steps to the home: won at turn 178.

### Final screen

```
---------------------------------------------------------------
                 U L A R N    S C O R E S
---------------------------------------------------------------
Score: 47376  Diff: 0  Level:     master mage      Char: Rogue
        Agent a winner

---------------------------------------------------------------
Press return to continue
```

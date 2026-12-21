# Run 20261220-235518-s77732926

**Won, turn 4**

| | |
|---|---|
| Class | Rambo |
| Difficulty | 0 |
| Seed | 77732926 |
| Strategy | none given |
| Started | 2026-12-20T23:55:18+0000 |
| Actions | 4 |
| Progress | won (50.25) |
| Game score | 43975 |
| Deepest level | V5 |
| Character level | 10 |
| Time left | 399 mobuls |

## Hypotheses under test

_None given._

## Post-mortem

_Not written yet: the agent adds it with the `summarize_run` tool._

## What happened

Worked out from the event log.

- Route: H (turn 0) → V3 (turn 4) → V5 (turn 4) → H (turn 4)
- Character level: reached 10 at turn 4
- Lowest HP: 1 of 29 at turn 4 on level V3
- At the end: HP 1 of 29, AC 0, WC 20, 0 gold, 0 in the bank
- Active effects at the end: Confused
- Spells known: mle (magic missile), stp (time stop)

### Run sheet

What the character was on first reaching each level, for setting one game beside another.

| First on | Turn | Char level | HP | AC | WC | Gold | Spells | Wearing and wielding |
|---|---|---|---|---|---|---|---|---|
| H | 0 | 1 | 1 | 0 | 20 | 0 | 1 | a lance of death |
| V3 | 4 | 10 | 29 | 0 | 20 | 0 | 2 | a lance of death |
| V5 | 4 | 10 | 29 | 0 | 20 | 0 | 2 | a lance of death |

- Spells learned: stp (time stop) by turn 4

### Final inventory

- a)   a lance of death (weapon in hand)

### Last thoughts

- turn 4: speed-4 record: 4 turns, score 43975.
hhclrlc: lance kill on V1 at t4 (CL10) with a book; r reads stp; cstp: Time Stop at t4 (speed-5 h10 family R tree, FOUND row 1 of labs/speed-5/h10/found_777.jsonl).
Under the stop ZZZ + walks and recasts (stopeval2 node) to V3 (49,15): at a boundary a spirit naga's blow CONFUSES you (HP 1, 0 turns); cstp works (TS 25, SP 4). V5 still unbuilt.
Confused hhhZhZZ builds V5 = canned map 6 (v5id.py); Z to (23,9). A random monster sat ON the cure (24,7) (dead-end pocket, one open neighbour (24,8)); two lures from (22,10) (bump offsets j*10, b*16 steer each cstp) move it (24,7)->(24,8)->(23,9).
Confused walk hkyhhhhk onto the cure (24,7) (TS 31); kkkk offset + stays; t takes it at the boundary (the monster steps next to you, no hit); cstp works (TS 32, SP 1).
Climb hhZZhZjZllZ (V5..V1 -> town (8,14), TS 25); jZZhhZZZZ + confused walk to home (52,3) (beam labs/speed-4/leg11/hw.py) with TS 5 left; 5 stays to the boundary, g: won at gtime 4 without a town recast.

### Final screen

```
---------------------------------------------------------------
                 U L A R N    S C O R E S
---------------------------------------------------------------
Score: 43975  Diff: 0  Level:        mage          Char: Rambo
        Agent a winner

---------------------------------------------------------------
Press return to continue
```

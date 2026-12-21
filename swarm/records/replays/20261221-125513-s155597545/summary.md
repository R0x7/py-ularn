# Run 20261221-125513-s155597545

**Won, turn 3**

| | |
|---|---|
| Class | Rambo |
| Difficulty | 0 |
| Seed | 155597545 |
| Strategy | none given |
| Started | 2026-12-21T12:55:13+0000 |
| Actions | 2 |
| Progress | won (50.325) |
| Game score | 64975 |
| Deepest level | V5 |
| Character level | 13 |
| Time left | 399 mobuls |

## Hypotheses under test

_None given._

## Post-mortem

_Not written yet: the agent adds it with the `summarize_run` tool._

## What happened

Worked out from the event log.

- Route: H (turn 0) → V1 (turn 2) → H (turn 3)
- Character level: reached 13 at turn 2
- Lowest HP: 8 of 35 at turn 2 on level V1
- At the end: HP 8 of 35, AC 0, WC 20, 0 gold, 0 in the bank
- Spells known: mle (magic missile), stp (time stop)

### Run sheet

What the character was on first reaching each level, for setting one game beside another.

| First on | Turn | Char level | HP | AC | WC | Gold | Spells | Wearing and wielding |
|---|---|---|---|---|---|---|---|---|
| H | 0 | 1 | 1 | 0 | 20 | 0 | 1 | a lance of death |
| V1 | 2 | 13 | 35 | 0 | 20 | 0 | 2 | a lance of death |

- Spells learned: stp (time stop) by turn 2

### Final inventory

- a)   a lance of death (weapon in hand)

### Last thoughts

- turn 2: speed-4 record: 3 turns, score 64975.
lcjrcstp: CL1 Rambo steps to the shaft (l), c down to V1, j: a platinum dragon walks in, r: lance kill (CL13), its book read at once gives stp; cstp: Time Stop at gtime 2 (TS 43, SP 15, HP 8).
Under the stop: Z chains + recasts at boundaries (each cast must work, 16%); a floor potion of healing walked to and drunk at the free prompt of a boundary (HP 35); town shaft boundaries (c = free V1 re-entry) for fresh rolls; V5 = canned map 12.
Lure from (13,9) in the west arm: a FAILED cast there (t2 -> t3) lets Lucifer step twice, (15,6)->(15,7)->(14,8) (lure 1 + lure 2); a working second cstp at t3 (GOAL3 row, TS 39).
Z chains to a landing in the east pocket, exact walk ykyhh onto the cure (15,6), stays, t takes it at the boundary, cstp works (t3, TS 40, SP 4, HP 8; labs/speed-4/leg15 cure97 node 9).
Climb (labs/speed-4/leg15/stage.py, best-first, upper levels first): V5 -> V3 (13,6) -> V3 (59,8) -> V2 (31,13) with three working recasts, then ZZZZ lands in town; walk lllnnnnn to home (32,11), stays to TS 0, g: won at gtime 3 with no town recast.

### Final screen

```
---------------------------------------------------------------
                 U L A R N    S C O R E S
---------------------------------------------------------------
Score: 64975  Diff: 0  Level:  apprentice warlord  Char: Rambo
        Agent a winner

---------------------------------------------------------------
Press return to continue
```

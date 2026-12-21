# Run 20261221-141617-s155597545

**Won, turn 2**

| | |
|---|---|
| Class | Rambo |
| Difficulty | 0 |
| Seed | 155597545 |
| Strategy | none given |
| Started | 2026-12-21T14:16:17+0000 |
| Actions | 2 |
| Progress | won (50.325) |
| Game score | 85274 |
| Deepest level | V5 |
| Character level | 13 |
| Time left | 399 mobuls |

## Hypotheses under test

_None given._

## Post-mortem

_Not written yet: the agent adds it with the `summarize_run` tool._

## What happened

Worked out from the event log.

- Route: H (turn 0) → V1 (turn 2) → H (turn 2)
- Character level: reached 13 at turn 2
- Lowest HP: 8 of 35 at turn 2 on level V1
- At the end: HP 8 of 35, AC 0, WC 20, 298 gold, 0 in the bank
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
- b)   Slayer

### Last thoughts

- turn 2: speed-4 record: 2 turns, score 85274.
lcjrcstp: CL1 Rambo, shaft, a platinum dragon walks in on V1, lance kill (CL13), its book read gives stp; cstp: Time Stop at gtime 2 (TS 43, SP 15, HP 8).
First V5 build steered to canned map 6: from the stop, walk jjnllllnjjjjnlll onto a floor item on V1 (22,13), stays, t at the free boundary prompt, cstp works (t2, TS 43); this node's Z7 lands on V5 first and builds map 6 (every earlier line went through node 4 = map 12).
Map 6, Lucifer invisible on the cure (24,7) (only open neighbour (24,8)): Z10 lands (27,11), walk ykkkkyhhbbbnl through doors to (22,9), boundary: Lucifer steps SW to (23,8) (lure 1, cast works); walk jbh to (20,11), boundary: he steps SW to (22,9) (lure 2, k=0, cast works).
Z1 lands (24,9), kk onto the cure (24,7), stays, t takes it at the boundary prompt (Lucifer steps next to you without a blow), cstp works (t2, TS 33, SP 11, HP 8).
Climb with labs/speed-4/leg15/stage.py (H goal, NEARHP 20, STEPAWAY, upper levels first): from the cure Z chains + working recasts at V4 (54,5), V3 (58,9), V2 (19,9); then a Z chain lands in town, walk jjjjjjj to home (32,11), g: won at gtime 2 = the FLOOR bound (8 working casts of 16% each, SP 15 -> 8, HP 8 throughout).

### Final screen

```
---------------------------------------------------------------
                 U L A R N    S C O R E S
---------------------------------------------------------------
Score: 85274  Diff: 0  Level:  apprentice warlord  Char: Rambo
        Agent a winner

---------------------------------------------------------------
Press return to continue
```

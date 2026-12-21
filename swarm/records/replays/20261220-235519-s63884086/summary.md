# Run 20261220-235519-s63884086

**Won, turn 4**

| | |
|---|---|
| Class | Rambo |
| Difficulty | 0 |
| Seed | 63884086 |
| Strategy | none given |
| Started | 2026-12-20T23:55:19+0000 |
| Actions | 6 |
| Progress | won (50.325) |
| Game score | 68975 |
| Deepest level | V5 |
| Character level | 13 |
| Time left | 399 mobuls |

## Hypotheses under test

_None given._

## Post-mortem

_Not written yet: the agent adds it with the `summarize_run` tool._

## What happened

Worked out from the event log.

- Route: H (turn 0) → V1 (turn 4) → V4 (turn 4) → V5 (turn 4) → H (turn 4)
- Character level: reached 13 at turn 4
- Lowest HP: 1 of 41 at turn 4 on level V4
- At the end: HP 1 of 41, AC 0, WC 20, 0 gold, 0 in the bank
- Active effects at the end: Heroism
- Spells known: mle (magic missile), stp (time stop)

### Run sheet

What the character was on first reaching each level, for setting one game beside another.

| First on | Turn | Char level | HP | AC | WC | Gold | Spells | Wearing and wielding |
|---|---|---|---|---|---|---|---|---|
| H | 0 | 1 | 1 | 0 | 20 | 0 | 1 | a lance of death |
| V1 | 4 | 13 | 41 | 0 | 20 | 0 | 2 | a lance of death |
| V4 | 4 | 13 | 41 | 0 | 20 | 0 | 2 | a lance of death |
| V5 | 4 | 13 | 41 | 0 | 20 | 0 | 2 | a lance of death |

- Spells learned: stp (time stop) by turn 4

### Final inventory

- a)   a lance of death (weapon in hand)

### Last thoughts

- turn 4: speed-5 record: 4 turns, score 68975.
jjc + u: lance kill of a red dragon on V1 (53,5) at t3 (CL12) on a book; i ignores it, k kills a purple worm (CL13), r reads stp at t4, cstp works: Time Stop at t4 (TS 40, SP 12, INT 3). (Seed from speed-4's bp5 scan; tree from its stopeval2 run, node 36 = se_638b node 22.)
Unconfused stop tree, every boundary + cstp free: ignore boundaries on V1/V4/V3, then a floor potion of HEROISM on V2 (4,11) drunk at a boundary (INT 3 -> 14: each recast now 22/23 x 14/18 = 74%), a boundary next to a green dragon leaves HP 1 (SP 7, TS 35); the next Z chain builds V5 at Z7 = canned map 13 with an empty cure pocket.
ZZZZZZZ to V5 (30,6), walk to (41,5); two plain lures there (stays + cstp) pull the invisible Lucifer off the cure (44,5) two squares west; walk j n l u k through the door (42,7) onto the cure; 31 stays, t takes it at the boundary, cstp works (TS 40, SP 4).
Climb with no confusion: the cure position's fixed Z chain reaches V2 (18,9) at Z5: boundary + cstp (TS 41, SP 3); ZZZZ lands in town (17,13): boundary + cstp (TS 38, SP 2). Under an unconfused stop each recast is one fixed roll; choices are only the Z count before each boundary (h11/climb.py, best-first).
Town: ZZ taxi to (48,5), walk uullllll onto home (56,3), 28 stays to the boundary, g: won at gtime 4 (verify: 4 turns, 6 actions, 0 rewinds).

### Final screen

```
---------------------------------------------------------------
                 U L A R N    S C O R E S
---------------------------------------------------------------
Score: 68975  Diff: 0  Level:  apprentice warlord  Char: Rambo
        Agent a winner

---------------------------------------------------------------
Press return to continue
```

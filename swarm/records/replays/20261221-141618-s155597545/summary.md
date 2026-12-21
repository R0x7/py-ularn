# Run 20261221-141618-s155597545

**Won, turn 2**

| | |
|---|---|
| Class | Rambo |
| Difficulty | 0 |
| Seed | 155597545 |
| Strategy | none given |
| Started | 2026-12-21T14:16:18+0000 |
| Actions | 1 |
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

- Route: H (turn 0)
- Character level: reached 13 at turn 2
- Lowest HP: 8 of 35 at turn 2 on level H
- At the end: HP 8 of 35, AC 0, WC 20, 0 gold, 0 in the bank
- Active effects at the end: Confused
- Spells known: mle (magic missile), stp (time stop)

### Final inventory

- a)   a lance of death (weapon in hand)

### Last thoughts

- turn 2: speed-5 record: 2 turns, score 64975.
lcjrcstp: CL1 Rambo steps to the shaft, c to V1, a platinum dragon walks in, r = lance kill (CL13), the dropped book read at once gives stp; cstp = Time Stop at gtime 2. Then Z chains + working recasts at t2, V2 (17,4) floor healing drunk at a boundary (HP 35).
Spirit naga boundary on V5 (35,6), outside the cure-room window: the naga confuses (Confused 15, HP 8); the cstp at that TS-0 boundary first failed, but CONFUSED wall bumps at TS 0 are free (blocked move: nomove, no regen, no movemonst) and re-roll it: 'lll' then cstp works at t2 (h16/cs0.py).
Confused steering under the stop (h16/cs16.py): wall-bump burns before Z steer each landing; lure 1 = land in the west arm (16,9), walk to (13,9), cast; lure 2 = cast again at (13,9) (Lucifer model (15,6)->(15,7)->(14,8)).
Cure: Z into the east pocket (18,7), multi-state confused walk onto (15,6), stays, t takes the potion at the boundary prompt, free TS-0 bumps + cstp works (t2, TS 35, SP 3).
Climb with no further cast: steered Zs V5 -> V4 -> V3 -> V2 -> V1 -> town (24,4) (burn fallback into unseen squares off V5), beam walk of confused moves to home (32,11) at TS 2, stays, g: won at gtime 2 (= FLOOR bound).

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

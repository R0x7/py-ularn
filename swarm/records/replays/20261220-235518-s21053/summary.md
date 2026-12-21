# Run 20261220-235518-s21053

**Won, turn 36**

| | |
|---|---|
| Class | Rambo |
| Difficulty | 0 |
| Seed | 21053 |
| Strategy | none given |
| Started | 2026-12-20T23:55:18+0000 |
| Actions | 7 |
| Progress | won (50.325) |
| Game score | 70932 |
| Deepest level | V5 |
| Character level | 13 |
| Time left | 399 mobuls |

## Hypotheses under test

_None given._

## Post-mortem

_Not written yet: the agent adds it with the `summarize_run` tool._

## What happened

Worked out from the event log.

- Route: H (turn 0) → V1 (turn 8) → V5 (turn 30) → H (turn 36)
- Character level: reached 13 at turn 8
- At the end: HP 35 of 35, AC 0, WC 20, 7 gold, 0 in the bank
- Active effects at the end: Hold Monst, Haste Self, Confused, Half Damage
- Spells known: mle (magic missile)

### Run sheet

What the character was on first reaching each level, for setting one game beside another.

| First on | Turn | Char level | HP | AC | WC | Gold | Spells | Wearing and wielding |
|---|---|---|---|---|---|---|---|---|
| H | 0 | 1 | 1 | 0 | 20 | 0 | 1 | a lance of death |
| V1 | 8 | 13 | 35 | 0 | 20 | 0 | 1 | a lance of death |
| V5 | 30 | 13 | 35 | 0 | 20 | 7 | 1 | a lance of death |


### Final inventory

- a)   a lance of death (weapon in hand)
- b)   a book
- c)   a fortune cookie
- d)   a fortune cookie
- e)   a fortune cookie
- g)   a magic potion of confusion
- h)   a magic scroll of spirit protection
- i)   a magic scroll of undead protection
- j)   a magic scroll of stealth
- k)   a magic scroll of stealth
- l)   a magic scroll of magic mapping
- n)   a magic scroll of hold monsters
- o)   a magic scroll of remove curse

### Last thoughts

- turn 8: speed-3 record: 36 turns, score 70932.
Seed 21053 (speed-2's record seed): uukkkkc.u kills a platinum dragon on V1 at t8; jt book t9.  V1 holds Dealer McDope's pad at (31,8), with 1500 gold at (31,10) on the way.
uk (gold) k (pad, t12) c a <esc> (buy speed, 0 turns), j (off the pad), dc (drop it), cmle (a burner that stays on the square), s (snort at the floor question): Haste Self 213 from t15; every later action costs half a turn.
Town hasted: cmlecmleZ lnnnn post sell; Z bb store (speed-2's list); Zbbbbbb d.107127<enter> j c: V1 (3,6) at t25.
Descent = speed-2's string with qf: qflZkkkkkZkkkkkkkZjjZ -> V5 map 12 (17,6) t29; with this haste parity Lucifer has stepped off the cure: rm b y t: cure t30.
Climb (zsearch up): kZlZjZjjjjZkkkkkkkkZyyyZjjZ -> town (10,10) t34; hhh still confused -> home prompt t36, g: won at 36.

### Final screen

```
---------------------------------------------------------------
                 U L A R N    S C O R E S
---------------------------------------------------------------
Score: 70932  Diff: 0  Level:  apprentice warlord  Char: Rambo
        Agent a winner

---------------------------------------------------------------
Press return to continue
```

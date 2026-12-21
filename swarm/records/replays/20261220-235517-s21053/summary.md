# Run 20261220-235517-s21053

**Won, turn 36**

| | |
|---|---|
| Class | Rambo |
| Difficulty | 0 |
| Seed | 21053 |
| Strategy | none given |
| Started | 2026-12-20T23:55:17+0000 |
| Actions | 9 |
| Progress | won (50.325) |
| Game score | 71891 |
| Deepest level | V5 |
| Character level | 13 |
| Time left | 399 mobuls |

## Hypotheses under test

_None given._

## Post-mortem

_Not written yet: the agent adds it with the `summarize_run` tool._

## What happened

Worked out from the event log.

- Route: H (turn 0) → V1 (turn 8) → H (turn 19) → V1 (turn 25) → V5 (turn 30) → H (turn 34)
- Character level: reached 13 at turn 8
- At the end: HP 35 of 35, AC 0, WC 20, 1407 gold, 0 in the bank
- Active effects at the end: Hold Monst, Haste Self
- Spells known: mle (magic missile)

### Run sheet

What the character was on first reaching each level, for setting one game beside another.

| First on | Turn | Char level | HP | AC | WC | Gold | Spells | Wearing and wielding |
|---|---|---|---|---|---|---|---|---|
| H | 0 | 1 | 1 | 0 | 20 | 0 | 1 | a lance of death |
| V1 | 8 | 13 | 35 | 0 | 20 | 0 | 1 | a lance of death |
| V5 | 30 | 13 | 35 | 0 | 20 | 1407 | 1 | a lance of death |


### Final inventory

- a)   a lance of death (weapon in hand)
- b)   a book
- c)   a fortune cookie
- d)   a fortune cookie
- e)   a fortune cookie
- f)   a magic potion of confusion
- h)   a magic scroll of spirit protection
- i)   a magic scroll of undead protection
- j)   a magic scroll of stealth
- k)   a magic scroll of stealth
- l)   a magic scroll of magic mapping
- n)   a magic scroll of hold monsters

### Last thoughts

- turn 8: speed-2 record: 36 turns, score 71891.
Seed 21053 as the old 52 record: uukkkk to the town shaft, c, wait, u: lance kills a platinum dragon on V1 at turn 8 (CL 13, innate Z); jt takes its book, t9.
HASTE: Dealer McDope's pad at (31,8), 2 squares from the kill, 1500 gold at (31,10) on the way: u (gold) k k (pad) c a <esc> (Killer Speed, 100 gold, no turn), h (off), dc (drop it), cmleh (one turn on the square: dropflag skips the prompt once), s (snort): Haste Self 213 actions from turn 15; the clock then moves every 2nd action.
Town = the 52 record's keys, which replay identically under haste: cmle cmle Z lnnnn gby = post t19; Z bb + shop = store t20; Z bbbbbb, drop gold, j, c = V1 (3,6) t25.
Descent = the 52 record's keys again: qg l Z kkkkk Z kkkkkkk Z jj Z rm b y t: cure t30.
Climb re-searched under haste (zs.py up 10 200, finish.py): k Z l Z j Z jjjj Z kkkkkkkk Z yyy Z jj Z = town (10,10) t34; ro hh = home prompt t36; g: won at 36.

### Final screen

```
---------------------------------------------------------------
                 U L A R N    S C O R E S
---------------------------------------------------------------
Score: 71891  Diff: 0  Level:  apprentice warlord  Char: Rambo
        Agent a winner

---------------------------------------------------------------
Press return to continue
```

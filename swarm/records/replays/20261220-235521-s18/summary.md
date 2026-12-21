# Run 20261220-235521-s18

**Won, turn 20391**

| | |
|---|---|
| Class | Rogue |
| Difficulty | 0 |
| Seed | 18 |
| Strategy | none given |
| Started | 2026-12-20T23:55:21+0000 |
| Actions | 8425 |
| Progress | won (51.5) |
| Game score | 14207115981 |
| Deepest level | 1 + V5 |
| Character level | 100 |
| Time left | 196 mobuls |

## Hypotheses under test

_None given._

## Post-mortem

_Not written yet: the agent adds it with the `summarize_run` tool._

## What happened

Worked out from the event log.

- Route: H (turn 0) → 1 (turn 26) → H (turn 321) → 1 (turn 380) → H (turn 317) → V1 (turn 326) → V3 (turn 20333) → V5 (turn 20335) → V4 (turn 20364) → V3 (turn 20366) → V2 (turn 20367) → V1 (turn 20369) → H (turn 20369)
- Character level: reached 100 at turn 302
- Lowest HP: 426 of 529 at turn 13393 on level V1
- At the end: HP 529 of 529, AC 2, WC 30, 204 gold, 0 in the bank
- Active effects at the end: Stealth, Spirit Pro, Hold Monst, Fire Resit, Haste Self, Cancel, Invisible, Wall-Walk
- Spells known: pro (protection), mle (magic missile), dex (dexterity), sle (sleep), chm (charm monster), ssp (sonic spear), web (web), str (strength), enl (enlightenment), hel (healing), cbl (cure blindness), cre (create monster), pha (phantasmal forces), inv (invisibility), bal (fireball), cld (cold), ply (polymorph), can (cancellation), has (haste self), ckl (cloud kill), vpr (vaporize rock), dry (dehydration), lit (lightning), drl (drain life), glo (invulnerability), flo (flood), fgr (finger of death), sca (scare monster), hld (hold monster), stp (time stop), tel (teleport away), mfi (magic fire), mkw (make a wall), sph (sphere of annihilation), gen (genocide), sum (summon demon), wtw (walk through walls), alt (alter reality)

### Run sheet

What the character was on first reaching each level, for setting one game beside another.

| First on | Turn | Char level | HP | AC | WC | Gold | Spells | Wearing and wielding |
|---|---|---|---|---|---|---|---|---|
| H | 0 | 1 | 12 | 2 | 3 | 0 | 1 | leather armor, a dagger |
| 1 | 26 | 1 | 12 | 2 | 3 | 0 | 1 | leather armor, a dagger |
| V1 | 326 | 100 | 529 | 2 | 3 | 204 | 39 | leather armor, a dagger |
| V3 | 20333 | 100 | 529 | 2 | 30 | 204 | 38 | leather armor, Slayer |
| V5 | 20335 | 100 | 529 | 2 | 30 | 204 | 38 | leather armor, Slayer |
| V4 | 20364 | 100 | 529 | 2 | 30 | 204 | 38 | leather armor, Slayer |
| V2 | 20367 | 100 | 529 | 2 | 30 | 204 | 38 | leather armor, Slayer |

- Bought: turn 351: 2 × potion of confusion (700 gold)
- Spells learned: pro (protection) by turn 317; dex (dexterity) by turn 317; sle (sleep) by turn 317; chm (charm monster) by turn 317; ssp (sonic spear) by turn 317; web (web) by turn 317; str (strength) by turn 317; enl (enlightenment) by turn 317; hel (healing) by turn 317; cbl (cure blindness) by turn 317; cre (create monster) by turn 317; pha (phantasmal forces) by turn 317; inv (invisibility) by turn 317; bal (fireball) by turn 317; cld (cold) by turn 317; ply (polymorph) by turn 317; can (cancellation) by turn 317; has (haste self) by turn 317; ckl (cloud kill) by turn 317; vpr (vaporize rock) by turn 317; dry (dehydration) by turn 317; lit (lightning) by turn 317; drl (drain life) by turn 317; glo (invulnerability) by turn 317; flo (flood) by turn 317; fgr (finger of death) by turn 317; sca (scare monster) by turn 317; hld (hold monster) by turn 317; stp (time stop) by turn 317; tel (teleport away) by turn 317; mfi (magic fire) by turn 317; mkw (make a wall) by turn 317; sph (sphere of annihilation) by turn 317; gen (genocide) by turn 317; sum (summon demon) by turn 317; wtw (walk through walls) by turn 317; alt (alter reality) by turn 317; per (permanence) by turn 317
- The cure was in the pack by turn 20360, on level V5.
- After that: V4 (turn 20364) → V3 (turn 20366) → V2 (turn 20367) → V1 (turn 20369) → H (turn 20369)

### Final inventory

- a)   leather armor (being worn)
- b)   a dagger
- c)   Slayer (weapon in hand)
- d)   a magic scroll of create monster
- f)   a magic potion of gold detection
- g)   a magic scroll of teleportation
- h)   a magic potion of confusion

### Last thoughts

- turn 1: score-free record: 20391 turns, score 14207115981.
DL1 dead throne in a dead end (seed 18): pry, sell the emerald, 2 confusion potions; a time warp scroll found on DL1.
Confused on the throne: time warp steered to -8 mobuls (confusion +800), then the throne ladder by fork trials: level 100 at clock turn 302.
42 free border bumps in town steer V1 so that Slayer and an altar lie 4 squares from the landing; per makes the level-94..99 perks last.
Prince farm next to the altar (hld, vpr = 4 sleeping demon princes, 4 Slayer swings; 2M exp per 2.75 clock turns), every batch tried on a fork first: about 6733 batches.
Z-teleports steered V1-V3-V5, Lucifer killed with Slayer under hold (haste parity), cure taken, Z-teleports back to town, home.

### Final screen

```
---------------------------------------------------------------
                 U L A R N    S C O R E S
---------------------------------------------------------------
Score: 14207115981  Diff: 0  Level:     The Creator      Char: Rogue
        Agent a winner

---------------------------------------------------------------
Press return to continue
```

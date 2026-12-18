# Ladder playthrough summary (2026-12-12 to 2026-12-13)

Goal: win pyularn at rising difficulty, five concurrent Rogue games per batch
on fresh seeds. Move up a level after a batch with a win; replay the level
otherwise. Each game was played by its own agent through `tools/ugame.py`,
following `STRATEGY.md`. No cheating:
- no edits to `pyularn/`;
- no wizard mode, save-scumming or seed replays;
- reading the source and the Umaps data files was allowed.

Every outcome below was checked in `runs/dK/<run>/meta.json`.

## Result

The ladder was beaten through **difficulty 10** and stopped, at the user's
request, after the first difficulty-11 batch (0 of 5). The server's maximum
difficulty is 100.

| Difficulty | Games | Wins | Winning seeds (score) |
|---|---|---|---|
| 0 | 5 | 1 | 2001 |
| 1 | 5 | 2 | 3003, 3005 |
| 2 | 5 | 1 | 4001 |
| 3 | 5 | 1 | 5004 |
| 4 | 5 | 1 | 6002 |
| 5 | 25 | 1 | 7042 |
| 6 | 10 | 1 | 8012 |
| 7 | 5 | 2 | 9001, 9003 (2,928,585, the best score) |
| 8 | 15 | 2 | 10011 (2,376,706), 10013 (1,287,457) |
| 9 | 20 | 1 | 11019 (1,240,665) |
| 10 | 20 | 2 | 12018 (944,712), 12019 (2,457,632) |
| 11 | 5 | 0 | best: 13001 died on V5 (500,011) |
| **Total** | **125** | **15** | |

## How the game was won, at every difficulty

1. **Opening (DL1, CL1).** Read the Rogue's stealth scroll at once and loot
   DL1 near the arrival square. Sell gems and found items for chain mail and a
   shield. Level up to CL5-6 in a *lemming fortress*: a pocket that only
   lemmings can reach, where you farm XP from them with no risk. Kill slow
   hobgoblins with turn-parity magic missiles (`tools/d10h5_slowcast.py`).
   This phase killed about half of all games from d5 up.
2. **Altar engine.** At an altar, gifts of max(50, gold ÷ 10) raise an item's
   plus. Pump an item (store chest, sunsword, Vorpal, amulet), sell it near the
   ~600k price cap, and repeat. This buys the lance of death, rings, armour
   (AC 30-45), College courses and the volcano kit.
3. **Levels on V1.** Under stealth and heroism, kill sleeping lair monsters
   with the lance, or with `sle` (sleep) while the lance is wielded, which
   cannot miss. This took winners from about CL8 to CL15-19 in under 100 turns.
4. **Volcano.**
   - Read every store stealth scroll and carry 3 hold scrolls.
   - Map V2-V4 and find their up stairs on the way down.
   - Open volcano doors with `mle` rather than by hand.
   - Mark Lucifer (`web`, `sle`, `pha` or aggravate), let him step off the
     cure, then hold + extension, probe the square and take the cure.
   - Climb by the pre-walked route, Z or teleport. Slayer + `per`
     (permanence) were decisive when found.

## Most important facts found (all in `STRATEGY.md`)

- Monster damage is capped at 127 from about d7 up, so a demon prince's blow
  (127 + rnd(127) + level − AC) does not grow past d7. Monster HP keeps
  growing. The volcano is decided by never touching an awake prince, not by
  HP.
- At d10+ every monster pathfinds to you (smart movement), and only monsters
  within ±5 columns / ±3 rows of you move outside stealth.
- Monsters never follow you between levels; an old rule saying lemmings
  follow you to town was wrong and was corrected.
- `^` never shows hidden trap doors. A wand of wonder in the pack protects
  from trap doors and pits.
- The store stocks exactly 2 hold scrolls at every difficulty.

## Tooling left for later agents

- **Bridge guards in `tools/ugame.py`.** It now refuses:
  - acting after an HP drop;
  - multi-key moves near monsters;
  - opening doors at 20 HP or less;
  - unknown scrolls and potions outside town;
  - resting in the volcano without hold or stealth;
  - resting beside a monster;
  - low-HP bump attacks;
  - `take_stairs` while standing on stairs;
  - taking the cure before V5's up stairs are known;
  - walking onto the V5 bottom.
  It also locks walking skills after an unseen-monster sign.
- **About 60 agent tools in `tools/`**, among them lemming farming, slow-monster
  casting, safe walkers, altar-pump supervisors, the V1 `sle` sweeper and the
  canned-map explorer that avoids princes. Agent tools were committed after a
  compile check; most were exercised only by the agents that wrote them.
- **`POSTMORTEMS.md`**: one section per batch, with a row per game.

## What would come next

d11 needs the d10 plan plus:
- a reliable way through CL1-6 when no lemmings or altar turn up (13004 never
  found an altar);
- enough stealth turns for an unmapped random V3 (13001).

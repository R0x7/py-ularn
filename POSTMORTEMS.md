# Ladder post-mortems

One section per batch of five concurrent games (Rogue, fresh seeds), newest
last. Each game was played by a separate agent through `tools/ugame.py`
following `STRATEGY.md`; recordings are in `runs/dK/` (not committed).
Rules learned here are folded into `STRATEGY.md`.

| Difficulty | Batch | Seeds | Wins |
|---|---|---|---|
| 0 | 1 | 2001-2005 | 1 (2001) |
| 1 | 1 | 3001-3005 | 2 (3003, 3005) |
| 2 | 1 | 4001-4005 | 1 (4001) |
| 3 | 1 | 5001-5005 | 1 (5004) |
| 4 | 1 | 6001-6005 | 1 (6002) |
| 5 | 1 | 7001-7005 | 0 |
| 5 | 2 | 7011-7015 | 0 |
| 5 | 3 | 7021-7025 | 0 |
| 5 | 4 | 7031-7035 | 0 |
| 5 | 5 | 7041-7045 | 1 (7042) |
| 6 | 1 | 8001-8005 | 0 |
| 6 | 2 | 8011-8015 | 1 (8012) |
| 7 | 1 | 9001-9005 | 2 (9001, 9003) |
| 8 | 1 | 10001-10005 | 0 (10005 died holding the cure on V4) |
| 8 | 2 | 10006-10010 | 0 |
| 8 | 3 | 10011-10015 | 2 (10011, 10013) |
| 9 | 1 | 11001-11005 | 0 |
| 9 | 2 | 11006-11010 | 0 (11008 died holding the cure on V2) |
| 9 | 3 | 11011-11015 | 0 (11012 died holding the cure on V5) |
| 9 | 4 | 11016-11020 | 1 (11019) |
| 10 | 1 | 12001-12005 | 0 (12005 reached V5) |
| 10 | 2 | 12006-12010 | 0 |
| 10 | 3 | 12011-12015 | 0 (12011 died on V1 holding the cure) |
| 10 | 4 | 12016-12020 | 2 (12018, 12019) |
| 11 | 1 | 13001-13005 | 0 (13001 reached V5) — ladder stopped here |

## Difficulty 0, batch 1 (seeds 2001-2005): 1 win

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 2001 | **won** | 9,646 | V5, home | 19 | Lamp genie gave `per`; DL3 altars pumped a sunsword to +23 (~580k); `umatch.py` found the cure; hold made permanent with `per` for the climb; a teleport out of a held-monster corridor plug on V2 landed on V1. |
| 2002 | died | 334 | DL1 | 1 | `explore` opened a trapped door on a canned level: electric shock rnd(20) from 12 HP. |
| 2004 | died | 559 | DL3 | 1 | Teleport trap DL1 → DL3; a fizzled missile turned the queued direction key into a melee swing; a quasit finished it. |
| 2005 | died | 6,158 | V2 | 18 | 384k from the altar, V1 lairs CL7 → 18. On V2 its own explore loop ignored two `blocked` results (a sleeping invisible prince) and woke it. |
| 2003 | died | 8,115 | V2 | 19 | Sunsword +11 sold for 414k, Slayer killed a V1 prince. On V2 the script printed "You missed the demon prince" and explored again, lance wielded; dead in 2 turns with hold, healing and teleports unused. |

What changed for the next batch:
- `ugame.py` now **locks** the walking skills after any unseen-monster sign, and `cast` never sends an unasked direction. Both killers of this batch's late games are now enforced by the tool, not left to the agent's discipline.
- New `tools/ustep.py` (BFS + careful walk), `umatch.py` (canned map / cure finder), `altar_engine.py`, `lance_sweep.py`.
- STRATEGY.md: trapped doors, brass lamp, Rogue's stealth scroll, Slayer on V2+, altar-prompt keys, rust on +0 gear, the permanent-hold climb.

## Difficulty 1, batch 1 (seeds 3001-3005): 2 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 3005 | **won** | 7,246 | home | 20 | DL1 altar, 434k; stealth + 3 time warps = 2,083 turns; Slayer killed 4 sleeping princes; vpr opened the statue-blocked V1 shaft-up; Lucifer lured by waiting outside his window until stealth ended. |
| 3003 | **won** | 10,531 | home | 17 | Two DL1 altars, ~720k, AC 55; lamp gave `per`; `per` on hold at V5 froze everything; led two sleeping princes round with planned loops (they walk through walls, deterministic steps). |
| 3001 | died | 9,163 | V1 | 17 | Lance sweep drifted far from the V1 shaft-up; stealth ran out; prince, one turn. |
| 3004 | died | 13,745 | V4 | 17 | **Held the cure.** Its explore/fight loop lanced a held dragon, ending the hold; a prince did 132 in one turn. |
| 3002 | stopped | 8,952 | V5 | 20 | 3 squares from the cure when the bridge daemon died (a killed client script). A no-op `s` wait loop had spun for 12 minutes. |

What changed for the next batch:
- `ugame.py`: refuses fight/explore under hold and every walking skill with the cure in the volcano; the daemon survives clients that hang up; demon-message locks fire only on new lines.
- `ustep.py`: `--canned N` routing and `slay`; statues are walkable. New `vgoto.py`, `vexplore.py`, `lance_dive.py` from agents.
- STRATEGY.md: V1 princes and stealth budget, Lucifer method D, hold-break rules, bottomless V5 pits, the wait key, shop-square keys, d1 altar numbers.

## Difficulty 2, batch 1 (seeds 4001-4005): 1 win

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 4001 | **won** | 9,927 | home | 16 | DL3 altar ~420k; lamp `per`; books gave wtw and globe; waited out stealth by Lucifer, hold, probed with `sle`, took the cure; `glo`+`wtw`+heroism then `per` made all permanent; wall-walked and pressed Z 102 times V4 → V2. |
| 4002 | died | 2,471 | DL1 | 5 | Fought on the altar square; the returning prompt took a `d`: desecration, assassin bug, no healing bought. |
| 4004 | died | 5,350 | V2 | 16 | Arrived beside a sleeping prince; opened the only other exit, a door: trap-6 Aggravate; stayed lancing in the doorway; second prince, 127 in one blow. |
| 4003 | died | 9,493 | V2 | 17 | Bumped a prince by the only V1 down stairs; a lair detour ate stealth; life protection revived it once; the prince followed it down the stairs. |
| 4005 | died | 8,949 | V5 | 17 | V5 map 1 spiral routes need pit crossings; dropped plate to cross (AC 45 → 24); stealth lapsed a few turns; a prince did 194 at the stairs. |

What changed for the next batch:
- `ugame.py` refuses any non-`p` answer to an altar prompt. New `tools/wallwalk.py` and `tools/zclimb.py` (permanent wtw + hold climb); `ustep.py --through`; `VGOTO_MIN_HP`.
- STRATEGY.md: the globe/wtw/heroism/`per` endgame and Z climb, V1 stairs first, never let stealth lapse, Aggravate = leave at once, blast volcano doors, stairs are no escape from an awake prince, pit-fall formula and the DEX ring, never fight on an altar, d2 altar and store numbers.

## Difficulty 3, batch 1 (seeds 5001-5005): 1 win

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 5004 | **won** | 12,537 | home | 19 | DL2 altar: Bessman's hammer +9 (314k) and sunsword +12 (580k); V1 lairs to CL16, amulet of life preservation and Slayer; prince killed on V3; V5 map 17 cure next to the stairs; Lucifer marked with `sle`, two holds; V4 express elevator straight to town. |
| 5005 | died | 323 | DL1 | 1 | `ugame_auto.py` meleed a jackal (1 hit in 5); explored at 10/12 HP; missile fizzled; retreat into a dead end. |
| 5003 | died | 1,690 | DL1 | 3 | Carried 444 gold with AC 2 and no healing; script explored on after a missile fizzle with a jackal adjacent. |
| 5001 | died | 6,442 | town | 7 | Farmed lemmings in town for 5,000 turns; wanderers built up; spent the last SP; cornered by its own lemmings. |
| 5002 | died | 24,345 | DL4 | 8 | Corridor lemming farm filled DL1 (12k turns lost); no altar DL1-4; thieves and rust; an assassin bug at AC 4. |

What changed for the next batch:
- `ugame_auto.py` fights only lemmings at d3+ and stops at 70% HP; `vexplore.py` swaps lance and Slayer.
- STRATEGY.md: a d3+ opening (no melee but lemmings, full HP and SP before exploring, fizzle handling, town is not a camp, no corridor farms, DL4 gate), Lucifer method E, the volcano up elevator, Slayer vs non-demons.

## Difficulty 4, batch 1 (seeds 6001-6005): 1 win

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 6002 | **won** | 14,234 | home | 17 | Two DL1 altars, sunsword +12; V1 lairs and chest; pits to V5 map 16; a missile did not mark Lucifer (two holds wasted), polymorph did; led him away, teleported, took the cure unheld; stairs, a pit crossed light, a V2 teleport trap to V1, the shaft home. |
| 6004 | died | 24,422 | V2 | 16 | **Held the cure.** Amulet of invisibility +34 sold for 617k; Slayer killed a V3 prince; Z from V3 to V5; method D on map 7. Passed inside Lucifer's box leaving (drained 2 levels); on V2 `vexplore` kept exploring after stealth ran out with a stealth scroll unread. |
| 6001 | died | 14,730 | V2 | 16 | Vorpal Blade +11 sold for 657k; walked `travel_to ignore_monsters` on V2 after stealth ended: a prince did 176 in ~3 steps. |
| 6003 | died | 4,362 | DL1 | 6 | Never bought armour (AC 2); explored with ignore_monsters into three hobgoblins and a jackal, hemmed in by its own lemmings. |
| 6005 | died | 781 | DL1 | 1 | A kobold at AC 2: missile fizzled, melee misses, fled into a dead-end room. |

What changed for the next batch:
- `ugame.py` refuses volcano walking skills when stealth is under 40 turns, and `ignore_monsters` walks in the volcano without stealth (both d4 volcano deaths). `vexplore.py` stops at low stealth; new `lemwalk.py`.
- STRATEGY.md: the d4 opening (armour first, wall-gap farm, rest behind pits), a reflected missile does not mark Lucifer, method F, the exit from the cure square, the amulet past +9.

## Difficulty 5, batch 1 (seeds 7001-7005): no win

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 7001 | died | 17,390 | V4 | 17 | Two DL1 altars, ~650k, `per` on stealth; a frontier step onto unvisited V4 floor bumped a sleeping prince: 235 in one turn at 73 HP. |
| 7002 | died | 15,448 | V4 | 17 | DL1 altar, AC 35, sunsword +15; lanced DL2-8 and V1; four lucky misses on sleeping princes, the fifth bump hit; one turn from 62 HP. |
| 7004 | stopped | 25,786 | DL4 | 7 | Lemming plague from melee, a low altar gift, rust, thieves; too weak and too late to reach V5. |
| 7005 | died | 4,901 | DL1 | 6 | Sat at AC 2 on 227 gold for 4,500 turns; a kobold among its own lemmings. |
| 7003 | died | 85 | DL1 | 1 | `explore` opened a trapped door on a canned DL1: 18 from 12 HP. |

What changed for the replay:
- `ugame.py` refuses door-opening skills at HP ≤ 20 in the dungeon (`doors_ok` to override). New `cwalk.py` (canned levels without doors); `lemwalk.py` stops on any HP loss.
- STRATEGY.md: at d5+, never step onto unvisited volcano floor (wall-walk, pits, Z, or probe with `sle`/`web`); no lemming melee at low to-hit; sell chests early; the orb of enlightenment does not show demons (only the Eye of Larn).
- The agent prompt opens with the first-5,000-turns rules.

## Difficulty 5, batch 2 (seeds 7011-7015): no win

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 7013 | died | 11,065 | V4 | 15 | Held the cure. DL1 altar engine (sunsword +13 sold for 580k), lance, CL16. On V5 Lucifer was lured off the cure with `drl` plus a one-turn hold lapse. Both teleports left it on V5; a canned door gave Aggravate; it was boxed in on V4 six squares from the stairs; a prince killed it. Broke the floor rule (it had no `sle`, `web` or `wtw`). |
| 7012 | ended (stranded) | 15,460 | V3 | 10 | AC 28, lance, 441k banked. It knew no `sle`, `web` or `wtw`, so the floor rule left no legal move on V1. A teleport scroll sent it to V3, from where no teleport reaches town. The permission check refused both the walk and `end_game`; the user later had it ended as a loss. |
| 7011 | died | 2,933 | DL4 | 3 | AC 8 by T1000 (diamond and scarab sold), then two unknown teleport traps in a row (DL1 to DL3 to DL4). A rust monster took AC 8 to 1. |
| 7015 | died | 2,417 | DL3 | 2 | A teleport trap on a sealed canned DL1 (the only exit) sent it to DL3 at CL1; two zombies sandwiched it in the map-1 spiral. |
| 7014 | died | 778 | DL1 | 1 | Dark canned DL1 at 0 SP with lemmings trailing; a jackal. |

What changed for the next batch:
- STRATEGY.md:
  - Stay on DL1 until CL5+ / AC 8+.
  - The DL1 entrance is a safe firing spot (monsters do not follow you off a level).
  - Teleport-trap and volcano-teleport odds.
  - The melee to-hit formula; zombie and rust-monster numbers.
  - **Learn `sle`, `web` or `wtw` before the volcano**: read every DL1-3 book, and buy the store book, which is level 2 (1 in 4 for `sle` or `web`).
  - Find the V5 up stairs before taking the cure; carry 4+ teleports.
  - The `drl` Lucifer lure.
- The agent prompt forbids overwriting another agent's tool.
- New tools: `cexplore.py`, `dexplore.py`, `lemfarm.py`, `holdwalk.py`.

## Difficulty 5, batch 3 (seeds 7021-7025): no win

Every game died at CL1-7 on DL1 or in town. The early game at d5 is now the wall: a CL1 Rogue has 12 HP, 1 SP, about a 50% fizzle rate, and a 5-10% melee to-hit.

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 7022 | died | 12,203 | town | 7 | Town overrun by about 70 lemmings by T600 (the plague came up with its own flights from DL1). The gem was never sold: lemmings blocked the bank. A lemming "fortress" (all 8 neighbours lemmings) farmed it safely to CL7. It died sending seven fixed `n` keys into a hobgoblin pack. |
| 7021 | died | 5,160 | town | 1 | Camped on the DL1 entrance for about 6,000 turns per the new rule and saw two monsters (monsters outside their window never move). Town wanderers built up; a fixed-string flee stepped next to a hobgoblin. |
| 7025 | died | 1,170 | DL1 | 1 | A jackal caught it 3 squares from the entrance after a fizzle; lemmings sat on the escape squares. |
| 7024 | died | 534 | DL1 | 1 | Had chain mail (AC 6, DL1 blows 0). A wait loop that never checked HP stood on a hidden arrow trap. |
| 7023 | died | 90 | DL1 | 1 | Explored 23 squares from the entrance on a dark level; one fizzle, a jackal. |

What changed for the next batch:
- `ugame.py` refuses a send_keys of 2+ movement keys while a non-lemming is within 5 squares (`multi_ok` to override). Two of these deaths came from fixed key strings.
- `dexplore.py` stays within 6 squares of its start at CL1-2 (`--radius`) and walks through open doors. New `retreat.py`: one key per call, never ending a step next to a non-lemming.
- STRATEGY.md:
  - The entrance is a retreat point, not a camp.
  - Sell the first gems and buy chain mail before T500, before any lemming reaches town.
  - Never climb to town with a lemming adjacent.
  - Wait loops must check HP after each call.
  - The lemming-fortress XP farm.

## Difficulty 5, batch 4 (seeds 7031-7035): no win

Three games got through the early game this time: the altar engine reached 600k-1.2M, and they had the lance by about T10k.

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 7031 | died | 18,880 | V5 | 16 | AC 45, energy ring +17. Reached V5 (canned map 12) six squares from the cure, but both enlightenments had gone on V2. Walking blind to find the up stairs, it hit an invisible trap door ("to HELL"). |
| 7034 | died | 23,476 | V3 | 17 | About 1.2M from the engine; left the first dive when stealth ran out (no spare scroll). On the second dive a `web` probe of an adjacent unseen square found a sleeping prince. The probe marked him and he attacked at once. |
| 7035 | died | 11,760 | DL7 | 14 | 580k engine, lance, AC 43. Rested with 5 `.` keys per call at 21/61 HP; a xvart. Still held 2 instant healings and a teleport. |
| 7033 | died | 1,287 | town | 1 | Six wanderers in town by T1200. Climbed up at 0 SP; the kite tool walked it into the pack and pinned it at the map edge. |
| 7032 | died | 1,028 | DL1 | 1 | The kite tool walked into a 1-wide dead end. Half Damage (from a poison potion) halved its missile. |

What changed for the next batch:
- **The volcano floor rule was wrong and is rewritten.** Probing with `sle`/`web` marks a prince it finds (spell.py:594), and he then attacks; a blind bump wakes him only ~7% of the time. The rule is now "fewest floor steps, never probe". The old rule had also stranded 7012.
- Before the shaft: buy every mapping, enlightenment, stealth, time warp and teleport scroll (the store does not restock), and keep one mapping for the V5 stairs.
- `ugame.py` refuses 2+ `.` keys in one call while you are hurt (use `rest`).
- `d5i2_kite.py` avoids dead ends and map edges and moves away from the pack.
- `web` + lance = a 1-SP kill of any adjacent non-demon; `d5j4_webloop.py` uses it for dungeon exploring.

## Difficulty 5, batch 5 (seeds 7041-7045): 1 win

The first d5 win, on the 25th d5 game.

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 7042 | **won** | 19,065 | home | 17 | DL2 altar: Vorpal Blade prayed to +9 and sold for 335k, then the lance, raise level, AC 39. Lanced about 25 V1 sleepers under stealth (CL7 → 15). Healing potions drunk at full HP for max HP. Pulverization opened a detour round a prince plugging a V2 corridor. Pits from V3 to V5, with mapping on each level. On V5, teleported away from a prince, lanced all 16 sleepers near the cure, then Method D (step into Lucifer's window as stealth ends; hold plus spell extension), the cure, and the climb out by stairs and shaft. Score 768,681. |
| 7043 | died | 14,916 | DL12 | 15 | 617k engine, lance, AC 35; dived to DL13. An invisible type IV demon lord hit for 67 of 69 HP on DL12. |
| 7045 | died | 1,458 | DL1 | 1 | A rest loop went on through monster_adjacent and hurt; a jackal. |
| 7044 | died | ~450 | DL1 | 1 | Opened the trapped door of the map-19 stairs room by hand at 12/12 HP: shock 19. |
| 7041 | died | 775 | town | 1 | Carried found ring mail unworn; missed a kobold three times; a jackal and a gnome pinned it at the map edge. |

What changed:
- `ugame.py`:
  - refuses send_keys that open or walk into a closed door at HP ≤ 20 in the dungeon;
  - refuses a second `rest` right after one stopped for a monster or a hit;
  - no longer counts a spell cast (`chld`) as movement keys.
- `umatch.py` skips the bottom border row, and its self-check is fixed.
- STRATEGY.md:
  - wear found armour at once; stop dungeon dives at about DL10;
  - hold, then swing; lance repair at altars;
  - a miss never wakes a sleeper;
  - pulverization detours; healing potions at full HP;
  - the winning line.

## Difficulty 6, batch 1 (seeds 8001-8005): no win

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 8001 | died | 9,315 | DL3 | 5 | No altar on DL1-3 (two treasure-finding potions confirmed it), so no engine. A rust monster cornered it; it took its armour off (AC 2) and swung in a fixed 40-key loop that never checked HP. |
| 8002 | died | 6,177 | DL4 | 6 | DL1 altar engine on 50-gold prayers (AC 15). An explore loop on dark DL2-3 fell through two trap doors to DL4. A hell hound's breath killed it; fire resistance does not stop it. |
| 8005 | died | 2,982 | DL2 | 3 | A prayer script gave gold÷11 + 2: it passed the insult check and failed the summons check. A centaur. |
| 8003 | died | 2,430 | DL1 | 2 | `dexplore --near 0` walked it into a pocket beside a hobgoblin; an unknown potion blinded it. |
| 8004 | died | 774 | DL2 | 1 | Starting stealth looted DL1-2 to AC 8 by T500. After stealth ended, an `ignore_monsters` loop met an orc (3-10 a blow). |

What changed for the next batch:
- `ugame.py`:
  - **refuses any send_keys/fight/move after HP fell, until the client calls get_state** (four d5/d6 deaths came from loops that never looked);
  - refuses `ignore_monsters` in the dungeon without stealth below 40 max HP.
- `dexplore.py`: `--near` is at least 2, and `--ignore NAME` skips a harmless follower.
- STRATEGY.md:
  - **The altar gift rule now covers both checks:** gift = max(50, gold before paying ÷ 10).
  - Missiles lose 3 + k/2 a square (cast adjacent at low CL); hell hound breath ignores fire resistance.
  - The starting-stealth opening; slow-monster alternation (`d6g5_slowalt.py`); the d6 armour thresholds.

## Difficulty 6, batch 2 (seeds 8011-8015): 1 win

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 8012 | **won** | 10,861 | home | 16 | Starting stealth loot, DL1 altar engine (chest +16 for 307k, sunsword +12 for 580k), lance, AC 45. DL2-6 web/lance loops to CL10. On V1/V2 it tunnelled through rock with `vpr` (walls hold no princes or trap doors) and lanced lairs from the tunnels (CL13 → 16). Magic mapping on V3/V4, a pit, Z-hops to land 12 steps from the cure. Lucifer marked with `web` under hold; 3 holds plus spell extension; probed each square with `web`; teleports and the mapped stairs home. Score 1,098,520. |
| 8013 | died | 20,456 | V5 | 17 | Late DL3 altar (T13,400) after nymph and leprechaun losses; full store kit. Lucifer stepped, but a silver dragon blocked the only corridor and the 2 store holds ran out. An unseen prince killed it in one blow (70 → −93), 8 squares from the cure. |
| 8015 | died | 9,279 | V5 | 17 | DL3 altar engine, CL16 from V1 lairs. It led a web-marked prince off a V5 corridor and parked him 3-5 columns from the cure room. A monster that moves stays awake for good, so he came back through the walls: 189 at 82 max HP. It died 4 squares from the cure. |
| 8011 | died | 10,741 | V1 | 14 | Store chest +19 sold for 603k, lance. Stealth ran out on the way home; an unseen prince hit for 131 at 66 max HP. |
| 8014 | died | 374 | DL1 | 1 | `explore` used up the starting stealth without picking anything up; chained pick_up calls went on after monster_appeared; a jackal. |

What changed:
- `ugame.py`: the HP-drop guard now covers the walking skills too.
- `altar_engine.py`: refill retries after a far monster stops travel_to.
- STRATEGY.md:
  - treasure finding does not show altars (corrected);
  - a monster that moves stays awake for good, so park lured princes 12+ columns away;
  - d6 volcano max HP needs to be 200+;
  - `vpr` tunnelling;
  - Lucifer can move 2 squares, so budget 3 holds plus spell extension;
  - Z-hopping to a V5 landing.

## Difficulty 7, batch 1 (seeds 9001-9005): 2 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 9003 | **won** | 8,744 | home | 20 | Score 2,928,585, the best of the ladder. DL2 altar ~655k. A genie lamp gave `per`, which made stealth, heroism and seven more effects permanent. Slayer killed 5 sleeping princes found by bump misses (CL14 → 20). Lightning blasted doors and walls. Method E. |
| 9001 | **won** | 15,863 | home | 16 | DL3 altar beside the arrival stairs (sunsword +11 sold for 414k). College courses; heroism during V1 lance sweeps (HP 37 → 123). A `wtw` book on V1, so Z under `wtw` V2 → V5. `tel` marks Lucifer; hold + spell extension. |
| 9004 | died | 21,571 | V4 | 17 | Held the cure. AC 52 but 106 max HP; both store holds went on Lucifer. On V4 it bumped an unseen prince with no hold left: 152 in one blow. |
| 9005 | died | 16,065 | V5 | 16 | Held the cure. `per` at CL12, Method E. On the climb it lanced monsters inside the moved Lucifer's window; each hit gave him a free move despite hold. |
| 9002 | died | 6,786 | DL6 | 7 | About 1.5M from the DL1 altar. It polymorphed an adjacent gelatinous cube into an invisible type IV demon lord: 125 through AC 45. |

What changed for d8:
- `ugame.py` refuses `cply` without `ply_ok`.
- `holdwalk.py` docstring corrected: a hit gives awake monsters a free move even under hold.
- `d7g5_trapwalk.py`: `^` trap checks; its crash on an empty message list is fixed.
- STRATEGY.md:
  - the d7 prince formula and the max-HP target (~230);
  - store stock runs out, so buy the volcano kit early;
  - enchant armour destroys +9 armour 90% of the time;
  - the College; heroism during level-ups; permanent stealth plus Slayer.

## Difficulty 8, batch 1 (seeds 10001-10005): 0 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 10005 | died **holding the cure** | 9,878 | V4 | 15 | Monster detection on V5 found Lucifer. It lured him off the cure and took it under a second hold. A mis-keyed step broke the hold, so it teleported away. On an unmapped random V4, a scripted `j` melee loop against 2 xvarts never checked HP: 103 → −3. |
| 10001 | died | 16,778 | V4 | 16 | Slayer from V1. A V3 pit fall did 52 of 85 HP. It rested on V4 without hold or stealth, and a prince killed it in 1 turn. |
| 10004 | died | 14,553 | V5 | 16 | DL1 altar engine (~1.2M). It reached the cure square with Lucifer asleep on it and waited `.` for the hold to end. A hidden trap door fired, which is instant death on V5. |
| 10002 | died | 6,137 | DL2 | 6 | Its own pulverization bolt reflected off a mirror ('=' under a lemming), at 30/30 HP. |
| 10003 | died | 765 | DL2 | 1 | An unlimited-radius DL1 loot run fell through a trap door. It then passed a sleeping snake without stealth. |

What changed for batch 2:
- `ugame.py` `bottom_guard` refuses `.` and `rest` on V5 and DL15 unless `bottom_ok`.
- `ugame.py` `volcano_rest_guard` refuses `rest` in the volcano unless hold or stealth is running.
- STRATEGY.md:
  - DL1 lethality and keeping loot runs short;
  - mirrors reflect your magic;
  - the V5 trap-door rule and Lucifer's behaviour;
  - monster detection on V5 and how to lure Lucifer off the cure;
  - pits, `hld`, and script loops that must stop on HP loss.

## Difficulty 8, batch 2 (seeds 10006-10010): 0 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 10008 | died | 14,990 | V5 | 17 | DL2 altar engine (~1M). Lanced the cure room and confirmed Lucifer asleep on the cure with a reflected missile. It waited at distance 2 for stealth to end, and on the first turn without it he hit for 83+ before hold could be read. |
| 10006 | died | 20,670 | V3 | 16 | Vorpal +12 sold for 657k; `per` made stealth, dex, str and charm permanent. It read an unknown in the volcano (aggravate), lanced a monster under hold, and two worms' free blows went through life protection. |
| 10007 | died | 5,754 | DL1 | 3 | Bessman's hammer picked up silently set INT to 3, so 7 of 8 `mle` casts fizzled. It fled up an unexplored corridor into a hobgoblin. |
| 10010 | died | 560 | DL1 | 1 | The sneak tool went into a one-cell gold pocket while an awake hobgoblin was out of sight on the dark DL1. |
| 10009 | died | 135 | DL1 | 1 | Dark DL1: an awake kobold got the first blow, and the retreat ran into an unwalked corridor with a sleeping gnome. |

What changed for batch 3:
- `ugame.py` `unknown_guard` refuses reading or quaffing unidentified items in the volcano unless `unknown_ok`.
- `ugame.py` `int_warning` flags an INT drop.
- The agent prompt has a d8 MUST block (early-DL1 retreat, volcano rules).
- STRATEGY.md:
  - Lucifer and stealth expiry;
  - the dark-DL1 rules;
  - the hammer;
  - pits, mapping and the Eye of Larn.

## Difficulty 8, batch 3 (seeds 10011-10015): 2 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 10011 | **won** | 14,682 | home | 19 | Score 2,376,706. DL1+DL3 altars, Bessman's hammer +12 sold at the 616k cap, lance, AC 45, College. Slayer killed 4 bump-missed princes on V2/V3. A `per` book on V3 made stealth permanent. It dropped the wand of wonder to fall through the V3/V4 pits. Monster detection, then Method E at V5 map 18 (up stairs next to the cure). |
| 10013 | **won** | 16,107 | home | 17 | Score 1,287,457. Sunsword ~580k, lance, AC 45, College. `vpr` tunnelled into V1 lairs. Z crossed a prince-split V5 map 17. Lucifer marked with `web`, paced off the cure, hold + extension, cure square probed with `web`, then a teleport under hold. |
| 10014 | died | 29,842 | DL5 | 8 | It never built an engine. Nymphs stole the cleverness and protection rings, a rust monster cost 12 AC, and a pickup re-lettered the pack so the fight script quaffed the wrong letters. A troll chased it into an unexplored dead end. |
| 10012 | died | 17,619 | V2 | 9 | Chest +18 sold for 603k, but it took the shaft at 39 HP. A silver dragon at the V1 landing; the teleport went to V2, next to a platinum dragon. A rust monster had earlier dulled the chest by 5. |
| 10015 | died | 8,513 | V5 | 16 | A `cld` cone through the square of a bump-missed prince woke it. It then waited only 6 columns away. |

Lessons for d9:
- The d8 wins share the same pieces: an altar engine to ~600k, lance, AC 45, College, then heroism lance sweeps to CL15+ on V1. Next come monster detection and the web/sle marking method at V5.
- Wield your most valuable ring: nymphs steal only items that are not worn or wielded.
- Re-read inventory letters before every quaff or read.
- Check spelweird immunities before casting.

## Difficulty 9, batch 1 (seeds 11001-11005): 0 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 11003 | died | 11,472 | V5 | 16 | DL2 altar engine. Sunsword +10 sold for 296k; cleverness ring +10 (INT 24). V1 shaft landing beside sleeping worms: CL6 → 12 in 2 lance kills, then CL16. V5 is map 1, a 390-step spiral. It Z-hopped for a closer landing and died in rock on press 14. |
| 11004 | died | 6,348 | DL2 | 4 | DL1 and DL2 altars made studded +9 and AC 15. It read an unknown scroll in the dungeon with its armour off: create monster put an orc beside it in a 1-wide maze. |
| 11001 | died | 1,845 | DL2 | 3 | AC 7 by T1,200. A DL1 teleport trap sent it to a dark DL2; an orc hit for 12, then `sle` fizzled. |
| 11005 | died | 545 | DL1 | 1 | It read magic mapping after the starting stealth had run out, then walked past 3 sleepers that woke. A last-resort scroll was haste monsters. |
| 11002 | died | 43 | DL1 | 1 | A kobold was awake beside the exit at T0. `mle` fizzled, and it kited into a dark corridor blocked by a sleeping gnome. |

What changed for batch 2:
- `ugame.py` `unknown_guard` now applies everywhere outside town.
- The prompt has a d9 MUST block:
  - look round the arrival square first;
  - read found scrolls under the starting stealth on the arrival square;
  - altar before depth;
  - no DL2 under ~30 HP.
- STRATEGY.md: d9 DL1 numbers, orcs, Umaps spawn glyphs, the DL1 altar, SP regen, and the Z-hop cap.
- Agent tools: `d9g4_circlekite.py`, `dexplore --harmless`, and `d5i2_kite` now ranks a no-blow step first.

Unresolved: agents' `ugame.py unlock` calls were denied by the permission system after false or real unseen-monster locks, so they worked around them with raw send_keys walkers.

## Difficulty 9, batch 2 (seeds 11006-11010): 0 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 11008 | died **holding the cure** | 13,872 | V2 | 16 | DL1 altar chest loop (+17 sold for 431k), AC 47-52, CL5 → 16 lancing V1 lairs under heroism. Lucifer handled with hold, `tel` mark, pace, then hold + extension. The V4 elevator landed on V3. On V2 a retried path step woke an unseen prince. It then rested and detoured nearby into a dead end: 105 in one turn. |
| 11010 | died | 11,699 | DL7 | 10 | Best opening so far: AC 7 by T420, DL1 altar chest +17 sold for 430k, AC 46 by T4,000. A `lance_dive` fight on DL7 at 49 max HP met a spirit naga (up to 54 a blow). |
| 11006 | died | 1,156 | DL2 | 1 | A long DL1 sneak fell through a trap door. It wandered 700 turns on a dark DL2 holding unsold gems, and two hobgoblins cornered it in a dead end at AC 11. |
| 11009 | died | 338 | DL2 | 1 | An arrival-square scroll (the rule since withdrawn) was teleport, DL1 → DL3. Stair ping-pong between campers; arriving next to an awake snake is not blow-free. |
| 11007 | died | 834 | town | 1 | An arrival-square scroll was aggravate. Four wanderers caught it in town. |

What changed for batch 3:
- The arrival-square scroll exception is withdrawn: read unknowns only in town, at AC 7+.
- `ugame.py` also catches `r` and the letter sent as separate calls.
- The prompt now describes the 11010 opening.
- STRATEGY.md:
  - spirit naga numbers and the HP rule;
  - the cure-climb rules (leave a level after a prince bump, `tel`, supplies).

## Difficulty 9, batch 3 (seeds 11011-11015): 0 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 11012 | died **holding the cure** | 22,017 | V5 | 16 | DL3 altar chest +19 sold for 603k. A town lemming plague of ~100 blocked the store twice. CL8 → 16 in the volcano. Took the cure with Method D, but had no mapping left for V5's random up stairs. A teleport stayed on V5. A red dragon and a spirit naga in the 1-wide exit column, then Lucifer. |
| 11014 | died | 13,239 | DL6 | 6 | `explore` hit 3 hidden trap doors, DL3 → DL6, at 28 max HP. A forvalaka did 14-29 a blow. It never prayed at the two altars it found. |
| 11015 | died | 9,136 | DL3 | 6 | Two DL2 altars gave AC 28 and 50k turns of Protect. An unguarded clearing loop on DL3 let nymphs steal the INT ring +9 and the orb, and let a rust monster destroy the belt +9 and the armour (AC 5). STR 3. |
| 11013 | died | 2,138 | DL1 | 3 | Protect 3 expired unnoticed (AC 11 → 8). It chased a hobgoblin into a pocket walled by lemmings; then an `mle` fizzle. |
| 11011 | died | 609 | DL3 | 1 | Two hidden trap doors under the opening loot (DL1 → DL3). A floating eye did 6-12 a hit; a mis-keyed diagonal while fleeing. |

What changed for batch 4:
- `ugame.py`:
  - `cure_exit_guard` (no taking the cure until V5's up stairs are known);
  - `unknown_ok`, `bottom_ok` and `exit_ok` are always stripped;
  - the split `r` + letter gap is closed.
- `d9i5_clearlevel.py` stops on AC, WC, STR or item drops and on item-wrecking monsters.
- STRATEGY.md:
  - hidden trap doors are undetectable, so don't explore below DL2 under ~40 HP;
  - track Protect turns;
  - the Umaps `.` correction;
  - V5 exit rules.

## Difficulty 9, batch 4 (seeds 11016-11020): 1 win

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 11019 | **won** | 14,920 | home | 16 | Score 1,240,665. Two DL2 altars (~1.5M; store chest +24 sold for 603k), lance, AC 45, College. CON raised before heroism. V1 lairs CL9 → 16. 5 prince bumps handled with hold, teleport or Z. V5 map 5: route pre-walked from the stairs to the cure. **Aggravate method**: read aggravate at distance 3, Lucifer steps off, then hold + extension and walk out. |
| 11016 | died **holding the cure** | 26,638 | V2 | 16 | Altar engine, sunsword 580k, AC 45, but 59 max HP. `dry` marked Lucifer and the cure was taken cleanly. The climb ran out of stealth, teleports and heals. It rested on the V2 stairs 3 squares from a bumped prince. |
| 11017 | died **holding the cure** | 12,813 | V4 | 17 | Vorpal 335k, sunsword 580k, every College course, 110 HP. Method E at V5 map 4. A teleport trap on the V5 return route. On V4's spiral with no mapping, an unseen prince did 157 in one step. |
| 11018 | died | 13,110 | V5 | 16 | AC 45, CL16, 98/98 HP. `d7g5_trapwalk` trusted `^`, which never reveals hidden trap doors: it fell "to HELL" ~40 squares from the cure. |
| 11020 | died | 818 | town | 2 | 644 gold by T282, but a jackal camped the store. Four `mle` fizzles while circle-kiting; an unused raise level. |

Across d9 (20 games, 1 win): 8 games reached V5, and 5 held the cure. The climb home is the d9 crux. The fixes found:
- scout the V3 and V4 up stairs on the way down;
- carry 7+ mapping scrolls;
- carry the wand of wonder on V5;
- never rest near a bumped prince;
- 110+ HP.

## Difficulty 10, batch 1 (seeds 12001-12005): 0 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 12005 | died | 22,106 | V5 | 15 | Best game. DL1 lemming fortress CL1 → 6; corridor altar on DL2 (pile at 46,3, stand 46,4): store chest +3 → +13 (157k), sunsword +0 → +12 (580k). Lance, heroism, V1 lairs CL8 → 15 (77 HP). Pit-hopped V3 → V5. Forced a stuck door ~15 times next to unexplored floor; a demon prince did 152 in one turn. |
| 12004 | died | ~6,540 | DL2 | 5 | DL1 lemming fortress CL1 → 4, altars on DL1-3, slow-parity `mle` on hobgoblins. Rested in the open on DL2 after an orc; a second orc killed it. |
| 12002 | died | 2,729 | town | 2 | Stair-dance killed both DL1 hobgoblins with no damage. An unchecked `.` loop beside a gnome (16 → 7 HP), then 2 jackals and a kobold in town; kited into a corner. |
| 12003 | died | 399 | DL3 | 1 | A hidden teleport trap during the DL1 sneak dropped it to DL3; a giant ant chased it down (every d10 monster is smart). Last-resort unknowns: aggravate, blank, poison. |
| 12001 | died | 346 | DL1 | 1 | Altar AC 7 opening, then slow-danced a hobgoblin into a 2-square dead end. |

d10 lessons:
- Every monster is smart (pathfinds to you), so the only escapes are stairs, loops and doors.
- The CL1 killers are the DL1 hobgoblin and the DL2 orc.
- What works:
  - lemming fortresses;
  - altars on DL1-3, best of all a corridor altar on DL2;
  - slow-parity `mle`.
- A demon prince hits ~150, so below V1 you need well over 160 max HP or must never be adjacent to an unexplored square.

## Difficulty 10, batch 2 (seeds 12006-12010): 0 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 12010 | died | 13,747 | DL5 | 6 | AC 10 by T~3k (gems → chain mail + shield), ~10 hobgoblins by parity `mle` (new tools/d10h5_slowcast.py). A pick_up walk crossed a DL2 trap door; on DL3 an explore hit a teleport trap to DL5 beside a centaur. |
| 12006 | died | 5,811 | DL1 | 5 | Arrival-square lemming fortress (`--gap 3`) CL1 → 5. A 4-fizzle `mle` streak left 0 SP; `ustep goto` routed home through a 1-wide stub, plugged by a hobgoblin and a gnome. |
| 12009 | died | 2,364 | DL1 | 3 | AC 5 still took 1-6 a blow. Walked 50 squares home at 0 SP; a kobold, then a create-monster scroll read at 5 HP made an orc. |
| 12008 | died | 1,832 | town | 1 | Dead-end arrival square camped by a kobold; 5 of 7 `mle` fizzled; trapped by its own lemming wall in the town corner. |
| 12007 | died | 1,266 | town | 1 | A per-key shell loop with no HP stop walked into a kobold (three swings, 12 → −3). Bridge now refuses low-HP bump attacks. |

The CL1-5 phase on DL1 is the d10 wall: 8 of 10 games died there or in town. What reaches CL5 safely is the arrival-square lemming fortress. Every death after that came from 0 SP, an unwalked retreat or an auto-walk over traps.

## Difficulty 10, batch 3 (seeds 12011-12015): 0 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 12011 | died **holding the cure** | 18,585 | V1 | 16 | DL1 corridor altar (27,9): AC 46, Sunsword +16 sold for 580k. V1 lairs CL12 → 16. Z V1 → V3 → V5, map 16. `pha` marked Lucifer; second hold, `pha` probe, cure taken. The climb crossed unmapped V2-V4 mazes with 2 stealth; six sleeping princes plugged corridors; the last teleport led to an awake invisible prince on V1 (212 + drain). |
| 12012 | stopped | 32,723 | V4 | 12 | Ring of protection pumped to +185 (AC 221). Both store hold scrolls were spent escaping princes on V2-V3, who still drained it CL15 → 12. With no hold left for Lucifer it called end_game (now forbidden). |
| 12013 | died | 20,214 | DL13 | 12 | DL1 altar: chest +20 (603k), sunsword +16, AC 46 at CL4. Dove DL3 → DL7 for XP; teleports went DL7 → 9 → 11 → 13; dragons, then a purple worm. |
| 12015 | died | 8,841 | DL2 | 6 | Called take_stairs while on the stairs with an orc adjacent: the skill stepped off and the orc took the stair square. Bridge now refuses this. |
| 12014 | died | 3,245 | DL1 | 2 | AC 20 by T1,430 (map 12's door-sealed strip with an altar), then passed `doors_ok` at 15 HP and a door shock rolled 20. |

The altar engine now works reliably at d10: 3 of 5 games reached AC 46+ with a lance. The game is decided in the volcano:
- keep both store holds for Lucifer;
- map V2-V4 on the way down;
- carry stealth for every V-level arrival.

## Difficulty 10, batch 4 (seeds 12016-12020): 2 wins

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 12019 | **won** | 18,589 | home | 19 | Score 2,457,632. Sword of slashing + sunsword sold (667k), lance, rings, AC 29, College. V1 `sle` sweeps CL6 → 14. Slayer found on V2; `per` made stealth, see invisible and heroism permanent; Slayer killed 3 bumped sleeping princes. Z V3 → V5, Method A from inside rock with `wtw`, climb by wall-walk with a kept mapping for V4. |
| 12018 | **won** | 15,845 | home | 15 | Score 944,712. DL1 altar: amulet of invisibility +24 (617k), lance, AC 42. `sle` book; V1 lairs CL8 → 15. Both store stealths read in town, 3 holds, V2-V4 mapped going down. V5 map 18: Lucifer invisible asleep on the cure; Method E with `sle` marker and probe; every door blasted with `mle`. Climb by Z/teleport; a V1 teleport reached town. |
| 12017 | died | 16,696 | V1 | 14 | Vorpal +10 sold for 469k, lance, College. V1 lance sweep CL7 → 15, then its raw-send_keys loot walker stepped into an invisible sleeping prince (195). |
| 12020 | died | 5,804 | DL1 | 6 | Corner fortress CL2 → 6, then opened a door at 1 SP; lemmings behind and a hobgoblin + jackal in front boxed it in the doorway. |
| 12016 | died | 4,062 | DL1 | 6 | Three fortress pockets CL1 → 6, then explored at low SP; a gnome and jackals plugged both ends of a 1-wide row at AC 6. |

Across d10 (20 games, 2 wins), what decided the winners:
- the altar engine to 500k+;
- the lance plus `sle` on V1 sleepers;
- every stealth scroll and 3 holds;
- the climb planned on the way down;
- in 12019, Slayer and `per`.

The CL1-6 DL1 phase still kills about half of all games.

## Difficulty 11, batch 1 (seeds 13001-13005): 0 wins (ladder stopped here)

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 13001 | died | 20,602 | V5 | 15 | Score 500,011. DL2 altar (stand 28,7, pile 33,9): store chest +20 (603k), amulet +16, AC 29, lance; V1 lairs CL8 → 16. Stealth (~1,450 turns) ran out on a random V3 and a loot detour; Z-hopped V5 without stealth into a prince. |
| 13004 | lost to the clock | 41,310 | town | 7 | Never found an altar on DL1-3; XP stalled at CL7 / 34 HP from T10,500. Waited out the mobul limit in town (should have kept trying). |
| 13005 | died | 2,580 | DL1 | 5 | AC 8 by T526 from a rich map-15 stealth loot; lemming farm to CL5; walked a 1-wide corridor with 5 lemmings trailing into a hobgoblin. |
| 13003 | died | 3,141 | DL1 | 1 | Arrow trap cut the sneak short; `mle` fizzled 8 of 15; used its last SP 40 squares from the exit and retreated into a 1-wide corridor. |
| 13002 | died | 544 | DL1 | 1 | Stepped and rested in one call on a dark DL1 beside an unseen hobgoblin (6-11 a blow). Bridge now refuses `rest` beside a monster. |

At d11, the DL1 phase and finding an altar decide the game. Once an altar engine runs, the d10 plan carries into the volcano, and stealth turns become the limit.

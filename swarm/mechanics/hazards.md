# Hazards: what kills or cripples a run, and the counter to each (source-verified)

Files under `pyularn/`: **M** monster.py, **O** object.py, **DO** dungeon_obj.py, **D** dungeon.py, **P** player.py, **A** action.py, **U** ularn.py, **S** spell.py, **Sc** scroll.py, **Po** potion.py, **St** store.py, **Sco** scores.py, **Sp** sphere.py. `rnd(n)` = 1..n, `rund(n)` = 0..n-1. H = difficulty (0 in a fresh `PYULARN_HOME`). Levels are internal: 1-15 dungeon, 16-20 = V1-V5. "Sandbox" = a headless run that edited engine state to set the scene, research only: `USER=agent python3 swarm/mechanics/experiments/hazards/sandbox.py [double_attack|run_traps|run_ends|timestop_traps|stealth_leak|drain_cl1|curse_cure|naga_theft|itch_clumsy]` (2 minutes), and `plan_check.py`, `volcano_census.py`, `volcano_win.py` beside it. An adversarial verifier then re-read the code for the 15 claims a route would bet on and ran `verify_hazards.py` (same folder); "(verified)" = re-read in the source, "(verified by experiment)" = also reproduced headless. What it changed is listed under Corrections at the end.

Tool: `python3 swarm/tools/hazards.py monsters [LEVEL] | fall HP [LEVEL] | runs FILE X0 Y0 X1 Y1 [OK] | test` (who a level makes and the AC that mutes each special; death odds of every fall at your HP; a route that gets the fewest squares checked for traps). Not repeated here: to-hit, AC sources and spells (`combat-growth.md`), level transitions and Lucifer's step (`win-path.md`), prices (`items-shops.md`).

## 1. The turn, and the movement rule that beats every hidden trap

- Order (U:692-728): `lookforobject()` on your square (traps, pits, stairs, prompts), then monsters move, then your key, then timers, then the spawn timer (verified). A level change in the first step is followed at once by the monsters of the **new** level: whatever is in the window of your arrival square acts before your first key (verified).
- **`lookforobject` only runs when the last key ended as a normal turn** (verified by experiment). A run key (`H J K L Y U B N`, A:128-142) steps again and again; each step moves monsters and the clock, none calls `lookforobject`. The run ends in one of three ways:
  1. against a wall: the bump sets `nomove` (P:621-624), the game asks for the next key at once, and **the last square is not examined either**;
  2. on a visible object (P:658-664): it stops ON it and the object acts (pit, visible trap, stairs, elevator, gold, altar);
  3. by attacking a monster in the way, or when a monster hits you (A:139): that turn is spent where you stand, and the square is examined.
- Sandbox: 40 single steps over 40 hidden trap doors fell in 40 of 40 games; one `L` over the same row fell in 0 of 40. Six wall-to-wall runs over 55 trap doors, both end squares trapped: 1 fall in 40 (a spawned monster ended a run by case 3). Waiting on a trapped end square: a fall after 3.4 turns on average (17/5). Verifier re-run: 60 of 60 wall-ended `L` runs over 55 hidden trap doors arrived without a fall; a 55-square run moved the clock +55.
- Hidden traps are drawn as floor (`' '`, itm.objnamelist) and magic mapping does not change that. A square holds one object, so a square that shows any object, and every wall square (walk-through-walls), has no trap (verified). **Arrival squares are never trapped**: every arrival but a staircase goes through `positionplayer` (P:830-862), which only accepts an empty square with no object and no monster, and a hidden trap is an object (verified by experiment: 75 of 75 volcano arrivals on a bare square). A staircase arrival stands on the stairs.
- **Time stop** (`stp`): `lookforobject` returns at once (O:288-290). No trap, pit, elevator, altar or pickup exists while it runs (verified by experiment). Sandbox: 10 steps over visible trap doors, clock +0; a fall on the first turn after it ran out, so end it on a safe square. **It is for walking only**: stairs and shafts give no prompt either, every spell fails ("It didn't seem to work", S:843-846), a swing at a monster does nothing (M:1223), and read, quaff, drop and eat are skipped (U:388-406, 434-437) while each still spends one of its turns. Closed doors are walked straight through, trap untouched and door still closed (verified by experiment). The cure and the stairs answer only on the first turn after it ends.
- Gold-drop test for a square you must spend turns on: `d.1<Enter>`. Accepted = the square was empty (the gold is picked up again next turn). "There's something here already!" on a blank square = a hidden trap under you (A:262-265); `d` does nothing under time stop (U:402-406). **The test is not free**: it costs one turn either way, and a refusal is followed by the usual examination of the square, so a trap door found this way still fires 5 times in 17 on that same turn (verified by experiment: 15 of 60 fell). Use it only on a square you were going to spend that turn on anyway; step off at once after a refusal. To test a square without standing on it use `mkw` from next to it (section 3, way c).

## 2. How monsters hurt you

- Blow: `dam = D + rnd(D) + level`; it lands if `dam + H + 1 > AC` or 1 time in AC; you lose `dam - AC` (M:1435-1491). Ranges are in section 7.
- **A monster with a special attack does the special AND the blow in the same turn** (verified; M:1463-1492: every special but the two thefts returns 0, so the code falls through to the blow with its bias 2 lower). Sandbox, red dragon at AC 0: 50-81 a turn, mean 65.6 (fire 26-45 plus bite 24-36). `combat-growth.md` section 2 says "instead"; that is wrong.
- The special is tried when `dam + H + 9 > AC`, else 1 time in AC (M:1468; verified). "Muted" therefore means 1 attack in AC, never zero: at AC 49 a naga still uses a special on 2% of its attacks, and between smallest blow + 9 and largest blow + 9 the special is only thinned. **AC that mutes it** (largest blow + 9): nymph, leprechaun, rust monster, centipede, ant 13; wraith, hell hound 17; disenchantress, ice lizard 19; bugbear 21; vampire, white dragon 24; osequip 30; umber hulk 31; bronze 36; silver 39; red 45; water lord 48; naga, platinum 49; lords I-VII 61-127; prince 188; Lucifer 229.
- **Fire resistance does nothing** (verified): it changes the message, the damage is still dealt (M:466-483; sandbox: 46-77 a turn at AC 2 with it). The potion (2,200) and the level-96 perk are worthless.
- Level drain (wraith, vampire, lord VII, prince, Lucifer; M:499-513): experience becomes `skill[CL-1] - 1` (P:685-688), max HP `- rnd((CON-H)/2)` (and `- CON/4` while under level 7-H), max spell points `- rund(3)` (P:738-759); current HP and spell points fall by the same amounts (HP never below 1). A prince also takes 1 max spell point; Lucifer drains 2 levels, 2 max spell points and 1 point of STR, INT, WIS, CON, DEX. **At CL 1 the level part does nothing** (verified; `if c[LEVEL] > 1`; sandbox: 20 prince drains, level and experience unchanged, max spell points 1 to 0). Blocked by: amulet of life preservation carried (100%, M:500-502); cancellation (100% below prince, 6% for prince and Lucifer, M:441-446); staff of power (74%, not Lucifer, M:450-454); undead protection or the cube (wraith, vampire, M:457-459).
- Theft. Leprechaun (and 1 naga special in 10): gold above 32,767 is halved, else you lose `rnd(1 + gold/2)`; the thief vanishes with it, no experience (M:521-539). Nymph (and 1 naga special in 10): one random carried item that is not worn or wielded, then it teleports away at full HP; kill it to get the item back (M:598-612, P:1256-1285). Potions and scrolls cannot be wielded (A:163-168), so **the cure can be stolen by a spirit naga** (verified): sandbox 1.40% per naga attack with 7 loose items (1/10 x 1/items). The device of no theft (found only) stops both thefts; cancellation stops every naga special (M:441-446).
- Disenchant (disenchantress, lord III, 1 naga special in 10): a random carried non-potion, non-scroll item with a plus above 0 loses 3, or goes to 0 (M:541-572). Rust (rust monster, 1 naga special in 10): shield -1 while its plus is 0 or more, else body armour -1 down to a floor (studded -2, ring -4, chain -5, splint -6, plate -8, plate armour -9); leather, stainless and elven chain never rust (M:331-390). Sting (centipede, ant): STR -1 for good, floor 3 (M:485-491). Confusion (umber hulk, lord IV): 11-20 turns (M:580-586).
- Hitting a rust monster, disenchantress or cube takes 1 plus off the wielded weapon per landed hit; at -10 it disintegrates (M:1255-1280). That includes the lance and Slayer.
- **Who moves** (M:1609-1679; verified): monsters within 5 columns and 3 rows (10 and 5 under Aggravate). With stealth and no Aggravate only those flagged awake. **One exception: the "last monster hit"** (your last melee hit, or the target of your last spell even when it resisted) is moved first on every turn, asleep or not, stealth or not (M:1650-1663); only hold, time stop, killing it or leaving the level stops it (verified by experiment, section 3). Everything a level is built with is asleep: `sethp` clears every flag (D:728-732) after lairs, treasure rooms and canned `.` monsters are placed, and spawns are asleep (D:926). Awake from birth: only a rothe, poltergeist or vampire made by `createmonster` (cre, scroll, altar; M:1158-1160). A landed hit wakes (M:1329); a miss does not.
- **Quirk: the awake flags are one global array that is not saved with a level** (verified; D:976-985) and a moving monster flags every square it enters without clearing the one it left (M:685). A first visit clears the array; a **revisit keeps the flags of the level you just left**, by coordinate. Sandbox: flags set on V2 at the squares of V1's 56 sleepers, back to V1: 56 awake. After any chase, sleepers on the next revisited level can be awake under stealth.
- Smart monsters (INT above 10-H) path round walls up to 17 steps (40 under Aggravate) and avoid visible traps; the rest step straight at you (M:873-1050, 1119). Slow kinds (flag `s`) move on even clock turns only (M:1087-1089). A non-flier that enters a visible pit or trap door is removed; anything below lord I that enters an elevator is removed, and a teleport trap moves it (M:753-786). No experience for those. Hidden traps do nothing to monsters.
- Numbers per level: first visit `rnd(12) + 2 + level/2` random monsters (D:740), each revisit `level/2 + 1` more (D:743), one more every `120 - 4 x level` turns (U:723-727; town every 120 from turn 80: lemming to kobold). V1-V4 also get 4-6 lairs of 4-16 of one kind (D:816-841), treasure rooms from DL5 hold kinds of level+2 (D:418-425). Census of 30 seeds: 71-81 monsters on each volcano level.

## 3. Demons, invisibility, Lucifer

- Lords I-VII, princes and Lucifer are never drawn without the Eye of Larn, asleep or awake (verified; gfx.py:69, ularn_win.py:1122-1127, M:824-829). See invisible, monster detection, enlightenment and magic mapping do not show them.
- Where: DL11-15 get 1-5 random lords (`level - 10`, D:761-765); V1-V5 get 1-5 princes (D:774-779); DL15's `~` has a prince on the Eye (D:348-352); V5's `!` has Lucifer (D:353-358). Revisits add none. Each is put on a bare floor square (`fillmonst`, D:911-930): **never on an object square and never inside a wall**, until it has moved.
- Princes and Lucifer cross walls and closed doors (M:862-864) and ignore traps (M:895-897); no demon is taken by an elevator or teleport trap (M:761, 782); all fly; all dispel spheres unless you carry the talisman (M:729-745). Scare works on lord I alone; lord II and up (and the platinum dragon) need hand of fear and scare together, and are then scared on 50% of their turns (`rnd(10) > 5`, M:1094-1114). The hand alone scares lesser monsters 40% of turns. **A scared monster is not harmless**: it steps to a random one of the 9 squares round it and attacks if that square is yours, 1 turn in 9 while adjacent (verified by experiment: scared lord I or red dragon attacked on 10% of adjacent turns; a prince or lord II under hand plus scare on 54%).
- A prince's turn: drain plus 100-179 minus AC. Lucifer's: double drain plus 121-220 minus AC. No reachable AC stops either. Slayer wielded cuts the blow to 10-50% (M:1442-1445).
- Arrival without stealth (census, 30 seeds): a random free square has a prince or Lucifer inside the window on **6% of V1, 12% of V2, 17% of V3, 23% of V4, 30% of V5** landings, and 4.4-4.9 monsters of any kind (at least one: 86-95%). With stealth read before arriving: nothing moves.
- Ways to find one without the Eye: (a) walking into it attacks it ("You missed the demon prince"; 5.6% of swings land, wake it and end a hold); (b) **do not use**: a touch spell at an empty square says "There wasn't anything there!" (S:585), but a demon there resists and becomes the "last monster hit", which moves and attacks every turn from then on even under stealth (verified by experiment: a sleeping prince 4 columns away under stealth stood still for 10 turns, then took 1,035 HP in the 10 turns after being marked); (c) `mkw` at the square says "there's a monster there!" and touches nothing, but builds a wall if the square is empty, and "there's something there already!" on a hidden trap (S:636-676); (d) on an altar, throne, fountain, statue, mirror or shop square the usual text is missing while any monster is adjacent (`nearbymonst`, O:318-346, 441-452, P:1232-1253); (e) "The demon prince dispels the sphere!" (Sp:209-219).
- Counters, cheapest first: stealth before you arrive; leave by stairs or shaft (verified: no monster check, and it happens before monsters move); hold (scroll 30 turns, `hld`); time stop; haste (monsters move every second action, a prince is no faster than you); Slayer. Cancellation is 6% and stops the drain only.

## 4. Traps and falls (counts per level: D:607-619; census = mean on V5 over 30 seeds; every chance, damage and death rule in the table verified against the code)

| Thing | How many | When it fires | What it does | Source |
|---|---|---|---|---|
| Hidden trap door | `rund(2)`, +1 on V3-V5 (census 1.47) | 5/17 per examined turn; once seen, always | `rnd(5 + level)` and down one level, same x,y. **DL15, V5: death** | O:694-716 |
| Pit (visible `P`) | `rund(3)`, +1 on V3-V5 (census 1.93) | per examined turn 81/101 x (p + (1-p) x 4/101), p = clamp(70 - (9 DEX - weight), 0, 70)/70 | `rnd(3 level + 3)`, none 19/101; down one level. **DL15, V5: death** | DO:537-569 |
| Hidden arrow trap | `rund(2)` | 5/17; once seen, always | `rnd(10) + level`: 21-30 on V5 | O:665-676 |
| Hidden dart trap | 1 on a third of levels | 5/17; once seen, always | `rnd(5)` and STR -1 for good (floor 3) | O:678-692 |
| Hidden teleport trap | 1 on a third of levels | 6/11; once seen, always | teleport table, never into rock | O:457-472 |
| Elevator (visible `~`) | one up and one down per game, 15% per new eligible level | no prompt, always | **down on DL15 or V5: death**. V5 can hold the down one (census 13%) if none was made on DL1-10 | D:584-596, DO:572-617 |
| Closed door | canned maps `D`, treasure rooms | opening fails 6/11; the first failure springs its trap and clears it | arg 6: Aggravate `+rnd(400)`; 7, 8: shock `rnd(20)`; 9: STR -1 | DO:130-162 |
| Volcano shaft down | town | weight > 45 + 3 x (STR + extra) | 31-50, you still arrive | O:611-615 |
| Volcano shaft up | V1 | weight > 40 + 5 x (DEX + STR + extra) | 16-35, you stay | O:638-644 |

- Every damage roll above kills when it reaches your HP: the "capped at HP" line still leaves 0 (P:762-773). `hazards.py fall 12 18` (a new Rogue on V3): pit 65.5%, trap door 52.2%, shaft slip 100%. Safe HP: pit `3 x level + 4` (58 on V3, 61 on V4), trap door `6 + level` (24, 25), slip 51.
- Door traps: a canned door has arg `rnd(30)` (D:347): 4/30 trapped, 1/30 Aggravate. A treasure-room door has `rnd(9)`: 4/9 trapped, 1/9 Aggravate; on DL15 and V5 it is 7-9: always trapped, never Aggravate (D:454-456). STRATEGY's "a failed open can add Aggravate" is 1.8% per canned door.
- A `~` needs no guess (D:584-596; verified): on **V5 and DL15 it is always the down elevator = death**; on V2-V4 and DL11-14 it is always the up one (from the volcano: an equal chance of each level above, town included, at a random square); only DL4-10 can hold either. `^` next to it names it without stepping on it (U:485-511).
- A carried wand of wonder cancels pits and trap doors (verified; O:700-703, DO:547-549), **the bottomless ones on DL15 and V5 included** (its check comes before the HELL branch), nothing else. Anything dropped while standing on a pit is destroyed (P:1056, 1087), the cure included.
- Only death by HELL (pit, trap door, elevator on DL15/V5), by time, and by quitting cannot be undone by a scroll of life protection; every other death is (verified; Sco:769-797): HP full, CON -1, one scroll (1 in 81 floor scrolls, not sold) per revival.

## 5. Fixtures

- **Altar** (verified; DO:165-276). The prompt comes on every examined turn you stand there with no monster adjacent, and takes only `p`, `d`, `i`, Esc.
  - `i` or Esc: 29% a monster of level+2 and Aggravate `+rnd(450)`.
  - `p` `j` (pray, no money): 12% a monster of level+2 and **no Aggravate**, 5% weapon +1, 5% armour +1, 5% +3 AC for 800 turns. This is the cheapest forced answer; STRATEGY's "never pray free" should read "never by choice".
  - `p` `m` k gold: with G = gold before, k < (G-k)/10 gives 29/60 a demon prince, Aggravate +1500, altar gone; otherwise k < G/10, or k < `rnd(50)`, gives a monster and Aggravate +500. Both take k a second time (gold can go negative). Safe: k >= max(50, G/10). Then 25% nothing, 12.5% armour +1 twice, 12.5% weapon +1 twice, 50% the +3 AC.
  - `d`: 59% a monster of `makemonst(level+3) + 8` and Aggravate +2500; else 4% a level; else 29/101 the altar crumbles.
  - Created monsters are asleep (rothe, poltergeist, vampire excepted), so under stealth they do not act.
- **Throne**: sitting on a live one makes a gnome king 29 times in 101, prying 15 in 101, once per throne (DO:279-311). He is 120 HP, 20-29 a blow, 3,000 experience, 2,001-4,000 gold and an item. The rest is in `win-path.md`.
- **Fountain** (verified; DO:339-414). Drink: 3/1501 death ("dreadful sleep"), 1% a level, 9% lose `rnd(4 level + 2)` HP (1-66 on V1), 3% half damage, 3% giant strength, 28% nothing, 37.3% one random gain, 18.7% one random loss (ability +-1, max HP or max spell points +-`rnd(level+1)`, experience +-`5 x rnd((level+1)^2)`); 1/6 of drinks dry it. Wash: 10% acid `rnd(4 level + 2)`, 25.2% cures itching, **15.0% a water lord** (155 HP, 15,000 experience, asleep), and never dries it.
- **Chest**: each `o` bursts it 39/101 (the only way it opens): `rnd(10)` damage, then 10% itching 101-1100 turns, 10% clumsiness 201-1800, 10% half damage 201-1800 (O:222-279).
- **Itching**: each turn 49% that armour and shield come off (still in the pack, AC drops). **Clumsiness**: each turn on a bare square 32% that the wielded item is dropped (P:1566-1583; sandbox: armour off within 5 turns, dagger on the floor within 10). A dropped lance is left behind unless you read the message.
- Statues and mirrors do nothing when walked on. Lamp, drugs, shops: `combat-growth.md`, `items-shops.md`.

## 6. Self-inflicted

- **Curses end in one turn** (verified) with instant healing (3,700, three in the shop) or remove curse (2,200, three): blindness, confusion, Aggravate, haste monsters, itching, clumsiness, half damage are set to 1 (P:294-305, 1593-1599, Po:289-291, Sc:296-297) and the timer step of the same turn takes them to 0, before monsters move again. Sandbox: Aggravate 1500 to 0. 4 unknown scrolls in 81 are remove curse. STRATEGY section 8 method C (Aggravate "for the whole climb") is wrong: lure, then drink.
- Unknown scroll, of 81 (Sc:91-117): Aggravate +800: 5; haste monsters 13-67 turns: 4; create monster: 3; teleport: 3; time warp: 4; enchant weapon 5 and armour 4 (a +9 item crumbles 9 times in 10, P:1161-1177, 1197-1212); monster healing 3. Good ones: hold 3, stealth 2, pulverization 3, life protection 1, annihilation 1.
- Unknown potion, of 41 (Po:101-125): sleep 2 (`rnd(11) - CON/4 + 1` turns of free monster moves), blindness 1 (250 turns: no reading, nothing drawn), confusion 1 (21-29 turns), poison 2 (half damage 201-400), dizziness 2 (STR -1), forgetfulness 2 (map wiped).
- Confusion: a move goes in a random one of 9 directions when `CL < rnd(30)` (P:605-607), and no aimed spell can be cast (the spell point is still spent, S:407-412). A random step can attack a sleeper or enter a pit.
- The cure is lost by: `d` at its prompt (O:37-40), quaffing it (Po:293-295), dropping it on a pit, a naga theft, a sphere crossing its square, a sphere blast (5 x 5, also erases stairs; Sp:100-103).
- Spell self-kills (`fgr` 1/151, `sph` 1/23, `Z` 2/151, rays returned by demons, mirrors): `combat-growth.md` "Traps".
- Keys that end or spoil a game: `S` saves and exits (U:452-460); `Q` then `y` quits (A:476-483); `-`, `_`, `` ` `` open the wizard password prompt (forbidden), which swallows the next keys up to Enter. Keys that spend a turn and so re-examine your square: `P`, `^`, `T`, `o`, `C`, `O`, a refused drop.

## 7. Clock, taxes, endings

- The only clock death is entering home after turn 40,000 (St:1317, 1353). No hunger. The bank's price for the Eye falls 700 per mobul from 250,000 to a floor of 50,000 (St:643).
- Home, shops, bank, college, altar, throne, fountain and the orb, wand and hand pickups refuse while a monster is adjacent (verified; O:319-346, 416-423, 732-734). Stairs, shafts, the dungeon exit and potion or scroll pickups never refuse (verified).
- Taxes: a win leaves 5% of its gold score as tax for the next game on the same scoreboard (Sco:394-395); until paid at the LRS the store and the bank are closed (St:307-318, 816-830). A fresh home has none.

## 8. Every monster (H = 0)

`blow` = dam + rnd(dam) + level before AC. `made on` = levels whose own `makemonst` returns it (M:1498-1528); treasure rooms and altars reach 2 levels deeper, `cre` and desecration 8 kinds higher. Dungeon levels replace 9% of rolls with a lemming. flg: s slow, f flies, i sees invisible, u undead, p spirit. Smart = INT 11+. All are generated asleep (section 2).

```
g name           Lv   AC    HP blow    INT     exp special   made on  flg | g name           Lv   AC    HP blow    INT     exp special   made on  flg
l lemming         1    0     0   2-2     3       1 -         DL1-4        | l lama nobe       7   14    36  15-21    6      70 -         DL7-9
G gnome           1   10     2   3-3     8       2 -         DL1-4    i   | o osequip         7    4    36  15-21    4      90 bite11-25 DL7-9
H hobgoblin       1   13     3   4-5     5       2 -         DL1-4    s   | r rothe           7   15    53  13-17    3     230 -         DL7-9    i
J jackal          1    7     1   3-3     4       1 -         DL1-4        | X xorn            7    6    63  15-21   13     290 -         DL7-9    i
K kobold          1   15     1   3-3     7       1 -         DL1-4    i   | V vampire         7    5    55  12-15   17     950 DRAIN     DL7-9    fu
O orc             2   15     5   6-8     9       2 -         DL2-4        | _ inv. stalker    7    5    55  14-19    5     330 -         DL7-9    s
S snake           2   10     3   4-4     3       1 -         DL2-4        | p poltergeist     8    1    55  17-24    3     430 -         DL8-10   p
c centipede       2   13     2   4-4     3       2 sting     DL2-4        | q disenchantr.    8    3    57  10-10    3     500 disench   DL8-10
j jaculi          2    9     2   4-4     3       1 -         DL2-4        | s shamb. mound    8   13    47  14-18    6     390 -         DL8-10
t troglodyte      2   10     5   5-6     5       3 -         DL2-4    s   | y yellow mold     8   12    37  13-16    3     240 -         DL9-11
A giant ant       2    8     5   4-4     4       4 sting     DL2-4        | U umber hulk      8    6    67  16-22   14     600 confuse   DL9-11   i
E floating eye    3    8     7   6-7     3       2 -         DL3-5    f   | k gnome king      9   -1   120  20-29   18    3000 -         DL9-11   i
L leprechaun      3    3    15   4-4     3      40 gold      DL3-5        | M mimic           9    9    57  17-23    8     100 -         DL9-11
N nymph           3    3    20   4-4     9      40 steal     DL3-5        | w water lord      9  -10   155  25-39   20   15000 gush26-40 wash
Q quasit          3    5    14   7-9     3      10 -         DL3-5        | D bronze dragon   9    5    90  19-27   16    4000 fire26-45 DL10-V5  f
R rust monster    3    5    18   4-4     3      20 rust      DL3-5        | D green dragon    9    4    80  14-17   15    2500 tail1-25  DL10-V5  f
Z zombie          3   12     9   7-9     3       7 -         DL3-5    u   | P purple worm     9   -1   130  23-35    3   15000 -         DL10-V5
a assassin bug    4    4    23   8-10    3      13 -         DL4-6        | x xvart           9   -2   100  24-37   13    1000 -         DL11-V5  s
b bugbear         4    5    24   9-12    5      33 bite6-15  DL4-6    i   | n spirit naga    10  -20   100  26-40   23   20000 any-of-10 DL11-V5  fip
h hell hound      4    5    20   7-8     6      33 fire9-23  DL4-6        | D silver dragon  10   -4   110  21-30   20   10000 fire26-45 DL11-V5  f
i ice lizard      4   11    19   8-10    6      23 tail1-25  DL4-6    s   | D platinum dr.   10   -7   150  26-40   22   25000 psi31-45  DL12-V5  f
C centaur         4    6    25   9-12   10      43 -         DL4-6        | u green urchin   10   -5    95  23-34    3    5000 -         DL12-V5
T troll           5    9    55  11-15    9     250 -         DL5-7        | D red dragon     10   -4   120  24-36   19   14000 fire26-45 DL12-V5  f
Y yeti            5    8    45  10-13    5      90 -         DL5-7        | 1 demon lord I   12  -40   150  33-52   20   50000 fire26-45 DL11-15  fi
d white dragon    5    4    65  11-15   16    1000 cold19-33 DL5-7        | 2 demon lord II  13  -45   200  39-63   22   75000 cold19-33 DL11-15  fi
e elf             5    3    25   9-11   15      33 -         DL5-7    i   | 3 demon lord III 14  -50   250  45-74   24  100000 disench   DL11-15  fi
g gel. cube       5    9    24   9-11    3      43 -         DL5-7        | 4 demon lord IV  15  -55   300  51-85   26  125000 confuse   DL11-15  fi
m metamorph       6    9    32  10-12    3      40 -         DL6-8    s   | 5 demon lord V   16  -60   350  57-96   28  150000 psi31-45  DL11-15  fi
v vortex          6    5    33  11-14    3      53 -         DL6-8        | 6 demon lord VI  17  -65   400  63-107  30  175000 psi31-45  DL11-15  fi
z ziller          6   15    34  10-12    3      33 -         DL6-8        | 7 demon lord VII 18  -70   450  69-118  32  200000 DRAIN     DL11-15  fi
F violet fungus   6   12    39  10-12    3      90 -         DL6-8        | 9 demon prince   19  -90  1000 100-179  40  500000 DRAIN     V1-5     fi
W wraith          6    3    36   8-8     3     300 DRAIN     DL6-8    fu  | 0 Lucifer        20 -120 32767 121-220 100 1000000 DRAIN     V5       fi
f forvalaka       6    3    55  12-16    7     270 -         DL6-8    i   |
```

The naga's "any-of-10" is one of rust, fire 9-23, fire 26-45, cold, drain, steal gold, disenchant, confuse, psionics, steal item, 10% each (M:417, 588-590). The stalker is drawn as a blank unless see invisible is running. The metamorph turns into a random kind from bronze dragon to red dragon when hit below 25 HP (M:1291-1293).

## Exploitable for SPEED

1. **Move by runs** (verified by experiment). A wall-ended run costs one key for the whole corridor and no square on it, the last included, is checked for a trap; any V5 trap door is otherwise death at 5/17 per step on it. V5 holds 1.47 hidden trap doors and 0.4 arrow traps among about 554 bare squares: a 40-step walk dies 3.1% of the time. `hazards.py runs` on the 20 canned V5 maps (600 random starts to the cure): 39.9 plain steps become **16.3 keys with 5.9 checked squares**. `plan_check.py`: 13 planned routes replayed on V3 with a trap door on every square the plan did not mark as checked: 13 arrived, 0 fell.
2. **Know the row before you run it.** A run does not stop for an unseen pit: it stops ON it (sandbox: fell). Read magic mapping first on V5, or run only along squares already seen.
3. **Time stop makes V5 inert** (verified by experiment): no trap, pit, elevator, altar or door acts, and the clock stands still. Nothing else works while it runs (no spell, swing, scroll, potion, stairs or pickup), so cast it last. End it on a square that shows an object (stairs, the cure) or on your arrival square (never trapped).
4. **Read stealth before the shaft and before every stair.** Without it 4-5 monsters are in the window on arrival and act before your first key, a prince among them on 6-30% of landings. With it a first visit is completely asleep.
5. **A level-1 character cannot be level-drained**, so a no-level line loses only 1 max spell point per prince drain and 1 point per ability per Lucifer drain; the blows still kill.
6. **Stairs and shafts always work with a monster adjacent and resolve before monsters move.** Home does not: clear the town spawn (one lemming-to-kobold every 120 turns from turn 80) before the door.
7. **The Aggravate lure costs one potion**: aggravate scroll (1,100), Lucifer steps, hold, take the cure, instant healing: Aggravate is 0 before monsters move again (verified).
8. HP to survive falls for certain: 58 on a V3 pit, 61 on a V4 pit, 24 or 25 on their trap doors (a pit does no damage 19 times in 101). Below that, steer the roll or use stairs; `hazards.py fall HP LEVEL` gives the odds.
9. Forced altar answer with no gold: `p` `j` (12% a sleeping-under-stealth monster, no Aggravate), not `i`. With a monster adjacent there is no prompt at all.
10. Dumb non-fliers (purple worm, green urchin, INT 3) walk into a visible pit or trap door between you and them and are gone.

## Exploitable for SCORE

1. **Keep what the score counts away from the three thieves of plusses and gold.** Disenchant takes 3 plusses from a random carried item (x1.4 per plus: the item drops to 36%); a naga does it 1 special in 10, lord III and the disenchantress every time. Carried gold above 32,767 is halved by a naga's gold special; banked gold scores the same and cannot be stolen. Counters: hold or stealth so nothing attacks, cancellation (stops every special below prince), AC 49 mutes the naga.
2. **A drain at CL 100 throws away everything above 339,999,999 experience.** The amulet of life preservation stops every drain; without it never stand next to an awake prince, vampire, wraith or lord VII, and note a naga drains 1 special in 10.
3. **Water lords on tap**: washing at any fountain makes one 15% of the time (asleep, 15,000 experience, never dries the fountain); 10% of washes cost `rnd(4 level + 2)` HP. AC 40 makes his blow and gusher harmless, AC 48 mutes the gusher. One kill is CL 12. He resists `sle` and `web`, so it is melee with the lance (hit chance: `combat.py tohit`).
4. Each live throne is one gnome king (29/101 per sit): 3,000 experience, 2,001-4,000 gold and an item, with the lance one hit.
5. Runs and time stop make looting V5 and DL15 safe from the bottomless traps; a carried wand of wonder covers pits and trap doors while fighting there.
6. Each scroll of life protection is one more death allowed during a farm (not HELL).
7. Monsters removed by pits, elevators or spheres give no experience: fight away from visible pits.

## Traps for the unwary

- Special plus blow in one turn: a dragon at low AC is 50-81 a turn, not 26-45; a prince drains and hits.
- Fire resistance is cosmetic. See invisible shows only stalkers. Cancellation is 6% against princes and Lucifer.
- A run stops ON pits, visible traps and elevators, and attacks a monster in its way once (5.6% of those swings wake a prince). A monster's hit also stops it, on an unchecked square that is then examined.
- Once a trap has been seen it fires every turn, and a run can no longer cross it.
- Every turn spent standing still re-rolls the square: resting, casting, `P`, `^`, a refused drop.
- Pit, trap door, shaft, chest and arrow damage kill at low HP; a new character dies on 2 V3 falls in 3.
- The V5 down elevator has no prompt and no counter but not stepping on `~` (time stop aside). Every `~` on V5 or DL15 is that elevator.
- Probing for a demon with a touch spell marks it as your target: it then hunts you through stealth. Use `mkw` or the missing fixture text instead.
- A refused gold drop is itself a turn on the trap: 5 in 17 it fires.
- Under time stop spells, swings, scrolls, potions, stairs and pickups all do nothing.
- Scare monster does not stop an adjacent monster attacking 1 turn in 9; against lord II and up it needs the hand of fear too and then works half the time.
- The cure can be stolen (naga), dropped down a pit, drunk at the prompt, or erased by a sphere.
- After a chase, stealth is not complete on the next revisited level (stale awake flags). Keep stealth up for the whole volcano and never let things walk.
- Clumsiness silently unwields and drops the lance; itching takes armour off every other turn.
- A canned-level door trap springs on the first failed open only; walking onto a door asks to open it.
- A lemming, kobold or any town spawn next to you blocks the home prompt, the shops and the bank.
- An altar asks again every examined turn; `i`, Esc and a gift under max(50, gold/10) all summon.
- `S` ends the game with a save; `-` opens the wizard password prompt and eats the keys that follow.
- Washing in the volcano without AC 40 or stealth puts an awake water lord (51-79 a turn at AC 0) next to you 15% of the time.

## Open questions

1. Runs have been tested in the sandbox only (real `L` keys, edited level). A counted game should confirm on V5 that a monster under stealth never interrupts a run, and how often real routes need checked steps.
2. Does the lab's walking kit (`pyularn/kit/nav.py walk`) step singly? If so a run-based walker for V3-V5 and DL15 is the tool to add; `hazards.py runs` gives the keys from a 17-row dump.
3. How often do stale awake flags matter on a real climb (V5 to V1 are all revisits)? Count awake monsters shown on arrival, with and without fighting on the level below.
4. Is the `mkw` probe worth its wall? On V3-V5 only walk-through-walls or a sphere removes the wall it builds.
5. Water-lord farm in a real game: turns per kill at the hit chance a CL 12-20 character has, against the 10% acid.
6. Can the shop's remove curse or instant healing be spared for the Aggravate lure in a speed line (gold and a town visit), against a window lure that costs nothing?
7. Which canned V5 maps let the whole cure approach be made of wall-ended runs? `hazards.py runs` on each map from each stair-side start would list them.

## Corrections (adversarial verifier)

Fifteen claims checked against the source and, where marked, by `experiments/hazards/verify_hazards.py`: the turn order; runs skipping `lookforobject`; the wall-ended run; time stop; special plus blow; mute AC; fire resistance; level drain and its blockers; naga theft of the cure; who moves and the stale awake flags; demon invisibility and the ways to find one; stairs before monsters; the trap table and HELL deaths; life protection; altar, fountain and curse removal. Eleven stood as written; four (time stop, the gold-drop test, mute AC, finding and scaring demons) were changed, in five places:

1. **Scare against lords** (section 3): "then 40%" was wrong. With hand of fear and scare together a lord II+, prince, Lucifer or platinum dragon is scared on 50% of turns (`rnd(10) > 5`, M:1113). Added: a scared monster still attacks 1 turn in 9 when adjacent, because its random step can pick your square (measured 10%; prince under both 54%).
2. **Touch-spell probe** (section 3, way b): was listed as a way to find a demon. It is a way to wake one: the resisted spell makes it the "last monster hit", which `movemonst` moves before the stealth test (M:1650-1663). Measured: 1,035 HP lost in 10 turns under stealth. Marked "do not use".
3. **Gold-drop test** (section 1): "costs one turn either way" hid the cost. A refusal ends the turn and the square is examined again, so the trap fires 5/17 (measured 15 of 60). Reworded; the claim that accepted gold is picked up on the next turn is right (measured).
4. **"AC that mutes"** (section 2): clarified that a muted special still comes 1 attack in AC (2% for a naga at AC 49), so AC alone does not make the cure or the plusses safe.
5. **Time stop** (sections 1 and Speed 3): added what the dossier left out and a route would trip on: every spell fails, melee does nothing, read, quaff, drop, eat, stairs and pickups are dead, and closed doors are walked through (measured). Removed the advice to prove the end square with the gold-drop test (`d` does nothing under time stop).

Added by the verifier (missed, within the topic): arrival squares are never trapped (`positionplayer`); the `~` rule by level (always death on V5 and DL15, always up on V2-V4 and DL11-14); the wand of wonder also cancels the bottomless pit and trap door; the "last monster hit" exception to stealth; drains also cut current HP and spell points; cancellation stops every naga special; curses are gone before the next monster move.

Not re-checked (left as the reader wrote them): the 30-seed census numbers other than the arrival-window table (re-run, same figures), the lair and treasure-room counts, shop prices, the `hazards.py runs` planner figures, and the sphere and spell self-kill odds that live in `combat-growth.md`.

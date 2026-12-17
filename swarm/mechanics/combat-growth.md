# Combat, levelling, spells and classes (source-verified)

Files are under `pyularn/`: **M** = `monster.py`, **S** = `spell.py`, **P** = `player.py`, **Sc** = `scroll.py`, **Po** = `potion.py`, **St** = `store.py`, **D** = `dungeon.py`, **O** = `object.py`. `rnd(n)` = 1..n, `rund(n)` = 0..n-1. CL = character level, H = difficulty (0 in a fresh `PYULARN_HOME`). All numbers are for H = 0 unless stated. "Sandbox" = a headless run that edited engine state to set the scene, for research only: `USER=agent PYTHONPATH=. python3 swarm/mechanics/experiments/combat-growth/sandbox.py [vpr_altar|sle_lance|dex_bug|cre|sum|tohit|vorpal|scare|clock|farm|farm_nohold|farm100|farm_parity]` (all of them: 10 seconds). The verifier's extra experiments are in the same folder: `verify.py [e1 ... e9]` (25 seconds).

Tool: `python3 swarm/tools/combat.py tohit|ac|spell|level|book|cre|test` (hit chance against any monster, what each monster can do to you and the AC that stops it, who resists a spell, level for an experience total, what a book or `cre` gives).

## 1. Your melee (M:1214-1299, 1182-1195)

- **To hit:** `tmp = monsterAC + CL + DEX + WC/4 - 12 - H`; the swing lands if `rnd(20) < tmp` **or** `rnd(71) < 5`. Chance = `1 - (1-p) x 67/71` with `p = clamp(tmp-1, 0, 20)/20`. The floor is **4/71 = 5.6%** whatever the monster (sandbox: 225 of 4,000). (verified by experiment) A high monster AC is easy to hit; demons are AC -40 to -120.
- **Damage:** `rnd(WC/2 + STR + STREXTRA - 12 - H) + 1`; if the bracket is under 1 it counts as 1, so 2 a hit. A level-1 Rogue with a dagger does exactly 2. (verified) Half-damage curse halves it (M:1319). `MOREDAM` is never set anywhere. A carried **orb of dragon slaying triples all damage, melee and spell, to the six dragons** (M:1339-1342).
- **WC** (P:900-934, wielded only): dagger 3, belt 7, shield 8, spear/staff of power 10, flail 14, axe 17, lance 20, longsword/Vorpal 22, 2-h sword 26, slashing/Slayer 30, sunsword 32, hammer 35, each plus its enchantment. Carried anywhere in the pack: ring of damage +plus+1, **belt of striking +2 x plus+2** (P:946-949), and they stack.
- Lemmings have 0 HP: any landed hit kills. They breed on a **miss** (40%, M:1296-1298) and on 2% of their moves (M:698-703), not on a hit as STRATEGY section 3 says. 1 experience each.
- A landed hit on a rust monster, disenchantress or cube takes 1 plus off the weapon; at -10 it disintegrates (M:1255-1280).
- No melee while time is stopped (M:1223).

## 2. Monsters hitting you (M:1399-1495), and AC

- Raw blow `dam = D + rnd(D) + level` (D = table damage, M:1435-1436). It lands if `dam + H + 1 > AC` or `rnd(AC) == 1`; you lose `dam - AC` (never below 0). **AC at or above a monster's maximum blow means it cannot hurt you with a normal attack.**
- A monster with a special attack uses it when `dam + H + 9 > AC` or 1 time in AC, **and then also makes its normal blow in the same move** (threshold 2 lower: `dam + H - 1 > AC`); only a leprechaun's or nymph's theft ends the move (M:1463-1481; `spattack` returns 1 for nothing else). AC comes off the special and the normal blow separately. `verify.py e1`, AC 0: red dragon 50-81 a move (mean 65), platinum 57-85, hell hound 16-31. (verified by experiment) Special damage, all minus AC (M:461-624): hell hound `rnd(15)+8`, dragon fire `rnd(20)+25`, white dragon and lord II cold `rnd(15)+18`, water lord `rnd(15)+25`, psionics (platinum, lords V-VI) `rnd(15)+30`, ice lizard `rnd(25)`, bugbear `rnd(10)+5`, osequip `rnd(15)+10`. Spirit naga picks one of ten specials at random (M:417, 588-590).
- **AC 45 makes every non-demon harmless to HP** (largest: 45; `verify.py e2`: 1,500 blows from each of the 56 kinds, 0 HP lost; platinum still averages 0.6 a blow at AC 40). (verified by experiment) Level drain, theft, rust and confusion still happen. Maximum raw blows: red dragon 36, platinum 40, lords I-VII 52/63/74/85/96/107/118, prince 179, Lucifer 220 (`combat.py ac`).
- AC sources (P:870-896, 942-945): leather 2, studded 3, ring 5, chain 6, splint 7, plate 9, plate armour 10, stainless 12, elven chain 15, shield 2, each plus enchantment; every **carried** ring of protection plus+1 (they stack); `pro` +2, altar +3, `glo` +10.
- Specials that ignore AC: level drain (wraith, vampire, lord VII, prince, Lucifer: M:499-513), rust, STR sting, gold and item theft, disenchant (lord III: up to -3 on a random carried item, M:541-566), confusion (umber hulk, lord IV).
- What blocks specials (M:441-459): **cancellation blocks every special of every monster below demon prince**; against princes and Lucifer it works 6% of the time. Staff of power carried: 75% against lords, wraith, vampire, prince (not Lucifer). **Amulet of life preservation carried: no level drain at all** (M:500-502; `verify.py e9`). (verified by experiment) A prince's drain also takes 1 maximum spell point; Lucifer's takes 2 levels, 2 spell points and 1 off each of STR, INT, WIS, CON, DEX. Undead protection or the cube: undead specials off and their blows halved.
- **Slayer wielded:** a demon's blow becomes `rnd(5) x dam / 10` (10-50%, M:1442-1445). (verified) Spirit protection or the scarab halves naga and poltergeist blows.
- Invisible player: monsters without infravision miss 19 times in 33 (M:1422-1427). Infravision: gnome, kobold, bugbear, elf, forvalaka, rothe, xorn, umber hulk, gnome king, naga and **every demon**.
- Charm (`chm`): monsters below lord I except platinum do nothing when `rnd(30) + 5 x level - CHA < 30` (M:1429-1433).
- Who moves (M:1609-1679): without stealth, every monster within 5 columns and 3 rows (10 and 5 under Aggravate), asleep or not; with stealth, only awake ones. The "last monster hit" always moves. Slow kinds move only on even clock turns (hobgoblin, troglodyte, ice lizard, metamorph, stalker, xvart; M:1087-1089). Kinds with INT above 10-H path round walls up to 17 steps; the rest step straight at you (M:1119).
- A walking monster that enters a pit or trap door (non-fliers), an elevator or a teleport trap (non-demons) is removed or moved, with no experience (M:753-786). A metamorph under 25 HP becomes a random dragon or worse (M:1291-1293); trolls regenerate.

## 3. Experience, levels, HP, spell points

- Level thresholds (P:211-224): CL2 10, then doubling to CL14 = 40,960; CL15 100,000; 16 200,000; 17 400,000; 18 700,000; 19 1M; +1M a level to 24; +2M a level to 71 (100M); then see `score-wealth.md`. Level cap 100, **experience has no cap** (P:691-695). (verified)
- One kill is enough: xvart 1,000 = CL8; green dragon 2,500 = CL9; **bronze dragon 4,000 or green urchin 5,000 = CL10**; silver 10,000 = CL11; red dragon 14,000, purple worm 15,000, naga 20,000 = CL12; platinum 25,000 = CL13; lord I 50,000 = CL14; lords III-IV = CL15; **prince 500,000 = CL17** (all from 0 experience). (verified) At difficulty H kill experience is `7 x exp/(7+H) + 1`, HP x(6+H)/6, damage x(6+H)/5, AC -H (`ularn_game.py:194-209`).
- Per level gained (P:695-701): max HP `+ rnd(3) + rnd((CON-H)/2)`, and `+ CON/4` more while the new level is below 7-H; max spell points `+ rund(3)` (mean 1). Rogue: about 7 a level to CL6, 5 after.
- HP regeneration (P:1457-1463): `REGEN` points every `23 + 2H - CL` turns, every turn from CL 22+2H. `REGEN` = 1 + (plus+1) per carried regeneration ring + 5 x (plus+1) per ring of extra regeneration (P:950-953).
- Spell points: 1 every `101 + 4 x (H - CL - ENERGY)` turns (P:1468-1472): 97 turns at CL1, every turn from CL + ENERGY = 25. Nothing regenerates while time is stopped (P:1435-1440).
- Pack size `15 + CL/2` slots, cap 26 (P:966).
- Level perks (P:709-733): 94 walk through walls, 95 invisibility, 96 fire resistance, 97 cancellation, 98 haste, 99 stealth and spirit protection, each for 99,999 turns; 100 knows every spell. **A perk is given only for the level a gain ends on**: one gain that crosses several levels skips the perks in between (`verify.py e5`: 93 to 96 gave no walls or invisibility; 97 to 100 gave no haste and no stealth). (verified by experiment) Levels are 1M or more apart from CL19, so 500,000-experience kills land on every one. CL100 sets every spell's counter to 1: extra copies of `gen`, `alt`, `per` are lost. Fire resistance changes only the message: the damage is taken in full (M:468-473; `verify.py e6`).
- Level drain sets experience to `skill[CL-1] - 1` (P:685-688): at CL100 it throws away everything above 339,999,999 (`verify.py e9`: 5,000,000,000 became 339,999,999 after one prince blow). (verified by experiment)

## 4. The eight classes (P:351-421)

| Key | Class | STR INT WIS CON DEX CHA | HP | SP | Spells | Kit (slot a, b, c) |
|---|---|---|---|---|---|---|
| a | Ogre | 18 4 6 16 6 4 | 16 | 1 | mle | 2 potions, each a random one of sleep, healing, raise level, increase ability, wisdom, strength |
| b | Wizard | 8 16 16 6 6 8 | 8 | 2 | mle, chm | potion of treasure finding; 2 scrolls, each a random one of enchant armour, enchant weapon, enlightenment, blank, create monster, create artifact |
| c | Klingon | 14 12 4 12 8 3 | 14 | 1 | ssp | studded leather (worn); 1 random potion as the Ogre's |
| d | Elf | 8 14 12 8 8 14 | 8 | 2 | mle | leather (worn); 1 random scroll as the Wizard's |
| e | Rogue | 8 12 8 10 14 6 | 12 | 1 | mle | leather (worn), dagger (wielded), **scroll of stealth** |
| f | Adventurer | 12 12 12 12 12 12 | 10 | 1 | pro, mle | leather (worn), dagger (wielded) |
| g | Dwarf | 16 6 8 16 4 4 | 12 | 1 | pro | spear (wielded) |
| h | Rambo | 3 3 3 3 3 3 | 1 | 0 | mle | **lance of death** (wielded); cannot sell it (St:994) |

The random items are rolled from the seed before the first key (P:499). Rambo has 0 spell points ("You don't have any spells!", S:1481) and gains 2-4 HP a level. Spell success (S:848): `22/23 x min(INT,18)/18`: INT 4 = 21%, 12 = 64%, 14 = 74%, 16 = 85%, 18+ = 95.7% (never 100%). (verified)

## 5. College (St:396, 485-587): 250 gold a course, each once

a Fighter I +2 STR +1 CON, 10 mobuls; b Fighter II (needs a) +2 STR +2 CON, 15; c Wizardry +2 INT, 10; d Applied Wizardry (needs c) +2 INT, 20; e Psychology +3 CHA, 10; f Faith +2 WIS, 10; g Dance +3 DEX, 10; h History +1 INT, 5. Keys: on the college `g`, the letter, `Esc`. Every course also **restores HP and spell points to full**, ends blindness and confusion, and runs every timed effect down by the course time (St:566-587): stealth, hold and haste are lost. All eight: 9,000 turns for +4 STR, +5 INT, +3 DEX, +3 CON. (verified) A course runs timers out through the normal expiry code, so **`dex` cast just before a course pays its second +3 at once: +6 DEX a course for 1 spell point, which the course refunds** (`verify.py e7`: 14, 20, 26 over two courses). (verified by experiment) Eight courses: +48 DEX, +51 with Dance. A forward time warp does the same.

## 6. Spells

Cast: `c` + three letters (+ a direction `hjklyubn`). **Every cast costs 1 spell point** (S:1496), also when it fizzles, when the level gate refuses it, and when time is stopped (S:843-855). (verified) A code you do not know costs nothing but **asks again and reads the next three keys as a code** until `Esc` (S:1503; `verify.py e8`). Gate: castable only if `3 x CL + 2 >=` spell number: CL1 spells 0-5, CL2 to 8, CL3 to 11, CL4 to 14, CL5 to 17, CL6 to 20, CL7 to 23, CL8 to 26, CL9 to 29, CL10 to 32, CL11 to 35, CL12 all.

Three delivery kinds: **touch** (adjacent square, no to-hit roll, S:530-600), **ray** (runs until its damage is used up, losing what each monster absorbs and 3 a square; breaks walls at 50+ damage except on V3-V5, doors at 40+, turns a statue into a book 50% at 45+, S:1257-1392), **ring** (all 8 neighbours, S:679-724).

| # | Code | CL | Effect (line in S) |
|---|---|---|---|
| 0 | pro | 1 | +2 AC, +250 turns a cast (861) |
| 1 | mle | 1 | ray `rnd(2CL+2) + CL + 3` (868) |
| 2 | dex | 1 | +3 DEX for 400 turns, **and +3 more when it ends** (876; P:1508-1511) (verified by experiment) |
| 3 | sle | 1 | touch, `rnd(3)+1` full hits = that many x (WC/2 + STR + STREXTRA - 12 - H); **10,000 with the lance wielded** (884; M:1189) |
| 4 | chm | 1 | charm for +2 x CHA turns (891) |
| 5 | ssp | 1 | ray `rnd(10) + 15 + CL` (897) |
| 6 | web | 2 | touch, `rnd(3)+2` full hits; 10,000 with the lance (904) |
| 7 | str | 2 | +3 STR for 151-250 turns (911) |
| 8 | enl | 2 | shows 31 x 11 squares (919) |
| 9 | hel | 3 | heals `20 + 2CL` (950) |
| 10 | cbl | 3 | cures blindness |
| 11 | cre | 3 | makes monster `makemonst(level+1) + 8` beside you, **asleep** (969; M:1156) (verified by experiment) |
| 12 | pha | 4 | touch `rnd(20) + 20 + CL` if `rnd(11) + 7 <= WIS` (972) |
| 13 | inv | 4 | invisible `12 + 128 x sum(plus+1 of carried amulets)` turns (981): 780 with the shop amulet |
| 14 | bal | 4 | ray `rnd(25+CL) + 25 + CL` (992) |
| 15 | cld | 5 | ray `rnd(25) + 20 + CL` (998) |
| 16 | ply | 5 | touch: becomes a random monster 1-64 with full HP (727-768) |
| 17 | can | 5 | cancellation `5 + CL` turns (1009) |
| 18 | has | 6 | haste `7 + CL` actions (1014) |
| 19 | ckl | 6 | ring `30 + rnd(10)` (1020) |
| 20 | vpr | 6 | 3 x 3 round you: walls go (not V3-V5), statue becomes a book of this level, xorn and troll take 200, **an altar makes 4 demon princes and stays** (442-527) |
| 21 | dry | 7 | touch `100 + CL` (1030) |
| 22 | lit | 7 | ray `rnd(25) + 20 + 2CL` (1035) |
| 23 | drl | 7 | touch `2 x min(HP-1, maxHP/2)`; you lose half of that (1041) |
| 24 | glo | 8 | +10 AC, +200 turns; -1 INT a cast (1048) |
| 25 | flo | 8 | ring `32 + CL` (1057) |
| 26 | fgr | 8 | **1 in 151 you die**; else touch 2,000 if `WIS > rnd(10) + 10` (1064) |
| 27 | sca | 9 | scare `rnd(10) + CL` turns (1080) |
| 28 | hld | 9 | hold `rnd(10) + CL` turns (1093) |
| 29 | stp | 9 | time stop `rnd(20) + 2CL` actions (1098) |
| 30 | tel | 10 | touch: monster goes to a random square at full HP (603-633) |
| 31 | mfi | 10 | ring `35 + rnd(10) + CL` (1108) |
| 32 | mkw | 10 | wall on an empty adjacent square (636-676) |
| 33 | sph | 11 | sphere of annihilation; **1 in 23 you die** without the talisman; -1 INT (1120) |
| 34 | gen | 11 | genocide one kind, numbers 1-56; forgotten after the cast; -1 INT (1137; 771-829) |
| 35 | sum | 11 | 70% touch 150 (**the direction is asked only in this case**); 25.5% nothing; 4.5% you lose 31-70 (1144) (verified) |
| 36 | wtw | 12 | walk through walls `rnd(10) + 5` turns (1158) |
| 37 | alt | 12 | alter reality; forgotten; -1 INT (1164) |
| 38 | per | 12 | **+99,999 turns on every running timed effect**; forgotten; -1 INT (1240; P:1602-1614) (verified) |

**Learning.** A book teaches one spell rolled when read (Sc:310-336): book level 1 gives spells 0-4, level 2 (and the shop book, 2,000 gold) 0-7, level 3 0-11, level 4 10-15, 5 10-20, 6 10-24, 7 10-28, 8 10-30, 9 10-32, 10-14 up to 33-37, **15 and deeper (DL15 and all volcano) 10-38, 1 in 29 each**. (verified) 1 read in 10 gives +1 INT. Reading the same spell again raises a counter, so `gen`, `alt`, `per` can be cast once per copy. **Brass lamp** (O:353-412; first of the one-per-level uniques, 7/120 per new level from DL1, D:516-528, 681-685): rub `r`: 10% lose half your HP + 1; otherwise a genie if `rnd(100) + CL/2 > 80` (18% of rubs at CL1) and **you type any spell code**; after a rub with no genie the lamp vanishes 14% of the time (verified), and then a new lamp can be made on a later new level (O:404). The prompt returns every turn; unsteered 61% of lamps give a spell. A rub at 1 or 2 HP can kill. CL100 knows all.

**Resistances** (table S:194-328; `combat.py spell CODE`). A resisted touch or ray is wasted and makes the target the "last monster hit". Resist `sle`: eye, zombie, cube, fungus, wraith, xorn, poltergeist, disenchantress, mold, water lord, naga, silver, platinum, all demons. Resist `web`: hell hound, ice lizard, cube, metamorph, vortex, vampire, stalker, poltergeist, mold, mimic, water lord, green/silver/platinum/red dragon, naga, all demons. Missiles (`mle`): 19 kinds including every dragon but white, naga, xvart, gnome king, all demons. **What works on demons:** `bal`, `cld`, `lit` on lords and princes (10% of rays come back at you, S:1315), `sum` on everything including Lucifer, `flo` on Lucifer (`verify.py e3`, Lucifer held, caster CL40: 24 of 40 `sum` casts hit for 150 each; `flo` took `32 + CL` = 72 a cast; ten `cld` rays all came back; `sandbox.py sum` prints his HP unchanged because he drains the caster below CL11 first) (verified by experiment), `drl` on lords VI-VII. Every ray at Lucifer comes back. At 150 a hit and 67% of casts, Lucifer's 32,767 HP is about 330 `sum` casts. The table has 38 columns for 39 spells and is shifted by one from `mkw` on, which is why `sum` works on Lucifer.

## 7. The overpowered tools, exactly

- **Lance of death** (shop 200,000, page 1 `t`, St:111). Only when wielded (P:898, 917-919): every landed hit is 10,000 on a non-demon. On demons it is 300 (M:1356-1358): **lords I-IV (150-300 HP) die to one landed hit, V-VII to two**, a prince to four (sandbox). **`sle` and `web` use the same 10,000 with no to-hit roll** (sandbox: red dragon and purple worm dead in one cast at CL2), and a spell is not cut to 300, but all demons resist both. (verified by experiment) `web` is also resisted by green and red dragons; `sle` is not. `sle` comes from a DL1 book (1 in 5), a DL2 or shop book (1 in 8) or the lamp.
- **Slayer** (never in the shop; made with a new level from DL10 on, chance 14% + 1% per level deeper: V1 20%, V5 24%, 71% over V1-V5, D:516-535, 699-703). Carried: +10 INT (P:1014). Wielded: WC 30, **any landed hit on a demon is 10,000** (M:1359) and demons hit for 10-50%. (verified) Chance per new level at H = 0: 14% on DL10 rising 1% a level; 66% over DL10-15, 90% over DL10-V5. It does not help you land the hit: 5.6% a swing until CL + DEX + WC/4 passes 104, certain at 123 (`combat.py tohit`).
- **Vorpal blade** (7/120 per new level, any level). 1 landed hit in 20 kills outright any monster with a head except water lord, naga and demons (M:1348-1354). **Bug: it never beheads when it is in pack slot `a`** (`c[WIELD] > 0`; sandbox 0 of 400 in slot a, 16 of 400 in slot b). (verified by experiment)
- **Sphere of annihilation** (`sph`; `sphere.py`). Appears on the adjacent square, moves 1 square per monster phase for `rnd(20)+11` moves, changes direction with chance `2/max(7, INT/2)` a move (396). It removes every monster (**no experience**), object and **wall, on any level including V3-V5** it enters (265-283), kills you on contact (245-252). Demons dispel it (209-219); with the **talisman of the sphere** carried they are destroyed instead, Lucifer 70% (M:729-745), and you are immune. A disenchantress, running cancellation, or a second sphere turns it into a 5 x 5 blast that also ends hold (56-120, 222-263).
- **Genocide** (`cgen`, number, Enter; `*` lists). Removes one non-demon kind for the game and re-enters the level. A created or spawned monster of a genocided kind becomes the next kind up, as far as lord I (M:1140-1141, 1521-1522).
- **Time stop** (`stp`, 19-38 actions at CL9, 25-44 at CL12, cast included). Monsters, spheres, spawns, the clock and every other timer stand still (M:1594, P:1435-1440). **The cast itself and a recast on the action after it ends cost 0 game turns** (sandbox: 29 actions, clock +0; recast +0). (verified by experiment) While it runs: no melee, no spell works, no read, quaff or drop, no object prompt (O:289), so no stairs or pickup until it ends (stairs have no key of their own). Traps do not fire while it runs either (they are in the same object code), and the DL1 exit square to town does work (it is in the move code, P:632). On the action it runs out, the object prompt for your square comes first, then monsters take one move, then your key (`ularn.py:692-702`; sandbox: an awake dragon stood still for 28 actions and stepped once at the end). Spell extension, permanence and time warp cannot lengthen it (no reading while it runs; it is not in the timer list).
- **Permanence** (`per`). Adds 99,999 to all 28 timers that are running (P:261-290): stealth, hold, haste, invisibility, globe, protection, scare, cancellation, walk through walls, giant strength, heroism, and also aggravate, haste monsters, half damage, blindness, confusion, itching, clumsiness.
- **Walk through walls** (`wtw`, stacks). Monsters still hit you inside a wall (M:855); `Z` cannot kill you while it runs (`dungeon_obj.py:497-502`).
- **Hold monsters** (scroll +30, shop has 2; `hld`). No monster moves at all, Lucifer and the "last monster hit" included (M:1606). **Any landed hit or damaging spell of yours sets it to end that turn** (M:1331-1336); misses, resisted spells and the annihilation scroll do not. (verified) Spell extension (shop, 5,000) doubles it.
- **Stealth** (scroll 251-500 turns, shop has 2 at 3,000; CL99). Monsters that are asleep never move (M:1665-1679); everything is asleep until it is hit, has moved, or is a rothe, poltergeist or vampire made by a create spell (M:1156-1160). A miss does not wake. (verified) Monsters that moved before you read it stay awake, so read it before arriving. Aggravate overrides it. Not doubled by spell extension (Sc:128-140).
- **Haste self** (`has`; speed drug 200 + CL). Monsters move only on every second action (M:1598-1600) and the clock advances every second action (P:1446-1454). (verified by experiment) Timers, HP and spell points still tick every action, so they run twice as fast against the clock.
- **Scare** (`sca`). Scared monsters step at random, so one beside you still hits 1 time in 9 (M:1052-1073). With the **hand of fear** carried the whole counter is tripled on every cast (S:1085-1088; sandbox: 32, 131, 434, 1,358, 4,118, 12,401). (verified by experiment) The hand alone scares 40% of the time. Lords II-VII, princes, Lucifer and platinum dragons need hand and spell together, then 50% (M:1094-1114).
- **Pulverization scroll** (shop 6,100, one): a 150-damage `lit` ray. Adjacent, it kills every volcano non-demon at H = 0, the 150-HP platinum dragon included (STRATEGY section 6 is right only for H >= 1). (verified) The ray loses 3 a square, so a 120-HP red dragon dies up to 11 squares away. Aimed at a demon it comes back 10% of the time for up to 147. **Annihilation scroll** (found only): every adjacent non-demon dies with full experience; demons are halved (S:1395-1441).
- **Small permanent gains:** `dex` +6 DEX per 400-turn cycle (sandbox 14, 17, 20); heroism +11 all for 250 turns then **+1 kept** (sandbox); giant strength +21 for 700 then +1 kept (P:1490-1529).

## 8. The demon-prince farm (new)

`vpr` cast on or next to an altar creates 4 demon princes on free squares round you and leaves the altar in place (S:506-512). They are asleep; under stealth they never move. Sandbox: 4 princes a cast, 8 after two, altar intact, no HP lost in 30 turns, no Aggravate. (verified by experiment) **Stand next to the altar, not on it:** on the altar the pray/desecrate/ignore prompt returns as soon as no monster is adjacent (O:318-321), and STRATEGY section 4 lists what a wrong answer costs (Aggravate ends the protection of stealth). With Slayer each landed hit kills one: **2,000,000 experience per spell point**. `cre` (CL3) does the same one monster at a time on DL11+ and in the volcano: red dragon, lords I-VII or prince, 1 in 9 each, mean 154,333 (sandbox, 900 casts, none awake). (verified by experiment) On DL11-15, 9% of casts make a jaculi instead (the lemming roll, M:1524-1526); the volcano has no such roll.

The catch: the square of your last kill stays the "last monster hit" (M:1657-1663), and a monster created on it moves every turn, stealth or not. Sandbox without a counter: 1,267 HP lost and levels drained. (verified by experiment) Counter used in the sandbox: cast `hld`, cast `vpr`, kill the prince on the last-kill square first (that hit ends the hold), then the rest. A miss is harmless while the hold lasts.

- Sandbox, CL30 with sure hits: 60 batches, 352 turns, +116M experience, CL30 to CL77, no damage.
- Sandbox, as a CL100 Rogue has it (DEX 14, Slayer +0 = 90.6% a swing, level-98 haste, level-99 stealth, natural spell points): 150 batches, 942 actions, 1,845 keys, **471 game turns, +294M: 624,000 experience per game turn**, no HP lost, spell points never below 28.
- Sandbox, no `hld`, haste parity instead (cast `vpr` only when the haste counter is odd, so monsters skip the next pass; needs sure hits, DEX 16): 150 batches, 443 game turns, 664,000 per game turn, no HP lost. A fizzled cast flips the parity; the script waits one action when it is wrong.
- Needs: `vpr` (CL6; book level 5+, lamp, or CL100) and `hld` (CL9), Slayer, stealth for the whole session, an altar (0-2 per level, every level). Below `CL + DEX + WC/4 = 104` (CL83 for a Rogue with DEX 14 and Slayer +0) the hit chance is 5.6%: 2M per 74 swings, slower than a dead throne from CL25. The `dex`-and-course trick (section 5) moves that point to about CL32.

## 9. Getting strong: what each step costs

Dungeon grinding does not pay: DL1-3 kills are 1-4 experience each and CL10 needs 2,560. A level-1 Rogue hits a kobold 86% of the time for exactly 2 (they have 1-5 HP), and `mle` does 5-8.

| Want | Cheapest sources (gold is shop price) |
|---|---|
| CL10+ | one V1 kill (section 3); raise level potion 5,200 (one); dead throne 4/101 a sit; fountain 1% |
| A sure kill at CL1 | pulverization 6,100; lance 200,000 + `sle`; annihilation scroll (found) |
| AC 45 | stainless plate 26,000 (12) and shield 1,500 (2), both to +9 by prayer = 32; `glo` +10; `pro` +2; altar +3; ring of protection 1,500 (+2, more by prayer) |
| Full HP and spell points at once | any college course (250 gold, 500+ turns); instant healing 3,700 (three) for HP |
| Never fizzle more than 4.3% | INT 18: carried Slayer +10, ring of cleverness 1,200 (+2), courses c, d, h (+5), learning potion 2,000 (+1) |
| Damage without the lance | giant strength 2,000 (two): +21 STR for 700 turns; sunsword 50,000 (WC 32); `sle`/`web` multiply it by 2-5 with no to-hit roll |
| Spell points back every turn | CL + (plus+1 of each carried energy ring, 1,800) >= 25 |

Class choice in this topic: **Rogue** for the stealth scroll (251-500 turns in which nothing asleep can act) and DEX 14 (best to-hit); **Wizard** for 85% casts and 2 spell points but 8 HP and no armour; **Ogre** for STR 18 (2-7 a hit unarmed) but 21% casts; **Rambo** only if the lance must be in hand before any gold exists.

## Exploitable for SPEED

1. **Nothing in the volcano has to be fought.** Under stealth a swing that misses changes nothing; only a landed hit that does not kill wakes its target. Levels are wanted for three gates only: CL9 `hld` and `stp`, CL10 `Z`, CL12 `wtw` and `per`.
2. **One kill gives the gate.** Any V1 sleeper except xvart and green dragon is CL10+ (section 3). V1 holds 11-22 of bronze/green/silver/platinum/red dragon, purple worm, xvart, naga, urchin, 1 in 9 each, plus 1 prince (D:740, 770-778). Ways to make that kill, by turns: pulverization scroll, 1 action, certain (6,100 gold); lance + `sle`, 1 action whenever the cast succeeds (64% for a Rogue), on red dragon, purple worm, bronze, green, xvart, urchin; lance melee as a CL1 Rogue: bronze 62% a swing, green 58%, worm 34%, xvart 29%, red or silver 20%, urchin 15%, platinum and naga 5.6%; Slayer on a sleeping demon, 17.75 swings on average, CL17 from a prince.
3. **Time stop makes walking free on the clock**, cast included; recast as it ends. 12 spell points at CL12 buy about 400 clock-free actions, with one monster move between casts. (verified) Stand on the stairs or the cure while it runs out: the prompt comes before monsters move.
4. **Haste halves the clock** for everything; `has` at CL6, and `per` makes it last the game.
5. **`per` with stealth running = stealth for the rest of the game** (and hold until your next landed hit).
6. A lamp genie gives the exact spell you need (`stp`, `hld`, `per`, `wtw`); 18% a rub at CL1 and steerable. A volcano book is a 1-in-29 roll made when it is read, so steer the read.
7. The shop's raise level potion (5,200) and a dead throne are the only levels that need no kill; the college costs 500-2,000 turns a course and wipes stealth.
8. Rambo owns the 200,000-gold lance at turn 0 but has 1 HP, no stealth and no spell points; a Rogue who sells one V1 chest or book can buy it (`score-wealth.md`).
9. Lords I-IV die to one lance hit and are worth CL14-15, but they exist only on DL11-15 or from `cre` and desecration.

## Exploitable for SCORE

1. **The prince farm, after CL100: about 624,000 experience per game turn** (section 8), against 90,000 for the desecration farm in `score-wealth.md`, with no Aggravate and no crumbling altar. 30,000 turns of it is on the order of 18 billion. CL100 supplies `vpr`, `hld` and a spell point every action; stealth and haste come from landing on CL99 and CL98 (section 3), 99,999 actions each and not renewed. You still need Slayer and an altar. Nothing caps experience or the score (`scores.py:185-227`).
2. **Carry the amulet of life preservation before farming** (made with a level from DL5 on, 14% each): one drain at CL100 resets experience to 339,999,999. Cancellation does not stop a prince's drain.
3. Raise the hit chance before CL100: +1 per point of CL, DEX and WC/4. `dex` every 400 actions (or one college course, section 5) is +6 DEX each time for 1 spell point (stop before casting `per`, which freezes the cycle); ring of dexterity +9 by prayer is +10; a carried belt of striking +9 is +20 WC = +5; Slayer +9 is +2. Certain hits on a prince need CL + DEX + WC/4 >= 123.
4. Start the farm early if Slayer, `vpr`, `hld` and a stealth scroll are in hand at CL9: the first prince is CL17, 4 batches are CL25, where spell points return every 4 turns or faster.
5. `cre` plus the lance is the fallback without Slayer or an altar: red dragon and lords I-IV die to one landed hit (mean 73,000 for those five); leave lords V-VII and princes asleep and move on when the 8 squares fill.
6. Vorpal (not in slot a) beheads sleeping dragons, worms and gnome kings without the lance.
7. A hand of fear plus a few `sca` casts gives scare for the rest of the game.

## Traps for the unwary

- **A fizzled or refused cast leaves the queued direction key to be read as a move or an attack.** Send the direction only after "In What Direction?".
- **The last-kill square** (section 8): anything created on it, or the survivor of a resisted spell, moves every turn through stealth and from any distance.
- Any landed hit or damaging spell ends hold for everything; so does a sphere blast.
- `per` also makes Aggravate, haste monsters, half damage, blindness, confusion, itching and clumsiness last 99,999 turns. Check the effects list first.
- A college course, or a time warp that goes forward, cancels stealth, hold, haste and globe on the spot.
- `fgr` kills you 1 cast in 151, `sph` 1 in 23, `Z` 2 in 151; `sum` costs 31-70 HP 4.5% of the time; `drl` always costs HP. Only a scroll of life protection (found only) revives, once per scroll (`scores.py:769-797`).
- `glo`, `sph`, `gen`, `alt`, `per` each cost 1 INT; under INT 18 every spell fizzles more often.
- `sum` asks for a direction on only 70% of successful casts: a direction key sent blind is a melee swing or a step the rest of the time.
- A dragon or hell hound breathes and bites in the same move: plan HP for both (red dragon up to 81 at AC 0).
- Knowing a spell is not enough: below its level it prints "You seem inexperienced" and the spell point is gone.
- Casting anything while time is stopped wastes the spell point.
- A ray aimed at Lucifer always returns and hits you for its damage less 3 a square travelled; 10% of rays at any demon do. That includes the pulverization scroll (150).
- A touch spell cast at a mirror hits you (`sle` and `web` put you to sleep instead) (S:553-582).
- A sphere erases the cure if it rolls over it, gives no experience, and wanders more at low INT.
- `vpr` beside an altar without stealth is four awake princes (100-179 a blow each). `vpr` beside a throne silently uses it up.
- `ply` can turn a jackal into a demon prince (1 in 64) or any lord.
- Scared monsters still hit 1 time in 9; invisibility does nothing against demons; cancellation is 6% against princes and Lucifer.
- The Vorpal blade in slot `a` is a plain +0 longsword.
- Hitting a rust monster, disenchantress or cube costs the wielded lance or Slayer a plus each time.
- The lance in the pack does nothing; neither does Slayer except +10 INT.
- STRATEGY corrections: INT 18 does not mean "never fizzles" (4.3% always); a naga is 1 hit in 18 swings until CL + DEX + WC/4 reaches 34, and 1 in 3.4 only at 38; lemmings breed on misses.

## Open questions

1. The farm has only been run in the sandbox, in an empty room. A real game must show: Slayer found and an altar reached; that the first batches survive at 5.6% a swing on one stealth scroll; and what the volcano spawn timer (one sleeping monster every 56 turns on V1, `ularn.py:723-727`) does over thousands of turns.
2. Can a line afford the keys? 624,000 a game turn is about 160,000 a key; 30,000 turns is about 120,000 keys.
3. Does stepping onto the last-kill square before the next `vpr` (so nothing can be created on it) work as a counter without `hld`?
4. How many keys does it cost to steer a V1 level so that it holds Slayer (20%) and an altar (67%) near the landing square?
5. Is SPEED measured on the clock? If so, `stp` is the main speed tool from CL9 and its only cost is spell points; if in key presses, it is worthless.
6. Is the seed fixed or chosen? An Ogre has a 1-in-36 seed with two raise level potions, and a Wizard's scrolls can be two create artifact.
7. Real-game check that `sle` with a bought lance one-shots a sleeping red dragon or purple worm at CL1 with the Rogue's 64% cast chance, and that the kill does not wake its neighbours.

## Corrections (adversarial verification pass)

Checked against the source and by `verify.py` (same folder as `sandbox.py`); every sandbox scenario was re-run and reproduced its numbers.

1. **Wrong, fixed (section 2):** a special attack does not replace the normal blow. The monster does both in one move; only theft ends the move. Measured at AC 0: red dragon 50-81 a move, not 24-45.
2. **Wrong, fixed (SCORE 1):** CL100 does not supply stealth and haste. Those are the CL99 and CL98 perks, given only when a gain ends exactly on that level, and they last 99,999 actions.
3. **Narrowed (section 2):** "AC 45 makes every non-demon harmless" holds for HP only; confirmed by 84,000 blows.
4. **Reworded (traps):** a returned ray does its damage less 3 a square, not full damage. The naga line said "about 38"; the floor ends at 34.
5. **Reworded (section 8):** "below about CL80" replaced by the exact condition `CL + DEX + WC/4 >= 104`.
6. **Re-sourced (section 6):** the Lucifer `sum` figure now rests on `verify.py e3`; the bundled `sandbox.py sum` prints his HP unchanged and does not show it.
7. **Added:** level perks are skipped by multi-level gains; fire resistance does nothing; `dex` plus a college course is +6 DEX at once; orb of dragon slaying triples damage to dragons; an unknown spell code re-prompts and eats keys; `sum` asks a direction only 70% of the time; `cre` on DL11-15 gives a jaculi 9% of the time; stand next to the altar when farming; Slayer odds from DL10; a vanished lamp can be made again; traps and the town exit under time stop.
8. Not checked here (other dossiers own them): sphere of annihilation details, shop stock and prices, `Z`, the score formula, and the farm's 624,000-a-turn rate beyond re-running its sandbox. No real game has run the farm yet.


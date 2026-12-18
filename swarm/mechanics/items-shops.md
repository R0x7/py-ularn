# Items, shops and town buildings

Read from the source (`pyularn/`), file:line given per rule. "Lab" = a headless run that edited engine state to set the scene (`swarm/mechanics/experiments/items-shops/sandbox.py`); evidence about rules, not legal play. Tool: `swarm/tools/shop.py` (`list` = every store row with key, price, stock, resale; `keys ITEM*N ...` = the exact key string for a purchase and its cost; `book LEVEL` = spells a book can teach). Sale values, the altar, bank interest and the score formula are in `score-wealth.md` and are not repeated here.

A second agent tried to refute the claims a route would lean on. "(verified)" = the code was re-read and agrees; "(verified by experiment)" = also run headless, scripts in `swarm/mechanics/experiments/items-shops/verifier/` (`v1.py`..`v5.py`, sandbox: they set engine state). What changed is listed under Corrections at the end.

## 1. Carrying, wearing, keys

- **Pack slots:** `15 + level//2`, max 26 (player.py:966, 1222) (verified). The store tests "pack full" before gold (store.py:362-364); the pad tests gold first, then the pack (store.py:1268-1271).
- **Weight** (player.py:1379-1416): gold `gold//1000`; stainless/plate armor 40; plate mail 35; hammer 30; chest `30+arg`; splint 26; chain, battle axe, 2-h sword 23; longsword, staff, sunsword, ring mail, flail 20; elven chain, slashing, lance, Slayer, studded 15; leather, spear 8; shield 7; orbs, belt 4; everything else 1. `g` shows it (free). Shaft down slips above `45 + 3*(STR+STREXTRA)` (30+rnd(20) damage, you still arrive); shaft up above `40 + 5*(DEX+STR+STREXTRA)`: you slip, take `15+rnd(20)` damage and stay on V1 (object.py:611-615, 636-642) (verified).
- **Commands** (ularn_win.py:524-569): `w` wield (`-` = nothing), `W` wear, `T` take off (**shield first**, armour on the second press, ularn.py:618-634), `r` read scroll or book, `q` quaff, `e` eat cookie, `d` drop (`.` then amount = gold), `O` open the chest you stand on, `c` cast. Free (no turn): `i` inventory, `g` weight, `\` spells, Space (ularn.py:375-449, 640). `P` (tax owed) costs a turn.
- **Floor prompts** (object.py:29-220): potion `d`/`t`/`i`; scroll, book `r`/`t`/`i`; cookie `e`/`t`/`i`; chest `t`/`o`/`i`; lamp `r`ub/`t`/`i`; drugs `s` or `e`/`t`/`i`; anything else `t`/`i`. The prompt returns every turn you stay on the square. After a drop it is skipped once (`dropflag`, ularn.py:693-696): `d<slot>` then `.` brings it back (lab). **Under time stop no floor prompt comes at all** (object.py:288-290): no pick-up, stairs, shop or home door until it runs out.
- Potion, scroll, book, chest, cookie, lamp, drug and plain item prompts are **not** suppressed by an adjacent monster (verified by experiment for the cure); altar, throne, fountain, orb, wand, Hand of Fear and every town building are (`nearbymonst`, object.py:318-528, 718-760).
- **Wield** takes anything but a potion, a scroll or what you wear (so the cure cannot be wielded to keep it from a nymph); a 2-h sword excludes a shield (action.py:145-186, 228). **Rings, belt, amulets and all specials work from the pack**; nothing is "put on", and duplicates stack (player.py:942-955).
- Dropping onto a pit destroys the item or gold (player.py:1055, 1087; action.py:262, 300). Dropped gold above 32,767 becomes one pile, rounded down to a multiple of 10/100/1000 (the remainder stays on you, action.py:280-297).

## 2. Identification

- A potion or scroll kind becomes known by drinking/reading one, by **buying one** (store.py:367-369), or by a scroll of identify, which names every potion and scroll **carried** (scroll.py:290-295). Level 100 knows all. Weapons, armour and rings always show their plus.
- **Starting kits are unidentified, the Rogue's stealth scroll included** (lab: `scrollknown` empty for all classes) (verified by experiment: the post answers "can't accept unidentified objects" for the Rogue's slot `c`). Kits (player.py:354-420), gold 0 for all: Ogre 2 potions; Wizard treasure-finding potion + 2 scrolls; Klingon studded leather + 1 potion; Elf leather + 1 scroll; Rogue leather, dagger, stealth scroll (slot `c`); Adventurer leather, dagger; Dwarf spear; **Rambo a lance of death** (all abilities 3, 1 HP, 0 spell points). Random kit potions are kinds 0-5 (sleep, healing, **raise level**, increase ability, wisdom, strength), scrolls kinds 0-5 (enchant armour, enchant weapon, enlightenment, blank, create monster, create artifact), `rund(6)` each (player.py:499-502).
- The trading post refuses unknown potions and scrolls (store.py:983-993); the score still counts them.

## 3. Potions (potion.py:139-310; random kind = n/41, potion.py:102-136; 4-7 lie on every level, dungeon.py:632-634)

| Potion (n/41) | Effect |
|---|---|
| sleep (2) | helpless `rnd(11) - CON//4 + 1` turns, monsters move (:156-166) |
| healing (3) | `+rnd(20)+20+level` HP; **at full HP: max HP +1** (:168-176) |
| raise level (1) | experience set to the next level's threshold, max HP +1 (:178-181) (verified) |
| increase ability (2) / sturdiness (1) / learning (1) / raise charisma (2) | random ability +1 / CON +1 / INT +1 / CHA +1 |
| wisdom (2) | WIS +1 or +2 |
| strength (2) | STR to 12 if below, else +1 (:192-197) |
| dizziness (2) | STR -1 (floor 3) |
| gold detection (3) / treasure finding (2) / monster detection (3) | shows gold piles / gold, gems **and the Eye** / every monster, on this level (:213-229, 278-289) |
| forgetfulness (2) | the level map is forgotten |
| water (2) | nothing |
| blindness (1) | 250 turns: no reading, no `r` on the floor |
| confusion (1) | 21-29 turns |
| heroism (1) | all six abilities +11 for 250 turns (a second potion only adds 250); **on expiry -10, so +1 each for good** (:257-262, player.py:1490-1493; lab: 8/12/8/10/14/6 -> 9/13/9/11/15/7) (verified) |
| giant strength (1) | STREXTRA +21 for 700 turns, -20 on expiry: **+1 for good** (:268-272, player.py:1525-1530) |
| fire resistance (1) | 1,000 turns |
| instant healing (2) | HP to max **and every curse ends with that same action**: blindness, confusion, Aggravate, haste monsters, itching, clumsiness, half damage (:291-293, player.py:292-305, 1592-1599) (verified by experiment: Aggravate 800, haste monsters 50, half damage 400 all read 0 after the one `q`; stealth and hold untouched) |
| poison (2) | half damage dealt, 201-400 turns |
| see invisible (2) | 401-1,400 turns; shows invisible stalkers only, **not demons**; never expires while an amulet of invisibility is carried (:304-308, player.py:1540-1543) |
| cure dianthroritis | never random (:120). Drinking it: "You don't seem to be affected", and it is gone (:295-297) |

## 4. Scrolls (scroll.py:155-307; random kind = n/81, scroll.py:99-124; 4-8 on every level, dungeon.py:636-638)

| Scroll (n/81) | Effect |
|---|---|
| enchant armour (4) / enchant weapon (5) | +1 to shield or body (50/50) / to the wielded item; at +9 or more 90% destroys it (player.py:1147-1217) |
| enlightenment (6) | maps columns x-25..x+24, rows y-7..y+6 (:178-190) |
| blank (5) | nothing |
| create monster (3) | one `makemonst(level+1)` beside you |
| create artifact (5) | `something(here, level)`: one random item of **this level**, 7/101 for another, repeating (:199-201, dungeon.py:1229-1243) |
| aggravate monsters (5) | Aggravate +800 |
| time warp (4) | `i = (rnd(1000)-850)/100`: 25% forward 1 mobul, 10% each back 1..7, 5% back 8; `gtime += 100i` (floor 0); **every running timer -= 100i** (:207-224, player.py:1602-1614). Timers grow in full even when `gtime` is already 0 (lab). The read itself costs **2** turns of `gtime` and of every timer (`adjusttime` runs `regen` once more). A forward warp ends anything with 100 turns or less left. **Ruling (swarm/README): a SPEED line may not read time warp at all**; SCORE lines may. (verified by experiment: 6 seeds, hold 60 -> 858 on a -8, 0 on a +1; `gtime` 0 -> 2, 5000 -> 4202) |
| teleportation (3) | no rock risk. Town: a new spot in town. DL `L`: level `L-2..L+2` uniform (below 0 = town, above 15 = 15). Volcano `L`: `L-1..L+2` uniform (below V1 = **town**, above V5 = V5) (dungeon_obj.py:488-530). From DL1 40% town, DL2 20% (verified by experiment: 30 real reads on V1 landed town 5, V1 8, V2 5, V3 12) |
| expanded awareness (4) | 1,800 turns of seeing 7x7 instead of 3x3 (ularn_win.py:1880-1889) |
| haste monsters (4) / monster healing (3) | 13-67 turns / every monster on the level to full HP |
| spirit protection (3) / undead protection (4) | 301-500 turns: half damage from spirits / undead, undead specials (level drain by wraith, vampire) blocked (monster.py:456-459, 1451-1458) |
| stealth (2) | 251-500 turns (:257-260) |
| magic mapping (2) | the whole level, monsters marked seen (:262-270) |
| hold monsters (3) | +30 turns (:272-275); any hit you land ends it (monster.py:1325-1330) |
| gem perfection (2) | every carried gem's value x2 |
| spell extension (2) | doubles: protection, dexterity, strength, charm, invisibility, cancellation, **haste self, globe, scare, hold monsters, time stop**. Not stealth, not walk-through-walls (:128-140, 286-288) (verified by experiment: hold 58 -> 115, stealth and wtw only lost their turn) |
| identify (3) | all carried potions and scrolls |
| remove curse (4) | ends every curse with that same action (same list as instant healing) (verified by experiment) |
| annihilation (1) | kills all 8 neighbours below demon lord with full experience and no drops; demons lose half their HP (spell.py:1395-1435) |
| pulverization (3) | a 150-damage bolt in a chosen direction (:303-304) |
| life protection (1) | one revival at full HP, CON -1; no help against bottomless pits, the trap door or elevator to HELL (scores.py:769-795) |

## 5. Weapons, armour, rings (player.py:865-955)

- **WC** = base + plus: dagger 3, belt 7 (wielded), shield 8 (wielded), spear and staff of power 10, flail 14, battle axe 17, lance 20, longsword and Vorpal 22, 2-h sword 26, slashing and Slayer 30, sunsword 32, hammer 35. Hit damage `rnd(WC//2 + STR + STREXTRA - HARD - 12) + 1`; to-hit `monsterAC + level + DEX + WC//4 - 12 - HARD > rnd(20)`, else 4/71 (monster.py:1182-1195, 1233-1239) (verified).
- **AC** = base + plus: leather 2, studded 3, ring 5, chain 6, splint 7, plate mail 9, plate armor 10, stainless 12, elven chain 15; shield 2. A monster's plain hit lands only if `dam + HARD + 1 > AC` (or 1 time in AC), and does `dam - AC` (monster.py:1481-1489) (verified); `dam` is `damage + rnd(damage) + level`. A monster with a special attack tries it first whenever `dam + HARD + 9 > AC` (or 1 time in AC) (monster.py:1468-1479); breath and bites are rolled apart, most also minus AC. Rust never touches leather, stainless or elven chain; a shield rusts first, down to -1 (monster.py:273-289, 351-376).
- **Carried, stacking:** protection ring AC `+arg+1`; increase damage WC `+arg+1`; belt of striking WC `+2*arg+2` (on top of 7+arg if wielded); regeneration `+arg+1` HP per regen tick, extra regeneration `+5*(arg+1)`; energy ring `+arg+1` to ENERGY; dexterity ring DEX `+arg+1`; strength ring STREXTRA `+arg+1`; cleverness INT `+arg+1` (player.py:942-955, 977-988).
- Found with plusses: `something(lev)` rolls one of 37 slots (32 on levels <= 3, 35 on 4-6): 4 scroll, 4 potion, 4 gold, 4 **book of arg `lev`**, 3 dagger, 3 leather, 1 each regen ring, protection ring `+rnd(lev//4+1)`, energy ring, dexterity ring, **strength ring `+rnd(lev//2+1)`**, spear, **belt `+rund(lev//2+1)`**, ring mail, studded, shield, flail, chain, 2-h sword, plate mail, longsword (dungeon.py:1245-1318).

## 6. Special and unique items

Uniques are placed when a level is first made (dungeon.py:498-705). Set A, at most one per level, tried in this order, 7/120 each while not yet made: brass lamp, wand of wonder, orb of dragon slaying, scarab, cube of undead control, device of theft prevention, Talisman of the Sphere, Hand of Fear, orb of enlightenment, elven chain. Independent of set A, each once per game: sword of slashing 7/120, Bessman's hammer 7/120, Vorpal Blade 7/120 on any level; **Slayer `(14 + j - 10)/100` on level j >= 10** (DL10 14%, DL15 19%, V1 20% .. V5 24%: 71% somewhere in V1-V5 for a game that skips the dungeon); staff of power `(14 + j - 8)/100` on j >= 8 (V1 22%); amulet of life preservation 14% on each level >= 5 (all verified against the tables at dungeon.py:515-535). Difficulty does not change these: STRATEGY section 2 is wrong that uniques come 1 time in 4 at difficulty 3+ (the `HARDGAME < 3` test at :711 gates only sunsword, 2-h sword, belt, energy ring and plate mail: 2-4/151 each on levels > 3).

| Item | Effect (all from the pack unless "wielded") |
|---|---|
| Eye of Larn | DL15 `~` square under a demon prince (dungeon.py:347-352). Carried: demon lords, princes and Lucifer are drawn (gfx.py:69, monster.py:824). Bank only (score-wealth section 4) |
| cure dianthroritis | V5 `!` square under Lucifer (dungeon.py:353-358). `g` at home with it in **any** slot wins if `gtime <= 40000` (store.py:1302-1343) |
| lance of death | wielded: every hit is 10,000 (5,000 under half damage), 300 against demon lords and above (monster.py:1189-1190, 1356-1358) (verified) |
| Slayer | INT +10 carried; wielded: 10,000 to demons, and demons do only 10-50% damage to you (monster.py:1359-1360, 1442-1445) (verified) |
| Vorpal Blade | wielded: 1 hit in 20 kills anything with a head; **never when it sits in slot `a`** (`c[WIELD] > 0`, monster.py:1348-1354) (verified) |
| Bessman's hammer | DEX +10, STREXTRA +10, INT -10 (floor 3) while carried; the old INT is saved on pick-up and **written back on drop** (player.py:994-999, 1331-1334) |
| sword of slashing / staff of power | DEX +5 / WIS +10; the staff also cancels 75% of the special attacks of demon lords, princes, wraiths and vampires (not Lucifer) (monster.py:448-453) |
| amulet of life preservation | no level drain at all, Lucifer's double drain and ability loss included (monster.py:499-510) (verified) |
| wand of wonder | never fall into a pit or through a trap door (dungeon_obj.py:547-549, object.py:700-703) (verified). **That also blocks the way down on V3 and V4, which have no stairs:** drop it beside the pit, or go down by teleport scroll |
| orb of enlightenment | awareness never runs out (player.py:1482-1485) |
| orb of dragon slaying | damage to dragons x3, spells too (monster.py:1339-1343) |
| scarab / cube of undead control | as spirit / undead protection, for ever |
| device of theft prevention | leprechauns and nymphs take nothing (monster.py:523, 600) |
| Hand of Fear | monsters flee on 40% of their moves (the comment says 60%), on all of them under scare monster; lords II and up, princes, Lucifer and platinum dragons flee only with both, and then 50%; the scare spell lasts x3 (monster.py:1094-1114, spell.py:1084-1088) |
| Talisman of the Sphere | spheres of annihilation cannot kill you (object.py:888-891, spell.py:1123) |
| amulet of invisibility | invisibility spell `+128*(arg+1)` turns; see invisible never expires (spell.py:981-987) |
| golden urn | never generated; fortune cookie: flavour text |

**Books** (0-2 per level, arg = level made on; `r` from floor or pack, scroll.py:310-337): arg <= 3 teaches one of spells `0..splev[arg]`; arg >= 4 one of `10..splev[arg]`, uniform; 10% of reads INT +1 (the comment says 40%). So `hld` needs arg >= 7, `stp` 8, `wtw` 13, `alt` 14, **`per` 15+ (1 in 29 from any DL15 or volcano book)** (verified against `splev`, spell.py:81-86). The store book (arg 2): pro mle dex sle chm ssp web str, 1 in 8 each. Spell knowledge is a counter: `gen`, `alt` and `per` use one up per cast.

**Knowing a spell is not being able to cast it.** A cast fails with "You seem inexperienced" unless `3*CL + 2 >= spell number` (spell.py:852-854): `has` needs CL6, `glo` CL8, **`hld`, `stp`, `sca` CL9**, `tel` CL10, `gen`, `sph` CL11, **`wtw`, `alt`, `per` CL12**. The failed cast still costs the turn and the spell point; the knowledge is kept (verified by experiment: `per` at CL11 failed twice, 1 spell point each, still known; at CL12 it worked). A book or genie spell is therefore worth nothing to a low-level character until the levels are there (raise level potion, lance kills).

**Brass lamp** (rub on the floor only, object.py:353-413): each rub 10% lose `HP//2 + 1`; else `rnd(100) + level//2 > 80` a genie teaches **any spell you type** (3-letter code, Enter) and the lamp is gone; after a rub without genie 14% the lamp vanishes and may be generated again (after a genie it never comes back). Per rub at CL1: genie 18%, lamp gone 11.5%, again 70.5%, so 61% end in a genie. Each rub after the first needs one turn on the square. A mistyped code wastes the wish. Lab, level 1, 40 seeds unsteered: genie 24, vanished 16, mean 3.7 rubs. (verified by experiment: 12 seeds, keys only, `per` learnt in 8)

**Chest** `o`/`O`: 39/101 per try it bursts (score-wealth section 5). **Drugs** (floor only, object.py:760-880): speed = Haste Self `200+level` turns, half damage 301-500, five abilities -2 (floor 3); coke = all abilities +33 for 10 turns then -34, DEX and CON a further -2, CHA +3; LSD = Aggravate +1500 and heals monsters; hash and shrooms = haste monsters 26-100.

## 7. The DND store (store.py:84-212, 293-375)

Step on it, `g`. 4 pages of 26 rows; Space turns the page (wraps); a letter buys the row at `10 * price`; Esc leaves. Rows keep their letter when sold out. **No restock, same stock at every difficulty**, 159 units worth 538,820 (verified). Buying costs no game time (lab: 13 items, 0 turns) (verified by experiment: the 10-item example below, `gtime` unchanged, 235,000 spent, the five scroll kinds named afterwards). Closed while tax is owed (:307-322). Stock, `key price xQty`:

- **Page 1:** `a` leather 20x3 · `b` studded 100x2 · `c` ring mail 400x2 · `d` chain 850x2 · `e` splint 2,200 · `f` plate mail 4,000 · `g` plate armor 9,000 · `h` stainless 26,000 · `i` shield 1,500 · `m` dagger 20x3 · `n` spear 200x3 · `o` flail 800x2 · `p` battle axe 1,500x2 · `q` longsword 4,500x2 · `r` 2-h sword 10,000x2 · `s` sunsword 50,000 · `t` **lance 200,000** · `w` protection +1 1,500 · `x` strength +1 850 · `y` dexterity +1 1,200 · `z` cleverness +1 1,200
- **Page 2:** `a` energy ring 1,800 · `b` increase damage 1,250 · `c` regeneration 2,200 · `d` extra regeneration 10,000 · `e` belt of striking 2,800 · `f` amulet of invisibility +5 4,000 · `i` chest +3 5,900 · `j` book +2 2,000 · `k` cookie 100x3. Potions: `m` sleep 200x6 · `n` healing 900x5 · `o` raise level 5,200 · `p` increase ability 1,000x2 · `q` wisdom 500x2 · `r` strength 1,500x2 · `s` charisma 700 · `t` dizziness 300x7 · `u` learning 2,000 · `v` gold detection 500 · `w` monster detection 800 · `x` forgetfulness 300x3 · `y` water 200x5 · `z` blindness 400x3
- **Page 3:** `a` confusion 350x2 · `b` heroism 5,200 · `c` sturdiness 900x2 · `d` giant strength 2,000x2 · `e` fire resistance 2,200x4 · `f` treasure finding 800x6 · `g` instant healing 3,700x3 · `h` poison 500 · `i` see invisible 1,500x3. Scrolls: `m` enchant armour 1,000x2 · `n` enchant weapon 1,250x2 · `o` enlightenment 600x4 · `p` blank 100x4 · `q` create monster 1,000x3 · `r` create artifact 2,000x2 · `s` aggravate 1,100 · `t` time warp 5,000x2 · `u` teleportation 2,000x2 · `v` awareness 2,500x4 · `w` haste monsters 200x5 · `x` monster healing 300x3 · `y` spirit protection 3,400 · `z` undead protection 3,400
- **Page 4:** `a` stealth 3,000x2 · `b` magic mapping 4,000x2 · `c` hold monsters 5,000x2 · `d` gem perfection 10,000 · `e` spell extension 5,000 · `f` identify 3,400x2 · `g` remove curse 2,200x3 · `i` pulverization 6,100
- Never sold, only found (resale at +0): life preserver 20,000; Slayer 20,000; staff of power 19,000; Vorpal 16,000; hammer 15,000; elven chain 10,000; annihilation scroll 7,800; life protection scroll 6,000; slashing 4,000; orb of enlightenment 2,000; orb of dragon slaying 1,700; scarab 1,500; Hand of Fear 1,332; theft device 1,200; cube 1,000; Talisman 600; wand of wonder 300; lamp 100.

Example: `shop.py keys lance "time warp*2" teleport*2 stealth*2 "hold monsters*2" "spell extension"` -> `g` `t` Space Space `ttuu` Space `aacce` Esc, 235,000 gold, 10 slots (lab-checked).

## 8. Other buildings (prompt `g`, or `c` for the pad and the shafts; all need no adjacent monster except the two shafts and the dungeon entrance)

- **Trading post** (store.py:947-1022): slot letter, then `y`; `*` lists; Esc. Pays `item_value` (20% of shop price at +0, x1.4 per plus). Sells worn and wielded items too. Refuses: unknown potions/scrolls, a Rambo's lance, anything not in the price table (Eye, drugs, urn). Open even with tax owed. No game time. (verified by experiment: worn leather and wielded dagger sold for 4 + 4, AC fell to 0, 0 turns)
- **Bank** (town, and a branch on DL8; store.py:680-806): `d`/`w` amount, where `*` or a bare Enter = everything (ularn_win.py:1495-1514); `s` + slot sells one gem at `100 * arg`, `s*` all gems and the Eye. The slot prompt has no `z` (:771), so a gem in slot z sells only with `*`. Entering the DL8 branch clears the "level unknown" flag (:690-691).
- **College** (store.py:454-617): 250 gold a course; `a` STR +2 CON +1 (10 mobuls), `b` STR +2 CON +2 (15, needs a), `c` INT +2 (10), `d` INT +2 (20, needs c), `e` CHA +3 (10), `f` WIS +2 (10), `g` DEX +3 (10), `h` INT +1 (5). Each: `gtime += 100 * mobuls`, **HP and spell points to full**, blindness and confusion end, and every running timer loses that many turns (:596-616).
- **LRS** (store.py:1043-1108): `p`, amount. Only needed when a previous win on the same score file left a tax bill.
- **Home** (store.py:1298-1378): with the cure carried in any slot, `g` ends the game: win if `gtime <= 40000`, else death (verified by experiment: cure in slot `e`, win at 40,000, death at 40,001). Without it: mobuls left, then Esc; **but once `gtime > 40000` going inside kills you even without the cure** (:1353-1363, verified by experiment). The door is the only place the limit is tested.
- **Dealer McDope's pad** (in the dungeon: 25% per newly made level j >= 4, volcano included, until one exists, dungeon.py:647-650): `c`, then `a` speed 100, `b` LSD 250, `c` hash 500, `d` shrooms 1,000, `e` coke 5,000; one of each.

## Exploitable for SPEED

1. **Hold stack:** hold + hold + spell extension read on three consecutive turns gives HOLDMONST 29, 58, 115 for 15,000 gold (verified by experiment). That is all a SPEED line may use: **the swarm's ruling forbids a SPEED line to read time warp.** For SCORE lines only: a fourth read, time warp, took it to 913 (the warp rolled back 8); any backward warp (75%; steer for -7/-8) adds 100-800 turns to hold, stealth, haste, globe, wtw, heroism and coke at once, takes the same off `gtime`, and works at `gtime` 0 too. Read `remove curse` first if Aggravate or half damage is running: the warp lengthens those too. Any hit you land, spells included, cuts hold to its last turn (monster.py:1325-1330).
2. **Teleport scrolls skip levels** (2 in the shop at 2,000; 3/81 found): from V1 25% V3; from V3 25% V5; from V4 50% V5; from V1 25% town (the way home). No rock risk, unlike `Z`. Two steered reads replace two staircases and two pits. (verified by experiment)
3. **Brass lamp = any spell known, not any spell cast** (`per`, `wtw`, `alt`, `stp`, `hld`): 5.8% per new level (26% somewhere in V1-V5), 61% unsteered at level 1, certain with steering. **The wish is usable only from CL9 (`hld`, `stp`) or CL12 (`wtw`, `alt`, `per`)**, see section 6. `per` on top of hold + stealth ends the monster problem for the whole game (until you land a hit); it also makes a running Haste Self last 99,999 turns, which halves the clock for the rest of the game (verified by experiment: HASTESELF 50 -> 100,007, then 40 actions = 20 turns). A DL15/volcano book is `per` 1 time in 29, `wtw` 1 in 29, `hld` 1 in 29.
4. **Ending Aggravate costs one potion:** instant healing (3,700 x3) or remove curse (2,200 x3) ends Aggravate, haste monsters and half damage with the same action (verified by experiment). This makes the aggravate-scroll lure of Lucifer (1,100) clean, and undoes an altar insult or a failed door.
5. **Cheapest armour that matters** (damage taken is `dam - AC`, and no hit at all once `AC >= dam + HARD + 1`): ring mail 400 (AC 5), chain 850 (AC 6), shield 1,500 (+2), protection ring 1,500 (+2, carried), plate mail 4,000 (AC 9). 3,850 gold (chain, shield, protection ring) buys AC 10 from AC 2. (verified)
6. **Speed** (pad, 100 gold): 200+level turns in which `gtime` moves every second action and monsters skip every second action (monster.py:1597-1600; lab: 20 actions = 10 turns of `gtime`). A Rambo pays no ability cost (all already 3; lab), and his lance still kills at half damage. (verified by experiment: 20 actions = 10 turns; Rambo 3/3/3/3/3/3 unchanged, haste 201, half damage 322)
7. **Rambo holds the 200,000-gold lance on turn 0.** The cost: 1 HP, DEX 3 (to-hit `monsterAC - 3 > rnd(20)` at level 1), no gold, no stealth scroll, 0 spell points, and the lance cannot be sold (verified by experiment).
8. **One shop visit, zero turns:** all buying, selling and banking is free of game time; take the key string from `shop.py keys`. Sell at the post first (it needs no tax clearance), then bank gems, then shop.
9. The cure's floor prompt is not blocked by adjacent monsters, and the prompt comes before monsters move (ularn.py:692-702): step on, `t`, and it is in the pack before anything acts. (verified by experiment: prompt and pick-up with a monster adjacent. You cannot step onto the square while Lucifer still stands on it.)
10. **Uniques are rolled when a level is first entered, from the RNG position at that moment** (rng-determinism section 3). So Slayer (20% on V1), the lamp (5.8%), the wand of wonder (5.5%: no pit or trap door ever drops you, V5 included) are per-attempt chances (verified from the tables). A level is made once and then stored, so a new attempt means **rewinding to before the first entry**, burning a draw, and entering again; climbing out and back in shows the same level. Carrying the wand means dropping it to use a pit (section 6).
11. Treasure finding (800, or the Wizard's starting potion) shows the Eye and every gem and gold pile on the level at once.

## Exploitable for SCORE

1. **Scroll of create artifact read on V3, V4 or V5:** 4 in 37 a book of that level, worth 270,169 / 378,330 / 529,755 unread, for 2,000 gold (2 in the shop, 5/81 of found scrolls; steer the roll). On V1 a book is 137,727. (verified by experiment: 40 reads on V3 made 5 books, all arg 18; post values 137,727 / 192,911 / 270,169 / 378,330 / 529,755 for V1..V5.) Each read also has 7/101 for a second item. Read in town it makes a level-0 item: never do that.
2. **Save potions of raise level for the end:** each sets experience to the next threshold, so one is worth 1M at level 18 but 20M from level 95 up (score-wealth section 6). Shop 1; 1/41 of found potions; Ogre and Klingon kits 1 in 6 each (per potion; the Ogre has two). (verified)
3. **Permanent ability gains:** heroism +1 to all six (5,200), giant strength +1 STREXTRA (2,000 x2), healing at full HP +1 max HP (900 x5). Under `per` a running heroism (+11 all) or coke (+33 all, if `per` or a backward time warp lands inside its 10 turns) lasts 99,999 turns (verified by experiment: coke then `per` at CL12 left COKED at 100,007 and the abilities at 41/44/41/41/45/42; `per` needs CL12, costs 1 INT and can fizzle, which uses up a turn of the ten).
4. **INT pump (lab):** with the hammer on the floor: pick up a ring of cleverness (or Slayer), pick up the hammer, drop the ring, drop the hammer. The hammer restores the INT it saw, ring bonus included: +2 INT per cycle with the shop's +1 ring (12 -> 14 -> 16 -> 18 in three cycles), +10 per cycle with Slayer, about 6-8 turns a cycle. (verified by experiment with real keys: ring and hammer on the floor, 12 -> 14 -> 16 in two cycles of 8 turns.) The same save-and-restore keeps a heroism or coke bonus: pick the hammer up while it runs, drop it after it ends, and INT returns to the boosted value (verified by experiment: heroism, INT 12 -> 23 for good).
5. **Enchant-weapon scrolls on the lance:** 40,000 -> 56,093 -> 78,624 for 2 x 1,250; safe below +9. On stainless plate, enchant armour gives +2,173 per 1,000.
6. Shop arithmetic: everything bought loses 80% (pays 20%), so gold beats shop goods in the score unless they are enchanted. Exceptions: amulet of invisibility (buy 4,000, sell 5,324; score-wealth says 5,329) and see invisible (buy 1,500, counts 1,700, x3).
7. Before the door: read identify only if you mean to sell; unknown potions and scrolls already count in the score at full value. Life protection (found only) scores 6,000 but is worth far more read.

## Traps for the unwary

- **The cure can be drunk** (`d` on the floor, or `q`): no effect and no win. Once identified the post buys it for 100 gold. A nymph can steal it (any unworn item, player.py:1256-1285): kill her to get it back.
- **A monster next to you at your own door hides the home prompt**, like every shop prompt; town spawns one every 120 turns.
- `T` removes the shield first. Unknown scrolls read while +9 gear is worn or wielded: 9 scrolls in 81 are enchants, 90% destruction each.
- A forward time warp (25%) or any college course cuts every timer: hold or stealth can end on the spot. College costs 500-2,000 turns.
- After turn 40,000 never answer `g` at home, cure or not: it is death. Before that, home without the cure is harmless.
- A spell from a book or the lamp fails below its level (CL9 `hld`/`stp`, CL12 `wtw`/`per`) and still eats the spell point.
- The Rogue's stealth scroll looks like "a magic scroll" and cannot be sold; reading any scroll while blind is refused.
- Rubbing the lamp at 1 or 2 HP kills (10% a rub, damage `HP//2 + 1`). Sleep potions leave you helpless up to 12 turns.
- The hammer's INT -10 lasts while it is carried (spell failure), and INT gained meanwhile is lost on drop.
- The Vorpal Blade in slot `a` never beheads. A pick-up goes to the first free slot, so to move it: drop it, pick up or buy something else (that takes `a`), then pick the blade up again and wield it.
- A full pack makes `t` fail and the item stays on the floor; the limit is 15 slots at level 1. The shop then answers "can't carry" even with the gold in hand.
- Dropping anything while standing on a pit destroys it. LSD and the aggravate scroll bring 1,500 / 800 turns of Aggravate.
- See invisible does not show demons. Only the Eye does, and the Eye is worth -1 in the score.
- Books are consumed by `r`, from the floor as well; a book meant for sale must be taken with `t`.
- A raise level potion drunk early is worth almost nothing; an identify scroll names only what is in the pack at that moment.

## Open questions

1. How many keys does it take to steer a teleport scroll to +2 levels, a time warp to -8, and a create-artifact roll to a book? (rng-determinism has the method; the three rolls are single `rnd` calls: dungeon_obj.py:519, scroll.py:212, dungeon.py:1291.)
2. Is a Rambo line playable: lance on turn 0, speed at no cost, but 1 HP and to-hit `monsterAC - 3`?
3. Rerolling V1 for a lamp, wand or Slayer: how does a player tell legally and cheaply what a fresh V1 holds? Magic mapping shows only the glyph class (`(` weapon, `.` lamp and other specials, `/` wand or staff, itm.py:117-150); the name comes on stepping there.
4. The INT pump and coke + permanence have now both been run, but in the sandbox only; they need the hammer or the pad (and `per` at CL12), which a real game may not offer.
5. Does `per` cast while only stealth runs make V1-V5 safe without any hold (sleepers never wake unless hit)? This decides whether the lamp helps at all; it never wins alone, because `per` needs CL12.
6. Real cost in turns of the "sell at post, bank, shop" loop in town: the buildings' positions are random per seed.

## Missed by the first read (added by the verifier)

- **Spell level gate** (section 6): the largest gap. Every plan that says "lamp, then `per`/`wtw`/`stp`" needs CL12 or CL9 first.
- **Home is deadly after turn 40,000** with or without the cure (section 8).
- **Time stop switches every floor prompt off** (section 1): shops, the home door, stairs and pick-ups wait until it ends. Details in combat-growth and hazards.
- **Per-turn cost of the buildings:** the prompt comes at the start of every turn you are on the square, and answering it, shopping, selling and banking inside are all free. One step onto the square is the whole price of a visit.
- **Shop arbitrage is tiny:** amulet +1,324, three see invisible +200 each; nothing else in the shop sells for more than it costs.
- **Chests of V4 and V5 hold no items** when opened (`something(arg + 2)` makes nothing above level 20, dungeon.py:1234-1236); sell them shut. See score-wealth section 5.

## Corrections (verifier pass)

1. **SPEED 1, hold stack with time warp:** the swarm's ruling (swarm/README.md) forbids a SPEED line to read time warp. Split into the legal part (hold, hold, extension = 115 turns, 15,000 gold) and a SCORE-only note. The claim itself was right and is confirmed by experiment.
2. **SPEED 3 and open question 5, "brass lamp = any spell":** the genie only teaches. Casting needs `3*CL + 2 >= spell number` (spell.py:852-854): CL9 for `hld`/`stp`, CL12 for `wtw`/`alt`/`per`. Found when `per` at CL1 answered "You seem inexperienced". Added to section 6, SPEED 3, SCORE 3 and the traps.
3. **Home:** added that entering after turn 40,000 without the cure is also death (the dossier said "mobuls left, then Esc").
4. **Instant healing / remove curse:** the curses are gone with the same action, not "next turn" (the turn's own `regen` clears them).
5. **Time warp:** a read costs 2 turns of clock and timers, not 1; noted that a forward warp ends any timer at 100 or less.
6. **Volcano shaft up when overloaded:** it does not just refuse; you take 16-35 damage and stay.
7. **Vorpal Blade "reorder by dropping and picking up":** that puts it back in slot `a`. Something else must take `a` first.
8. **Wand of wonder (SPEED 10):** added that it blocks the pit descent on V3/V4.
9. **SPEED 10, "burn a draw in town, climb down again":** a made level is stored; a reroll needs a rewind to before the first entry.
10. **Pad "pack full before gold":** the pad tests gold first (store.py:1268-1271); only the store tests the pack first.
11. Lamp odds restated per rub (18% genie, 11.5% gone); "60%" is 61%.
12. Nothing was deleted. Not re-checked, left untagged: the Hand of Fear percentages beyond a code read, the drug side effects other than speed and coke, weights, LRS, the bank's slot-z quirk, and the per-level item counts (score-wealth and dungeon-generation cover those).

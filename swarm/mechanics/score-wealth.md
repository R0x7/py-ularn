# Score and wealth

Read from the source (`pyularn/`), file:line given for each rule. "Lab" marks a result from a headless experiment that edited engine state to set the scene (scripts in `swarm/mechanics/experiments/score-wealth/`, run from the repo root with `USER=agent PYTHONPATH=.`); those are evidence about rules, not legal play. Calculator: `swarm/tools/wealth.py` (item table, score, bank, Eye price).

Checked by an adversarial verifier: "(verified)" = re-read against the source, "(verified by experiment)" = re-run or newly measured in a headless lab (`verify_*.py` in the same experiments folder). What changed is listed under Corrections at the end.

## 1. The score formula (scores.py:185-227)

```
G = gold + bank + sum(item_value(slot) for all 26 slots)     # an empty slot counts -1
loser : G -= G/10                                             # :197-199
winner: G += 100000 * HARDGAME                                # :200-202
winner who has been on V1 and on none of DL1..DL15: G *= 2    # :207-218
always: G /= 2, and the "deepest level" bonus is zeroed       # :206, :220-222
score = G + EXPERIENCE                                        # :225
```

- `stupidity_penalty` starts at 1 and is never cleared (:206), so **every** game is halved and `deepest*50` never counts (verified by experiment). Lab check (gold 1,000,000, exp 5,000, Rogue kit): loser 455,263; winner 505,292; winner with town+volcano only 1,005,585; at difficulty 3: 655,292 / 1,305,585.
- The "direct to the volcano" doubling tests `beenhere[1..15]`, set only by `newcavelevel` (dungeon.py:1106). A volcano teleport never lands in DL1-15 (dungeon_obj.py:517-525), so a game that never takes the dungeon entrance keeps the doubling. It doubles the win bonus too. (verified: every level change goes through `newcavelevel`; V1 stairs up are a dead end, dungeon_obj.py:448; a volcano elevator up lands on V-levels or town, :592-594; score cases verified by experiment)
- **Experience is added after the halving and has no cap** (verified). It is the only term worth chasing (section 6): the best gold returns are the lance's first eight plusses (about 17,000 gold a prayer, once) and a found unique (about 7,400 gold a prayer to its cap), halved for points, against 65,000-136,000 points a turn for experience.
- Not in the price list, so worth -1 each: Eye of Larn, golden urn, the five drugs, an empty slot (store.py:903-944). The cure is removed before scoring (store.py:1305-1309). Unidentified potions/scrolls do count. (verified by experiment)
- Win needs `gtime <= 40000` **at the moment you answer `g` on your home** (store.py:1317, ularn_game.py:26). Nothing else checks the clock. (verified: the only two `TIMELIMIT` tests are in `ohome`, store.py:1317 and :1353) With the cure in the pack the win happens as soon as `g` is answered; the home prompt, like every building prompt, does not appear while a monster is adjacent (object.py:732-734).
- Scoreboard time = `gtime/100` mobuls (scores.py:425).

## 2. item_value: what the trading post pays and the score counts (store.py:903-944)

- Gem: `20 * arg` (:909-910). The bank pays `100 * arg` (:702).
- Potion/scroll: `2 * price` of table row `first_row + arg` (:916-917). The potion rows skip cure dianthroritis, so three potions are misvalued: cure = 100, poison = 300, **see invisible = 1,700** (the shop sells it for 1,500: +200 each, 3 in stock).
- Anything else in the table: `v = price`; if plus >= 0 `v *= 2`; then per plus `v = 14*(v+67)/10` **while v < 500,000**; per minus `v = v*10/14` (:919-934) (verified). Closed form: `v(n) ~ (2P + 234.5) * 1.4^n - 234.5`.
- **Hard cap:** the loop stops at the first plus that reaches 500,000, so no item is ever worth more than 700,092; the real maximum is 697,081 (Talisman +20). Plusses past the cap add nothing. The `+67` means even a 20-gold dagger reaches the cap at +23. (verified by experiment: every row of the table below was recomputed with `store.item_value`)
- The shop charges `10 * price` (store.py:271, 364-371) and never restocks. Selling needs the item identified; Rambo cannot sell his lance (:984-996) but it still scores 40,000.

| Item (shop price) | sell +0 | sell +9 | cap: plus -> value | paid prayers from +0 |
|---|---|---|---|---|
| lance of death (200,000) | 40,000 | 593,525 | +8 -> 593,525 | 32 |
| Slayer, life preserver (found) | 20,000 | 417,809 | +10 -> 585,026 | 76 |
| staff of power (found) | 19,000 | 397,152 | +10 -> 556,106 | 76 |
| Vorpal Blade (found) | 16,000 | 335,167 | +11 -> 657,151 | 116 |
| Bessman's hammer (found) | 15,000 | 314,503 | +11 -> 616,651 | 116 |
| sunsword (50,000); elven chain (found) | 10,000 | 211,198 | +12 -> 579,936 | 156 |
| stainless plate (26,000) | 5,200 | 112,029 | +14 -> 603,541 | 236 |
| sword of slashing (found) | 4,000 | 87,232 | +15 -> 658,341 | 276 |
| 2-h sword, ring of extra regen (10,000); orb (found) | 2,000 | 45,911 | +17 -> 680,759 | 356 |
| chest (5,900, sold at +3) | 1,180 | 28,961 | +18 -> 602,961 | 396 |
| amulet of invisibility (4,000, sold at +5) | 800 | 21,116 | +19 -> 617,313 | 436 |
| book (2,000, sold at +2) | 400 | 12,854 | +20 -> 529,755 | 476 |
| energy ring (1,800) | 360 | 12,020 | +21 -> 694,460 | 516 |
| dagger, leather, cookie (20-100) | 4-20 | ~5,000 | +23 -> 545,022-581,308 | 596 |

Full table: `wealth.py table`. A plus is the item's `arg`, and **a chest's or book's arg is the level it was made on** (dungeon.py:599, 622-624, 1301-1302), so deep ones are born rich (verified by experiment: 150 generated volcano levels, `verify_volcano_loot.py`):

| Made on | DL5 | DL10 | DL15 | V1 | V2 | V3 | V4 | V5 |
|---|---|---|---|---|---|---|---|---|
| chest | 7,366 | 40,639 | 219,590 | 307,519 | 430,620 | 602,961 | 602,961 | 602,961 |
| book (unread) | 3,173 | 18,089 | 98,310 | 137,727 | 192,911 | 270,169 | 378,330 | 529,755 |

Every level rolls 0-2 books (mean 1), 0-2 statues, 0-1 chest (DL1 always 1) (dungeon.py:599-624) (verified). **There are more books than that roll, and richer ones:** a canned map (half of ordinary levels, always DL15 and V5) turns each `-` square into `newobject(level+1)` (dungeon.py:363-364), and a treasure room drops `something(level+2)` beside each of its monsters (dungeon.py:418-433); 4 in 37 of those objects are books whose arg is that higher level. Measured on 150 generated V1-V5 levels: 2.0 books a level, 85% of levels with at least one, 47% with a chest; V1 books came with arg 16 (34), 17 (9) and 18 (10), worth 137,727 / 192,911 / 270,169; V5 had 25 books of arg 21 (529,755, the cap). The same rule puts arg-16 books on DL14 (treasure room) and DL15 (canned map). A statue becomes a book of that level when vaporized (`vpr`; always at difficulty <= 3, spell.py:494-500) or hit by a 45+ damage bolt (29/60, difficulty <= 3 only, spell.py:1364-1370). Monsters that drop `something(level)`: orc, nymph, elf, troglodyte, troll, rothe, violet fungus, platinum dragon, gnome king, red dragon (monster.py:314-319); 4 in 37 of those drops are books of the level (4 in 32 on levels 0-3, 4 in 35 on 4-6; dungeon.py:1257-1267, 1284-1292). (verified)

## 3. The altar (dungeon_obj.py:165-276) and plusses

**The prompt returns after every game turn, not only after stepping off and on.** `lookforobject` runs at the top of every main-loop pass (ularn.py:691-696); any turn-taking key (`.`) brings it back. Lab: 3,000 prayers in 3,000 turns with `pm50<Enter>.`; dagger +9 at prayer 42, +23 (capped value) at prayer 594. This corrects STRATEGY section 4 and halves the cost of the altar engine. The prompt is suppressed while any monster is adjacent (object.py:318-320). (verified by experiment: re-ran `altar_prayer_every_turn.py`, 3,000 prayers in 3,000 turns) Answering `i` or `Esc` to an altar is **not** free: 29% a monster of level+2 and Aggravate +1..450 (dungeon_obj.py:267-272); the safe answer every turn is the paid prayer.

Paid prayer, gold `g` before, gift `k` (keys `p` `m` digits `Enter`, or `*` = all gold, ularn_win.py:1513):
1. `k < (g-k)//10` and 29/60: cheapskate. Altar destroyed, demon prince, Aggravate +1500, a further `k` taken (:211-222).
2. else `k < g//10` or `k < rnd(50)`: monster of level+2, Aggravate +500, a further `k` taken; gold can go negative (:223-234).
3. else `rund(16)`: 0-3 nothing; 4-5 `enchantarmor` twice; 6-7 `enchweapon` twice; 8-15 +3 AC for 800 turns (:239-249).
Safe gift: `k >= 50` and `k >= g//10`, so 50 gold while holding <= 509. (verified) A gift of 0 always brings the monster (`0 < rnd(50)`).

Free prayer (`p` `j`, :182-193): 12% monster of level+2, 5% one `enchweapon`, 5% one `enchantarmor`, 5% AC, 73% nothing. (verified)

- `enchweapon` works on **whatever is wielded** except a potion or scroll (player.py:1186-1217; `wield` refuses only potions, scrolls and worn armour, action.py:167-177): below +9 always +1; at +9 or more, +1 one time in 10, and an altar never destroys it. Expected plusses per paid prayer: 0.25 below +9, 0.025 after. So +9 costs ~36 prayers, each later plus ~40. (verified; wielding a book, chest, gem and energy ring and enchanting them verified by experiment, `verify_wield_anything.py`) A plus on a wielded ring also raises what the ring gives (energy, regeneration, protection, DEX, STR; player.py:1094-1139).
- `enchantarmor` picks shield or body 50/50; altar stops at +9 exactly (player.py:1147-1183). Wield armour instead to pass +9. (verified)
- Scrolls: enchant weapon below +9 always +1; at +9 or more 90% **destroys** the item. Enchant armour at +9: 90% destroys, 10% nothing (same functions). (verified)
- Desecrate (`d`, :253-265): 59% a monster `makemonst(level+3)+8` and Aggravate +2500; else 4% raise level; else 29/101 altar crumbles; else nothing. Per press: 59% monster, 1.64% level, 11.3% crumble. On **DL9 and deeper and in the volcano the monster is id 56-64**: red dragon, demon lord I-VII or demon prince, about 1/9 each (dungeon: 9% a jaculi instead; lab tally, mean kill experience 140k-156k). DL8 gives lords I-V and dragons (52k mean). (verified by experiment: 90,000 draws a level, `verify_desecrate_ids.py`: V1 154,352, DL9 141,058, DL8 52,109; press outcomes 58.6% monster and 10.7% crumble in 934 lab presses) **Every demon (id 57+) is invisible unless the Eye of Larn is in the pack** (ularn_win.py:1125-1130, monster.py:824): without the Eye the only sign of the new monster is that the altar prompt has stopped coming.
- Altars: 0-2 per level, every level including V1-V5 (dungeon.py:601).

## 4. Shops, bank, taxes

- **Shopping takes no game time** (all inside the prompt) (verified: nothing in the shop, bank, trading post or LRS code touches `gtime`). Only college courses move the clock: +5 to +20 mobuls each, 90 for all eight, 250 gold each (store.py:396, 566-587).
- DND keys: `g`, `Space` turns the page (26 rows a page, rows keep their letter when sold out), letter buys, `Esc`. Page 1: sunsword `s`, lance `t`. Page 2: energy ring `a`, amulet `f`, chest `i`, book `j`, raise level `o`. Page 3: see invisible `i`, enchant weapon `n`, time warp `t`. Page 4: stealth `a`, hold monsters `c`, gem perfection `d`. Stock of non-consumables: 45 items. (verified) A purchase is refused when the first `15 + level//2` slots are full (`pocketfull`, player.py:1220-1229): a level-1 character carries 15 things, all 26 slots only from level 22.
- Trading post keys: `g`, slot letter, `y`, `Esc`.
- **Bank** (store.py:680-806): `g`; `d`/`w` amount or `*` for all; `s` then a slot letter or `*` to sell every gem and the Eye; `Esc`. Gems pay `100*arg`. The Eye pays `250000 - 700*mobuls`, floor 50,000 (:643-646, :698-700): 166,000 at turn 12,000. It is offered on entry only if the Eye is not in slot `a` (`if eye:` at :722); `s` still sells it. (verified) The price falls 7 gold a turn and reaches the floor at turn 28,572.
- **Interest** (store.py:856-869): credited only on entering either bank branch (or saving). For each whole mobul since the last visit, while `0 < balance < 1,000,000`: `balance += balance/877` (truncated, so under 877 earns nothing). That is 0.114% a mobul, x1.577 over the whole 400 mobuls, at most ~1,140 gold a mobul. Deposits above 1,000,000 are allowed but earn nothing. Examples (`wealth.py bank`): 600,000 in at mobul 50 -> 893,861 at mobul 400; the ceiling is ~+366,000 (634,000 in at mobul 0). After a backward time warp the elapsed count is negative: no interest and no loss, `lasttime` just resets. (verified) Nothing credits interest at the end of the game: walk into the bank once before going home.
- **Taxes** (scores.py:394, 665-677; store.py:34): on a win, `tax = old tax + 5% of (gold + bank)`; items are not taxed. The next game by the same user starts at difficulty `last + 1` with the bill outstanding: bank and DND store refuse service (store.py:307-322, 816-834), only the trading post, college, pad and LRS work. Pay with carried gold: `g`, `p`, amount or `*`, `Esc` (store.py:1091-1100). A fresh `PYULARN_HOME` (what `HeadlessGame` makes by default) has no winner: difficulty 0, no tax.
- Difficulty `k` (ularn_game.py:182-209): monster experience `7*exp/(7+k)+1`, monster gold `10*gold/(10+k)`. `raiselevel` experience is not scaled. (verified)
- Dealer McDope's pad (25% per new level from DL4 until made, dungeon.py:647-650; prices store.py:1155-1161): speed 100, acid 250, hash 500, shrooms 1,000, coke 5,000. Nothing is sellable. Speed gives Haste Self for 200+level **actions** (effect counters tick once an action, so that is half as many clock turns saved) at the cost of -2 to five abilities and half damage 300-500 turns (object.py:760-775).

## 5. Other sources of gold and plusses

- **Gems.** Floor gems only on DL1-15: diamond `rnd(10j+1)+10`, ruby `rnd(6j+1)+6`, emerald `rnd(4j+1)+4`, sapphire `rnd(3j+1)+2`, each 50% per level (dungeon.py:626-630). `creategem` (throne, chest, leprechaun): diamond 6-55, ruby 5-44, emerald 4-33, sapphire 3-22 (player.py:1297-1313).
- **Gem perfection** doubles the arg of every carried gem (scroll.py:277-284); 1 in the shop (10,000), 2 in 81 random scrolls. The result is stored as a 16-bit short: an arg of 16,384 or more wraps **negative**. Ceiling per gem 32,766 = 3,276,600 at the bank. (verified; no real gem gets near it: the largest floor diamond is arg 161)
- **Throne** (0-1 per level, dungeon.py:604; dungeon_obj.py:279-314): pry `p`: 24/101 pops 1-4 gems (mean 2.2) and leaves a **dead throne**; 15/101 a gnome king (first time only); sit `s`: 29/101 gnome king (first time) and 5/101 teleport; 34/101 teleport once the king has come. The prompt is suppressed while a monster is adjacent. (verified)
- **Dead throne** (dungeon_obj.py:317-336): sit `s`: `rnd(101)`: 1-4 **raise level**, 5-24 teleport, else nothing. Never used up, and its prompt has no adjacent-monster check (object.py:344-346). (verified) On screen a dead throne reads "There is a massive throne here." with only `(s) sit down, or (i) ignore it?`; answering `i` is free.
- **Fountain** (dungeon_obj.py:339-390): drink: 3/1501 instant death; else 1% raise level, 9% lose `rnd(4*level+2)` HP, 3% half damage, 3% giant strength, 28% nothing, 56% an attribute change (2/3 up); one result in nine is `5*rnd((level+1)^2)` experience. 1 drink in 6 kills the fountain.
- **Chest, opened** (`o` on the floor, object.py:222-279): 39/101 it bursts (up to 10 damage, 30% a curse): 68% one gem, gold `rnd(110*arg+200)`, 1-4 calls of `something(arg+2)` (mean 2.2, the same loop as the throne gems); else nothing, try again next turn. `something` makes nothing above level 20 (dungeon.py:1235), so a chest of arg 19+ holds no items, and the V4 and V5 treasure rooms hold monsters only (dungeon.py:418-433). Selling beats opening in expectation from about arg 4 (sale 5,195 at arg 4, 7,366 at arg 5; an opened chest averages `55*arg+100` gold, 0.68 gem of ~2,150 at the bank, and two low objects).
- Kill gold: `rnd(g)+g` for the table's gold `g` (monster.py:1379-1386): gnome king 2,000, leprechaun 1,500, platinum dragon 1,000. Floor gold: 12-23 piles a level of `12*rnd(j+1)+8j+10` (dungeon.py:640-642), about 4,300 on V1.
- Shop arbitrage: only the amulet of invisibility (+5 as sold): buy 4,000, sell 5,324; and see invisible above.
- No dealer buys back; statues and mirrors do nothing when stepped on (dungeon_obj.py:620-627).

## 6. Experience (player.py:211-224, 679-735)

- Experience on reaching a level (`skill[level-1]`): 19 = 1M, then +1M a level to 24 (6M), +2M a level from 25 (8M) to 71 (100M), +5M a level to 91 (200M), +10M a level to 95 (240M), +20M a level to 100 (**340M**). Level cap 100. (verified)
- `raiselevel()` sets experience to `skill[level]` (:679-682). Callers: potion of raise level (1 in shop at 5,200; 1 in 41 random potions, potion.py:102-105), dead throne 4/101, fountain 1%, desecration 1.64%.
- Kill experience (monster.py:172-237, 1365): platinum dragon 25,000, demon lords 50,000-200,000, **demon prince 500,000, Lucifer 1,000,000** (32,767 HP: four Slayer hits). Against demons the lance does 300 and Slayer 10,000 (monster.py:1356-1360) (verified by experiment: 483 demons, 483 swings). The Slayer bonus is for demons only: a **red dragon** (120 HP) took 10.6 Slayer swings on average at level 100. `makemonst` never makes anything above red dragon (:1498-1528); only desecration and the cheapskate insult make demons to order.
- Level perks (player.py:710-733), each a 99,999-action effect: 94 walk through walls, 95 invisibility, 96 fire resistance, 97 cancellation, **98 haste**, 99 stealth and spirit protection; 100 knows every spell, scroll and potion. **A perk is given only when one gain of experience ends exactly on that level** (the test runs once, after the level loop, :704-733): a single jump over several levels skips the perks in between (verified by experiment: one gain of 340M gave level 100 with no haste, no cancellation; 99 single raises gave them all). Throne raises are single; a kill late on never spans two levels.
- Spell points return every `100 + 4*(HARD - level - ENERGY)` turns, so every turn once `level + ENERGY >= 25 + HARD` (player.py:1468-1473). `ENERGY` sums `plus+1` over every energy ring **carried** (player.py:938-955 loop). (verified)
- Level drain (monster attack 6: wraith, vampire, lord VII, prince, Lucifer; monster.py:500-512) sets experience to `skill[level-1] - 1`. At level 100 one drain throws away everything above 339,999,999; Lucifer drains twice. The amulet of life preservation blocks it completely; cancellation blocks it for all but princes and Lucifer, against whom it works 6 times in 100 (monster.py:441-446). (verified by experiment: the first lab demon, a type VII lord, drained level 100 to 339,999,999 before the swing)

## 7. The clock (what "time" means)

- `gtime` +1 per turn-taking action (player.py:1446-1454); with Haste Self +1 per **two** actions; with Time Stop **+0** (player.py:1435-1440), but then no object prompt works, and reading, quaffing and dropping are refused (object.py:289; ularn.py:392-404). (verified) Stop Time lasts `rnd(20) + 2*level` actions a cast (spell.py:1100).
- Time warp scroll (scroll.py:207-224; shop has 2 at 5,000; 4 in 81 random scrolls): `i = (rnd(1000)-850)/100`: 25% forward 1 mobul; 10% each back 1 to 7; 5% back 8; mean -2.95 mobuls. `gtime` floors at 0. Every running timed effect, good or bad, is lengthened by 100 turns per mobul gone back (player.py:1602-1614). (verified) Reading it costs 2 clock ticks, not 1 (`adjusttime` runs `regen` once more; verified by experiment).
- Permanence adds 99,999 turns to every running effect (spell.py:1240-1245), Haste Self included (verified), and Aggravate, half damage, blindness, confusion, itching, clumsiness and haste monster if they are running. The cast forgets the spell and costs 1 INT.

## Exploitable for SPEED

1. **Pray every turn standing still**: `pm50<Enter>` then `.`; no step off and on. The whole altar engine costs half the turns STRATEGY assumed (verified by experiment, section 3).
2. **Volcano loot replaces the altar engine.** One unread V1 book sells for 137,727, the V1 chest for 307,519, a V3-V5 chest for 602,961, a V5 book for 529,755. A V1 book plus chest pays for the lance (200,000) with no prayers (verified arithmetic; a V1 treasure-room book alone, arg 18, sells for 270,169. On 60 generated V1 levels: at least one book on 54, a chest on 29, a single item worth 200,000 or more on 38, one worth 137,727 or more on 56). Take books; never read the ones meant for sale. The Rogue starts with a stealth scroll (player.py:393-394).
3. **The clock can be run backwards.** If speed is judged by `gtime` (the scoreboard's "time used"), read time warp scrolls just before answering `g` at home: each is up to -800 turns when steered (5% unsteered; never worse than +100) (verified). Under Time Stop walking is free (no melee, no prompts); under Haste Self everything costs half. The swarm should fix which counter the SPEED goal measures.
4. Shopping, selling and banking cost zero turns; college costs 500-2,000 turns a course. Skip college.
5. The lance at +8 is already at its value cap (593,525) after ~32 prayers: bought for 200,000 it resells for three times the price if cash is needed late.
6. Free prayer (`pj`) gives a wielded item +1 on 5% of turns for no gold: a penniless start can still enchant, at 12% monster risk a turn.
7. Use a fresh `PYULARN_HOME` per game: no tax bill, shops open from turn 1, difficulty 0.

## Exploitable for SCORE

1. **Level 100 on a dead throne = 340,000,000 points.** Experience is not halved. Pry a throne until it dies (24% a try), then sit every turn (`s`, then `.` for the next prompt): 3.96% a turn raises a level whatever the level is. Lab, two seeds: 2,358 and 2,709 sits to level 100, 2,327 and 2,682 turns (verified by experiment: re-ran `throne_to_level_100.py`). From level 24 on each raise is worth 2M to 20M.
2. **Dodge the teleports.** 19.8% of sits teleport (431 and 570 times in the lab runs). Each sit uses exactly one RNG draw, and on a quiet level waiting, walking, `P` and answering `i` use none (lab). So before a sit that would teleport, rewind and burn draws with a spell cast (1 turn, 1 spell point) and look again. Measured (`verify_rng_burners.py`): `mle` and `sle` eat 3 draws, `pro`, `hel`, `lit` and `cbl` eat 2, a wait or an unknown spell name 0, a raise itself 1+3 (verified by experiment). **The same burners can be used to jump to the next raise instead of only dodging teleports:** a model of the stream (`model_throne_skip.py`, not a game) gives level 100 in about 920 turns with both a 2-draw and a 3-draw spell (about 125 sits and 800 casts), 970 with a 3-draw spell alone, 1,310 with a 2-draw spell alone, against 2,500 sits unsteered. It needs a spell point almost every turn. Spell points come back every turn from level+ENERGY 25, so carry energy rings.
3. **After level 100, farm demons at an altar on DL9+ or in the volcano.** `d` each turn: 59% a demon lord, prince or red dragon appears asleep beside you, mean 154,000 experience, one swing each with Slayer at high level for the eight demons; the ninth result, a red dragon, takes about ten swings and hits back (to-hit `AC + level + DEX + WC/4 - 12 - HARD > rnd(20)`, monster.py:1235-1240). About 90,000 experience per game turn is the ceiling; the lab run of the two-action cycle described next, unsteered, made **65,000 a clock turn** (79.7M in 1,227 turns, 547 kills, no blow taken from any demon, 138 blows and 2,159 damage from the 64 red dragons, HP never under 165 of 549; `verify_farm_cycle.py`). Steer away from the 11.3% crumble result and the altar lasts for ever; unsteered an altar gives ~9 presses. The new monster is asleep, but the press adds Aggravate and monsters move straight after the prompt, before your key (ularn.py:691-702; monster.py:1664-1669), so it gets a blow in unless Hold Monsters is on or it is a haste pass on which monsters skip (`HASTESELF` even, monster.py:1597-1600). Under the level-98 haste use a two-action cycle: `d` then the killing swing on the skip pass, a safe `pm50<Enter>` then `.` on the other (verified by experiment). The parity is not shown on screen: the pass on which level 98 arrives is a move pass (the counter is set to 99,999, odd), every action after it flips the parity, and a time warp read flips it twice (read from the code, player.py:1430-1470, 1602-1614). The off-pass prayers cost 50 gold each and keep enchanting whatever is wielded (the lab Slayer ended at +29). **Carry the Eye of Larn**: without it the eight demons are not drawn, and the square to swing at has to be found by trial (or by farming at an altar with one open neighbour).
4. **Stretch the 40,000 turns.** The limit is checked only at the home door. Permanent haste from level 98 gives two actions per turn (monsters move on one of them); time warps give back up to 800 turns each; walking under Time Stop is free (no prompts and no melee while it runs, monster.py:1223).
5. **Enter the volcano without ever entering the dungeon** to double the gold term (cancel the halving) (verified by experiment). V1-V5 have altars (2 levels in 3), thrones (1 in 2), statues, books and chests of their own. Costs: no Eye, no DL gems, no bank branch. Without the Eye the demon farm is blind, and the farm is worth far more than the doubling (which can only double a gold term of a few million): take this route only for a gold-only score.
6. Gold term, in order of return per prayer: lance to +8 (593,525), found uniques to +10/+11 (556k-657k), sunsword +12 (579,936); V3-V5 chests and V5 books are at cap as found. Stop enchanting at the cap plus. Each capped item adds ~300k to the score (600k on the direct route).
7. Before going home: sell the Eye and all gems at the bank (`s*`), reading gem perfection first; keep everything in the price list (it scores at sale value without being sold); bank interest is worth at most ~183k points. If the demon farm is planned, sell the Eye only after it.
8. Difficulty adds 50,000 points a level (100,000 direct), but cuts kill experience by 7/(7+k). Level-raise experience is unaffected.

Plausible ceiling: 340M is reachable in about 3,000 turns once a dead throne and a draw-burner are in hand. With the demon farm for the rest of the clock the arithmetic allows 1 to 3 billion; nobody has played it. The binding constraints are `gtime <= 40000` at the door, surviving the Aggravate the farm piles up, and the number of keys a line can afford (about 2 a turn).

## Traps for the unwary

- **Level drain at level 100** wipes all experience above 339,999,999 (two levels for Lucifer) (verified by experiment). Have the amulet of life preservation before farming princes, or kill each before it acts.
- A sit that teleports lands on another level 4 times in 5 in the dungeon and 3 in 4 in the volcano (dungeon_obj.py:508-525); from V1 one result in four is the town.
- Enchant scrolls destroy a +9 or better item 9 times in 10. The altar never does.
- Gem perfection on a gem of arg 16,384+ makes it negative.
- A gift under `gold//10` or under 50: monster or prince, Aggravate, and the gift is charged twice.
- An adjacent monster silently removes the altar, throne and fountain prompts; queued answers then run as commands (`d` opens the drop prompt, `j` walks south, `i` opens the inventory). Check for the prompt text before answering.
- Town spawns a monster every 120 turns (ularn.py:723-727, every `120 - 4*level` turns on any level), so a long prayer or sit session in one place gets interrupted (the lab altar run stalled at prayer 1,723 this way).
- Leprechauns take half of carried gold above 32,767 (monster.py:520-534). Gold weighs 1 lb per 1,000 and a chest 30+arg lb (player.py:1379-1416): the shaft down slips above `45 + 3*STR`, the shaft up above `40 + 5*(DEX+STR)` (object.py:611-615, 636-642) (verified). A slip going down still lands you on V1, 31-50 HP poorer (death at low HP); a slip going up costs 16-35 HP and leaves you on V1.
- Rust monsters, disenchantresses and cubes take a plus per hit you land; type III demon lords (attack 9) strip up to 3 plusses from a random carried item (monster.py:543-562, 1255-1276). Bank the value by selling before a demon farm.
- Winning with a fortune on the same score file leaves a 5% tax that closes the bank and shop next game.
- A book is worth its sale price only unread; reading one from the pack consumes it.
- One step into DL1 forfeits the doubling for the whole game.
- Every building prompt (home, bank, shop, trading post, college) is skipped while a monster is adjacent; the queued `g` then walks.
- Do not reach a perk level (94-99) by one large gain of experience: the perk is skipped.

## Open questions

1. Is the SPEED goal counted in `gtime` or in actions? Decides whether time warp, haste and Time Stop are the main speed tools.
2. Cheapest RNG burner next to a dead throne at low level, before spell points flow (an awake monster in the move window? a door? itching?). Only spell casts are measured (3 draws `mle`/`sle`, 2 draws `pro`/`hel`/`lit`/`cbl`); nothing with a 1-draw step is known except the sit itself.
3. The demon farm is read from the code only. It needs a real-game test of the haste two-action cycle: does the swing always land at level 100 with Slayer, and how much traffic does the piled-up Aggravate draw from the rest of the level?
4. Can a level-1 Rogue under its one stealth scroll reach a V1 book, chest or throne and the shaft up alive? This gates both the loot opening and the direct-to-volcano score route.
5. Real-game check of the dead-throne ladder: the lab runs put the player back after each teleport and topped up HP against town monsters.
6. Does a failed cast give a 1-draw step? (`pro` and the other no-target spells burn 2: answered above.)
7. Can the farm run on both haste passes (a desecration every action, ~180,000 a clock turn) if the blows are absorbed with cancellation, the amulet of life preservation and an enchanted ring of extra regeneration? Not tested.
8. What kills the red dragon (1 spawn in 9) in one action: an orb of dragon slaying triples the hit (monster.py:1338-1342), or steer the spawn away.

## Added by the verifier

- **Demons are invisible without the Eye of Larn** (section 3). The demon farm needs the Eye in the pack, so it does not combine with the direct-to-volcano doubling (the Eye lies on DL15 under a demon prince, dungeon.py:348-352).
- **The farm's weak point is the red dragon**, not the demons: Slayer's 10,000 is for demons only. Lab rate 65,000 experience a clock turn, unsteered, taking no demon blow.
- **Perks are skipped by a multi-level jump** (section 6). Reach 94-99 one level at a time.
- **Throne ladder with look-ahead**: about 920 turns to level 100 in the model instead of 2,500, if a 2-draw and a 3-draw spell and a spell point a turn are in hand (SCORE 2).
- **More and richer books** than the 0-2 roll: canned maps and treasure rooms add books of level+1 and level+2 (section 2).
- **Pack limit** `15 + level//2` slots; building prompts vanish next to a monster; an altar's `i` answer is a 29% monster; interest is not credited at the end; a time warp read costs 2 ticks; a slip down the shaft still takes you down.
- New lab scripts in `swarm/mechanics/experiments/score-wealth/`: `verify_farm_cycle.py`, `verify_desecrate_ids.py`, `verify_rng_burners.py`, `verify_volcano_loot.py`, `verify_wield_anything.py`, `model_throne_skip.py`.

## Corrections

1. Amulet of invisibility resale is 5,324, not 5,329 (`item_value(OAMULET, 5)`).
2. An opened chest gives 1-4 `something` calls (mean 2.2), not 0-3: the loop test `i < rnd(4)` always passes once (object.py:274-278).
3. "Selling beats opening from about arg 10" had no support; the expected values cross at about arg 4.
4. Books: "0-2 a level (mean 1)" is only the fixed roll. Generated volcano levels average 2.0 books, some of arg level+1 and level+2 (canned-map `-` squares and treasure rooms). The V1 book price is therefore 137,727, 192,911 or 270,169, and V5 has capped books of arg 21.
5. "4 in 37 drops are books" holds on levels 7+; it is 4 in 32 on levels 0-3 and 4 in 35 on 4-6.
6. Demon farm: "one swing each" is true of the eight demons only; a red dragon takes about ten swings and hits back. "About 90,000 a turn" is a ceiling; the lab made 65,000. The need for the Eye of Larn was missing.
7. Level perks: added the condition that the gain must end on the perk level (a jump skips it). "99,999-turn effect" is 99,999 actions.
8. Speed's haste is 200+level actions, not clock turns.
9. Cancellation against a prince or Lucifer is not zero: it works 6 times in 100.
10. The claim "3 draws for magic missile" was right but the script that was meant to show it (`rng_draws_per_action.py`) never casts: its second half types into the inventory pager. Re-measured in `verify_rng_burners.py`; open question 6 (draws for `pro`) is answered: 2.
11. Shaft slips: stated what a slip does (down: still descends, 31-50 damage; up: stays, 16-35 damage).
12. Permanence also lengthens the bad running effects, forgets the spell and costs 1 INT.
13. SCORE 5 and 7: taking the direct route or selling the Eye early gives up the Eye the farm needs; said so.

Everything tagged "(verified)" or "(verified by experiment)" was checked and stands. Not re-checked (outside the fifteen claims chosen, left as the reader wrote them): the fountain's experience result, random scroll and potion frequencies, the tax and difficulty carry-over between games, the DND page letters beyond the row arithmetic.

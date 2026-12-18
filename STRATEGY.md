# Ularn master strategy

This is how to win pyularn almost every game. It is distilled from about 175 recorded games: the first ~50, plus the 125-game December 2026 ladder in `POSTMORTEMS.md` and `PLAYTHROUGH.md` (`runs/`) and the campaign playbook (`runs/CAMPAIGN.md`, lessons L1-L183). The difficulty ladder this produced:

| Difficulty | Games | Result | Winning run |
|---|---|---|---|
| 0 | 35 | won | 20261110-221422-s1025457465 |
| 1 | 1 | won | 20261111-203922-s814986881 |
| 2 | 7 | won (1st and 7th) | 20261111-221208-s190626044, 20261112-103927-s1480664053 |
| 3 | 7 | won on the 5th ladder game | 20261112-134712-s1807377592 |
| 4 | 1 | stopped on DL2 at turn 6,624 | — |

**Second ladder (December 2026, five games at a time, see `POSTMORTEMS.md`):**

| Difficulty | Games | Wins | Winning run |
|---|---|---|---|
| 0 | 5 | 1 | 20261212-090846-s2001 (permanent hold via `per`, Umaps cure match) |
| 1 | 5 | 2 | 20261212-094418-s3005 (Slayer on sleeping princes, stairs climb), 20261212-094418-s3003 (`per` on hold at V5) |
| 2 | 5 | 1 | 20261212-103947-s4001 (`per` over hold + wtw + globe + heroism, then Z through walls) |
| 3 | 5 | 1 | 20261212-111100-s5004 (DL2 altar ~900k, Lucifer marked with `sle` + two holds, V4 express elevator to town) |
| 4 | 5 | 1 | 20261212-115913-s6002 (two DL1 altars, sunsword +12; Lucifer marked with polymorph, led away, teleport, cure taken unheld) |
| 5 | 25 | 1 | 20261212-165815-s7042 (DL2 altar, Vorpal +9 sold for 335k, lance; ~25 V1 sleepers lanced under stealth; pulverization detour round a V2 prince; pits V3-V5 with mapping; V5 sleepers cleared, Method D + spell extension) |
| 6 | 10 | 1 | 20261212-183259-s8012 (DL1 altar 887k, lance, AC 45; `vpr` tunnels through V1/V2 rock; Z-hops to a V5 landing 12 steps from the cure; web-marked Lucifer, 3 holds + spell extension) |
| 7 | 5 | 2 | 20261212-193706-s9003 (best score yet, 2,928,585 at T8,744: DL2 altar ~655k; `per` from a genie lamp made stealth and heroism permanent; Slayer killed 5 sleeping princes after bump misses, CL14 → 20; lightning blasts doors and V1/V2 walls; Method E), 20261212-193659-s9001 (DL3 altar by the arrival stairs, sunsword +11 sold for 414k; the College for STR/INT/DEX; heroism during V1 lance sweeps CL7 → 16, HP 37 → 123; `wtw` book on V1; Z under `wtw` V2 → V5 in 2 presses; `tel` marks Lucifer; hold + spell extension) |
| 8 | 15 | 2 | 20261212-225922-s10013 (score 1,287,457 at T16,107: sunsword ~580k, lance, AC 45, College; `vpr` tunnels into V1 lairs; Z across a prince-split V5 map 17; Lucifer marked with `web`, paced at distance 4-5, then hold + extension, cure square probed with `web` ("There wasn't anything there"), teleport under hold), 20261212-225920-s10011 (score 2,376,706 at T14,682: DL1+DL3 altars, Bessman's hammer +12 sold at the 616k cap, lance, AC 45, College; Slayer killed 4 bump-missed sleeping princes on V2/V3, CL19; `per` book on V3 made stealth permanent; dropped the wand of wonder to fall through V3/V4 pits; monster detection + Method E at V5 map 18 (cure 51,6 next to up stairs 51,5); `bal` blasts doors trap-free) |
| 9 | 20 | 1 | 20261213-032150-s11019 (score 1,240,665 at T14,920: two DL2 altars ~1.5M (store chest +24 sold for 603k), lance, AC 45, College; CON raised before heroism for ~6 HP/level; V1 lairs CL9 → 16; 5 prince bumps on V1-V5 handled with hold, teleport or Z; V5 map 5 route pre-walked from stairs to cure; **aggravate method**: at distance 3 on Lucifer's row, read aggravate so he steps off, then hold + extension and walk 56 squares out) |
| 10 | 20 | 2 | 20261213-073615-s12018 (score 944,712 at T15,845: DL1 altar 53,3, amulet of invisibility +24 sold for 617k, lance, College, AC 42; `sle` book on DL2-4; V1 lairs with `sle` + lance CL8 → 15; both store stealths read in town for 1,300 turns; V2-V4 mapped on the way down (V4 map 13's up stairs sealed by princes), Z V3 → V5; V5 map 18, Lucifer invisible asleep on cure 51,6: Method E with `sle` as marker and probe; every volcano door blasted with `mle`; climb by Z/teleport, last teleport from V1 landed in town), 20261213-073622-s12019 (score 2,457,632 at T18,589: sword of slashing 87k + sunsword 580k, lance, energy ring +52, cleverness +17; V1 `sle` sweeps CL6 → 14; Slayer found on V2, `per` made stealth/see invisible/heroism permanent; Slayer killed 3 bumped sleeping princes (a miss never wakes one); `wtw` through rock for Method A on V5 map 1; one magic mapping kept per skipped V level) |
| 11 | 5 | 0 | (ladder stopped here; best 13001 died on V5 at CL15, score 500,011) |

Here is where the 13 ladder games at d2-d3 were lost. Each cause now has a rule below.

- Early game on DL1-3: 4 games. Explored without healing, used `fight` among lemmings, cornered by gnomes or kobolds.
- Altar mistakes: 2 games. A cheapskate gift, or an "ignore", brought a demon prince.
- The climb home with the cure: 3 games. Chained Z into rock, an unscouted route, an invisible prince met under Aggravate.
- Volcano below V1 without the kit: 2 games. A trap door on V5, two dragons on V2.

A later batch of 5 games at d0 (Rogue, seeds 1001-1005) won none, though all five reached the volcano at CL16-19 with the lance and AC 30-45. An **invisible demon prince** killed or blocked every one: three deaths (V1, V2, and V4 while carrying the cure) and two games stopped on V2 and V5 with the route home plugged. Section 7 now has the rules this taught.

The rules that matter most are marked **MUST**.

---

## 1. The plan in one paragraph

Play a Rogue. Survive DL1 on missiles and lemmings, and sell the first finds for healing and armour. Find an altar on DL1-3 and run the **altar money engine**: give 50-gold prayers while wielding things, which enchants them to +9 or more, then sell them at the trading post (×1.4 per plus). A dungeon chest, then the store chest and amulet, then a sunsword at +10 pays for the **lance of death** and the whole volcano kit. Under **stealth**, lance the sleeping lairs on V1 (CL6 → CL15+) and sell the V1 chest (~300k). Go down to V5, read the map to find the cure, lure **Lucifer** off it with **hold monsters**, and take it. Then **climb home on a route you scouted on the way down**, holding monsters still and stepping only on squares you have checked.

---

## 2. Setup

- **Class: Rogue.** It starts with leather armour, a dagger and DEX 14. Never play Rambo (1 HP) or a class with no armour (Ogre, Dwarf, Wizard). Klingon is a workable second choice.
- **Difficulty.** The scoreboard (`~/.pyularn/Uscore` in WSL) forces each new game to the last win + 1. To replay a lower difficulty, back the file up and clear its `winboard`.
- **Taxes.** A previous win may leave a tax bill (anything from 0 to ~20k). Until it is paid, the bank and the DND store are closed and only the trading post buys. Check with `P` in town and pay it out of the first sale, before anything else.
- **Effects of difficulty k (from the code):**
  - monster HP ×(6+k)/6, monster damage ×(6+k)/5, monster AC −k;
  - your to-hit −k, and your melee damage per hit is rnd(WC/2 + STR − 12 − k) + 1;
  - at k ≥ 3, unique deep items appear only 1 time in 4, and statues stop turning into books;
  - smart movement starts at monster intelligence > 10 − k.

  In practice: from d3 on, early melee does about 2 a hit, and the altar engine plus the lance are the only real power.

---

## 0. Tools (use them; they encode rules that agents broke)

- `tools/ugame.py`: play from the shell. `cast GAME mle k` sends the direction only if the game asks for one. After a blocked walk, an unseen attacker, "missed the demon" or "tickles", it **locks** explore/travel_to/pick_up/take_stairs/fight until `unlock GAME`. When locked, the next action is hold monsters / time stop / Slayer / heal / teleport, never another walk.
- `tools/ustep.py`: BFS path over known squares round monsters, altars, traps, doors; `walk` one key per call, stopping on any surprise. Use it for every volcano step with the cure.
- `tools/umatch.py GAME`: match the known map against the canned Umaps levels; on V5 it gives the cure (`!`) square. Won d0 on its first try.
- `tools/altar_engine.py`, `tools/lance_sweep.py`, `tools/ustat.py`, `tools/ugame_auto.py`: see their docstrings.
- The bridge also **refuses** `fight`/`explore` while Hold Monst runs (any hit ends a hold), and every walking skill while you carry the cure in the volcano. Walk those parts with `ustep.py` (`goto`, `walk`, `--canned N` once umatch has matched the level, `slay DIR` to swing Slayer at a sleeping invisible demon). `vgoto.py` / `vexplore.py` / `lance_dive.py` are volcano and dungeon walkers built on it.
- In the dungeon at HP ≤ 20 the bridge refuses explore/travel_to/pick_up/take_stairs (they open trapped doors: two games died to a door shock from full 12 HP on DL1). Walk with `ustep.py` (doors are walls to it) or pass `"doors_ok": true` once the route crosses no closed door.
- **The wait key is `.`** (`s` passes no turn). Any wait loop must check that `turns` goes up. Don't run game loops as background jobs you may kill.
- Keep your scratch files in your own subfolder: parallel agents overwrote each other's `g.py` and sent keys to the wrong game.
- Call `summarize_run` and check it succeeded **before** `ugame.py stop` (the takeaway is at most 200 characters).

## 3. Early game, DL1-DL3 (where most deaths happen)

**MUST: hard rules until you have healing and AC 6+**
1. Once you hold a chest, a gem or 150+ gold, stop and go to town. Sell, then buy 2+ potions of healing, then armour (chain or ring mail plus a shield).
   - Exception: if DL1/DL2 may still hold an altar, keep the first chest. At +9 it sells for ~29k, against 1,745 plain.
2. Below CL5, or with no known healing, fight only lemmings. Walk away from anything else.
3. Back off at the first failed spell, or the first 3+ damage hit, while you are still above 70% HP. Retreat over short ground you already know.
   - Never retreat with `take_stairs` or `travel_to` set to `ignore_monsters`: they take long loops past new monsters.
4. Rest to full before every `explore` call, and call `explore` with `ignore_monsters=false`.
5. Hit the monster that is actually hurting you, with its direction key. Never call `fight` when lemmings and a real attacker are both adjacent: it swings at the lemmings.
6. If you are cornered and have a straight line to the attacker, read unknown scrolls before drinking unknown potions. Pulverization and teleport are common.
7. **Trapped doors (killed a d0 game on DL1).** On canned-map levels each closed door has a trap value rnd(30); a failed open (7 in 11) with value 7-8 shocks for rnd(20), 6 adds rnd(400) Aggravate, 9 costs 1 STR. Each fires once. The walking skills open doors themselves, so below 21 max HP route round closed doors by hand (`ustep.py`). Doors on random levels are not trapped.
8. An unknown teleport trap on DL1-2 can drop a CL1 character to DL3. If it happens, find the up stairs at once; do not explore. A quasit there hits for ~5 of your 12 HP.
9. The Rogue's starting scroll is always **stealth**; never read it as an unknown. At d0-d4 keep it for the volcano. At d5+ read it on DL1 at once (section 12).

**Difficulty 3 and up:** the per-difficulty early-game rules (numbers, the stealth opening, lemming fortresses, slow-monster timing, town, dark levels, unknowns) are consolidated in section 12 (d3-d9) and section 13 (d10+).

**Other early-game knowledge**
- **Brass lamp:** step on it and rub (`r`). ~20% per rub a genie teaches any spell by code; ask for `per` (permanence). ~10% of rubs cost half your HP and the lamp vanishes 15% of the time, so rub at full HP. Two of five d0 games found one on DL1; the winner used its `per` to make hold permanent for the climb.
- **Magic missile is the early weapon.** At INT 12 it fails about 1 cast in 3, so never count on it as a rescue.
- **Lemmings** never hurt you, and farming them with `fight` reach 2 gets you to CL6-7.
  - Every melee hit breeds another 40% of the time.
  - At d0-d3 farm in an open room, never in a corridor (lemmings plug it permanently). At d4+ farm only from a fortress (section 12). Lemmings don't follow you between levels, but shops won't open while a monster is adjacent, so never farm near them.
  - One magic missile kills a whole line of them without breeding.
- **Giant ants and centipedes** drain STR permanently. Kill them at range. A potion of strength resets STR to 12.
- **Rust monsters** (DL3+ at d3), **disenchantresses** and **gelatinous cubes** dull your weapon each time you hit them: any weapon, even at +0 (a +0 hammer went to -2; -10 disintegrates), and their hits rust armour (chain mail to -5). Rust monsters took a sunsword from +4 to +2 during one prayer session. Kill them with missiles or cone of cold, or unwield first, or walk away.
- **Nymphs** steal carried items, but not worn or wielded ones; AC 15+ makes them miss. **Leprechauns** steal gold: bank it before DL3+.
- **White dragons** can appear by DL3-6: leave the level. **Wraiths and vampires** drain levels: leave the level, or read undead protection.
- **Arrow and dart traps** hit you every turn you stand on them. After a "hurt" result, step off before resting.
- **Unknown items.**
  - Never read unknown scrolls in the dungeon. Carry them to town and buy one scroll of identify (3,400), which names everything you carry.
  - Before reading any unknown scroll, take off or unwield +9 gear: an enchant scroll crumbles a +9 item 90% of the time.
  - Unknown potions are a last resort.

---

## 4. The altar money engine (has worked in every game that ran it)

**Mechanics (dungeon_obj.py):**
- Pray with `p`, then `m`, then the amount.
- **Gift = max(50, gold carried before paying ÷ 10).** There are two checks (dungeon_obj.py:211-224):
  - **Insult:** a gift below (gold left after paying) ÷ 10 means a 50% chance of a demon prince plus 1,500 turns of Aggravate. That is certain death early.
  - **Summons:** a gift below (gold before paying) ÷ 10, or below rnd(50), *certainly* summons a level+2 monster, adds 500 turns of Aggravate, and takes the gift twice.
  - A d6 game paid gold÷11 + 2 (74 of 798). It passed the first check, failed the second, and a centaur killed it at CL3.
  - Better still, carry 500 or less, so 50 always suffices.
- Each paid prayer gives:
  - 1 in 8: the wielded item +1 or +2;
  - 1 in 8: worn armour or shield +2;
  - often: +3 AC for 800 turns.
- Armour stops at +9 and is never destroyed. A wielded item past +9 still gains about 2.4% per prayer.
- **Never fight while standing on the altar.** The prompt comes back after the fight and the next key answers it: a d2 game's `wd` desecrated and the summoned assassin bug killed it on DL1. The bridge now lets only `p` answer an altar prompt. Buy 1-2 healing potions (900 at d2) before starting the engine.
- **Wield the target item before running `altar_engine.py`** (it does not wield it; one game spent 30 prayers on the lance).
- **d2 altar numbers:** dungeon chest +1→+9 in 16-30 prayers; store chest +3→+11 in ~50 (57k); sunsword +0→+11 in ~100 prayers (414k), +12 in ~170 (580k, the cap). The engine takes ~2,000 turns and 12-17k gold of prayers.
- A gift below rnd(50) can summon a monster: always give at least 50. Rings and belts work just by being carried (there is no "put on"); drop the DEX ring to fall into a pit.
- The cure is only "a magic potion" until identified, so the bridge's cure lock does not fire: walk with care yourself once you have taken it.
- **Never send keys while an altar prompt may be up**: a stray `d` desecrates (2,500 turns of Aggravate in one d0 game). Confirm `input.kind == command` before anything else.
- At d0 a store sunsword went +4 → +11 in ~70 prayers (414k) and +23 in another game (the trading post caps a sale near 580k). Rings reach +9 in 15-25 prayers.
- Never pray free (`j`) at d3+: it brings centipedes and rust monsters. Never answer "ignore", and never press Esc (that also counts as ignore): it summons a monster 30% of the time and adds up to 450 turns of Aggravate. The prompt takes only `p`, `d`, `i` or Esc, so arriving with too much gold still means giving at least a tenth of it.
- Armour blessings pick the shield or the body armour at random. Once the shield is +9, take it off, so every blessing lands on the armour; take the armour off once it is +9 too.
- End every prayer batch by stepping off the altar, so no prompt is left pending for the next call.

**MUST: the altar invariant (two games died from breaking it)**
1. Keep spare gold in piles 4+ squares from the altar.
2. A refill is always its own `send_keys` call:
   1. walk to the pile;
   2. drop everything but 450 (`d.<pile−450><Enter>`);
   3. step off the pile at once (dropped gold is picked up again the moment you spend a turn on its square);
   4. walk back without crossing the altar.
3. Then call `get_state` and check that gold is **≤ 509** and that your position is the altar square.
4. Only then send a prayer batch of at most 9 prayers. Each prayer is `pm50<Enter>` followed by a step off and back on (e.g. `hl`), because the prompt only comes back after you step off and on.
5. Never combine a refill and prayers in one call.

**What to wield while praying (sale price is ×2 base, ×1.4 per plus):**
- Any item gains about +1 per 5-7 prayers up to +9. Past +9 it can take 40-180 prayers per plus, so don't plan beyond +10.
- Proven order:
  1. a dungeon chest to +9 (~29k), or a sword of slashing to +9 (87k), which pays the tax;
  2. the store chest (+3 when bought) and the amulet of invisibility (+5 when bought), each to +9 (~29k and ~21k);
  3. a store sunsword to +10 (295,771). That alone pays for the lance and the kit.
- Jackpots seen: Bessman's hammer +9 = 314,503; a store chest at +18 = 602,961; sunsword +12/+13 ≈ 580k.
- Wield rings at the altar as well: cleverness, dexterity, protection and energy each reach +9 in 9-18 prayers. Wear plate and shield while you do it, so armour blessings land on them at the same time. That gave AC 45 and INT 23+ by CL7 for about 6k gold. INT 18+ means spells never fizzle.
- The walking skills (version 7) route round known altars and stop on an unknown altar with its prompt pending. Answer it yourself, giving at least max(50, gold ÷ 10).

---

## 5. Shopping and the gate before the volcano

**The DND store never restocks.** A trip back to town for more stealth or hold monsters finds the shelf empty, so don't plan one. Per game at d3 it holds 1 raise level, 2 stealth, 2 hold monsters, 2 teleport, 2 time warp, 1 heroism, 4 enlightenment and 2 magic mapping. Buy all the volcano consumables in your first big purchase.

**Buy:**
- lance of death (200k): every hit does 10,000 to non-demons;
- stainless or plate armour, shield, enchant armour;
- raise level;
- energy ring;
- every stealth, hold monsters and time warp scroll;
- every enlightenment and magic mapping scroll;
- 3+ teleport;
- 2+ instant healing;
- heroism;
- aggravate monsters (for the Lucifer lure);
- identify, before reading anything you found.

**Sell gems at the bank,** never at the trading post: the bank pays 100 × the gem's value, the post only 20 ×.

**MUST: the gate.** Don't take the volcano shaft until all of these are true:
- CL6+ (the raise level potion);
- AC 25+;
- the lance;
- 2 hold monsters, 2+ teleport, 2+ instant healing, 2 stealth, magic mapping;
- full HP;
- gold banked: it weighs about 1 lb per 1,000, and the shaft slips you (30-50 damage) above 45 + 3×STR.

Read stealth at the top of the shaft in town. The landing square is random and can be next to an awake dragon.

- **Time stop** (`stp`, 1 SP, ~rnd(20)+2×CL turns) freezes your own timers too, and reading, quaffing and casting are refused while it runs. Read hold or heal first; use it only to walk away or strike.
- **Awake spirit nagas** hit for 10-18, confuse, breathe fire and drain levels: kill them only asleep.
- Keep the ring of regeneration. Unidentified scrolls and potions can't be sold; one identify (3,400) early found a scroll of life protection in one game. Gems are cheap (a diamond fetched 1,300-1,600).
- DND stock at d2: 1 book, 1 chest, 1 amulet, 1 raise level, 2 hold, 2 stealth, 2-3 time warp, 2-3 teleport, 3 instant healing. The Rogue may also find stealth scrolls in the dungeon.
- **Stealth does not re-freeze a monster that is already awake.** Under stealth only monsters within ±5 columns / ±3 rows move; with aggravate ±10/±5.
- **Never send inventory keys on a shop or bank square**: the "go inside" prompt swallows them (one game bought a stray longsword). Drink unknown dungeon potions in town, off a shop square, to free pack slots; pack slots (15 + CL/2, no stacking) are the real limit on the kit.
- **d1 altar numbers:** dungeon chest +1→+9 in ~30 prayers; sunsword +0→+10 in ~120 prayers (296k) and +4→+13 in ~150 (580k, the cap). Two DL1 altars gave 580k by turn 3,600 in one game.
- Read stealth plus time warps in town before the shaft: one game got 2,083 turns of stealth from one scroll and three warps.
- **Keep the strength ring on until you are down the shaft**: selling it dropped STR to 11 and the slip cost 34 HP.
- You can buy the whole store at once and drop the surplus on town floor squares as a stash; a V1 shaft-up round trip to fetch it cost about 50 turns of stealth.

**Time warp** extends every running effect by 100 turns per mobul it goes back. But 25% of reads go forward instead, which cuts 100 turns per mobul (and ends a running hold at once). Read stealth, then warp, in town, never while hold is what protects you.

---

## 6. V1: levels, books and the second fortune

- **On every V1 entry, find the down stairs first** (enlightenment / magic mapping), then sweep only lairs on or near that route. `lance_sweep` walks to the nearest visible monster anywhere: one d2 game spent 150 of its last 477 stealth turns on a detour and died to a prince woken beside the only down stairs.

- **V1 holds sleeping invisible princes too (d1).** Sweep lairs outward from the shaft-up and stop when stealth ≤ (route to the exit + 60). A d1 game drifted to the far end, stealth ran out, and a prince killed it in one turn at CL17/AC34.
- **`vpr` tunnelling (d6 win):** on V1/V2, `vpr` (1 SP) clears the 3×3 around you. Cast and step costs 2 turns a cell, and wall cells never hold princes or trap doors. With expanded awareness running, tunnel along a wall band and lance lairs from the tunnel. `tools/d6h2_tunnel.py` walks this way and refuses to cast next to an altar.
- **Z-hopping on V5:** each Z press has a ~1.3% chance of death in rock. `tools/d6h2_zhop.py` presses Z until the landing is within N steps of the cure on the matched canned map (6 presses gave 12 steps in the d6 win).
- **Lucifer can move 2 squares in one unheld turn** (40,4 → 42,5 on V5 map 8) and can sit on the only entrance square. Pick a waiting square whose pull takes him off your route. Budget 3 holds plus spell extension. A `web` cast on Lucifer or on an empty square does not break a running hold, so use it to probe the squares near the cure. Hold keeps running through a volcano teleport. Never drop the healing potions to make pack room.
- **A statue can block the V1 shaft-up** (map 17 at 25,1): cast `vpr` next to it, which turns it into a book. Never cast vpr beside an altar (4 demon princes).

- Under stealth, sleeping monsters stay asleep unless you hit them; misses wake nothing.
- Read magic mapping, then stand next to each sleeping lair and call `fight` with reach 1 (`min_hp` ~0.8). It lances every adjacent sleeper. Three lairs take you from CL5-6 to CL15-16.
  - Never use reach 3.
  - `fight` misses diagonal sleepers between wall corners; finish those with single keys.
- **Sleepers worth knowing:**
  - Spirit nagas have AC −20, so expect about 1 hit in 4 swings; pulverization kills them.
  - Platinum dragons (150 HP) survive a pulverization.
  - Purple worms (130) and red dragons (120) are good pulverization targets, with a wall behind the ray.
- **Read every book.** You want, in order of value:
  - **permanence** (`per`): adds 99,999 turns to every running effect, once;
  - **walk through walls** (`wtw`);
  - **hold monster** (`hld`);
  - **time stop** (`stp`);
  - **teleport other / sleep / web**, which mark Lucifer.
- **Take Slayer** if you see it. With it wielded, any hit on a demon does 10,000. A sleeping demon prince under stealth dies in 18-51 swings and takes you to CL18.
- **The V1 chest** sells for ~300k. Carry it up the V1 shaft-up (not where the town shaft dropped you; find it with enlightenment), and spend it on a second kit trip.
- V1's up stairs are a dead end. The ways out are the shaft-up, a teleport (25% to town), or Z (25% to town).

---

## 7. Descending V2 → V5

- **Volcano levels** are canned maps from `pyularn/data/Umaps` about half the time. Match the cells round you (or a magic-mapped level) against the file to get the layout, the sealed pockets and, on V5, the cure square (`!`). Stairs and items are placed at random.
- **Wield Slayer, not the lance, on V2 and below** whenever you are not striking a visible non-demon. A lance hit on a sleeping prince only "tickles" and wakes it. Two d0 games died exactly so on V2 (CL17-19, AC 40, with hold, healing and teleports unused) when a script re-ran `explore` after "blocked" / "You missed the demon prince".
- **d5+: before the shaft, buy every mapping, enlightenment, stealth, time warp and teleport scroll** (the store does not restock), and explore DL3-8 for more scrolls and books first. One d5 game arrived in a sealed V1 pocket (map 14, 63,13) and was stranded by an earlier version of the floor rule, which banned every unseen step without a probe; that rule was wrong (see below). `sle` (spell 3) and `web` (spell 6) come only from books found on DL1-3; a book from DL4+ teaches spell 9 or higher. Read every DL1-3 book. A volcano teleport goes to level rnd(4)+level−2: from V1 that is 25% town, 25% V1, 25% V2, 25% V3. From V2 or deeper it never reaches town (dungeon_obj.py:518).
- The store's book is a level-2 book (store.py:133): each read teaches spell rund(8), so 1 in 4 is `sle` or `web`. A DL1 book (rund(5)) gives `sle` 1 time in 5. Buy and read it.
- **On V5, find the up stairs before taking the cure** (mapping/enlightenment, or a walk you probe). Carry 4+ teleports: from V5, 3 in 4 land on V5 again. Canned V5 doors are trapped (about 1 in 30 Aggravate per failed open). Under Aggravate, killing your way through a corridor swarm is a losing trade: each lance kill under hold breaks hold for one round.
- **`drl` Lucifer lure (worked once at d5, game 7013):** cast `drl` at Lucifer from an adjacent square. He is immune, so the hold is not broken, but he becomes the last monster hit, and that monster moves even asleep. The cost is half your HP. Stand at Chebyshev distance 3 from the cure and let hold hit 0 for exactly one turn; he steps (into the wall) and leaves the cure. Then re-hold and take it. Do not use `mle` (it is reflected). On V5 map 12 a sleeping prince lies on the Eye square (16,6), and `ckl` from 16,7 marks that prince, not Lucifer.
- A scroll of spell extension doubles a running hold.
- **d5+: keep volcano floor steps to a minimum, and DO NOT probe with spells.** A prince blow at d5 is 147-274.
  - **Probing marks the prince.** A `sle`/`web`/`drl` probe that finds an immune monster sets it as the last monster hit (spell.py:594). From then on it moves every turn even while asleep, so a probed prince next to you attacks at once. A d5 game at CL17 died this way on V3 (seed 7034).
  - **Bumping is the lesser risk.** A blind step onto a sleeping prince is a bump attack: about 7% of bumps hit and wake him, and a miss ("You missed the demon prince", the bridge LOCK) leaves him asleep. Two d5 games died on V4 after several lucky misses.
  - **The levers, in order:**
    1. `wtw` inside walls (`wallwalk.py`; monsters sleep on floor);
    2. pits and Z under `wtw` (`zclimb.py`);
    3. magic mapping / enlightenment plus `umatch`, then the shortest route over squares already seen;
    4. no frontier exploring at all (`explore` and frontier scripts are banned in the volcano).
  - Once a miss shows, route round that square for the rest of the level.
  - Probes remain useful only for marking Lucifer on purpose (methods D/E).
- At d5 a Rogue had only 73 HP at CL17: no reserve survives a prince. Prefer Slayer (cuts demon damage to 10-50%) and `glo` (globe) before V3.
- Casting `per` while stealth runs makes stealth permanent, but then a sleeping Lucifer never moves unless marked: carry `ply`/`sle`/`web`/teleport-other or an aggravate scroll. Volcano books give spells 9+ (`ply` 16, `tel` 30); the store's book only spells 0-7.
- The altar prompt does not appear while any monster is adjacent: clear lemmings off the altar first. Ring mail + shield (AC 8) made DL1 monsters do 0 at d5.
- **Never let stealth lapse in the volcano**, not even for a few turns: renew it at ~60 turns left. Never `rest` under stealth (every turn spends it); drink instant healing. A d2 game let it hit 0 for a few turns on V5, renewed it, and a woken prince did 194 two turns later.
- **Aggravate in the volcano = leave that same turn** (teleport scroll, or stairs if you stand on them), even with hold running. It moves every monster within ±10 columns / ±5 rows, asleep or not. A d2 game opened a V2 door, got a trap-6 Aggravate, stayed to lance dragons in the doorway, and an unseen second prince did 127 in one blow.
- **Never open a volcano door by hand.** Blast it: lightning (`lit`), cone of cold or a pulverization scroll (6,100) does it in one cast with no trap.
- **An awake prince next to you follows you down or up stairs**: stairs are no escape. Read hold, then teleport. A scroll of life protection revived one d2 game once; the prince followed it down and killed it again.
- With the DEX ring on you are still not safe on a pit: at DEX 24 and ~84 lb a d4 game fell ~12% per turn standing on one. Drop gold (1 lb per 1,000) before crossing a pit you must not fall through.
- Every spell costs 1 SP; a fireball (40+ damage) blasts a volcano door.
- In the volcano, `travel_to`/`explore` with `ignore_monsters=true` is refused by the bridge unless stealth is running (a d4 game took 176 from an invisible prince in about 3 steps that way).
- To drop through a pit with the DEX ring on, raise pack weight (pick up a longsword, +20) and step on and off until you fall; drop it below.
- **Pit falls:** you fall if rnd(70) > 9×DEX − pack weight, plus 4% always. Stainless plate weighs 40, gold 1 lb per 1,000. At DEX 14 and ~92 lb you fall ~40% of steps. Keep the dexterity ring (DEX 25) on for V5, where pits kill; take it off only to drop through the V3/V4 pit. Carry the wand of wonder for V5 if you can (a d2 game had to strip AC 45 armour to cross a V5 pit and then died to one prince blow at AC 24).
- **V5 map 1 is a single-file spiral** whose routes step on pits (55,13 arrival→stairs, 5,7 stairs→cure). Pits are not in Umaps (they are random): check `objects` and plan pit-free routes on arrival; if none exists you need the wand or wtw.
- **Volcano teleport scroll:** lands on level rnd(4) + level − 2 (capped at V5), i.e. one level up only 25% of the time.
- **V5 pits are bottomless (death).** One V4 pit (map 14 near 10,10) lands in a sealed pocket of V5 map 12 whose only exit is such a pit: keep a teleport. A volcano teleport scroll goes one level up 25% of the time, otherwise elsewhere on the level (from V4 it reached V5 half the time).
- **Use stairs where they exist** (V1→V2→V3). V3 and V4 drop by pit. A pit drops you when pack weight is above 9 × DEX − 70 (below that, only about 4% of the time), on about 80% of the steps onto it. To fall, take the DEX ring off; to cross a pit safely (a heavy pack on DL1-15 can make one impassable), put it on. A volcano pit fall does up to 3×level+3 damage, so cross at full HP.
- **A carried wand of wonder stops every pit and trap door fall.** Drop it beside the V3/V4 pit before stepping in, and pick up another later if you can.
- Vaporize rock and wall-crumbling spells work only on V1 and V2.
- **Z (innate teleport, CL10+)** lands you 1 level up to 2 down. Each press has about a 1.3-2% chance of killing you in solid rock, unless wtw is running.
  - **MUST: never press Z twice in a row** to dodge something.
  - Teleport scrolls carry no rock risk.
- **MUST: scout the road home on the way down.**
  - Climbing from V5 or V4 puts you at the same x,y on the level above.
  - On each level, find the up stairs and clear the sleepers on and beside the route while stealth is up.
  - Note the coordinates.
- **Keep the mapping scrolls for later:** one enlightenment and one magic mapping for V5, plus one enlightenment for each climb level. Don't spend them all on V2-V4.
- **Doors.** A failed open can add Aggravate, which overrides stealth and wakes everything within 10 columns and 5 rows.
  - The skills (v7) route round closed volcano doors.
  - Blast doors instead: lightning, cone of cold or pulverization (40+ damage). Lightning and pulverization also crumble walls on V1/V2 (52+ damage).
  - Or open a door by hand only when no sleeper is in your 11×7 window.
- **MUST: demons are invisible.** Demon lords, demon princes and Lucifer never show on the map unless you carry the **Eye of Larn** (`gfx.py`, `monster.py`). A potion or spell of see invisible does not help: it reveals only invisible stalkers.
  - The Eye lies on the `~` square of DL15, which is always a canned map, under a sleeping demon prince. Under stealth with Slayer, kill the prince and take the Eye before the volcano. The bank buys the Eye for up to 250k, but keep it if you are going down.
  - Without the Eye, the signs of a demon are: `attacked_by` in `get_state` naming an attacker the map does not show, a 30+ HP hit from nothing, "You missed the demon prince", or `travel_to` reporting a route blocked for no visible reason.
  - On any of those signs, act at once: read hold monsters, then drink instant healing or read teleport. Never send another `travel_to`, `fight` or walk script, and never `fight` with reach above 1 to clear a "blocked" route. Two games died by making one more move after such a sign, with hold, healing and teleports still unused.
  - Have stealth running on every volcano step, including when you come back down after a trip up. Three of the five games met their prince just after stealth ran out or was not renewed.
- **Demons.** On V3-V5, wield Slayer while moving; the lance does only 300 to demons.
  - "D" may be a dragon or a demon prince: read the monster name in `get_state` before coming within 2 squares.
  - A demon prince did 95-193 a turn at d2.
  - "You missed the demon prince" means an invisible one is sleeping on that square: don't step in again.
- **Monster window.** Without Aggravate, only monsters within 5 columns and 3 rows of you move. Anything further away can't come to you, so plan rests and detours around that box.

---

## 8. V5: the cure

- **MUST: trap doors.** V3-V5 have invisible trap doors. On V5 a trap door is an unrevivable death "to HELL", and one can lie under a monster you just killed.
  - Minimise floor steps on V5 above everything else.
  - With wtw (1 SP, 6-15 turns; recast before each wall band), travel inside wall cells and step onto floor only at the cure square and the stairs.
  - A wand of wonder protects you completely; keep one if you find it (you dropped yours above the V4 pit, so this means a second one).
  - Invisible trap doors trigger on 5 steps in 17. One or two lie on each of V3-V5.
  - A teleport scroll is a good V5 opener: it lands near the target with fewer steps.
- **Buy every magic mapping and enlightenment scroll in the store before the shaft, and keep one for V5.** V5 is always canned (umatch finds the cure from about 20 seen cells), but its up stairs are random. A blind V5 walk to find them is a trap-door lottery that `web` probes cannot detect. A d5 game at CL16 / AC 45 died this way on V5, six squares from the cure, after V2 had used both its enlightenments. One enlightenment covers ±25 columns and ±7 rows.
- An energy ring prayed to +17 at CL12 gives 1 SP per turn at d5 (ECOUNTER ≤ 0), so you can cast `wtw`/`web` every turn. Getting from +12 to +17 cost about 30k gold. Rings work just by being carried; dropping a ring is the only way to "take it off". Drop the DEX ring before pit-hopping: the fall chance rises from ~3% to ~27% per step.
- **`web` with the lance of death wielded kills any adjacent non-demon for 1 SP**, with no to-hit roll (rnd(3)+2 blows of 10,000; lemmings die without splitting). It fails on red, silver, green and platinum dragons, cubes, ice lizards and invisible stalkers. Fireball cubes, because melee dulls the lance. `tools/d5j4_webloop.py` explores the dungeon this way (not the volcano).
- Take off armour of +9 or more before reading an unknown scroll: enchant armour destroys an over-enchanted piece. Hold and other level effects end when you change level. An express elevator up in the dungeon goes to a random shallower level, not town. The `enl` spell maps ±15 × ±5 for 1 SP.
- Lancing sleeping V1-V3 lairs under stealth is free XP: 3 platinum-dragon lairs took CL12 → CL16 with no damage.
- **Before taking the cure, check the way out.** Walk or wall-walk the route from the cure square to the V5 up stairs and clear it under stealth. Two games had the cure or stood next to it and found the only corridor to the stairs plugged by an invisible prince.
- On arrival, read magic mapping (or match the 8 cells round you), then run the Umaps matcher to find the cure square.
- Under stealth, lance the cure room and your route.
- **Lucifer** (invisible, 32,767 HP, hits for 121-220 plus a level drain) sits on the potion. Make him take exactly one step, then freeze him. His step is deterministic: the first of S, E, N, W, NE, NW, SE, SW that lowers his distance to you. He walks through walls.
  - **Method A (proven at d3, no marking spell):**
    1. Drink heroism (INT 24, no fizzles).
    2. Cast wtw and stand in the wall beside him.
    3. Read hold, then cast `tel`/`sle`/`web` at him. "Resists" or "no effect" means he is marked.
    4. Go back inside the wall to distance 3.
    5. When hold ends, he steps once. Read hold #2 immediately.
    6. Probe the cure square with a spell ("There wasn't anything there!").
    7. Take the potion from a wall cell.
  - **Method B:** wait 6+ columns from him on his row until stealth ends, then step to distance 3-5. Every monster in the window moves once, so he steps off. Read hold at once, probe, and take the potion.
  - **Method C:** from 2+ squares away inside a wall, read aggravate monsters. He steps once; hold, take the potion. The scroll adds 800 turns of Aggravate, which is still running for the whole climb (one game had about 1,480 turns of it left on V4): everything awake hunts you, so the hold must never break. Prefer A or B when you have the time.
  - **Method D (both d1 wins):** wait outside his window (±5 columns, ±3 rows, e.g. 4 rows away) until stealth runs out, then take one step into the window: he steps toward you and off the potion. Read hold at once (scroll 30 turns; the `hld` spell lasts rnd(10)+CL turns for 1 SP but fails ~4%), probe each square with web or drain life ("There wasn't anything there!"; drain life costs half your HP), take the potion, and cast `per` with the hold running if you know it (CL12+).
  - Lucifer reflects bolt spells (magic missile, fireball, lightning: "returns your puny missile", -13 HP to you), and a reflected bolt does **not** mark him (spell.py returns before setting the marker; a d4 game wasted two holds this way). Mark him with `sle`, `web`, `ply` (polymorph) or teleport-other: "resists" / "doesn't sleep" / "isn't affected" means he is marked. Magic fire, drain life and cloud kill also mark him without breaking hold.
  - **Method F (d4 win, no hold needed):** a marked Lucifer moves only while he is inside your x−6..x+7, y−4..y+5 box. Lead him 6+ squares away along a corridor, read a teleport, and come back to the cure on squares whose box leaves him out: he stays frozen.
  - The last monster hit moves from a slightly larger window (-6..+7 x, -4..+5 y). Princes and Lucifer walk through walls and pick their step deterministically, so you can plan loops that leave a chasing prince behind you; one that trails directly behind you never attacks while you keep moving.
  - V5 holds about 5 invisible princes at random plus Lucifer; at d1 a prince still hit for 17-43 through Slayer and AC 55, and drained levels. Scout the exit or keep a teleport before taking the cure.
  - **Method E (d3 win, no wtw):** stand next to him, read hold, cast `sle` at him ("doesn't sleep" marks him as last monster hit; the last monster hit moves every unheld turn even under stealth). Back off to distance 3 on his row; when Hold leaves `effect_turns`, take one turn (he steps once), read hold #2, probe the square, take the potion.
  - **Plan the exit from the cure square** so you stay out of his box (more than 5 columns or 3 rows) while the hold runs: a d4 game passed within 4 columns, lost its second hold, ~47 HP and 2 levels, and later died with the cure.
  - **Never step toward him unheld,** and never wait at distance 2.
- **Right after taking the potion:**
  - **The d2 win's endgame (best line so far):** with hold running, cast `glo` (globe), `wtw` and drink heroism, *then* `per`: hold, walk-through-walls, invulnerability and heroism all become permanent. Walk home only through wall cells (`tools/wallwalk.py`): invisible princes and trap doors are on floor squares. Where the up stairs are unknown, press **Z** (`tools/zclimb.py`): a teleport kills in rock only when wtw is *not* running (dungeon_obj.oteleport), and always lands on an empty square. 102 presses took it V4 → V2.
  - Probe Lucifer's square with `sle` or `web` only (he is immune, so nothing is hit and the hold holds); never a damaging spell.
  - If you know permanence, cast it with hold + stealth + wtw + globe all running (the d0 winner did this: the hold carried over to every level climbed, and monsters made on new levels stood still too) (check effects first: Aggravate would become permanent too). Then walk home inside walls; nothing moves unless you hit it.
  - Otherwise, cast globe, keep hold running, and start the climb.

---

## 9. The climb home (three cure-carrying games died here)

**MUST:**
1. With the cure, on volcano levels: no `fight`, `explore`, `travel_to`, `pick_up` or `rest`. Use single-step keys, 1-2 per call, onto squares you have checked in `get_state` (no altars, traps, unknown "D"s). Plan routes with a BFS that treats altars and closed doors as walls.
2. Keep hold running all the way: recast the `hld` spell with a few turns to spare, with hold scrolls as backup.
   - Never read time warp while relying on hold.
   - Hitting any monster ends the hold, even one you could not see. A walk script must check each square for a monster before stepping, and stop on any "You hit" or attack message. One game, carrying the cure, broke a 723-turn hold by walking into an unseen xvart, and the prince on V4 then killed it.
   - If the hold does break, read hold again at once and wield Slayer before anything else.
3. Wield Slayer if you have it.
4. On each arrival, read enlightenment, then walk the planned route to the up stairs.

**Tactics:**
- **Any hit on a monster sets hold to 1** (it ends next turn), even killing an xvart. A missed swing does not. One d1 game held the cure and died on V4 when its explore loop lanced a held dragon. Walk round blockers; if you must strike, re-read hold first.
- Budget one magic mapping or enlightenment per climb level; without one the d1 game above had to explore with the cure.
- Climbing stairs to a level with no down stairs puts you at the same x,y, possibly in a sealed pocket (V3 5,5 among red dragons in one game); the lance cut a way out.
- **Under a permanent hold, a held monster in a 1-wide corridor is a wall** (hitting it breaks the hold). Carry 2+ teleport scrolls for this; a volcano teleport can also lift you a level (V2 → V1 in the d0 win).
- On canned volcano maps a `D` is often a closed door, not a dragon: check `monsters` before treating it as blocked.
- **Hold is a heal window.** When an awake monster hits hard (platinum psionics 54), read hold, drink instant healing, then strike at full HP.
- **Two or more awake attackers adjacent:** heal or hold first, then fight from a 1-wide corridor.
- **Blocked by a sleeper** on the route while under a permanent hold: kill it, take one round (with AC 30+ dragons do 0-13), then re-read a hold scroll. Never Z around it.
- **Invisible prince** plugging the route: hold, then go round inside walls, or read a teleport.
- **Doors:** stepping onto a closed door asks "(o)pen or (i)gnore", and opening it puts you in the doorway. Count your keys so the next one isn't an attack.
- **The volcano up elevator** goes to DBOTTOM + rund(depth): town 25% of the time from V4 (V4 map 18 has one at 11,15). Skills refuse to step on it; step on by hand. The d3 win climbed V5 → V4 → town this way.
- **Slayer is poor against volcano non-demons at low STR** (an xvart and an urchin did 10-25 a hit through several swings): lance visible non-demons, Slayer only for demons and for moving (`vexplore.py` with LANCE= and SLAYER= slots swaps for you).
- **Every attack made while standing on an item re-asks take/ignore** and eats the next key: answer `i`.
- **Fast exits:**
  - an up elevator goes to a random higher level (from V4, 25% to town);
  - from V1, a teleport scroll lands in town 25% of the time;
  - the V1 shaft-up.

  Keep one teleport for V1.

---

## 10. Tools and habits

- **Send one prompt-answering item per call.** Item, stair, door, shop and altar prompts swallow queued keys, and the prompt on a stairs or shop square comes back after every action there.
- **Cast spells in two calls:** `c` plus the code, then the direction only after "In What Direction?". A fizzled cast turns a queued direction into a move or an attack.
- **Rest in batches of 10-20** (5-10 in the volcano), and read HP and monsters between batches. Never rest at low HP on a teleport landing square or next to a known dragon.
- **Use `take_stairs` with care on DL1:** going down, it can route over the dungeon entrance and return you to town. Use `travel_to` to the stairs' x,y instead.
- **`pick_up` with no target** also re-takes items you dropped.
- **Pack slots** are 15 + CL/2. Sell junk before a big buy.
- **To see a chest's plus,** wield something else, then the chest again. `get_state` shows a wielded item's plus only in the "You wield ..." message, not in the inventory list.
- **Budget the calls.** A game that takes 300+ calls to reach the volcano runs out before the climb. Aim to be on V1 by about call 150. A short Python script that sends many walking steps in one shell call cuts the count a lot, but it must stop at the first sign of trouble (HP drop, attack message, prompt).
- **Helper scripts:** `tools/` holds about 60 of them, each with a docstring (Umaps matcher `umatch.py`, safe walkers, lemming farming, slow-monster casting, altar supervisors, volcano sweepers). Read the docstrings before writing a new one.

---

## 11. What changes with difficulty (tested through d11)

- **The early game is the bottleneck, and it gets worse with every step.** Melee hits at the 5/71 floor from about d5, while monster blows grow until about d7 and monster HP keeps growing. Lean on stealth looting, lemming fortresses, turn-parity `mle` and AC from sold finds before fighting anything. About half of all games from d5 up died on DL1-3.
- **The engine depends on an altar on DL1-3.** Every win ran one. Without one (13004), XP and gold stall around CL7. The fallback is selling found chests, gems and unique weapons.
- **The volcano is decided by never touching an awake prince, not by HP.** From about d7 his blow no longer grows. Stealth turns, hold scrolls and a climb scouted on the way down decide it.
- **Store stock is the hard ceiling** on stealth and hold. Without permanence, wtw or hold-monster books, a climb has to fit inside 2 stealth + 2 hold + time warps. Read every book, and keep a teleport for V1.
- For d3-d9 read section 12; from d10, section 13.

## 12. Difficulty 3 to 9

This section consolidates the notes from the d3-d9 games, 75 of which were in the December ladder (`POSTMORTEMS.md`). The seed in brackets is the game that taught the rule. Section 13 continues from d10.

### How difficulty scales

- **Blows.** A monster's blow is damage + rnd(damage) + its level − AC. From d4 it always lands, because the to-hit bias is k + 1. Base damage grows as (6+k)/5, capped at 127, so it stops growing around d7. Monster HP grows as (6+k)/6.
- **Melee.** To-hit is `rnd(20) < monAC + CL + DEX + WC/4 − 12 − k`, where the monster's AC is already lowered by k (monster.py:1235). There is a flat floor of rnd(71) < 5, about 7%. A d4 Rogue at STR 8 hits ~45% for 2. A CL1 Rogue hits a d3 jackal about 1 swing in 5 and a d5 jackal 5.6% of the time. Melee stays at the floor through CL6 from d8. In the monster data, "AC" means how easy a monster is to hit (higher = easier): a jackal (7) is hard to hit but dies in one hit, and a kobold (15) is easy.
- **Missiles.** Directed missile spells lose 3 + k/2 damage per square travelled (spell.py:1392), so 5 a square at d5 and 6 at d6. At CL1-3, cast `mle` only at an adjacent target. At CL6+ a missile pierces a lemming and kills what stands behind it.
- **Fizzles.** At INT 12 `mle` fails a third to a half of the time (4 of 7 in one d5 game), with streaks of 3. Pumping a ring of cleverness to +9 (INT 22) ends the fizzles.
- **Regeneration.** At CL1, HP comes back at 1 per ~29-31 turns and SP at 1 per ~112-116. At d9 SP takes 100 + 4·(9 − CL − energy) turns, so a fizzle costs 100+ turns. At d7 CL16 1 SP comes back every 56 turns.
- **Level-up HP is tiny.**
  - d6: (CON−6)>>1 = 2 per level (player.py:696).
  - d7: rnd(3) + rnd((CON−7)>>1).
  - d9: rnd(3)+1.
  Level up while heroism runs (CON +11) for about 3× the HP, and raise CON first (sturdiness, increase ability, Fighter's Training) for ~6 a level. At full HP each potion of healing adds +1 max HP.
- **Movement.**
  - Outside stealth or aggravate, only monsters within ±5 columns / ±3 rows of you move (±10 / ±5 under aggravate).
  - Dumb monsters step to the adjacent square nearest you in straight-line distance: one that trails you never attacks while each of your steps leaves it 2 squares away. Take corridor corners diagonally. In rooms they catch you, and they cannot pass closed doors.
  - Smart monsters never step on a known pit or trap door.
  - Slow monsters (hobgoblin, troglodyte) act only on even turns.
- **Waking.** A miss never wakes a sleeper; only a hit does (hitm sets STEALTH_AWAKE). A monster that moves is awake for good (monster.py:684). The last monster you hit hunts you within x−6..x+7, y−4..y+5.
- **Hits under hold.** A hit on any monster gives every awake monster a free move, even under hold. The hit sets Hold to 1, regen clears it after your action, and monsters move before any recast.

### Blow and HP numbers by difficulty

| d | Monster | Numbers |
|---|---|---|
| 3 | jackal | 1-5 a blow to a CL1 Rogue |
| 4 | hobgoblin, jackal | 4-7 and 2-3 through AC 2; almost nothing at AC 8-10 |
| 4 | spirit naga | 28-49 a turn through AC 30 |
| 4 | nymph | steals through AC below ~18 |
| 5 | jackal, kobold | 2-3 at AC 2, never missing; 1-2 at AC 3; 0 at AC 6 |
| 5 | hobgoblin | 5-6 HP; 3-7 at AC 3 |
| 5 | zombie (DL3+) | 7-12 at AC 3, every time |
| 5 | rust monster | ~33 HP; strips the shield, then the armour (AC 8 → 1) |
| 5 | type IV demon lord (DL12) | 67 in one blow through AC 35 (7043) |
| 5 | DL7 mobs | 10-20 through AC 43 |
| 6 | jackal, kobold, gnome | 4-5 raw, so 0 at AC 5 |
| 6 | hobgoblin | 7-11 raw: 5-8 through AC 2, 2-5 through AC 5, 0-2 at AC 9 |
| 6 | orc, quasit | 10-17 raw; an orc does 3-10 at AC 8; a quasit has 28 HP |
| 6 | zombie | 4-11 at AC 8 |
| 6 | hell hound | rnd(15)+8−AC every attack; ~40 HP; its breath ignores fire resistance (monster.py:466-473) |
| 6 | demon prince | ~131 a blow; 189 in one blow seen |
| 7 | demon prince | 127 + rnd(127) + 19 − AC: 95-221 even at AC 52 |
| 8 | hobgoblin | 7 HP; 5-9, always lands |
| 8 | snake | 8 HP; 4-6 at AC 2, always lands |
| 8 | xvart | two did 28-45 a turn through AC 29 |
| 8 | Lucifer | 256-537 through AC 45 |
| 9 | jackal, gnome | 5-7 raw: 0-2 at AC 5, 0 at AC 7+ |
| 9 | kobold | 3-5 at AC 6, always lands; 0 at AC 7 |
| 9 | hobgoblin | 0-3 at AC 11; 3-5 at AC 8 |
| 9 | floating eye | 6-12 |
| 9 | orc | 4-13 through AC 7; on a dark DL2 it shows only when adjacent |
| 9 | spirit naga | 45 + rnd(45) + 10 − AC (up to 54 through AC 46); AC −20; 57 in one turn |
| 9 | red dragon | 34-37 a turn |
| 9 | forvalaka | 14-29 a blow |
| 9 | demon prince | 105 in one turn |
| 9 | arrow trap | ~25 per turn you stand on it |

AC thresholds that make the common DL1 monsters (jackal, kobold, gnome) do 0: AC 5 at d6, AC 6 at d5, AC 7 at d8-d9. AC 11 at d9 also zeroes snakes, jaculi and troglodytes. Specials (rust, nymph theft, centipede drain) land only when damage + 2k + 3 > AC, so they almost never land at AC 20+.

### The opening: DL1 and town at CL1-6

- **Stealth first (d5+).** Read the Rogue's starting stealth scroll on DL1 at once. Under stealth only monsters that are already awake move, and new monsters are created asleep. 353 turns looted DL1 and DL2 at d6 and paid for chain mail and a shield (AC 8) by T500. The store sells two more stealth scrolls for the volcano.
  - Loot with `pick_up` (one call per item) or `tools/d6h1_sneak.py`, never the `explore` skill, which spent 141 stealth turns mapping and picked up nothing.
  - Keep the loot close: `dexplore --radius 10` or a sneak within ~15-25 squares of the arrival square. Trap doors and hidden arrow traps lie near it (10003 died to a trap door at 5 HP; an arrow trap hit for 8 of 12).
  - Look round the arrival square before any sneak run: an awake jackal can be beside it from turn 0. `d6h1_sneak` waits on a lemming in a 1-wide corridor (140 stealth turns burned), so step round it.
  - Leave with a few turns to spare.
- **The DL1 entrance is your retreat point, not a camp.** Monsters outside their window never move, so camping brings almost no XP, while town wanderers build up (7021).
  - At CL1-2, stay within 6 squares of the entrance (MUST; `dexplore.py --radius 6`, started on the entrance square).
  - Hunt in short hops from full HP and full SP. Come back between hops, and leave the level the moment anything shows up.
- **Sniping from the entrance.** Step down, cast `mle` at whatever waits by the entrance, and if it fizzles step straight back up to town; rest ~120 turns for the SP and repeat (`tools/d8i4_snipe.py`). A camping hobgoblin takes about 250 turns a cycle, so budget 1,500 turns. If an awake non-lemming is within ~5 of the arrival, go up while the exit is clear and snipe from there.
- **Armour first.** Go to town at 100-150+ gold. Buy studded leather (100), then ring mail (400), chain mail (850) and a shield (1,500), plus a healing potion (900).
  - Sell gems at the bank at once and found chests at the trading post (+1 sells for 1,745, +2 for 2,536).
  - Make the first purchase while town is empty, before ~T500-600.
  - Swap armour (T, then W) the moment nothing is within 3 squares (7041 died carrying ring mail +1 unworn).
  - Cheap early AC: a diamond (2,000) and a scarab (1,500) bought chain mail, a shield and a healing potion by T1000 at d5 (AC 8).
- **A DL1 altar beats chain mail from d6** (11004).
  - 50-gold prayers give Protect +3 for ~800 turns half the time.
  - 25 prayers took studded leather +0 → +9, with ~7,700 turns of Protect 3 (AC 15 at CL3).
  - A 20-gold store dagger prayed to +9 sells for ~4.7k and bootstraps the engine.
  - Track Protect turns and pray again before they run out.
  - Keep 50+ gold whenever you may have to cross an altar square.
- **What a CL1 Rogue must not fight.**
  - No melee except lemmings until ring or chain mail, healing and CL5+. A CL1 Rogue cannot kill a d9 kobold or a d6-d9 hobgoblin.
  - Never stand next to two non-lemmings. Stop any melee loop at 60% HP or 2× the biggest blow taken.
  - At d8-d9, any hobgoblin or snake at CL1 means leave. Never enter a dead-end pocket while one is awake nearby (10010).
  - A sleeping 2-HP monster (kobold, jackal) can be killed under stealth by swinging until a hit lands: misses never wake it. Expect ~18 swings.
- **Slow monsters** (hobgoblin, troglodyte) act only on even turns.
  - Swing or cast on actions that end on an odd turn and step back on even ones, and they never land a blow (`tools/d6g5_slowalt.py`, `d9i5_slowcircle`, `d9i2_slowdance`).
  - Set parity with `.` before stepping onto the entrance.
  - Using an item you have just stepped onto, while 2+ squares from every monster, costs no blow.
- **Lemming fortress: the zero-damage XP source.** Stand where all 8 neighbours are lemmings or wall: nothing else can reach you, and a swing can't breed without a free square (`tools/lemfarm.py --fortress --breedfill`).
  - It took CL1 → CL7 at d5 (7022) and CL1 → 4 on DL1 / CL4 → 6 on DL2 at d9. It costs about 900 turns a level at CL5-7, and lemming XP is ~1.
  - Farm from a 1-wide dead end or a wall gap (a doorway with walls on both sides). In open ground lemmings breed next to you without limit.
  - Never farm in a corridor or on a route: one d3 swarm filled a maze DL1 and cost 12,000 of the 40,000 turns.
  - Never farm in town at d4+: the plague blocks shop doors for the rest of the game.
  - At d8 farming paid only under giant strength.
  - Before leaving, missile the lemmings along lines to open a way out, and leave only at full SP.
- **Never melee lemmings while your to-hit is low** (CL1-7, WC 0-3 at d4+): every swing that does not kill breeds one ~41% of the time. Two d5 games lost 10,000 turns to the resulting plague. Missile straight lines of them. Standing still is safe: adjacent lemmings don't move or breed.
- **Lemmings in town** spawn there and breed when hit; they don't follow you up. Next to you they shut the bank and the trading post (70 held d5 town by T600). Missile them; never bump-kill them while walking.
- **Retreating.**
  - Retreat only over floor you have already walked this trip, in a straight line, so each step ends 2 squares from the chaser. Check the line is not a dead end first, and take corridor corners diagonally.
  - Flee one key per call, never a pre-planned multi-key string (7023).
  - `tools/retreat.py GAME X Y` re-plans each step and never ends next to a non-lemming, but plans only round monsters you can see.
  - Lemmings trailing you take the square behind you and break the retreat; missile them or shed them first.
  - Fleeing toward stairs works: stairs you pass shake a chaser. Kiting a same-speed chaser in a dark room does not (11002).
  - Never flee down a long 1-wide corridor: a wanderer from the other side sandwiches you.
- **Town is a short refuge, not a camp.**
  - Wanderers build up: 6 at d5 by T1,200, 5 hobgoblins at d9 by T3,000. Once 2+ camp beside the town arrival square (21,10, next to the entrance at 22,10), town is closed: live on DL1.
  - Never climb to town at 0 SP. Look for town monsters before calling `buy` or `travel_to`, because they walk you through the pack. Walk to the store square (45,11) yourself.
  - Town kiting works only against one chaser and only in the middle rows (y 5-11). With 2+, every route ends at an edge, so below 6 HP go back down the entrance.
  - Don't kite to refill 1 SP for a 36%-fizzle `mle` (11020).
  - `tools/d9g4_circlekite.py` kites chasers round town until SP refills.
- **Dark DL1 levels (d8+).** A monster shows only when adjacent, so an awake one always gets the first blow.
  - Step into unseen ground only at full HP and SP.
  - The first HP loss means head for town.
  - Never run `d6h1_sneak` or `dexplore` while an awake monster is unaccounted for. The `monsters` list there is display memory: a monster shown on your own square means its position is unknown and it is probably adjacent.
  - Check all 8 neighbours before reading even a known scroll.
  - Without stealth, sleepers wake as you pass within a few squares (3 of 3 at d9), so plan routes 6+ squares from every known monster.
  - Stairs are a one-way escape only: arriving next to an awake monster is not blow-free (11009).
- **Doors.**
  - On canned levels a failed open (7 in 11) with trap value 7-8 shocks for rnd(20), 6 adds rnd(400) aggravate, and 9 costs 1 STR. Each fires once, and a door whose open has already failed has lost its trap. Random-level doors are not trapped.
  - The bridge refuses opening a door at HP ≤ 20 (`doors_ok`); 7044 died opening one at 12/12 HP.
  - A sealed room behind a closed door is a safe place to rest and read.
- **Rests and scripts.**
  - Every wait or rest loop must check HP after each call and stop on any drop: a `.....` loop on an unknown arrow trap killed 7024. An arrow trap fires again after every action on its square, so step off at the first hit.
  - In this build `s` does not pass a turn; `.` does.
  - The bridge refuses 2+ `.` keys in one call while hurt, a second `rest` right after one stopped for a monster (`again_ok`), and every walking skill after an HP drop until get_state. The HP guard resets on every get_state, so a polling script must stop by itself.
  - A loop calling `rest` must stop when the result is not "rested".
  - Check the inventory after every multi-step script, and re-read it before every quaff or read: pickups re-letter the pack.

### Unknown scrolls and potions

- Read and drink unknowns only in town, at full HP, with AC ≥ 7 and nothing near. The bridge refuses them anywhere outside town unless `unknown_ok`.
  - The arrival-square exception was withdrawn: it killed 11007 (aggravate, 799 turns) and 11009 (teleported DL1 → DL3 at CL1).
  - A teleport scroll on DL1-2 can drop a CL1 character on DL3.
  - Half Damage (from poison) halves your spell damage too, so a d5 `mle` then leaves a hobgoblin alive.
- Never read them as a last resort at low HP. 12 of 81 make things worse (haste monsters, create monster, aggravate), and reading next to a chaser costs a blow. If you must gamble, do it while you still have HP for one more worst-case blow.
- Never read unknowns in town with lemmings about: aggravate drags every one of them to you.
- Take off armour at +9 or more before reading enchant armour or any unknown scroll: it destroys the armour 90% of the time (player.py:1165; stainless plate +9 lost, AC 34 → 13).
- Buy identify (3,400) and read it with all your unknowns: one game wasted 3 healing potions, and found scrolls turned out to be hold and stealth. Drink found potions early in town: an unused raise level was found only at death (11020).
- **Mirrors reflect your magic** (spell.py:1387 for bolts, :553 for direct spells). A mirror shows as '=' like a ring. Before any directional cast or direction-prompt scroll, check `objects` along the line (10002 died at full HP to its own pulverization). If a direction prompt appears in the dungeon, aim at bare wall.
- **Bessman's flailing hammer sets INT to 3 while carried** (player.py:994), so spells fail ~85% of the time. `dexplore` and `sneak` pick it up silently (10007). The bridge warns on an INT drop of 3+. It is the best altar item (+9 sells for ~314k).

### Below DL1

- **Gate DL2+.** Stay on DL1 until CL5+, AC 8+ and 2+ healing potions (thieves steal one). At d9, don't explore DL2 without ~30+ HP and healing. Bank gold before DL3 (leprechauns took 2.7k).
- **Hidden trap doors can't be detected.** `^` lists only revealed traps (ularn.py:502), and an unrevealed trap door fires 4 times in 17 per step onto it.
  - Random levels get rund(2) trap doors plus arrow, teleport and dart traps (dungeon.py:613-618). Canned DL1 corridors hide trap doors too.
  - `explore`, `travel_to` and ustep paths cross unwalked squares: 11011 fell DL1 → DL2 → DL3 in 315 turns, and 11014 fell DL3 → DL6. At d6, two trap doors in a row dropped a CL6 from DL2 to DL4.
  - Below DL2 at under ~40 HP, don't explore. Go down by stairs when you mean to.
  - After a forced fall, spend stealth only on finding the up stairs, over known ground.
- **A DL1 teleport trap is no escape:** it sends you to level rnd(5)−2 (40% town, 20% each DL1-3; dungeon_obj.py:512).
- **Leave the level** after one zombie hit (d5), when a quasit shows below CL7 (d6), when an orc or zombie appears at CL1-3 (d6), and when a white dragon or a level drainer appears.
- **Hell hounds:** don't melee one below AC 23 or without healing. They vaporize `mle`, but `cld` kills them (check `spelweird` in spell.py before casting).
- **Rust monsters, disenchantresses and cubes** dull the wielded item by 1 per hit, chests included (10012 lost 5 plusses, ~500k), and rust worn armour.
  - Never fight one with a money item wielded, and never take armour off next to one.
  - Kill them with missiles or `cld`, or walk away. A drained lance prays back (−3 → +9 in ~50 prayers; −8 → +9 in ~54).
- **Nymphs** steal items that are not worn or wielded (they took an INT ring +9 and the orb even at AC 28), so wield your best ring and kill nymphs with missiles before they come adjacent. Ants and centipedes drain STR until about AC 22.
- **Automated clearing on DL3+ wrecks kits** (11015, AC 28 → 5). Any loop must stop on an AC, WC, STR or inventory drop (`d9i5_clearlevel` does).
- **Don't dive the dungeon.** Stop at about DL10 at d5: DL6-12 have trap doors, and an invisible type IV demon lord on DL12 killed a CL15 Rogue (7043). From d9, a spirit naga can do 54 a turn from DL7, so no `lance_dive` or reach-2 `fight` below DL6 under ~110 max HP (11010). Take XP from sleeping V1-V3 lairs under stealth instead.
- **Below 50% HP after a fight on DL5+,** quaff instant healing or read teleport at once; don't rest there.
- **Hold, then swing.** Cast `hld` with a dragon or spirit naga adjacent, then lance it (misses don't break hold). Spirit nagas have AC −20, so plan 30-50 swings; heroism (DEX +11) makes one hittable ~50% of the time.
- **Canned map 3 (DL2/DL3):** the east and west halves connect only across an altar square. Bank the gold, or cross with `pj` (just pray).

### The altar engine at d3-d9

- **What it has paid for:**
  - d4: amulet of invisibility +5 → +34 (~680 prayers) sold for 617,313; Vorpal Blade +0 → +11 in ~90 prayers for 657,151; sunsword +12 ~580k.
  - d5: found chest to +9 (~15 prayers) → store amulet of invisibility +5 → +21/22 (617k, the sale cap) → lance by T5,550.
  - d6: 18 prayers of 50 took a belt of striking +1 → +7 (WC 30), chain mail to +2 and 7,000 turns of Protect 3 (AC 15 at CL6 by T4,700). DL3 (8013): chest +3 → +10 in ~18 prayers; sunsword +0 → +9 in ~50; two-handed sword +0 → +11 in ~40.
  - d7: a DL1 engine made ~1.5M by T3,700 from a found chest.
  - d9: a found DL1 chest +17 sold for 430,620 after ~330 prayers by T3,300.
- **Pumping past +9.** A sunsword stuck at +9 (each prayer then gains only ~2.4%), but chests and the amulet of invisibility keep climbing: a chest went +12 → +18 (603k) in ~160 prayers.
- **Setup.**
  - Wielding the item and wearing the armour (shield off) enchants both together. Wield your most valuable item, because nymphs steal the rest.
  - Put the gold pile on the altar's other neighbour, so each refill is 2 steps. Any turn spent on the pile's square picks it up again, so wield items on the altar's neighbour square.
  - The first prayers need no pile: gift gold÷10+1 (`d6h2_pray --auto`). `d8h3_altarrun` CYCLES means 50 rounds of 9 prayers each.
  - Pump the cleverness ring first, and missile lemmings out of the altar pocket.
- **Finding altars.** There are 0-2 per level. Enlightenment and magic mapping show altars; treasure finding (800) shows only gold and gems (potion.py:278). Read unknown DL1 scrolls early in town: one enlightenment found the d5 winner's altar. No altar on DL1-3 means no engine.

### Shopping and the store at d3-d9

- The store stocks only 2 hold scrolls, 2 stealth, 2 teleport and 1 extension, and never restocks; buy them early (the d7 store had run out by T21,000). Instant healing appears not to run out. 5 healing potions (900 each) add +1 max HP each when drunk at full HP.
- Don't spend the store stealth on a long dungeon trip.
- The College's 5 courses (1,250 gold, 65 mobuls) gave STR +4, INT +7 and DEX +3, and the time was free at d7. They cost 8,500 turns at d8.
- Pack slots are 15 + CL/2 (20 at CL10), so plan the volcano kit for them. A chest weighs 30 + its plus.
- The shaft slip uses base STR + STREXTRA, not ring bonuses: the limit is 45 + 3 × base STR lb. A potion of strength (1,500) sets STR to 12.
- Monster detection costs 800; buy two.

### The volcano at d3-d9

- **Max HP and stealth.** A d6 prince killed a CL14 at 66 max HP in one turn, the turn stealth was gone. Max HP needs to be well over 200 at d6-d7 (about 230 at d7), or the whole climb must be under hold. 79 max HP was far too low for d9 V5. Never be in the volcano without stealth.
  - Haste does not stretch stealth.
  - A forward time warp read under stealth burned 100 stealth turns, so read time warps before stealth. A time warp moves time −8 to +1 mobuls and extends every running effect.
  - Stealth comes only from scrolls, and the store never restocks.
- **Don't take the shaft at d8 with under ~100 HP:** 10012 arrived at CL9 / 39 HP next to an awake silver dragon.
- **V1 levels.** Under stealth the lance one-shots sleepers (a miss never wakes them). Two heroism potions during V1 sweeps took CL7 → 16 and HP 37 → 123 (9001). A V1 green urchin lair by the shaft gave CL10 → 12 in a few turns.
- **Clear sleepers before stealth ends.** Before the cure grab, clear every sleeper inside your movement window: they all move on the turn stealth ends. Never strike anything inside an awake Lucifer's or prince's window.
- **Never read or quaff unknowns in the volcano** (10006: aggravate woke a red dragon and two purple worms). With hold running and 2+ awake monsters adjacent, walk away or teleport: lancing one ends the hold, and the others' free blows (~112 at d8) went through life protection.
- **Never rest in the volcano without hold or stealth** (10001); the bridge refuses it.
- **Never stand still on V5 or DL15.** A hidden trap door re-rolls 4 in 17 every turn you stand on it (object.py:694), and on the bottom level that is instant death (10004 died at 100/100 HP waiting for hold to end). Pass turns by stepping between squares you have already crossed; the bridge refuses `.` and `rest` there unless `bottom_ok`.
- **Carry the wand of wonder on V5:** owning it makes you escape every trap door (object.py:701). It also makes you float over pits (dungeon_obj.py:547), so drop it before a pit you mean to fall through, or descend by teleport, Z or trap door. Without it, every new V5 square is a gamble (11018).
- **Going down below V2.** Only V1 and V2 have down stairs (dungeon.py:577), so V3 → V4 → V5 needs pits, trap doors or teleports.
  - Pits on V5 and DL15 are bottomless.
  - A pit fall does up to 3×level + 3 (V3 → V4 did 52 of 85), so cast `hld` before stepping on and again on landing, and have 60+ HP. Pressing `.` on a pit re-rolls the fall each turn.
  - At DEX 38 a fall needs the flat 5% roll. Pack weight decides pit falls: drop spare chests and gold first.
  - Volcano teleport traps can skip a level (V1 → V3).
- **Z.**
  - Z inside the volcano drifts down by rnd(4)−2 per press. It is no way home from V1, at about 51% death.
  - Without `wtw`, each press costs ~1.3% death in rock (11003 died on the 14th press). Cap it at ~5 presses, or use teleport scrolls, which have no rock roll.
  - Z under `wtw` went V2 → V5 in 2 presses with no rock risk (`tools/d7g1_zdown.py`). Hold keeps running through Z.
- **Doors and walls.**
  - Opening a door averages 2.75 tries (up to 10): budget 3 stealth turns per door.
  - Spells blast doors without rolling the trap: lightning always (40 needed), `bal` always by CL15, `cld` 88% at CL16, and `mle` only ~27% at CL14.
  - Lightning (rnd(25)+20+2·CL) crumbles V1/V2 walls (57+). Pulverization crumbles a V1/V2 wall cell but not V3+ (spell.py:1342); aimed diagonally at the wall beside a corridor-plugging prince, it opens a way round him (d5 win). `lit` knocks down DL8-10 maze walls. `vpr` tunnels through V1/V2 rock.
  - Volcano doors and dragons are both 'D' in the map: check the monster list.
- **Princes.**
  - A bump hits a prince only ~4/71 at d7, and a miss leaves him asleep. With Slayer (10,000 to demons) keep swinging: 2-18 swings killed each one for ~500k XP (CL14 → 20). Keep Slayer wielded in the volcano, and strike visible monsters only with the lance (`tools/d7g3_vsweep.py`).
  - After a bump-miss without Slayer:
    - leave that level by the nearest known exit;
    - never cast a bolt or cone through that square (`cld` wakes and hurts princes);
    - re-run your BFS with the square blocked;
    - never rest within 5 columns or 3 rows of it (11016, 11008).
  - Sleeping princes plug 1-wide corridors on every volcano level: budget 6+ teleports or Z presses. Seen chokepoints: V2 map 11 at 64,5, and the V4 map 14 pit pocket at 51,11.
  - A lured prince is awake for good and walks through walls: park him 12+ columns from the cure, the stairs and every route, or teleport away.
  - See invisible does not reveal princes; only the Eye of Larn does, and it exists only on DL15.
- **Spells and books.**
  - `hld` gives rnd(10)+CL turns per SP, stacks, and carries across stairs: the best volcano tool.
  - A `per` book can turn up on V1-V3. Cast it with stealth, dex, str and charm running and all become permanent; it fails below CL12.
  - `tel` (1 SP) teleports nagas and dragons out of your way.
  - `sle` kills sleeping adjacent non-demons with no to-hit roll (not xorns).
  - `mle` passes through xvarts but still marks them as the last monster hit.
  - `drl` costs half your HP even on an empty square.
- **Life saving.** The amulet of life preservation only blocks drain; the scroll of life protection is what prevents death.

### Lucifer at d3-d9

- **Find him.** Drink monster detection on arriving at V5 (10005). Any revealed cell with no visible monster holds an invisible demon, and the one on '!' is Lucifer on the cure. It also tells canned maps apart (e.g. 8 vs 16). Every '!' on a canned V5 map has its own cure and its own Lucifer.
- **Mark him.** Hold first, then a spell he is immune to, which makes him the last monster hit without waking him or breaking hold:
  - `dry` (all demons immune, 1 SP; the best marker);
  - `web` or `sle` ("no effect");
  - `tel` ("resists").
  Into an empty square these answer "There wasn't anything there!", a free probe. A magic missile at a suspected square bounces back without waking him, also a safe probe. Never use polymorph next to anything else: about 1 in 8 becomes a demon lord or prince (a d7 cube became a type IV demon lord, 125 a blow); the bridge refuses `cply` unless `ply_ok`.
- **The d8 method (both d8 wins).**
  1. Read hold next to him.
  2. Mark him with `web` or `sle`.
  3. Pace between two squares at distance 4-5 until the hold ends, then take one step so he steps off the cure. When Hold leaves `effect_turns` he has already stepped.
  4. Read hold plus extension (~57 turns) at once.
  5. Probe the cure square with `web`.
  6. Take the cure and leave.
  Hold carries over V5 → V4.
- **The aggravate method (11019, the first d9 win), needing one hold and no marking spell.**
  1. Stand at Chebyshev distance 3 on his row and read aggravate.
  2. He takes one smart step, the first of S, E, N, W, NE, NW, SE, SW that lowers the distance (through walls), and so leaves the cure.
  3. Read hold, then extension, then remove curse at once (remove curse also ends a running aggravate).
  4. Take the cure and leave on a route you pre-walked from the stairs.
- **Never melee him.** A melee miss doesn't wake him, but a hit wakes him and breaks hold (−28 HP and 2 levels drained under hold).
- **Never let stealth run out within his reach** (distance ≤ 2). 10008 died 2 squares from the cure: on the first turn without stealth he closed and hit for 83+. Have hold already running, or stand 3+ squares away.
- At d6 marking and covering the walk needs at least 3 holds, or the `hld` spell. Clear every sleeper on the exit corridor first: any hit cuts hold to 1.
- **Know V5's up stairs before taking the cure** (11012). V5's stairs are random: bring 2 magic mapping or enlightenment scrolls for V5 alone. A teleport on V5 lands on V5 75% of the time. The bridge refuses `t` on a V5 potion until an up staircase is known (`exit_ok`).

### The climb home at d3-d9

- **Scout it on the way down** (11017). Stairs, pits and trap doors keep your x,y between levels. Going up from V5 → V4 → V3, you land on the down staircase above only where one exists (dungeon_obj.py:450).
  - Before taking the V3 and V4 pits, map those levels, walk to their up stairs and record the route.
  - Bring 7+ mapping or enlightenment scrolls: 2 for V5, plus 1 each for V4, V3 and spares. Read enlightenment from about row 7-8 (it covers ±7 rows).
  - `tools/d9j2_walkedpath.py` plans over squares you have stood on; `tools/d9j2_vgo.py` walks to X,Y and stops on HP loss, demon messages or a failed step.
- **On volcano levels, plan your own path with BFS over the known map.** `take_stairs` and `travel_to` wander and bumped an invisible prince. A path executor must stop on a failed step, not retry it: a failed step means something unseen is there.
- **An invisible teleport trap on a V5 route** fires 6 in 11 until triggered, then every time: a route walked once is not proven safe.
- **Teleports and elevators:**
  - a teleport from V4 goes to V3 25%, stays 25%, and back to V5 50%;
  - a V1 teleport can land on V1 again, so map V1 on arrival and know its shaft up;
  - the V4 elevator reaches town only 25% of the time.
- **Supplies.** Carry 4+ instant healing and 3+ magic mapping. HP regen at CL16 without a regeneration ring is ~6 HP per 150 turns. At d7 CL16 reach V5 with 8+ SP or an enlightenment for each level of the climb.
- **V1's up stairs are a dead end.** The exit is the shaft base (26,8 on V1 map 14, through door 31,4).
- **Prompts on the way.**
  - Never send "r"+letter while standing on stairs: the stair prompt comes back after each action, and 'u' answers "go up". Send `s` first.
  - Read stair prompts from the message ("(u) go up" / "(d) go down"), not from `input.answers`.
  - Check `input.kind` before each key: silently closed prompts swallow keys.
  - Send single keys in rooms with held or sleeping monsters: a failed diagonal shifts every later key in the batch.

### Habits and small facts

- `rest` stops at 200 turns, so loop it, and stop at the first `monster_appeared`. Under permanent stealth `rest` refuses at full HP; press `.` to wait for SP.
- Wait for SP on a known safe square, not beside an adjacent lemming in a 1-wide corridor (it never moves off). A pit in a 1-wide corridor is the safest place to rest and cast from: smart monsters never step on it, and the DEX 14 fall chance with a light pack is ~3%.
- With 0 SP and 6 HP or less, go back up rather than kite. Save your last SP for the awake threat.
- Cast `chm` before a risky pass, not as a rescue.
- `mle`'s direction is from you to the monster: read both positions before you cast.
- Answering an item prompt with `t` costs no extra turn.
- The lance hits a lemming only ~10% at d9: `web` them instead of swinging. A lance of death one-shots every non-demon at d8.
- Heroism's +10 STR/DEX ends: plan pits and pack weight on base stats.
- The bridge refuses `ignore_monsters` in the dungeon without stealth below 40 max HP. Never `explore` with `ignore_monsters=true` at d4: it walked one game into three hobgoblins.
- `ustep.py path` prints "no known path" on failure, so never pipe its output into a key walker unchecked.
- A hidden trap door you fell through stays, but isn't shown again: avoid it with `lemwalk --avoid`.
- `tools/cexplore.py GAME MAP` explores a canned level from its Umaps map without stepping onto closed doors. `tools/dexplore.py` explores without opening doors and refuses below full SP.

### Canned map notes (d3-d9 games)

- **DL1 map 19:** the DL1 down stairs and DL2 up stairs open into a room (x42-57, rows 3-4) whose only exit is a trapped door at 53,2.
- **DL1 map 6:** pick doors into object-only areas (behind 31,4 / 30,11 / 25,5).
- **Umaps symbols:** `-` is an object. `.` is a monster spawn only on levels deeper than DBOTTOM−5 (dungeon.py:359), so canned DL1-10 `.` squares spawn nothing.
- **V1 map 14:** the up stairs are a dead end; the shaft base is 26,8, through door 31,4.
- **V3 map 4:** the teleport trap at 58,6 is the only east-west link; up stairs at 45,13. Climbing keeps x,y, so the V4 up stairs at 39,7 land in a sealed pocket on V3.
- **V4 map 1 (spiral):** it hides its up stairs behind pits. Ring order: row 11 → col 5 → door 5,4 → row 3 → col 61 → row 13 → col 3 → door 3,2 → row 1 → col 64-65 → row 15 → col 1. Rows 11 and 13 don't join at the east end.
- **V5 map 0:** the cure room is reached only via door 63,6, then 63,3, then the row 1-2 strip, which joins the rest only at door 3,3.
- **V5 map 1:** a single-file spiral. Cure at 57,7, up stairs at 3,4, ~390 steps past ~70 sleepers.
- **V5 map 3:** arriving at 37,4 puts you in the east part, whose only way out is the 1-wide square 53,1.
- **V5 map 12:** the cure room's only exit is 13,5, then row 4, then the 1-wide x22 column; the west part is a dead end.
- **V5 map 18:** the cure (51,6) and up stairs (40,3) share a pocket behind door 38,2. Waiting at 47,5 makes Lucifer step west into the wall.
- **General:** gems render as '<' (not stairs). Work corners out from `map[y][x]`, never by counting columns on a printed map. Keep bumped prince squares in a file, since shell variables don't persist between calls.

## 13. Difficulty 10 and up

Distilled from the 25 games at d10-d11: 2 wins (12018 and 12019) and 23 losses. Each loss is in `POSTMORTEMS.md`. The seed in brackets is the game that taught the rule.

### How the game changes as difficulty rises

- **Monster damage stops growing near d7.** It is (6+k)·base/5, capped at 127 (ularn_game.py). A demon prince's blow is 127 + rnd(127) + its level − AC at d7 and above, so 150-270 before AC. Monster HP keeps growing at (6+k)/6, capped at 32,767. Slayer cuts a prince's blow to 10-50%.
- **At d10 every monster is smart and pathfinds to you** (monster.py:1119: intelligence > 10 − k) (12003). Dead ends and corridor trees don't shake a chaser. Only stairs, a corridor loop or a closed door do.
- **Monsters never follow you between levels** (newcavelevel has no follow code). Stairs and the DL1 exit shed every chaser, but they stay where they were and camp the arrival square. Re-entering a level adds one random monster (sethp(0)).
- **Outside stealth, only monsters within ±5 columns / ±3 rows of you move** (monster.py movemonst), awake or asleep (12002, 12014). Everything outside that box stays put. Pull one at a time: step just inside its box, then lead it back with tools/d10g2_lead.py. Wait loops should only wait on monsters inside the box.
- **Regeneration is slow.** HP comes back at 1 per 22 + 2k − CL turns (41 at d10 CL1), and SP at 1 per 100 + 4·(k − CL) turns (136 at d10 CL1). Kiting to heal is useless, and so is planning a fight on one SP.
- **Player melee stays at the 5/71 floor** (about 7%) through CL6 at d10-d11, whatever the weapon. Only `mle`, lemmings and monsters that your AC makes harmless give XP early.
- **INT 12 `mle` fizzles a third to a half of the time** (4/9, 5/7 and 8/15 were seen), with streaks of 4. Buy a ring of cleverness (1,200) before relying on it.
- **The store stocks exactly 2 hold monster scrolls at every difficulty** (store.py), plus 1-2 stealth and 2 mapping. Its stealth and hold stock sets the volcano plan, so check it before any long pump.

### Blow numbers at d10-d11

| Monster | Blow | Notes |
|---|---|---|
| jackal, kobold, gnome | 0-2 at AC 5; 0 at AC 7-8; 6 seen at AC 5 (d10) | three adjacent at AC 6 did ~1 HP a turn (12016) |
| hobgoblin | 1-6 through AC 7 (d10); 6-11 through AC 2, 1-7 through AC 8 (d11) | 8-9 HP; acts only on even turns |
| orc (DL2) | 1-9 through AC 11; 5-13 through AC 7 | 13 HP; survives one CL6 `mle` |
| giant ant, centipede | STR drain lands even at AC 25 | a potion of strength (1,500) resets STR to 12 |
| centaur (DL5) | 6-19 | 67 HP |
| demon prince | 150-270 before AC | AC 221 still lost 1-2 levels a contact (12012) |

### The opening, CL1-6 (where about half of all d10-d11 games died)

- **First entry.** If an awake monster is next to the DL1 arrival square, go back up before reading stealth (13002). Otherwise read the starting stealth scroll at once.
- **The stealth sneak.** Loot within radius ~10-12 of the arrival square. Hidden teleport traps (12003) and arrow traps (13003) lie close to it. After a forced fall, spend stealth only on finding the up stairs (`d6h1_sneak --noitems`).
- **If the arrival square is a 1-wide dead end,** any monster that trails you home camps the only exit (12008). Loot such a map only under stealth.
- **Sell at once.** Gems, found armour, chests and a device of theft-prevention (1,200) pay for chain mail and a shield. Get AC 7-8 before leaving the arrival area, and AC 9+ before treating jackals, gnomes and kobolds as harmless. Never let 2+ of them get adjacent below that.
- **Lemming fortress.** This is the zero-damage XP source, and lemmings give about as much XP as a gnome. Never kill the first lemming you find: it seeds the farm (12020).
  - Pockets that work: the arrival square 33,15 (`lemfarm --fortress --breedfill --gap 3`, since gap 2 idles), and a 1-wide dead end plugged by one lemming (gap 1; swing at the lemmings behind you, not the plug).
  - An open spot with `--gap 8` keeps a farm going (13005). A corridor fortress loses its seed lemming about 1 kill in 6.
  - In a farm, never kill a lemming while a non-lemming is within 2; it takes the freed square. Stop with 2+ lemmings left so the pocket can be reused.
  - Melee that leaves a lemming alive spawns another 40% of the time. In a town swarm, stand on the building square and wait or cast `mle`.
- **Hobgoblins.** A CL1 Rogue cannot melee one (12001). Kill it only with turn-parity `mle`: it acts on even turns, so cast when the action ends on an odd turn and step away otherwise (tools/d10h5_slowcast.py). Or lure it to the DL1 arrival square, cast when it is adjacent, and go up to town on its turn. Take the DL1 exit on an even turn, so a camper gets no blow when you arrive.
- **SP and the way home.** Head home at SP ≤ 2, not 0 (12006). Never be more than ~15 squares from the exit with under 2 SP (12009). Never leave a fortress below full SP (12016).
- **Retreat only over ground you have walked.** `ustep goto`, retreat.py and the explorers take the shortest known path, even into unwalked 1-wide corridors and stubs. A 1-wide stretch with a monster at each end is a coffin (12006, 13003). Never walk a 1-wide corridor with lemmings trailing; shed them via town first (13005). Never stand in a doorway with lemmings behind you (12020).
- **Fleeing a same-speed chaser.** End each step at distance 2 from its current square. A straight line costs no blows; every corridor corner gives the chaser one.
- **Town is not a refuge.** It was hostile by ~T1,000-2,500 in some games and empty until T4,000 in others. With 2+ chasers in town, go straight down the entrance. With one chaser, run straight along row 0 or an edge, turning only by 45°.
- **Doors.** A trapped door shocks rnd(20) straight off HP, whatever your AC: never pass `doors_ok` at HP ≤ 20 (12014). In the volcano, blast doors with `mle` instead (no trap roll).
- **Unknowns.** Never read or quaff unknowns as a last resort. Aggravate, poison, blank paper, time warp and create monster killed five d10-d11 games. In town at full HP and AC 8 they were safe and often useful (13005, 12015). Don't drink them in town while anything is near, though: blindness lasts ~250 turns and `rest` can't see.
- **Scripts.** Calling get_state between keys acknowledges the bridge's HP stop, so every loop must break by itself on any HP drop or a non-lemming within 2. A refused send_keys returns ok=false; check it. Never combine a step and `rest` in one call.
- **Below DL1.** Carry a known teleport scroll first: `pick_up`, `explore` and `travel_to` walk into trap doors and teleport traps (12010). Don't explore DL2 before ~45 max HP and a ring of cleverness. Leave DL2 when an orc shows, and rest on the stairs after any DL2 fight. Below ~DL6, teleports drop you deeper (12013), so don't dive the dungeon for XP.
- **Stairs under threat.** Answer the stair prompt with `u`/`d` at once; never dismiss it to fight. Never call `take_stairs` while standing on the stairs (12015): it steps off and back on. On a staircase, a direction key `u`/`d` aimed at a monster answers the prompt and changes level, so answer `s` first.

### The engine and shopping

- **The altar engine works at d10-d11.** 8 of 25 games reached AC 29-46 with a lance:
  - Corridor altars are best: stand next to the altar with the gold pile a few squares beyond, so followers line up for one missile. Loop `d6h2_pray --auto`, tools/d10i2_altarsuper.py or tools/d10j4_altarpump.py.
  - Store chest +20 sold for 603k; sunsword +12-16 for 580k; amulet of invisibility +24 for 617k; Vorpal +10 for 469k.
  - Seen altars:
    - DL1 12,2; DL1 27,9 (stand 27,10, pile 27,11); DL1 53,3;
    - DL2 28,7 side (pile 33,9); DL2 46,5 (stand 46,4, pile 46,3);
    - DL3 map 15 34,4;
    - DL1 map 12 3,15, inside the door-sealed strip x1-35, rows 13-15.
- **Altar rules:**
  - Check gold right before every gift: pickups on the way can drop the gift below gold ÷ 10, which summons a monster plus aggravate.
  - Clear sleepers within the ±5/±3 box first.
  - An arrow trap can sit beside an altar.
  - Walkers must avoid altar squares, or they force a prayer.
  - Non-weapons don't show their plus in the inventory; ask the trading post for a quote. "Your weapon glows a little" means +9 or more.
- **Stop at AC 50-60.** A ring of protection pumps past +9 (+185 seen), but AC does nothing against princes.
- **Buy, on the first town trip:**
  - every stealth scroll, all 3 holds you can get, all mapping and enlightenment scrolls;
  - spell extension, heroism, teleports and instant healing;
  - the lance, and College courses.
  - Identify monster detection in town: the bridge refuses unknown potions in the volcano.
  - Pack slots are 15 + CL/2, so raise CL (raise level) before the big trip.
- **`sle` with the lance wielded kills any non-immune monster for 1 SP.** There is no to-hit roll (spell.py fullhit). Poltergeists, floating eyes, zombies and spirit nagas are immune; a failed cast wakes a naga, which steals an item.
- **The Hand of Fear** (DL1 unique) makes monsters move at random 60% of the time (monster.py:1092): take it under stealth if seen. A brass lamp rubbed in town can give `per` (drop it, step off and on, press `r`).

### The volcano at d10+

- **Before the shaft.**
  - Read both store stealth scrolls in town (12018: 1,300 turns).
  - Bank the gold: shaft fall damage depends on pack weight (over 45 + 3·STR costs 30-50 HP, and 1,000 gold weighs 1 lb). The town → V1 drop cost ~37 HP at d10.
- **V1 levels.**
  - Magic mapping also shows the sleeping lair monsters.
  - Under stealth and heroism, the lance or `sle` kills sleepers, and a miss never wakes them: CL7-8 → 15-16 in under 100 turns.
  - Drink monster detection before sweeping, and step only onto squares you have stood on. Mapping does not show invisible sleeping princes, and the bridge lock can't stop the first raw-send_keys bump (12017).
  - Tools: tools/d10j3_slesweep.py and tools/d10j3_sleloop.py.
- **Stealth on every V level.** Never arrive on any V level, V1 included, without stealth running (12011, 12012). Never Z-hop V5 without it: 2 of 6 landings were beside awake monsters, the 7th beside a prince (13001).
- **Stealth budget.** 2 store stealth + 2 time warps gave ~1,450 turns. Take no loot detours in the volcano. Read found time warps only in town.
- **Map the climb on the way down.** Do this even when using Z. Map V2-V4, walk to each up stairs and record the route (12011). Keep one magic mapping per V level you skipped. V3 can be a random dark maze where two enlightenments miss the stairs (13001). V4 canned map 13's up stairs can be sealed by sleeping princes.
- **Hold scrolls.** Keep both store holds, ideally 3, for Lucifer (12012). Escape on V1-V4 with teleport, Z, stairs or instant healing instead.
- **Doors and stopping.** Blast every volcano door with `mle` (~35% a cast at CL15). A door trap can give rnd(400) turns of aggravate, which overrides stealth. Never force a stuck door or stand beside unexplored floor on V2-V5 (12005).
- **Slayer.** A Slayer swing that misses a bumped, invisible, sleeping prince never wakes it, so keep swinging (one took 21 swings). See invisible does not put princes in get_state's monsters; they show only in `attacked_by`.
- **`per`.** It makes current stealth, see invisible and heroism permanent: cast it with all three running (12019).
- **The cure.**
  - Mark Lucifer with `sle`, `pha` or `web`. He is immune, so the mark doesn't break hold, and into an empty square it says "There wasn't anything there!", which probes the square.
  - Hold ends before monsters move, so when hold leaves effect_turns he has already stepped; reread hold plus spell extension at once.
  - Lucifer can sit invisible and asleep on the cure (12018). Stand so his first step toward you, in the order S, E, N, W, NE, NW, SE, SW, goes into a wall.
  - `wtw` lets you do all of this from inside rock (Method A, 12019).
- **The climb.**
  - Check objects on your own square while fighting: an unknown V4 trap door nearly dropped the cure-holder.
  - A wand of wonder in the pack means you never fall through pits: use Z or teleport instead.
  - Climbing to a level with no down stairs keeps your x,y, even inside rock.
  - A V1 teleport reached town (25%) when the landing pocket didn't connect to the shaft.
  - Route around altars: the bridge forces a gift at an altar prompt.
- **Never call end_game while alive** (12012), and never wait out the clock (13004). A long shot beats a certain loss.

### Canned map notes (d10-d11 games)

- **DL1 map 0 / 12.**
  - The arrival strip x25-35 is sealed by doors at 24,14 and 36,14; its corner 35,15 is a fortress.
  - Map 12's bottom strip x1-35 holds an altar at 3,15, and its only door out is 36,14.
- **DL1 map 11.**
  - Fortress squares: 47,15 (gap 1), the pocket 58,3 / 59,3 / 58,4 (exit 58,5), and 61,5.
  - Room x27-31 opens only at 29,9.
  - Row 8 is a coffin, with entries from both ends.
- **DL1 map 15.**
  - The stealth loot within radius 30 was rich.
  - The arrival corridor joins the east only across the fountain at 37,15, which the walkers treat as a wall: cross it by hand and answer `i`.
- **DL1 map 9.** Wand of wonder at 61,8, behind doors 51-52,9 or 52,2.
- **V5.**
  - Map 16: cure 14,13; up stairs 42,4 behind doors 48,9 and 43,6.
  - Map 18: cure 51,6; up stairs 35,8.
  - Map 1: cure 57,7; up stairs 24,1.

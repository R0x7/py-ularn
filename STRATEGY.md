# Ularn master strategy

This is how to win pyularn almost every game. It is distilled from about 50 recorded games (`runs/`) and the campaign playbook (`runs/CAMPAIGN.md`, lessons L1-L183). The difficulty ladder this produced:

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
9. The Rogue's starting scroll is always **stealth**. Keep it for the volcano; never read it as an unknown.

**d3+ opening (two d3 games died to jackals on DL1 inside 1,700 turns):**
- A CL1 Rogue at d3 hits a jackal about 1 swing in 5 and takes 1-5 a blow: **no melee at all except lemmings** until you have ring/chain mail, healing and CL5+. Never use `ugame_auto.py auto` with its old WEAK list (fixed now: at d3+ it fights only lemmings).
- Explore only at full HP **and** full SP; `rest` stops at 200 turns, so loop it. Stop at the first `monster_appeared` and missile it at range (fizzles ~1 in 2-3 at INT 12: check for "It didn't work!" and never explore or fight after a fizzle).
- **Town is a short refuge, not a camp.** Resting there after a fight is fine, but wandering jackals, gnomes, kobolds and hobgoblins build up over thousands of turns: a d3 game farmed town lemmings from T1,500 to T6,400 (CL2 → 7) and was then cornered among its own lemmings and killed in town. Farm to CL5-6 (~2,500 turns) and move on; always keep 3+ SP for missiles. With 0 SP and anything awake nearby, go back rather than on.
- Monsters never follow you between levels (newcavelevel has no follow code; corrected after d10 seed 12020). Taking stairs or the exit sheds every chaser, but they stay where they were and camp the arrival square. `travel_to` onto the DL1 exit square leaves the level.
- Monster "AC" in the data is how easy a monster is to hit (higher = easier): a jackal (7) is hard to hit but dies in one hit; a kobold (15) is easy; a gnome took a CL2 from 18 to 2. Never melee with two non-lemmings adjacent; stop any melee loop at 60% HP or 2× the biggest blow taken, never at a fixed number.
- Retreat in a straight line so each step ends 2 squares from the chaser (a same-speed monster then never attacks); check the line is not a dead end first. Read unknown scrolls at ~12 HP, not 5.
- **Never farm lemmings in town** at d4: the plague blocks shop doors for the rest of the game (shops won't open with a monster adjacent).
- **The amulet of invisibility keeps gaining past +9**: a d4 game prayed one +5 → +34 (~680 prayers, ~34k gold) and sold it for 617,313.
- Never read unknown scrolls while wearing +9 armour (enchant armour destroyed +9 chain mail). Heroism's +10 STR/DEX ends: plan pits and weight on base stats.
- **d4 altar money:** a Vorpal Blade +0 → +11 in ~90 prayers sold for 657,151; a sunsword +12 ~580k. A potion of treasure finding shows only gold and gems, not altars (potion.py:278); enlightenment or magic mapping shows altars. Nymphs steal through AC below ~18; spirit nagas did 28-49 a turn through AC 30.
- **Never farm lemmings in a corridor or on a route** (one d3 game's swarm filled a maze DL1 and cost 12,000 of the 40,000-turn limit). Farm in an open room, stop at CL4-5, and missile the rest. Gate DL4 behind AC 8+ and 2+ healing (thieves steal one); bank gold before DL3 (leprechauns took 2.7k).
- Go to town at 150+ gold for ring mail (400) and a healing potion (900) before anything else, even with an altar on DL1.

**d4+ opening (two d4 games died on DL1 at CL1 and CL6, at AC 2):**
- At d4 a monster blow does damage + rnd(damage) + level − AC and always lands, so **AC is everything early**: a hobgoblin does 4-7 and a jackal 2-3 to AC 2, almost nothing to AC 8-10. Melee is ~45% for 2 at STR 8. Never stand next to any non-lemming, kobolds included.
- **The DL1 entrance is a safe firing spot.** Monsters do not follow you off a level. Step down, cast `mle` at whatever waits by the entrance, and if it fizzles step straight back up to town; rest ~120 turns for the SP and repeat. A d5 game killed a gnome this way at CL1. Stay within reach of the entrance until AC 4+.
- Dark canned DL1 levels show a monster only once it is adjacent: step into unseen ground only at full HP and full SP. Lemmings trailing you take the square behind you and break the straight-line retreat: missile their line or shed them before exploring.
- d5 CL1 numbers: melee hits a jackal 5.6% of the time for 1; `mle` (5-8) one-shots a gnome, kobold or jackal but fizzles ~1 in 3; regen 1 HP / 31 turns, 1 SP / 116; a jackal blow (2-3) never misses at AC 2.
- **At CL1-2 on DL1, never go more than 6 squares from the entrance (MUST).** A d5 Rogue starts with 1 SP, and one fizzle leaves no answer to a jackal, which kills in 4-5 blows. `dexplore.py` now enforces this from where it starts (`--radius`). Explore in short hops, come back to the entrance between them, and leave the level the moment anything shows up. Flee one key per call, never as a pre-planned multi-key string: a monster coming into view on the route turns the step into an attack (d5 seed 7023, T90).
- **d5 CL1: the DL1 entrance is your retreat point, not a camp.** Three d5 games died to a jackal on DL1 at CL1, one of them 3 squares from the entrance with lemmings on the escape squares. Camping there does not work either: monsters outside their ±5 x / ±3 y window never move, so 6,000 turns on the entrance brought two monsters (seed 7021). Meanwhile town wanderers built up and killed that game in town. What works:
  1. **Armour first.** Sell the first gems and buy chain mail. At AC 6, DL1 gnome and jackal blows do 0 at d5 (seeds 7011 and 7024).
  2. Until then, hunt in short hops within 6 squares (`dexplore.py`), and only from full HP and SP.
  3. Clear lemmings within 2 squares of the entrance.
  4. Keep fleeing early (at 9+ HP), with `retreat.py`.
  5. Swap armour (T, then W) in town before anything is within 3 squares.
  6. A nearby altar is worth 50-gold prayers: Protect +3 for 800 turns half the time. A 20-gold store dagger prayed to +9 sells for about 4.7k and bootstraps the engine.
- **Half Damage (from a poison potion, among others) halves your spell damage too.** A d5 `mle` then leaves a hobgoblin alive. Check the effects before you fight, and drink unknown potions only in town, between trips. Read unknown scrolls at full HP on a safe square early on: one may be magic mapping, which shows the dead ends and loot before you explore. A d5 hobgoblin has 5-6 HP and hits for 3-6 at AC 3. Melee does about 2 a hit.
- Before each hop on a 1-wide maze, check that the way back to the entrance has no side pocket where a monster can sit. `dexplore.py --radius` counts from where the run starts, so start each run on the entrance.
- **At d5, town is no refuge after about T1000.** One game counted 6 hostile wanderers there by T1200. Make the first armour purchase while town is empty (before T600): studded leather at 100 gold if that is all you have. Never climb to town at 0 SP. On arrival, look for town monsters before you call `buy` or `travel_to`, because they walk you through the pack. At AC 2, kobold and jackal blows always land at d5. Kiting fails against two chasers, and turning off your line gives a diagonal chaser a blow.
- **Below 50% HP after a fight on DL5+, quaff instant healing or read teleport at once.** Do not rest there: d5 DL7 mobs hit for 10-20 against AC 43. A d5 game at CL14 with 580k of gear died at 21/61 HP. It was resting with 5 `.` keys per call and still held 2 instant healings and a teleport. The bridge now refuses 2+ `.` keys in one call while you are hurt; use the `rest` tool, which stops when a monster shows. `lance_dive.py`'s low-HP stop can leave several monsters adjacent, so act at once. In this build `s` does not pass a turn; `.` does.
- On canned map 3 (DL2/DL3) the east and west halves connect only across an altar square, which asks for a gift of about 10% of the gold you carry. Bank the gold first. Lance rust and disenchanters (rust monster, disenchantress, cube) with `cld` instead.
- **Canned DL1 map 19:** the DL1 down stairs and the DL2 up stairs open into a room (x42-57, rows 3-4) whose only exit is a trapped door at 53,2. Never open a door at 20 HP or less: the shock is rnd(20). d5 seed 7044 died opening it at 12/12 HP, carrying 2k of loot. The bridge now refuses send_keys that open or walk into an adjacent closed door at HP ≤ 20 in the dungeon (`doors_ok` to override). A sealed room behind a closed door is a safe place to rest and read: monsters cannot open doors.
- **Wear any better armour the moment nothing is within 3 squares.** At d5 the bias (k+1) makes jackal and kobold blows always land: 1-2 at AC 3, 0 at AC 6. Seed 7041 carried ring mail +1 unworn for 50 turns and died of it. At CL1 never melee even a kobold (about 35% to hit); after any fizzle with a non-lemming adjacent, flee at once. Climb to town only with HP for 2-3 blows: a wanderer seen near the town entrance waits beside the arrival square. A loop calling `rest` must stop when the result is not "rested". Kite in the middle rows (y 5-11), never toward an edge.
- **Town arrival from DL1 is 21,10, beside the entrance (22,10)**, and chasers wait there. Once 2+ wanderers camp by it (about T1100 at d5 CL1), town is closed: live on DL1. Never use the `buy` skill with wanderers in town, because it does not walk straight to the store. Walk to the store square (45,11) yourself. The bridge now refuses a second `rest` right after one stopped for a monster or a hit (`again_ok` overrides). `mle`'s direction is from you to the monster: read both positions before you cast.
- **d5: stop dungeon dives at about DL10.** An invisible type IV demon lord on DL12 did 67 in one blow through AC 35 and killed a CL15 Rogue with 69 HP (seed 7043). DL6-12 random levels have trap doors, and each fall lengthens the climb back. Take XP from sleeping V1-V3 lairs under stealth instead.
- **Hold, then swing:** cast `hld` with a dragon or spirit naga adjacent, then lance it until it dies (misses do not break the hold). `lance_dive.py` fights without holding, and red and platinum dragons took full HP to 19-25 four times. A drained lance prays back (-3 → +9 in about 50 prayers), so lancing rust monsters and disenchantresses and repairing at an altar is cheaper than fleeing. Buy identify (3,400) before drinking unknown potions at full HP: one game wasted 3 healing potions that way.
- The d5 money line that works: read unknown DL1 scrolls early (enlightenment found the altar) → found chest to +9 (~15 prayers) → store amulet of invisibility +5 → +21 (617k, the sale cap) → lance by T5,550.
- **A miss never wakes a sleeper; only a hit does** (hitm sets STEALTH_AWAKE). Under stealth you can swing at a sleeping monster until you hit, and with the lance one hit kills. Before the cure grab, clear every sleeper inside your movement window: they all move on the turn stealth ends.
- **Pulverization crumbles a wall cell** on V1/V2. Aimed diagonally at the wall beside a prince who plugs a 1-wide corridor, it opens a way round him (d5 win).
- At full HP each potion of healing adds +1 max HP (the store had 5 at 900 each). An invisible arrow trap fires again after every action on its square, so step off at the first hit. Pit falls re-trigger if you press `.` on the pit, and a V4 fall does up to rnd(60), so have 60+ HP first.
- **d5+ opening: read the Rogue's starting stealth scroll on DL1 at once.** Under stealth only monsters that are already awake move, and new monsters are created asleep. 353 turns looted DL1 and DL2 at d6 and paid for chain mail and a shield (AC 8) by T500. Leave with a few turns to spare; the store sells two more stealth scrolls for the volcano.
- d6 numbers: a level-up gives only (CON−6)>>1 = 2 HP (player.py:696), so max HP stays tiny. At AC 8 a d6 orc still does 3-10 a blow and a zombie 4-11. On DL2+ at CL1-3, go back to the stairs as soon as one of them appears. The bridge refuses `ignore_monsters` in the dungeon without stealth below 40 max HP.
- **d6: the hobgoblin is the DL1 killer.** It hits for 5-8 through AC 2 and 2-5 through AC 5, and needs 3 dagger hits at 25-30%. Within 6 squares of one, go back to known ground with 2 exits. To kill one camping the arrival square: enter, cast, leave (about 250 turns a cycle; budget 1,500 turns). 50-gold altar prayers beat studded leather as the first use of gold. Keep 50+ gold whenever you may have to cross an altar square. Keep unknown potions for town: a last-resort blindness potion ended one escape.
- **Never read unknown scrolls on DL1-2 at CL1-3:** a teleport scroll can drop you on DL3 at 0 SP. Read them in town.
- **Slow-monster alternation:** hobgoblins and troglodytes act only on even turns. Swing on actions that end on an odd turn and step back on even ones, and they never land a blow. `tools/d6g5_slowalt.py` does it. A potion of treasure finding (800 in the store) shows gold and gems only.
- **Hell hound breath ignores fire resistance** (only the message changes: monster.py:466-473). Every attack is rnd(15)+8−AC, and a d6 hound has about 40 HP. Do not melee one below AC 23 or without healing: missile it from range or leave. A d6 game at CL6 / AC 15 died to one on DL4.
- **At d6, do not run explore loops on dark DL2-3:** two trap doors in a row dropped a CL6 character from DL2 to DL4. Go down by stairs when you mean to, carrying 2+ healing. Check the inventory after every multi-step script: one game's bought healing potion was gone and it never noticed.
- The DL1 altar engine works on almost no gold at d6: 18 prayers of 50 took a found belt of striking +1 → +7 (WC 30) and chain mail to +2, plus 7,000 turns of Protect 3 (AC 15 at CL6 by T4,700).
- **d6 DL1 armour thresholds** (blow = d + rnd(d) + level − AC):
  - jackals, kobolds and gnomes do 4-5, so 0 at AC 5 (ring mail);
  - hobgoblins do 7-11, so 0-2 at AC 9;
  - orcs and quasits do 10-17;
  - quasits have 28 HP: leave when one appears below CL7.
- Never take armour off next to a rust monster; leave instead.
- The stair prompt comes back after every action on the stair square and swallows cast keys (send `s` first).
- No altar on DL1-3 means no engine. Look for altars with enlightenment or magic mapping; treasure finding does not show them. There are 0-2 altars per level.
- **Under the starting stealth, loot with `pick_up` (one call per item), never the `explore` skill:** explore spent 141 stealth turns mapping and picked up nothing. Run one skill call per shell call and read its result. The bridge now refuses every walking skill and key after an HP drop until you call get_state. An awake jackal can be beside the DL1 arrival square from turn 0. With 0 SP and 6 HP or less, go back up rather than kite. Before fleeing into a 1-wide corridor, check that no lemming is coming the other way. Answering an item prompt with `t` costs no extra turn.
- **d6 volcano:**
  - A prince blow is about 131: a CL14 character at 66 max HP died in one turn on V1, the turn stealth was gone. Raise max HP well past 130 first (healing potions at full HP, raise level, CON) and never be in the volcano without stealth.
  - A V1 teleport can land on V1 again: map V1 on arrival and know its shaft up before spending the kit.
  - Z is no way home: it drifts deeper, at about 51% death from V1.
  - Haste does not stretch stealth, and a forward time warp read under stealth burned 100 stealth turns. Read time warps before stealth.
  - Opening a door averages 2.75 tries (up to 10), so budget 3 stealth turns per door.
  - `tools/d6h1_sneak.py` explores under stealth without opening doors.
- **A monster that moves is awake for good** (monster.py:684, every move sets STEALTH_AWAKE). A prince or Lucifer you lure is then hunting you whenever you are inside his window (±5 columns, ±3 rows), stealth or not, and he walks through walls. Park a lured prince 12+ columns from the cure, the stairs and every route, or teleport away. A d6 game parked one 3-5 columns from the cure room and was killed 4 squares from the cure (189 in one blow at 82 max HP). Max HP needs to be well over 200 for the d6 volcano.
- `web` on a prince marks him without waking him; read hold first. Hitting or killing any other monster clears the mark. Pulverization cannot break walls on V3 or deeper (spell.py:1342). Volcano teleport traps can skip a level (V1 → V3).
- **d6 DL3 altar engine (seed 8013):** chest +3 → +10 in ~18 prayers; sunsword +0 → +9 in ~50, but stuck at +9 (past +9 each prayer gains only ~2.4%); two-handed sword +0 → +11 in ~40. Wielding the weapon and wearing the armour (shield off) enchants both together. Wield your most valuable item, because nymphs steal the rest. Specials (rust, nymph theft, centipede drain) land only when dam + 2k + 3 > AC, so at AC 20+ they almost never do.
- At d6 the store holds only 2 hold scrolls. Marking Lucifer and covering the walk after his step needs at least 3, or the `hld` spell. Clear every sleeper on the exit corridor before you start: any hit cuts hold to 1. Heroism (DEX +11) makes a spirit naga hittable (~50%). Drink giant strength before a pit when STR is low, and drop gold before crossing a V5 pit.
- **Never cast polymorph (`ply`) at an adjacent monster.** It becomes a uniformly random monster, about 1 in 8 a demon lord or prince, awake and next to you. A d7 game at CL7 / AC 45 died so: a gelatinous cube became a type IV demon lord, 125 in one blow. Walk away from cubes (0 damage at AC 45). The bridge refuses `cply` unless `ply_ok` is passed (for marking Lucifer only).
- **d7 HP:** each level gives rnd(3) + rnd((CON−7)>>1). Level up while heroism runs (CON +11) for about 3× the HP: save heroism and raise level for the V1 lancing. The college's Fighter's Training I and II give +3 CON. Max HP is the d7 bottleneck.
- At d7 the DL1 altar engine made about 1.5M by T3,700 from a found chest. Put the gold pile on the altar's other neighbour, so each refill is 2 steps. Pump the cleverness ring first: lemmings in the altar pocket must be missiled out. Keep unknown scrolls for identify; they were hold and stealth.
- **Enchant armour on armour at +9 or more destroys it 90% of the time** (player.py:1165). Take armour off before reading enchant armour or an unknown scroll. A d7 game lost stainless plate +9 this way (AC 34 → 13).
- **d7 win line (seed 9001):**
  - The College's 5 courses (1,250 gold, 65 mobuls) gave STR +4, INT +7 and DEX +3, and the time was free.
  - Two heroism potions during V1 lance sweeps under stealth took CL7 → 16 and HP 37 → 123.
  - Z under `wtw` went V2 → V5 in 2 presses with no rock risk (`tools/d7g1_zdown.py`).
  - `tel` cast at Lucifer marks him ("resists") without breaking hold, and probes the cure square.
  - Hold keeps running through Z.
  - At d7 CL16, 1 SP comes back every 56 turns, so reach V5 with 8+ SP or an enlightenment for each level of the climb.
  - Volcano doors and dragons are both 'D' in the map: check the monster list.
  - `tools/d7g1_wallroute.py` plans wall-preferring routes for `wallwalk.py`.
- **Permanent stealth + Slayer (d7 win, score 2.9M):** a bump hits a prince only about 4/71 at d7. A miss leaves him asleep, and Slayer does 10,000 to demons, so after "You missed the demon prince", `ustep.py slay` with Slayer killed each one in 2-18 swings, for ~500k XP each (CL14 → 20). Keep Slayer wielded in the volcano, and use the lance only to strike visible monsters (`tools/d7g3_vsweep.py`, LANCE=/SLAYER= env). `per` fails below CL12.
- **Stairs, pits and trap doors keep your x,y between levels:** plan the climb from what you found on the way down. Lightning (rnd(25)+20+2·CL) always blasts a door (40 needed) and crumbles V1/V2 walls (57+); `mle` blasts a door only ~27% of the time at CL14. V5 map 18: the cure (51,6) and up stairs (40,3) share a pocket behind door 38,2. Waiting at 47,5 makes Lucifer step west into the wall.
- `rest` under permanent stealth refuses at full HP; press `.` to wait for SP. The store's instant healing appears not to run out.
- **A hit on any monster gives every awake monster a free move, even under hold.** The hit sets Hold to 1, regen runs after your action and clears it, and monsters move at the top of the next turn (ularn.py main loop) before any recast. Once Lucifer or a prince is awake, never strike anything inside his window. A d7 game died carrying the cure after lancing an xvart beside a moved Lucifer.
- **CORRECTION: the `^` key does NOT detect hidden traps.** It lists only revealed ones (ularn.py:502). The earlier claim, zero falls in ~600 cells with `tools/d7g5_trapwalk.py`, was luck. 11018 died on V5 to a trap door the tool had not flagged. **On V5, carry the wand of wonder:** owning it makes you escape every trap door (object.py:701). Descend V3 → V4 → V5 by teleport, Z or trap door rather than dropping the wand for the pits. Without it, every new V5 square is a gamble: V5 has 1-2 hidden trap doors, each firing 4 in 17 per step onto it. Lightning-blasting a door never triggers its trap (spell.py:1355).
- `per` needs CL ≥ 12; a V1 green urchin lair by the shaft gave CL10 → 12 in a few turns. Budget a mapping or enlightenment for V4 and V3 on the climb too: V4 map 1 (spiral) hides its up stairs behind pits.
- **Monster detection on arrival at V5** (10005 took the cure with this, d8). Any cell it reveals with no visible monster holds an invisible demon; the one on '!' is Lucifer on the cure. It also tells canned maps apart (e.g. 8 vs 16). It costs 800; buy two.
  - Getting Lucifer off the cure: wake or mark him, step to distance 2 so he follows you off the potion, read hold, then take the cure from the next square.
  - Never melee him under hold: a hit gives him a turn at once (−28 HP and 2 levels drained).
  - Keep one mapping or enlightenment scroll for every climb level.
  - At d8, 2 xvarts did 28-45 a turn through AC 29. Any melee or step loop in a script must stop on the first HP loss. The bridge's HP guard resets on every `get_state`, so a script that polls state defeats it.
  - Send single keys in rooms with held or sleeping monsters: a failed diagonal shifts every later key in the batch.
- **Lucifer and stealth expiry (10008 died 2 squares from the cure):** never let stealth run out within his reach (distance ≤ 2). On the first turn without stealth he closed the gap and hit for 83+ before hold could be read. Have hold already running, or stand 3+ squares away, when stealth ends.
  - A magic missile at a suspected Lucifer square bounces back without waking him, a safe probe.
  - The Eye of Larn exists only on DL15.
  - V3 and V4 have only pits, no down stairs; save the mapping scrolls for V5's random up stairs.
  - `d7g5_trapwalk` stops at open doors: open each door by hand, `^`-check, then step on.
- **After a bump-miss on an invisible prince (10015, V5, CL16):**
  - Never cast a bolt or cone along a line that passes that square: `cld` wakes and hurts princes.
  - A prince you hit becomes the last monster hit and hunts within x−6..x+7, y−4..y+5. Wait 8+ columns and 5+ rows away.
  - Re-run your BFS with that square blocked. Sleeping princes seal chokepoints: V2 map 11 at 64,5, and the V4 map 14 pit pocket at 51,11.
  - `cld` blasts closed doors open (88% at CL16) for 1 SP without rolling the door trap; failed hand opens can roll aggravate.
  - V5 map 0's cure room is reached only via door 63,6, then 63,3, then the row 1-2 strip, which joins the rest only at door 3,3.
  - `mle` passes through xvarts but still marks them as the last monster hit.
- Nymphs steal only items that are not worn or wielded, so wield your best ring.
- A pickup can re-letter the pack: re-read the inventory before every quaff or read.
- Check spell.py `spelweird` before casting: hell hounds vaporize `mle`, but `cld` kills them.
- **Rust monsters and disenchantresses dull the wielded item by 1 per hit, chests included** (10012 lost 5 plusses, ~500k at sale). On DL3+, never fight with a money item wielded.
  - Don't take the shaft at d8 with under ~100 HP: 10012 arrived at CL9 / 39 HP next to an awake silver dragon, teleported to V2, and died to a platinum dragon.
  - Pack weight decides pit falls: a chest weighs 30 + its plus. Drop spare chests before crossing.
  - Cross an altar for free with `pj` (just pray).
  - A hidden trap door you fell through stays but isn't shown again; avoid it with `lemwalk --avoid`.
  - The altar pumps fast past +9: a chest went +12 → +18 (603k) in ~160 prayers.
- **Lucifer, the d8 method (both d8 wins):**
  1. Read hold next to him.
  2. Mark him with `web` or `sle`. You get "no effect", but he becomes the last monster hit, without waking and without the hold breaking.
  3. Pace between two squares at distance 4-5 until the hold ends, then take one step so he steps off the cure.
  4. Read hold plus extension (57 turns).
  5. Probe the cure square with `web`: "There wasn't anything there!" means it is free.
  6. Take the cure and leave.
  - Every '!' on a canned V5 map has its own cure and its own Lucifer.
  - Spirit nagas have AC −20, so plan 30-50 lance swings; misses don't wake them.
  - On volcano levels, plan your own path with BFS over the known map. `take_stairs` and `travel_to` wander and bumped an invisible prince.
- **Z-hopping on V5 costs ~1.3% death in rock per press without `wtw`** (11003 died on the 14th press, ~17% total). Cap it at ~5 presses and accept a landing within ~60 steps, or use teleport scrolls, which have no rock roll. V5 map 1 is a single-file spiral: cure at 57,7, up stairs at 3,4, ~390 steps past ~70 sleepers. Keep bumped prince squares in a file, since shell variables don't persist between calls.
- **d9 mid-game (11010, died DL7 at CL10 with AC 46 and 49 max HP):**
  - A spirit naga hits 45+rnd(45)+10−AC, up to 54 through AC 46, from DL7. `fight`'s `min_hp` cannot stop a multi-blow turn, so no `lance_dive` or reach-2 `fight` below DL6 under ~110 max HP.
  - HP is the bottleneck. Drink healing potions at full HP, and get raise level plus heroism before DL5+.
  - A found DL1 chest pumped past +9 is the d9 engine: +17 sold for 430,620 after ~330 prayers by T3,300. The first prayers need no pile: gift gold÷10+1 (`d6h2_pray --auto`).
  - The lance hits a lemming only ~10% at d9, so never melee lemmings (it breeds a plague); `web` them.
  - Any turn spent on the gold-pile square picks the pile up again. Wield items on the altar's neighbour square.
  - `d8h3_altarrun` CYCLES means 50 rounds of 9 prayers each.
- **The climb home with the cure (11008 died on V2 holding it, d9):**
  - After any "You missed the demon prince" bump, leave that level by the nearest known exit at once. Never rest or detour nearby: an awake invisible prince did 105 in one turn.
  - A path executor must stop on a failed step, not retry it: a failed step means something unseen is there.
  - The `tel` spell (1 SP) teleports nagas and dragons out of your way. Keep SP for it.
  - The V4 elevator reaches town only 25% of the time; a known stair route is better.
  - Carry 4+ instant healing and 3+ magic mapping. HP regen at CL16 without a regeneration ring is ~6 HP per 150 turns.
- **Lucifer, the aggravate method (11019, the first d9 win), needing one hold and no marking spell:**
  1. Stand at Chebyshev distance 3 on his row and read aggravate.
  2. He takes one smart step, the first of S, E, N, W, NE, NW, SE, SW that lowers the distance (through walls), and so leaves the cure.
  3. Read hold, then extension (~56 turns), then remove curse at once.
  4. Take the cure and leave on a route you pre-walked from the stairs to the cure.
  - Sleeping princes plug 1-wide corridors on every volcano level (5 bumps that game): budget 6+ teleports or Z presses.
  - V3 map 4: the teleport trap at 58,6 is the only east-west link; the up stairs are at 45,13.
  - Climbing keeps x,y, so check where the V4 up stairs land on V3's canned map: 39,7 lands in a sealed pocket.
  - Raise CON (sturdiness, increase ability) before heroism: ~6 HP per level instead of ~3.
  - A time warp moves time −8 to +1 mobuls and extends every running effect.
- **`dry` (dehydration, a volcano book) is the best Lucifer marker** (11016): all demons are immune, so it marks him for 1 SP. On an empty square it answers "There wasn't anything there!" (a free probe). `drl` costs half your HP even on an empty square.
  - When Hold leaves `effect_turns`, Lucifer has already stepped, so read the second hold at once. Hold carries over V5 → V4.
  - Never rest within 5 columns or 3 rows of a square where you bumped a prince: once stealth ends it walks in (11016 died so on V2 holding the cure, at 59 max HP).
  - V1's up stairs are a dead end. The exit is the shaft base (26,8 on V1 map 14, through door 31,4).
- **Scout the climb on the way DOWN** (11017 died on V4 holding the cure, the 4th d9 cure-holder death):
  - V3 and V4 have up stairs but no down stairs. Going up from V5 → V4 → V3 keeps your x,y; you land on the down staircase above only where one exists (dungeon_obj.py:450).
  - Before taking the V3 and V4 pits, map those levels and walk to their up stairs. Record the route from the pit-landing area to them.
  - Bring 7+ mapping or enlightenment scrolls: 2 for V5, plus 1 each for V4, V3 and spares.
  - An invisible teleport trap on a V5 route fires 6 in 11 until triggered, then every time. A route walked once is not proven safe.
  - V4 map 1 (spiral) ring order: row 11 → col 5 → door 5,4 → row 3 → col 61 → row 13 → col 3 → door 3,2 → row 1 → col 64-65 → row 15 → col 1. Rows 11 and 13 don't join at the east end.
  - A teleport from V4 goes to V3 25%, stays on V4 25%, back to V5 50%.
  - At DEX 38 a pit fall needs the flat 5% roll (~3% a turn). Fall at full HP: V4 → V5 did 53.
  - `tools/d9j2_walkedpath.py` plans over squares you have stood on. `tools/d9j2_vgo.py` walks to X,Y and stops on HP loss, demon messages or a failed step.
- **More d9 volcano lessons (11018):**
  - Stealth comes only from scrolls, and the store never restocks. Don't spend the store stealth on a long dungeon trip.
  - The shaft slip check uses base STR + STREXTRA, not ring bonuses: limit = 45 + 3 × base STR lb.
  - Never send "r"+letter while standing on stairs: the stair prompt comes back after each action and 'u' answers "go up".
  - A d9 arrow trap does ~25 per turn you stand on it.
  - `sle` kills sleeping adjacent non-demons with no to-hit roll (not xorns). `lit` knocks down DL8-10 maze walls.
- **Know V5's up stairs before taking the cure** (11012 died on V5 holding it, d9). V5's stairs are random: bring 2 magic mapping or enlightenment scrolls for V5 alone. A teleport scroll on V5 lands on V5 75% of the time.
  - Clear the exit route before taking the cure. On V5 map 12 the cure room's only exit is 13,5, then row 4, then the 1-wide x22 column; the west part is a dead end.
  - The bridge now refuses `t` on a V5 potion until an up staircase is known, unless `exit_ok`.
  - d9 red dragon: 34-37 a turn. d9 spirit naga: AC −20, 57 in one turn, survives two fireballs. 79 max HP is far too low for d9 V5.
- **Going down below V2:** only V1 and V2 have down stairs (dungeon.py:577), so V3→V4→V5 needs pits, trap doors or teleports.
  - A wand of wonder in the pack makes you float over pits (dungeon_obj.py:547); drop it first.
  - Pits on V5 and DL15 are bottomless (instant death): never stand on one there.
  - `bal` does rnd(25+CL)+25+CL, which is always ≥ 40 by CL15, so it blasts any closed door without a trap roll.
  - Walk with Slayer and strike only with the lance; Slayer swings woke an xvart (~35 a blow through AC 45).
  - Check `input.kind` before each key: silently closed prompts swallow keys.
- **Volcano pits and rests (10001, died V4 at CL16):**
  - A pit fall does up to 3×level+3: V3 → V4 did 52 of 85. Cast `hld` before stepping on and again on landing.
  - Pressing `.` on a pit re-rolls the fall each turn.
  - Never `rest` in the volcano without hold or stealth running; the bridge now refuses it.
  - The `hld` spell gives rnd(10)+CL turns per SP, stacks, and carries across stairs. It is the best volcano tool.
  - The amulet of life preservation only blocks drain; the scroll of life protection is what prevents death.
  - Plan the volcano kit for the pack limit (20 slots at CL10).
  - A DL2 altar repairs a dulled lance cheaply: -8 to +9 in about 54 prayers of 50 gold.
- **Never stand still on V5 or DL15.** A hidden trap door re-rolls 4 in 17 every turn you stand on it (object.py:694 runs each loop), and on the bottom level it is instant death. Magic mapping does not show these traps. 10004 died so at CL16 with 100/100 HP, waiting 3 turns for Lucifer's hold to end. Pass turns by stepping between squares you have already crossed. The bridge now refuses `.` and `rest` there unless `bottom_ok`. Owning the unique OWWAND item saves you from trap doors (object.py:701).
- **Lucifer at d8:** blows of 256-537 through AC 45. A melee miss does not wake him, but a hit does and breaks hold. Web marks him without breaking hold. He walks through walls. Store stock is 2 stealth, 2 hold, 2 teleport, 1 extension; buy it all. Z inside the volcano drifts down by rnd(4)-2 per press. A lance of death one-shots every non-demon at d8.
- **Dark d8 DL1 (10009 died at T135):**
  - Monsters show only when adjacent, so an awake one always gets the first blow: 3-5 of your 12 HP.
  - Retreat only over floor or corridor you have already walked this trip. An unlit 1-wide corridor can hide a sleeper and trap you between two monsters; `retreat.py` and `ustep` plan only round monsters you can see.
  - The first HP loss is the signal to head for town. At 1 SP, `mle` is a one-shot gamble.
  - Never run `d6h1_sneak` or `dexplore` while an awake monster is unaccounted for on a dark level. Never step into a one-exit pocket, even for gold: a slow hobgoblin can plug it (10010). The `monsters` list on dark levels is display memory: a monster shown on your own square means its position is unknown and it is probably adjacent.
  - Save your last SP for the awake threat; walk past sleepers under stealth.
  - Slow monsters act only on even turns, and you can set parity with `.` before stepping onto the entrance.
  - The d8 hobgoblin has 7 HP and blows of 5-9 that always land, so it is 2 blows to kill a CL1 Rogue.
- **Never read or quaff unknowns in the volcano** (10006, CL16): aggravate woke a red dragon and two purple worms beside a cleared lair. The bridge now refuses it unless `unknown_ok`.
  - With hold running and 2+ awake monsters adjacent, walk away or teleport. Lancing one ends the hold, and the others' free blows (~112 at d8) went straight through life protection.
  - A `per` book can turn up on V1-V3: cast it with stealth, dex, str and charm running and all four become permanent.
  - See invisible does not reveal demon princes; only the Eye of Larn does.
  - The College cost 8,500 turns at d8.
- **Bessman's flailing hammer sets INT to 3 while carried** (player.py:994), so spells then fail about 85% of the time. `dexplore` and `sneak` pick it up silently, and 10007 died casting into fizzles. The bridge now warns on an INT drop of 3 or more. Bank the hammer, or wield it for melee. It is also the best altar-engine item (+9 sells for ~314k). Remove curse ends a running Aggravate.
- **Mirrors reflect your magic** (spell.py:1387 for bolts, :553 for direct spells such as sle and web). A mirror shows as '=' like a ring, and a monster standing on one hides it. Before any directional cast or direction-prompt scroll, check `objects` along the line for "mirror". 10002 died at full 30 HP to its own pulverization. Read unknown scrolls only in town, at every CL. If a direction prompt appears in the dungeon, aim at bare wall with no objects on the line.
- **d8 melee is at the 5/71 floor** (about 7%) for CL1-6. Lemming farming pays only under giant strength (CL1→5 in 1,500 turns), and gave almost nothing once it ended. Ring mail plus protection (AC 7) makes jackal, kobold and gnome blows 0. Canned DL1 corridors hide trap doors, so `travel_to` over unvisited corridor can drop you a level.
- **d10 DL1 (12001 died at T346, CL1):** a CL1 Rogue cannot kill a d10 hobgoblin: to-hit is −3, so only the 5/71 floor lands; the dagger does 2 a hit against 8 HP. It still hits 1-6 through AC 7. Any hobgoblin seen at CL1 means walk back to the entrance and leave; snipe it only from there, never slow-dance it. Pump AC to 11+ (armour plus Protect) before exploring without stealth. A DL1 altar near the arrival works as the opening: 5 prayers gave AC 7 and 2,400 turns of Protect by T298. Keep stealth turns for the gold beyond sleepers.
- **d10 movement (12003 died DL3 T399, CL1):** every monster is "smart" at d10 (monster.py:1119: intelligence > 10 − difficulty), so it pathfinds straight to you. Even a giant ant can't be shaken in dead ends or corridor trees. Only stairs (monsters never follow between levels), a corridor loop or a closed door get you away. HP regen is 1 per 22 + 2k − CL turns (41 at CL1), so kiting to heal is useless. Hidden teleport traps: 34 sneaking turns within radius 22 of DL1's arrival hit one and dropped a CL1 Rogue on DL3. Keep the DL1 sneak to radius ~10. After a forced fall, spend stealth only on finding the up stairs (d6h1_sneak --noitems). Unknown scrolls/potions read beside a chaser each cost a blow: aggravate, blank paper and poison from 8 HP killed 12003. Gamble only from full HP.
- **d10 DL2 orc (12004 died DL2, CL5, AC 11):** an orc hits 12-20 raw (1-9 through AC 11) and has 13 HP, so it takes two `mle` hits at ~36% fizzle. Leave DL2 when an orc shows unless SP ≥ 4 and HP ≥ 25; carry a known teleport or healing first. After any DL2 fight, rest ON the stairs. What worked: a DL1 lemming fortress (a pocket whose only open neighbours fill with lemmings) took CL1→4 with no damage; slow monsters (hobgoblin, troglodyte) die to `mle` cast on even turns (tools/d10g4_slowmle.py); at AC 9-11 jackals, kobolds, gnomes, jaculi and snakes do 0 damage. Gold, not altars, is the bottleneck: pump a chest to +5-6 by praying, sell it (~7-9k), and pray that money. DL1 teleport traps send you 40% town / 20% each DL1-3.
- **d10 pulling and town (12002 died in town, CL2, to jackals):** outside stealth or aggravate, only monsters within ±5 columns / ±3 rows of you move (monster.py movemonst), and at d10 all of them come at you. Everything outside that window stays put, so pull one at a time: step just inside its window, then lead it back (tools/d10g2_lead.py GAME KEYS [NAME] keeps a slow monster at distance 2 using turn parity). Zero-damage hobgoblin kill at CL1: lure it to the DL1 arrival square, cast `mle` once it is adjacent on an odd turn, and go up to town on the even turn. The arrival square plus `lemfarm --breedfill --gap 2` is a safe lemming farm. Lemmings give about as much XP as a gnome at d10. `mle` fizzled 4/9 at INT 12, so never plan a fight on one SP. Town is no refuge by ~T2,500 (2 jackals and a kobold in ~40 turns); with 2+ chasers in town go straight down the entrance and never kite toward an edge. Every hand-written wait loop must check HP after each `.`.
- **d10 volcano (12005 died V5, CL15, 77 HP):** a d10 demon prince did 152 in one turn. Below V1 you need max HP well past 160, or full stealth and never standing beside unexplored or unmapped floor. Never force a stuck door on V5: it took 15+ tries. Stay on V1 (heroism + lance on sleeping lairs gave ~4.5 HP per level) until HP is high. Buildings and altars refuse entry with any monster adjacent: approach so followers trail directly behind. Never sell your last weapon: at WC 0 lemmings can't be killed and each hit that leaves one alive may spawn another. A corridor altar is the d10 engine: stand next to it with the gold pile one square beyond, so followers line up for one missile, and loop `d6h2_pray --auto`. It took a store chest +3 → +13 (157k) and a sunsword +0 → +12 (580k). Non-weapons don't show their plus in inventory; ask the trading post for a quote. "Your weapon glows a little" means it is already +9 or more.
- **d10 town walking (12007 died in town, CL1, AC 2):** a d10 kobold hits 5 through AC 2. Calling get_state between keys acknowledges HP loss, so a per-key loop has no bridge HP stop: your own loop must break on any HP drop or any non-lemming within 2. The bridge now refuses, at half HP or less, a key that walks into a non-lemming (`attack_ok` overrides). Sell a DL1 device of theft-prevention at once (1,200 at the trading post): that buys chain mail. Don't drink unknowns in town: blindness lasts ~250 turns and `rest` can't see. Take the DL1 exit on an even turn to arrive in town on an odd one, so a camping hobgoblin gets no blow.
- **d10 DL1 walking home (12009 died DL1, CL3, AC 5):** at d10, AC 5 does not stop DL1 blows: a gnome hit 6 and a kobold 1-3 every turn. CL1-3 melee hits ~10% even with a spear. Need AC 9-11 before any melee with a non-lemming outside a fortress. Never be more than ~15 squares from the exit with under 2 SP; rest to full SP before the walk back. `ustep goto` takes the shortest known path, which can cross unwalked ground; check it or use d9j2_walkedpath. A 1-wide corridor with lemmings on both sides is a ready fortress (`lemfarm --fortress --breedfill --gap 1`). Last-resort unknowns at low HP have now killed four d10 games (aggravate, poison, time warp, create monster → orc): don't.
- **d10 dead-end arrival (12008 died in town, CL1):** if the DL1 arrival square is a 1-wide dead end, any monster that trails you home camps the only exit square. At CL1 only `mle` clears it, at one cast per 136 turns (d10 SP regen 100 + 4·(10 − CL)), and it fizzled 5 of 7. On such a map, loot only under stealth and never walk past a sleeper without it. The Hand of Fear (a DL1 unique) makes monsters move at random 60% of the time (monster.py:1092): take it under stealth if seen. In a lemming fortress, never kill a lemming while a non-lemming is within 2; it takes the freed square. The pack re-letters after each read, so re-check inventory before every `r`. Keep 50 gold after the first altar visit. Town kiting works with one chaser: run straight along row 0 or an edge, turning only by 45°. tools/d10h3_cwalk.py walks one key per call and stops on HP loss or a monster within --near.
- **d10 SP budget and coffins (12006 died DL1, CL5, AC 6):** the arrival-square lemming fortress (33,15) took CL1 → 5 with no damage, but needs `lemfarm --fortress --breedfill --gap 3` (gap 2 idles, because the exit counts as an open neighbour). At CL5 `mle` does 8-17 and one-shots every DL1 monster. INT 12 gave a 4-fizzle streak: head home at SP ≤ 2, not 0, and buy a ring of cleverness before exploring further. `ustep goto` routes through 1-wide stubs; a stub with a monster at each end is a coffin, so retreat over walked 2-wide ground. Fleeing a same-speed chaser, end each step at distance 2 from its current square. tools/d10h5_slowcast.py kills one slow monster with parity `mle`, stepping away on its turns.
- **d10 below DL1 (12010 died DL5, CL6, AC 10):** `pick_up`, `explore` and `travel_to` walk over unknown floor into trap doors and teleport traps. A fall from DL2-3 to DL4-5 at CL6 met a centaur (67 HP, 6-19 a hit) and was fatal, so carry a known teleport scroll before any walk below DL1. Fleeing on a straight line costs no blows, but every corridor corner gives a same-speed chaser one. Rust monster: take off armour and shield (T), unwield (`w-`), then fists + `mle`; it does 0 damage. Stair-dance works on any stairs: go down, rest on the arrival staircase, come back up. In the `map`, an item can look like '<' (a diamond did), so check `objects` before trusting stairs.
- **d10 stairs under threat (12015 died DL2, CL6, 31 HP):** on the stair prompt with a monster adjacent, answer `u`/`d` at once; never dismiss it with `s` to fight from the stairs. Never call `take_stairs` while already on the stairs: with no prompt showing, it steps off and back (two free turns, and the orc took the stair square). Press `.` once to bring the prompt back. The bridge now refuses that case (`stairs_ok` overrides). A d10 DL2 orc hit 5-13 through AC 7 and survives one CL6 `mle`: don't explore DL2 before ~45 max HP plus a ring of cleverness. A 1-wide dead end with one lemming plugging it is a fortress: swing at the lemmings behind you, not the plug. If `lemfarm --gap 3` idles, the arrival square has more open neighbours on that map; a plain swing-at-adjacent-lemming loop that stops on HP loss works. Re-entering a level spawns more monsters (newcavelevel).
- **d10 doors (12014 died DL1, CL2, AC 20, 15 HP):** a trapped door shocks rnd(20) straight off HP, whatever your AC. Never pass `doors_ok` with HP ≤ 20, not even at AC 20. What worked before that: canned map 12's bottom strip (x1-35, rows 13-15) is closed off by doors with an altar at 3,15. Monsters can't open doors, and `C` closes one behind you. 20 prayers of 50 gold by T1,430 gave AC 20, and after that every DL1 monster did 0. Clear sleepers within ±5 columns / ±3 rows of an altar first: outside stealth they walk up and block the prayer. Statues are walkable (`d10h3_cwalk --statue`). Wait loops should only wait on monsters inside that box; others never move.
- **d11 volcano (13001 died on V5, CL15, score 500,011):** the DL2 altar engine (stand 28,7, pile 33,9) worked: store chest +20 (603k), amulet +16 (224k), AC 29. At AC 25+, DL2 orcs and hobgoblins do 0, but ants and centipedes still drain STR; a potion of strength resets STR to 12 and stops the shaft slip. Stealth ran out: 2 store stealth + 2 time warps gave ~1,450 turns, the V1 sweep used ~350, and a random V3 whose stairs lay outside two enlightenments used the rest. Buy all 4 enlightenment and both mapping scrolls, take no loot detours in the volcano, and read found time warps only in town. Z-hopping V5 without stealth: 2 of 6 landings were beside awake monsters, the 7th beside a prince. On a staircase every action re-shows the stair prompt, so a direction key `u`/`d` aimed at a monster changes level: answer `s` first. Walkers must avoid altar squares, or they force a prayer.
- **d11 lemming trains (13005 died DL1 T2,580, CL5, AC 8):** never walk a 1-wide corridor with lemmings trailing: they take the retreat square, and a hobgoblin in front makes it a coffin. Shed the pack before leaving the farm, by going up to town and back or by missiling it. d11 numbers: jackal, kobold, gnome, snake and centipede blows are 0 at AC 8; a hobgoblin hits 1-7 through AC 8. Melee stays at the 5.6% floor through CL5. Max SP is 2 at CL5, so buy a ring of cleverness before mle-dependent play. A corridor fortress (gap 1) loses its seed lemming ~1 in 6 kills; an open spot with `lemfarm --fortress --breedfill --gap 8` kept it going (CL3 → 5 in 850 turns). Canned DL1 map 15: the stealth loot within radius 30 was rich (ring mail +1, leather +4 → 679, chest → 1,745, emerald → 600; AC 8 by T526). The arrival corridor joins the east only across the fountain at 37,15, which the walkers treat as a wall: cross it by hand and answer `i`. Unknown scrolls read in town at AC 8 were safe and useful.
- **d11 CL1 at AC 5 (13003 died DL1 T3,141, CL1):** a d11 gnome or jackal blow is 0-2 at AC 5 and 0 at AC 7, so get AC 7 before walking away from the arrival square. INT 12 `mle` failed 8 of 15 casts: once SP is down to 1, walk home and cast only at a blocker. Retreat only along the way you came; retreat.py and ustep take the shortest known path, even into unwalked 1-wide corridors fed by side passages. Keep the opening sneak to radius ~12: a hidden arrow trap 6 squares from the arrival did 9 of 12 HP. Town was hostile by ~T1,000 in this game. A brass lamp rubbed in town gave `per` on the first rub (drop it, step off and on, press `r`). tools/d11g3_snipe.py runs safe entrance sniping, resting outside a camper's window.
- **d11 DL1 (13002 died DL1 T544, CL1):** a d11 hobgoblin hits 6-11 through AC 2, so two blows kill a CL1 Rogue at full HP. If an awake monster is next to the DL1 arrival square on first entry, go back up before reading stealth (reading there cost a blow and wasted all 456 turns). Snipe a camper only from full HP. Never rest on a dark DL1, and never combine a step and `rest` in one call. The bridge now refuses `rest` with a non-lemming within 2 (`bottom_ok` overrides).
- **d10 win (12019):** a Slayer swing that misses a bumped, invisible, sleeping prince never wakes it, so keep swinging (one took 21 swings). `per` makes current stealth, see invisible and heroism permanent: cast it with all three running. `wtw` lets you hold Lucifer from inside rock (Method A). Keep one magic mapping per V level you skipped. Check objects on your own square while fighting: an unknown V4 trap door nearly dropped the cure-holder to V5. The bridge forces an altar gift at an altar prompt, so route around altars on the climb. Old "demon prince" log lines stay after a kill; walkers should compare message counts, not scan the last lines.
- **d10 win (12018):** what made the difference:
  - read BOTH store stealth scrolls in town before the shaft (1,300 turns);
  - kept 3 holds for Lucifer;
  - mapped V2-V4 on the way down;
  - blasted every volcano door with `mle` (no trap roll, ~35% a cast at CL15; a door trap can give rnd(400) turns of Aggravate, which overrides stealth);
  - used `sle` as Lucifer's marker and probe ("doesn't sleep" / "There wasn't anything there!").
  Store potions stay unidentified, and the bridge refuses unknowns in the volcano, so identify monster detection in town. A wand of wonder in the pack means you never fall through pits; use Z or teleport. Climbing to a level with no down stairs keeps your x,y even inside rock. A V1 teleport reached town (25%) when the landing pocket didn't connect to the shaft. tools/d10j3_slesweep.py and tools/d10j3_cxavoid.py (canned explorer avoiding bumped prince squares) were the volcano tools.
- **d10 V1 sweep (12017 died on V1, CL14, 76 HP):** magic mapping on V1 also shows the sleeping lair monsters. Under stealth + heroism the lance kills sleepers in one hit, and a miss doesn't wake them: CL7 → 15 in ~70 turns. Spirit nagas are immune to `sle`, and a failed cast wakes one, which steals an item. Invisible sleeping princes do NOT show on mapping: the loot walker stepped into one at 49,14 and took 195 in one turn. Drink monster detection (or read enlightenment and check) before sweeping, and step only onto squares you have stood on or seen a monster leave. The bridge lock blocks explore/travel_to/pick_up/take_stairs/fight after an unseen-monster sign, but not raw send_keys, so it can't prevent the first bump. Shaft fall damage depends on pack weight (over 45 + 3·STR costs 30-50 HP; 1,000 gold weighs 1 lb), so bank the gold before the shaft. Pack slots are 15 + CL/2, so raise CL before the big shopping trip. Melee that leaves a lemming alive spawns another 40% of the time: in a town swarm, stand on the building square and wait or `mle`. Seed 12017: DL3 map 15 altar at 34,4.
- **d10 doorways (12020 died DL1, CL6, AC 6):** never stand in a doorway with lemmings behind you. They don't step aside, CL6 melee hits 5/71, and a hobgoblin plus a jackal in front made it a coffin. Open a door only at full SP with no lemming adjacent, and step back off the doorway if 2+ monsters wait behind it. Never kill the first lemming you find: it seeds the fortress. On DL1 maps 0 and 12, the arrival strip x25-35 is sealed by doors at 24,14 and 36,14, and its corner 35,15 is a fortress (`lemfarm --gap 3`): CL2 → 6 with no damage. If max HP is too low to open doors, bouncing town ↔ DL1 (3 turns a cycle) adds one random monster per re-entry (sethp(0)), which slowly seeds the sealed strip with XP and lemmings. Town was empty up to T4,051 here; town safety varies by game.
- **d10 CL6 at AC 6 (12016 died DL1, CL6, 25 HP):** jackals, gnomes and kobolds do 0-1 through AC 6, but three adjacent did ~1 HP a turn. CL6 melee is still the 7% floor. Treat them as harmless only at AC 9+, and never let 2+ get adjacent below that. Never leave a fortress below full SP: dexplore `--anysp` walked it into a 1-wide row (map 11 row 8) plugged at both ends. Stop lemfarm with 2+ lemmings left so the pocket can be reused. A refused send_keys returns ok=false: scripts must check it, or they think they swung. Canned DL1 map 11 fortress squares: 47,15 (gap 1), pocket 58,3/59,3/58,4 (exit 58,5) and 61,5. Its room x27-31 opens only at 29,9.
- **d10 hold budget (12012 stopped on V4, CL12, AC 221):** the store stocks exactly 2 hold monster scrolls at every difficulty (store.py), and 1-2 stealth. Both holds are needed for Lucifer, so never spend one escaping on V1-V4: use teleport, Z, stairs or instant healing instead. Check the store's stealth and hold stock before any long pump. A ring of protection pumps past +9 (+1 → +185, AC 221), but AC does nothing against princes: they still drained 1-2 levels a contact at AC 221. Stop around AC 50-60 and spend the turns elsewhere. See invisible did not put princes in get_state's monsters; they showed only in `attacked_by`. V3 can be a random dark maze where enlightenment misses the pit, so budget mapping for V3/V4. Never call end_game while alive: a long shot beats a certain loss.
- **d10 cure lost on the climb (12011 died on V1 holding the cure, CL16, AC 46, 90 HP):** the engine and the take both worked. Altar at DL1 27,9 (stand 27,10, pile 27,11) gave AC 46 and Sunsword +16. V1 lairs took it to CL16, and it went V1 → V3 → V5 by innate Z. `pha` (phantasmal forces) is a Lucifer toolkit: he is immune, so it marks him without breaking hold, and into an empty square it says "There wasn't anything there!". Hold ends before monsters move, so when Hold leaves effect_turns he has already stepped; reread hold at once. The climb failed because Z skipped V2-V4 on the way down, leaving them unmapped (random mazes). The store had only 2 stealth, 2 hold and 2 mapping; six sleeping princes plugged corridors; the last teleport led to an awake invisible prince on V1 (212 + level drain). Rules: obey "Scout the climb on the way DOWN" even with Z: map V2-V4 and walk to their up stairs before going deeper. Buy all stealth, hold and mapping on the first town trip, and come back for restocks. Never arrive on any volcano level, V1 included, without stealth running. The town → V1 shaft costs ~37 HP at d10. Without heroism, lance to-hit against a spirit naga was the 5/71 floor.
- **d10 diving (12013 died DL13, CL12, AC 46-56, score 507,802):** the DL1 altar engine works at d10. Altar at 12,2: store chest +3 → +20 sold for 603k by T4,690, sunsword +16 sold for 580k, then rings (cleverness +9, protection +10), lance, College, AC 46 at CL4. `sle` with the lance wielded kills anything not immune for 1 SP: no to-hit roll, since fullhit is 10,000 (spell.py). Poltergeists, floating eyes and zombies are immune. Store book level 2 can teach it. Below ~DL6 a teleport (scroll or trap) drops you deeper (DL7→9→11→13 here), so it is no escape. Don't dive the dungeon for XP: level on V1 lairs as the wins did, or stop at DL6. d10 DL9-11 dragons come in groups and did 58 HP in one call through AC 56. Check gold right before every altar gift: pickups on the way made 160 < gold÷10 and summoned a monster plus aggravate. An arrow trap can sit beside an altar. Items dropped in town re-prompt `(r) read` when stepped on.
- **Monster damage caps at 127 at every difficulty** (ularn_game.py: damage = (6+k)·base/5, capped at 127). So a demon prince's blow is 127 + rnd(127) + its level − AC at d7 and above, and it does not grow past d7. Monster HP keeps growing ((6+k)/6, cap 32767). Never be beside an awake prince; Slayer cuts his blow to 10-50%.
- **d9 DL1 (11005 died at T545, CL1):**
  - Jackal and gnome blows hit for 5-7 raw. AC 5 still takes 0-2 per blow; only AC 7+ makes them 0.
  - A level-up gives only rnd(3)+1 HP.
  - Without stealth, sleepers wake as you pass within a few squares (3 of 3 did). At CL1, plan unstealthed routes 6+ squares from every known monster, or don't go.
  - **Correction (11007):** reading found scrolls on the arrival square under stealth backfired. It was aggravate (799 turns), which drew 4 wanderers in town and killed the CL1 Rogue. At d9, read unknown scrolls only in town and only once AC ≥ 7, when DL1 blows do 0.
  - Arriving by stairs next to an awake monster is not blow-free (11009 died so); stairs are a one-way escape only. Check all 8 neighbours on a dark level before reading even a known scroll. A monster seen once on a dark level may be following you while the map still draws it where you last saw it.
  - A sleeping 2-HP d9 monster (kobold, jackal) can be killed under stealth by swinging until a hit lands: misses never wake it, and a dagger does 2. Expect ~18 swings.
  - **AC 11 at d9 makes jackal, gnome, kobold, snake, jaculi and troglodyte blows 0** (11006). The hobgoblin still does 0-3, and a CL1 Rogue cannot kill it, so never enter a dead-end pocket while one is awake nearby. After the first altar prayers, go to town and sell the gems.
  - After a forced fall to a dark DL2 at CL1, check that a side corridor has a second exit before entering it. `ustep.py path` prints "no known path" on failure, so never pipe its output into a key walker unchecked.
  - **Hidden trap doors strand CL1 characters** (11011 fell DL1 → DL2 → DL3 in 315 turns and died to a floating eye, which hits 6-12 at d9). Random levels get rund(2) trap doors, plus arrow, teleport and dart traps (dungeon.py:613-618). `ustep` paths cross seen-but-unwalked squares. At 12 max HP, keep the loot run within ~15 squares of the arrival square, and route over walked squares except for the single frontier step. After a fall, spend stealth only on finding the up stairs. Work corners out from `map[y][x]`, never by counting columns on a printed map.
  - Track Protect 3 turns and pray again before they run out: a hobgoblin did 0-2 through AC 11 but 3-5 through AC 8 (11013). Lemmings follow you and fill the squares round you, so missile the pack early. Never chase a hobgoblin into a pocket whose other exit has a lemming on it. `d6h1_sneak` waits on a lemming in a 1-wide corridor (it burned 140 stealth turns), so step round it.
  - A found DL1 chest +1 sells for 1,745: chain mail plus a healing potion by T420.
  - **Automated clearing on DL3+ wrecks kits** (11015, AC 28 → 5): nymphs stole an INT ring +9 and the orb even at AC 28; a rust monster that `fight` meleed destroyed a belt of striking +9 and rusted the armour negative; ants and centipedes took STR 12 → 3. Any loop must stop on an AC, WC, STR or inventory drop (`d9i5_clearlevel` now does). Kill nymphs with missiles before they come adjacent. Buy a potion of strength when STR drops; AC 22+ stops the drain.
  - Lemming fortress (a 1-wide dead end with only walls and lemmings adjacent) gave real XP at d9: CL1 → 4 on DL1, CL4 → 6 on DL2. Slow-turn alternation (`d9i5_slowcircle`, `d9i2_slowdance`) kills hobgoblins with no damage.
  - **Hidden trap doors cannot be detected** (`^` lists only revealed traps, ularn.py:502). An unrevealed one fires 4 times in 17 per step onto it. At d9, `explore` and `travel_to` over unwalked DL3-5 squares hit 3 of them in ~500 turns (11014: DL3 → DL6 at 28 HP, killed by a forvalaka at 14-29 a blow). Below DL2 at under ~40 HP, don't explore. Pray at the first altar you know of rather than hunting for a safer one. Gems render as '<' (not stairs). Rings work just by being carried.
  - **Town at CL1 (11020 died in town at T818 with 644 gold unspent):**
    - Drink found unknown potions in town at full HP as soon as you arrive: an unused raise level was found only at death.
    - Look round the shops with get_state before using `buy`: a jackal camped the store square.
    - Don't kite a town chaser to refill 1 SP for an `mle` that fizzles 36% of the time. Each refill takes ~130 turns and more wanderers arrive. Go back down to the walked DL1 arrival area instead.
  - Read stair prompts from the message ("(u) go up" / "(d) go down"), not from `input.answers`.
  - Cap the opening sneak at ~25 squares from the arrival square. 240 of 325 stealth turns went down one dark corridor for 42 gold, and a hidden arrow trap there hit for 8 of 12 HP.
  - Town kiting works only against one chaser; with 2+, every route ends at an edge. Below 6 HP, head for the dungeon entrance.
  - A CL1 Rogue cannot kill even a d9 kobold: AC 6 puts melee at the 4/71 floor, and its blows of 3-5 always land. An awake non-lemming within ~5 of the arrival means go up to town at once while the exit is clear, then snipe from the entrance (`tools/d8i4_snipe.py`: rest in town, step down, `mle`, step up). Don't spend the single SP in the open. Look round the arrival square before any sneak run.
  - Kiting a same-speed chaser works only in a straight line toward a known exit or stairs; stairs you pass shake a chaser (11002 died kiting in a dark 3-row room at T43).
  - A d9 orc hits for 4-13 through AC 7 and shows only when adjacent on a dark DL2. Never explore DL2 at d9 without ~30+ HP and a healing potion. After a forced fall or teleport, go straight for the up stairs over known ground.
  - AC 7 (ring mail + shield) makes d9 kobolds do 0.
  - In Umaps canned maps, `-` is an object and `.` is a monster spawn, but only on levels deeper than DBOTTOM−5 (dungeon.py:359). Canned DL1-10 `.` squares spawn nothing (corrected by 11015). Pick doors into object-only areas (11001, map 6: behind 31,4 / 30,11 / 25,5).
  - **A DL1 altar beats chain mail at d9** (11004): 25 prayers of 50 gold took studded leather +0 → +9, with ~7,700 turns of Protect 3 (AC 15 at CL3). One 700-gold ruby paid for most of it.
  - d9 SP regen is 100 + 4·(9 − CL − energy) turns per SP, so a fizzle (~36% at INT 12) costs 100+ turns. Don't enter 1-wide corridors or mazes on DL2+ with under 2 SP.
  - Town fills with wanderers by T3,000 (5 hobgoblins). Bump-killing lemmings while walking starts a town plague, so walk with ustep paths. `tools/d9g4_circlekite.py` kites chasers round town until SP refills.
  - The bridge now refuses unknown scrolls and potions anywhere outside town unless `unknown_ok`: 11004 died to an orc that create monster made while its armour was off. The arrival-square exception is withdrawn: it killed 11007 (aggravate) and 11009 (teleported DL1 → DL3 at CL1).
  - Never read unknowns as a last resort at low HP: 12 of 81 make things worse (haste monsters, create monster, aggravate).
- **d8 DL1 is already lethal at CL1.** A snake has 8 HP, hits for 4-6 and always lands at AC 2, so you can't fight it. Keep the starting-stealth loot close: `dexplore --radius 10`, not 99, because a trap door at 5 HP killed 10003. Without stealth, never pass next to a sleeping non-lemming. Cast `chm` before a risky pass, not as a rescue. A door-sealed area on a canned level is a safe camp, since monsters can't open doors.
- **d7 prince blow: 127 + rnd(127) + 19 − AC**, so 95-221 even at AC 52. Max HP must be over ~230 before the volcano, or the whole climb must be under hold (`hld` spell, `wtw` or a third hold scroll). The d7 store stocks only 2 hold scrolls and had run out of stealth, hold and teleport by T21,000, so buy the kit early. Read enlightenment from about row 7-8 (it covers ±7 rows). V5 map 3: arriving at 37,4 puts you in the east part, whose only way out is the 1-wide square 53,1.
- **The town lemming plague at d5** comes from lemmings that spawn in town and breed when hit; they do not follow you up (corrected after 12020). Missile town lemmings rather than meleeing them. Sell gems at the bank at once (before T500), while town is clear: lemmings next to you shut the bank and the trading post. In one d5 game 70 lemmings held town by T600.
- **Lemming fortress (seed 7022, CL1 → CL7 with no damage):** stand where all 8 neighbours are lemmings or wall. Nothing else can reach you, and a swing cannot breed without a free square. `tools/lemfarm.py --fortress --breedfill` farms it. It cost about 900 turns per level at CL5-7.
- Hobgoblins hit for 4-7 at AC 3 at d5. At CL6+ a missile pierces a lemming and kills what stands behind it.
- **Directed missile spells lose 3 + k/2 damage per square travelled** (spell.py:1392): 5 a square at d5, 6 at d6. At CL1-3 cast `mle` only at an adjacent target. Kill lemmings only with missiles or from a no-breed corner.
- **Every wait or rest loop must check HP after each call and stop on any drop.** A shell loop that sent `.....` while standing on an unknown arrow trap took a d5 Rogue from 12 HP to dead (seed 7024). Step back only onto squares you have already stood on, since random DL1 levels have hidden traps. Retreat with `tools/retreat.py GAME X Y`: it re-plans each step and never ends next to a non-lemming.
- An adjacent lemming does not move off a 1-wide corridor. Wait for SP on a known safe square, not beside it. Plan for 3 fizzles in a row at INT 12. Chain mail (AC 6) from two found gems makes DL1 gnome and jackal blows do 0 at d5.
- **A DL1 teleport trap is no escape at low CL:** it sends you to level rnd(5)−2 (40% town, 20% each DL1/DL2/DL3; dungeon_obj.py:512). A d5 game landed on DL3 at CL1 and died there.
- **d5 zombies (DL3+) hit every time for 7-12 at AC 3** and outlast CL1-2 missiles. After one zombie hit, leave the level. Never flee down a long 1-wide canned corridor (map 1 spirals): a wanderer from the other side sandwiches you. Flee toward stairs.
- Fleeing a same-speed chaser costs no blows; reading/quaffing next to it costs one. Gamble while you still have HP for one more worst-case blow.
- A door whose open has already failed once has lost its trap.
- Budget for half your missiles fizzling at INT 12 (4 of 7 in one d5 game).
- `tools/cexplore.py GAME MAP` explores a canned level from its Umaps map and never steps onto a closed door.
- **Stay on DL1 until CL5+ and AC 8+ at d5.** Two d5 replay games died after unknown teleport traps threw them deeper (DL1→DL3, then DL3→DL4). Explore tools walk onto unknown traps, so new ground is the risk.
- Melee to-hit is `rnd(20) < monAC + CL + DEX + WC/4 − 12 − k` (the monster's AC is already lowered by k), with a flat ~7% floor (monster.py:1235). Work it out before you plan to finish anything in melee at d5.
- A d5 rust monster has about 33 HP and strips the shield and then the armour (AC 8 → 1 in one game). Fight it only from range with SP to spare; otherwise leave the level.
- Dumb monsters move to the adjacent square nearest you in straight-line distance. One that trails you never attacks while each step leaves you 2 squares away. Take corridor corners diagonally. In rooms they catch you. They cannot pass closed doors.
- Slow monsters (troglodyte, hobgoblin) do nothing on odd turns. Using an item you have just stepped onto, while 2+ squares from every monster, costs no blow.
- Cheap early AC: at d5 a diamond (2,000 gold) and a scarab (1,500) bought chain mail, a shield and a healing potion by T1000, giving AC 8.
- `tools/dexplore.py` explores the dungeon without opening doors (refuses below full SP).
- **Altar money engine at d5:** an amulet of invisibility prayed from +5 to +22 at a DL2 altar sold for 617k, enough for the lance and the whole store. Pumping a ring of cleverness to +9 (INT 22) ended the missile fizzles.
- Lemmings breed onto a free square next to the *player*. `tools/lemfarm.py` only pays in a true one-exit dead end; one game lost about 1,500 turns to it.
- **Gold → armour first.** Pick up every gold pile, potion and scroll (`explore` ignores items: use `pick_up`). First town trip at 100+ gold: studded leather (100), then ring mail (400), chain (850), shield (1,500). Then lemming-farm.
- **Never melee lemmings while your to-hit is low** (CL1-7, WC 0-3 at d4+): every swing that does not kill breeds one 41% of the time, so swinging makes a plague (two d5 games lost 10,000 turns this way). Missile straight lines of them; standing still is safe (adjacent lemmings do not move, so they do not breed). Never read unknown scrolls in town (aggravate drags every town lemming to you).
- Sell found chests at once (a +1 chest is 1,745, a +2 is 2,536): that is the d5 armour money. A potion of strength (1,500) sets STR to 12; giant ants and centipedes take it away again.
- **Farm lemmings from a wall gap** (a doorway with walls on both sides, so only lemmings reach you): CL1 → CL6 with no damage in ~3,000 turns. Lemming XP is ~1: stop at CL5-6. Before leaving, missile the lemmings along lines to open a way out, and leave only at full SP.
- **Smart non-flying monsters never step on a known pit or trap door.** A pit in a 1-wide corridor is the safest place to rest and cast from (the DEX 14 fall chance with a light pack is ~3%).
- Regeneration at CL1: 1 SP per ~112 turns, 1 HP per ~29. Cast only from 2+ squares away; keep 4+ SP before stepping into unknown ground. Hobgoblins act only every other turn: step away on their off turn.
- Never `explore` with `ignore_monsters=true` at d4: it walked one game into three hobgoblins.
- At HP ≤ a monster's biggest blow, read unknown scrolls and drink unknown potions before swinging.

**Other early-game knowledge**
- **Brass lamp:** step on it and rub (`r`). ~20% per rub a genie teaches any spell by code; ask for `per` (permanence). ~10% of rubs cost half your HP and the lamp vanishes 15% of the time, so rub at full HP. Two of five d0 games found one on DL1; the winner used its `per` to make hold permanent for the climb.
- **Magic missile is the early weapon.** At INT 12 it fails about 1 cast in 3, so never count on it as a rescue.
- **Lemmings** never hurt you, and farming them with `fight` reach 2 gets you to CL6-7.
  - Every melee hit breeds another 40% of the time.
  - Farm in an open room, never in a corridor (lemmings plug it permanently) and never near the stairs (they follow you into town, and shops won't open while a monster is adjacent).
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
- **Helper scripts** from these games (BFS routes, Umaps matcher, effect timers, wall-preferring routes) are in the session scratchpad, not in the repo: `umatch.py`, `upath.py`, `bfs.py`, `wallpath.py`, `timers.py`. Worth turning into proper tools.

---

## 11. What should change for difficulty 4 and up (untested)

- **The early game is the bottleneck.** Monster damage is ×2 at d4 while your melee does almost nothing. Lean harder on missiles, lemmings and an early town trip for healing and armour, and get the altar AC (+9 armour and shield, protection ring) before fighting anything.
- **The engine depends on an altar on DL1-3.** If none turns up, the fallback is selling found chests, gems and unique weapons, and a stealthy V1 trip for its chest.
- **HP pools stay small** (60-95) while monster damage grows. Instant healing and hold discipline matter more, and you should enter V3+ only at CL16+ with Slayer.
- **Store stock is the hard ceiling** on stealth and hold. Without permanence, wtw or hold-monster books, a climb has to fit inside 2 stealth + 2 hold + time warps. Read every book, and keep a teleport for V1.

# The play tools: skills.py, the MCP handlers, replay and the lab (source-verified)

Files under `pyularn/`: **SK** skills.py, **MS** mcp_server.py, **RP** replay.py, **RC** recorder.py, **LAB** lab.py, **TV** term_virtual.py, **W** ularn_win.py, **U** ularn.py, **A** action.py, **O** object.py, **DO** dungeon_obj.py, **St** store.py, **P** player.py, **Sco** scores.py. Every "verified" below is one of the 59 assertions of `swarm/tools/toolcheck.py` (`USER=agent PYTHONPATH=. python3 swarm/tools/toolcheck.py [-v]`, 21 s; its scenes edit engine state, so it is research, not play; the key strings are what a legal game sends). Timings are from this machine, one process. Not repeated here: prices and stock (`items-shops.md`), the RNG (`rng-determinism.md`), runs and traps (`hazards.md`), the kit macros (`pyularn/kit/*.py` docstrings).

## 1. How a key reaches the game

- The game runs in its own thread on a `VirtualTerminal`. A tool feeds keys to a FIFO queue and waits until the game blocks in `getkey()` with the queue empty (TV:169-228). The engine never looks ahead in the queue and `nap` is a no-op (TV:156), so **a batch plays exactly as the same keys sent one by one**. Verified: 3 prayers, a whole shop visit and a whole bank visit each in one `send_keys`.
- Three input states, reported as `state["input"]` (MS:357-401): `{"kind":"command"}` (the map), `{"kind":"prompt","answers":[...]}` (a question and the only keys it accepts), `{"kind":"none"}` (game over). "In What Direction?" is a prompt with answers `h j k l y u b n` (MS:121, 377).
- **A prompt silently drops every key that is not one of its answers** (W:1402-1406); the command prompt drops every unbound key (W:1317-1346). Nothing is ever "typed ahead and lost": each queued key lands on whatever question is then open. That is the whole danger and the whole trick.
- Unbound at the command prompt, so free no-ops there: `<esc>`, `<enter>`, digits, `p m s t o O x z` and the rest (`o`/`O` exist only with `enhanced_interface`, which is off: W:1358-1360, ularn_game.py:94; the key reference at MS:40-41 is wrong about them). Doors open by walking into them and answering `o`; chests by standing on them and answering `o`.
- **0 turns** (`nomove`, U:375-668, P:611-624): `<space>` `i` `g` `\` `v` `?` `^R`, a step into a wall or off the map edge, and everything typed inside a building, a shop or a floor question. **1 turn although nothing happens**: `.` `P` `^` `C` `~` `+`, `T` with nothing on, `Z` below level 10, `c` with 0 spell points, `r` blind, a bad slot letter, and an `<esc>` out of the `w W r q d e c` menus (all verified).
- Never send at the command prompt: `-` `_` `` ` `` (wizard password prompt: eats keys up to `<enter>`, U:513-553), `S` (saves and ends the game at once, U:452-460), `Q` then `y` or `s` (A:476-490).

## 2. `parse_keys` (MS:62-116)

- Plain characters are keys. Tokens, any case: `<esc>|<escape>`, `<enter>|<ret>|<return>|<cr>`, `<space>|<spc>`, `<bs>|<backspace>|<del>`, `<tab>`, `<lt>` `<gt>`, `<up> <down> <left> <right>` (= `k j h l`), `<home> <pgup> <end> <pgdn>` (= `y u b n`), `<center>` (run prefix: `<center>l` = `L`), `<c-x>|<ctrl-x>` (control-x). A literal newline is Enter.
- **An unknown token is sent character by character** (`<foo>a` -> `< f o o > a`, verified), and **a blank in the string is the space key**: "no" at a y/n question (ularn_ask.py:42-49), "next page" in the store, nothing on the map. Never pad key strings.
- Capital `H J K L Y U B N` run (W:524-569; one key, one turn per square, no floor checks on the way: hazards.md section 1). The `move` tool sends them with `run=true`.

## 3. The tools

Every handler returns text: an optional note or `Skill result:\n{json}`, then `\n\nStatus: ...`, `\n\nScreen:\n` (24 rows), then `\n\nState:\n{json}` with `include_state`, else `\n\nOutcome:\n{json}` once the game is over (MS:724-741). Arguments are checked first: an unknown name, a wrong type or a number out of range is refused with a `ToolError` and nothing is pressed (MS:1816-1846). The lab wraps the same handlers: `g.call(tool, **args)` -> `{"n", "error", "report" | "note" | "text", "brief"}` (LAB:141-177).

| Tool | Arguments (default; range) | What it presses and returns |
|---|---|---|
| `new_game` | `seed`, `character_class` (a-h or name; empty = the class question stays open), `difficulty` 0-100, `skip_intro` (true) | ends any game, resets the engine, answers the intro; returns the state. Difficulty is raised without asking when the home's scoreboard has a win (note in the result, MS:851-857) |
| `send_keys` | `keys`, `stop_when_hurt` (true), `include_state` | with `stop_when_hurt` and 2+ keys: one key at a time, stops when HP is lower than after the key before and keys remain; note `Stopped after i of n keys: HP fell from a to b. Not sent: ...` (MS:879-906). With false: the whole batch at once |
| `move` | `direction` (n s e w ne nw se sw) or `key` (h j k l y u b n), `count` (1; 1-50), `run`, `stop_when_hurt` | the key `count` times, capital with `run` (MS:922-947) |
| `get_state` / `get_screen` / `end_game` | none | no key; `end_game` kills the game thread without saving |
| `explore` | `until`, `ignore_monsters`, `max_steps` (300; 1-2000) | SK:833-888. Walks to the cheapest reachable cell that has an unknown neighbour, again and again. `explored`, `found` (at once if `until` is already known), `no_path` (+`blocked_by`), plus the walk stops. Adds `discovered` (max 30) |
| `travel_to` | `target` or `x` 0-66 and `y` 0-16, `ignore_monsters`, `through_unknown` (x,y only), `max_steps` | SK:792-830. `arrived` (the destination's question is left open), `not_found`, `no_path` (+`reason`, `blocked_by`, `hazards`), plus the walk stops. A named target is the one cheapest to walk to, not the nearest in a straight line (SK:762-774) |
| `take_stairs` | `direction` (down), `volcano`, `ignore_monsters`, `max_steps` | SK:901-956. Town: entrance `g`, or shaft `c` with `volcano`. Dungeon down: `%` and `d`. Up: `u`; from V1 the shaft `c`; from DL1 it walks to (33,15) and steps to (33,16). `changed_level` (+`was`), `not_found`, `refused`, `prompt`, `blocked`. It knows no pit, elevator or trap door |
| `pick_up` | nothing, or `target`, or `x`,`y`; `ignore_monsters`, `max_steps` | SK:968-1115. Walks to each thing, answers `t`. `done`, `pack_full`, `not_found`, `no_path`; always `taken` (name, x, y, `slot`) and `left` (with `why`), `gold_gained` |
| `rest` | `turns` (1-1000) or `until` hp/spells/both (hp) with `max_turns` (200; 1-1000) or `effect` (a name from `effect_turns`) | SK:1165-1256. Presses `.`. `rested`, `waited`, `effect_ended`, `max_turns`, `blocked`, plus the walk stops. `turns` in the report is game time (0 under Time Stop), `steps` the presses. Works blind or confused |
| `fight` | `min_hp` (0.35; 0 to <1), `reach` (5; 1-66), `max_turns` (40; 1-500) | SK:1259-1328. Steps into the nearest visible monster (ties: lowest y, then x); after the first kill only adjacent ones. `clear`, `no_monsters`, `low_hp` (HP <= `min_hp` x max, or <= the biggest blow so far), `hurt_at_range`, `unreachable`, `max_turns`, `prompt`. Adds `experience_gained`, `hp_lost`, `biggest_hit` |
| `flee` | `safe_distance` (8; 2-66), `max_steps` (20; 1-500) | SK:1331-1404. `safe`, `cornered`, `blocked`, `max_steps`, `prompt`; `toward` |
| `buy` | `items` (names; none = price list), `leave` (true) | SK:1509-1587. Walks to the store, `g`, `<space>` to the page, the row letter, `<esc>`. `done` (+`bought`, `failed` with why), `listed` (+`stock`: name, price, affordable; in-stock rows only), `refused` (taxes). A name matches exactly, or as a part if it fits one row only ("healing" fits three: refused, verified) |

Common to the skills:

- **They start only at the command prompt.** With any question open they raise `The game is asking something. Answer it with send_keys first.` and press nothing (SK:447-466, verified); a lone "press space" is passed for you. Blind or confused: refused, except `rest`.
- Every report has `result`, `steps`, and unless the game is over `position`, `level`, `hp`, `hp_max`, `monsters` (nearest 8). The MCP wrapper adds `unseen_attackers` when something the map does not show attacked in the last 3 turns (MS:1307-1310).
- **Walk stops, in this order of precedence** (SK:574-612, 639-693): `game_over`, `level_changed`, `teleported` (moved more than one cell), `arrived`, `hurt` (HP lower than a step ago, whatever the cause; if you stand on a known arrow or dart trap it steps off first, `stepped_off_trap`), `prompt` (a question it will not answer), `attacked` (+`attacked_by`: a monster that was not next to you or already attacking when the walk began attacked, hit or miss), `monster_adjacent`, `monster_appeared` (a new monster within 6 cells with a known path of cost <= 18, SK:64, 619-634), `blocked`, `effect_ended` (+`effects_ended`), `max_steps`. `ignore_monsters` removes only `monster_adjacent` and `monster_appeared`.
- `effect_ended` fires for any timed effect that was running when the call began, the harmless ones too ("Protect 3" from a prayer, "Protect 2" from `pro`). `fight` and `flee` have no such watch: they do not stop for `attacked` or `effect_ended`.
- `blocked` = the step did not move you and the cell is not a closed door: **the key was an attack on something unseen** (that ends Hold Monsters). A closed door is tried 4 times, a turn each, before `blocked` (SK:672-688).
- Questions a walk answers itself (SK:482-508): a door `o` (not in the volcano, version 7), "press space", anything with `<esc>` among its answers gets `<esc>` (= ignore / stay), else `i`. Never answered: an altar underfoot (version 6), a volcano door, numbers, directions.
- Path cost (SK:64-79, 177-187): floor, open door, gold 1; closed door 3; any other object 6; unknown 4 (`through_unknown`). Never crossed: wall, unknown, visible monsters, known pit, teleporter, arrow and dart trap, trap door, sphere of annihilation, both elevators, altars, and closed doors in the volcano. The goal itself may be any known cell. Hidden traps are unknown to it by design (SK:103-105). All skills step singly.
- `skills.VERSION` is 8; `behave_as(n)` makes them act as an older version for replays (SK:51-61).

## 4. `get_state` (MS:612-676)

`status`, `seed`, `character_class`, `difficulty`, `dungeon_level` ("H", "1".."15", "V1".."V5"), `level_index` (0-20), `deepest` {dungeon, volcano}, `position` {x, y}, `turns` (= `player.gtime`), `time` {turn_limit 40000, mobuls_left}, `rank`, `stats` (hp, hp_max, spells, spells_max, ac, wc, level, experience, gold, bank, str (with the bonus), str_base, int, wis, con, dex, cha), `inventory` (pack lines as the game prints them: weapons, armour and rings show their plus, **chests, books, gems and specials do not**, show.py:374-397), `effects`, `effect_turns` (name -> turns left, or "permanent" from 99999), `attacked_by` (last 10 turns: name, turns_ago, seen), `known_spells` ("mle (magic missile)"), `monsters` (name, symbol, x, y, distance; only what the screen shows: no unseen sleeper, no demon without the Eye, a mimic as what it looks like, SK:203-235), `objects` (everything known on the level but walls, floor and doors), `input`, `display` (map or text), `map` (17 strings of 67: `#` wall, `.` known floor, blank unknown, `@` you; hidden traps look like floor), `messages`, `outcome` once over. With `--record` also `item_book`.

- **`messages` is screen rows 19-23 only: 5 lines**, and it is empty in text display (shops, bank, inventory): read the screen there (MS:120, 666-672). A long batch scrolls its early lines away; `attacked_by` survives that.
- Effect names: Stealth, Undead Pro, Spirit Pro, Charm, Time Stop, Hold Monst, Giant Str, Fire Resit, Dexterity, Strength, Scare, Haste Self, Cancel, Invisible, Protect 3 (altar), Protect 2 (spell), Wall-Walk (W:1012-1030); and Blind, Confused, Aggravate, Haste Monsters, Itching, Clumsy, See Invisible, Heroism, Invulnerability, Half Damage, Awareness (SK:1120-1125), which the game's own screen never lists.
- The lab's `state` adds `score` {`now`, `if_won`} = `calc_score(0)` and `calc_score(1)` (LAB:206-209). `brief` (returned by every play call) = turn, lvl, x, y, hp, hpmax, sp, xl, exp, gold, seen, level, ac, wc, bank, mobuls_left, effects, input, messages, 6 monsters, attacked_by, outcome.

## 5. What a call costs

| | time | game turns |
|---|---|---|
| a key in a `stop_when_hurt=false` batch | 0.03 ms (about 30,000 keys a second) | by the key |
| a key with `stop_when_hurt` (default) | 0.2 ms | |
| `get_screen` / `get_state`, `include_state` | 0.1 ms / 9 ms, about 10 KB | 0 |
| a lab call | 2 states: 20-45 ms, plus the skill | |
| `rest` | 0.9 ms a turn | 1 a press |
| a step of `travel_to`, `explore`, `pick_up`, `take_stairs` | **75-85 ms in town, 3-25 ms in corridors** | 1 |
| lab `rewind` / `verify` | 0.22 s + the keys at 10,000-30,000 a second | |

- The walk is slow because `skills._ids` rebuilds four id sets through `importlib` for every cell looked at (SK:90-105): 537,000 imports for a 17-step walk. `swarm/tools/fastlab.py` memoises it: a 56-step walk across town 5.2 s -> 1.06 s in a daemon, **identical keys and log** (verified both ways).
- With `--watch`, and inside `replay.rebuild`, every single key also computes a state on the game thread: +9 ms a key (MS:238-252).
- Turns a skill wastes: `take_stairs`, `buy` and `pick_up` called while standing on the thing step off and back on, **2 turns** (SK:936-939, 1526, 1048-1052); `.` then the answer is 1, and answering a question that is still open is 0. `travel_to` pays up to 5 extra steps to go round one object and 2 to avoid a door.

## 6. Replays, and what can make one diverge

- **`replay.rebuild(run_dir)`** (RP:74-138), for MCP recordings (`--record`: `meta.json` + `events.jsonl`, RC:1-26): fresh temporary home, `USER=Agent`, `new_game` with the recorded seed, class and difficulty, `skills.behave_as(meta.skills_version)`, then **every recorded tool call is executed again** (skills decide afresh) and after each one the 11 numbers of `compact_state` (turn, lvl, x, y, hp, hpmax, sp, xl, exp, gold, seen: RC:42-55) must equal the recorded ones. The first difference stops it: `report = {"actions", "replayed", "mismatch"}`. `error` events are skipped. Checked here: a 70-action recording replayed 70 of 70.
- **The lab** (LAB:92-123) stores the keys each call actually fed (`"keys"` in `log.jsonl`) and replays those raw, 120 s allowed per entry, in a wiped `labs/NAME/home`. It compares only the last entry's `compact_state` and reports `REPLAY MISMATCH ...` in `note`. `verify` returns `{actions, keys, mismatch, meta, new_game, turns, outcome, score}`.
- The game is a pure function of seed, class, difficulty, the keys and the home folder (rng-determinism.md section 2). The tool layer adds these risks:
  1. **The 15 s wait is not checked** (`SESSION.send`, MS:579-585; also at start, MS:236). If the game thread has not come back, the handler goes on: a skill then reads engine globals while the game is still running and may pick other keys, and the status reads `busy`. Never seen here (a key takes microseconds), but a starved machine could do it. A lab log stays replayable (it has the keys really fed); an MCP recording would not.
  2. **One process, one home.** `_set_home` pins the first `PYULARN_HOME` it sees and restores it at every `new_game` (MS:785-806). A second `lab.Local`, `Lab` or `verify` in the same process therefore plays on the *first* game's home. Verified: game A won and `<enter>` pressed, game B in the same process started at **difficulty 1**. One game per process, or `mcp_server._OWN_HOME.clear()` before each.
  3. **The scoreboard is written at the first `<enter>` after the end, not at the end** (Sco:823-829). The outcome and its score are fixed at the `g` key. Verified: a win abandoned before that `<enter>` left the next game at difficulty 0; with the `<enter>`, difficulty 1.
  4. MCP recordings depend on the skills' code: a change of behaviour without a new `VERSION` breaks old replays. A tool call that crashed after pressing keys is recorded as `error` and not replayed. Lab logs have neither problem.
  5. `lab log` shows `args` but not `keys` (LAB:219-221). After a `stop_when_hurt` cut the two differ: rebuild a line from `log.jsonl`'s `"keys"`, never from `args.keys`.
  6. Two clients starting one game's daemon at once race (LAB:351-356); a daemon answers one request at a time.
- Wall clock and randomness in the tools: `time.monotonic` only for the spectator port, `time.time` only for file names and timestamps, `SystemRandom` only when `new_game` gets no seed (MS:186, 208; RC:39, 63). None reaches the game.

## 7. Recipes (keys, the answers the game then wants, turns); all verified

| Errand | Keys | What you see |
|---|---|---|
| enter a building | `travel_to(target=...)`, then `g` | arrives with `[g i <esc>]` open: "Do you (g) go inside, or (i) stay here?" (O:474-530). 0 turns inside, except the college |
| the question again on a square you stand on | `.` | 1 turn; without it `g` is "pack weight" |
| buy | `g`, `<space>` x page, row letter, ..., `<esc>` | `[a-z <space> <esc>]`; e.g. `g<space>n<esc>` = one potion of healing, 900 gold, 0 turns. Rows: `swarm/tools/shop.py keys` |
| sell at the trading post | `g<slot>y` ... `<esc>` | `[a-z . * <esc>]`, then "Item (d) is worth 170 gold pieces to us. Do you want to sell it?" `[y Y n N <esc> <space>]`; only lower-case `y` sells (St:1010). `n` = a free quote. A refusal ("Sorry, we can't accept unidentified objects.") asks for a slot again, so a queued `y` is then read as slot y |
| bank | `g`, then `d<n><enter>`, `w<n><enter>`, `s<slot>`, `<esc>` | `[d w s <esc>]`; the entry screen lists every gem's appraisal. `d<enter>` or `d*` = everything; `s*` = every gem and the Eye. "Which stone" takes `a-y`, `s`, `*` and **has no escape** |
| pay tax | `gp<enter><esc>` | `[p <esc>]`; pays what is owed, at most your gold (Sco:682-703) |
| college | `g<course><esc>` | `[a-h <esc>]`; `h` = +1 INT for 250 gold and **501 turns** (5 mobuls and one) |
| home | `g` | no cure: `[<esc> <enter>]`, leave with `<esc>`. With the cure the game ends on that key: `outcome.won`, `outcome.turns` = `gtime` |
| volcano shaft | `travel_to(target="volcano")`, `c` | `[c i <esc>]` "Do you (c) climb down, or (i) ignore it?"; or `take_stairs(volcano=true)`. Seed 42, turn 42: V1 at (16,13) |
| dungeon | `take_stairs()` | arrives on DL1 at (33,15). Out again: step onto (33,16), e.g. `travel_to(x=33, y=16)` -> `level_changed` |
| stairs | `travel_to(target="stairs_down")`, `d` | `[s u d i <esc>]`; `i`, `s` or `<esc>` = stay, 0 turns. You arrive standing on the other staircase |
| pray | on the altar: `pm50<enter>`, then `.pm50<enter>` for each further prayer | `[p d i <esc>]` -> `[m j]` (no escape) -> a number. 0 turns a prayer plus 1 for the `.`. Verified: `pm50<enter>.pm50<enter>.pm50<enter>` in one call = 150 gold, 2 turns |
| back out of `m` | `-1<enter>` | a negative gift asks `[p d i <esc>]` again (DO:199-200) |
| numbers | digits `<enter>` | `[- * 0-9 <bs> <enter>]`; **`*`, or `<enter>` alone, is the default at once: all your gold** (altar, drop, deposit, tax) or the whole balance (withdraw) (W:1495-1548) |
| drop gold | `d.<n><enter>` | "How much gold do you drop?"; refused on a square that holds anything |
| wield / unwield | `w<slot>` / `w-` | `[a-z * - <esc>]`; 1 turn. "You wield a dagger." |
| wear / take off | `W<slot>` / `T` | 1 turn each. `T` asks nothing: shield first, armour on the next `T`. `W` on a non-armour says "You can't wear that!" and **asks again**: `<esc>` |
| read / quaff | `r<slot>` / `q<slot>` | `[a-z * <esc>]`; 1 turn. Pulverization then asks a direction |
| cast | `c` + 3 letters, then a direction if asked | `[a-z D <esc>]`; `cpro` asks nothing more, `cmle` asks "In What Direction?" `[h j k l y u b n]`. An unknown code asks again. A fizzle asks no direction, so send the direction only when `input.answers` is the eight keys |
| floor item | step on, `t` | potion `[d i t <esc>]`, scroll or book `[i r t <esc>]`, chest `[o t i <esc>]`, other `[i t <esc>]`; or `pick_up` |

## Exploitable for SPEED

1. **Everything inside a question is free.** A complete town errand (store, post, bank, LRS) costs only the walking; the keys go in one `send_keys` per building at 0 turns. Count turns as "squares walked plus `.` presses".
2. **One prayer per turn, any number per call.** `.` brings the altar's question back; stepping off and on (STRATEGY section 4: `hl`, 2 turns, 9 prayers a call) is not needed. About 55 prayers to +9 are 55 turns instead of 110. Keep `stop_when_hurt` on: the batch stops by itself when a monster arrives (then its `p m 5 0 <enter>` keys would do nothing anyway: none is a command).
3. **Do not let a skill stand on its own target.** `take_stairs`, `buy`, `pick_up` from the square itself cost 2 turns; `travel_to` + the answer costs 0 extra, `.` + the answer 1. On a counted line use `travel_to` for the walk and your own key for the answer.
4. **Leave DL1 with one step**: (33,16) is the exit, no question asked; `travel_to(x=33, y=16)` or the last `j` of a batch. In town you land beside the entrance.
5. `outcome.turns` and the lab's `verify` report `player.gtime` at the `g` key (MS:416). Nothing after that key counts, so a speed record's log should end with it.
6. Free look-ups: `i`, `g`, `\`, `get_state`, a trading post quote (`g<slot>n<esc>`), the bank's entry screen. Not free: `P` and `^` (1 turn each).
7. A wall bump is a 0-turn key that still reaches the engine: the padding key for scripts, and under confusion the free RNG burner of rng-determinism.md.
8. Raw key batches run 300 to 2,000 times faster than skill steps. Plan the path once (`pyularn/kit/nav.py path`) and send it as one string; start daemons with `swarm/tools/fastlab.py` when skills must walk.

## Exploitable for SCORE

1. **`lab state` gives `score.if_won` at any moment for 0 turns** (LAB:206-209): the exact number the win will record. Use it as the objective before the last step: deposit or withdraw, sell or keep, read or carry, and look again. Rogue at turn 0: now 263, if won 292.
2. The score is frozen at the `g` key at home (MS:288-296, 445-446). Do every transaction first; a monster next to the door hides the question, so the `g` would be "pack weight".
3. Free appraisals: the bank's entry screen prices every gem (100 x), `g<slot>n` at the post prices anything else, both at 0 turns.
4. A record that must not raise the difficulty of a shared home ends at `g` without the `<enter>` (section 6.3); one that should stand on the scoreboard needs that one `<enter>`.
5. Thousands of forks are cheap: a rewind or a `steer.py` trial replays at 10,000-30,000 keys a second, so long score lines can afford a search at every roll.

## Traps for the unwary

- **Command letters that are also answers.** `d` (drop) = go down at stairs, drink on a potion, desecrate on an altar, deposit in the bank; `u` (north-east) = go up; `j` (south) = just pray; `i` = ignore (30% a monster at an altar); `r` = read or rub; `e` = eat; `c` = climb; `g` = go inside; `y`/`n` answer yes/no. Verified: the batch `hhdh` over a staircase ended on DL2.
- **Any turn spent on a staircase, altar, building or item brings its question back** (U:692-696). Verified: `q<slot>` on the stairs left `[s u d i <esc>]` open, and the next skill refused. You also arrive from stairs standing on stairs: the first `.`, cast or quaff there asks. Step off, or put the answer in the string.
- **A monster next to you hides the question** of altars, thrones, fountains and every building (O:318-530): the answers then run as commands. Check `input.kind` before a string that starts with an answer.
- After `buy`, or an `<esc>` out of a building, you stand on it with no question.
- Dead ends that eat keys until the right one comes: `[m j]`, "Which stone", "You can't wear that!", an unknown spell code, "press space" (only `<space>`), the end-of-game `<enter>`s.
- `*` or a bare `<enter>` at a number = everything. `pm<enter>` gives all your gold.
- `fight` swings at the nearest by (distance, y, x), not at what hurts you, never at what the map does not show (`hurt_at_range`), and has no effect watch.
- `effect_ended` and `attacked` stop a walk even with `ignore_monsters`; `blocked` means you have just hit something invisible.
- The DL1 exit cell (33,16) is plain floor to the skills (20 of 20 seeds): a detour round a monster at (33,15), or `flee`, can walk out to town (`level_changed`). `kit.nav` marks it `exit`; the skills do not.
- Skills step singly, so each floor square on V3-V5 is a trap check; they know no pit or elevator as a way down.
- After a win or a death `outcome` is set but the game still wants 1-3 `<enter>`: skills say "The game is over.", `send_keys` still works until `input.kind` is `none`.
- `messages` is empty in text display and 5 lines otherwise; the pack line of a chest or book hides its plus.
- A second game in one process plays on the first one's home (section 6.2). The MCP server likewise keeps one home for all its games: one recorded win and every later game is a difficulty higher, with tax.

## Open questions

1. Is the memoised `skills._ids` (`fastlab.py`) acceptable under the rule "only keys reach the game, through the lab's tools"? It changes no key; the coordinator should say.
2. How many turns does the path cost (6 per object, 3 per door) lose against a plain shortest path on real levels? A counted game should compare `travel_to` steps with `kit.nav.path` lengths.
3. Has a real line ever left DL1 through (33,16) inside `explore` or `flee`? Grep the lab logs for `level_changed` on level 1.
4. Under 50 or more parallel games, does any `send` ever pass the 15 s wait? A watchdog that fails a call whose status is `busy` would settle it.
5. A run-key walker (hazards.md) as a lab tool: the skills cannot run, `move(run=true)` can; nobody has built the planner on top of it.
6. Does the swarm's SPEED measure accept `outcome.turns` as is (it slows under Haste Self and stands still under Time Stop)?

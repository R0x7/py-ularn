# Lessons of the line speed-3

## Leg 1

Result: verified win in **36 turns** (swarm record was 52), Rambo seed 21053, 140 keys, 0 rewinds, game
labs/speed-3-w36 (main game labs/speed-3 has the same keys).  Wins at 38 and 37 came first.
Record swarm/records/speed-3.json.

What gave the 15 turns: HASTE from Dealer McDope's pad, bought at turn 12 on V1.
- **Look for the pad on V1 before anything else.**  V1 is made at the shaft (turn ~6) and holds the pad with 25%
  (dungeon.py: 25% on every new level with index >= 4 until one exists; V1 is index 16).  On 21053 it stood 2
  squares from the kill: kill square (30,10), book (30,11), 1500 gold (31,10), pad (31,8).  Found by the
  `explore` skill with until="dealer" in a throw-away fork (the volcano is dark: you see only the 8 squares
  around you).  Any kill seed of speed-2's scans deserves this look: a pad near the kill is worth ~15 turns.
- **Buying and using speed** (verified in play): `c` at the pad's question, `a` (100 gold; you need gold: V1 gold
  piles are 150+), `<esc>`, all 0 turns.  The speed goes to the PACK.  Drugs work only from the floor: step off
  the pad (you cannot drop on an object's square), `d<slot>` (1 turn; dropflag then skips the floor question on
  the next loop), one more turn-costing action that stays on the square (`.` or a cmle burner), then the
  question "(s) snort it" comes: `s` costs 0.  Haste Self 200+level, Half Damage 300-500 (harmless here).
  Overhead on 21053: 3 turns (off, drop, wait).  From then on every action is half a turn (gtime moves every 2nd
  regen), confusion and hold timers also run per action (confusion 21-29 ACTIONS, i.e. ~11-15 turns).
- Hasted split: opening 9, pad+haste 6 (t15), town 10 (V1 t25), descent + cure 5 (t30), climb 4 (t34), home 2.
  The same key strings as speed-2's record kept working: the RNG does not care about haste for Z landings
  (zd2 re-found `qflZkkkkkZkkkkkkkZjjZ` -> V5 map 12 (17,6); zsearch up re-found `kZlllZkkkkZZkkkkkZyyyZjjZ`
  -> town (10,10)), and the town search re-found the V1 ticket (3,6).  Walks just cost half.
- **Lucifer under haste skips every 2nd action**, so at a landing he may still stand on the cure where the
  unhasted game had him step off: speed-2's `rm by t` attacked him (death).  `.` first (he steps toward you), then
  `rm` (hold), `by`, `t`: cure 2 turns after the landing.  zd2.py's Lucifer model (a step per turn) is wrong under
  haste: trial every landing.
- A confused step (player.py moveplayer): random direction with prob (30-level)/30 per step at your level, and
  rund(9) can be 0 = no move but a turn spent.  `hhh` from 2 squares east of home reached it on the 3rd key
  (the 2nd went nowhere); `rohh` costs the same here.

Tool pitfalls
- After the cure is picked up it takes the first free slot: on this pack that is f, the slot of the confusion
  potion quaffed first.  zd2.py and speed-2's zs.py set POTION2 = "qf": after the cure that DRINKS THE CURE.
  Use speed-teleport's zsearch.py (POTION2 qg) for the climb, or check the slot.
- town2.py scores walks at 1 turn a step; under haste they cost half: labs/speed-3/scripts/town3.py.
- From V1, Z goes town 25% / V1 / V2 / V3; once below V1 a Z never reaches town, so town strings are cmle^n Z:
  few candidates (64 in a depth-9 search).  Burners on V1 cost half a turn under haste.
- **Half-turn parity is a free lever.**  Choosing `cmle` instead of `.` as the turn that waits for the drug's
  floor question (then one cmle fewer in the town string) kept every Z landing (same draw count) but flipped the
  haste parity: Lucifer then stepped off the cure at the V5 landing by himself, and `.` before `rm` was no longer
  needed: cure t30 instead of t31, climb re-searched, win 36 instead of 37.  Under haste, try each segment in both
  parities (swap a `.` for a burner, or move a burner across a turn boundary) before searching wider.
- Wider searches did not pay on this seed: town (ZD 9/ZB 5) found the same dt-10 tickets; zd2 to depth 8-9 on both
  parities found the record's own descent best; zsearch up the same (10,10)/(6,13) landings.  Below 36 needs a
  new root (another pad-phase order, cure-walk bumps) or a new seed with the pad near the kill.

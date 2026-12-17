## Leg 1
Result: verified win in 178 turns (Rogue, seed 446, score 47,376, 1 rewind). Record in swarm/records/speed-walk.json.
- The pure "no levelling, walk and stairs" angle did not work: V5 holds about 90 sleepers and its 1-wide corridors are
  blocked by random ones on every arrival tried (4 of 4); stairs up were sealed behind sleepers (V4 treasure room).
  Under stealth an unlevelled Rogue can reach V4 by turn 167 but cannot reach the cure or climb.
- What rescued it: ONE floor scroll of pulverization (V3) read at a sleeping purple worm = level 12 at once (HP 78,
  8 spell points, innate Z). From there Z + `cmlel` (magic missile at a wall: 1 turn, 3 draws) steer everything:
  V3 to a V5 square beside the cure in 5 turns, V5 to town in 13 turns. The store also sells pulverization (another line
  bought one): buying it on the book trip would give Z on V1 at about turn 80 instead of turn 139.
- Lucifer never moves under stealth. Aggravate wakes him (he steps off the cure), hold freezes him, remove curse ends
  the aggravate. He is invisible: find his square by trial ("You missed the God of Hellfire").
- Without stealth a level-1 Rogue dies within 0-5 turns on V1 (30 of 40 seeds dead inside 80 turns).
- A V1 book sells for 137,727; book trip + shopping cost 79 turns on seed 446 (shaft 2 steps from the start).
- Gold weighs 1 per 1000 and kills at the shaft (slip 31-50): drop it on a bare square, and never read/quaff on that square.
- swarm/tools/lure.py and the "cure reachable" tables ignore sleepers: canned lairs ('.') AND random sleepers block.
- Teleport scrolls work like Z at any level (store has 2) and count as extra steering tokens; stealth reads draw 1,
  hold / remove curse / instant healing draw 0, confused wall bump 2 draws and 0 turns (but turns into random steps).
- swarm/tools/forklab.py trials (20 ms) beat log-replay trials (300 ms) by 15x: stop the daemon first, and stop it again
  after every `lab` CLI call. A beam search of 150 trials a depth to town took 110 s.
- nav.umap needs more than the 3x3 landing view to tell canned maps apart; two candidates with 0 mismatches are common.
- No kit, lab, skills or engine file was changed; no kit tests were needed.

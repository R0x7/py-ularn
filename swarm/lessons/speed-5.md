# speed-5 lessons

## Leg 1
- WON at t17 on 21053 (record speed-5.json): book first, buy SPEED + ACID, snort, eat LSD on a cmle stay,
  read stp from the pack at t16 (hasted), Time Stop at t16. V5 by steered Zs, cure, climb, home under chained stops.
- HASTE PARITY GATES MONSTERS: movemonst skips every action with HASTESELF even (monster.py:1598). HASTESELF does not
  change inside a stop chain, so with an even value every boundary is frozen: no monster moves or hits. Good for
  safety, but Lucifer never leaves the cure. Flip it with one unstopped action (monsters move once: a 1-step lure
  is enough), flip back with a second (the cure boundary is then frozen too). Under haste the pair costs 1 turn.
- No 2-boundary lure is needed with the parity trick: Lucifer may stand next to the cure when you take it.
- Read spells depend only on the RNG offset; bump chains coalesce, so equal-cost knobs repeat the same spells.
  New spells come only from actions that draw numbers (cmle, snort, eat). Search with the prefix, not the bumps.
- V5 map follows the Z route (maps 12, 1, 3/4/5, 15 seen from one stop). Map 12's cure pocket is door-sealed:
  reach it by Z under the stop (hhZ jjjjZ landed at (20,6)). Lure square (15,9), 3 S of the cure, has 5 walls.
- Under the stop a moving bump costs a tick only; plan ticks, not turns. The climb V5->town took 5 Zs, 8 ticks.
- Town has no walls: confused walking there is a random walk (13 ticks for 5 squares); land closer by Z instead.

## Leg 2
- No new record (17 stands). Angle R2 (brass lamp instead of the book): the gate is not met on 21053. Every square
  within 2 steps of the pad route is known (corridor x30-31, y8-15, and y8 east). No lamp. The only unknown
  squares near are behind closed doors.
- The lamp shows as '.' on the screen, like floor. The state's object list names it "a brass lamp" once its square
  is seen (sandbox), so a scan can find lamps with the object list.
- Near-scan (1- and 2-step forks after the kill) of the 33 known kill seeds at t<=10: no lamp within Chebyshev 3,
  and a pad within 3 only on 21053. A depth-7 BFS found no pad near 117445/121125/307174, and 99094/208718 die on
  every walk. Background scan labs/speed-5/near-bg.jsonl (nearpipe.py, restart line in NOTES) keeps looking.
- DROP, quaff, read and eat are refused under the time stop (ularn.py:392-438), and floor prompts are suppressed
  (object.py:289). So off and drop of the pad's LSD can never go under the first stop. Only the eat can move to
  the first boundary, and only if the first stp read and cast work unconfused.
- Unconfused reads coalesce hard. From kill8, 1,700 sequences (0-2 extra stays or cmle, rb anywhere, off/drop
  variants) read only sph, gen and dry. Hasted n=2 (eat at the boundary, HASTESELF odd) read mkw and cld. So
  before confusion the read is a fixed lottery per turn count, not something you can steer.
- Opening a door draws rnd(11) and costs a turn, but it sets dropflag, which suppresses the next floor prompt.
  So it cannot double as the stay that eats.
- A book prompt right after the kill is free to answer, but monsters next to you hit in the same loop top
  (90274: kill t2, dead on r, t and i). A floor potion near a book-kill (307174) was heroism: all stats 14, which
  makes the cast 75%. A confusion potion (1/41) at a free prompt would replace gold+pad+off+drop+eat.

## Leg 3
- No new record (17 stands). Angle: family P (a confusion potion before the stop). Gate NOT met.
- drinkbfs.py (fork BFS around the kill, then drink every reached potion at its prompt, rub every lamp) over
  216 kills with CL >= 9 (depth 6) and the 11 best early book/lamp kills (depth 12): 25 potions drunk, 0
  confusion. Heroism twice (1040499 at 6 steps from a t3 kill, 307174 at 3 steps from a t5 kill).
- Rates from 241 probed kills: a book or lamp reachable 35, a potion reachable 26, both 5 (2%). With confusion
  1/41 per potion, a P candidate needs about 2,000 kills, about 700k seeds, about 27 h of nearpipe (425
  seeds/min). P is a background lottery, not a play angle. nearpipe.py now probes every CL >= 9 kill.
- BFS reach in the volcano is small: 6-46 squares within 12 steps (dark mazes, monsters that kill on a step).
- New family N: the spirit naga is the only monster that can confuse you in the volcano (V-levels use
  makemonst(12): ids 47-56, so no umber hulk). Sandbox (labs/speed-5/sandbox/naga_blow.py, 400 RNG streams, CL13,
  HP 37, AC 0): one naga attack confuses you and you live 8.3%, confuses and kills 1.5%, other blow-only
  outcomes kill 50%. Only special 8 (no gold: the naga vanishes) and 14 (non-empty pack: it steals and
  teleports away) skip the blow: 6.8% with an empty pack, 16.5% with something in it.
- In play the naga's choice does not vary: on 171043 (book 1 step from a t5 kill, naga adjacent) 11,110
  sequences of up to 4 actions gave special 14 at every live attack. Offsets coalesce.
- Unconfused, with no monster moving, nothing draws at all: on 307174 the book reads `vpr` whether it is read
  at the kill prompt, after 1-4 walks or waits, or after drinking the potion. The read is fixed for the seed.
- stp sources (code): the book (V-level 1/29), the lamp genie (7/120 that V1 has a lamp), CL100, wizard mode.
  The DND store's book has arg 2: spells 0-7 only, never stp or has. No store sells a confusion potion.

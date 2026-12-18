Probes the adversarial verifier ran against rng-determinism.md. Research only: they set engine
state by hand and count draws, which is not legal in play.

Run from the repo root, e.g. `USER=agent PYTHONPATH=. python3 swarm/mechanics/experiments/rng-determinism/verifier/e4.py`

- e1: draws before the first key per class, seed n = -n, 79 quiet rests, the action-80 tick in town, confused bumps at the town edge (level 1, 29, 30)
- e2: helpers (`dl1()` = a quiet DL1 game) + aborted commands and free keys
- e3: time warp amounts and timers, altar prompt every turn and gift draws, dead throne
- e4: 600 dead-throne sits, sealed-cell bumps, remove curse, Haste Self and Time Stop clocks, the `-` key
- e5: mimic `^R`, teleport draw order, draws per spell
- e6: closed door, pit, gifts at +9, level-up draws, lamp, starting kits
- e7: free-run length of confused bumps by level
- e8: Hand of Fear and Scare Monster draws

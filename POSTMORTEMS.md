# Ladder post-mortems

One section per batch of five concurrent games (Rogue, fresh seeds), newest
last. Each game was played by a separate agent through `tools/ugame.py`
following `STRATEGY.md`; recordings are in `runs/dK/` (not committed).
Rules learned here are folded into `STRATEGY.md`.

| Difficulty | Batch | Seeds | Wins |
|---|---|---|---|
| 0 | 1 | 2001-2005 | 1 (2001) |

## Difficulty 0, batch 1 (seeds 2001-2005): 1 win

| Seed | Result | Turn | Where | CL | Cause |
|---|---|---|---|---|---|
| 2001 | **won** | 9,646 | V5, home | 19 | Lamp genie gave `per`; DL3 altars pumped a sunsword to +23 (~580k); `umatch.py` found the cure; hold made permanent with `per` for the climb; a teleport out of a held-monster corridor plug on V2 landed on V1. |
| 2002 | died | 334 | DL1 | 1 | `explore` opened a trapped door on a canned level: electric shock rnd(20) from 12 HP. |
| 2004 | died | 559 | DL3 | 1 | Teleport trap DL1 → DL3; a fizzled missile turned the queued direction key into a melee swing; a quasit finished it. |
| 2005 | died | 6,158 | V2 | 18 | 384k from the altar, V1 lairs CL7 → 18. On V2 its own explore loop ignored two `blocked` results (a sleeping invisible prince) and woke it. |
| 2003 | died | 8,115 | V2 | 19 | Sunsword +11 sold for 414k, Slayer killed a V1 prince. On V2 the script printed "You missed the demon prince" and explored again, lance wielded; dead in 2 turns with hold, healing and teleports unused. |

What changed for the next batch:
- `ugame.py` now **locks** the walking skills after any unseen-monster sign, and `cast` never sends an unasked direction. Both killers of this batch's late games are now enforced by the tool, not left to the agent's discipline.
- New `tools/ustep.py` (BFS + careful walk), `umatch.py` (canned map / cure finder), `altar_engine.py`, `lance_sweep.py`.
- STRATEGY.md: trapped doors, brass lamp, Rogue's stealth scroll, Slayer on V2+, altar-prompt keys, rust on +0 gear, the permanent-hold climb.

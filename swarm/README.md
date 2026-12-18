# The swarm

Many agents playing pyularn at once, towards two goals:

- **SPEED**: win (bring the cure home) in the fewest game turns.
- **SCORE**: win with the highest score.

What they learned is in [PLAYBOOK-SPEED.md](PLAYBOOK-SPEED.md) and
[PLAYBOOK-SCORE.md](PLAYBOOK-SCORE.md). The rules of the game, read from the
source and checked by a second agent, are in [mechanics/](mechanics/). The
best games are in [records/](records/): each is a log of keys that
`python -m pyularn.lab verify` plays again from the seed.

## How the swarm plays

Games are played in the lab (`pyularn/lab.py`), with the macros in
`pyularn/kit/`. A lab game is a named folder under `labs/` whose log of keys
is the game, so it survives the agent that plays it and the next agent can
carry on.

- **A line** is one lab game with a goal, a seed and a class. Agents play it
  in **legs**: each agent reads the playbook for the goal and the line's
  `labs/NAME/NOTES.md`, plays towards the next milestone, rewrites the notes
  and hands over.
- **A wave** is a set of lines played side by side. After a wave, a
  debriefing agent folds each line's lessons into the playbooks.

## The rules of play

1. Only keys reach the game, through the lab's tools. No wizard mode, no
   editing of the engine's state, no reading of state a player cannot see.
2. Reading the source to learn the rules is allowed.
3. **Rewinding is allowed.** The game is deterministic for a seed, so a line
   may be rewound to an earlier action and played differently, and forked to
   try two things. This is tool-assisted play: a record is one unbroken game
   from the seed, but finding it took hindsight. Each game's `meta.json`
   counts its rewinds, and a record states them.
4. A record counts only if `verify` replays it to the same outcome.

## Rulings

Questions the dossiers left to the coordinator:

- **SPEED is measured in game turns** (`turns` in the state, the game's own
  clock) at the moment of the win. **A SPEED line may not read a scroll of
  time warp**: it turns the clock back, which would make the measure
  meaningless. Haste self and time stop are allowed. The number of keys
  pressed is reported beside the turns, and breaks ties.
- **SCORE is the game's own score** at the win (`score.if_won` in the lab's
  state shows what a win would score now). Time warp is allowed there.
- **Difficulty 0** for both, started with a clean scoreboard (the lab gives
  every game its own).
- **Steering by trial is allowed**: forking a game, trying an action after
  0..k burner keys, and playing the best one (`swarm/tools/steer.py`).
  **Predicting the random stream outside the game is not**: it rebuilds
  state the player cannot see. The same goes for choosing a seed by reading
  level contents from the engine; choosing a seed by playing its opening is
  fine.
- **Sandbox experiments** that edit engine state are for learning the rules
  only, never part of a line's game.
- The id-lookup cache that `tools-api.md` asks about is now in
  `pyularn/skills.py` itself; it changes no key.

## Where things are

| Path | What |
|---|---|
| `pyularn/lab.py` | the lab: persistent, rewindable, forkable games |
| `pyularn/kit/` | macros: `act` (pack and magic), `town`, `altar`, `nav` (routes, careful walking, canned maps) |
| `swarm/tools/` | scripts the agents wrote: `steer.py` (steer a roll by trial), `lure.py` (Lucifer), `rngprobe.py` and others |
| `swarm/mechanics/` | the rules, by topic; `experiments/` holds the scripts behind them |
| `swarm/lessons/` | what each line learned, leg by leg |
| `labs/` (not in git) | the live games and each line's `NOTES.md` |

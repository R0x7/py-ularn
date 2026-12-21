# Records

Each record is a won game: `NAME.json` (how it was won, the numbers, and the
output of `verify`) and `NAME.log.jsonl.gz`, its log of keys from the seed.
To replay one in a fresh process:

```bash
mkdir -p /tmp/rec/NAME && zcat swarm/records/NAME.log.jsonl.gz > /tmp/rec/NAME/log.jsonl
USER=agent PYULARN_LAB=/tmp/rec python3 -m pyularn.lab verify NAME
```

| Record | Goal | Class, seed | Turns | Score | Keys | Replays |
|---|---|---|---|---|---|---|
| speed-4 | SPEED | Rambo, 155597545 | **2** | 85,274 | 334 | yes |
| speed-5 | SPEED | Rambo, 155597545 | **2** | 64,975 | 656 | yes |
| speed-2 | SPEED | Rambo, 21053 | 36 | 71,891 | 142 | yes |
| speed-3 | SPEED | Rambo, 21053 | 36 | 70,932 | 140 | yes |
| speed-teleport | SPEED | Rambo, 178 | 70 | 176,169 | 132 | yes |
| speed-walk | SPEED | Rogue, 446 | 178 | 47,376 | 278 | yes |
| score-2 | SCORE | Rogue, 14 | 39,923 | **115,183,302,559** | 565,942 | yes |
| score-volcano | SCORE | Rogue, 14 | 39,586 | 27,964,263,926 | 129,577 | yes |
| score-free | SCORE | Rogue, 18 | 20,391 | 14,207,115,981 | 80,742 | yes |

All at difficulty 0. "Replays" was checked by the coordinator in a separate
process, from the committed log.

## Web replays

`replays/` holds each record (but score-2 and score-volcano) as an MCP run
folder: `meta.json`, `events.jsonl` and `summary.md`, as `pyularn-mcp
--record` writes them. `pyularn.replay` turns them into web replays, and the
nightly replay publisher picks up any run folder here whose id is not yet on
https://r0x7.github.io/replays/. Each run's strategy is "swarm record NAME".
After a new record, export it again (one new folder per export, so remove
the old folder of that record first):

```bash
USER=agent python3 swarm/tools/export_runs.py swarm/records/replays NAME
rm -f swarm/records/replays/INDEX.md swarm/records/replays/ITEMS.md swarm/records/replays/items.json
```

score-2 (289,000 actions) and score-volcano (80,000) are left out: their run
folders would be about 90 MB and 25 MB.

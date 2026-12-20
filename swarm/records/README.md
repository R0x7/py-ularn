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
| speed-4 | SPEED | Rambo, 16887484 | **5** | 54,169 | kc..ljrcstpZZuuulllllllllllllllllll......dhhcstphZZhhhZhhhhZhhhhl.....................cstpj...................................cstpkkkkkkkhhhh.......................cstphhhhhhhhhhhhhhhhhhhhhjhhhjhhjjhhhnhhlhhjuh..........................tcstpZjjjjjjjZjjjZlllZhhhhhhhhhhZjjjjjjjjZllllllllllllllllllllllll..cstpllZZZbhb...................................g | yes |
| speed-5 | SPEED | Rambo, 7570577 | 6 | 65,173 | yyyychicmlehrcstpZZZZZZZZjjnlllu.............jhhcstphhhhhhhhZhhhhhhhhhhhhhhZhhhZhZhhhhhhhhhhhZlllllllllllkkkkkk..................cstpkkkkk.............................................cstpkkkZZjjjjj........................................cstpjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjZykkkkkk.............................tcstphZhhhZjZkZZlZjjjjjjjjjjjjjjjjZhhb..................g | yes |
| speed-2 | SPEED | Rambo, 21053 | 36 | 71,891 | 142 | yes |
| speed-3 | SPEED | Rambo, 21053 | 36 | 70,932 | 140 | yes |
| speed-teleport | SPEED | Rambo, 178 | 70 | 176,169 | 132 | yes |
| speed-walk | SPEED | Rogue, 446 | 178 | 47,376 | 278 | yes |
| score-2 | SCORE | Rogue, 14 | 39,923 | **115,183,302,559** | 565,942 | yes |
| score-volcano | SCORE | Rogue, 14 | 39,586 | 27,964,263,926 | 129,577 | yes |
| score-free | SCORE | Rogue, 18 | 20,391 | 14,207,115,981 | 80,742 | yes |

All at difficulty 0. "Replays" was checked by the coordinator in a separate
process, from the committed log.

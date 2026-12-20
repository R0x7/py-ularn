import os, sys, tempfile, json
os.environ["PYULARN_LAB"] = tempfile.mkdtemp(prefix="z5-")
sys.path.insert(0, "/home/user/py-ularn")
from swarm.tools.forklab import ForkLab
f = ForkLab("p", seed=10655512, character_class="rambo")
base = "kchh\x1bh\x1bh\x1bb\x1bjrcstp"
for n in range(0, 10):
    r = f.trials([base + "Z"*n], "state")[0]
    s = r.get("state") or {}
    print(n, s.get("dungeon_level"), s.get("position"), s.get("turns"), (s.get("effect_turns") or {}).get("Time Stop"), s.get("stats",{}).get("hp"))
r = f.trials([base + "Z"*5], "state")[0]
print("\n".join((r.get("screen") or "").split("\n")[:18]))

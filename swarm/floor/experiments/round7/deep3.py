"""deep3.py SEED KILLKEYS CMAX: N11 burner kinds at full depth (every KINDS combo up to CMAX) from a t2 read
with the book under you; distinct reads per c; any stp read -> tree() to a stop by turn 5."""
import sys, os, json, itertools, tempfile, time
sys.argv = [sys.argv[0]] + sys.argv[1:] ; seed, kk, cmax = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
sys.argv = [sys.argv[0], "0", "0", "4", "6"]
sys.path.insert(0, "/home/user/py-ularn/labs/speed-5/scripts")
import fastpipe, bookpipe
from swarm.tools.forklab import ForkLab
os.environ["PYULARN_LAB"] = tempfile.mkdtemp(prefix="d3-")
f = ForkLab("d3", seed=seed, character_class="rambo", jobs=1); f.keys(kk)
t0 = time.time()
for c in range(0, cmax + 1):
    tests = ["r" if c == 0 else "i" + "".join(x + "i" for x in cb)[:-1] + "r" for cb in itertools.product(fastpipe.KINDS, repeat=c)]
    seen = {}
    for k, r in zip(tests, f.trials(tests, "state")):
        s = bookpipe.st_of(r); st = s.get("stats") or {}
        if st.get("hp", 0) <= 0 or (s.get("turns") or 99) > 5: continue
        new = sorted(set(q[:3] for q in s.get("known_spells", [])) - {"mle"})
        sp = ",".join(new) or "-"; seen.setdefault(sp, [0, k, s.get("turns"), st.get("hp")])[0] += 1
        if "stp" in new and seen[sp][0] == 1:
            print("STP", k, s.get("turns"), st.get("hp"), fastpipe.tree(f, r["keys"], s.get("turns"), 5), flush=True)
    print(seed, "c", c, len(tests), {a: v for a, v in seen.items()}, round(time.time() - t0), flush=True)

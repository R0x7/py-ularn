"""burnread.py SEED KILLKEYS [KMAX=6] [CMAX=4]: kill on/next to a book prompt; ignore it, c in-place cmle burners
(the prompt returns each loop top: answer i), read at the c-th later prompt, then casts.  Prints spell per c, stops."""
import sys, os, tempfile
sys.path.insert(0, "/home/user/py-ularn"); os.environ.setdefault("USER", "agent")
os.environ["PYULARN_LAB"] = tempfile.mkdtemp(prefix="br-")
from swarm.tools.forklab import ForkLab
seed, kk = int(sys.argv[1]), sys.argv[2].replace("E", "\x1b")
KMAX = int(sys.argv[3]) if len(sys.argv) > 3 else 6
CMAX = int(sys.argv[4]) if len(sys.argv) > 4 else 4
f = ForkLab("b", seed=seed, character_class="rambo", jobs=4); f.keys(kk)
def st(r):
    t = r.get("state") or {}; return t.get("state", t)
seqs = ["r"] + ["i" + ("cmlehi" * c)[:-1] + "r" for c in range(1, KMAX + 1)]
for c, r in enumerate(f.trials(seqs, "state")):
    s = st(r); sp = [q[:3] for q in s.get("known_spells", [])]
    line = [c, sp[-1] if sp else None, s.get("turns"), (s.get("stats") or {}).get("hp")]
    if sp and sp[-1] == "stp":
        cs = [r["keys"] + "cstp" * n for n in range(1, CMAX + 1)]
        for q in f.trials(cs, "brief"):
            b = q.get("brief") or {}
            if "Time Stop" in (b.get("effects") or []): line.append(("STOP", b.get("turn"), b.get("hp"), b.get("sp"))); break
    print(*line, flush=True)

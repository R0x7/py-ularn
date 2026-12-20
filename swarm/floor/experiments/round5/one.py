"""one.py SEED KEYS: every one-turn action X at the current state, then (answer any prompt with i/E) cstp: stop turn?"""
import sys, os, tempfile
sys.path.insert(0, "/home/user/py-ularn"); os.environ.setdefault("USER", "agent")
os.environ["PYULARN_LAB"] = tempfile.mkdtemp(prefix="bo-")
from swarm.tools.forklab import ForkLab
seed, kk = int(sys.argv[1]), sys.argv[2].replace("E", "\x1b")
f = ForkLab("o", seed=seed, character_class="rambo", jobs=4); f.keys(kk)
b0 = f.brief(); print("base", b0.get("turn"), b0.get("hp"), b0.get("x"), b0.get("y"), b0.get("monsters"))
D = "hjklyubn"
X = list(D) + ["cmle" + d for d in D] + [".", "s", "cstp", "Z"] + ["cmle" + d + "\x1b" for d in ""]
X = [x for x in X]
res = f.trials(X, "state")
nxt = []
for x, r in zip(X, res):
    s = (r.get("state") or {}); s = s.get("state", s)
    inp = (s.get("input") or {}).get("kind")
    pre = x + ("i" if inp == "prompt" else "")
    nxt += [pre + "cstp", pre + "\x1bcstp"]
for r in f.trials(nxt, "brief"):
    q = r.get("brief") or {}
    tag = "STOP" if "Time Stop" in (q.get("effects") or []) else ""
    print(tag, repr(r["keys"]), r.get("over"), q.get("turn"), q.get("hp"), (q.get("messages") or [])[-1:])

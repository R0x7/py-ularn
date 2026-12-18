"""FLOOR.md S1-S3: seed 21053, Rambo.  Plays keys only (a fork lab in a scratch dir, never labs/).

  USER=agent PYTHONPATH=. python3 swarm/floor/experiments/synthesis/acid_stop_21053.py [scratch_dir]

S1: after the t8 kill, waits do not change what the book teaches; each cmle burner (1 turn, 1 SP) gives one new draw.
S2: acid from the V1 pad -> confused; free wall bumps steer the read (stp) and the cast: Time Stop running at t17.
S3: under that stop, two steered Zs reach V5 at t17.
"""
import os, re, sys, tempfile
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..")
sys.path.insert(0, ROOT)
os.environ["PYULARN_LAB"] = sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(prefix="floor-syn-")
from swarm.tools.forklab import ForkLab

f = ForkLab("syn21053", seed=21053, character_class="rambo")
f.keys("uukkkkc.u")
b = f.brief(); assert (b["turn"], b["xl"]) == (8, 13), b
print("S1 from the t8 kill (keys, turn, spell taught by the book):")
ks = ["jr", ".jr", "..jr", "ji.r", "cmlejr", ".cmlejr", "cmle.jr"]
for k, r in zip(ks, f.trials(ks)):
    m = " | ".join(r["brief"].get("messages") or [])
    print("  %-10r t%s %s" % (k, r["brief"]["turn"], re.findall(r'Spell "(\w+)"', m)[-1:]))
# S2: book taken t9, gold t10, pad t12 (buy acid), off t13, drop t14, stay t15 + eat, 3 bumps (2nd moves: t16), read, 1 bump, cast
for k in ["jt", "ukk", "cb\x1b", "j", "dc", ".", "e", "nnn", "rb", "n", "cstp"]:
    f.keys(k)
s = f.state()
print("S2", s["turns"], s["dungeon_level"], s["effect_turns"], "SP", s["stats"].get("spells"))
assert s["turns"] == 17 and "Time Stop" in s["effect_turns"]
f.keys("Z"); f.keys("nnZ")
s = f.state()
print("S3", s["turns"], s["dungeon_level"], s["position"], s["effect_turns"])
assert s["turns"] == 17 and s["dungeon_level"] == "V5"
print("monsters seen:", [(m["name"], m["distance"]) for m in s["monsters"][:5]])

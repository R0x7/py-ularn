#!/usr/bin/env python3
"""RNG probe for pyularn: how many random numbers does each key consume?

RESEARCH ONLY.  This counts calls of header.rand() and reads player.gtime, which
a player cannot see: use it on throw-away headless games to learn the rules,
never on a record line (there, fork the lab game and look at the screen instead).

  python3 swarm/tools/rngprobe.py keys --seed 42 [--class e] [--difficulty 0]
        [--setup 'KEYS'] 'TEST1' ['TEST2' ...]
      A fresh game per TEST: feed SETUP, then TEST one key at a time, and print
      for each key the draws it consumed, the game turns it took and the last
      message line.  Keys are written as for the lab: 'pm50<enter>', '<esc>',
      '<c-r>' (redraw), '<space>'.
      With --log LABDIR/log.jsonl [--at N] the seed, class, difficulty and the
      setup keys (the first N actions, default all) come from a lab game's log,
      and --setup is fed after them.
  python3 swarm/tools/rngprobe.py det --seed 42 [--class e] --keys 'KEYS' | --log FILE
      Play KEYS (or a lab log) in 4 fresh processes that differ in USER, PYULARN_HOME,
      PYTHONHASHSEED and start time, and compare a digest of screen + RNG state.
  python3 swarm/tools/rngprobe.py start --seed 42
      Draws consumed before the first command, per class and difficulty, and
      whether the town comes out the same.
  python3 swarm/tools/rngprobe.py test       self-check

See swarm/mechanics/rng-determinism.md for what the numbers mean.
"""
import argparse
import hashlib
import os
import subprocess
import sys
import tempfile

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, ROOT)
os.environ.setdefault("USER", "agent")


class Probe:
    """A headless game whose RNG draws are counted."""

    def __init__(self, seed, cls="e", difficulty=0, setup="", raw=()):
        from pyularn import header
        from tests.harness import HeadlessGame

        self.header = header
        self.draws = 0
        self.values = []            # (kind is unknown here) raw 31-bit values drawn
        if not hasattr(header, "_probe_orig_rand"):
            header._probe_orig_rand = header.rand
        orig = header._probe_orig_rand

        def rand():
            self.draws += 1
            v = orig()
            self.values.append(v)
            return v

        header.rand = rand          # rnd()/rund() look rand up in header at call time
        self.game = HeadlessGame(seed=seed, argv=["ularn", "-d", str(difficulty)])
        self.game.send(cls)         # "So, what are ya?"
        self.game.send("\r")        # welcome page
        self.start_draws = self.draws
        for k in raw:               # keys of a lab log, already parsed
            self.game.send([k])
        if setup:
            self.feed(setup)

    def turn(self):
        from pyularn import player
        return player.gtime

    def feed(self, text):
        from pyularn.mcp_server import parse_keys
        for k in parse_keys(text):
            self.game.send([k])

    def step(self, key):
        """Feed one key; return (draws, turns, last message line)."""
        d, t = self.draws, self.turn()
        self.game.send([key])
        lines = [ln.strip() for ln in self.game.screen.split("\n")[19:24] if ln.strip()]
        return self.draws - d, self.turn() - t, lines[-1] if lines else ""

    def digest(self):
        h = hashlib.sha256()
        h.update(self.game.screen.encode())
        h.update(repr(self.header.RNG.getstate()).encode())
        h.update(str((self.draws, self.turn())).encode())
        return h.hexdigest()[:16]

    def close(self):
        self.game.close()


def label(k):
    return {"\r": "<enter>", "\033": "<esc>", " ": "<space>"}.get(
        k, "<c-%s>" % chr(ord(k) + 96) if len(k) == 1 and ord(k) < 27 else k)


def load_log(a):
    """Take seed, class, difficulty and setup keys from a lab log."""
    import json
    from pyularn.mcp_server import CLASSES
    with open(a.log, encoding="utf-8") as f:
        lines = [json.loads(ln) for ln in f if ln.strip()]
    head = lines[0]["new_game"]
    a.seed, a.difficulty = head["seed"], head.get("difficulty") or 0
    cls = str(head.get("character_class") or "e").lower()
    a.cls = CLASSES.get(cls, cls)
    entries = lines[1:] if a.at is None else lines[1:1 + a.at]
    return [k for e in entries for k in e["keys"]]


def cmd_keys(a):
    from pyularn.mcp_server import parse_keys
    raw = load_log(a) if a.log else ()
    for test in a.tests:
        p = Probe(a.seed, a.cls, a.difficulty, a.setup, raw)
        print("== %r after setup %r (draws so far %d, turn %d)" % (test, a.setup, p.draws, p.turn()))
        total_d = total_t = 0
        for k in parse_keys(test):
            d, t, msg = p.step(k)
            total_d += d
            total_t += t
            print("  %-8s draws %3d  turns %d  | %s" % (label(k), d, t, msg[:70]))
        print("  total: %d draws, %d turns" % (total_d, total_t))
        p.close()


def cmd_start(a):
    for diff in (0, 3):
        for cls in "abcdefgh":
            p = Probe(a.seed, cls, diff)
            town = hashlib.sha256("\n".join(p.game.screen.split("\n")[:17]).encode()).hexdigest()[:8]
            print("difficulty %d class %s: %2d draws before the first command, town %s"
                  % (diff, cls, p.start_draws, town))
            p.close()


def cmd_det(a):
    if a.child:
        raw = load_log(a) if a.log else ()
        p = Probe(a.seed, a.cls, a.difficulty, a.keys, raw)
        print(p.digest())
        p.close()
        return 0
    out = []
    for i, (user, hashseed) in enumerate((("agent", "0"), ("someone-else", "1"),
                                          ("agent", "12345"), ("x", "random"))):
        env = dict(os.environ, USER=user, PYTHONHASHSEED=hashseed,
                   PYULARN_HOME=tempfile.mkdtemp(prefix="rngprobe-"))
        r = subprocess.run([sys.executable, os.path.abspath(__file__), "det", "--child",
                            "--seed", str(a.seed), "--class", a.cls,
                            "--difficulty", str(a.difficulty), "--keys", a.keys]
                           + (["--log", a.log] if a.log else [])
                           + (["--at", str(a.at)] if a.at is not None else []),
                           env=env, capture_output=True, text=True)
        out.append(r.stdout.strip() or r.stderr.strip()[-300:])
        print("USER=%-13s PYTHONHASHSEED=%-6s -> %s" % (user, hashseed, out[-1]))
    same = len(set(out)) == 1
    print("DETERMINISTIC" if same else "DIFFERENT")
    return 0 if same else 1


def cmd_test(a):
    p = Probe(42)
    assert p.start_draws == 18, p.start_draws           # rogue: 2 (position) + 8 town objects x 2
    assert p.step(".")[:2] == (0, 1)                    # a quiet rest: no draw, one turn
    assert p.step("i")[:2] == (0, 0)                    # inventory: no draw, no turn
    d1 = p.digest()
    p.close()
    q = Probe(42, setup=".i")
    assert q.digest() == d1
    q.close()
    print("ok")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("op", choices=["keys", "det", "start", "test"])
    ap.add_argument("tests", nargs="*")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--class", dest="cls", default="e")
    ap.add_argument("--difficulty", type=int, default=0)
    ap.add_argument("--setup", default="")
    ap.add_argument("--keys", default="")
    ap.add_argument("--log", help="a lab game's log.jsonl to take the setup from")
    ap.add_argument("--at", type=int, help="with --log: only its first N actions")
    ap.add_argument("--child", action="store_true", help=argparse.SUPPRESS)
    a = ap.parse_args()
    return {"keys": cmd_keys, "det": cmd_det, "start": cmd_start, "test": cmd_test}[a.op](a)


if __name__ == "__main__":
    sys.exit(main())

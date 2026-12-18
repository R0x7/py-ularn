"""Trials by fork: try key sequences on copies of a live lab game in milliseconds.

steer.py replays the whole key log for every trial, so a trial costs as much as the
game is long.  Here the game lives in this process (pyularn.lab.Local) and a trial is
an os.fork() of it: the child plays the trial keys, reports what the lab would show
(brief, screen or state) and exits; the parent game never sees those keys.  Legal
play for the same reason steer.py is: keys in, what the player sees out, and the
keys you choose are then sent to the real game through the lab, which logs them.
A trial costs 5-20 ms whatever the length of the game, 4 at a time on 4 cores.

    from swarm.tools.forklab import ForkLab
    f = ForkLab("score-free")              # the game must have no daemon running
    rs = f.trials(["s", "h" * 3 + "s"])    # -> one report per key string
    f.keys("hhhs")                          # play it for real (logged)

    f.trials(list_of_key_strings, view="brief"|"screen"|"state")
        report: {"keys", "over" (the game ended during the trial), "brief" (as the
        lab's: turn lvl x y hp xl exp gold level effects input messages monsters...),
        "screen" (24 rows, view "screen" or "state"), "state" (view "state"),
        "error" (the child died without a report)}
    f.search(burn, then, want, most=40, avoid=None, view="brief")
        steer.py's search: the first k in 0..most for which the messages (plus a status
        line) after burn*k + then match the regex `want` and not `avoid` -> (k, report)
        or (None, None)
    f.keys(keys, stop_when_hurt=False), f.call(tool, **args), f.brief(), f.state(),
    f.screen(), f.mark(name), f.rewind(to): the lab's own, on the real game.

One ForkLab per process.  Stop the game's daemon first (python -m pyularn.lab stop
NAME): two processes writing one log would corrupt it.  Self-check:
    USER=agent PYTHONPATH=. python3 swarm/tools/forklab.py test
"""
import collections
import json
import os
import re
import sys
import threading
import warnings

warnings.filterwarnings("ignore", message=".*multi-threaded.*fork.*")

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, ROOT)
os.environ.setdefault("USER", "agent")

_SENTINEL = "\x00FORK"


class ForkLab:
    def __init__(self, name, seed=None, character_class="rogue", difficulty=0, jobs=4):
        from pyularn.lab import Local
        self.local = Local(name, seed, character_class, difficulty)
        self.lab = self.local.lab
        self.jobs = jobs
        self._term = None
        self._batch = None        # [(keys, write_fd)] for the game thread to fork
        self._forked = threading.Event()
        self._child = None        # in a child: (deque of keys, write_fd, view)

    # ------------------------------------------------------------ the real game
    def keys(self, keys, stop_when_hurt=False):
        return self.local.keys(keys, stop_when_hurt)

    def call(self, tool, **args):
        return self.local.call(tool, **args)

    def brief(self):
        return self.local.brief()

    def state(self):
        return self.local.state()

    def screen(self):
        return self.local.screen()

    def mark(self, name):
        return self.local.mark(name)

    def rewind(self, to):
        return self.local.rewind(to)

    # ------------------------------------------------------------ trials
    def _patch(self):
        from pyularn import mcp_server as ms
        term = ms.SESSION.term
        if term is self._term:
            return term
        self._term = term             # a rewind or new game makes a new terminal
        cls = type(term)
        me = self

        def emit():
            if me._child is not None and term._finished:
                me._report(me._child[1], me._child[2], True)
            return cls._emit_frame(term)

        # The game thread may already be blocked inside getkey, so the hook is the
        # key queue itself: its popleft runs on the game thread with term._cond held.
        with term._cond:
            term._queue = _Queue(term._queue, me, term)
            term._emit_frame = emit
        return term

    def _report(self, fd, view, over):
        """In a child: write what the lab would show, and end the child."""
        try:
            from pyularn import mcp_server as ms
            out = {"over": over}
            if view == "state":
                out["state"] = ms.SESSION.state()
            if view in ("screen", "state"):
                out["screen"] = ms.SESSION.screen()
            out["brief"] = self.lab.brief()
            data = json.dumps(out).encode()
        except BaseException as e:   # the report must never fall back into the game
            data = json.dumps({"over": over, "error": repr(e)}).encode()
        while data:
            data = data[os.write(fd, data):]
        os._exit(0)

    def trials(self, key_strings, view="brief"):
        from pyularn import mcp_server as ms
        term = self._patch()
        if term.finished or not term.is_waiting():
            raise RuntimeError("the game is over or busy")
        out = []
        for i in range(0, len(key_strings), self.jobs):
            chunk = key_strings[i:i + self.jobs]
            pipes = [os.pipe() for _ in chunk]
            batch = []
            for ks, (r, w) in zip(chunk, pipes):
                keys = ["\r" if (k == "\n" and term.translate_newline) else k
                        for k in ms.parse_keys(ks)]
                batch.append((keys, w, view))
            self._batch = batch
            self._forked.clear()
            type(term).feed(term, [_SENTINEL])    # not the lab's recording feed
            self._forked.wait()
            term.wait_for_input(15)
            for r, w in pipes:
                os.close(w)
            for ks, (r, w) in zip(chunk, pipes):
                data = b""
                while True:
                    part = os.read(r, 1 << 16)
                    if not part:
                        break
                    data += part
                os.close(r)
                rep = json.loads(data) if data else {"over": True, "error": "no report"}
                rep["keys"] = ks
                out.append(rep)
            for pid in self._pids:
                os.waitpid(pid, 0)
        return out

    def search(self, burn, then, want, most=40, avoid=None, view="brief"):
        want_re, avoid_re = re.compile(want), re.compile(avoid) if avoid else None
        for i in range(0, most + 1, self.jobs):
            ks = list(range(i, min(i + self.jobs, most + 1)))
            for k, r in zip(ks, self.trials([burn * k + then for k in ks], view)):
                text = text_of(r)
                if want_re.search(text) and not (avoid_re and avoid_re.search(text)):
                    return k, r
        return None, None


class _Queue(collections.deque):
    """The terminal's key queue; a sentinel key makes the game thread fork the trials."""

    def __init__(self, items, owner, term):
        super().__init__(items)
        self.owner, self.term, self.reporting = owner, term, False

    def __len__(self):
        if self.owner._child is not None:
            return 0 if self.reporting else 1
        return super().__len__()

    def __bool__(self):
        return len(self) > 0

    def popleft(self):
        me, term = self.owner, self.term
        while True:
            if me._child is not None:
                keys, fd, view = me._child
                if keys:
                    return keys.popleft()
                self.reporting = True
                term._cond.release()             # a plain lock, and the report reads it
                me._report(fd, view, False)      # ends the child
            if not super().__len__():
                if term._closed:
                    from pyularn.term_virtual import TerminalClosed
                    raise TerminalClosed()
                term._cond.wait()
                continue
            key = super().popleft()
            if key != _SENTINEL:
                return key
            with term._lock:                     # no other thread holds it over the fork
                pids = []
                for keys, fd, view in me._batch:
                    pid = os.fork()
                    if pid == 0:
                        me._child = (collections.deque(keys), fd, view)
                        break
                    pids.append(pid)
                else:
                    me._pids = pids
                    me._forked.set()


def text_of(r):
    """The messages of a report plus a status line, for a regex."""
    b = r.get("brief") or {}
    return "\n".join(list(b.get("messages") or []) + [
        "lvl=%s level=%s hp=%s xl=%s exp=%s gold=%s turn=%s x=%s y=%s over=%s" % (
            b.get("lvl"), b.get("level"), b.get("hp"), b.get("xl"), b.get("exp"),
            b.get("gold"), b.get("turn"), b.get("x"), b.get("y"), r.get("over"))])


def _test():
    import shutil
    import tempfile
    import time
    tmp = tempfile.mkdtemp(prefix="forklab-")
    os.environ["PYULARN_LAB"] = tmp
    f = ForkLab("t", seed=42)
    b0 = f.brief()
    t0 = time.time()
    rs = f.trials(["l", "h", "hh", "j", "k", "..", "cmlel", "rc"])
    dt = (time.time() - t0) / 8
    assert f.brief() == b0, "a trial leaked into the real game"
    assert len(rs) == 8 and not any(r.get("error") for r in rs), rs
    turns = [r["brief"]["turn"] - b0["turn"] for r in rs]
    assert turns[5] == 2, turns
    # a trial shows what the real game then does with the same keys
    real = f.keys("..")["brief"]
    assert real == rs[5]["brief"], (real, rs[5]["brief"])
    # and after a rewind (a new terminal) trials still work
    f.rewind(0)
    assert f.trials(["."])[0]["brief"]["turn"] == b0["turn"] + 1
    k, r = f.search("", ".", r"turn=%d" % (b0["turn"] + 1), most=3)
    assert k == 0, k
    shutil.rmtree(tmp, ignore_errors=True)
    print("forklab ok: %.1f ms a trial" % (dt * 1000))


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        _test()
    else:
        print(__doc__)

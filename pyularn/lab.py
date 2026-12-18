"""A lab for tool-assisted play: named games that outlive the process that
plays them, can be rewound to any earlier action, and can be forked.

A game is a folder, ``LAB_DIR/NAME/``, holding ``log.jsonl``: the new_game
arguments, then one line per action with the keys it fed to the game.  The
game is deterministic for a seed, so the log *is* the game: a daemon per
game keeps it live in memory, and whenever the daemon is gone (or a rewind
is asked for) the keys are fed again from the start, at several thousand
keys a second.  Only keys ever reach the game, as with the MCP server; the
tools are the MCP server's own handlers.

    python -m pyularn.lab new NAME --seed 42 --class rogue --difficulty 0
    python -m pyularn.lab call NAME explore until=stairs
    python -m pyularn.lab keys NAME 'pm50<enter>'
    python -m pyularn.lab brief|state|screen|log NAME
    python -m pyularn.lab mark NAME before-altar
    python -m pyularn.lab rewind NAME before-altar      # or an action number
    python -m pyularn.lab fork NAME OTHER [--at N]      # a second game from the first N actions
    python -m pyularn.lab verify NAME                   # replay in a fresh process, print the outcome
    python -m pyularn.lab stop NAME

From Python (what a script that plays should use)::

    from pyularn.lab import Game
    g = Game("speed-42")                 # starts or finds the daemon
    r = g.call("explore", until="stairs")   # {"n", "report", "note", "brief", "error"}
    g.keys("pm50<enter>"); g.state(); g.mark("x"); g.rewind("x")

LAB_DIR is ``$PYULARN_LAB`` or ``./labs``.  ``meta.json`` counts the
rewinds, so a result says how much hindsight it took.
"""

import argparse
import json
import os
import shutil
import socket
import subprocess
import sys
import time
import traceback

PLAY_TOOLS = ("send_keys", "move", "explore", "travel_to", "pick_up", "take_stairs",
              "fight", "flee", "rest", "buy")
READ_TOOLS = ("get_screen", "get_state", "key_reference")
PLAYER_NAME = "Agent"


def lab_dir(name):
    return os.path.join(os.path.abspath(os.environ.get("PYULARN_LAB", "labs")), name)


def _read_log(path):
    with open(path, encoding="utf-8") as f:
        lines = [json.loads(line) for line in f if line.strip()]
    return lines[0], lines[1:]


def _write_log(path, head, entries):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        for item in [head] + entries:
            f.write(json.dumps(item, separators=(",", ":")) + "\n")
    os.replace(tmp, path)


class LabError(Exception):
    pass


# ====================================================================== daemon

class Lab:
    """The game of one folder, live in this process."""

    def __init__(self, folder):
        self.dir = folder
        self.log_path = os.path.join(folder, "log.jsonl")
        self.meta_path = os.path.join(folder, "meta.json")
        self.head, self.entries = _read_log(self.log_path)
        self.meta = {"rewinds": 0, "discarded_actions": 0, "marks": {}}
        if os.path.exists(self.meta_path):
            with open(self.meta_path, encoding="utf-8") as f:
                self.meta.update(json.load(f))
        self.fed = []
        self.replay_note = self.replay()

    def save_meta(self):
        with open(self.meta_path, "w", encoding="utf-8") as f:
            json.dump(self.meta, f, indent=1)

    def replay(self):
        """Start the game again and feed it every logged key."""
        from . import mcp_server as ms
        from .recorder import compact_state

        home = os.path.join(self.dir, "home")   # its own scoreboard: no forced difficulty
        shutil.rmtree(home, ignore_errors=True)
        os.makedirs(home)
        os.environ["PYULARN_HOME"] = home
        os.environ["USER"] = PLAYER_NAME
        ms.SESSION.record_dir = ms.SESSION.watch = None
        ms.tool_new_game(dict(self.head["new_game"]))
        term = ms.SESSION.term
        feed = term.feed

        def recording_feed(keys):
            self.fed.extend(keys)
            return feed(keys)

        term.feed = recording_feed
        for e in self.entries:
            if term.finished:
                break
            feed(e["keys"])
            term.wait_for_input(120)
        self.fed = []
        if self.entries:
            want, got = self.entries[-1]["s"], compact_state(ms.SESSION.state())
            if want != got:
                return "REPLAY MISMATCH after %d actions: logged %s, replayed %s" % (
                    len(self.entries), want, got)
        return None

    def brief(self):
        from . import mcp_server as ms
        from .recorder import compact_state

        st = ms.SESSION.state()
        b = compact_state(st)
        stats = st["stats"]
        b.update(level=st["dungeon_level"], ac=stats["ac"], wc=stats["wc"], bank=stats["bank"],
                 mobuls_left=st["time"]["mobuls_left"], effects=st["effects"],
                 input=st["input"], messages=st["messages"], monsters=st["monsters"][:6])
        if st.get("attacked_by"):
            b["attacked_by"] = st["attacked_by"]
        if "outcome" in st:
            b["outcome"] = st["outcome"]
        return b

    def call(self, name, args):
        from . import mcp_server as ms
        from .recorder import compact_state

        if name not in PLAY_TOOLS + READ_TOOLS:
            raise LabError("the lab plays with: " + ", ".join(PLAY_TOOLS + READ_TOOLS))
        tool = ms.TOOLS_BY_NAME[name]
        self.fed = []
        error = False
        try:
            ms._check_args(tool, args)
            text = tool["handler"](args)
        except ms.ToolError as e:
            text, error = str(e), True
        except Exception:
            text, error = "Tool failed:\n" + traceback.format_exc(), True
        if self.fed:   # even a call that failed may have pressed keys first
            entry = {"tool": name, "args": {k: v for k, v in args.items() if k != "thought"},
                     "keys": self.fed, "s": compact_state(ms.SESSION.state())}
            self.entries.append(entry)
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(entry, separators=(",", ":")) + "\n")
            self.fed = []
        out = {"n": len(self.entries), "error": error}
        if name in READ_TOOLS:
            out["text"] = text
            return out
        head = text.split("\n\nStatus: ")[0] if "Status: " in text else text
        if head.startswith("Skill result:\n"):
            try:
                out["report"] = json.loads(head[len("Skill result:\n"):])
            except ValueError:
                out["note"] = head
        elif not head.startswith("Status: "):
            out["note"] = head
        out["brief"] = self.brief()
        return out

    def rewind(self, to):
        n = self.meta["marks"].get(str(to), to)
        if isinstance(n, str) and n.lstrip("-").isdigit():
            n = int(n)
        if not isinstance(n, int):
            raise LabError("no mark %r; marks: %s" % (to, self.meta["marks"]))
        if n < 0:
            n += len(self.entries)
        if not 0 <= n <= len(self.entries):
            raise LabError("this game has %d actions" % len(self.entries))
        self.meta["rewinds"] += 1
        self.meta["discarded_actions"] += len(self.entries) - n
        self.meta["marks"] = {k: v for k, v in self.meta["marks"].items() if v <= n}
        self.entries = self.entries[:n]
        _write_log(self.log_path, self.head, self.entries)
        self.save_meta()
        note = self.replay()
        return {"n": n, "note": note, "brief": self.brief()}

    def handle(self, req):
        from . import mcp_server as ms, scores

        op = req.get("op")
        if op == "call":
            return self.call(req["tool"], req.get("args") or {})
        if op == "brief":
            return {"n": len(self.entries), "brief": self.brief(), "note": self.replay_note}
        if op == "state":
            st = ms.SESSION.state()
            st["score"] = {"now": scores.calc_score(0), "if_won": scores.calc_score(1)}
            return {"n": len(self.entries), "state": st, "meta": self.meta}
        if op == "screen":
            return {"n": len(self.entries), "text": ms.SESSION.screen()}
        if op == "mark":
            self.meta["marks"][req["name"]] = len(self.entries)
            self.save_meta()
            return {"n": len(self.entries), "marks": self.meta["marks"]}
        if op == "rewind":
            return self.rewind(req["to"])
        if op == "log":
            return {"n": len(self.entries), "meta": self.meta, "head": self.head,
                    "entries": [{"n": i + 1, "tool": e["tool"], "args": e["args"], "s": e["s"]}
                                for i, e in enumerate(self.entries)][-int(req.get("last", 30)):]}
        raise LabError("unknown op %r" % op)


def serve(folder):
    sock_path = os.path.join(folder, "sock")
    if os.path.exists(sock_path):
        os.unlink(sock_path)
    lab = Lab(folder)
    srv = socket.socket(socket.AF_UNIX)
    srv.bind(sock_path)
    srv.listen(8)
    while True:
        conn, _ = srv.accept()
        with conn, conn.makefile("rw", encoding="utf-8") as f:
            line = f.readline()
            if not line:
                continue
            req = json.loads(line)
            if req.get("op") == "stop":
                f.write("{}\n")
                break
            try:
                reply = lab.handle(req)
            except LabError as e:
                reply = {"lab_error": str(e)}
            except Exception:
                reply = {"lab_error": traceback.format_exc()}
            f.write(json.dumps(reply) + "\n")
    os.unlink(sock_path)


# ====================================================================== client

class _Api:
    """What a playing script calls; `request` is the transport."""

    def call(self, tool, **args):
        return self.request(op="call", tool=tool, args=args)

    def keys(self, keys, stop_when_hurt=True):
        return self.call("send_keys", keys=keys, stop_when_hurt=stop_when_hurt)

    def brief(self):
        return self.request(op="brief")["brief"]

    def state(self):
        return self.request(op="state")["state"]

    def screen(self):
        return self.request(op="screen")["text"]

    def mark(self, name):
        return self.request(op="mark", name=name)

    def rewind(self, to):
        return self.request(op="rewind", to=to)

    def log(self, last=30):
        return self.request(op="log", last=last)


class Local(_Api):
    """A lab game in this process, with no daemon: for tests and one-shot
    scripts.  One per process, as the engine keeps its state in globals."""

    def __init__(self, name, seed=None, character_class="rogue", difficulty=0):
        folder = lab_dir(name)
        if seed is not None and not os.path.exists(os.path.join(folder, "log.jsonl")):
            os.makedirs(folder, exist_ok=True)
            _write_log(os.path.join(folder, "log.jsonl"),
                       {"new_game": {"seed": seed, "character_class": character_class,
                                     "difficulty": difficulty}}, [])
        self.lab = Lab(folder)

    def request(self, **req):
        return self.lab.handle(req)


class Game(_Api):
    """A named lab game.  Starts its daemon when none is running."""

    def __init__(self, name):
        self.name = name
        self.dir = lab_dir(name)
        self.sock = os.path.join(self.dir, "sock")
        if not os.path.exists(os.path.join(self.dir, "log.jsonl")):
            raise LabError("no game %r in %s; start one with new()" % (name, os.path.dirname(self.dir)))

    @classmethod
    def new(cls, name, seed, character_class="rogue", difficulty=0):
        folder = lab_dir(name)
        if os.path.exists(os.path.join(folder, "log.jsonl")):
            raise LabError("game %r already exists" % name)
        os.makedirs(folder, exist_ok=True)
        _write_log(os.path.join(folder, "log.jsonl"),
                   {"new_game": {"seed": seed, "character_class": character_class,
                                 "difficulty": difficulty}}, [])
        return cls(name)

    def fork(self, other, at=None):
        """A new game made of this one's first `at` actions (default: all)."""
        folder = lab_dir(other)
        if os.path.exists(os.path.join(folder, "log.jsonl")):
            raise LabError("game %r already exists" % other)
        head, entries = _read_log(os.path.join(self.dir, "log.jsonl"))
        os.makedirs(folder, exist_ok=True)
        n = len(entries) if at is None else at
        _write_log(os.path.join(folder, "log.jsonl"), head, entries[:n])
        meta = os.path.join(self.dir, "meta.json")
        if os.path.exists(meta):   # the hindsight a game cost goes with its forks
            with open(meta, encoding="utf-8") as f:
                m = json.load(f)
            m["marks"] = {k: v for k, v in m["marks"].items() if v <= n}
            with open(os.path.join(folder, "meta.json"), "w", encoding="utf-8") as f:
                json.dump(m, f, indent=1)
        return Game(other)

    def _connect(self):
        s = socket.socket(socket.AF_UNIX)
        try:
            s.connect(self.sock)
            return s
        except OSError:
            s.close()
            return None

    def request(self, **req):
        s = self._connect()
        if s is None:
            # shortcut: two clients starting one game's daemon at the same moment
            # would race; give each agent its own game (fork) instead.
            with open(os.path.join(self.dir, "daemon.log"), "a") as out:
                subprocess.Popen([sys.executable, "-m", "pyularn.lab", "serve", self.dir],
                                 stdout=out, stderr=out, stdin=subprocess.DEVNULL,
                                 start_new_session=True)
            deadline = time.time() + 600    # a long game takes a while to feed back in
            while s is None:
                if time.time() > deadline:
                    raise LabError("daemon did not start; see %s/daemon.log" % self.dir)
                time.sleep(0.2)
                s = self._connect()
        with s, s.makefile("rw", encoding="utf-8") as f:
            f.write(json.dumps(req) + "\n")
            f.flush()
            reply = json.loads(f.readline() or '{"lab_error": "the daemon died; see daemon.log"}')
        if "lab_error" in reply:
            raise LabError(reply["lab_error"])
        return reply

    def stop(self):
        if self._connect() is not None:
            self.request(op="stop")


def verify(name):
    """Feed the logged keys to a fresh game in this process; return its state."""
    from . import mcp_server as ms, scores

    lab = Lab(lab_dir(name))
    st = ms.SESSION.state()
    return {"actions": len(lab.entries), "keys": sum(len(e["keys"]) for e in lab.entries),
            "mismatch": lab.replay_note, "meta": lab.meta, "new_game": lab.head["new_game"],
            "turns": st["turns"], "outcome": st.get("outcome"),
            "score": {"now": scores.calc_score(0), "if_won": scores.calc_score(1)}}


def _value(text):
    try:
        return json.loads(text)
    except ValueError:
        return text


def main(argv=None):
    ap = argparse.ArgumentParser(prog="pyularn-lab", description=__doc__.split("\n\n")[0])
    ap.add_argument("op", choices=["new", "call", "keys", "brief", "state", "screen", "log",
                                   "mark", "rewind", "fork", "verify", "stop", "serve"])
    ap.add_argument("name")
    ap.add_argument("rest", nargs="*")
    ap.add_argument("--seed", type=int)
    ap.add_argument("--class", dest="cls", default="rogue")
    ap.add_argument("--difficulty", type=int, default=0)
    ap.add_argument("--at", type=int)
    a = ap.parse_args(argv)
    if a.op == "serve":
        return serve(a.name)
    try:
        if a.op == "new":
            if a.seed is None:
                ap.error("new needs --seed")
            out = Game.new(a.name, a.seed, a.cls, a.difficulty).request(op="brief")
        elif a.op == "verify":
            out = verify(a.name)
        else:
            g = Game(a.name)
            if a.op == "call":
                out = g.call(a.rest[0], **{k: _value(v) for k, v in
                                           (item.split("=", 1) for item in a.rest[1:])})
            elif a.op == "keys":
                out = g.keys(a.rest[0])
            elif a.op == "fork":
                out = g.fork(a.rest[0], a.at).request(op="brief")
            elif a.op == "stop":
                out = g.stop() or {"stopped": a.name}
            elif a.op in ("mark", "rewind"):
                out = g.request(op=a.op, name=a.rest[0], to=a.rest[0])
            else:
                out = g.request(op=a.op)
    except LabError as e:
        print("lab: %s" % e, file=sys.stderr)
        return 1
    print(out["text"] if set(out) >= {"text"} else json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())

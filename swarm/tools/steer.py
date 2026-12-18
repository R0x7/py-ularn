#!/usr/bin/env python3
"""Steer the RNG of a lab game by trial: how many "burner" keys before an action
give the outcome you want?

Legal play: each trial is a throw-away copy of the game replayed from its key
log; only keys are sent and only what the player sees (messages, status) is read.
The real game is never touched: apply the winning keys to it yourself.

  python3 swarm/tools/steer.py NAME --burn 'l' --then 'rd' --want 'Spell "(hld|wtw)"'
        [--avoid REGEX] [--max 40] [--at N] [--jobs 8] [--all] [--screen]
  python3 swarm/tools/steer.py test        self-check

  NAME     a lab game (in $PYULARN_LAB or ./labs); --at N uses its first N actions
  --burn   keys pressed k times (k = 0..max) before the action.  The classic
           burner is a step into a wall while confused: no game turn, 2 random
           numbers (1 once your level beats the roll).  A spell such as 'cpro'
           costs a turn and burns 2.  Anything else that draws works too.
  --then   the action whose outcome is random (lab key syntax: '<enter>', '<esc>')
  --want   regex searched in the messages the action prints (and the status line
           'lvl=.. level=.. hp=.. xl=.. gold=.. turn=..' appended to them)
  --avoid  regex that disqualifies a trial (e.g. 'teleported|died')
  --screen also search (and print) the 17 map rows after the action, e.g. to
           re-roll a level until '>' shows next to the arrival square
  --all    print every trial, not only the matches (do this first: the regex
           sees only the lines the action added, as far as they can be told apart)

Prints for each k: turns spent burning, position change, and the messages.
Exit status 0 if a match was found.  See swarm/mechanics/rng-determinism.md.
"""
import argparse
import json
import os
import re
import shutil
import sys
import tempfile
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
sys.path.insert(0, ROOT)
os.environ.setdefault("USER", "agent")

_game = None


def _trial(job):
    """One trial in a worker: replay, burn k times, act, report what shows."""
    global _game
    log_text, burn, then, k, show_screen = job
    if _game is None:      # one throw-away lab per worker; rewind(0 actions kept) replays it
        tmp = tempfile.mkdtemp(prefix="steer-")
        os.environ["PYULARN_LAB"] = tmp
        os.makedirs(os.path.join(tmp, "t"))
        with open(os.path.join(tmp, "t", "log.jsonl"), "w", encoding="utf-8") as f:
            f.write(log_text)
        from pyularn.lab import Local
        _game = (Local("t"), log_text.count("\n") - 1, tmp)
        b0 = _game[0].brief()
    else:
        b0 = _game[0].rewind(_game[1])["brief"]
    g = _game[0]
    b1 = g.keys(burn * k, stop_when_hurt=False)["brief"] if k and burn else b0
    if (b1.get("input") or {}).get("kind") not in (None, (b0.get("input") or {}).get("kind")):
        # the burner walked onto something that asks a question: the action keys would answer it
        return {"k": k, "burn_turns": b1["turn"] - b0["turn"], "moved": True, "act_turns": 0,
                "text": "BURNER ENDED IN A PROMPT, action not sent: %s" % " | ".join(b1.get("messages") or [])[-160:]}
    r = g.keys(then, stop_when_hurt=False)
    b2 = r["brief"]
    msgs = _new_lines(b1.get("messages") or [], b2.get("messages") or [])
    if b2.get("outcome"):
        msgs.append("OUTCOME %s" % json.dumps(b2["outcome"]))
    if show_screen:
        msgs.append("\n" + "\n".join(g.screen().split("\n")[:17]) + "\n")
    status = "lvl=%s level=%s hp=%s xl=%s gold=%s turn=%s" % tuple(
        b2.get(f) for f in ("lvl", "level", "hp", "xl", "gold", "turn"))
    return {"k": k, "burn_turns": b1["turn"] - b0["turn"],
            "moved": (b1["x"], b1["y"]) != (b0["x"], b0["y"]),
            "act_turns": b2["turn"] - b1["turn"], "text": " | ".join(msgs + [status])}


def _new_lines(before, after):
    """The message lines the action added: `after` minus its longest overlap
    with the end of `before` (the prompt line may have grown an answer)."""
    for i in range(len(before) + 1):
        tail = before[i:]
        if len(tail) <= len(after) and all(
                a == b or (j == len(tail) - 1 and a.startswith(b))
                for j, (b, a) in enumerate(zip(tail, after))):
            new = after[len(tail):]
            if tail and after[len(tail) - 1] != tail[-1]:
                new = [after[len(tail) - 1]] + new       # the answered prompt
            return new or list(after)
    return list(after)


def _cleanup(_):
    if _game is not None:
        shutil.rmtree(_game[2], ignore_errors=True)


def search(name, burn, then, want, avoid=None, most=40, at=None, jobs=None, screen=False):
    """Return the list of trial dicts (each with 'match')."""
    lab = os.path.join(os.path.abspath(os.environ.get("PYULARN_LAB", "labs")), name)
    with open(os.path.join(lab, "log.jsonl"), encoding="utf-8") as f:
        lines = [ln for ln in f if ln.strip()]
    if at is not None:
        lines = lines[:1 + at]
    log_text = "".join(ln if ln.endswith("\n") else ln + "\n" for ln in lines)
    jobs = jobs or min(8, os.cpu_count() or 1)
    with ProcessPoolExecutor(jobs) as pool:
        out = list(pool.map(_trial, [(log_text, burn, then, k, screen) for k in range(most + 1)]))
        list(pool.map(_cleanup, range(jobs * 2)))
    for t in out:
        t["match"] = (bool(re.search(want, t["text"])) and not t["text"].startswith("BURNER ENDED")
                      and not (avoid and re.search(avoid, t["text"])))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("name")
    ap.add_argument("--burn", default="")
    ap.add_argument("--then")
    ap.add_argument("--want")
    ap.add_argument("--avoid")
    ap.add_argument("--max", type=int, default=40)
    ap.add_argument("--at", type=int)
    ap.add_argument("--jobs", type=int)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--screen", action="store_true")
    a = ap.parse_args()
    if a.name == "test":
        assert _new_lines(["a", "Pray? "], ["a", "Pray? yes", "Nothing happens."]) == ["Pray? yes", "Nothing happens."]
        assert _new_lines(["x", "y"], ["y", "z"]) == ["z"]
        assert _new_lines(["x"], ["p", "q"]) == ["p", "q"]
        print("ok")
        return 0
    if not a.then or not a.want:
        ap.error("--then and --want are needed")
    trials = search(a.name, a.burn, a.then, a.want, a.avoid, a.max, a.at, a.jobs, a.screen)
    hits = [t for t in trials if t["match"]]
    for t in trials if a.all else hits:
        print("%s k=%-3d burn turns %d%s, action turns %d: %s" % (
            "*" if t["match"] else " ", t["k"], t["burn_turns"],
            " (MOVED)" if t["moved"] else "", t["act_turns"], t["text"]))
    if not hits:
        print("no match in k = 0..%d" % a.max)
        return 1
    best = min(hits, key=lambda t: (t["burn_turns"], t["moved"], t["k"]))
    print("best: press %r %d times, then %r" % (a.burn, best["k"], a.then))
    return 0


if __name__ == "__main__":
    sys.exit(main())

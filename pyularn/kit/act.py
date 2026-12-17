"""Inventory and magic helpers: one game action each, checked against what the
game shows.  g is a pyularn.lab.Game or Local.

    find(g, name)            -> pack letters of the items whose inventory line contains
                                name (any case); "c)" names pack slot c itself
    wield(g, name=None)      wield the first match (anything but a potion or scroll can
                             be wielded); None unwields
    wear(g, name)            put on armour or a shield.  wield and wear press nothing
                             when it is so already: ok, why "already", no turn spent
    take_off(g, name)        take off that worn item.  The game's T takes the shield off
                             before the armour, so a shield in the way is put back on
    drop(g, name, amount=None)   drop an item; name "gold" drops `amount` gold (None: all)
    read(g, name, direction=None)   read a scroll or a book.  A scroll of pulverization
                             asks "In What Direction?": direction is used as in cast
    quaff(g, name)           drink a potion
    cast(g, code, direction=None)   cast the spell with that 3-letter code; direction is a
                             compass name as the move tool takes it (n s e w ne nw se sw),
                             sent only if the game asks "In What Direction?"
    pending(g)               -> {"kind", "answers", "display", "prompt"}: what the next key
                             answers.  kind is command, pause (press space / return / esc),
                             menu (a pack letter, a spell code or a shop list: esc backs
                             out), direction, number, question (a real choice), other, over
    dismiss(g, ignore=False) -> {"ok", "why", "pressed", "pending", "answers", "prompt"}.
                             Back to the command prompt: passes pauses and text screens,
                             backs out of menus and shops; never answers a direction or
                             a number.  A question on the map (item, stairs, door, shop
                             entrance) is left alone too, unless ignore is true: then it
                             is answered "i" (ignore it / stay here), but never an altar's
    effects(g)               -> {effect name: turns left or "permanent"}

Every action returns {"ok", "why", "messages", "hp", "hurt", "adjacent", "pending"}
plus its own facts: "item" (the pack line it chose), "now" (that line afterwards,
None when the item is gone), "off" (take_off: the lines of what is now off, more than
the one asked for when it stopped half way), "dropped", "gold".
  "why" is "done" (or "already"), or the reason nothing or the wrong thing happened:
not_ready (the game was not waiting for a command: nothing was pressed, see pending
and dismiss), no_item, no_prompt (the game did not ask what was expected), bad_amount,
hurt, interrupted (take_off: a question came up half way, see "off" and pending),
over (the game has ended, before or during the action), pit (drop: you stand on a
pit and what you dropped is lost), or the game's own answer (the line after its
question; "failed" when it gave none).  cast and read add bad_direction (nothing
pressed) and direction_needed (the question is left waiting: answer it with g.keys).
cast adds no_spell_points, unknown_spell (those two press nothing), number_needed
(genocide: its question is left waiting), and for a spell that was cast and paid for
but did nothing: fizzled, time_stopped, inexperienced, confused (you can't aim),
no_target (no monster on that square).
  "messages" are the lines from the action's own question on, "hurt" the HP lost
meanwhile, "adjacent" the monsters shown next to you (an action is not refused for
them: a potion is often drunk in a fight), "pending" what the game waits for now (a
kind as above; not "command" when the turn it took brought up the question of the
item, altar or shop you stand on).

Each of these takes a game turn except find, pending, dismiss and effects, and so
does a failed one once a key was pressed (dismiss too, when it backs out of a
command's menu on the map).  After a drop you stand on what you dropped: the next
turn spent there asks "take it or ignore it?" for an item, and picks dropped gold
straight back up.  Step off first.
"""

import re

DIRS = {"n": "k", "s": "j", "e": "l", "w": "h", "ne": "u", "nw": "y", "se": "n", "sw": "b"}
LETTERS = set("abcdefghijklmnopqrstuvwxyz")
WORN = "(being worn)"
FIZZLES = (("It didn't seem to work", "time_stopped"), ("You seem inexperienced", "inexperienced"),
           ("You can't aim your magic", "confused"), ("There wasn't anything there", "no_target"),
           ("It didn't work", "fizzled"), ("didn't believe the illusions", "fizzled"),
           ("Nothing seems to have happened", "fizzled"), ("can't make a wall there", "fizzled"))


def _match(name, line):
    name = name.lower()
    if re.fullmatch(r"[a-z]\)", name):    # a pack slot: "n)" is also how "(being worn)" ends
        return line.startswith(name)
    return name in line.lower()


def find(g, name):
    return [line[0] for line in g.state()["inventory"] if _match(name, line)]


def _kind(b):
    """What the game waits for, from a brief or a state."""
    inp = b["input"]
    a = set(inp.get("answers", ()))
    if "outcome" in b or inp["kind"] == "none":
        return "over"
    if inp["kind"] != "prompt":
        return inp["kind"]
    if a <= {"<space>", "<enter>", "<esc>"}:
        return "pause"
    if a == set("hjklyubn"):
        return "direction"
    if "0" in a:
        return "number"
    if LETTERS < a and "<esc>" in a:
        return "menu"
    return "question"


def pending(g):
    st = g.state()
    lines = [l.strip() for l in g.screen().split("\n") if l.strip()]
    kind = _kind(st)
    return {"kind": kind, "answers": st["input"].get("answers", []), "display": st["display"],
            "prompt": lines[-1] if lines and kind not in ("command", "over") else ""}


def dismiss(g, ignore=False):
    pressed = []
    for _ in range(12):
        p = pending(g)
        answers = p["answers"]
        # In a shop (text display) esc leaves or says no.  On the map esc and i
        # mean "ignore", which at an altar can summon a monster and add Aggravate.
        if p["kind"] in ("pause", "menu") or (p["kind"] == "question" and p["display"] == "text"
                                              and "<esc>" in answers):
            key = next(k for k in ("<esc>", "<space>", "<enter>") if k in answers)
        elif (ignore and p["kind"] == "question" and p["display"] == "map" and "i" in answers
              and "pray" not in p["prompt"]):   # on a text screen "i" is a pack slot
            key = "i"
        else:
            break
        pressed.append(key)
        g.keys(key)
    ok = p["kind"] == "command"
    return {"ok": ok, "why": "done" if ok else p["kind"], "pressed": pressed,
            "pending": p["kind"], "answers": answers, "prompt": p["prompt"]}


def effects(g):
    return g.state()["effect_turns"]


def _report(ok, why, b, hp, since=None, **facts):
    """What an action returns.  b is the brief after its last key; the messages
    are those from the action's own question (`since`) on, when it is still shown."""
    msgs = b["messages"]
    at = max([i for i, m in enumerate(msgs) if since and since in m] or [-1])
    msgs = msgs[max(at, 0):]
    if _kind(b) == "over":
        ok, why = False, "over"
    if why is None:     # the game's own answer: the line after the question, else the last
        why = "done" if ok else ((msgs[1:2] if at >= 0 else msgs[-1:]) or ["failed"])[0]
    out = {"ok": ok, "why": why, "messages": msgs, "hp": b["hp"],
           "hurt": max(0, hp - b["hp"]),
           "adjacent": [m["name"] for m in b["monsters"] if m["distance"] <= 1],
           "pending": _kind(b)}
    out.update(facts)
    return out


def _start(g):
    """The brief, and a refusal unless the game is waiting for a command."""
    b = g.brief()
    return b, (None if _kind(b) == "command" else _report(False, "not_ready", b, b["hp"]))


def _ask(g, key, question):
    """Press a command key and check that it asked its question.  Blind, or with
    time stopped, r q and d ask nothing, and the answer would be read as a command."""
    b = g.keys(key)["brief"]
    return b, _kind(b) == "menu" and question in " ".join(b["messages"][-1:])


def _use(g, key, verb, name, mark=None, direction=None):
    """Answer "What do you want to <verb>" with the first item matching name.  It
    worked when the item's line then holds `mark`, or is gone when there is none."""
    b, bad = _start(g)
    if bad:
        return bad
    hp, item, inv = b["hp"], None, g.state()["inventory"]
    if direction is not None and direction not in DIRS:
        return _report(False, "bad_direction", b, hp)
    if name is not None:
        item = next((l for l in inv if _match(name, l)), None)
        if item is None:
            return _report(False, "no_item", b, hp)
    if mark and (mark in item if item else not any(mark in l for l in inv)):
        return _report(True, "already", b, hp, item=item, now=item)
    letter = item[0] if item else "-"
    question = "What do you want to " + verb
    b, asked = _ask(g, key, question)
    if not asked:
        return _report(False, "no_prompt", b, hp)
    b = g.keys(letter)["brief"]
    if _kind(b) == "menu" and question in " ".join(b["messages"][-1:]):
        # "You can't wear that!" asks again instead of ending
        why = b["messages"][-2] if len(b["messages"]) > 1 else "failed"
        return _report(False, why, g.keys("<esc>")["brief"], hp, question, item=item)
    if _kind(b) == "direction":    # a scroll of pulverization
        if direction is None:
            return _report(False, "direction_needed", b, hp, question, item=item)
        b = g.keys(DIRS[direction])["brief"]
    inv = g.state()["inventory"]
    now = next((l for l in inv if l[0] == letter), None)
    if item is None:
        ok = not any(mark in l for l in inv)
    else:
        ok = (now is not None and mark in now) if mark else now is None
    return _report(ok, None, b, hp, question, item=item, now=now)


def wield(g, name=None):
    return _use(g, "w", "wield", name, "(weapon in hand)")


def wear(g, name):
    return _use(g, "W", "wear", name, WORN)


def read(g, name, direction=None):
    return _use(g, "r", "read", name, direction=direction)


def quaff(g, name):
    return _use(g, "q", "quaff", name)


def take_off(g, name):
    b, bad = _start(g)
    if bad:
        return bad
    hp = b["hp"]

    def worn():
        return [l for l in g.state()["inventory"] if WORN in l]

    before = worn()
    target = [l for l in before if _match(name, l)]
    if not target:
        return _report(False, "no_item", b, hp)
    for _ in before:
        b = g.keys("T")["brief"]     # T asks nothing: the shield comes off first, then the armour
        off = [l for l in before if l not in worn()]
        if target[0] in off:
            break
        if b["hp"] < hp or _kind(b) != "command":
            break
    if target[0] not in off:
        return _report(False, "hurt" if b["hp"] < hp else "interrupted", b, hp,
                       item=target[0], off=off)
    for line in off:                 # what came off on the way goes back on
        if line == target[0]:
            continue
        if b["hp"] < hp:
            return _report(False, "hurt", b, hp, item=target[0], off=off)
        r = wear(g, line[:2])
        if not r["ok"]:
            return dict(r, hurt=max(0, hp - r["hp"]), item=target[0], off=off)
        b = g.brief()
    return _report(True, "done", b, hp, item=target[0], off=target)


def _pit(r):
    return "disappears down the pit" in " ".join(r["messages"])


def drop(g, name, amount=None):
    if name.lower() != "gold":
        r = _use(g, "d", "drop", name)
        return dict(r, ok=False, why="pit") if r["ok"] and _pit(r) else r
    b, bad = _start(g)
    if bad:
        return bad
    hp, gold = b["hp"], b["gold"]
    amount = gold if amount is None else amount
    if not 0 < amount <= gold:
        return _report(False, "bad_amount", b, hp, gold=gold, dropped=0)
    b, asked = _ask(g, "d", "What do you want to drop")
    if not asked:
        return _report(False, "no_prompt", b, hp, gold=gold, dropped=0)
    b = g.keys(".")["brief"]
    if _kind(b) == "number":
        b = g.keys("%d<enter>" % amount)["brief"]
    # Otherwise "There's something here already!": the turn is spent all the same,
    # and if that something was gold it is now picked up (dropped is negative).
    dropped = gold - b["gold"]     # a pile over 32767 is rounded down to tens, hundreds...
    r = _report(dropped > 0, None, b, hp, "What do you want to drop",
                gold=b["gold"], dropped=dropped)
    return dict(r, ok=False, why="pit") if r["ok"] and _pit(r) else r


def cast(g, code, direction=None):
    b, bad = _start(g)
    if bad:
        return bad
    hp = b["hp"]
    if direction is not None and direction not in DIRS:
        return _report(False, "bad_direction", b, hp)
    if b["sp"] <= 0:               # then c asks nothing and the code would be read as commands
        return _report(False, "no_spell_points", b, hp)
    if not any(s.startswith(code + " ") for s in g.state()["known_spells"]):
        return _report(False, "unknown_spell", b, hp)
    b, asked = _ask(g, "c", "Enter your spell")
    if not asked:
        return _report(False, "no_prompt", b, hp)
    b = g.keys(code)["brief"]
    if _kind(b) == "menu":         # "Unknown spell! Try again." asks for another code
        return _report(False, "unknown_spell", g.keys("<esc>")["brief"], hp, "Enter your spell")
    if _kind(b) == "number" or (_kind(b) == "direction" and direction is None):
        return _report(False, _kind(b) + "_needed", b, hp, "Enter your spell")
    if _kind(b) == "direction":
        b = g.keys(DIRS[direction])["brief"]
    r = _report(True, None, b, hp, "Enter your spell")
    flat = "".join(r["messages"]).replace(" ", "")     # the screen wraps a long line anywhere
    why = next((w for text, w in FIZZLES if text.replace(" ", "") in flat), r["why"])
    return dict(r, ok=why == "done", why=why)

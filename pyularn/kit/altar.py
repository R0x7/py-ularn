"""The altar prayer engine: paid prayers that enchant what you wield and wear.
g is a pyularn.lab.Game or Local.  Built on pyularn.kit.act.

    gift_risk(gold, gift)    -> None when giving `gift` while carrying `gold` is safe, else
                             "no_gold", "insult" (gift < (gold - gift) // 10: half the time
                             a demon prince and Aggravate 1500, else as stingy) or "stingy"
                             (gift < gold // 10 or gift < 50: a monster and Aggravate 500,
                             and the gift is taken twice).  The safe gift for any purse is
                             max(50, gold // 10); 50 is safe up to 509 gold
    pray(g, times, gift=50, gain=None)
                             On or next to a known altar: up to `times` paid prayers, stopping
                             early once the wielded item has gained `gain` plusses.  Also
                             answers an altar question that is already waiting.  Ends one step
                             off the altar: back where it began, or (begun on the altar) on
                             the side the stash is.  -> "prayers", "spent", "weapon" (plusses the
                             wielded item gained), "armor" ({name: plusses}), "heard" (prayers
                             that gave AC +3 for 800 more turns), "blessings" (one word per
                             prayer: weapon+2 armor+2 heard thanks), "on_altar"
    stash(g, keep=450)       From anywhere on the altar's level: drop all gold but `keep` on
                             the open square 4 or more squares from the altar that is the
                             shortest walk from it (and that you can walk to: a walk never
                             crosses the altar), step off and walk next to the altar.
                             -> "pile" ([x, y], None when nothing was dropped), "left" (the
                             gold lying there).  The square is 4 away unless you, a door or
                             loose gold are on that one
    refill(g, keep=450, pile=None)
                             Walk to the pile ([x, y]; None: the gold nearest the altar that
                             lies 4 to 6 squares from it and that you can walk to, which
                             is where stash puts it), take it, drop all but `keep` again
                             and walk back next to the altar.  -> "pile" (None once it is
                             used up), "left".  Gold lying elsewhere is fetched only when
                             you name its square
    engine(g, item, target_plus, budget, max_turns=3000, keep=450, gift=50)
                             Wield `item` and pray, stashing and refilling as needed, until
                             it is +target_plus, `budget` gold is given, `max_turns` have
                             passed, the gold is gone (why "no_gold") or anything stops a
                             step.  -> "plus", "start_plus", "verified" (plus was read back
                             from the game at the end, not only counted), "prayers", "spent",
                             "armor", "heard", "pile" (the one this call last walked to:
                             None does not mean there is none).  keep is never less than gift
    plus_of(g, name)         -> "plus" of the first pack item matching name (as act.find),
                             "item" (its line), "how".  Weapons, armour, rings and amulets
                             show it in the pack list (how "inventory", no turn).  A chest,
                             book, gem, lamp, urn, cookie, wand of wonder or artifact never
                             does, wielded or not: it is wielded (again) to read the "You
                             wield a chest +3." line and the hand is put back (how "wield",
                             1 or 2 turns: not while standing on an altar)

Every function returns {"ok", "why", "gold", "hp", "ac", "position", "turns" (game
turns it took), "pending" (what the game waits for, as act.pending's kind),
"adjacent" (monsters next to you)} plus the facts above.  "why" is "done" (stash,
refill: or "already" when there was nothing to do), or what stopped it:
  no_altar      no altar known on this level, or (pray) you are not on or next to it
  not_ready     the game was not waiting for a command: nothing was pressed
  no_gold insult stingy   gift_risk said no: nothing was given.  When the altar's
                question is waiting it is left waiting: pray again with a gift of
                at least max(50, gold // 10), never esc or i
  monster hurt over   a monster is next to you, HP fell, the game ended
  no_prompt     the altar did not ask: it never does while a monster is next to
                you, so with none in sight an invisible one is
  unexpected_prompt unexpected_answer   the game asked or said something else
  no_square no_pile   nowhere to drop the gold; no pile to fetch
  picked_up     the walk back from the pile went over it (round a monster, say):
                the gold is in your purse again
  otherwise the reason of the step that stopped: a travel_to result
  (monster_appeared, monster_adjacent, attacked, effect_ended, no_path...) or an
  act.drop / act.wield why (no_item, pit...).  After those, deal with it and call
  again: nothing is remembered between calls but what the game shows.
On monster, hurt and the unexpected, pray does not move: you may still be on the
altar ("on_altar"), where every turn spent with no monster next to you brings its
question back.  Answer that with pray(g, 1).

How it prays: any turn spent on the altar brings its question back, so after
stepping on it stays (".") and a prayer costs one turn, not the two of stepping off
and on.  Before every prayer, with the question on the screen and you on the altar
square, the gold is checked with gift_risk; only then "p", "m", the amount are sent.
With the default keep of 450 a refill walk (about 9 turns) buys 9 prayers; any keep
up to 509 is safe with gifts of 50, and 500 buys 10.
  The game rounds a dropped pile over 32,767 down to tens (over 327,670 to hundreds,
over 3,276,700 to thousands) and the odd coins stay in your purse: after a stash of
that size "gold" can be over keep.  stash again (the engine does) for a second pile.
  If a fight keeps you a turn on the pile's square, the pile is in your purse again:
pray then refuses the gift and stash puts it back.

Measured at d0 on seeds 1-3, a chest wielded, leather armor and shield worn:
- 1,215 prayers of 50, everything below +8: thanks 23.5%, heard 50.9%, weapon
  13.1%, armor 12.4% (the game rolls 4, 8, 2, 2 in 16).  A weapon or armor blessing
  is +2 (the armor's two go to the shield or the body armor at random).
- +0 to +9 with engine, 21 runs: 36.5 prayers on average (14 to 95), 1,825 gold,
  2.05 turns a prayer with the refill walks.
- at +9 and over, 918 prayers: a weapon prayer gave +1 15% of the time (the game:
  each of its two tries 1 in 10), so about 50 prayers a plus; worn things stop at +9.
"""

import re

from . import act

KEYS = {(0, -1): "k", (0, 1): "j", (1, 0): "l", (-1, 0): "h",
        (1, -1): "u", (-1, -1): "y", (1, 1): "n", (-1, 1): "b"}
# what the pack list never shows a plus for (show.show3)
HIDDEN = ("eye of larn", "book", "scarab", "diamond", "ruby", "cube of undead", "emerald",
          "chest", "cookie", "sapphire", "orb of enlightenment", "hand of fear", "brass lamp",
          "golden urn", "wand of wonder", "talisman", "theft-prevention")


def gift_risk(gold, gift):
    if gift > gold:
        return "no_gold"
    if gift < (gold - gift) // 10:
        return "insult"
    if gift < gold // 10 or gift < 50:
        return "stingy"
    return None


def _dist(a, b):
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


def _at(b):
    return (b["x"], b["y"])


def _altar(st):
    return next(((o["x"], o["y"]) for o in st["objects"] if "altar" in o["name"]), None)


def _adjacent(b):
    return [m["name"] for m in b["monsters"] if m["distance"] <= 1]


def _out(b, why, t0, **facts):
    if act._kind(b) == "over":
        why = "over"
    out = {"ok": why in ("done", "already"), "why": why}
    out.update(facts)
    out.update(gold=b["gold"], hp=b["hp"], ac=b["ac"], position=list(_at(b)),
               turns=b["turn"] - t0, pending=act._kind(b), adjacent=_adjacent(b))
    return out


def _near(st, start, want):
    """The open floor square ("." on the map) with want(square) fewest steps from
    start over open floor, open doors and gold (which a walk picks up), or None."""
    rows = st["map"]
    seen, queue = {start}, [start]
    for x, y in queue:
        for dx, dy in KEYS:
            n = (x + dx, y + dy)
            if n in seen or not (0 <= n[1] < len(rows) and 0 <= n[0] < len(rows[0])):
                continue
            seen.add(n)
            ch = rows[n[1]][n[0]]
            if ch == "." and want(n):
                return n
            if ch in ".O@*":
                queue.append(n)
    return None


def _reach(st, start):
    """start and the open floor you can walk to from it: a walk never crosses an altar."""
    seen = {start}
    _near(st, start, lambda c: seen.add(c))
    return seen


def _piles(st, altar, me):
    """Gold lying 4 to 6 squares from the altar that you can walk to, nearest the altar first."""
    reach = _reach(st, me)
    return sorted(((o["x"], o["y"]) for o in st["objects"]
                   if o["symbol"] == "*" and 4 <= _dist((o["x"], o["y"]), altar) <= 6
                   and any(_dist((o["x"], o["y"]), c) <= 1 for c in reach)),
                  key=lambda c: _dist(c, altar))


def _free(g, cell):
    """The open floor squares next to cell."""
    rows = g.state()["map"]
    return [c for c in ((cell[0] + dx, cell[1] + dy) for dx, dy in KEYS)
            if 0 <= c[1] < len(rows) and 0 <= c[0] < len(rows[0]) and rows[c[1]][c[0]] == "."]


def _walk(g, cell):
    """travel_to that square -> (brief, None or why it is not there)."""
    r = g.call("travel_to", x=cell[0], y=cell[1])
    b = r["brief"]
    if _at(b) != cell:
        return b, r.get("report", {}).get("result") or "no_path"
    return b, None if act._kind(b) == "command" else "unexpected_prompt"


def _beside(g, altar):
    """Walk next to the altar -> (brief, None or why not)."""
    b = g.brief()
    if _dist(_at(b), altar) <= 1:
        return b, None
    cell = _near(g.state(), _at(b), lambda c: _dist(c, altar) == 1)
    return _walk(g, cell) if cell else (b, "no_square")


def _step_off(g, altar, toward=None):
    """From the altar to the open floor next to it nearest `toward` (None: the stash,
    so that you stay on its side of an altar that blocks a corridor) -> brief."""
    toward = toward or (_piles(g.state(), altar, altar) + [altar])[0]
    free = sorted(_free(g, altar), key=lambda c: _dist(c, toward))
    return g.keys(KEYS[(free[0][0] - altar[0], free[0][1] - altar[1])])["brief"] if free else g.brief()


def _asks(b, altar):
    """The altar's own question is waiting and you stand on the altar."""
    return (_at(b) == altar and act._kind(b) == "question"
            and set(b["input"]["answers"]) == {"p", "d", "i", "<esc>"})


def _danger(b, hp):
    if act._kind(b) == "over":
        return "over"
    if b["hp"] < hp:
        return "hurt"
    return "monster" if _adjacent(b) else None


def pray(g, times, gift=50, gain=None):
    b = g.brief()
    altar, t0, hp = _altar(g.state()), b["turn"], b["hp"]
    t = {"prayers": 0, "spent": 0, "weapon": 0, "armor": {}, "heard": 0, "blessings": []}
    if altar is None or _dist(_at(b), altar) > 1:
        return _out(b, "no_altar", t0, on_altar=False, **t)
    home = _at(b)
    while True:
        why = _danger(b, hp)
        if not why and (t["prayers"] >= times or (gain is not None and t["weapon"] >= gain)):
            why = "done"
        why = why or gift_risk(b["gold"], gift)
        if not why and not _asks(b, altar):
            if act._kind(b) != "command":
                why = "unexpected_prompt"
            else:           # a turn on the altar (stepping on, or staying) makes it ask
                me = _at(b)
                b = g.keys("." if me == altar else KEYS[(altar[0] - me[0], altar[1] - me[1])])["brief"]
                why = (_danger(b, hp) or (None if _asks(b, altar) else "no_prompt")
                       or gift_risk(b["gold"], gift))
        if why:
            break
        gold, hp = b["gold"], b["hp"]
        b = g.keys("pm%d<enter>" % gift)["brief"]
        msgs = b["messages"]
        at = max([i for i, m in enumerate(msgs) if m.startswith("How much do you donate")] or [0])
        text = " ".join(msgs[at:])
        glows = re.findall(r"Your (?:an? )?([^.]+?) glows for a moment", text)
        t["prayers"] += 1
        t["spent"] += gold - b["gold"]
        t["weapon"] += glows.count("weapon")
        for name in glows:
            if name != "weapon":
                t["armor"][name] = t["armor"].get(name, 0) + 1
        if "Your weapon" in text or "depressed" in text:
            t["blessings"].append("weapon+%d" % glows.count("weapon"))
        elif "glows" in text or "sense of loss" in text:
            t["blessings"].append("armor+%d" % len(glows))
        elif "You have been heard" in text:
            t["heard"] += 1
            t["blessings"].append("heard")
        elif "Thank you" in text:
            t["blessings"].append("thanks")
        else:
            why = "unexpected_answer"
            break
    if why in ("done", "no_gold", "insult", "stingy") and act._kind(b) == "command" and _at(b) == altar:
        b = _step_off(g, altar, home if home != altar else None)
    return _out(b, why, t0, on_altar=_at(b) == altar, messages=b["messages"], **t)


def _back(g, altar, t0, pile, left):
    """After the drop: step off the pile toward the altar, then walk next to the altar."""
    facts = {"pile": list(pile) if left > 0 else None, "left": max(left, 0)}
    if left > 0:
        b = g.brief()
        # the neighbour that is the shortest walk from the altar: the way back from
        # it does not cross the pile (a walk over gold picks it up)
        c = (_near(g.state(), altar, lambda c: _dist(c, pile) == 1)
             or min(_free(g, pile), key=lambda c: _dist(c, altar), default=None))
        if _adjacent(b) or not c:
            return _out(b, "monster" if _adjacent(b) else "no_square", t0, **facts)
        b = g.keys(KEYS[(c[0] - pile[0], c[1] - pile[1])])["brief"]
        if _at(b) != c or act._kind(b) != "command":
            return _out(b, _danger(b, b["hp"]) or "unexpected_prompt", t0, **facts)
    b, why = _beside(g, altar)
    if not why and left > 0 and not any((o["x"], o["y"]) == pile for o in g.state()["objects"]):
        why, facts = "picked_up", {"pile": None, "left": 0}     # the walk back crossed the pile
    return _out(b, why or "done", t0, **facts)


def stash(g, keep=450):
    b = g.brief()
    t0 = b["turn"]
    st = g.state()
    altar = _altar(st)
    none = {"pile": None, "left": 0}
    if act._kind(b) != "command":
        return _out(b, "not_ready", t0, **none)
    if altar is None:
        return _out(b, "no_altar", t0, **none)
    if b["gold"] <= keep:
        return _out(b, "already", t0, **none)
    reach = _reach(st, _at(b))
    cell = _near(st, altar, lambda c: c in reach and _dist(c, altar) >= 4)
    if cell is None:
        return _out(b, "no_square", t0, **none)
    b, why = _walk(g, cell)
    if why:
        return _out(b, why, t0, **none)
    d = act.drop(g, "gold", b["gold"] - keep)
    if not d["ok"]:
        return _out(g.brief(), d["why"], t0, **none)
    return _back(g, altar, t0, cell, d["dropped"])


def refill(g, keep=450, pile=None):
    b = g.brief()
    t0 = b["turn"]
    st = g.state()
    altar = _altar(st)
    none = {"pile": None, "left": 0}
    if act._kind(b) != "command":
        return _out(b, "not_ready", t0, **none)
    if altar is None:
        return _out(b, "no_altar", t0, **none)
    if pile is None:
        pile = (_piles(st, altar, _at(b)) + [None])[0]
    if pile is None:
        return _out(b, "no_pile", t0, **none)
    pile = tuple(pile)
    b, why = _walk(g, pile)
    if why:
        return _out(b, why, t0, pile=list(pile), left=0)
    left = b["gold"] - keep
    if left > 0:
        d = act.drop(g, "gold", left)
        if not d["ok"]:
            return _out(g.brief(), d["why"], t0, **none)
        left = d["dropped"]
    return _back(g, altar, t0, pile, left)


def plus_of(g, name):
    b = g.brief()
    t0 = b["turn"]
    st = g.state()
    inv = st["inventory"]
    item = next((l for l in inv if act._match(name, l)), None)
    if item is None:
        return _out(b, "no_item", t0, plus=None, item=None, how=None)
    m = re.search(r" ([+-]\d+)(?= \(|$)", item)
    if m or not any(h in item.lower() for h in HIDDEN):
        return _out(b, "done", t0, plus=int(m.group(1)) if m else 0, item=item, how="inventory")
    if act._kind(b) != "command" or _altar(st) == _at(b):    # a turn on an altar makes it ask
        return _out(b, "not_ready" if act._kind(b) != "command" else "on_altar", t0,
                    plus=None, item=item, how=None)
    held = next((l for l in inv if "(weapon in hand)" in l), None)
    b, asked = act._ask(g, "w", "What do you want to wield")
    if not asked:
        return _out(b, "no_prompt", t0, plus=None, item=item, how=None)
    b = g.keys(item[0])["brief"]
    m = next((m for m in (re.search(r"^You wield .+?( [+-]\d+)?\.$", l) for l in b["messages"][::-1])
              if m), None)       # the latest such line: a monster's turn may print after it
    if not m:
        if act._kind(b) == "menu":
            b = g.keys("<esc>")["brief"]
        return _out(b, "unexpected_answer", t0, plus=None, item=item, how=None)
    why = "done"
    if held != item:        # put back what was in hand
        r = act.wield(g, held[:2] if held else None)
        why = "done" if r["ok"] else r["why"]
    return _out(g.brief(), why, t0, plus=int(m.group(1) or 0), item=item, how="wield")


def engine(g, item, target_plus, budget, max_turns=3000, keep=450, gift=50):
    b = g.brief()
    t0 = b["turn"]
    t = {"plus": None, "start_plus": None, "verified": False, "prayers": 0, "spent": 0,
         "armor": {}, "heard": 0, "pile": None}
    keep = max(keep, gift)      # a purse under one gift would walk to the pile for ever
    altar = _altar(g.state())
    if altar is None or _adjacent(b) or act._kind(b) != "command":
        return _out(b, "no_altar" if altar is None else "monster" if _adjacent(b) else "not_ready",
                    t0, **t)
    if _at(b) == altar:
        _step_off(g, altar)
    w = act.wield(g, item)
    slot = w.get("item", "")[:2]            # "e)": the very item, whatever else matches
    p = plus_of(g, slot) if w["ok"] else w
    if not p["ok"]:
        return _out(g.brief(), p["why"], t0, **t)
    t["plus"] = t["start_plus"] = p["plus"]
    while True:
        b = g.brief()
        gold, left = b["gold"], budget - t["spent"]
        if t["plus"] >= target_plus:
            why = "done"
        elif left < gift:
            why = "budget"
        elif b["turn"] - t0 >= max_turns:
            why = "turns"
        elif gold > keep and gift_risk(gold, gift):
            r = stash(g, keep)
            t["pile"] = r["pile"]
            why = None if r["ok"] else r["why"]
        elif gold < gift:
            r = refill(g, keep, t["pile"])
            t["pile"] = r["pile"]
            why = "no_gold" if r["why"] == "no_pile" or (r["ok"] and r["gold"] < gift) \
                else None if r["ok"] else r["why"]
        else:
            b, why = _beside(g, altar)
            if not why:
                r = pray(g, min(gold, left) // gift, gift, target_plus - t["plus"])
                t["prayers"] += r["prayers"]
                t["spent"] += r["spent"]
                t["heard"] += r["heard"]
                t["plus"] += r["weapon"]
                for k, v in r["armor"].items():
                    t["armor"][k] = t["armor"].get(k, 0) + v
                why = None if r["ok"] else r["why"]
        if why:
            break
    b = g.brief()
    if why in ("done", "budget", "turns", "no_gold") and act._kind(b) == "command" and _at(b) != altar:
        p = plus_of(g, slot)
        if p["ok"]:
            t["plus"], t["verified"] = p["plus"], True
    return _out(g.brief(), why, t0, **t)

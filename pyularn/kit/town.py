"""Errands in town (level 0): each walks to the building with travel_to, checks that
the building asked its own question, answers it, and leaves again.  g is a
pyularn.lab.Game or Local.

    sell(g, names, quote=False)   sell pack items at the trading post.  names: one name or a
                             list, matched as act.find does ("chest", "c)"); a name given
                             twice sells two.  -> "sold": [{"name", "item", "offer", "gold"}]
                             (gold received), "failed": [{"name", "item", "why"}] with the
                             post's own words ("Sorry, we can't accept unidentified
                             objects.") or no_item.  What is worn or wielded is sold like
                             the rest.  quote=True sells nothing: the offers
                             come back under "offers".  The post pays 20 x a gem's value,
                             the bank 100 x: sell gems with bank()
    bank(g, deposit=None, withdraw=None, sell_gems=False)   in that order: sell the stones
                             (True: every gem but the Eye of Larn; "eye": the Eye too; never
                             the one in pack slot z, which the bank cannot be told),
                             deposit, withdraw (a number, or "all").  With no arguments it
                             only looks.  -> "stones": [{"item", "value"}] as appraised on
                             the way in, "sold": [{"item", "gold"}], "deposited",
                             "withdrawn", "interest" (credited as you walked in).  Works
                             at the 8th-level branch too, once you have seen it
    pay_taxes(g)             pay what the LRS says is owed, as far as the gold in hand goes
                             -> "owed_before", "paid", "owed"; why done, nothing_owed, short
    buy(g, items)            the buy skill at the DND store -> "bought": [{"name", "price"}],
                             "failed": [{"item", "why"}]; why done, not_all, refused (taxes)
    price_list(g)            -> "stock": [{"name", "price", "affordable"}] of what is in stock
    college(g, course)       take one course: its letter a-h or part of its name (COURSES:
                             letter -> name, mobuls, what it gives, the course needed first;
                             each costs COURSE_COST).  -> "course", "mobuls", "message",
                             "changed": {stat: [before, after]}; why done, unknown_course,
                             no_gold (nothing pressed), taken, prerequisite, no_time (it
                             would end after the last mobul, when going home is death).
                             The mobuls pass at once: HP and spell points come back full,
                             blindness and confusion end, every timed effect runs down by
                             as much
    shaft_risk(g)            -> "weight" (pack and gold, 1 lb per 1,000), "limit" (45 + 3 x
                             STR), "slips" (weight > limit: the climb down then costs 31-50
                             HP), "damage" [least, most].  Takes no turn
    enter_dungeon(g)         walk to the dungeon entrance and go in -> "hurt" (HP lost on
                             the way in and in the first turn there), "monsters" in sight
    enter_volcano(g, risk=False)   shaft_risk first: when the climb would slip nothing is
                             pressed and why is would_slip, unless risk is true (would_die
                             at 50 HP or less, whatever risk says: the slip can kill).
                             Then as enter_dungeon, with the facts of shaft_risk.  You land
                             on a random square of V1, which can be a dragon's lair: read
                             stealth first
    go_home(g)               walk home and go in.  With the cure in the pack this ends the
                             game: ok, why "won", "outcome" (with the score).  Without:
                             why no_cure, "mobuls_left".  too_late (nothing pressed) once
                             the time is up, when going in is death with or without the cure
    to_town(g)               from dungeon level 1: walk out to town (take_stairs up)

Every function returns {"ok", "why", "gold", "bank", "hp", "level", "adjacent",
"pending"} plus its own facts ("outcome" too once the game has ended: why is then
"over").  "why" is "done" or the reason it stopped:
  not_ready      the game is not waiting for a command and act.dismiss could not get
                 it there (a number, a direction, an altar's question)
  monster_adjacent   a monster is next to you: no walk is begun (no turn is spent) and
                 no shop opens.  Deal with it first (fight, flee).  Only to_town
                 walks all the same, as take_stairs does
  a travel_to result   the walk stopped: monster_appeared, attacked, hurt, not_found
                 (the building is not on this level)...; its own words when it
                 would not start ("You are blind and cannot see the map...")
  no_prompt      arrived, but the building did not ask to be entered (time is stopped)
  prompt         inside, the game asked something else than expected: nothing more was
                 pressed, see "pending" and act.pending
  taxes          (bank) the account is frozen: "owed" is what the LRS wants
  bad_amount     (bank) more than you have: that part was skipped, the rest was done
A question already waiting on the map as a function starts is answered "stay here" /
"ignore" (act.dismiss), unless it is the question of the building wanted; a shop's
menu is left with escape (its question without an escape is not_ready).  Standing on
the building already costs one turn (the game only asks again after a turn there).
No time passes inside a building except at the college.
"""

import re

from . import act

# travel_to target -> the words of the building's own arrival message
PLACES = {"trading_post": "trading Post", "bank": "bank of Ularn", "lrs": "LRS office",
          "college": "College of Ularn", "home": "your way home",
          "entrance": "the dungeon entrance", "volcano": "a volcanic shaft leaning downward"}
COURSE_COST = 250
COURSES = {     # letter: (name, mobuls it takes, what it gives, the course to take first)
    "a": ("Fighter's Training I", 10, "STR +2, CON +1", None),
    "b": ("Fighter's Training II", 15, "STR +2, CON +2", "a"),
    "c": ("Introduction to Wizardry", 10, "INT +2", None),
    "d": ("Applied Wizardry", 20, "INT +2", "c"),
    "e": ("Behavioral Psychology", 10, "CHA +3", None),
    "f": ("Faith for Today", 10, "WIS +2", None),
    "g": ("Contemporary Dance", 10, "DEX +3", None),
    "h": ("History of Ularn", 5, "INT +1", None)}
BANK_WISH = ["d", "w", "s", "<esc>"]


def _lines(g):
    return [l.strip() for l in g.screen().split("\n") if l.strip()]


def _adjacent(b):
    return [m["name"] for m in b["monsters"] if m["distance"] <= 1]


def _out(g, ok, why, **facts):
    b = g.brief()
    out = {"ok": ok, "why": why, "gold": b["gold"], "bank": b["bank"], "hp": b["hp"],
           "level": b["level"], "adjacent": _adjacent(b), "pending": act.pending(g)["kind"]}
    if "outcome" in b:
        out["outcome"] = b["outcome"]
        if why != "won":
            out.update(ok=False, why="over")
    out.update(facts)
    return out


def _ready(g):
    """None once the game waits for a command, else why it does not."""
    r = act.dismiss(g)
    # "i" means ignore only on the map: at the bank's "Which stone" it sells pack item i
    if r["pending"] == "question" and act.pending(g)["display"] == "map":
        r = act.dismiss(g, ignore=True)
    return None if r["ok"] else "over" if r["why"] == "over" else "not_ready"


def _goto(g, place, key="g"):
    """Walk to a building until it asks its question (key is the answer that goes
    in; it is not pressed).  Returns None, or why the question is not there."""
    def asked():
        b = g.brief()
        return (b["input"].get("answers") == [key, "i", "<esc>"]
                and PLACES[place] in " ".join(b["messages"][-2:]))

    if asked():
        return None
    why = _ready(g)
    if why:
        return why
    if _adjacent(g.brief()):     # travel_to would walk on until the monster hurts you
        return "monster_adjacent"
    r = g.call("travel_to", target=place)
    result = r.get("report", {}).get("result") or r.get("note", "travel_failed")
    if result != "arrived":
        return result
    if not asked() and not _adjacent(r["brief"]):
        g.keys(".")     # standing on it already: a turn spent there asks again
    return None if asked() else "monster_adjacent" if _adjacent(g.brief()) else "no_prompt"


def sell(g, names, quote=False):
    names = [names] if isinstance(names, str) else list(names)
    inv = {l[0]: l for l in g.state()["inventory"]}
    picks, done, failed = [], [], []
    for name in names:
        letter = next((x for x in act.find(g, name) if x not in [p[1] for p in picks]), None)
        if letter:
            picks.append((name, letter))
        else:
            failed.append({"name": name, "item": None, "why": "no_item"})
    facts = {"offers" if quote else "sold": done, "failed": failed}
    why = _goto(g, "trading_post") if picks else "no_item"
    if why:
        return _out(g, False, why, **facts)
    g.keys("g")
    for name, letter in picks + [(None, "<esc>")]:      # the last key leaves
        if "sell to us" not in act.pending(g)["prompt"]:
            return _out(g, False, "prompt", **facts)
        gold = g.keys(letter)["brief"]["gold"]
        if name is None:
            break
        p = act.pending(g)
        offer = re.search(r"is worth (\d+) gold", p["prompt"])
        if offer and "y" in p["answers"]:
            got = g.keys("n" if quote else "y")["brief"]["gold"] - gold
            done.append({"name": name, "item": inv[letter], "offer": int(offer.group(1)),
                         "gold": got})
        else:               # the post's reason is the line above its question, asked again
            failed.append({"name": name, "item": inv[letter], "why": _lines(g)[-2]})
    return _out(g, not failed, "refused" if failed else "done", **facts)


def bank(g, deposit=None, withdraw=None, sell_gems=False):
    facts = {"stones": [], "sold": [], "deposited": 0, "withdrawn": 0, "interest": 0}
    why = _goto(g, "bank")
    if why:
        return _out(g, False, why, **facts)
    was = g.brief()["bank"]
    facts["interest"] = g.keys("g")["brief"]["bank"] - was
    p, text = act.pending(g), g.screen()
    if p["answers"] == ["<esc>"]:
        owed = re.search(r"owe (\d+) gp", text)
        g.keys("<esc>")
        return _out(g, False, "taxes", owed=int(owed.group(1)) if owed else None, **facts)
    if "appraise" in p["prompt"]:       # the Eye of Larn: it is sold as a stone, or not at all
        g.keys("n")
    facts["stones"] = [{"item": "%s) %s" % (a, n), "value": int(v)} for a, n, v in
                       re.findall(r"(?<![(\w])([a-z])\) (.+?) {2,}(\d+)", text)]

    def wish(key, question, answer):
        """One transaction; False when the bank did not ask what was expected."""
        if act.pending(g)["answers"] != BANK_WISH:
            return False
        g.keys(key)
        if question not in act.pending(g)["prompt"]:
            return False
        g.keys(answer)
        return True

    bad = None
    for s in facts["stones"] if sell_gems else []:
        # "Which stone" takes no z and has no way out but a letter
        if s["item"][0] == "z" or not s["value"] or (
                "Eye of Larn" in s["item"] and sell_gems != "eye"):
            continue
        gold = g.brief()["gold"]
        if not wish("s", "Which stone", s["item"][0]):
            return _out(g, False, "prompt", **facts)
        facts["sold"].append({"item": s["item"], "gold": g.brief()["gold"] - gold})
    for key, amount, purse, fact in (("d", deposit, "gold", "deposited"),
                                     ("w", withdraw, "bank", "withdrawn")):
        have = g.brief()[purse]
        n = have if amount == "all" else amount
        if n is None:
            continue
        if not 0 <= n <= have:
            bad = "bad_amount"
            continue
        if n and not wish(key, "How much", "%d<enter>" % n):
            return _out(g, False, "prompt", **facts)
        facts[fact] = have - g.brief()[purse]
    if act.pending(g)["answers"] != BANK_WISH:
        return _out(g, False, "prompt", **facts)
    g.keys("<esc>")
    return _out(g, not bad, bad or "done", **facts)


def pay_taxes(g):
    why = _goto(g, "lrs")
    if why:
        return _out(g, False, why)
    gold = g.keys("g")["brief"]["gold"]

    def owed():
        m = re.search(r"You presently owe (\d+) gp", g.screen())
        return int(m.group(1)) if m else 0

    before = owed()
    if act.pending(g)["answers"] != ["p", "<esc>"]:
        return _out(g, False, "prompt", owed_before=before)
    if min(before, gold):
        g.keys("p")
        if act.pending(g)["kind"] != "number":
            return _out(g, False, "prompt", owed_before=before)
        g.keys("%d<enter>" % min(before, gold))
    after = owed()
    g.keys("<esc>")
    why = "short" if after else "done" if before else "nothing_owed"
    return _out(g, not after, why, owed_before=before, paid=before - after, owed=after)


def _shop(g, items):
    """The buy skill, once the game waits for a command."""
    why = _ready(g) or ("monster_adjacent" if _adjacent(g.brief()) else None)
    if why:
        return why, {}
    r = g.call("buy", items=items)
    rep = r.get("report", {})
    return rep.get("result", r.get("note", "failed")), rep


def buy(g, items):
    items = [items] if isinstance(items, str) else list(items)
    why, rep = _shop(g, items) if items else ("done", {})
    bought, failed = rep.get("bought", []), rep.get("failed", [])
    ok = why == "done" and not failed
    return _out(g, ok, "not_all" if why == "done" and failed else why,
                bought=bought, failed=failed)


def price_list(g):
    why, rep = _shop(g, [])
    return _out(g, why == "listed", "done" if why == "listed" else why,
                stock=rep.get("stock", []))


def college(g, course):
    key = str(course).strip().lower()
    hits = [k for k, c in COURSES.items() if key in (k, c[0].lower())] or \
           [k for k, c in COURSES.items() if len(key) > 1 and key in c[0].lower()]
    if len(hits) != 1:
        return _out(g, False, "unknown_course")
    letter = hits[0]
    name, mobuls, _, first = COURSES[letter]
    facts = {"course": name, "mobuls": mobuls, "message": "", "changed": {}}
    if g.brief()["gold"] < COURSE_COST:
        return _out(g, False, "no_gold", **facts)
    why = _goto(g, "college")
    if why:
        return _out(g, False, why, **facts)
    g.keys("g")
    if act.pending(g)["answers"] != list("abcdefgh") + ["<esc>"]:
        return _out(g, False, "prompt", **facts)
    listed = re.findall(r"^\s*([a-h])\)  ", g.screen(), re.M)    # a course taken is not listed
    st = g.state()
    why = ("taken" if letter not in listed else "prerequisite" if first in listed else
           "no_time" if st["turns"] + 100 * mobuls > st["time"]["turn_limit"] else None)
    if not why:
        st = st["stats"]
        g.keys(letter)
        now = g.state()["stats"]
        facts.update(message=_lines(g)[-1],
                     changed={k: [st[k], now[k]] for k in st if st[k] != now[k]})
        if now["gold"] != st["gold"] - COURSE_COST:
            why = facts["message"]
    g.keys("<esc>")
    return _out(g, not why, why or "done", **facts)


def shaft_risk(g):
    why = _ready(g)
    if why:
        return _out(g, False, why)
    b = g.keys("g")["brief"]        # the pack's weight: no turn passes
    m = re.search(r"weighs (\d+) pound", " ".join(b["messages"][-1:]))
    if not m:
        return _out(g, False, "prompt")
    weight, limit = int(m.group(1)), 45 + 3 * g.state()["stats"]["str"]
    slips = weight > limit
    return _out(g, True, "done", weight=weight, limit=limit, slips=slips,
                damage=[31, 50] if slips else [0, 0])


def _descend(g, place, key, **facts):
    b = g.brief()
    why = _goto(g, place, key)
    if why:
        return _out(g, False, why, **facts)
    now = g.keys(key)["brief"]
    ok = now["lvl"] != b["lvl"]
    return _out(g, ok, "done" if ok else "refused", hurt=max(0, b["hp"] - now["hp"]),
                monsters=now["monsters"], **facts)


def enter_dungeon(g):
    return _descend(g, "entrance", "g")


def enter_volcano(g, risk=False):
    r = shaft_risk(g)
    if not r["ok"]:
        return r
    if r["slips"] and (not risk or r["hp"] <= 50):
        return dict(r, ok=False, why="would_slip" if r["hp"] > 50 else "would_die")
    return _descend(g, "volcano", "c", **{k: r[k] for k in ("weight", "limit", "slips", "damage")})


def go_home(g):
    why = _goto(g, "home")
    if why:
        return _out(g, False, why)
    st = g.state()
    if st["turns"] > st["time"]["turn_limit"]:
        g.keys("i")
        return _out(g, False, "too_late")
    b = g.keys("g")["brief"]
    if "outcome" in b:
        won = b["outcome"]["won"]
        return _out(g, won, "won" if won else "over")
    g.keys("<esc>")
    return _out(g, False, "no_cure", mobuls_left=b["mobuls_left"])


def to_town(g):
    why = _ready(g)
    b = g.brief()
    if not why and b["lvl"] != 1:
        why = "not_on_level_1"
    if why:
        return _out(g, False, why)
    r = g.call("take_stairs", direction="up")
    result = r.get("report", {}).get("result", r.get("note", "failed"))
    ok = result == "changed_level"
    return _out(g, ok, "done" if ok else result, hurt=max(0, b["hp"] - r["brief"]["hp"]))

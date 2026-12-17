#!/usr/bin/env python3
"""DND store / trading post reference for pyularn (reads rule tables only, never game state).

Run from the repo root:
  USER=agent PYTHONPATH=. python3 swarm/tools/shop.py list                 # every row: page, key, price, stock, resale
  USER=agent PYTHONPATH=. python3 swarm/tools/shop.py keys stealth*2 "hold monsters*2" teleport*2 lance
        # keys to type on the store square (g ... Esc), total cost, pack slots needed
  USER=agent PYTHONPATH=. python3 swarm/tools/shop.py book 16              # spells a book of that level can teach
"""
import sys

from pyularn import itm, potion, scroll, spell, store

PAGE = 26  # rows per store page (player.IVENSIZE, store.py:258-284)


def rows():
    store._init_itm()
    out = []
    for i, t in enumerate(store.itm):
        if t.obj == itm.OPOTION:
            name = "potion of" + potion.potionname[t.arg]
        elif t.obj == itm.OSCROLL:
            name = "scroll of" + scroll.scrollname[t.arg]
        else:
            name = itm.objectname[t.obj]
        out.append((i, name, t))
    return out


def cmd_list():
    print("%-3s %-4s %-32s %7s %3s %7s" % ("row", "key", "item", "price", "qty", "resale"))
    for i, name, t in rows():
        key = "%d%s" % (i // PAGE + 1, chr(ord("a") + i % PAGE))
        plus = (" +%d" % t.arg) if t.arg and t.obj not in (itm.OPOTION, itm.OSCROLL) else ""
        print("%-3d %-4s %-32s %7d %3d %7d" % (i, key, name + plus, t.price * 10, t.qty,
                                               store.item_value(t.obj, t.arg)))
    print("key = page number then letter; Space turns the page (4 pages, wraps); qty 0 = never sold, found only")


def cmd_keys(wants):
    table = rows()
    picks = []
    for w in wants:
        name, _, n = w.partition("*")
        n = int(n or 1)
        hits = [r for r in table if name.lower() in r[1].lower() and r[2].qty > 0]
        exact = [r for r in hits if r[1].lower().endswith(name.lower())]
        hits = exact if len(exact) == 1 else hits
        if len(hits) != 1:
            raise SystemExit("%r matches %s" % (name, [r[1] for r in hits] or "nothing in stock"))
        i, full, t = hits[0]
        if n > t.qty:
            raise SystemExit("%s: only %d in stock (the store never restocks)" % (full, t.qty))
        picks.append((i, full, t, n))
    picks.sort()
    keys, page, cost, slots = "g", 0, 0, 0
    for i, full, t, n in picks:
        keys += " " * ((i // PAGE - page) % 4) + chr(ord("a") + i % PAGE) * n
        page = i // PAGE
        cost += t.price * 10 * n
        slots += n
    print("keys :", repr(keys + "\x1b"))
    print("cost : %d gold, %d pack slots (limit 15 + level//2, max 26)" % (cost, slots))
    for i, full, t, n in picks:
        print("  %dx %-30s %7d each" % (n, full, t.price * 10))


def cmd_book(lev):
    lev = min(int(lev), 20)
    if lev <= 3:
        ids = range(0, max(spell.splev[lev], 1) + 1)          # scroll.py:255-258
    else:
        ids = range(10, max(spell.splev[lev] - 9, 1) + 10)    # scroll.py:265-266
    print("book of level %d: 1 in %d each of: %s" % (lev, len(ids), " ".join(spell.spelcode[i] for i in ids)))
    print("sells unread for %d; 10%% of reads also give INT +1" % store.item_value(itm.OBOOK, lev))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["list"]:
        cmd_list()
    elif a[:1] == ["keys"] and len(a) > 1:
        cmd_keys(a[1:])
    elif a[:1] == ["book"] and len(a) == 2:
        cmd_book(a[1])
    else:
        raise SystemExit(__doc__)

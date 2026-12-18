#!/usr/bin/env python3
"""Score and wealth calculator for pyularn (reads rule tables only, never game state).

Run from the repo root:
  USER=agent PYTHONPATH=. python3 swarm/tools/wealth.py table            # value of every sellable item kind
  USER=agent PYTHONPATH=. python3 swarm/tools/wealth.py value chest 16   # trading-post value of one item
  USER=agent PYTHONPATH=. python3 swarm/tools/wealth.py score --gold 2000000 --exp 340000000 [--hard 0] [--direct] [--lose]
  USER=agent PYTHONPATH=. python3 swarm/tools/wealth.py bank 600000 50 400   # balance, mobul in, mobul out
  USER=agent PYTHONPATH=. python3 swarm/tools/wealth.py eye 12000        # bank price of the Eye at gtime
"""
import argparse

from pyularn import itm, store
from pyularn.header import cdiv

CAP = 500000  # item_value stops adding plusses once the value reaches this (store.py:926)


def kinds():
    store._init_itm()
    seen = []
    for t in store.itm:
        if t.obj not in (itm.OPOTION, itm.OSCROLL) and t.obj not in seen:
            seen.append(t.obj)
    return seen


def prayers(frm, to):
    """Expected paid prayers to take a wielded item from +frm to +to (0.25/prayer below +9, 0.025 after)."""
    return sum(4 if p < 9 else 40 for p in range(frm, to))


def find(name):
    hits = [o for o in kinds() if name.lower() in itm.objectname[o].lower()]
    if len(hits) != 1:
        raise SystemExit("item name matches %s" % [itm.objectname[o] for o in hits])
    return hits[0]


def score(gold, exp, hard, direct, win):
    """scores.calc_score: gold = carried + bank + item values (empty slot = -1 each)."""
    g = gold + 100000 * hard if win else gold - cdiv(gold, 10)
    if win and direct:      # never set foot on DL1-15
        g *= 2
    return cdiv(g, 2) + exp  # stupidity_penalty is always on


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("table")
    v = sub.add_parser("value"); v.add_argument("name"); v.add_argument("plus", type=int)
    s = sub.add_parser("score")
    s.add_argument("--gold", type=int, default=0); s.add_argument("--exp", type=int, default=0)
    s.add_argument("--hard", type=int, default=0); s.add_argument("--direct", action="store_true")
    s.add_argument("--lose", action="store_true")
    b = sub.add_parser("bank"); b.add_argument("balance", type=int); b.add_argument("m_in", type=int); b.add_argument("m_out", type=int)
    e = sub.add_parser("eye"); e.add_argument("gtime", type=int)
    a = ap.parse_args()

    if a.cmd == "table":
        print("%-32s %7s %8s %8s  %s" % ("item", "shop", "sell +0", "sell +9", "plus at cap -> value (prayers from +0)"))
        for o in kinds():
            n = next(n for n in range(60) if store.item_value(o, n) >= CAP)
            price = next(t.price for t in store.itm if t.obj == o) * 10
            print("%-32s %7d %8d %8d  +%d -> %d (%d)" % (itm.objectname[o], price, store.item_value(o, 0),
                                                           store.item_value(o, 9), n, store.item_value(o, n), prayers(0, n)))
    elif a.cmd == "value":
        o = find(a.name)
        print(itm.objectname[o], "%+d" % a.plus, "->", store.item_value(o, a.plus))
    elif a.cmd == "score":
        print(score(a.gold, a.exp, a.hard, a.direct, not a.lose))
    elif a.cmd == "bank":
        bal = a.balance
        for _ in range(max(0, a.m_out - a.m_in)):
            if not 0 < bal < store.BANKLIMIT:
                break
            bal += cdiv(bal, 877)
        print(bal)
    elif a.cmd == "eye":
        print(max(50000, 250000 - cdiv(a.gtime * 7, 100) * 100))


if __name__ == "__main__":
    assert score(1000585, 5000, 0, True, True) == 1005585   # lab3 cross-check against scores.calc_score
    assert score(1000585, 5000, 3, False, True) == 655292
    assert score(1000585, 5000, 0, False, False) == 455263
    main()

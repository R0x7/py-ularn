"""Route planning, careful walking and the canned-map matcher.  g is a
pyularn.lab.Game or Local.  A square is (x, y); wherever one is wanted, a dict with
"x" and "y" (what nearest returns, an entry of state["objects"]) does as well.

    grid(g)      -> {"level", "pos", "cells", "objects", "monsters", "rows"}: the level as
                 you know it.  cells[y][x] (17 rows of 67) is the kind of each square:
                 unknown, wall, floor, door (closed), open_door, exit (the way out of
                 DL1 at 33,16: stepping there is leaving for town), or an object's kind:
                 altar pit trap sphere stairs_up stairs_down elevator_up elevator_down
                 fountain throne statue mirror gold item shaft_down shaft_up entrance
                 building.  objects and monsters are {(x, y): name}; a square with a
                 monster on it has the kind of the object under it, else floor (a guess).
                 rows is state["map"] as it is.
    path(g, to, avoid=AVOID, through_walls=False, prefer_walls=False, layout=None)
                 -> the squares to step on, first step first, `to` last; [] when you
                 stand there; None when there is no route, or `to` is None (nearest
                 found nothing).  Cheapest route over known squares: 1 a step, 5 onto
                 a square that asks a question (item, stairs, fountain...), 4 more
                 next to a monster.  Squares whose kind is in
                 `avoid` are never crossed ("monster": squares with a visible monster),
                 but `to` itself may be anything known.  through_walls routes through
                 wall squares too (walk-through-walls must be running to walk it);
                 prefer_walls does that and makes every non-wall step cost 50 more, so
                 the route touches floor as little as possible.  layout is 17 strings
                 (umap's "rows") read in place of the squares you do not know yet.
    walk(g, squares, avoid=AVOID, beside_monsters=False, watch=(), min_turns=3,
         max_steps=200)
                 -> {"ok", "why", "steps", "pos", "left", "hp", "messages"} plus the
                 facts of the stop.  Presses one move key per square of a path, and
                 looks at each square before stepping on it.  ok and why "arrived" at
                 the last square (with "prompt": the answers the game waits for, when
                 that square asks a question).  Squares at the head of the list that
                 you already stand on are skipped.  Stops WITHOUT pressing on: no_route
                 (squares is None), not_ready (the game is not waiting for a command),
                 over, blind, confused, not_adjacent (next square is not next to you),
                 monster_ahead, monster_near (a monster next to you or to the next
                 square, even one you walk away from, unless beside_monsters; "ahead"
                 names them), unknown_ahead, unsafe_ahead (its kind is in avoid;
                 "ahead" tells the kind), no_wall_walk (a wall and no Wall-Walk running),
                 effect_low ("effect", "turns": a watched effect has less than
                 min_turns left; watch is a tuple of effect names as state
                 "effect_turns" has them, such as "Hold Monst", "Stealth", "Wall-Walk",
                 or a dict name -> minimum), max_steps.  Stops AFTER a step on: over,
                 level_changed ("level"), fought (a "You hit" or "You missed" message:
                 something you may not see stands on the next square, and a hold is
                 broken: do not step there again), hurt (HP went down: a trap or an
                 attack; "attacked_by" names who), attacked (a miss; "attacked_by"),
                 blocked (you did not move), moved_wrong (you are somewhere else),
                 prompt (a question on a square before the last; "prompt" has the
                 answers).  left is the squares not reached; messages the lines the
                 last step added.  A step takes about 25 ms.
                 Only monsters the map shows count, and only next to you or to the
                 next square: one that comes out of the dark, or is invisible, gets
                 its first hit in before the walk stops.
                 A closed door (take "door" out of avoid) asks (o)pen or (i)gnore,
                 and both an ignore and a try that failed (6 in 11) put you back on
                 the square you came from: after the answer go on with
                 walk(g, [r["pos"]] + r["left"], ...), which steps onto the door
                 again if it is still shut.  A failed try can also shock you or add
                 Aggravate.
    umap(g)      -> {"ok", "why", "level", "known", "maps"}: the canned maps of
                 pyularn/data/Umaps that agree with every square you know (the game
                 uses them as they are, never mirrored or turned; DL15 and V5 always
                 are one, other levels half the time).  known is the number of squares
                 compared.  ok and why "matched" when exactly one map fits; else why is
                 "ambiguous" (several fit: learn more of the level), "few_known" (one
                 fits but under 40 squares are known, and a maze can fit one by chance:
                 not said on DL15 and V5) or "maze" (none fits: a generated level, sure
                 whatever is known).  The 3x3 squares you see on arriving seldom
                 settle it (1 maze in 3 still fits some map); walking on, a maze
                 shows by about 30 known squares and a map is named at 40 to 120; a
                 magic mapping always settles it.  Each map is {"index", "rows"
                 (17 strings: # wall, D door, the rest floor), "mismatches"
                 (walls dug or made since: 1 square in 50 is let through), "cure" (the
                 "!" square, on V5 only, else None: Lucifer stands on it), "eye" (the
                 "~" square, on DL15 only, else None: a demon prince stands on it),
                 "doors", "lairs" (the "." squares: a monster was put asleep on each,
                 from DL11 down and in the volcano), "loot" (the "-" squares: an item
                 was put on each), "pockets" (lists of squares: the areas cut off from
                 the largest one by walls with no door; stairs can be in one)}.
                 Stairs, traps and other things are placed at random.
    nearest(g, kind) -> {"x", "y", "kind", "name", "distance"} or None: the nearest
                 known thing whose kind is `kind` or whose name contains it ("door",
                 "stairs_up", "altar", "potion", "chest"), by straight distance
                 (diagonal steps count 1), not by route.

path and walk agree on what is unsafe: AVOID is altar, trap, pit, door, monster,
both elevators, sphere and exit.  Pass a shorter tuple to cross one on purpose (a pit
to fall through, a door to open: its question stops the walk as "prompt").
"""

import heapq
import os

W, H = 67, 17
KEYS = {(0, -1): "k", (0, 1): "j", (1, 0): "l", (-1, 0): "h",
        (1, -1): "u", (-1, -1): "y", (1, 1): "n", (-1, 1): "b"}
AVOID = ("altar", "trap", "pit", "door", "monster", "elevator_up", "elevator_down", "sphere", "exit")
KINDS = {
    "a holy altar": "altar", "a pit": "pit", "a sphere of annihilation": "sphere", "gold": "gold",
    "a teleport trap": "trap", "an arrow trap": "trap", "a dart trap": "trap", "a trapdoor": "trap",
    "a staircase leading upwards": "stairs_up", "a staircase going down": "stairs_down",
    "an elevator going up": "elevator_up", "an elevator going down": "elevator_down",
    "a bubbling fountain": "fountain", "a dead fountain": "fountain", "a mirror": "mirror",
    "a great marble statue": "statue", "a handsome, jewel-encrusted throne": "throne",
    "a massive throne": "throne", "a volcanic shaft leaning downward": "shaft_down",
    "the base of a volcanic shaft": "shaft_up", "the dungeon entrance": "entrance",
    "the College of Larn": "building", "the DND store": "building", "your home": "building",
    "the 8th branch of the Bank of Larn": "building", "the Bank of Larn": "building",
    "the local trading post": "building", "the Larn Revenue Service": "building",
    "Dealer McDope's Pad": "building",
}
FREE = ("floor", "open_door", "gold")     # stepping there asks nothing


def _xy(sq):
    return (sq["x"], sq["y"]) if isinstance(sq, dict) else tuple(sq)


def _grid(st):
    cells = [[{" ": "unknown", "#": "wall", "D": "door", "O": "open_door"}.get(ch, "floor")
              for ch in row] for row in st["map"]]
    objects = {(o["x"], o["y"]): o["name"] for o in st["objects"]}
    monsters = {(m["x"], m["y"]): m["name"] for m in st["monsters"]}
    for x, y in monsters:
        cells[y][x] = "floor"       # its letter (D, O...) is not a door
    for (x, y), name in objects.items():
        cells[y][x] = KINDS.get(name, "item")
    if st["dungeon_level"] == "1":
        cells[H - 1][33] = "exit"
    return {"level": st["dungeon_level"], "pos": (st["position"]["x"], st["position"]["y"]),
            "cells": cells, "objects": objects, "monsters": monsters, "rows": st["map"]}


def grid(g):
    return _grid(g.state())


def path(g, to, avoid=AVOID, through_walls=False, prefer_walls=False, layout=None):
    if to is None:
        return None
    G = _grid(g.state())
    start, goal = G["pos"], _xy(to)
    cells, monsters = G["cells"], G["monsters"]
    shy = "monster" in avoid
    near = {(x + dx, y + dy) for x, y in monsters for dx, dy in KEYS} if shy else ()

    def cost(sq):
        x, y = sq
        if not (0 <= x < W and 0 <= y < H):
            return None
        kind = cells[y][x]
        if kind == "unknown" and layout:
            kind = {"#": "wall", "D": "door"}.get(layout[y][x], "floor")
        if kind == "unknown":
            return None
        if kind == "wall":
            return 1 if through_walls or prefer_walls else None
        if sq != goal and (kind in avoid or shy and sq in monsters):
            return None
        return (1 if kind in FREE else 5) + (50 if prefer_walls else 0) + (4 if sq in near else 0)

    best, came, heap = {start: 0}, {}, [(0, start)]
    while heap:
        d, sq = heapq.heappop(heap)
        if sq == goal:
            break
        if d > best[sq]:
            continue
        for dx, dy in KEYS:
            nxt = (sq[0] + dx, sq[1] + dy)
            c = cost(nxt)
            if c is not None and d + c < best.get(nxt, 1 << 30):
                best[nxt], came[nxt] = d + c, sq
                heapq.heappush(heap, (d + c, nxt))
    if goal not in best:
        return None
    route = []
    while goal != start:
        route.append(goal)
        goal = came[goal]
    return route[::-1]


def _new(before, after):
    """The lines a key added to the messages (the screen keeps the old ones)."""
    for j in range(len(before) + 1):
        if before[j:] == after[:len(before) - j]:
            return after[len(before) - j:]


def _attacks(b):
    """(name, seen) -> the turn of its last attack, from a state or a brief."""
    turn = b.get("turns", b.get("turn"))
    return {(a["name"], a["seen"]): turn - a["turns_ago"] for a in b.get("attacked_by", ())}


def walk(g, squares, avoid=AVOID, beside_monsters=False, watch=(), min_turns=3, max_steps=200):
    st = g.state()
    left = None if squares is None else [_xy(s) for s in squares]
    steps, pos, hp, new = 0, (st["position"]["x"], st["position"]["y"]), st["stats"]["hp"], []

    def out(why, **facts):
        return dict(facts, ok=why == "arrived", why=why, steps=steps, pos=pos, left=left,
                    hp=hp, messages=new)

    if left is None:
        return out("no_route")
    if "outcome" in st:
        return out("over")
    if st["input"]["kind"] != "command":
        return out("not_ready")
    while left and left[0] == pos:      # a door that opened, a route that names its start
        left = left[1:]
    while left:
        if steps:
            st = g.state()
        G = _grid(st)
        sq = left[0]
        kind = G["cells"][sq[1]][sq[0]] if 0 <= sq[0] < W and 0 <= sq[1] < H else "unknown"
        turns = st["effect_turns"]
        if steps >= max_steps:
            return out("max_steps")
        for bad in ("Blind", "Confused"):   # cannot see the square, or cannot aim the step
            if bad in turns:
                return out(bad.lower())
        if (sq[0] - pos[0], sq[1] - pos[1]) not in KEYS:
            return out("not_adjacent")
        if sq in G["monsters"]:
            return out("monster_ahead", ahead=G["monsters"][sq])
        if not beside_monsters:
            beside = [name for (x, y), name in G["monsters"].items()
                      if min(max(abs(x - a), abs(y - b)) for a, b in (sq, pos)) <= 1]
            if beside:
                return out("monster_near", ahead=beside)
        if kind == "unknown":
            return out("unknown_ahead")
        if kind in avoid:
            return out("unsafe_ahead", ahead=kind)
        if kind == "wall" and "Wall-Walk" not in turns:
            return out("no_wall_walk")
        for name in watch:
            need = watch[name] if isinstance(watch, dict) else min_turns
            have = turns.get(name, 0)
            if have != "permanent" and have < need:
                return out("effect_low", effect=name, turns=have)

        b = g.keys(KEYS[(sq[0] - pos[0], sq[1] - pos[1])])["brief"]
        steps += 1
        was, pos, new = pos, (b["x"], b["y"]), _new(st["messages"], b["messages"])
        hurt, hp = b["hp"] < hp, b["hp"]
        if pos == sq:
            left = left[1:]
        before = _attacks(st)
        attacked = [name for (name, seen), turn in _attacks(b).items()
                    if turn > before.get((name, seen), -1)]
        if "outcome" in b:
            return out("over", outcome=b["outcome"])
        if b["lvl"] != st["level_index"]:
            return out("level_changed", level=b["level"])
        if any("You hit" in m or "You missed" in m for m in new):
            return out("fought", attacked_by=attacked)
        if hurt or attacked:
            return out("hurt" if hurt else "attacked", attacked_by=attacked)
        if pos != sq:
            return out("blocked" if pos == was else "moved_wrong")
        if b["input"]["kind"] != "command":
            return out("prompt" if left else "arrived", prompt=b["input"].get("answers", []))
    return out("arrived")


def _maps():
    name = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "Umaps")
    with open(name) as f:
        lines = f.read().split("\n")
    # 18 lines a map; the game only ever picks one of the first 20
    return [[line.ljust(W)[:W] for line in lines[i:i + H]] for i in range(0, 20 * (H + 1), H + 1)]


def _pockets(rows):
    """The areas of a map that no door or floor joins to its largest area."""
    todo = {(x, y) for y in range(H) for x in range(W) if rows[y][x] != "#"}
    areas = []
    while todo:
        area, edge = [], [todo.pop()]
        while edge:
            x, y = edge.pop()
            area.append((x, y))
            for dx, dy in KEYS:
                if (x + dx, y + dy) in todo:
                    todo.discard((x + dx, y + dy))
                    edge.append((x + dx, y + dy))
        areas.append(sorted(area))
    return sorted(areas, key=lambda a: (-len(a), a))[1:]


def umap(g):
    G = _grid(g.state())
    level, cells = G["level"], G["cells"]
    skip = set(G["monsters"]) | {G["pos"]}      # what they stand on is not shown
    known = [(x, y) for y in range(H) for x in range(W)
             if cells[y][x] not in ("unknown", "exit") and (x, y) not in skip]
    maps = []
    for index, rows in enumerate(_maps()):
        # a wall must be a wall, a door must be a door, anything else must not be a wall
        wrong = sum((cells[y][x] == "wall") != (rows[y][x] == "#")
                    or cells[y][x] in ("door", "open_door") and rows[y][x] != "D" for x, y in known)
        if wrong > len(known) // 50:
            continue

        def where(ch):
            return [(x, y) for y in range(H) for x in range(W) if rows[y][x] == ch]

        maps.append({"index": index, "rows": rows, "mismatches": wrong,
                     "cure": (where("!") or [None])[0] if level == "V5" else None,
                     "eye": (where("~") or [None])[0] if level == "15" else None,
                     "doors": where("D"), "lairs": where("."), "loot": where("-"),
                     "pockets": _pockets(rows)})
    maps.sort(key=lambda m: m["mismatches"])
    why = ("maze", "matched", "ambiguous")[min(len(maps), 2)]
    if why == "matched" and len(known) < 40 and level not in ("15", "V5"):
        why = "few_known"       # DL15 and V5 are always canned: there one fit is the map
    return {"ok": why == "matched", "why": why, "level": level, "known": len(known), "maps": maps}


def nearest(g, kind):
    G = _grid(g.state())
    px, py = G["pos"]
    found = []
    for y in range(H):
        for x in range(W):
            k = G["cells"][y][x]
            name = G["objects"].get((x, y), k)
            if k not in ("unknown", "wall", "floor") and (
                    kind == k or (x, y) in G["objects"] and kind.lower() in name.lower()):
                found.append((max(abs(x - px), abs(y - py)), y, x, k, name))
    if not found:
        return None
    d, y, x, k, name = min(found)
    return {"x": x, "y": y, "kind": k, "name": name, "distance": d}

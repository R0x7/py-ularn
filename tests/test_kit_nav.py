"""pyularn.kit.nav on real seeded games in this process.  The scenarios are staged by
writing engine state (a painted arena, a monster, a level, what the player knows);
nav itself only presses keys and reads state.
Run: USER=agent python3 -m unittest tests.test_kit_nav"""

import os
import tempfile
import unittest

W, H = 67, 17


class NavTest(unittest.TestCase):
    def setUp(self):
        from pyularn import skills
        from pyularn.kit import nav
        self.old = {k: os.environ.get(k) for k in ("PYULARN_LAB", "PYULARN_HOME", "USER")}
        os.environ["PYULARN_LAB"] = tempfile.mkdtemp()
        self.nav, self.E = nav, skills.E
        self.p, self.itm, self.d = self.E.player, self.E.itm, self.E.dungeon
        self.g = None
        self.start(42)

    def tearDown(self):
        from pyularn import mcp_server
        mcp_server.SESSION.stop()
        for k, v in self.old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    # ------------------------------------------------------------ staging
    def start(self, seed):
        """A new game (the one before it is over), with a player that cannot die."""
        from pyularn import lab, mcp_server
        if self.g is not None:
            mcp_server.SESSION.stop()
        self.g = lab.Local("nav-%d" % seed, seed=seed)
        self.tough()
        return self.g

    def tough(self):
        self.p.c[self.p.HP] = self.p.c[self.p.HPMAX] = 9000

    def effect(self, name, turns):
        self.p.c[getattr(self.p, name)] = turns

    def arena(self, *rows):
        """Paint rows over the top left of the level, as the player knows it too, and
        stand on the @.  # wall, . floor, A altar, ^ arrow trap, P pit, D closed door,
        ! potion, * gold, space unknown floor."""
        d, itm, p = self.d, self.itm, self.p
        what = {"#": itm.OWALL, ".": itm.ONOTHING, "@": itm.ONOTHING, "A": itm.OALTAR,
                "^": itm.OTRAPARROW, "P": itm.OPIT, "D": itm.OCLOSEDDOOR, "!": itm.OPOTION,
                "*": itm.OGOLDPILE, " ": itm.ONOTHING}
        for y, row in enumerate(rows):
            for x, ch in enumerate(row):
                d.item[x][y] = what[ch]
                d.know[x][y] = itm.OUNKNOWN if ch == " " else what[ch]
                d.iarg[x][y] = 50 if ch == "*" else 0
                d.mitem[x][y].mon = 0
                if ch == "@":
                    p.playerx, p.playery = x, y

    def monster(self, x, y, kind="KOBOLD", awake=False):
        d = self.d
        d.mitem[x][y].mon = getattr(self.E.monster, kind)
        d.hitp[x][y] = 9000
        d.stealth[x][y] = d.STEALTH_SEEN | (d.STEALTH_AWAKE if awake else 0)

    def secret(self, x, y, obj):
        """Something at x, y the player does not know of."""
        self.d.item[x][y] = getattr(self.itm, obj)

    def level(self, lev, radius=99, calm=True):
        """Go to a level; know it within `radius` of the player; calm: no monsters and
        no hidden traps on it."""
        d, itm, p = self.d, self.itm, self.p
        if d.level != lev:
            d.newcavelevel(lev)
        hidden = (itm.OTRAPARROWIV, itm.OIVDARTRAP, itm.OIVTRAPDOOR, itm.OIVTELETRAP)
        for x in range(W):
            for y in range(H):
                if calm:
                    d.mitem[x][y].mon = 0
                    if d.item[x][y] in hidden:
                        d.item[x][y] = itm.ONOTHING
                near = max(abs(x - p.playerx), abs(y - p.playery)) <= radius
                d.know[x][y] = d.item[x][y] if near else itm.OUNKNOWN
        self.tough()

    def truth(self):
        """Which canned map the level really is, or None."""
        d, lev = self.d, self.d.level
        for i, rows in enumerate(self.nav._maps()):
            if all((d.item[x][y] == self.itm.OWALL) == (rows[y][x] == "#")
                   for y in range(H) for x in range(W) if (lev, x, y) != (1, 33, 16)):
                return i

    def pos(self):
        return (self.p.playerx, self.p.playery)

    def stopped(self, r, why, steps=None, **facts):
        self.assertEqual(r["why"], why, r)
        self.assertEqual(r["ok"], why == "arrived", r)
        self.assertEqual(r["pos"], self.pos(), r)
        if steps is not None:
            self.assertEqual(r["steps"], steps, r)
        for k, v in facts.items():
            self.assertEqual(r[k], v, r)
        return r

    def is_route(self, route, start, goal):
        self.assertEqual(route[-1], goal)
        for a, b in zip([start] + route, route):
            self.assertEqual(max(abs(a[0] - b[0]), abs(a[1] - b[1])), 1, (a, b))

    # ------------------------------------------------------------ grid, path, nearest
    def test_grid_and_nearest(self):
        nav, g = self.nav, self.g
        self.arena("##########",
                   "#@.!A^PD*#",
                   "##########")
        self.monster(2, 1, "DEMONPRINCE")      # not shown without the Eye
        G = nav.grid(g)
        self.assertEqual((G["level"], G["pos"]), ("H", (1, 1)))
        self.assertEqual((len(G["cells"]), len(G["cells"][0])), (H, W))
        self.assertEqual(G["cells"][1][:10], ["wall", "floor", "floor", "item", "altar", "trap",
                                              "pit", "door", "gold", "wall"])
        self.assertEqual(G["objects"][(3, 1)], "a magic potion")
        self.assertEqual(G["monsters"], {})
        self.assertEqual(G["rows"][1][:10], "#@.!A^PD*#")
        self.monster(7, 1, "REDDRAGON")        # a D that is not a door
        G = nav.grid(g)
        self.assertEqual(G["monsters"], {(7, 1): "red dragon"})
        self.assertEqual((G["rows"][1][7], G["cells"][1][7]), ("D", "floor"))
        self.d.mitem[7][1].mon = 0
        near = nav.nearest(g, "potion")
        self.assertEqual(near, {"x": 3, "y": 1, "kind": "item", "name": "a magic potion", "distance": 2})
        self.assertEqual(nav.nearest(g, "item"), near)
        self.assertEqual(nav.nearest(g, "altar")["x"], 4)
        self.assertEqual(nav.nearest(g, "trap")["x"], 5)
        self.assertEqual(nav.nearest(g, "pit")["x"], 6)
        self.assertEqual(nav.nearest(g, "door"), {"x": 7, "y": 1, "kind": "door", "name": "door",
                                                  "distance": 6})
        self.assertEqual(nav.nearest(g, "gold")["x"], 8)
        self.assertEqual(nav.nearest(g, "building")["kind"], "building")    # the town's own
        self.assertIsNone(nav.nearest(g, "chest"))
        self.assertIsNone(nav.path(g, nav.nearest(g, "chest")))             # nothing found: no route
        self.assertEqual(nav.path(g, near), [(2, 1), (3, 1)])               # a dict is a square

    def test_path_avoids(self):
        nav, g = self.nav, self.g
        for ch in "A^PD":
            self.arena("########",
                       "#@.%s..!#" % ch,
                       "########")
            self.assertIsNone(nav.path(g, (6, 1)), ch)
            self.assertEqual(nav.path(g, (6, 1), avoid=()), [(x, 1) for x in range(2, 7)], ch)
            self.assertEqual(nav.path(g, (3, 1)), [(2, 1), (3, 1)], ch)    # as the goal it is fine
        self.arena("#########",
                   "#@.A...!#",
                   "#.#####.#",
                   "#.......#",
                   "#########")
        route = nav.path(g, (7, 1))
        self.is_route(route, (1, 1), (7, 1))
        self.assertEqual(len(route), 8)
        self.assertNotIn((3, 1), route)
        self.assertEqual(nav.path(g, (1, 1)), [])
        self.assertIsNone(nav.path(g, (40, 12)))       # outside the arena's walls
        self.assertIsNone(nav.path(g, (0, 0)))         # a wall

    def test_path_and_monsters(self):
        nav, g = self.nav, self.g
        self.arena("##########",
                   "#@.......#",
                   "#........#",
                   "#........#",
                   "##########")
        self.assertEqual(nav.path(g, (8, 1)), [(x, 1) for x in range(2, 9)])
        self.monster(4, 1)
        route = nav.path(g, (8, 1))
        self.is_route(route, (1, 1), (8, 1))
        self.assertEqual(len(route), 7)                # no longer, but never next to it
        self.assertTrue(all(max(abs(x - 4), abs(y - 1)) > 1 for x, y in route), route)
        self.assertEqual(nav.path(g, (8, 1), avoid=()), [(x, 1) for x in range(2, 9)])
        self.assertEqual(nav.path(g, (4, 1)), [(2, 1), (3, 1), (4, 1)])    # as the goal

    def test_path_through_walls(self):
        nav, g = self.nav, self.g
        self.arena("#########",
                   "#@.###.!#",
                   "#########")
        self.assertIsNone(nav.path(g, (7, 1)))
        route = nav.path(g, (7, 1), through_walls=True)
        self.is_route(route, (1, 1), (7, 1))
        self.assertEqual(len(route), 6)
        route = [(x, 1) for x in range(2, 8)]
        self.stopped(nav.walk(g, route), "no_wall_walk", steps=1, left=route[1:])
        inside = nav.path(g, (7, 1), prefer_walls=True)
        self.is_route(inside, self.pos(), (7, 1))
        self.assertEqual([sq for sq in inside if self.d.item[sq[0]][sq[1]] != self.itm.OWALL], [(7, 1)])
        self.effect("WTW", 30)
        r = self.stopped(nav.walk(g, inside), "arrived", steps=len(inside), left=[])
        self.assertIn("i", r["prompt"])                # the potion's question

    def test_layout_fills_the_unknown(self):
        nav, g = self.nav, self.g
        self.arena("#######",
                   "#@.  .#",
                   "#######")
        self.assertIsNone(nav.path(g, (5, 1)))
        layout = ["#" * W, "#  # D#" + "#" * (W - 7)] + ["#" * W] * (H - 2)
        self.assertIsNone(nav.path(g, (5, 1), layout=layout))              # its wall at 3, 1
        self.assertEqual(len(nav.path(g, (5, 1), layout=layout, through_walls=True)), 4)
        layout[1] = "#     #" + "#" * (W - 7)
        route = nav.path(g, (5, 1), layout=layout)
        self.assertEqual(route, [(2, 1), (3, 1), (4, 1), (5, 1)])
        self.stopped(nav.walk(g, route), "arrived", steps=4)               # seen as it goes

    # ------------------------------------------------------------ walk
    def test_walk_stops_before_stepping(self):
        nav, g = self.nav, self.g
        corridor = ("########", "#@.....#", "#......#", "########")
        row = [(x, 1) for x in range(2, 7)]
        self.arena(*corridor)
        self.stopped(nav.walk(g, None), "no_route", steps=0, left=None)
        self.stopped(nav.walk(g, [(3, 1)]), "not_adjacent", steps=0, left=[(3, 1)])
        self.stopped(nav.walk(g, row, max_steps=2), "max_steps", steps=2, left=row[2:])

        self.arena(*corridor)
        self.effect("HOLDMONST", 100)
        self.monster(4, 2)
        self.stopped(nav.walk(g, row), "monster_near", steps=1, ahead=["kobold"], left=row[1:])
        self.stopped(nav.walk(g, row[1:], beside_monsters=True), "arrived", steps=4)

        self.arena(*corridor)
        self.monster(3, 1)
        self.stopped(nav.walk(g, row, beside_monsters=True), "monster_ahead", steps=1, ahead="kobold")
        self.stopped(nav.walk(g, row[1:], avoid=(), beside_monsters=True), "monster_ahead", steps=0)

        self.arena("########", "#.@....#", "########")     # one next to you, and you walk away from it
        self.monster(1, 1)
        self.stopped(nav.walk(g, row[1:]), "monster_near", steps=0, ahead=["kobold"], left=row[1:])
        self.stopped(nav.walk(g, [(2, 1)] + row[1:], beside_monsters=True), "arrived", steps=4)

        for ch, kind in (("A", "altar"), ("^", "trap"), ("P", "pit"), ("D", "door")):
            self.arena("########", "#@.%s...#" % ch, "########")
            self.stopped(nav.walk(g, row), "unsafe_ahead", steps=1, ahead=kind, left=row[1:])

        self.arena("########", "#@ ....#", "########")
        self.stopped(nav.walk(g, [(1, 0)]), "no_wall_walk", steps=0)
        self.stopped(nav.walk(g, row), "unknown_ahead", steps=0)
        self.effect("BLINDCOUNT", 5)
        self.stopped(nav.walk(g, row), "blind", steps=0)
        self.effect("BLINDCOUNT", 0)
        self.effect("CONFUSE", 5)
        self.stopped(nav.walk(g, row), "confused", steps=0)

    def test_walk_watches_effects(self):
        nav, g = self.nav, self.g
        self.arena("##########", "#@.......#", "##########")
        row = [(x, 1) for x in range(2, 9)]
        self.stopped(nav.walk(g, row, watch=("Stealth",)), "effect_low", steps=0, effect="Stealth", turns=0)
        self.effect("HOLDMONST", 6)
        self.effect("STEALTH", 99999)
        r = self.stopped(nav.walk(g, row, watch=("Stealth", "Hold Monst")), "effect_low", effect="Hold Monst")
        self.assertEqual((r["steps"], r["turns"]), (6 - 2, 2), r)
        r = self.stopped(nav.walk(g, r["left"], watch={"Hold Monst": 1, "Stealth": 500}), "effect_low",
                         steps=2, turns=0)
        self.stopped(nav.walk(g, r["left"], watch=("Stealth",)), "arrived", steps=1)

    def test_walk_questions_and_gold(self):
        nav, g = self.nav, self.g
        self.arena("########", "#@*!..!#", "########")
        route = nav.path(g, (6, 1))
        self.assertEqual(route, [(x, 1) for x in range(2, 7)])
        r = self.stopped(nav.walk(g, route), "prompt", steps=2, left=route[2:])
        self.assertIn("i", r["prompt"])
        self.assertEqual(g.brief()["gold"], 50)
        self.stopped(nav.walk(g, r["left"]), "not_ready", steps=0)      # nothing pressed
        g.keys("i")
        r = self.stopped(nav.walk(g, r["left"]), "arrived", steps=3, left=[])
        self.assertIn("i", r["prompt"])

        g.keys("i")
        self.arena("########", "#@.D...#", "########")                 # a door you chose to open
        route = nav.path(g, (6, 1), avoid=())
        r = self.stopped(nav.walk(g, route, avoid=()), "prompt", steps=2, left=route[2:])
        self.assertEqual((self.pos(), r["prompt"][:2]), ((3, 1), ["o", "i"]))
        g.keys("i")
        self.assertEqual(self.pos(), (2, 1))                            # put back before it
        self.stopped(nav.walk(g, r["left"], avoid=()), "not_adjacent", steps=0)

    def test_walk_opens_a_door(self):
        nav, g = self.nav, self.g
        self.arena("########", "#@.D...#", "########")
        route = nav.path(g, (6, 1), avoid=())
        r = self.stopped(nav.walk(g, route, avoid=()), "prompt", steps=2, left=route[2:])
        g.keys("i")                                 # ignored: back before it, as after a try that failed
        self.assertEqual(self.pos(), (2, 1))
        opened = 0
        for answer in range(60):                    # a try fails 6 times in 11
            r = nav.walk(g, [r["pos"]] + r["left"], avoid=())
            if r["why"] != "prompt":
                break
            self.stopped(r, "prompt", steps=1, left=route[2:], prompt=["o", "i", "<esc>"])
            g.keys("o")
            opened += self.pos() == (3, 1)
        self.stopped(r, "arrived", steps=3, left=[])
        self.assertEqual((self.pos(), opened, self.d.item[3][1]), ((6, 1), 1, self.itm.OOPENDOOR))
        self.assertEqual(g.state()["map"][1][:8], "#..O..@#")

    def test_walk_stops_when_hurt_or_fighting(self):
        nav, g = self.nav, self.g
        corridor = ("########", "#@.....#", "#......#", "########")
        row = [(x, 1) for x in range(2, 7)]
        self.arena("########", "#@.^...#", "########")
        r = self.stopped(nav.walk(g, row, avoid=()), "hurt", steps=2, left=row[2:])     # a trap you chose
        self.assertLess(r["hp"], 9000)
        self.assertIn("You are hit by an arrow!", r["messages"])

        self.arena(*corridor)
        self.tough()
        self.secret(2, 1, "OTRAPARROW")
        self.stopped(nav.walk(g, row), "hurt", steps=1, left=row[1:])

        self.arena(*corridor)
        self.tough()
        self.monster(3, 2, awake=True)
        r = nav.walk(g, row, beside_monsters=True)
        self.assertIn(r["why"], ("hurt", "attacked"), r)
        self.assertEqual((r["steps"], r["attacked_by"]), (1, ["kobold"]), r)
        self.d.mitem[3][2].mon = 0
        self.stopped(nav.walk(g, r["left"]), "arrived", steps=4)        # the old attack is not news

        self.arena(*corridor)
        self.effect("HOLDMONST", 100)
        self.monster(3, 1, "INVISIBLESTALKER")
        self.assertEqual(nav.grid(g)["monsters"], {})
        r = self.stopped(nav.walk(g, row), "fought", steps=2, left=row[1:])
        self.assertTrue(any("You hit" in m or "You missed" in m for m in r["messages"]), r)

        self.arena(*corridor)
        self.d.item[2][1] = self.itm.OWALL          # floor as far as the player knows
        self.stopped(nav.walk(g, row), "blocked", steps=1, left=row)

        self.arena(*corridor)
        self.secret(2, 1, "OTELEPORTER")
        self.stopped(nav.walk(g, row), "moved_wrong", steps=1, left=row)

    def test_walk_stops_on_a_fall_and_at_the_end(self):
        nav, g = self.nav, self.g
        g.call("travel_to", target="entrance")
        g.keys("g")
        G = nav.grid(g)
        self.assertEqual((G["level"], G["pos"], G["cells"][16][33]), ("1", (33, 15), "exit"))
        self.assertEqual(nav.path(g, (33, 16)), [(33, 16)])
        self.stopped(nav.walk(g, [(33, 16)]), "unsafe_ahead", steps=0, ahead="exit")
        self.level(1, calm=True)
        self.d.know[33][14] = self.itm.ONOTHING
        self.secret(33, 14, "OTRAPDOOR")
        self.stopped(nav.walk(g, [(33, 14), (33, 13)]), "level_changed", steps=1, level="2")
        self.level(20)
        x, y = self.pos()
        self.d.know[x][y - 1] = self.itm.ONOTHING
        self.secret(x, y - 1, "OTRAPDOOR")
        r = nav.walk(g, [(x, y - 1)], beside_monsters=True)
        self.assertEqual((r["why"], r["ok"], r["outcome"]["won"]), ("over", False, False), r)
        self.assertEqual(nav.walk(g, [(x, y - 2)])["why"], "over")

    # ------------------------------------------------------------ real levels
    def test_real_levels(self):
        from pyularn import skills
        nav, itm = self.nav, self.itm
        no_doors = tuple(k for k in nav.AVOID if k != "door")
        total = 0
        for seed in (42, 7, 1234):
            g = self.start(seed)
            for lev in (1, 6):
                self.level(lev)     # all of it known, nothing on it that moves or is hidden
                self.effect("HOLDMONST", 99999)
                G = nav.grid(g)
                self.assertEqual((G["level"], G["pos"]), (str(lev), self.pos()))
                self.assertEqual(G["rows"], g.state()["map"])
                for y in range(H):
                    for x in range(W):
                        self.assertEqual(G["cells"][y][x] == "wall", self.d.item[x][y] == itm.OWALL)
                self.assertEqual(nav.umap(g)["why"], "maze" if self.truth() is None else "matched")
                walked = 0
                for o in g.state()["objects"][:10]:     # the nearest ones
                    goal, start = (o["x"], o["y"]), self.pos()
                    route = nav.path(g, goal, avoid=no_doors)
                    reach = goal in skills.reach(start, goal)[0]    # the skills' own route finder
                    self.assertEqual(route is not None, reach, (seed, lev, o))
                    if not route:
                        continue
                    self.is_route(route, start, goal)
                    kinds = [G["cells"][y][x] for x, y in route[:-1]]
                    self.assertFalse(set(kinds) & set(no_doors + ("wall", "unknown")), kinds)
                    if ("door" in kinds or walked == 2 or not 3 <= len(route) <= 30
                            or G["cells"][goal[1]][goal[0]] in no_doors):   # an altar: walk stops short
                        continue
                    r = nav.walk(g, route, avoid=no_doors)
                    while r["why"] in ("prompt", "monster_ahead", "monster_near"):
                        if r["why"] == "prompt":            # an item on the way: leave it there
                            g.keys("i")
                        else:                               # a newcomer
                            self.level(lev)
                        r = nav.walk(g, r["left"], avoid=no_doors)
                    self.stopped(r, "arrived", left=[])
                    self.assertEqual(self.pos(), goal)
                    if r.get("prompt"):
                        g.keys("i")
                    walked += 1
                total += walked
        self.assertGreater(total, 6)

    def test_volcano_inside_walls(self):
        nav, g, itm, d = self.nav, self.g, self.itm, self.d
        for lev in (16, 17, 18):
            self.level(lev)
            self.effect("WTW", 99999)
            start = self.pos()
            goal = max(((x, y) for y in range(H) for x in range(W) if d.item[x][y] == itm.ONOTHING
                        and abs(x - start[0]) <= 25), key=lambda sq: abs(sq[0] - start[0]) + abs(sq[1] - start[1]))

            def floors(route):
                return sum(d.item[x][y] != itm.OWALL for x, y in route)

            straight = nav.path(g, goal, through_walls=True)
            inside = nav.path(g, goal, prefer_walls=True)
            self.is_route(straight, start, goal)
            self.is_route(inside, start, goal)
            self.assertEqual(len(straight), max(abs(goal[0] - start[0]), abs(goal[1] - start[1])))
            self.assertLessEqual(floors(inside), floors(straight))
            self.assertLessEqual(floors(inside), 3, inside)
            r = nav.walk(g, inside, watch=("Wall-Walk",))
            while r["why"] == "prompt":
                g.keys("i")
                r = nav.walk(g, r["left"], watch=("Wall-Walk",))
            self.stopped(r, "arrived", left=[])
            self.assertEqual(self.pos(), goal)

    # ------------------------------------------------------------ umap
    def test_umap_finds_the_cure_and_the_eye(self):
        nav, g, itm, d = self.nav, self.g, self.itm, self.d
        for seed in (42, 7):
            if seed != 42:
                g = self.start(seed)
            self.level(15, calm=False)
            u = nav.umap(g)
            self.assertEqual((u["ok"], u["why"], u["level"], len(u["maps"])), (True, "matched", "15", 1))
            m = u["maps"][0]
            self.assertEqual((m["index"], m["mismatches"], m["cure"]), (self.truth(), 0, None))
            self.assertEqual(d.item[m["eye"][0]][m["eye"][1]], itm.OLARNEYE)
            self.assertEqual(d.mitem[m["eye"][0]][m["eye"][1]].mon, self.E.monster.DEMONPRINCE)

            self.level(20, calm=False)
            u = nav.umap(g)
            self.assertEqual((u["ok"], u["why"], u["level"], len(u["maps"])), (True, "matched", "V5", 1))
            m = u["maps"][0]
            self.assertEqual((m["index"], m["mismatches"], m["eye"]), (self.truth(), 0, None))
            cx, cy = m["cure"]
            self.assertEqual((d.item[cx][cy], d.iarg[cx][cy]), (itm.OPOTION, 21))
            self.assertEqual(d.mitem[cx][cy].mon, self.E.monster.LUCIFER)
            self.assertEqual(sorted(m["doors"]), sorted((x, y) for x in range(W) for y in range(H)
                                                        if d.item[x][y] == itm.OCLOSEDDOOR))
            self.assertTrue(all(d.mitem[x][y].mon for x, y in m["lairs"]))
            self.assertTrue(all(d.item[x][y] != itm.OWALL for x, y in m["loot"] + m["lairs"]))
            for y in range(H):
                self.assertEqual([ch == "#" for ch in m["rows"][y]],
                                 [d.item[x][y] == itm.OWALL for x in range(W)])

            # a dug wall and a made one do not hide the map
            wall = next((x, y) for y in range(1, H) for x in range(1, W) if d.item[x][y] == itm.OWALL)
            d.item[wall[0]][wall[1]] = d.know[wall[0]][wall[1]] = itm.ONOTHING
            u = nav.umap(g)
            self.assertEqual((u["ok"], u["maps"][0]["mismatches"]), (True, 1))

            # knowing only what is near: the true map is among the answers; with its
            # layout the way to the cure runs inside the walls, and can be walked
            self.level(20, radius=3)
            near = nav.umap(g)
            self.assertIn(m["index"], [n["index"] for n in near["maps"]])
            self.assertEqual(near["known"], 7 * 7 - 1 if 3 <= self.pos()[0] < W - 3
                             and 3 <= self.pos()[1] < H - 3 else near["known"])
            self.assertIsNone(nav.path(g, m["cure"], prefer_walls=True))
            route = nav.path(g, m["cure"], prefer_walls=True, layout=m["rows"])
            self.is_route(route, self.pos(), m["cure"])
            self.assertLessEqual(sum(m["rows"][y][x] != "#" for x, y in route), 3, route)
            self.effect("WTW", 99999)
            r = nav.walk(g, route, watch=("Wall-Walk",))
            self.assertTrue(r["ok"], r)
            self.assertEqual((self.pos(), r["left"]), (m["cure"], []))
            self.assertIn("i", r["prompt"])            # the potion asks

    def test_umap_on_many_levels(self):
        nav, g = self.nav, self.g
        seen = {"maze": 0, "canned": 0}
        for seed in (42, 7):
            if seed != 42:
                g = self.start(seed)
            for lev in range(1, 21):
                self.level(lev, calm=False)
                truth = self.truth()
                seen["maze" if truth is None else "canned"] += 1
                u = nav.umap(g)
                self.assertEqual([m["index"] for m in u["maps"]], [] if truth is None else [truth], (seed, lev))
                self.assertEqual((u["why"], u["ok"]), ("maze", False) if truth is None else ("matched", True))
                self.level(lev, radius=3, calm=False)      # what a look round shows
                u = nav.umap(g)
                if truth is None:
                    self.assertEqual(u["maps"], [], (seed, lev))
                else:
                    self.assertIn(truth, [m["index"] for m in u["maps"]], (seed, lev))
                    sure = u["known"] >= 40 or lev in (15, 20)
                    self.assertEqual(u["why"], "ambiguous" if len(u["maps"]) > 1 else
                                     "matched" if sure else "few_known", (seed, lev))
                    self.assertEqual(u["ok"], u["why"] == "matched")
        self.assertGreater(min(seen.values()), 5, seen)

    def test_pockets(self):
        nav = self.nav
        maps = nav._maps()
        self.assertEqual(len(maps), 20)
        self.assertTrue(all(len(rows) == H and all(len(row) == W for row in rows) for rows in maps))
        self.assertEqual([nav._pockets(rows) for i, rows in enumerate(maps) if i != 4], [[]] * 19)
        self.assertEqual(nav._pockets(maps[4]), [[(36, 7), (37, 7), (37, 8), (38, 8)]])
        rows = [row.ljust(W, "#") for row in ["", "# # #", "#D###", "# #.#"] + [""] * (H - 4)]
        self.assertEqual(nav._pockets(rows), [[(3, 1)], [(3, 3)]])      # the door joins 1,1 to 1,3


if __name__ == "__main__":
    unittest.main()

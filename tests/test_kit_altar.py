"""pyularn.kit.altar on a real seeded game in this process.  The altar, the gold
and the pack are staged by writing engine state; altar itself only presses keys
and reads state.  Run: USER=agent python3 -m unittest tests.test_kit_altar"""

import os
import tempfile
import unittest


class AltarTest(unittest.TestCase):
    def setUp(self):
        from pyularn import lab, skills
        from pyularn.kit import act, altar
        self.old = {k: os.environ.get(k) for k in ("PYULARN_LAB", "PYULARN_HOME", "USER")}
        os.environ["PYULARN_LAB"] = tempfile.mkdtemp()
        self.act, self.altar = act, altar
        self.g = lab.Local("altar", seed=42)
        self.E = skills.E
        self.p, self.itm, self.d = self.E.player, self.E.itm, self.E.dungeon
        self.E.monster.rmst = 10 ** 6          # town spawns a monster every 120 turns
        # town, open floor all round: the player at (2, 9), an altar two squares east
        self.home = (self.p.playerx, self.p.playery)
        self.at = (self.home[0] + 2, self.home[1])
        self.put(self.at, self.itm.OALTAR)
        self.chest = self.give(self.itm.OCHEST, 3)
        self.shield = self.give(self.itm.OSHIELD)
        self.assertTrue(act.wear(self.g, "shield")["ok"])
        self.assertTrue(act.wield(self.g, "chest")["ok"])
        self.g.keys("l")                        # next to the altar
        self.side = (self.at[0] - 1, self.at[1])

    def tearDown(self):
        from pyularn import mcp_server
        mcp_server.SESSION.stop()
        for k, v in self.old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    # ------------------------------------------------------------ staging
    def put(self, cell, obj):
        self.d.item[cell[0]][cell[1]] = self.d.know[cell[0]][cell[1]] = obj

    def give(self, obj, arg=0):
        p = self.p
        i = next(i for i in range(p.IVENSIZE) if p.iven[i] == self.itm.ONOTHING)
        p.iven[i], p.ivenarg[i] = obj, arg
        return i

    def gold(self, n=None):
        if n is not None:
            self.p.c[self.p.GOLD] = n
        return self.p.c[self.p.GOLD]

    def pos(self):
        return (self.p.playerx, self.p.playery)

    def plusses(self):
        return [self.p.ivenarg[i] for i in (self.chest, self.shield, 0)]   # 0: the leather armor

    def turn(self):
        return self.p.gtime

    def put_monster(self, cell):
        """A kobold that cannot be killed, awake, and an unkillable player."""
        d, p = self.d, self.p
        d.mitem[cell[0]][cell[1]].mon = self.E.monster.KOBOLD
        d.hitp[cell[0]][cell[1]] = 9000
        d.stealth[cell[0]][cell[1]] = d.STEALTH_SEEN | d.STEALTH_AWAKE
        p.c[p.HP] = p.c[p.HPMAX] = 9000

    def check_tally(self, r, before):
        """What pray says it saw is what the game did."""
        after = self.plusses()
        self.assertEqual(r["weapon"], after[0] - before[0], r)
        self.assertEqual(r["armor"].get("shield", 0), after[1] - before[1], r)
        self.assertEqual(r["armor"].get("leather armor", 0), after[2] - before[2], r)
        self.assertEqual(len(r["blessings"]), r["prayers"])
        self.assertEqual(r["blessings"].count("heard"), r["heard"])
        for word in r["blessings"]:
            self.assertRegex(word, r"^(weapon\+[012]|armor\+[012]|heard|thanks)$")
        self.assertEqual(sum(int(w[-1]) for w in r["blessings"] if w[-1].isdigit()),
                         r["weapon"] + sum(r["armor"].values()))

    # ------------------------------------------------------------ tests
    def test_gift_risk(self):
        risk = self.altar.gift_risk
        for gold, gift, want in ((509, 50, None), (50, 50, None), (510, 50, "stingy"),
                                 (559, 50, "stingy"), (560, 50, "insult"), (40, 50, "no_gold"),
                                 (49, 49, "stingy"), (5000, 500, None), (5000, 454, "stingy"),
                                 (5000, 453, "insult"), (300, 0, "insult"), (300, -5, "insult")):
            self.assertEqual(risk(gold, gift), want, (gold, gift))
        # the game's own two tests (dungeon_obj.oaltar), for every purse a 50 could meet
        for gold in range(50, 700):
            left = gold - 50
            bad = 50 < left // 10 or 50 < (left + 50) // 10
            self.assertEqual(risk(gold, 50) is not None, bad, gold)

    def test_pray(self):
        altar, g = self.altar, self.g
        self.gold(450)
        before, t0 = self.plusses(), self.turn()
        r = altar.pray(g, 5)
        self.assertEqual((r["ok"], r["why"], r["prayers"], r["spent"]), (True, "done", 5, 250), r)
        self.assertEqual((r["gold"], self.gold()), (200, 200))
        # one turn a prayer (step on, then stay), and a step off at the end
        self.assertEqual((r["turns"], self.turn() - t0), (6, 6))
        self.assertEqual((r["on_altar"], tuple(r["position"]), self.pos()), (False, self.side, self.side))
        self.assertEqual(r["pending"], "command")
        self.check_tally(r, before)
        self.assertAlmostEqual(self.p.c[self.p.ALTPRO], 800 * r["heard"], delta=6)   # it runs down
        # more prayers than gold: it stops when the next gift cannot be paid
        before = self.plusses()
        r = altar.pray(g, 100)
        self.assertEqual((r["ok"], r["why"], r["prayers"], r["gold"]), (False, "no_gold", 4, 0), r)
        self.assertEqual(self.pos(), self.side)
        self.check_tally(r, before)
        # gain: stop as soon as the wielded thing has gained that much
        total = 0
        for _ in range(20):
            self.gold(500)
            self.p.ivenarg[self.chest] = 0
            before = self.plusses()
            r = altar.pray(g, 10, gain=1)
            self.check_tally(r, before)
            self.assertTrue(r["ok"], r)
            total += r["prayers"]
            if r["weapon"]:
                break
        self.assertEqual(r["weapon"], 2, total)
        self.assertEqual(r["blessings"][-1], "weapon+2")
        self.assertNotIn("weapon+2", r["blessings"][:-1])

    def test_pray_refuses(self):
        altar, g = self.altar, self.g
        for gold, why in ((600, "insult"), (520, "stingy"), (20, "no_gold")):
            self.gold(gold)
            t0 = self.turn()
            r = altar.pray(g, 3)
            self.assertEqual((r["ok"], r["why"], r["prayers"], r["gold"]), (False, why, 0, gold), r)
            self.assertEqual((self.turn(), self.pos()), (t0, self.side))    # nothing pressed
        g.keys("h")
        r = altar.pray(g, 3)
        self.assertEqual((r["why"], self.pos()), ("no_altar", self.home), r)
        # the altar already asking, with a purse a 50 would insult: the question is
        # left alone, and a gift of a tenth answers it
        self.gold(2000)
        g.keys("ll")
        self.assertEqual(self.act.pending(g)["kind"], "question")
        r = altar.pray(g, 1)
        self.assertEqual((r["why"], r["pending"], r["on_altar"], r["gold"]),
                         ("insult", "question", True, 2000), r)
        before = self.plusses()
        r = altar.pray(g, 1, gift=200)
        self.assertEqual((r["ok"], r["prayers"], r["gold"], r["pending"], r["on_altar"]),
                         (True, 1, 1800, "command", False), r)
        self.check_tally(r, before)

    def test_pray_stops_for_a_monster(self):
        altar, g = self.altar, self.g
        self.gold(450)
        self.put_monster((self.at[0] + 1, self.at[1]))   # beyond the altar: next to it, not to you
        r = altar.pray(g, 5)
        # stepping on brought no question (the game asks none with a monster next
        # to you), so no answer was typed: p and m would have been commands
        self.assertIn(r["why"], ("monster", "hurt"), r)
        self.assertEqual((r["ok"], r["prayers"], r["gold"], r["pending"]), (False, 0, 450, "command"), r)
        self.assertEqual(r["adjacent"], ["kobold"])
        self.assertEqual((r["on_altar"], self.pos()), (True, self.at))
        self.assertEqual(self.act.find(g, "chest"), ["d"])           # nothing was dropped
        r = altar.pray(g, 5)
        self.assertEqual((r["prayers"], self.pos()), (0, self.at), r)
        t0 = self.turn()
        r = altar.engine(g, "chest", 9, 1000)
        self.assertEqual((r["ok"], r["why"], r["prayers"], r["gold"]), (False, "monster", 0, 450), r)
        # a chest's plus costs a turn, and a turn on the altar would make it ask
        self.assertEqual(altar.plus_of(g, "chest")["why"], "on_altar")
        self.assertEqual(self.turn(), t0)
        # the monster gone: the engine steps off the altar before it does anything
        self.d.mitem[self.at[0] + 1][self.at[1]].mon = 0
        r = altar.engine(g, "chest", 99, 100)
        self.assertEqual((r["why"], r["prayers"], r["gold"], r["verified"]), ("budget", 2, 350, True), r)
        self.assertEqual((r["pending"], r["plus"]), ("command", self.p.ivenarg[self.chest]))

    def test_pray_stops_for_what_it_cannot_see(self):
        altar, g, d = self.altar, self.g, self.d
        self.gold(450)
        x, y = self.at[0] + 1, self.at[1]
        d.mitem[x][y].mon = self.E.monster.DEMONPRINCE  # a demon is never on the map
        d.hitp[x][y], d.stealth[x][y] = 5, 0
        self.p.c[self.p.HOLDMONST] = 100                # and this one is held still
        self.assertEqual(g.state()["monsters"], [])
        r = altar.pray(g, 5)
        self.assertEqual((r["ok"], r["why"], r["prayers"], r["gold"]), (False, "no_prompt", 0, 450), r)
        self.assertEqual((r["on_altar"], r["pending"], r["adjacent"]), (True, "command", []), r)
        self.assertEqual(r["turns"], 1)                  # the step on, and no key after it

    def test_stash_refill(self):
        altar, g, d = self.altar, self.g, self.d
        self.gold(300)
        r = altar.stash(g)
        self.assertEqual((r["ok"], r["why"], r["pile"], self.pos()), (True, "already", None, self.side), r)
        self.assertEqual(altar.refill(g)["why"], "no_pile")
        far = (self.at[0] + 9, self.at[1])
        self.put(far, self.itm.OGOLDPILE)                   # gold that is not a stash
        self.d.iarg[far[0]][far[1]] = 77
        self.assertEqual(altar.refill(g)["why"], "no_pile")
        r = altar.refill(g, pile=far)
        self.assertEqual((r["ok"], r["gold"], r["pile"]), (True, 377, None), r)
        self.gold(3000)
        r = altar.stash(g)
        self.assertEqual((r["ok"], r["why"], r["gold"], r["left"]), (True, "done", 450, 2550), r)
        pile = tuple(r["pile"])
        self.assertEqual(max(abs(pile[0] - self.at[0]), abs(pile[1] - self.at[1])), 4)
        self.assertEqual((d.item[pile[0]][pile[1]], d.iarg[pile[0]][pile[1]]), (self.itm.OGOLDPILE, 2550))
        self.assertEqual(max(abs(self.pos()[0] - self.at[0]), abs(self.pos()[1] - self.at[1])), 1)
        self.assertEqual((self.gold(), r["pending"]), (450, "command"))
        self.assertEqual(altar.pray(g, 9)["gold"], 0)
        r = altar.refill(g)
        self.assertEqual((r["ok"], r["gold"], r["left"], tuple(r["pile"])), (True, 450, 2100, pile), r)
        self.assertEqual(d.iarg[pile[0]][pile[1]], 2100)
        self.assertEqual(max(abs(self.pos()[0] - self.at[0]), abs(self.pos()[1] - self.at[1])), 1)
        self.assertTrue(altar.pray(g, 2)["ok"])
        # the last of it: nothing is left lying, and the pile is forgotten
        r = altar.refill(g, keep=5000, pile=list(pile))
        self.assertEqual((r["ok"], r["gold"], r["left"], r["pile"]), (True, 2450, 0, None), r)
        self.assertEqual(d.item[pile[0]][pile[1]], self.itm.ONOTHING)
        self.assertEqual(altar.refill(g)["why"], "no_pile")

    def test_stash_walks_round_walls(self):
        altar, g, d = self.altar, self.g, self.d
        ax, ay = self.at
        # a room of walls two squares out from the altar, its only gap to the east
        for x in range(ax - 2, ax + 3):
            for y in range(ay - 2, ay + 3):
                if max(abs(x - ax), abs(y - ay)) == 2 and (x, y) != (ax + 2, ay):
                    self.put((x, y), self.itm.OWALL)
        self.gold(1000)
        r = altar.stash(g)
        self.assertEqual((r["ok"], r["gold"], r["left"]), (True, 450, 550), r)
        pile = tuple(r["pile"])
        self.assertEqual(pile[0], ax + 4)                        # out through the gap
        self.assertEqual(d.iarg[pile[0]][pile[1]], 550)
        self.assertEqual(max(abs(self.pos()[0] - ax), abs(self.pos()[1] - ay)), 1)
        self.gold(0)
        r = altar.refill(g)
        self.assertEqual((r["ok"], r["gold"], r["left"], tuple(r["pile"])), (True, 450, 100, pile), r)
        # walled in with no gap at all: nowhere far enough to drop it
        self.put((ax + 2, ay), self.itm.OWALL)
        self.gold(1000)
        t0 = self.turn()
        r = altar.stash(g)
        self.assertEqual((r["why"], r["gold"], self.turn()), ("no_square", 1000, t0), r)

    def walls(self, xs, ys, keep=()):
        for x in xs:
            for y in ys:
                if (x, y) not in keep and (x, y) != self.at:
                    self.put((x, y), self.itm.OWALL)

    def stand(self, cell):
        self.p.playerx, self.p.playery = cell

    def test_stash_in_a_corridor(self):
        altar, g, d = self.altar, self.g, self.d
        ax, ay = self.at
        self.walls(range(self.d.MAXX), (ay - 1, ay + 1))      # the altar blocks a corridor
        # you are west of it: the pile goes west, a walk never crosses the altar
        self.gold(1000)
        r = altar.stash(g)
        self.assertEqual((r["ok"], r["pile"], r["left"], r["gold"]), (True, [ax - 4, ay], 550, 450), r)
        self.assertEqual(self.pos(), self.side)
        self.gold(0)
        r = altar.refill(g)
        self.assertEqual((r["ok"], r["pile"], r["left"], r["gold"]), (True, [ax - 4, ay], 100, 450), r)
        # east of it, standing on the only square 4 away, loose gold on the next: the
        # pile goes beyond both (the walk takes the loose gold along), and a later
        # refill or engine still finds it without being told where it is
        self.stand((ax + 4, ay))
        self.put((ax + 5, ay), self.itm.OGOLDPILE)
        d.iarg[ax + 5][ay] = 30
        self.gold(1000)
        r = altar.stash(g)
        self.assertEqual((r["ok"], r["pile"], r["left"], r["gold"]), (True, [ax + 6, ay], 580, 450), r)
        self.assertEqual(self.pos(), (ax + 1, ay))
        self.gold(0)
        r = altar.refill(g)
        self.assertEqual((r["ok"], r["pile"], r["left"], r["gold"]), (True, [ax + 6, ay], 130, 450), r)
        self.gold(0)
        r = altar.engine(g, "chest", 99, 150)
        self.assertEqual((r["why"], r["prayers"], r["pile"], r["gold"]), ("no_gold", 2, None, 30), r)
        # answering the altar's question from on it: the step off is to the side the
        # stash is on (the 100 left in the west), not the first free square
        self.gold(50)
        g.keys("h")
        self.assertEqual((self.pos(), self.act.pending(g)["kind"]), (self.at, "question"))
        r = altar.pray(g, 1)
        self.assertEqual((r["ok"], r["prayers"], self.pos()), (True, 1, self.side), r)
        r = altar.refill(g)
        self.assertEqual((r["ok"], r["pile"], r["gold"]), (True, None, 100), r)

    def test_stash_steps_off_toward_the_altar(self):
        altar, g, d = self.altar, self.g, self.d
        ax, ay = self.at
        # one winding way from the altar to the square 4 away, which has a dead end
        # beside it that is as near the altar as the way back is
        way = [(ax + 1, ay + 1), (ax + 2, ay + 2), (ax + 3, ay + 2), (ax + 4, ay + 1)]
        nook = (ax + 3, ay)
        self.walls(range(ax - 2, ax + 7), range(ay - 3, ay + 5), keep=way + [nook])
        self.stand(way[0])
        self.gold(1000)
        r = altar.stash(g)
        self.assertEqual((r["ok"], r["why"], r["pile"], r["left"], r["gold"]),
                         (True, "done", list(way[3]), 550, 450), r)
        self.assertEqual((self.pos(), d.iarg[way[3][0]][way[3][1]]), (way[0], 550))
        # a walk back that does cross the pile (round a monster, say) is not a stash
        call = g.call

        def crossing(tool, **args):
            if tool == "travel_to" and self.pos() == way[2]:
                g.keys("ub")
            return call(tool, **args)

        g.call = crossing
        self.gold(0)
        r = altar.refill(g)
        self.assertEqual((r["ok"], r["why"], r["pile"], r["left"], r["gold"]),
                         (False, "picked_up", None, 0, 550), r)

    def test_pray_at_plus_9(self):
        from pyularn import dungeon_obj
        altar, g, p, player = self.altar, self.g, self.p, self.E.player
        rund, rnd = dungeon_obj.rund, player.rnd
        self.addCleanup(setattr, dungeon_obj, "rund", rund)
        self.addCleanup(setattr, player, "rnd", rnd)
        rolls = [1, 10, 10, 10, 1, 1]       # the two tries of three weapon blessings: 1-9 misses
        dungeon_obj.rund = lambda n: 6      # every blessing is the weapon's
        player.rnd = lambda n: rolls.pop(0) if n == 10 and rolls else rnd(n)
        p.ivenarg[self.chest] = 9
        self.gold(450)
        before = self.plusses()
        r = altar.pray(g, 3)
        # "Your weapon glows a little. Your weapon glows for a moment." is one plus
        self.assertEqual((r["blessings"], r["weapon"], r["armor"]),
                         (["weapon+1", "weapon+2", "weapon+0"], 3, {}), r)
        self.check_tally(r, before)

    def test_plus_of(self):
        altar, g, p, itm = self.altar, self.g, self.p, self.itm
        self.give(itm.OSWORD, 3)
        self.give(itm.OPROTRING, -2)
        t0 = self.turn()
        for name, plus in (("leather", 0), ("shield", 0), ("sunsword", 3), ("ring", -2), ("dagger", 0)):
            r = altar.plus_of(g, name)
            self.assertEqual((r["ok"], r["plus"], r["how"]), (True, plus, "inventory"), r)
        self.assertEqual(self.turn(), t0)                    # the pack list says it: no turn
        self.assertEqual(altar.plus_of(g, "lance")["why"], "no_item")
        # a chest shows no plus in the pack: in hand it is wielded again
        self.assertEqual(g.state()["inventory"][3], "d)   a chest (weapon in hand)")
        r = altar.plus_of(g, "chest")
        self.assertEqual((r["ok"], r["plus"], r["how"], r["turns"]), (True, 3, "wield", 1), r)
        p.ivenarg[self.chest] = 12
        self.assertEqual(altar.plus_of(g, "d)")["plus"], 12)
        # not in hand: wielded to look, then the hand is as it was
        self.assertTrue(self.act.wield(g, "sunsword")["ok"])
        r = altar.plus_of(g, "chest")
        self.assertEqual((r["ok"], r["plus"], r["turns"]), (True, 12, 2), r)
        self.assertIn("a sunsword +3 (weapon in hand)", g.state()["inventory"][5])
        self.assertTrue(self.act.wield(g)["ok"])
        p.ivenarg[self.chest] = 0
        r = altar.plus_of(g, "chest")
        self.assertEqual((r["ok"], r["plus"]), (True, 0), r)
        self.assertFalse(any("weapon in hand" in l for l in g.state()["inventory"]))

    def test_engine(self):
        altar, g, p = self.altar, self.g, self.p
        self.gold(5000)
        before, t0 = self.plusses(), self.turn()
        r = altar.engine(g, "chest", 9, 4000)
        self.assertIn(r["why"], ("done", "budget"), r)
        self.assertEqual((r["start_plus"], r["plus"], r["verified"]), (3, p.ivenarg[self.chest], True), r)
        self.assertEqual(r["ok"], r["plus"] >= 9, r)
        self.assertEqual(r["spent"], 50 * r["prayers"])
        self.assertEqual(r["turns"], self.turn() - t0)
        # every coin is in the purse, in the pile or was given
        pile = r["pile"]
        lying = self.d.iarg[pile[0]][pile[1]] if pile else 0
        self.assertEqual(self.gold() + lying + r["spent"], 5000, r)
        self.assertLessEqual(self.gold(), 450)
        after = self.plusses()
        self.assertEqual(r["armor"].get("shield", 0), after[1] - before[1], r)
        self.assertEqual(r["armor"].get("leather armor", 0), after[2] - before[2], r)
        self.assertEqual(max(abs(self.pos()[0] - self.at[0]), abs(self.pos()[1] - self.at[1])), 1)
        self.assertIn("(weapon in hand)", g.state()["inventory"][3])
        # the gold budget, the turn budget, and the gold running out
        r = altar.engine(g, "chest", 99, 500)
        self.assertEqual((r["ok"], r["why"], r["prayers"], r["spent"]), (False, "budget", 10, 500), r)
        self.assertEqual(r["plus"], p.ivenarg[self.chest])
        r = altar.engine(g, "chest", 99, 10 ** 6, max_turns=5)
        self.assertEqual((r["ok"], r["why"]), (False, "turns"), r)
        self.assertLess(r["turns"], 40)
        if pile:
            self.put(tuple(pile), self.itm.ONOTHING)
        self.gold(120)
        r = altar.engine(g, "chest", 99, 10 ** 6)
        self.assertEqual((r["ok"], r["why"], r["prayers"], r["gold"]), (False, "no_gold", 2, 20), r)
        self.assertEqual(altar.engine(g, "lance", 9, 1000)["why"], "no_item")
        # a keep under one gift is raised to it, or every refill would drop it all again
        self.gold(1200)
        r = altar.engine(g, "chest", 99, 10 ** 6, max_turns=40, keep=0, gift=100)
        self.assertEqual((r["why"], r["spent"]), ("turns", 100 * r["prayers"]), r)
        self.assertGreater(r["prayers"], 2)


if __name__ == "__main__":
    unittest.main()

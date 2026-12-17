"""pyularn.kit.town on a real seeded game in this process.  The scenarios are
staged by writing engine state; town itself only presses keys and reads state.
Run: USER=agent python3 -m unittest tests.test_kit_town"""

import os
import tempfile
import unittest


class TownTest(unittest.TestCase):
    def setUp(self):
        from pyularn import lab, skills
        from pyularn.kit import act, town
        self.old = {k: os.environ.get(k) for k in ("PYULARN_LAB", "PYULARN_HOME", "USER")}
        os.environ["PYULARN_LAB"] = tempfile.mkdtemp()
        self.act, self.town = act, town
        self.g = lab.Local("town", seed=42)
        self.E = skills.E
        self.p, self.itm, self.d = self.E.player, self.E.itm, self.E.dungeon

    def tearDown(self):
        from pyularn import mcp_server
        mcp_server.SESSION.stop()
        for k, v in self.old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    # ------------------------------------------------------------ staging
    def give(self, obj, arg=0):
        p = self.p
        i = next(i for i in range(p.IVENSIZE) if p.iven[i] == self.itm.ONOTHING)
        p.iven[i], p.ivenarg[i] = obj, arg

    def gold(self, n):
        self.p.c[self.p.GOLD] = n

    def owe(self, n):
        """A tax bill, as a win in an earlier game leaves one."""
        from pyularn import scores, ularn_game
        scores.readboard()
        w = scores.winboard[0]
        w.suid, w.score, w.taxes = ularn_game.userid, 100, n
        scores.writeboard()
        self.p.outstanding_taxes = n

    def put_monster(self):
        """A kobold that cannot be killed, awake, east of an unkillable player."""
        d, p = self.d, self.p
        x, y = p.playerx + 1, p.playery
        d.mitem[x][y].mon = self.E.monster.KOBOLD
        d.hitp[x][y] = 9000
        d.stealth[x][y] = d.STEALTH_SEEN | d.STEALTH_AWAKE
        p.c[p.HP] = p.c[p.HPMAX] = 9000

    def near(self, symbol):
        """Put the player on the square west of that town building (a walk across
        town takes the walking skill a second or two)."""
        o = next(o for o in self.g.state()["objects"] if o["symbol"] == symbol)
        self.p.playerx, self.p.playery = o["x"] - 1, o["y"]

    def at(self, symbol):
        """Is the player on the town building drawn with that symbol?"""
        st = self.g.state()
        o = next(o for o in st["objects"] if o["symbol"] == symbol)
        return (st["position"]["x"], st["position"]["y"]) == (o["x"], o["y"])

    def ok(self, r):
        self.assertTrue(r["ok"], r)
        self.assertEqual((r["why"], r["pending"]), ("done", "command"), r)
        return r

    def fails(self, r, why):
        self.assertFalse(r["ok"], r)
        self.assertEqual(r["why"], why, r)
        return r

    # ------------------------------------------------------------ tests
    def test_sell(self):
        town, g, itm = self.town, self.g, self.itm
        self.give(itm.OCHEST, 3)
        self.give(itm.ODIAMOND, 50)
        self.give(itm.OPOTION, 3)
        for _ in range(8):
            self.give(itm.OSPEAR)
        self.fails(town.sell(g, "sunsword"), "no_item")
        self.assertEqual(g.brief()["turn"], 0)                   # it did not walk there for nothing
        r = self.fails(town.sell(g, ["chest", "diamond", "potion", "sunsword"]), "refused")
        self.assertEqual(r["sold"], [
            {"name": "chest", "item": "d)   a chest", "offer": 3644, "gold": 3644},
            {"name": "diamond", "item": "e)   a brilliant diamond", "offer": 1000, "gold": 1000}])
        self.assertEqual(r["failed"], [
            {"name": "sunsword", "item": None, "why": "no_item"},
            {"name": "potion", "item": "f)   a magic potion",
             "why": "Sorry, we can't accept unidentified objects."}])
        self.assertEqual((r["gold"], r["pending"]), (4644, "command"))
        self.assertTrue(self.at("T"))
        self.assertEqual(self.act.find(g, "chest"), [])
        # a quote sells nothing; standing on the post already costs one turn
        turn = g.brief()["turn"]
        r = self.ok(town.sell(g, ["spear", "leather"], quote=True))
        self.assertEqual([(o["item"][:1], o["offer"], o["gold"]) for o in r["offers"]],
                         [("g", 40, 0), ("a", 4, 0)])
        self.assertEqual((r["gold"], g.brief()["turn"]), (4644, turn + 1))
        # a name given twice sells two, and a screen full of sales is still read right
        r = self.ok(town.sell(g, ["spear"] * 8))
        self.assertEqual([s["item"][0] for s in r["sold"]], list("ghijklmn"))
        self.assertEqual((sum(s["gold"] for s in r["sold"]), r["gold"]), (320, 4964))
        self.fails(town.sell(g, "g)"), "no_item")
        # worn and wielded things are sold like any other
        self.assertEqual(self.ok(town.sell(g, "weapon in hand"))["sold"][0]["gold"], 4)
        self.assertEqual(g.state()["stats"]["wc"], 0)

    def test_monster_adjacent(self):
        town, g = self.town, self.g
        self.give(self.itm.OCHEST)
        self.gold(900)
        self.near("T")
        g.keys("l")
        g.keys("i")
        self.assertTrue(self.at("T"))
        self.put_monster()
        turn = g.brief()["turn"]
        r = self.fails(town.sell(g, "chest"), "monster_adjacent")    # the post does not open
        self.assertEqual((r["adjacent"], r["sold"], g.brief()["turn"]), (["kobold"], [], turn))
        # no walk is begun past a monster: travel_to would go on until it hurt
        r = self.fails(town.bank(g, deposit="all"), "monster_adjacent")
        self.assertEqual((r["deposited"], r["gold"]), (0, 900))
        self.fails(town.buy(g, "dagger"), "monster_adjacent")
        self.fails(town.enter_volcano(g), "monster_adjacent")
        self.assertEqual(g.brief()["turn"], turn)
        self.assertTrue(self.at("T"))

    def test_bank(self):
        town, g, p, itm = self.town, self.g, self.p, self.itm
        self.give(itm.ODIAMOND, 50)
        self.give(itm.ORUBY, 20)
        self.give(itm.OLARNEYE)
        self.gold(5000)
        self.near("$")
        r = self.ok(town.bank(g))                                # only a look
        self.assertEqual(r["stones"], [{"item": "d) a brilliant diamond", "value": 5000},
                                       {"item": "e) a ruby", "value": 2000},
                                       {"item": "f) The Eye of Larn", "value": 250000}])
        self.assertEqual((r["sold"], r["gold"], r["bank"]), ([], 5000, 0))
        self.assertTrue(self.at("$"))
        r = self.ok(town.bank(g, deposit="all", withdraw=450, sell_gems=True))
        self.assertEqual(r["sold"], [{"item": "d) a brilliant diamond", "gold": 5000},
                                     {"item": "e) a ruby", "gold": 2000}])
        self.assertEqual((r["deposited"], r["withdrawn"], r["gold"], r["bank"]),
                         (12000, 450, 450, 11550))
        self.assertEqual(self.act.find(g, "Eye of Larn"), ["f"])     # kept
        # more than there is: that part is skipped, the other is done
        r = self.fails(town.bank(g, deposit=50, withdraw=99999), "bad_amount")
        self.assertEqual((r["deposited"], r["withdrawn"], r["gold"], r["bank"], r["pending"]),
                         (50, 0, 400, 11600, "command"))
        r = self.ok(town.bank(g, withdraw="all", sell_gems="eye"))
        self.assertEqual(r["stones"], [{"item": "f) The Eye of Larn", "value": 250000}])
        self.assertEqual(r["sold"], [{"item": "f) The Eye of Larn", "gold": 250000}])
        self.assertEqual((r["withdrawn"], r["gold"], r["bank"]), (11600, 262000, 0))
        # a sum too large for 16 bits, and the interest a later visit finds
        self.assertEqual(self.ok(town.bank(g, deposit=200000))["bank"], 200000)
        p.gtime += 1000
        r = self.ok(town.bank(g))
        self.assertEqual((r["interest"], r["bank"]), (2288, 202288))
        # a stone the bank will not take is not reported sold
        self.give(itm.OSAPPHIRE, 0)
        r = self.ok(town.bank(g, sell_gems=True))
        self.assertEqual((r["stones"], r["sold"]),
                         ([{"item": "d) a sparkling sapphire", "value": 0}], []))

    def test_taxes(self):
        town, g = self.town, self.g
        self.near("L")
        r = town.pay_taxes(g)
        self.assertEqual((r["ok"], r["why"], r["owed_before"], r["paid"]),
                         (True, "nothing_owed", 0, 0))
        self.assertTrue(self.at("L"))
        self.owe(700)
        self.gold(300)
        r = self.fails(town.bank(g, deposit="all"), "taxes")     # frozen until they are paid
        self.assertEqual((r["owed"], r["gold"], r["pending"]), (700, 300, "command"))
        r = self.fails(town.buy(g, ["potion of healing"]), "refused")
        self.assertEqual((r["bought"], r["pending"]), ([], "command"))
        self.near("L")
        r = self.fails(town.pay_taxes(g), "short")
        self.assertEqual((r["owed_before"], r["paid"], r["owed"], r["gold"]), (700, 300, 400, 0))
        r = self.fails(town.pay_taxes(g), "short")               # no gold: nothing is asked
        self.assertEqual((r["paid"], r["owed"], r["pending"]), (0, 400, "command"))
        self.gold(1000)
        r = self.ok(town.pay_taxes(g))
        self.assertEqual((r["owed_before"], r["paid"], r["owed"], r["gold"]), (400, 400, 0, 600))
        self.near("$")
        self.assertEqual(self.ok(town.bank(g, deposit=600))["bank"], 600)

    def test_buy(self):
        town, g = self.town, self.g
        self.gold(1000)
        self.near("S")
        r = self.ok(town.price_list(g))
        prices = {s["name"]: s for s in r["stock"]}
        self.assertEqual(prices["potion of healing"], {"name": "potion of healing", "price": 900,
                                                       "affordable": True})
        self.assertFalse(prices["a lance of death"]["affordable"])
        self.assertTrue(self.at("S"))
        r = self.fails(town.buy(g, ["potion of healing", "lance of death", "potion of healing"]),
                       "not_all")
        self.assertEqual(r["bought"], [{"name": "potion of healing", "price": 900}])
        self.assertEqual([(f["item"], f["why"]) for f in r["failed"]],
                         [("lance of death", "costs 200000 gold, you have 100"),
                          ("potion of healing", "costs 900 gold, you have 100")])
        self.assertEqual((r["gold"], r["pending"]), (100, "command"))
        self.assertEqual(self.act.find(g, "potion of healing"), ["d"])
        self.gold(20)
        self.assertEqual(self.ok(town.buy(g, "dagger"))["bought"], [{"name": "a dagger", "price": 20}])

    def test_college(self):
        town, g = self.town, self.g
        self.fails(town.college(g, "alchemy"), "unknown_course")
        self.fails(town.college(g, "training"), "unknown_course")    # two of those
        self.gold(249)
        self.fails(town.college(g, "a"), "no_gold")
        self.assertEqual(g.brief()["turn"], 0)                   # nothing was pressed
        self.gold(600)
        self.near("M")
        r = self.fails(town.college(g, "b"), "prerequisite")
        self.assertEqual((r["course"], r["gold"], r["pending"]),
                         ("Fighter's Training II", 600, "command"))
        self.assertTrue(self.at("M"))
        self.p.c[self.p.HP] = 3
        left = g.brief()["mobuls_left"]
        r = self.ok(town.college(g, "Fighter's Training I"))
        self.assertEqual((r["course"], r["mobuls"], r["message"]),
                         ("Fighter's Training I", 10, "You feel stronger!"))
        self.assertEqual(r["changed"], {"hp": [3, 12], "gold": [600, 350], "str": [8, 10],
                                        "str_base": [8, 10], "con": [10, 11]})
        self.assertEqual(g.brief()["mobuls_left"], left - 10)
        r = self.fails(town.college(g, "a"), "taken")
        self.assertEqual((r["gold"], r["changed"]), (350, {}))
        r = self.ok(town.college(g, "dance"))
        self.assertEqual((r["changed"]["dex"], r["gold"]), ([14, 17], 100))
        self.assertEqual(g.brief()["mobuls_left"], left - 20)
        self.assertEqual({k: v[1] for k, v in town.COURSES.items()},
                         dict(zip("abcdefgh", self.E.store.coursetime)))
        # a course that ends after the last mobul loses the game: not taken
        self.gold(600)
        self.p.gtime = 40000 - 999
        left = g.brief()["mobuls_left"]
        r = self.fails(town.college(g, "e"), "no_time")
        self.assertEqual((g.brief()["mobuls_left"], r["gold"], r["pending"]), (left, 600, "command"))
        self.assertEqual(self.ok(town.college(g, "h"))["changed"]["int"], [12, 13])
        # blind, the walk does not start: travel_to's own words are the reason
        self.near("L")
        self.p.c[self.p.BLINDCOUNT] = 9
        r = town.pay_taxes(g)
        self.assertEqual((r["ok"], r["why"][:13]), (False, "You are blind"), r)

    def test_dungeon_and_back(self):
        town, g = self.town, self.g
        self.fails(town.to_town(g), "not_on_level_1")
        self.near("E")
        r = self.ok(town.enter_dungeon(g))
        self.assertEqual((r["level"], r["hurt"]), ("1", 0))
        self.fails(town.enter_dungeon(g), "not_found")           # no entrance down here
        self.fails(town.sell(g, "dagger"), "not_found")
        self.assertEqual(g.brief()["level"], "1")
        # the branch office of the bank (level 8 has it) is a bank
        x, y = self.p.playerx + 1, self.p.playery
        self.d.item[x][y] = self.d.know[x][y] = self.itm.OBANK2
        self.gold(70)
        r = self.ok(town.bank(g, deposit="all"))
        self.assertEqual((r["deposited"], r["bank"], r["level"]), (70, 70, "1"))
        self.d.item[x][y] = self.d.know[x][y] = self.itm.OWALL
        self.assertEqual(self.ok(town.to_town(g))["level"], "H")
        self.assertEqual(self.ok(town.enter_dungeon(g))["level"], "1")

    def test_volcano(self):
        town, g, p = self.town, self.g, self.p
        r = self.ok(town.shaft_risk(g))
        self.assertEqual((r["weight"], r["limit"], r["slips"], r["damage"]),
                         (p.packweight(), 45 + 3 * 8, False, [0, 0]))
        self.assertEqual(g.brief()["turn"], 0)
        self.gold(100000)                                        # 100 lb of gold
        self.fails(town.enter_volcano(g, risk=True), "would_die")    # 12 HP
        p.c[p.HP] = p.c[p.HPMAX] = 50                           # the slip costs up to 50
        self.fails(town.enter_volcano(g, risk=True), "would_die")
        p.c[p.HP] = p.c[p.HPMAX] = 200
        r = self.fails(town.enter_volcano(g), "would_slip")
        self.assertEqual((r["weight"], r["limit"], r["damage"], r["level"]),
                         (p.packweight(), 69, [31, 50], "H"))
        self.assertEqual(g.brief()["turn"], 0)                   # it did not even walk there
        self.near("V")
        r = self.ok(town.enter_volcano(g, risk=True))
        self.assertEqual((r["level"], r["slips"]), ("V1", True))
        # the fall, and on seed 42 the dragons of the lair it ends in
        self.assertGreaterEqual(r["hurt"], 31, r)
        self.assertEqual(r["hp"], 200 - r["hurt"])
        self.assertEqual(r["adjacent"], [m["name"] for m in r["monsters"] if m["distance"] <= 1])

    def test_volcano_safe(self):
        town, g = self.town, self.g
        self.near("V")
        g.keys("l")
        # the shaft's own question is waiting: it is answered, no step is taken
        turn = g.brief()["turn"]
        r = town.enter_volcano(g)
        self.assertEqual((r["ok"], r["why"], r["level"], r["slips"], r["hurt"]),
                         (True, "done", "V1", False, 0), r)
        self.assertEqual(g.brief()["turn"], turn + 1)
        self.assertIsInstance(r["monsters"], list)

    def test_go_home(self):
        town, g = self.town, self.g
        self.near("H")
        r = self.fails(town.go_home(g), "no_cure")
        self.assertEqual((r["mobuls_left"], r["pending"]), (399, "command"))
        self.assertTrue(self.at("H"))
        self.give(self.itm.OPOTION, self.E.potion.PCUREDIANTH)
        r = town.go_home(g)
        self.assertEqual((r["ok"], r["why"], r["pending"]), (True, "won", "over"), r)
        self.assertTrue(r["outcome"]["won"])
        self.assertGreater(r["outcome"]["score"], 0)
        self.fails(town.go_home(g), "over")
        self.fails(town.sell(g, "dagger"), "over")
        self.fails(town.shaft_risk(g), "over")

    def test_too_late(self):
        town, g, p = self.town, self.g, self.p
        self.give(self.itm.OPOTION, self.E.potion.PCUREDIANTH)
        p.gtime = 40001
        self.near("H")
        r = self.fails(town.go_home(g), "too_late")              # going in would be death
        self.assertEqual(r["pending"], "command")
        self.assertNotIn("outcome", g.brief())

    def test_prompts(self):
        town, g, act = self.town, self.g, self.act
        self.gold(700)
        # a number is never answered for you
        g.keys("d.")
        self.assertEqual(act.pending(g)["kind"], "number")
        for r in (town.sell(g, "dagger"), town.bank(g), town.buy(g, "dagger"),
                  town.shaft_risk(g), town.enter_volcano(g), town.to_town(g)):
            self.fails(r, "not_ready")
        self.assertEqual(act.pending(g)["kind"], "number")
        g.keys("0<enter>")
        # the bank's "Which stone" has an i too, and there it sells pack item i
        self.give(self.itm.OLARNEYE)
        self.p.iven[8], self.p.iven[3] = self.p.iven[3], self.itm.ONOTHING
        self.near("$")
        g.keys("l")
        g.keys("g")
        g.keys("n")
        g.keys("s")
        self.assertIn("i", act.pending(g)["answers"])
        self.fails(town.sell(g, "dagger"), "not_ready")
        self.fails(town.go_home(g), "not_ready")
        g.keys("a")
        g.keys("<esc>")
        self.assertEqual((act.find(g, "Eye of Larn"), g.brief()["gold"]), (["i"], 700))
        # another building's question is answered "stay here" on the way out
        self.near("V")
        g.keys("l")
        self.assertEqual(act.pending(g)["answers"], ["c", "i", "<esc>"])
        r = self.ok(town.bank(g, deposit=100))
        self.assertEqual((r["bank"], r["level"]), (100, "H"))


if __name__ == "__main__":
    unittest.main()

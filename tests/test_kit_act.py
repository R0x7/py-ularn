"""pyularn.kit.act on a real seeded game in this process.  The scenarios are
staged by writing engine state; act itself only presses keys and reads state.
Run: USER=agent python3 -m unittest tests.test_kit_act"""

import os
import tempfile
import unittest


class ActTest(unittest.TestCase):
    def setUp(self):
        from pyularn import lab, skills
        from pyularn.kit import act
        self.old = {k: os.environ.get(k) for k in ("PYULARN_LAB", "PYULARN_HOME", "USER")}
        os.environ["PYULARN_LAB"] = tempfile.mkdtemp()
        self.act = act
        self.g = lab.Local("act", seed=42)
        self.E = skills.E
        self.p, self.itm, self.d = self.E.player, self.E.itm, self.E.dungeon
        self.assertEqual(self.inv(), ["a)   leather armor (being worn)",
                                      "b)   a dagger (weapon in hand)", "c)   a magic scroll"])

    def tearDown(self):
        from pyularn import mcp_server
        mcp_server.SESSION.stop()
        for k, v in self.old.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v

    # ------------------------------------------------------------ staging
    def inv(self):
        return self.g.state()["inventory"]

    def give(self, obj, arg=0):
        p = self.p
        i = next(i for i in range(p.IVENSIZE) if p.iven[i] == self.itm.ONOTHING)
        p.iven[i], p.ivenarg[i] = obj, arg
        return chr(97 + i)

    def east(self, n=1):
        return self.p.playerx + n, self.p.playery

    def put_monster(self):
        """A kobold that cannot be killed, awake, east of an unkillable player."""
        d, p = self.d, self.p
        x, y = self.east()
        d.mitem[x][y].mon = self.E.monster.KOBOLD
        d.hitp[x][y] = 9000
        d.stealth[x][y] = d.STEALTH_SEEN | d.STEALTH_AWAKE
        p.c[p.HP] = p.c[p.HPMAX] = 9000

    def ok(self, r):
        self.assertTrue(r["ok"], r)
        self.assertEqual((r["why"], r["pending"]), ("done", "command"), r)
        return r

    def fails(self, r, why):
        self.assertFalse(r["ok"], r)
        self.assertEqual(r["why"], why, r)
        return r

    # ------------------------------------------------------------ tests
    def test_find(self):
        find, g = self.act.find, self.g
        self.assertEqual(find(g, "DAGGER"), ["b"])
        self.assertEqual(find(g, "a"), ["a", "b", "c"])
        self.assertEqual(find(g, "c)"), ["c"])
        self.assertEqual(find(g, "n)"), [])      # not the end of "(being worn)"
        self.assertEqual(find(g, "sunsword"), [])

    def test_wield_wear_take_off(self):
        act, g = self.act, self.g
        r = self.ok(act.wield(g))
        self.assertEqual(r["messages"][-1], "You unwield your weapon.")
        self.assertEqual(self.inv()[1], "b)   a dagger")
        r = self.ok(act.wield(g, "dagger"))
        self.assertEqual((r["item"], r["now"]), ("b)   a dagger", "b)   a dagger (weapon in hand)"))
        self.assertEqual(r["messages"], ["What do you want to wield [b * for all - for none] ?",
                                         "You wield a dagger."])
        self.fails(act.wield(g, "leather"), "You can't wield your armor while you're wearing it!")
        self.fails(act.wield(g, "scroll"), "You can't wield item c!")
        self.fails(act.wield(g, "sunsword"), "no_item")
        # the game asks again after this one; the question must not be left waiting
        r = self.fails(act.wear(g, "dagger"), "You can't wear that!")
        self.assertEqual(r["pending"], "command")

        self.give(self.itm.OSHIELD, 2)
        self.give(self.itm.OCHAIN)
        r = self.ok(act.wear(g, "shield"))
        self.assertEqual(r["now"], "d)   a shield +2 (being worn)")
        self.fails(act.wear(g, "chain"), "You are already wearing some armor.")
        ac = g.state()["stats"]["ac"]
        # T would take the shield: the armour comes off and the shield is back on
        r = self.ok(act.take_off(g, "leather"))
        self.assertEqual(r["off"], ["a)   leather armor (being worn)"])
        self.assertEqual(self.inv()[0], "a)   leather armor")
        self.assertEqual(self.inv()[3], "d)   a shield +2 (being worn)")
        self.assertEqual(g.state()["stats"]["ac"], ac - 2)
        self.fails(act.take_off(g, "leather"), "no_item")
        self.ok(act.wear(g, "chain"))
        self.ok(act.take_off(g, "shield"))
        self.assertEqual(self.inv()[3:], ["d)   a shield +2", "e)   chain mail (being worn)"])
        # a ring or a chest can be wielded (the altar engine does)
        self.give(self.itm.OCHEST, 3)
        self.assertIn("(weapon in hand)", self.ok(act.wield(g, "chest"))["now"])

    def test_drop(self):
        act, g, p = self.act, self.g, self.p
        r = self.ok(act.drop(g, "dagger"))
        self.assertEqual((r["item"], r["now"]), ("b)   a dagger (weapon in hand)", None))
        self.assertEqual(act.find(g, "dagger"), [])
        self.assertEqual(self.d.item[p.playerx][p.playery], self.itm.ODAGGER)
        p.c[p.GOLD] = 1000
        # no gold pile on top of an item, and the turn it cost asks about the dagger
        r = self.fails(act.drop(g, "gold", 550), "There's something here already!")
        self.assertEqual((r["dropped"], r["gold"], r["pending"]), (0, 1000, "question"))
        self.fails(act.drop(g, "gold", 550), "not_ready")
        self.assertEqual(self.ok(act.dismiss(g, ignore=True))["pressed"], ["i"])
        g.keys("l")
        self.fails(act.drop(g, "gold", 1001), "bad_amount")
        r = self.ok(act.drop(g, "gold", 550))
        self.assertEqual((r["dropped"], r["gold"]), (550, 450))
        self.assertEqual(r["messages"][-1], "How much gold do you drop? 550 You drop 550 gold pieces.")
        # a second drop there fails, and its turn picks the pile up again
        r = self.fails(act.drop(g, "gold", 50), "There's something here already!")
        self.assertEqual(r["messages"][-1], "You find 550 gold pieces.")
        self.assertEqual((r["dropped"], r["gold"]), (-550, 1000))
        r = self.ok(act.drop(g, "gold"))
        self.assertEqual((r["dropped"], r["gold"]), (1000, 0))
        g.keys("l")
        self.assertEqual(g.brief()["gold"], 0)       # stepped off: it stays there

    def test_read_quaff(self):
        act, g, p = self.act, self.g, self.p
        self.give(self.itm.OPOTION, self.E.potion.PHEALING)
        self.give(self.itm.OBOOK, 1)
        r = self.ok(act.quaff(g, "potion"))
        self.assertEqual(r["messages"][1:], ["You drink a potion of healing.", "You feel better."])
        self.assertEqual(act.find(g, "potion"), [])
        self.fails(act.quaff(g, "potion"), "no_item")
        self.fails(act.quaff(g, "dagger"), "You wouldn't want to quaff that, would you?")
        spells = len(g.state()["known_spells"])
        r = self.ok(act.read(g, "book"))
        self.assertIn('Spell "', r["messages"][1])
        self.assertEqual(len(g.state()["known_spells"]), spells + 1)
        # blind or with time stopped the key asks nothing: the letter is not sent
        p.c[p.BLINDCOUNT] = 5
        r = self.fails(act.read(g, "scroll"), "no_prompt")
        self.assertEqual(r["messages"][-1], "You can't read anything when you're blind!")
        p.c[p.BLINDCOUNT] = 0
        p.c[p.TIMESTOP] = 5
        self.assertEqual(self.fails(act.read(g, "scroll"), "no_prompt")["pending"], "command")
        p.c[p.TIMESTOP] = 0
        self.assertEqual(act.effects(g), {})
        r = self.ok(act.read(g, "c)"))
        self.assertEqual(r["messages"][-1], "You read a scroll of stealth.")   # what seed 42 holds
        self.assertEqual(self.inv(), ["a)   leather armor (being worn)",
                                      "b)   a dagger (weapon in hand)"])
        fx = act.effects(g)
        self.assertEqual(list(fx), ["Stealth"])
        self.assertGreater(fx["Stealth"], 100)

    def test_cast(self):
        act, g, p = self.act, self.g, self.p
        turn = g.brief()["turn"]
        self.fails(act.cast(g, "pro"), "unknown_spell")
        self.fails(act.cast(g, "mle", "l"), "bad_direction")     # a compass name, not a key
        p.c[p.SPELLS] = 0
        self.fails(act.cast(g, "mle", "e"), "no_spell_points")
        self.assertEqual(g.brief()["turn"], turn)                # nothing was pressed
        p.c[p.SPELLS], p.c[p.INTELLIGENCE] = 40, 30
        # no direction given: the question is left for the caller
        r = self.fails(act.cast(g, "mle"), "direction_needed")
        self.assertEqual(r["pending"], "direction")
        self.assertEqual(act.pending(g)["prompt"], "In What Direction?")
        self.assertFalse(act.dismiss(g)["ok"])
        g.keys("h")
        self.assertEqual(g.brief()["sp"], 39)
        r = self.ok(act.cast(g, "mle", "e"))
        self.assertEqual(r["messages"], [
            "Enter your spell [D for list, ESC to abort]: mle (magic missile)",
            "In What Direction? East"])
        p.spelknow[self.E.spell.SPELL_PRO] = 1
        self.ok(act.cast(g, "pro", "e"))                         # asks no direction: none sent
        self.assertEqual(g.state()["position"]["x"], p.playerx)
        self.assertIn("Protect", " ".join(act.effects(g)))
        p.c[p.INTELLIGENCE] = 0
        x = p.playerx
        r = self.fails(act.cast(g, "mle", "e"), "fizzled")       # and the direction is not a step
        self.assertEqual((r["messages"][-1], p.playerx), ("It didn't work!", x))
        p.c[p.TIMESTOP] = 2
        self.fails(act.cast(g, "mle", "e"), "time_stopped")
        p.c[p.TIMESTOP], p.c[p.INTELLIGENCE] = 0, 30
        p.spelknow[30] = 1
        self.fails(act.cast(g, g.state()["known_spells"][-1][:3], "e"), "inexperienced")

        class Liar:     # a state that lists a spell the game does not know
            def __getattr__(self, name):
                return getattr(g, name)

            def state(self):
                st = g.state()
                st["known_spells"].append("zzz (none)")
                return st

        r = self.fails(act.cast(Liar(), "zzz"), "unknown_spell")
        self.assertEqual(r["pending"], "command")

    def test_pending_dismiss(self):
        act, g, p, d = self.act, self.g, self.p, self.d
        self.assertEqual(act.pending(g), {"kind": "command", "answers": [], "display": "map",
                                          "prompt": ""})
        self.assertEqual(act.dismiss(g)["pressed"], [])
        for keys, kind, prompt, pressed in (
                ("i", "pause", "--- press space to continue ---", ["<space>"]),
                ("?", "pause", "---- Press return to exit, space for more help ----", ["<esc>"]),
                ("w", "menu", "What do you want to wield [b * for all - for none] ?", ["<esc>"]),
                ("d*", "pause", "--- press space to continue ---", ["<space>", "<esc>"]),
                ("c", "menu", "Enter your spell [D for list, ESC to abort]:", ["<esc>"])):
            g.keys(keys)
            pend = act.pending(g)
            self.assertEqual((pend["kind"], pend["prompt"]), (kind, prompt))
            self.fails(act.wield(g, "dagger"), "not_ready")
            r = act.dismiss(g)
            self.assertEqual((r["ok"], r["pressed"]), (True, pressed), keys)
        # a number is never answered: Enter alone would mean "all of it"
        p.c[p.GOLD] = 700
        g.keys("d.")
        self.assertEqual(act.pending(g)["kind"], "number")
        r = act.dismiss(g, ignore=True)
        self.assertEqual((r["ok"], r["why"], r["pressed"]), (False, "number", []))
        g.keys("0<enter>")
        self.assertEqual((act.pending(g)["kind"], g.brief()["gold"]), ("command", 700))
        # nor is quitting
        g.keys("Q")
        self.assertEqual(act.dismiss(g, ignore=True)["why"], "question")
        g.keys("n")
        # an item's question is ignored only when asked to
        (x, y), (x2, _) = self.east(), self.east(2)
        d.item[x][y], d.item[x2][y] = self.itm.OCHEST, self.itm.OALTAR
        g.keys("l")
        pend = act.pending(g)
        self.assertEqual((pend["kind"], pend["answers"]), ("question", ["o", "t", "i", "<esc>"]))
        self.assertEqual(act.dismiss(g)["why"], "question")
        self.assertEqual(act.dismiss(g, ignore=True)["pressed"], ["i"])
        # an altar's never: ignoring it can summon a monster
        g.keys("l")
        self.assertEqual(act.pending(g)["prompt"], "Do you (p) pray  (d) desecrate, or (i) ignore it?")
        r = act.dismiss(g, ignore=True)
        self.assertEqual((r["ok"], r["pressed"]), (False, []))
        self.assertEqual(self.fails(act.quaff(g, "dagger"), "not_ready")["pending"], "question")

    def test_shop(self):
        act, g = self.act, self.g
        self.assertEqual(g.call("travel_to", target="bank")["report"]["result"], "arrived")
        self.assertEqual(act.pending(g)["prompt"], "Do you (g) go inside, or (i) stay here?")
        self.assertFalse(act.dismiss(g)["ok"])
        g.keys("g")
        pend = act.pending(g)
        self.assertEqual((pend["kind"], pend["display"]), ("question", "text"))
        r = act.dismiss(g)                   # esc leaves the bank
        self.assertEqual((r["ok"], r["pressed"]), (True, ["<esc>"]))
        # on a shop square every turn brings the question back
        r = act.wield(g)
        self.assertEqual((r["ok"], r["pending"]), (True, "question"))
        self.assertEqual(act.dismiss(g, ignore=True)["pressed"], ["i"])
        # so taking the armour off from under a shield stops half way there
        self.give(self.itm.OSHIELD)
        self.assertEqual(act.wear(g, "shield")["pending"], "question")
        act.dismiss(g, ignore=True)
        r = self.fails(act.take_off(g, "leather"), "interrupted")
        self.assertEqual((r["off"], r["pending"]), (["d)   a shield (being worn)"], "question"))

    def test_already(self):
        act, g = self.act, self.g
        turn = g.brief()["turn"]
        for r in (act.wield(g, "dagger"), act.wear(g, "leather")):
            self.assertEqual((r["ok"], r["why"], r["item"]), (True, "already", r["now"]))
        self.ok(act.wield(g))
        self.assertEqual(act.wield(g)["why"], "already")
        self.assertEqual(g.brief()["turn"], turn + 1)        # only the unwielding took a turn

    def test_pulverization(self):
        act, g = self.act, self.g
        for _ in range(2):
            self.give(self.itm.OSCROLL, self.E.scroll.SPULVERIZE)
        self.fails(act.read(g, "d)", "east"), "bad_direction")
        r = self.fails(act.read(g, "d)"), "direction_needed")
        self.assertEqual((r["pending"], r["messages"][-1]), ("direction", "In What Direction?"))
        self.fails(act.read(g, "e)", "e"), "not_ready")
        g.keys("l")
        self.assertEqual(act.find(g, "d)"), [])
        r = self.ok(act.read(g, "pulverization", "e"))
        self.assertEqual((r["messages"][-1], r["now"]), ("In What Direction? East", None))
        self.assertEqual(self.ok(act.read(g, "scroll", "e"))["messages"][-1],
                         "You read a scroll of stealth.")    # asks no direction: none sent

    def test_pit(self):
        act, g, p = self.act, self.g, self.p
        self.d.item[p.playerx][p.playery] = self.itm.OPIT
        p.c[p.GOLD] = 100
        r = self.fails(act.drop(g, "gold", 40), "pit")
        self.assertEqual((r["dropped"], r["gold"]), (40, 60))
        r = self.fails(act.drop(g, "scroll"), "pit")
        self.assertEqual((r["now"], r["messages"][-1]), (None, "It disappears down the pit."))

    def test_cast_that_does_nothing(self):
        act, g, p, spell = self.act, self.g, self.p, self.E.spell
        p.c[p.SPELLS], p.c[p.INTELLIGENCE], p.c[p.WISDOM], p.c[p.LEVEL] = 90, 30, 0, 30
        for s in (spell.SPELL_SLE, spell.SPELL_PHA, spell.SPELL_GEN):
            p.spelknow[s] = 1

        def cast(code):     # past the 1 in 23 that fizzles whatever the spell
            for _ in range(9):
                r = act.cast(g, code, "e")
                if "It didn't work!" not in r["messages"]:
                    return r

        self.assertEqual(self.fails(cast("sle"), "no_target")["messages"][-1],
                         "In What Direction? East  There wasn't anything there!")
        r = self.fails(cast("pha"), "fizzled")      # the screen wrapped the line
        self.assertEqual(r["messages"][-1], "believe the illusions!")
        p.c[p.CONFUSE] = 9
        self.assertEqual(self.fails(cast("mle"), "confused")["pending"], "command")
        p.c[p.CONFUSE] = 0
        r = self.fails(cast("gen"), "number_needed")
        self.assertEqual(r["pending"], "number")
        self.fails(act.cast(g, "mle", "e"), "not_ready")
        g.keys("0<enter>")
        self.assertEqual(g.brief()["messages"][-1], "You sense failure!")

    def test_monster_and_game_over(self):
        act, g, p = self.act, self.g, self.p
        self.put_monster()
        self.give(self.itm.OSHIELD)
        r = self.ok(act.wear(g, "shield"))
        self.assertEqual(r["adjacent"], ["kobold"])
        for _ in range(20):                  # until the kobold lands a hit at the wrong moment
            r = act.take_off(g, "leather")
            if not r["ok"]:
                break
            self.ok(act.wear(g, "leather"))
        r = self.fails(r, "hurt")
        self.assertGreater(r["hurt"], 0)
        self.assertEqual(r["off"], [l for l in ("a)   leather armor (being worn)",
                                                "d)   a shield (being worn)")
                                    if l.replace(" (being worn)", "") in self.inv()])
        p.c[p.HP] = 1
        for _ in range(60):                  # killed in the middle of an action
            r = act.wield(g, None if act.find(g, "weapon in hand") else "dagger")
            if r["pending"] != "command":
                break
        r = self.fails(r, "over")
        self.assertEqual((r["hp"] <= 0, r["pending"]), (True, "over"))
        self.assertEqual(act.pending(g)["kind"], "over")
        self.assertEqual(self.fails(act.wield(g), "over")["pending"], "over")
        self.assertEqual(self.fails(act.cast(g, "mle", "e"), "over")["pending"], "over")
        r = act.dismiss(g)
        self.assertEqual((r["ok"], r["why"], r["pressed"]), (False, "over", []))


if __name__ == "__main__":
    unittest.main()

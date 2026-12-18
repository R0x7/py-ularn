"""The lab: a game is its log of keys, so it can be rewound and rebuilt."""

import os
import tempfile
import unittest

from pyularn import lab


class LabTest(unittest.TestCase):
    def test_rewind_and_rebuild(self):
        os.environ["PYULARN_LAB"] = tempfile.mkdtemp(prefix="pyularn-lab-")
        g = lab.Local("t", seed=42)
        g.call("travel_to", target="dungeon entrance")
        self.assertEqual(g.keys("g")["brief"]["level"], "1")
        g.mark("in")
        g.call("explore")
        g.call("explore")
        after = g.brief()
        self.assertGreater(after["turn"], 33)
        # the same keys in a fresh engine give the same game
        self.assertIsNone(lab.verify("t")["mismatch"])
        self.assertEqual(lab.Local("t").brief(), after)
        # a rewind drops the actions after the mark and counts itself
        back = lab.Local("t").rewind("in")
        self.assertEqual((back["n"], back["brief"]["turn"], back["note"]), (2, 33, None))
        meta = lab.Local("t").log()["meta"]
        self.assertEqual((meta["rewinds"], meta["discarded_actions"]), (1, 2))
        self.assertTrue(g.request(op="state")["state"]["score"]["if_won"] > 0)


if __name__ == "__main__":
    unittest.main()

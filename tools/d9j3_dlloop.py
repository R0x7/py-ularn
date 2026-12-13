"""tools/d6h2_dlloop.py with an extra junk list, for a rich character whose pack is the limit.

    DLJUNK="ruby,sapphire,emerald,diamond,sleep,dagger" python tools/d9j3_dlloop.py GAME [ROUNDS] [d6h2_dlloop options]

Same loop and stops as d6h2_dlloop (lance strike / mle on lemmings / pick_up / explore); the
comma-separated words in env DLJUNK (default: gems, the regeneration +1 ring is not covered) are
added to its JUNK list, so pick_up never walks to those items and the pack stays free for books,
scrolls and potions.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import d6h2_dlloop  # noqa: E402

extra = os.environ.get("DLJUNK", "ruby,sapphire,emerald,diamond,potion of sleep,dagger,spear")
d6h2_dlloop.JUNK = tuple(d6h2_dlloop.JUNK) + tuple(w.strip() for w in extra.split(",") if w.strip())

if __name__ == "__main__":
    sys.exit(d6h2_dlloop.main(sys.argv[1:]))

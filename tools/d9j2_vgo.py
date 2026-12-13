"""Walk to X,Y with tools/ustep.py (one key per call, BFS over known squares), answering item
prompts on the way: books are read ('r'), everything else is ignored ('i') unless --take is
given (then potions/scrolls are taken). Stops on any HP loss, a demon/tickles message, an
unseen attacker, a step that did not happen, or a non-item prompt.

    python tools/d9j2_vgo.py GAME X Y [--take] [--avoid X,Y ...] [--max N]

Why: ustep.goto stops at every item prompt, and on rich volcano levels (dragon drops) a
20-square walk can need 6+ restarts. Uses only get_state and send_keys.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame  # noqa: E402
import ustep  # noqa: E402


def main(a):
    g, x, y = a[0], int(a[1]), int(a[2])
    take = "--take" in a
    mx = int(a[a.index("--max") + 1]) if "--max" in a else 12
    avoid = []
    if "--avoid" in a:
        for v in a[a.index("--avoid") + 1:]:
            if v.startswith("--"):
                break
            avoid.append(tuple(int(t) for t in v.split(",")))
    for _ in range(mx):
        s = ustep.state(g)
        if s["input"]["kind"] != "command":
            ans = s["input"].get("answers") or []
            msg = " ".join(s["messages"][-2:])
            if "t" in ans and "i" in ans:
                k = "r" if ("book" in msg and "r" in ans) else ("t" if take and ("potion" in msg or "scroll" in msg) else "i")
                ugame.request(g, "send_keys", {"keys": k})
                print("item:", msg[-70:], "->", k)
                continue
            print("STOP prompt", msg)
            return 2
        if (s["position"]["x"], s["position"]["y"]) == (x, y):
            print("arrived")
            return 0
        keys = ustep.path(s, (x, y), avoid=avoid)
        if not keys:
            print("no path")
            return 2
        r = ustep.walk(g, keys)
        s2 = ustep.state(g)
        m = " ".join(s2["messages"][-4:]).lower()
        if s2["stats"]["hp"] < s["stats"]["hp"] or "demon" in m or "tickles" in m or "lucifer" in m:
            print("STOP danger", m)
            return 2
        if any(not q.get("seen", True) and q.get("turns_ago", 9) <= 1 for q in s2.get("attacked_by", [])):
            print("STOP unseen attacker")
            return 2
        if r == "done":
            continue
        if s2["input"]["kind"] != "command":
            continue
        print("STOP walk:", r)
        return 2
    print("max rounds")
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

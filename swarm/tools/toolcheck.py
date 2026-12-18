"""Self-check of the key recipes in swarm/mechanics/tools-api.md.

    USER=agent PYTHONPATH=. python3 swarm/tools/toolcheck.py [-v]

Plays each recipe on a throw-away headless game through the MCP handlers and
asserts the prompts (state["input"]["answers"]), the screen text and the turns
spent.  RESEARCH ONLY: most scenes are set by editing engine state (gold, items
in the pack, an altar next to the player), which is not legal play.  The key
strings themselves are what a legal game sends.  Run it again after any change
to pyularn/skills.py or mcp_server.py: a FAIL names the recipe that moved.
"""
import functools
import json
import os
import shutil
import sys
import tempfile
import time

os.environ.setdefault("USER", "agent")
HOME = tempfile.mkdtemp(prefix="pyularn-toolcheck-")
os.environ["PYULARN_HOME"] = HOME

from pyularn import mcp_server as ms  # noqa: E402

S = ms.SESSION
VERBOSE = "-v" in sys.argv
RESULTS = []


def new(seed=42, cls="rogue"):
    shutil.rmtree(HOME, ignore_errors=True)   # a win in this home would force difficulty 1
    os.makedirs(HOME)
    ms.tool_new_game({"seed": seed, "character_class": cls, "difficulty": 0})
    from pyularn import dungeon, itm, monster, player, potion, scroll
    return dungeon, itm, monster, player, potion, scroll


def call(name, **args):
    tool = ms.TOOLS_BY_NAME[name]
    try:
        ms._check_args(tool, args)
        text = tool["handler"](args)
    except ms.ToolError as e:
        return {"error": str(e)}
    head = text.split("\n\nStatus: ")[0]
    return json.loads(head[len("Skill result:\n"):]) if head.startswith("Skill result:\n") else {"note": head}


def keys(k):
    """Send keys; return (turns spent, answers now wanted, last screen lines)."""
    from pyularn import player
    t = player.gtime
    call("send_keys", keys=k, stop_when_hurt=False)
    lines = [l.strip() for l in S.screen().split("\n") if l.strip()]
    out = (player.gtime - t, S.input_state().get("answers", S.input_state()["kind"]), lines[-6:])
    if VERBOSE:
        print("   %-18r turns+%d  wants %s\n      | %s" % (k, out[0], out[1], lines[-1][:100]))
    return out


def check(name, ok, detail=""):
    ok = bool(ok)
    RESULTS.append(ok)
    print("%s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   <-- " + str(detail)))


def quiet(dungeon, monster):
    """SANDBOX: no monsters on the level, none spawning."""
    for x in range(dungeon.MAXX):
        for y in range(dungeon.MAXY):
            dungeon.mitem[x][y].mon = 0
    monster.rmst = 10 ** 6


def give(player, obj, arg=0):
    """SANDBOX: put an item in the pack; returns its slot letter."""
    before = list(player.iven)
    player.take(obj, arg)
    return next(chr(97 + i) for i in range(player.IVENSIZE) if player.iven[i] != before[i])


def main():
    GI, COMMAND = ["g", "i", "<esc>"], "command"

    # ---- commands at turn 0 (legal: nothing edited)
    dungeon, itm, monster, player, potion, scroll = new()
    t, want, _ = keys("i")
    check("i lists the pack: 0 turns, only <space> leaves it", t == 0 and want == ["<space>"], want)
    t, want, _ = keys("g\\<esc><space>")
    check("keys sent at 'press space' are swallowed until <space>", t == 0 and want == COMMAND, want)
    check("g (weight), \\ (spells), <space>, o, O, wall bump: 0 turns", keys("g\\<space>oO")[0] == 0)
    for _ in range(3):
        keys("h")
    x = player.playerx
    check("walking off the map edge costs no turn", keys("hhhh")[0] == x and player.playerx == 0, x)
    check("P ^ C ~ + cost a turn each", keys("P^C~+")[0] == 5)
    check("T: 1 turn, no question", keys("T")[0] == 1 and "armor is off" in S.screen())
    t, want, scr = keys("Wa")
    check("Wa: wear, 1 turn", t == 1 and "You put on your leather armor" in scr[-1], scr[-1])
    t, want, scr = keys("w-")
    check("w-: unwield, 1 turn", t == 1 and "unwield" in scr[-1])
    check("wb: wield, 1 turn", keys("wb")[0] == 1 and "You wield a dagger" in S.screen())
    t, want, scr = keys("Wb")
    check("W<not armour> asks again (needs <esc>)", "*" in want and "can't wear that" in scr[-2], want)
    keys("<esc>")
    t, want, scr = keys("cmle")
    check("cmle asks 'In What Direction?' (hjklyubn only)", want == list("hjklyubn"), want)
    check("a non-direction key there is swallowed", keys("5L.")[1] == list("hjklyubn"))
    check("direction answers it: 1 turn in all", keys("l")[0] == 1 and player.c[player.SPELLS] == 0)
    t, want, scr = keys("c")
    check("c with 0 spell points asks nothing (1 turn)", want == COMMAND and "don't have any spells" in scr[-1], scr[-1])
    t, want, scr = keys("rc")
    check("rc reads the Rogue's scroll: stealth", t == 1 and "stealth" in scr[-1] and "Stealth" in S.state()["effects"], scr[-1])
    r = call("rest", turns=3)
    check("rest(turns=3) -> waited, 3 turns", r.get("result") == "waited" and r.get("turns") == 3, r)

    # ---- town errands (SANDBOX gold and items)
    dungeon, itm, monster, player, potion, scroll = new()
    player.c[player.GOLD] = 300000
    gem = give(player, itm.ORUBY, 30)
    r = call("buy")
    check("buy() with no items -> listed, back on the map", r.get("result") == "listed" and len(r["stock"]) > 50
          and S.input_state()["kind"] == COMMAND, r.get("result"))
    r = call("buy", items=["chain mail", "healing", "potion of healing"])
    check("buy: exact name bought, ambiguous part refused", [b["name"] for b in r.get("bought", ())] ==
          ["chain mail", "potion of healing"] and "matches several" in r["failed"][0]["why"], r)
    check("after buy you stand on the store with NO question; g is then 'pack weight'",
          S.input_state()["kind"] == COMMAND and keys("g")[0] == 0 and "weighs" in S.screen())
    t, want, _ = keys(".")
    check("a turn on a building ('.') asks again", t == 1 and want == GI, want)
    gold = player.c[player.GOLD]
    t, want, _ = keys("g<space>n<esc>")       # page 2, row n = potion of healing 900
    check("store keys g <space> n <esc>: bought, 0 turns", t == 0 and gold - player.c[player.GOLD] == 900
          and want == COMMAND, (t, gold - player.c[player.GOLD], want))
    r = call("travel_to", target="trading_post")
    check("travel_to building -> arrived with its question waiting", r.get("result") == "arrived"
          and S.input_state().get("answers") == GI, r.get("result"))
    r2 = call("rest", turns=1)
    check("a skill started on a question refuses and presses nothing", "asking something" in r2.get("error", ""), r2)
    slot = next(l[0] for l in S.state()["inventory"] if "chain mail" in l)
    gold = player.c[player.GOLD]
    t, want, scr = keys("g" + slot)
    check("trading post g<slot> -> offer, y/n", "is worth 170 gold" in scr[-1] and "y" in want, scr[-1])
    t, want, _ = keys("y<esc>")
    check("y sells, <esc> leaves: 0 turns", player.c[player.GOLD] - gold == 170 and want == COMMAND and t == 0)
    call("travel_to", target="bank")
    t, want, scr = keys("g")
    check("bank g -> d w s <esc>", want == ["d", "w", "s", "<esc>"], want)
    keys("d<enter>")
    check("bank d<enter> deposits everything", player.c[player.GOLD] == 0 and player.c[player.BANKACCOUNT] > 0)
    keys("w1000<enter>")
    check("bank w1000<enter>", player.c[player.GOLD] == 1000)
    keys("s" + gem)
    check("bank s<slot> sells a gem at 100 x its value", player.c[player.GOLD] == 1000 + 3000, player.c[player.GOLD])
    t, want, _ = keys("s")
    check("'Which stone' has no <esc>: only a slot letter or * ends it", "<esc>" not in want and keys("<esc>")[1] == want)
    keys("a<esc>")
    check("bank: 0 turns in all", S.input_state()["kind"] == COMMAND)
    call("travel_to", target="college")
    t0 = player.gtime
    keys("gh<esc>")
    check("college gh<esc>: History of Ularn, +501 turns (5 mobuls and one), INT +1", player.gtime - t0 == 501
          and player.c[player.INTELLIGENCE] == 13, player.gtime - t0)
    call("travel_to", target="lrs")
    t, want, _ = keys("g")
    check("LRS g -> p <esc>", want == ["p", "<esc>"], want)
    keys("<esc>")
    call("travel_to", target="home")
    t, want, _ = keys("g")
    check("home g without the cure -> <esc>/<enter>", want == ["<esc>", "<enter>"], want)
    keys("<esc>")

    # ---- the volcano shaft (legal)
    r = call("take_stairs", volcano=True)
    check("take_stairs(volcano=True) -> changed_level, V1", r.get("result") == "changed_level" and r.get("level") == "V1", r)
    dungeon, itm, monster, player, potion, scroll = new()
    call("travel_to", target="volcano")
    t, want, scr = keys("c")
    check("shaft by keys: travel_to volcano, then c", dungeon.level == 16 and "climb down" in scr[-1], scr[-1])

    # ---- dungeon: altar, floor questions, stairs (SANDBOX scene on DL1)
    dungeon, itm, monster, player, potion, scroll = new()
    r = call("take_stairs")
    check("take_stairs() in town -> DL1 at (33, 15)", r.get("level") == "1" and r["position"] == {"x": 33, "y": 15}, r)
    quiet(dungeon, monster)
    px, py = player.playerx, player.playery
    for dx, obj, arg in ((1, itm.OALTAR, 0), (-1, itm.OPOTION, potion.PHEALING), (-2, itm.OSTAIRSDOWN, 0)):
        dungeon.item[px + dx][py], dungeon.iarg[px + dx][py], dungeon.know[px + dx][py] = obj, arg, obj
    player.c[player.GOLD] = 500
    r = call("travel_to", target="altar")
    check("travel_to altar stops next to it? no: it arrives ON it with the question", r.get("result") == "arrived"
          and S.input_state().get("answers") == ["p", "d", "i", "<esc>"], (r, S.input_state()))
    t, want, _ = keys("p")
    check("p -> m/j with no escape", want == ["m", "j"] and keys("<esc>")[1] == ["m", "j"], want)
    t, want, _ = keys("m-1<enter>")
    check("a negative gift asks p/d/i again: the only way back out of m", want == ["p", "d", "i", "<esc>"], want)
    t, want, _ = keys("pm50<enter>")
    check("pm50<enter>: paid, 0 turns, command prompt", t == 0 and player.c[player.GOLD] == 450 and want == COMMAND, (t, want))
    t, want, _ = keys(".")
    check("'.' on the altar brings the question back (1 turn a prayer)", t == 1 and want == ["p", "d", "i", "<esc>"], want)
    t, want, _ = keys("pm50<enter>.pm50<enter>.pm50<enter>")
    check("three prayers in one send_keys", player.c[player.GOLD] == 300 and t == 2, (t, player.c[player.GOLD]))
    r = call("travel_to", x=px, y=py)
    check("with the altar underfoot a walk still starts (no question pending)", r.get("result") == "arrived", r)
    quiet(dungeon, monster)
    r = call("pick_up", target="potion")
    check("pick_up -> done, taken with its slot", r.get("result") == "done" and r["taken"][0].get("slot"), r)
    slot = r["taken"][0]["slot"]
    r = call("travel_to", target="stairs_down")
    check("stairs question: s u d i <esc>", S.input_state().get("answers") == ["s", "u", "d", "i", "<esc>"], S.input_state())
    t, want, scr = keys("i")
    check("i = stay: 0 turns, command prompt", t == 0 and want == COMMAND, want)
    t, want, scr = keys("q" + slot)
    check("q<slot> on the stairs: 1 turn, and the turn brings the stairs question back",
          t == 1 and want == ["s", "u", "d", "i", "<esc>"] and not any(l.startswith(slot + ")") for l in S.state()["inventory"]), want)
    r = call("take_stairs")
    check("take_stairs with that question showing refuses", "asking something" in r.get("error", ""), r)
    keys("i")
    r = call("take_stairs")
    check("take_stairs() standing on the stairs, no question: steps off and on, 2 steps",
          r.get("result") == "changed_level" and r.get("steps") == 2 and r.get("level") == "2", r)

    # ---- spells and scrolls with and without a direction (SANDBOX)
    t, want, _ = keys(".")
    check("you arrive ON the up stairs: the first turn spent there asks their question",
          want == ["s", "u", "d", "i", "<esc>"], want)
    dungeon, itm, monster, player, potion, scroll = new()      # in town, nothing underfoot
    player.spelknow[0] = 1          # pro
    player.c[player.SPELLS] = 5
    player.c[player.INTELLIGENCE] = 30      # no fizzle
    pul = give(player, itm.OSCROLL, next(i for i, n in enumerate(scroll.scrollname) if "pulveriz" in n))
    shield = give(player, itm.OSHIELD, 0)
    t, want, scr = keys("cpro")
    check("cpro: no direction asked, 1 turn", t == 1 and want == COMMAND
          and "Protect" in " ".join(S.state()["effects"]), (want, S.state()["effects"]))
    t, want, _ = keys("r" + pul)
    check("scroll of pulverization asks a direction", want == list("hjklyubn"), want)
    keys("l")
    keys("W" + shield)
    keys("T")
    check("T takes the shield off first", "shield is off" in S.screen() and any("being worn" in l for l in S.state()["inventory"]))

    # ---- the win (SANDBOX cure), last: it writes the scoreboard of this home
    dungeon, itm, monster, player, potion, scroll = new()
    give(player, itm.OPOTION, potion.PCUREDIANTH)
    call("travel_to", target="home")
    keys("g")
    out = S.final_outcome() or {}
    check("home g with the cure: outcome won at once, turns = gtime", out.get("won") and out.get("turns") == 56, out)
    check("the game still waits for <enter> after the win; skills refuse", not S.term.finished
          and "over" in call("rest", turns=1).get("error", ""))
    ms.tool_new_game({"seed": 43, "character_class": "rogue", "difficulty": 0})
    check("a win abandoned before its first <enter> is not on the scoreboard", S.state()["difficulty"] == 0)
    from pyularn import itm, player, potion
    give(player, itm.OPOTION, potion.PCUREDIANTH)
    call("travel_to", target="home")
    keys("g<enter>")
    ms.tool_new_game({"seed": 43, "character_class": "rogue", "difficulty": 0})
    check("after that <enter> the next game on the SAME home is forced to difficulty 1",
          S.state()["difficulty"] == 1, S.state()["difficulty"])

    # ---- speed: skills._ids rebuilds its sets through importlib for every cell
    from pyularn import skills
    plain = skills._ids

    def walk(fn):
        new()
        skills._ids = fn
        fed, feed = [], S.term.feed
        S.term.feed = lambda k: (fed.extend(k), feed(k))[1]
        t0 = time.time()
        call("travel_to", target="home")
        skills._ids = plain
        return time.time() - t0, fed

    slow, a = walk(plain)
    fast, b = walk(functools.lru_cache(None)(plain))
    check("memoised skills._ids presses the same keys", a == b and len(a) == 56, len(a))
    print("      travel_to home, 56 steps: %.0f ms a step; with skills._ids memoised %.0f ms"
          % (1000 * slow / 56, 1000 * fast / 56))
    S.stop()
    shutil.rmtree(HOME, ignore_errors=True)
    print("%d of %d passed" % (sum(RESULTS), len(RESULTS)))
    return 0 if all(RESULTS) else 1


if __name__ == "__main__":
    sys.exit(main())

"""Play pyularn from a shell, one tool call per command, with the game kept
alive between commands. For agents that can run shell commands but cannot
load the MCP server (a subagent, a script).

    python tools/ugame.py start G1 --record runs/d0     # starts a daemon for game G1
    python tools/ugame.py call G1 new_game '{"character_class":"rogue","difficulty":0,"seed":11}'
    python tools/ugame.py call G1 send_keys '{"keys":"i"}'
    python tools/ugame.py call G1 get_state
    python tools/ugame.py cast G1 mle k     # cast; the direction is sent only if asked for
    python tools/ugame.py unlock G1         # lift the unseen-monster lock (see LOCKED_TOOLS)
    python tools/ugame.py stop G1

Each game has its own daemon (one MCP server process, so one game) and its
own PYULARN_HOME, so games running side by side never share a scoreboard.
Tools and arguments are exactly the MCP server's (see README). The reply is
the tool's text; a refused call prints the error and exits 1.
"""

import json
import os
import socket
import subprocess
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.environ.get("UGAME_DIR", os.path.join(ROOT, ".ugame"))


def _sock(name):
    return os.path.join(BASE, name + ".sock")


def _recv_all(conn):
    chunks = []
    while True:
        b = conn.recv(65536)
        if not b:
            return b"".join(chunks)
        chunks.append(b)


def serve(name, record):
    """Daemon: own one MCP server, answer one request per connection."""
    home = os.path.join(BASE, name + ".home")
    os.makedirs(home, exist_ok=True)
    env = dict(os.environ, PYTHONPATH=ROOT, PYULARN_HOME=home)
    cmd = [sys.executable, "-m", "pyularn.mcp_server"]
    if record:
        cmd += ["--record", os.path.abspath(record)]
    proc = subprocess.Popen(cmd, cwd=ROOT, env=env, stdin=subprocess.PIPE,
                            stdout=subprocess.PIPE, stderr=open(os.path.join(BASE, name + ".log"), "a"),
                            text=True, encoding="utf-8")
    n = [0]

    def rpc(method, params):
        n[0] += 1
        proc.stdin.write(json.dumps({"jsonrpc": "2.0", "id": n[0], "method": method, "params": params}) + "\n")
        proc.stdin.flush()
        while True:
            line = proc.stdout.readline()
            if not line:
                raise RuntimeError("MCP server exited")
            msg = json.loads(line)
            if msg.get("id") == n[0]:
                return msg

    rpc("initialize", {"protocolVersion": "2025-06-18", "capabilities": {},
                       "clientInfo": {"name": "ugame", "version": "1"}})
    path = _sock(name)
    if os.path.exists(path):
        os.unlink(path)
    srv = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    srv.bind(path)
    srv.listen(4)
    lock = None   # why walking skills are refused, after a sign of an unseen monster
    last_text = ""  # the previous action's reply, so messages still on screen are not new signs
    rest_stop = None  # why the last `rest` stopped early: the next rest is refused once
    last_int = None   # INT in the last reply that showed stats (int_warning)
    pending_rq = ""   # "r"/"q" when the last send_keys ended on a bare read/quaff key
    seen_hp = None    # HP when the client last looked (get_state) or last passed the HP check
    while True:
        conn, _ = srv.accept()
        with conn:
            try:
                req = json.loads(_recv_all_req(conn))
            except (OSError, ValueError):
                continue  # the client went away before sending a whole request
            if req.get("tool") == "__stop__":
                _reply(conn, json.dumps({"ok": True, "text": "stopped"}).encode())
                break
            if req.get("tool") == "__unlock__":
                lock = None
                _reply(conn, json.dumps({"ok": True, "text": "unlocked"}).encode())
                continue
            if req.get("tool") == "rest" and rest_stop and not (req.get("args") or {}).pop("again_ok", None):
                why, rest_stop = rest_stop, None
                _reply(conn, json.dumps({"ok": False, "text": (
                    "REFUSED by the bridge: your last rest stopped with %s. Look at the monsters and act "
                    "(flee, missile, quaff) before resting again; a d5 game died resting through "
                    "monster_adjacent and hurt. Pass \"again_ok\": true if you have checked." % why)}).encode())
                continue
            (req.get("args") or {}).pop("again_ok", None)
            if req.get("tool") == "take_stairs" and not (req.get("args") or {}).pop("stairs_ok", None):
                try:
                    st = json.loads("\n".join(c.get("text", "") for c in
                                              rpc("tools/call", {"name": "get_state", "arguments": {}})["result"]["content"]))
                    why = stairs_guard(st)
                except Exception:
                    why = None
                if why:
                    _reply(conn, json.dumps({"ok": False, "text": "REFUSED by the bridge: " + why}).encode())
                    continue
            if req.get("tool") == "rest" and not (req.get("args") or {}).pop("bottom_ok", None):
                try:
                    st = json.loads("\n".join(c.get("text", "") for c in
                                              rpc("tools/call", {"name": "get_state", "arguments": {}})["result"]["content"]))
                    why = bottom_guard(st, ".") or volcano_rest_guard(st) or rest_near_guard(st)
                except Exception:
                    why = None
                if why:
                    _reply(conn, json.dumps({"ok": False, "text": "REFUSED by the bridge: " + why}).encode())
                    continue
            if lock and req.get("tool") in LOCKED_TOOLS:
                _reply(conn, json.dumps({"ok": False, "text": LOCK_TEXT % lock}).encode())
                continue
            if req.get("tool") in ("send_keys", "fight", "move", "explore", "travel_to", "pick_up", "take_stairs"):
                try:
                    st = json.loads("\n".join(c.get("text", "") for c in
                                              rpc("tools/call", {"name": "get_state", "arguments": {}})["result"]["content"]))
                    why = hp_guard(st, seen_hp)
                    if not why and req.get("tool") == "send_keys":
                        a = req.get("args") or {}
                        k = a.get("keys", "")
                        # "r" then the letter in a separate call must not get round unknown_guard
                        if pending_rq and k and not a.get("unknown_ok"):
                            why = unknown_guard(st, pending_rq + k[0])
                        if not why:
                            why = altar_guard(st, k) or move_guard(st, a)
                        pending_rq = k[-1] if (not why and k and k[-1] in "rq"
                                               and (st.get("input") or {}).get("kind") == "command"
                                               and len(k) == 1) else ""
                    if not why:
                        seen_hp = (st.get("stats") or {}).get("hp")
                except Exception:
                    why = None
                (req.get("args") or {}).pop("multi_ok", None)  # bridge-only flags
                for f in ("unknown_ok", "bottom_ok", "exit_ok", "attack_ok", "stairs_ok"):  # bridge-only too, even when a guard returned early
                    (req.get("args") or {}).pop(f, None)
                if req.get("tool") not in LOCKED_TOOLS:  # hold_guard below still needs doors_ok
                    (req.get("args") or {}).pop("doors_ok", None)
                (req.get("args") or {}).pop("ply_ok", None)
                if why:
                    _reply(conn, json.dumps({"ok": False, "text": "REFUSED by the bridge: " + why}).encode())
                    continue
            if req.get("tool") in LOCKED_TOOLS:
                try:
                    st = json.loads("\n".join(c.get("text", "") for c in
                                              rpc("tools/call", {"name": "get_state", "arguments": {}})["result"]["content"]))
                    why = hold_guard(st, req["tool"], req.get("args") or {})
                except Exception:
                    why = None
                (req.get("args") or {}).pop("doors_ok", None)  # bridge-only flag, not a game argument
                if why:
                    _reply(conn, json.dumps({"ok": False, "text": "REFUSED by the bridge: " + why}).encode())
                    continue
            try:
                msg = rpc("tools/call", {"name": req["tool"], "arguments": req.get("args", {})})
                if "error" in msg:
                    out = {"ok": False, "text": msg["error"].get("message", str(msg["error"]))}
                else:
                    r = msg["result"]
                    out = {"ok": not r.get("isError"), "text": "\n".join(c.get("text", "") for c in r["content"])}
            except Exception as e:  # keep the daemon alive for the next call
                out = {"ok": False, "text": "bridge error: %r" % e}
            if req.get("tool") == "get_state" and out.get("ok"):
                try:
                    seen_hp = (json.loads(out["text"][out["text"].index("{"):]).get("stats") or {}).get("hp")
                except (ValueError, AttributeError):
                    pass
            if req.get("tool") == "rest":
                rest_stop = next((w for w in ("monster_adjacent", "monster_appeared", "hurt", "attacked")
                                  if '"%s"' % w in out["text"]), None)
            elif req.get("tool") not in ("get_state", "get_screen", "key_reference"):
                rest_stop = None
            if req.get("tool") not in ("get_state", "get_screen", "key_reference"):
                sign = demon_sign(out["text"], last_text)
                last_text = out["text"]
                if sign:
                    lock = sign
                    out["text"] = (LOCK_TEXT % sign) + "\n\n" + out["text"]
            try:
                cur = (json.loads(out["text"][out["text"].index("{"):]).get("stats") or {}).get("int")
            except (ValueError, AttributeError, TypeError):
                cur = None
            warn = int_warning(last_int, cur)
            if warn:
                out["text"] = warn + "\n\n" + out["text"]
            if cur is not None:
                last_int = cur
            _reply(conn, json.dumps(out).encode())
    srv.close()
    os.unlink(path)
    proc.stdin.close()
    proc.wait(10)


# Walking skills re-run by a script after an unseen monster stopped them are how
# games died to sleeping invisible demon princes: lock them until the agent has
# decided what to do. send_keys and move stay open (scrolls, potions, one step).
LOCKED_TOOLS = {"explore", "travel_to", "pick_up", "take_stairs", "fight"}
LOCK_TEXT = ("UNSEEN-MONSTER LOCK (%s). Something you cannot see is there: in the volcano assume an "
             "invisible demon prince. explore/travel_to/pick_up/take_stairs/fight are refused until "
             "`python tools/ugame.py unlock GAME`. Do not walk or swing into it again: read hold "
             "monsters / cast time stop, wield Slayer, heal, or step away / teleport.")
DEMON_SIGNS = [('"result": "blocked"', "a walk was blocked by something unseen"),
               ('"unseen_attackers"', "an unseen attacker hit you"),
               ("missed the demon", "you swung at a demon"),
               ("tickle", "a demon shrugged off your hit")]


def hold_guard(state, tool, args=None):
    """Refuse the automatic skills where one hit loses the game: they can swing
    at a held (or unseen) monster, and any hit ends Hold Monst at once.
    Two cure-carrying games died this way."""
    effects = state.get("effect_turns") or {}
    held = any("hold" in k.lower() and v for k, v in effects.items())
    level = str(state.get("dungeon_level", ""))
    cure = "dianthroritis" in json.dumps(state.get("inventory", "")).lower()
    if cure and level.upper().startswith("V"):
        return ("you carry the cure in the volcano: walk only with single keys or "
                "`tools/ustep.py goto/walk`, never %s." % tool)
    stealth_left = max([v for k, v in effects.items() if "stealth" in k.lower() and v] or [0])
    stealth = stealth_left > 0
    if level.upper().startswith("V") and tool in ("explore", "travel_to", "pick_up", "take_stairs") \
            and stealth_left < 40:
        return ("%s in the volcano with %d turns of stealth left: read stealth first (renew at ~60), "
                "or walk 1-3 steps at a time with tools/ustep.py. Two games (one carrying the cure, "
                "which shows only as 'a magic potion') died exploring after stealth ran out." % (tool, stealth_left))
    if level.upper().startswith("V") and (args or {}).get("ignore_monsters") and not stealth:
        return ("ignore_monsters walks on past anything in the volcano and stealth is not running: "
                "a d4 game walked into an invisible prince and took 176 before it stopped. "
                "Read stealth first, or walk 1-3 steps at a time with tools/ustep.py.")
    hp = (state.get("stats") or {}).get("hp", 99)
    if level.isdigit() and (args or {}).get("ignore_monsters") and not stealth \
            and (state.get("stats") or {}).get("hp_max", 99) < 40:
        return ("ignore_monsters with %d max HP and no stealth walks on past a monster that comes into "
                "view: a d6 game died at CL1 so (an orc, 3-10 a blow). Leave it off, and go back "
                "to the stairs when a monster appears." % (state.get("stats") or {}).get("hp_max", 0))
    if level.isdigit() and hp <= 20 and tool in ("explore", "travel_to", "pick_up", "take_stairs") \
            and not (args or {}).get("doors_ok"):
        return ("%s opens closed doors by itself, and on a canned dungeon level a trapped door shocks "
                "for rnd(20): at %d HP that can kill (d5g3 died so on DL1 at turn 85, from full 12 HP). "
                "Walk round doors with tools/ustep.py (it treats doors as walls), or pass "
                "\"doors_ok\": true once you have checked the route crosses no closed door (D)." % (tool, hp))
    if held and tool in ("fight", "explore"):
        return ("Hold Monst is running and %s may hit a held monster, which ends the hold at once. "
                "Walk with `tools/ustep.py`, which stops before any monster." % tool)
    return None


def altar_guard(state, keys):
    """Refuse keys that would answer a pending altar prompt with anything but
    'p' (pray). A stray 'd' (drop, or a slot letter) there desecrates: 2,500
    turns of Aggravate plus a level+3 monster; this killed d2g2 on DL1 after a
    fight on the altar square left the prompt up. 'i'/Esc can summon too."""
    inp = state.get("input") or {}
    if inp.get("kind") != "prompt" or "d" not in inp.get("answers", []):
        return None
    if not any("desecrate" in m for m in (state.get("messages") or [])[-3:]):
        return None
    k = keys.replace("<esc>", "\x1b")
    first = next((ch for ch in k if ch in "pdi\x1b"), None)
    if first in (None, "p"):
        return None
    return ("an altar prompt (pray/desecrate/ignore) is pending and your keys would answer it "
            "with %r. Answer it with 'p' then 'm' and a gift of at least max(50, gold/10), "
            "then step off the altar." % first)


def int_warning(before, now):
    """Flag a sudden INT drop: carrying Bessman's flailing hammer sets INT to 3
    (player.py:994), so spells fail ~85%; dexplore picked it up silently and d8 seed
    10007 died casting into fizzles."""
    if before is None or now is None or now > before - 3:
        return None
    return ("WARNING from the bridge: INT fell from %d to %d. If you just picked up Bessman's flailing "
            "hammer, it sets INT to 3 and your spells now fail ~85%% of the time: drop or bank it "
            "before relying on spells (it is also the best altar-engine item, +9 sells ~314k)." % (before, now))


def hp_guard(state, seen_hp):
    """Refuse an action when HP fell since the client last looked (get_state) or since the
    previous action: a script that keeps sending keys while being hit never sees it. Four d5/d6
    games died in fixed swing, wait or walk loops that never checked HP. Any get_state call
    clears it."""
    hp = (state.get("stats") or {}).get("hp")
    if seen_hp is None or hp is None or hp >= seen_hp:
        return None
    return ("HP fell from %d to %d since you last looked. Call get_state, decide (flee, heal, "
            "missile), then act; this refusal clears once you have called get_state." % (seen_hp, hp))


def rest_near_guard(state):
    """Refuse `rest` with a visible non-lemming within 2 squares: d11 seed 13002 stepped back onto
    the dark DL1 arrival square beside a hobgoblin it had not looked at, called rest, and died in
    2 turns (d11 hobgoblin blow 6-11 through AC 2, from 8 HP). Pass "bottom_ok": true to override."""
    p = state.get("position") or {}
    for m in state.get("monsters") or []:
        if m.get("name") != "lemming" and max(abs(m["x"] - p.get("x", -9)), abs(m["y"] - p.get("y", -9))) <= 2:
            return ("rest with a %s at %d,%d within 2 squares: it gets free blows while you wait "
                    "(d11 seed 13002 died so at CL1). Leave, missile it or flee first; "
                    "pass \"bottom_ok\": true to override." % (m["name"], m["x"], m["y"]))
    return None


_rn = {"position": {"x": 33, "y": 15}, "monsters": [{"name": "hobgoblin", "x": 34, "y": 14}]}
assert rest_near_guard(_rn) and not rest_near_guard(dict(_rn, monsters=[{"name": "lemming", "x": 34, "y": 14}]))
assert not rest_near_guard(dict(_rn, monsters=[{"name": "hobgoblin", "x": 36, "y": 15}]))


def volcano_rest_guard(state):
    """Refuse `rest` in the volcano with neither hold nor stealth running: d8 seed 10001
    rested on arrival at V4 (dark, no enlightenment) and an unseen prince killed it in 1 turn."""
    if not str(state.get("dungeon_level", "")).upper().startswith("V"):
        return None
    eff = state.get("effect_turns") or {}
    if any(("hold" in k.lower() or "stealth" in k.lower()) and v for k, v in eff.items()):
        return None
    return ("rest in the volcano with no hold or stealth running: an unseen prince gets free blows "
            "(d8 seed 10001 died so on V4 in 1 turn). Cast hld or read stealth first, or leave; "
            "pass \"bottom_ok\": true to override.")


def unknown_guard(state, keys):
    """Refuse reading/quaffing an unidentified scroll or potion outside town: aggravate
    woke a red dragon and two purple worms next to d8 seed 10006 (CL16, died through life
    protection), and unknown scrolls killed or stranded earlier games too."""
    lvl = str(state.get("dungeon_level", "")).upper()
    if lvl in ("H", "0", "") or len(keys) < 2 or keys[0] not in "rq":
        return None
    for entry in state.get("inventory") or []:
        e = entry.strip()
        if e.startswith(keys[1] + ")") and e.rstrip().endswith(("a magic scroll", "a magic potion")):
            return ("%s is unidentified and you are not in town: aggravate, create monster (d9 seed "
                    "11004 died to an orc it made), teleport or a direction prompt here has killed games. "
                    "Carry it to town (at d9 read them in town once AC >= 7). The Rogue's starting stealth scroll also shows as 'a magic scroll': pass "
                    "\"unknown_ok\": true to override. (The cure also shows as 'a magic potion'.)" % e)
    return None


def stairs_guard(state):
    """Refuse take_stairs while already standing on a staircase with a non-lemming within 2:
    with no prompt showing the skill steps off and back on (skills.py:937), two free turns,
    and the monster can take the stair square (d10 seed 12015 died so on DL2)."""
    if (state.get("input") or {}).get("kind") != "command":
        return None
    pos = state.get("position") or {}
    here = [o for o in state.get("objects") or [] if (o.get("x"), o.get("y")) == (pos.get("x"), pos.get("y"))
            and ("staircase" in o.get("name", "") or "shaft" in o.get("name", ""))]
    near = [m["name"] for m in state.get("monsters") or []
            if m.get("name") != "lemming" and m.get("distance", 99) <= 2]
    if not (here and near):
        return None
    return ("take_stairs while standing ON the stairs with %s within 2: the skill would step off and back "
            "on, giving it two free turns and maybe the stair square (d10 seed 12015 died so). Send '.' once "
            "with send_keys to bring the stair prompt back, then answer it (u/d). Pass \"stairs_ok\": true "
            "to override." % ", ".join(near))


_ss = {"input": {"kind": "command"}, "position": {"x": 5, "y": 5},
       "objects": [{"name": "a staircase leading upwards", "x": 5, "y": 5}],
       "monsters": [{"name": "orc", "distance": 1}]}
assert stairs_guard(_ss) and not stairs_guard(dict(_ss, monsters=[{"name": "lemming", "distance": 1}]))
assert not stairs_guard(dict(_ss, position={"x": 6, "y": 5}))


def bump_guard(state, keys):
    """At half HP or less, refuse a send_keys whose first movement key walks into a
    visible non-lemming: that step is a melee swing and the monster answers it. d10
    seed 12007 died in town (12 -> -3 HP) when a kobold stepped onto a scripted route
    and three 'h' keys became swings. Override with "attack_ok": true."""
    st = state.get("stats") or {}
    if st.get("hp", 99) * 2 > st.get("hp_max", 0):
        return None
    step = {"h": (-1, 0), "l": (1, 0), "k": (0, -1), "j": (0, 1),
            "y": (-1, -1), "u": (1, -1), "b": (-1, 1), "n": (1, 1)}
    first = next((ch for ch in keys if ch.lower() in step), None)
    if not first:
        return None
    pos = state.get("position") or {}
    dx, dy = step[first.lower()]
    tx, ty = pos.get("x", -9) + dx, pos.get("y", -9) + dy
    hit = [m["name"] for m in state.get("monsters") or []
           if m.get("name") != "lemming" and (m.get("x"), m.get("y")) == (tx, ty)]
    if not hit:
        return None
    return ("'%s' at %d/%d HP walks into the %s at %d,%d: that is a melee swing and it hits back (d10 seed "
            "12007 died so). Step elsewhere, use retreat.py, or pass \"attack_ok\": true to swing."
            % (first, st.get("hp", 0), st.get("hp_max", 0), hit[0], tx, ty))


_bs = {"stats": {"hp": 5, "hp_max": 12}, "position": {"x": 50, "y": 10},
       "monsters": [{"name": "kobold", "x": 49, "y": 10}, {"name": "lemming", "x": 51, "y": 10}]}
assert bump_guard(_bs, "h") and not bump_guard(_bs, "l") and not bump_guard(_bs, "k")
assert not bump_guard(dict(_bs, stats={"hp": 12, "hp_max": 12}), "h")
assert not bump_guard(_bs, "")  # move_guard passes "" for casts like "csleh"


def cure_exit_guard(state, keys):
    """Refuse taking a potion on V5 (the cure) before an up staircase there is known: three
    d8/d9 games took the cure and died hunting for V5's randomly placed up stairs (d9 seed
    11012: a teleport kept it on V5, Lucifer killed it)."""
    if str(state.get("dungeon_level", "")).upper() != "V5" or not keys or keys[0] != "t":
        return None
    if not any("You find a magic potion" in m for m in (state.get("messages") or [])[-4:]):
        return None
    if any("leading upwards" in (o.get("name") or "") for o in state.get("objects") or []):
        return None
    return ("taking the cure on V5 with no known up staircase: its stairs are placed at random and "
            "games holding the cure died searching for them. Read magic mapping / enlightenment "
            "first (or plan another exit); pass \"exit_ok\": true to override.")


def bottom_guard(state, keys):
    """Refuse waiting on V5 or DL15: a hidden trap door re-rolls 4 in 17 every turn you stand
    on it (object.py:694, called each loop in ularn.py), and on the bottom level it is instant
    death. d8 seed 10004 died so at CL16 with 100/100 HP, waiting 3 turns for a hold to end."""
    lvl = str(state.get("dungeon_level", "")).upper()
    if lvl in ("V5", "15") and "." in keys:
        return ("waiting on %s: every turn on an unseen trap door has a 4/17 chance to drop you to "
                "instant death. Pass turns by stepping between squares you have already crossed; "
                "pass \"bottom_ok\": true to override." % lvl)
    return None


def move_guard(state, args):
    """Refuse a send_keys batch of 2+ movement keys while a visible non-lemming is
    within 5 squares: a monster that steps into the planned route turns a step
    into a swing or a wait, and two d5 games died in town sending fixed strings.
    Pass "multi_ok": true to override."""
    keys = args.get("keys", "")
    why = None if args.pop("exit_ok", None) else cure_exit_guard(state, keys)
    if why:
        return why
    if args.get("multi_ok"):
        return None
    if (state.get("input") or {}).get("kind") != "command":
        return None
    why = None if args.pop("bottom_ok", None) else bottom_guard(state, keys)
    if not why and not args.pop("unknown_ok", None):
        why = unknown_guard(state, keys)
    if not why and not args.pop("attack_ok", None):
        # "c" + a 3-letter spell code is a cast: its letters and direction are not a step (12018)
        why = bump_guard(state, "" if keys[:1] == "c" and len(keys) >= 4 else keys)
    if why:
        return why
    if keys[:4] == "cply" and not args.get("ply_ok"):
        return ("polymorph turns the target into a uniformly random monster, about 1 in 8 a demon lord or "
                "prince, awake and next to you (a d7 game died so at CL7, 125 in one blow through AC 45). "
                "Use it only to mark Lucifer; pass \"ply_ok\": true then.")
    if keys[:1] == "c" and len(keys) >= 4:
        keys = keys[4:]  # "c" + a 3-letter spell code (e.g. "chld") is a cast, not moves
    st = state.get("stats") or {}
    if keys.count(".") >= 2 and st.get("hp", 0) < st.get("hp_max", 0):
        return ("%d wait keys in one call while hurt (%d/%d HP): an unseen arrival gets free blows (d5 seed "
                "7035 died at CL14 from 21 HP inside one 5-key rest batch). Use the `rest` tool, which stops "
                "the moment a monster shows or HP drops; or pass \"multi_ok\": true." % (keys.count("."), st.get("hp", 0), st.get("hp_max", 0)))
    lvl = str(state.get("dungeon_level", ""))
    if lvl.isdigit() and st.get("hp", 99) <= 20 and not args.get("doors_ok"):
        px, py = (state.get("position") or {}).get("x"), (state.get("position") or {}).get("y")
        doors = {(o["x"] - px, o["y"] - py) for o in state.get("objects") or []
                 if "closed door" in o.get("name", "") and max(abs(o["x"] - px), abs(o["y"] - py)) == 1}
        step = {"h": (-1, 0), "l": (1, 0), "k": (0, -1), "j": (0, 1),
                "y": (-1, -1), "u": (1, -1), "b": (-1, 1), "n": (1, 1)}
        first = next((ch for ch in keys if ch.lower() in step or ch in "oO"), None)
        if doors and first and (first in "oO" or step.get(first.lower()) in doors):
            return ("opening a closed door at %d HP: a trapped door shocks for rnd(20) (d5 seed 7044 died "
                    "at 12/12 HP so on DL1, d5 seed 7003 too). Raise HP above 20 first, or pass "
                    "\"doors_ok\": true." % st.get("hp", 0))
    moves = sum(ch in "hjklyubnHJKLYUBN" for ch in keys)
    if moves < 2:
        return None
    near = [m["name"] for m in state.get("monsters") or []
            if m.get("name") != "lemming" and m.get("distance", 99) <= 5]
    if not near:
        return None
    return ("%d movement keys in one call with %s within 5 squares. Send one key per call and "
            "re-plan, or use tools/retreat.py; pass \"multi_ok\": true to override." % (moves, ", ".join(near)))


def demon_sign(text, previous=""):
    """Why to lock, or None. A screen message counts only on a line the previous
    reply did not show (messages stay on screen for several calls)."""
    low = text.lower()
    old = set(previous.lower().splitlines())
    fresh = "\n".join(line for line in low.splitlines() if line not in old)
    for needle, why in DEMON_SIGNS:
        if needle == '"result": "blocked"' and "no room to step off" in low:
            continue  # rest/buy could not step off a trap or a shop: no monster
        where = low if needle.startswith('"') else fresh  # skill-report keys are always this call's
        if needle.lower() in where:
            return why
    return None


def _reply(conn, data):
    # A client killed mid-call (a script stopped with Ctrl+C or by a timeout)
    # must not take the daemon, and so the game, down with it.
    try:
        conn.sendall(data)
    except OSError:
        pass


def _recv_all_req(conn):
    # requests end with a newline; the client keeps the socket open for the reply
    buf = b""
    while not buf.endswith(b"\n"):
        b = conn.recv(65536)
        if not b:
            break
        buf += b
    return buf


def request(name, tool, args=None, timeout=900):
    s = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    s.settimeout(timeout)
    s.connect(_sock(name))
    s.sendall((json.dumps({"tool": tool, "args": args or {}}) + "\n").encode())
    out = json.loads(_recv_all(s))
    s.close()
    return out


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    cmd, name = argv[0], argv[1]
    os.makedirs(BASE, exist_ok=True)
    if cmd == "start":
        record = argv[argv.index("--record") + 1] if "--record" in argv else None
        if os.path.exists(_sock(name)):
            try:
                request(name, "get_state", timeout=10)
                print("already running")
                return 0
            except OSError:
                os.unlink(_sock(name))
        subprocess.Popen([sys.executable, os.path.abspath(__file__), "_serve", name, record or ""],
                         start_new_session=True, stdout=subprocess.DEVNULL,
                         stderr=open(os.path.join(BASE, name + ".log"), "a"))
        for _ in range(100):
            if os.path.exists(_sock(name)):
                print("started", name)
                return 0
            time.sleep(0.1)
        print("daemon did not start; see", os.path.join(BASE, name + ".log"))
        return 1
    if cmd == "_serve":
        serve(name, argv[2] if len(argv) > 2 else "")
        return 0
    if cmd == "unlock":
        print(request(name, "__unlock__")["text"])
        return 0
    if cmd == "stop":
        print(request(name, "__stop__")["text"])
        return 0
    if cmd == "call":
        args = json.loads(argv[3]) if len(argv) > 3 else {}
        out = request(name, argv[2], args)
        print(out["text"])
        return 0 if out["ok"] else 1
    if cmd == "cast":
        out = cast(name, argv[2], argv[3] if len(argv) > 3 else None)
        print(out["text"])
        return 0 if out["ok"] else 1
    print(__doc__)
    return 2


def cast(name, code, direction=None):
    """Cast a spell; send the direction only if the game really asks for one,
    so a fizzle never turns the direction key into a move or an attack."""
    out = request(name, "send_keys", {"keys": "c" + code})
    if not out["ok"] or direction is None:
        return out
    state = json.loads(request(name, "get_state")["text"])
    if (state.get("input") or {}).get("answers") != list("hjklyubn"):
        out["text"] = "NO DIRECTION PROMPT (spell fizzled or needs none); direction NOT sent.\n" + out["text"]
        return out
    return request(name, "send_keys", {"keys": direction})


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

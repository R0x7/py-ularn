# LAB test (edits engine state): the hasted two-action desecration cycle at level 100 with Slayer.
# Usage: verify_farm_cycle.py [eye] [iterations].  Without "eye" it also prints the screen rows: the demon is not drawn.
import sys, collections
sys.path.insert(0,'tests')
from harness import HeadlessGame
from pyularn import dungeon, player, itm, header, monster, spell, ularn_game
EYE = "eye" in sys.argv; LVL = 16
g = HeadlessGame(seed=5)
g.send("e"); g.send("\r")
c = player.c
dungeon.newcavelevel(LVL); player.positionplayer()
for x in range(dungeon.MAXX):
    for y in range(dungeon.MAXY):
        dungeon.mitem[x][y].mon = 0
monster.rmst = 10**6
while c[player.LEVEL] < 100: player.raiselevel()      # one level at a time, as a throne does: keeps the perks
player.iven[5] = itm.OSLAYER; player.ivenarg[5] = 0; c[player.WIELD] = 5
if EYE: player.iven[6] = itm.OLARNEYE; c[player.EYEOFLARN] = 1
player.recalc()
dungeon.item[player.playerx][player.playery] = itm.OALTAR
print("level", c[player.LEVEL], "HP", c[player.HP], "haste", c[player.HASTESELF], "WC", c[player.WCLASS], "DEX", c[player.DEXTERITY], "stealth", c[player.STEALTH], "cancel", c[player.CANCELLATION], "wtw", c[player.WTW], "spells", c[player.SPELLMAX])
g.send(".")
def adj():
    out=[]
    for k in range(1,9):
        x=player.playerx+ularn_game.diroffx[k]; y=player.playery+ularn_game.diroffy[k]
        if dungeon.mitem[x][y].mon: out.append((monster.monster[dungeon.mitem[x][y].mon].name, x-player.playerx, y-player.playery))
    return out
dirkey = {(-1,0):'h',(1,0):'l',(0,-1):'k',(0,1):'j',(-1,-1):'y',(1,-1):'u',(-1,1):'b',(1,1):'n'}
st = collections.Counter(); exp0=c[player.EXPERIENCE]; t0=player.gtime; hp0=c[player.HP]; shown=0
home=(player.playerx, player.playery)
for i in range(int(sys.argv[-1]) if sys.argv[-1].isdigit() else 3000):
    if not g.thread.is_alive(): print("DEAD"); break
    if (player.playerx, player.playery) != home: print("MOVED off altar at", i, g.screen[-300:]); break
    if dungeon.item[home[0]][home[1]] != itm.OALTAR:
        st["crumbled"] += 1; dungeon.item[home[0]][home[1]] = itm.OALTAR
    tail = [l.rstrip() for l in g.screen.splitlines() if l.strip()][-1]
    prompt = tail.endswith("desecrate, or (i) ignore it?")
    a = adj()
    if a:   # a monster is next to us: kill it (no prompt is shown while it stands there)
        assert not prompt, "prompt shown with adjacent monster"
        e=c[player.EXPERIENCE]; hp=c[player.HP]
        if EYE is False and shown < 3 and a[0][0] != "red dragon":
            shown += 1; print("no Eye, adjacent", a, "screen rows near player:"); print("\n".join(g.screen.splitlines()[max(0,player.playery-1):player.playery+3]))
        par = c[player.HASTESELF] & 1
        g.send(dirkey[a[0][1:]]); st["swing"] += 1; st["swing@"+a[0][0]] += 1
        if c[player.EXPERIENCE] > e: st["kill"] += 1; st["kill@"+a[0][0]] += 1
        if c[player.EXPERIENCE] < e: st["DRAINED"] += 1
        if c[player.HP] < hp: st["dmg_in_swing_branch"] += hp - c[player.HP]; st["blows(parity %d)" % par] += 1
        st["minHP"] = min(st.get("minHP", 10**9), c[player.HP])
        continue
    if not prompt:
        g.send("."); st["noprompt_wait"] += 1; continue
    even = (c[player.HASTESELF] & 1) == 0
    hp=c[player.HP]; e=c[player.EXPERIENCE]
    if even:
        g.send("d"); st["press"] += 1
        if adj(): st["spawn"] += 1
        else: g.send("."); st["wait"] += 1
    else:
        c[player.GOLD] = 50
        g.send("pm50\r"); st["pray"] += 1
        g.send(".")
    if c[player.HP] < hp: st["hit_taken"] += 1
    if c[player.EXPERIENCE] < e: st["DRAINED"] += 1
dt = player.gtime - t0
print(dict(st), "exp gained", c[player.EXPERIENCE]-exp0, "gtime", dt, "exp/turn", (c[player.EXPERIENCE]-exp0)//max(dt,1), "HP", c[player.HP], "/", c[player.HPMAX], "aggr", c[player.AGGRAVATE], "level", c[player.LEVEL], "slayer +", player.ivenarg[5])
g.close()

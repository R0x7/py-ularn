import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from v1 import *
from pyularn import scores
for gt, cure in ((40000, 1), (40001, 1), (40001, 0)):
    g = start(7); clear_monsters()
    if cure:
        player.iven[4] = itm.OPOTION; player.ivenarg[4] = potion.PCUREDIANTH
    stand_on(itm.OHOME)
    player.gtime = gt - 1
    g.send('.')
    seen = []
    orig = scores.died
    def spy(reason, arg, _o=orig, _s=seen):
        _s.append(reason); return _o(reason, arg)
    scores.died = spy
    g.send('g', timeout=40)
    scores.died = orig
    print('gtime', gt, 'cure', cure, 'died() reasons', seen, 'WINNER=', scores.DIED_WINNER, 'FAMILY=', scores.DIED_KILLED_FAMILY)
    try: g.close()
    except Exception: pass

# Fork trials (keys in, screen out) on a fresh copy of the record's seed in a SCRATCH lab
# (PYULARN_LAB must point outside labs/). E4: what the record's V1 book teaches if it is
# read from the floor at turn 9 instead of taken, and what a time-stop cast does then.
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
assert 'labs' not in os.environ.get('PYULARN_LAB', 'labs'), 'use a scratch PYULARN_LAB'
from swarm.tools.forklab import ForkLab, text_of
f = ForkLab("floor-mv-21053", seed=21053, character_class="rambo")
f.keys("uukkkkc.u")
print('after the record opening:', {k: f.state().get(k) for k in ('turns', 'level', 'sp')} if isinstance(f.state(), dict) else '')
for trial in ["jr", ".jr", "jr" + "cstp"]:
    r = f.trials([trial], view="brief")[0]
    m = re.findall(r'Spell "[^"]*"|It didn.t work|Nothing happens|time stop|turn \d+', text_of(r))
    print(repr(trial), m[:8])

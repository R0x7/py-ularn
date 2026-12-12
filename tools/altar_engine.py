"""Altar money engine (STRATEGY section 4) for an altar with a straight floor
row to a gold pile east of it on the same row (pile 4+ squares away).

    python tools/altar_engine.py GAME AX AY PX BATCHES

Start on the pile square (PX,AY) holding all spare gold, or on/next to the
altar. Each batch is: walk to pile (picks it up), drop all but 450, step off,
walk back to the altar (separate send_keys calls), check gold <= 509 and
position, then up to 9 prayers of 50 gold (step east and back between them).
Stops on a monster within 4, any HP drop, or a missing altar prompt, and
prints every glow message. Edit the walk keys for other layouts."""
import sys
import json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame
GAME=sys.argv[1]; AX,AY,PX=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); PY=AY
def call(tool,args=None): return ugame.request(GAME,tool,args or {})
def st():
    t=call('get_state')['text']; return json.loads(t[t.find('{'):])
def refill():
    s=st()
    if (s['position']['x'],s['position']['y'])==(AX,AY):
        call('send_keys',{'keys':'l'*(PX-AX)})
    elif (s['position']['x'],s['position']['y'])==(AX+1,AY): call('send_keys',{'keys':'l'*(PX-AX-1)})
    s=st()
    if (s['position']['x'],s['position']['y'])!=(PX,PY): print('refill: not at pile',s['position']); return False
    if s['input']['kind']!='command': call('send_keys',{'keys':'<esc>'})
    g=st()['stats']['gold']
    if g<50: print('no gold'); return False
    if g>450: call('send_keys',{'keys':f'd.{g-450}<enter>'})
    call('send_keys',{'keys':'h'})
    s=st()
    if s['stats']['gold']>509: print('gold too high',s['stats']['gold']); return False
    call('send_keys',{'keys':'h'*(PX-AX-1)})
    s=st()
    ok=(s['position']['x'],s['position']['y'])==(AX,AY) and s['stats']['gold']<=509
    if not ok: print('refill fail',s['position'],s['stats']['gold'])
    return ok
def pray(n=9):
    s=st(); hp0=s['stats']['hp']; msgs=[]
    for i in range(n):
        s=st(); S=s['stats']
        if S['gold']>509 or S['gold']<50: break
        if s['monsters'] and min(m['distance'] for m in s['monsters'])<=4: print('MON',[(m['name'],m['distance']) for m in s['monsters']]); return False
        if S['hp']<hp0: print('HP drop'); return False
        if s['input']['kind']=='command': call('send_keys',{'keys':'lh'})
        s=st()
        if (s['position']['x'],s['position']['y'])!=(AX,AY) or s['input'].get('answers')!=['p','d','i','<esc>']:
            print('not at altar prompt', s['position'], s['input']); return False
        call('send_keys',{'keys':'p'}); call('send_keys',{'keys':'m50<enter>'})
        m=st()['messages'][-1]
        if 'glows' in m or 'eyes' in m.lower() or 'demon' in m.lower() or 'heard' not in m and 'Thank' not in m: msgs.append(m)
    # step off altar so no prompt pending
    call('send_keys',{'keys':'l'})
    print(' ', msgs)
    return True
if __name__=='__main__':
    for b in range(int(sys.argv[5])):
        if not refill(): break
        if not pray(): break
    s=st(); print(s['position'], s['stats']['gold'], s['inventory'])

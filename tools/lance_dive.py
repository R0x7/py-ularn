"""Dungeon/V1 lance-dive loop: repeat a walking skill, lancing whatever comes within 2 squares.

    UNTIL=stairs_down python tools/lance_dive.py GAME N explore     # explore (optional UNTIL target)
    python tools/lance_dive.py GAME N travel X Y
    python tools/lance_dive.py GAME N stairs down|up

Casts cone of cold (cld) at adjacent rust monsters / disenchantresses / gelatinous cubes / nymphs /
leprechauns instead of meleeing them (they dull the lance or steal). In the dungeon (not the volcano)
it unlocks ugame.py's unseen-monster lock after stuck doors and invisible stalkers.
HARD STOPS: HP < 60%, an unseen attacker (other than a dungeon stalker), demon messages, any prompt,
and REFUSES TO RUN AT ALL while Hold Monst is active: a fight under hold breaks the hold (that is how
game d1g4 died on V4 holding the cure). Never use it while carrying the cure.
"""
import sys,os,json
sys.path.insert(0,'/home/user/py-ularn/tools')
import ugame
G=sys.argv[1]; sys.argv=sys.argv[:1]+sys.argv[2:]
AVOID={'nymph','leprechaun','rust monster','disenchantress','gelatinous cube'}
def call(t,a=None): return ugame.request(G,t,a or {})['text']
def st():
    t=call('get_state'); return json.loads(t[t.find('{'):])
def skill(t,a):
    x=call(t,a)
    if x.startswith('Skill result:'):
        j=x.index('{'); r,_=json.JSONDecoder().raw_decode(x[j:]); return r
    return {'result':'text','text':x[:300]}
n=int(sys.argv[1]); mode=sys.argv[2]
if st()['effect_turns'].get('Hold Monst'): print('REFUSED: Hold Monst is active; a fight would break it. Walk by hand (ustep.py).'); sys.exit(2)
for i in range(n):
    d=st(); s=d['stats']
    if d['effect_turns'].get('Hold Monst'): print('HOLD active: stopping'); break
    if d.get('outcome'): print('OUTCOME',d['outcome']); break
    if d['input'].get('kind')!='command': print('PROMPT',d['messages'][-2:],d['input']); break
    if s['hp']<0.6*s['hp_max']: print('lowhp'); break
    if any(not a.get('seen',True) and (a['name']!='invisible stalker' or str(d['dungeon_level']).startswith('V')) for a in d.get('attacked_by',[])): print('UNSEEN',d['attacked_by']); break
    msgs=' '.join(d['messages'][-4:])
    if 'demon' in msgs or 'tickles' in msgs: print('DEMON MSG',msgs); break
    near=[m for m in d['monsters'] if m['distance']<=2]
    if near:
        bad=[m for m in near if m['name'] in AVOID]
        if not any(k.startswith('cld') for k in d.get('known_spells',[])):  # no cone of cold (d5j5): lance thieves, stop for rusters
            bad=[m for m in bad if m['name'] not in ('nymph','leprechaun')]
            if os.environ.get('LANCE_RUST'): bad=[]  # one lance kill costs the lance only -1 (disintegrates at -10)
            if bad: print('AVOID (no cld)',bad); break
        if bad:
            b=bad[0]; dx=b['x']-d['position']['x']; dy=b['y']-d['position']['y']
            DIRS={(-1,0):'h',(1,0):'l',(0,-1):'k',(0,1):'j',(-1,-1):'y',(1,-1):'u',(-1,1):'b',(1,1):'n'}
            if max(abs(dx),abs(dy))==1 and s['spells']>=1:
                import subprocess
                o=subprocess.run(['python','/home/user/py-ularn/tools/ugame.py','cast',G,'cld',DIRS[(dx,dy)]],capture_output=True,text=True).stdout
                print('cold',b['name'],o.strip().split('\n')[-1]); continue
            print('AVOID',bad); break
        r=skill('fight',{'reach':2,'min_hp':0.6,'max_turns':20}); print('fight',r.get('result'),r.get('experience_gained'))
        if r.get('result') not in ('clear','no_monsters','unreachable','max_turns'): break
        if r.get('result') in ('unreachable','max_turns'):
            pass
        else: continue
    if mode=='explore': r=skill('explore',dict({'max_steps':200},**({'until':os.environ['UNTIL']} if os.environ.get('UNTIL') else {})))
    elif mode=='travel': r=skill('travel_to',{'x':int(sys.argv[3]),'y':int(sys.argv[4])})
    elif mode=='stairs': r=skill('take_stairs',{'direction':sys.argv[3]})
    r2={k:v for k,v in r.items() if k not in ('monsters','position','hp','hp_max','level','goal')}
    if 'discovered' in r2: r2['discovered']=[x['name'] for x in r2['discovered']]
    print(mode,json.dumps(r2)[:400])
    res=r.get('result')
    if res=='text' and 'UNSEEN-MONSTER LOCK' in r.get('text',''):
        dd=st()
        if 'closed door' in ' '.join(dd['messages'][-2:]) and not str(dd['dungeon_level']).startswith('V'):
            print('door lock -> unlock'); import subprocess; subprocess.run(['python','/home/user/py-ularn/tools/ugame.py','unlock',G]); continue
        if all(a['name']=='invisible stalker' for a in dd.get('attacked_by',[]) if not a.get('seen',True)) and dd.get('attacked_by') and not str(dd['dungeon_level']).startswith('V'):
            print('stalker lock -> unlock'); import subprocess; subprocess.run(['python','/home/user/py-ularn/tools/ugame.py','unlock',G]); continue
        print('LOCK'); break
    if res=='no_path' and r.get('blocked_by'):
        f=skill('fight',{'reach':8,'min_hp':0.6,'max_turns':30}); print('fight8',f.get('result'))
        if f.get('result')=='clear': continue
    if res in ('found','arrived','changed_level','explored','not_found','no_path','prompt','blocked','teleported','level_changed','game_over'): break
d=st(); s=d['stats']
print(f"DL{d['dungeon_level']} pos({d['position']['x']},{d['position']['y']}) T{d['turns']} HP{s['hp']}/{s['hp_max']} CL{s['level']} XP{s['experience']} G{s['gold']}")
print('mon',[(m['name'],m['x'],m['y'],m['distance']) for m in d['monsters']][:6])
print('msg',d['messages'][-3:],d['input'])

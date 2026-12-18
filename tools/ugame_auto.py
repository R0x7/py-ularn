"""Compact driver over tools/ugame.py for one game (name from env UGAME_NAME, default d0g2).

    UGAME_NAME=G1 python tools/ugame_auto.py s [map]      # one-screen summary (HP, effects, monsters, objects, messages)
    UGAME_NAME=G1 python tools/ugame_auto.py k "keys"     # send_keys, then summary
    UGAME_NAME=G1 python tools/ugame_auto.py <tool> '{json}'   # any tool; skill results printed compactly
    UGAME_NAME=G1 python tools/ugame_auto.py auto [n]     # loop: fight only WEAK monsters, rest to full, explore, pick_up

WARNING: explore opens closed doors; at max HP < 21 a door shock trap (rnd 20) can kill from full HP.
"""
import os
import sys,json
sys.path.insert(0,'/home/user/py-ularn/tools')
import ugame
G=os.environ.get('UGAME_NAME','d0g2')
def call(tool,args=None):
    r=ugame.request(G,tool,args or {})
    return r.get('text','') if isinstance(r,dict) else str(r)
def state():
    t=call('get_state'); i=t.index('{'); return json.loads(t[i:])
def summ(d=None,mapr=0):
    d=d or state(); s=d['stats']
    out=f"DL{d['dungeon_level']} pos({d['position']['x']},{d['position']['y']}) T{d['turns']} HP{s['hp']}/{s['hp_max']} SP{s['spells']}/{s['spells_max']} AC{s['ac']} WC{s['wc']} CL{s['level']} XP{s['experience']} G{s['gold']} B{s['bank']} STR{s['str']} INT{s['int']} DEX{s['dex']}\n"
    out+="eff:"+str(d['effect_turns'])+"\n"
    out+="mon:"+str([(m['name'],m['x'],m['y'],m['distance']) for m in d['monsters']])+"\n"
    out+="obj:"+str([(o['name'],o['x'],o['y']) for o in d['objects']])+"\n"
    out+="msg:"+str(d['messages'])+" input:"+str(d['input'])+"\n"
    if d['attacked_by']: out+="ATK:"+str(d['attacked_by'])+"\n"
    if mapr:
        px,py=d['position']['x'],d['position']['y']
        for y,row in enumerate(d['map']):
            if y==py: row=row[:px]+'@'+row[px+1:]
            print(f"{y:2d} {row}")
    return out
def res(t):
    # print the result part of a skill call
    i=t.find('{')
    return t
if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='s': print(summ(mapr=len(sys.argv)>2))
    elif cmd=='inv': print('\n'.join(state()['inventory']))
    elif cmd=='k':
        t=call('send_keys',{'keys':sys.argv[2]}); 
        print(t[:t.find('State:')] if 'State:' in t else t[:2500]); print(summ())
    elif cmd!='auto':
        args=json.loads(sys.argv[2]) if len(sys.argv)>2 else {}
        t=call(cmd,args)
        if t.startswith('Skill result:'):
            j=t.index('{'); dec=json.JSONDecoder(); r,_=dec.raw_decode(t[j:])
            for k in ('monsters','position','hp','hp_max','level'): r.pop(k,None)
            print(json.dumps(r,separators=(',',':'))[:1500])
        else: print(t[:1500])
        print(summ())

def skill(tool,args=None):
    t=call(tool,args or {})
    if t.startswith('Skill result:'):
        j=t.index('{'); r,_=json.JSONDecoder().raw_decode(t[j:]); return r
    return {'result':'text','text':t[:800]}
WEAK={'jackal','giant rat','bat','lemming','kobold','hornet','gnome','hobgoblin'}
def auto(n=10):
    skipfight=False
    for i in range(n):
        d=state(); s=d['stats']
        if not skipfight and d['monsters'] and min(m['distance'] for m in d['monsters'])<=6:
            near=[m for m in d['monsters'] if m['distance']<=6]
            # at d3+ a jackal or kobold does 2-5 a blow to a CL3 Rogue: only lemmings are safe there
            weak = WEAK if d.get('difficulty', 0) < 3 else {'lemming'}
            if all(m['name'] in weak for m in near) and s['hp']>=0.7*s['hp_max']:
                r=skill('fight',{'min_hp':0.4}); print('fight',r.get('result'),r.get('experience_gained'))
                if r.get('result')=='unreachable': skipfight=True; continue  # e.g. behind a wall: explore on
                if r.get('result')!='clear': break
                continue
            print('monster near'); break
        if s['hp']<s['hp_max']:
            r=skill('rest',{}); print('rest',r.get('result'))
            if r.get('result') not in ('rested',): continue
        skipfight=False
        r=skill('explore',{}); 
        r2={k:v for k,v in r.items() if k not in ('monsters','position','hp','hp_max','level')}
        print('explore',json.dumps(r2,separators=(',',':'))[:600])
        if r.get('result')=='explored':
            r=skill('pick_up',{}); print('pickup',json.dumps(r)[:400]); 
            if r.get('result')=='done': break
        elif r.get('result') not in ('max_steps','monster_appeared','monster_adjacent','hurt','attacked'): break
    print(summ())
if __name__=='__main__' and sys.argv[1]=='auto': auto(int(sys.argv[2]) if len(sys.argv)>2 else 10)

"""d10 (12004): Kill slow monsters (hobgoblin) with mle using parity: cast only when the action ends on odd turn;
otherwise step BACK (direction given) to keep away. Stops on HP<min, fizzle w/ 0 SP, prompts."""
import json,sys,subprocess
sys.path.insert(0,'/home/user/py-ularn/tools')
import ugame
if len(sys.argv)<6: sys.exit('usage: d10g4_slowmle.py GAME MONSTER BACKKEY MINHP STEPS')
G,NAME,BACK=sys.argv[1:4]; MINHP=int(sys.argv[4]); N=int(sys.argv[5])
K={(0,-1):'k',(0,1):'j',(-1,0):'h',(1,0):'l',(-1,-1):'y',(1,-1):'u',(-1,1):'b',(1,1):'n'}
def st(): return json.loads(ugame.request(G,'get_state',{})['text'])
s=st()
for i in range(N):
    p=s['position']; T=s['turns']
    adj=[m for m in s['monsters'] if m['distance']<=1 and m['name']!='lemming']
    if s['stats']['hp']<MINHP: print('LOWHP'); break
    tgt=[m for m in adj if m['name']==NAME]
    if adj and not tgt: print('OTHER ADJ',adj); 
    if tgt:
        if T%2==0 and s['stats']['spells']>0:
            m=tgt[0]; d=K[(m['x']-p['x'],m['y']-p['y'])]
            r=subprocess.run(['python','/home/user/py-ularn/tools/ugame.py','cast',G,'mle',d],capture_output=True,text=True).stdout
            print('cast',T,r.strip().splitlines()[-2:])
        else:
            ugame.request(G,'send_keys',{'keys':BACK}); print('back',T)
    else:
        if not [m for m in s['monsters'] if m['name']==NAME and m['distance']<=8]: print('none near'); break
        ugame.request(G,'send_keys',{'keys':'.'})
    s=st()
    if s['input']['kind']!='command': print('PROMPT',s['messages'][-2:]); break
print('hp',s['stats']['hp'],'sp',s['stats']['spells'],'T',s['turns'],'XP',s['stats']['experience'],s['position'],[(m['name'],m['x'],m['y']) for m in s['monsters']])

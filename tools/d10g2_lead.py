"""d10g2_lead.py GAME KEYS [NAME] (d10, 12002): lead a slow monster along KEYS, keeping it at distance 2 behind."""
import sys,json
sys.path.insert(0,'/home/user/py-ularn/tools')
import ugame
if len(sys.argv)<3: sys.exit('usage: d10g2_lead.py GAME KEYS [NAME]')
G=sys.argv[1]; keys=sys.argv[2]; name=sys.argv[3] if len(sys.argv)>3 else 'hobgoblin'
def st():
    t=ugame.request(G,'get_state',{})['text'];return json.loads(t[t.index('{'):])
s=st();hp=s['stats']['hp'];i=0;waits=0
while i<len(keys):
    ms=[m for m in s['monsters'] if m['name']==name]
    d=min([m['distance'] for m in ms]) if ms else 99
    T=s['turns']
    if d<=1 or (d==2 and (T+1)%2==1):
        k=keys[i]; i+=1; waits=0
    else:
        k='.'; waits+=1
        if waits>12: print('lost it'); break
    ugame.request(G,'send_keys',{'keys':k})
    s=st()
    if s['stats']['hp']<hp: print('HURT',s['stats']['hp']); break
    if s['input']['kind']!='command': print('PROMPT'); break
print('T',s['turns'],'pos',s['position'],'left',keys[i:],[(m['name'],m['x'],m['y'],m['distance']) for m in s['monsters']][:3])

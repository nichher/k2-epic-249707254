"""after-the-fact description of the vetted hits (NOT used for the rate). No star is printed except the target."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import json,glob,numpy as np
B=ROOT+'/r5/out/run/'; H=[]
for c in(15,14,6):
    for d in glob.glob(B+f'k2fa-c{c}-*'): H+=[dict(json.loads(l),c=c) for l in open(d+'/vet.jsonl') if 'END' not in l]
def ps(o,drop=('t10',)): return 'tests' in o and all(v for k,v in o['tests'].items() if k not in drop)
T=249707254
for c in((15,),(14,6)):
    print('campaign',c)
    for lab,dr in(('1-9',('t10',)),('target set',('t2',))):
        u=[o for o in H if o['c'] in c and o['mode']=='upright' and o['epic']!=T and ps(o,dr)]; print(lab,len(u),'depths',sorted(int(o['depth']) for o in u),'P',sorted(round(o['P'],1) for o in u))
    for m in('inverted','scramble','upright'):
        n=[sum(not v for k,v in o['tests'].items() if k!='t2') for o in H if o['c'] in c and o['mode'].startswith(m) and 'tests' in o and o['epic']!=T]; print(m,'failed-test counts (target set)',np.bincount(n))
    print('not vettable',[(o['mode'],o['bad'][:14],round(o.get('sn',0),1),round(o.get('minev',0),1),'%.1g'%o.get('p_eq',0),round(o.get('T',0),1)) for o in H if o['c'] in c and 'bad' in o and o['mode']!='injected'])
for lo,hi in((20,35),(12,1e9)):
    j=[o for o in H if o['mode']=='injected' and 'tests' in o and lo<o['sn']<hi and abs(o['search_P']/o['inj']['P']-1)<.01]; print('injections S/N',lo,hi,len(j),'fail t2',sum(not o['tests']['t2'] for o in j),'dchi<=-8.9',sum(o['dchi']<=-8.92 for o in j),'tau .5',sum(o['tau']>.45 for o in j))
print('module-13 inverted hits of the pilot are among these')

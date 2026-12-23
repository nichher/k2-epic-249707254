import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,json,subprocess,os,pandas as pd
from concurrent.futures import ThreadPoolExecutor as TP
R=ROOT+'/r3/'; D=1.14e-3; LZTP=602.543
X=np.array([.0013,.002,.003,.0038,.0055,.0076,.0105,.0145,.02,.0275,.038]); V=dict(base={},hot=dict(MLO='0.8',MHI='1.3'),cool=dict(MLO='0.15',MHI='0.6'),subgiant=dict(RSC='1.8',MLO='0.8',MHI='1.2'))
def run(a):
    c=R+'out/ev/neb_%s_%s_%s.json'%a
    if os.path.exists(c): return json.load(open(c))
    v,x,s=a; o=subprocess.run(['nice',R+'code/ev',R+'out/lc_K2SFF.txt',R+'out/seq.txt',str(s),'400000','7','.84','.76','.55','.17',str(D),str(x)],capture_output=True,text=True,env={**os.environ,**V[v]}).stdout; z=float(np.exp(max(json.loads(o)['lnZ'],-1e3)-LZTP)); json.dump(z,open(c,'w')); return z
f=R+'out/nebgrid.json'
J=[(v,x,s) for v in V for x in X for s in(3,4,5)]
with TP(2) as p: q=list(p.map(run,J))
Z={v:np.zeros(len(X)) for v in V}
for (v,x,s),r in zip(J,q): Z[v][list(X).index(x)]+=r
json.dump(dict(X=X.tolist(),Z={k:z.tolist() for k,z in Z.items()}),open(f,'w'),indent=1)
for k in Z: print(k,['%.1e'%z for z in Z[k]])

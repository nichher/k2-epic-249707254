import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import subprocess,os,json,numpy as np
R=ROOT+'/r3/'; O=ROOT+'/r4/out/nebext.json'; V=dict(base={},hot=dict(MLO='0.8',MHI='1.3'),cool=dict(MLO='0.15',MHI='0.6'),subgiant=dict(RSC='1.8',MLO='0.8',MHI='1.2')); X=[.038,.06,.1,.2,.4,.6]; r={}
for v in V:
    r[v]=[sum(float(np.exp(max(json.loads(subprocess.run(['nice',R+'code/ev',R+'out/lc_K2SFF.txt',R+'out/seq.txt',str(s),'400000','7','.84','.76','.55','.17','0.00114',str(x)],capture_output=True,text=True,env={**os.environ,**V[v]}).stdout)['lnZ'],-1e3)-602.543)) for s in(3,4,5)) for x in X]; print(v,np.round(r[v],4),flush=True)
json.dump(dict(X=X,Z=r),open(O,'w'))

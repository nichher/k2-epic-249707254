"""second code path: evidences for all light curves / stars"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import subprocess,json,os
R=ROOT+'/r3/'; J=[('K2SFF',.84,.76,s) for s in range(1,6)]+[('EVEREST',.84,.76,s) for s in range(1,4)]+[('own',.84,.76,s) for s in(1,2)]+[('K2SFF',m,r,1) for m,r in((.78,.76),(.90,.76),(.84,.73),(.84,.79),(.90,.730158))]
for lc,m,r,s in J:
    f=R+f'out/ev/{lc}_{m}_{r}_{s}.json'; os.makedirs(R+'out/ev',exist_ok=True)
    if os.path.exists(f): continue
    dep=open(R+f'out/dep_{lc}.txt').read(); o=[json.loads(subprocess.run(['nice',R+'code/ev',R+f'out/lc_{lc}.txt',R+'out/seq.txt',str(k),'4000000' if k==2 else '1500000',str(s),str(m),str(r),'.55','.17',dep,'1'],capture_output=True,text=True).stdout) for k in(0,1,2)]
    json.dump(o,open(f,'w')); print(lc,m,r,s,[(x['lnZ'],x['ESS']) for x in o],flush=True)

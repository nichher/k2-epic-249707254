import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/dr4/code')
import json,numpy as np, fpp
from triceratops.priors import lnprior_bound_TP
D=fpp.D; new=json.load(open(D+'/dr4/out/capS.json')); SD=[s for s in range(1,9) if f'CC_dssi_{s}' in new]
fpp.SD=SD; fpp.cap={s:np.load(D+f'/dr4/out/capS_{s}.npz') for s in SD}; fpp.old={f'CC_dssi_{s}':dict(scen=new[f'CC_dssi_{s}']['scen'],lnZ=new[f'CC_dssi_{s}']['lnZ']) for s in SD}
for l,p in(('TRICERATOPS prior+DSSI',lambda n,q,s:np.minimum(1,np.exp(lnprior_bound_TP(.84,2.6445,s)))),('all four',fpp.surv('main')),('without luminosity',fpp.surv('main',(0,1,2)))):
    r=fpp.summ(fpp.run(p)); print('star 0.84/0.76/5210:',l,'FPP %.3f%% seeds %.3f-%.3f%%'%(100*r['FPP'],100*r['seed_min'],100*r['seed_max']))

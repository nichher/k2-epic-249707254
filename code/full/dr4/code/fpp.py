"""Combine recorded per-draw likelihoods with the new companion prior. python3 -I fpp.py TAG [mask]"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import json,sys,numpy as np,warnings; warnings.filterwarnings('ignore')
from triceratops.priors import lnprior_bound_TP
D=ROOT+''; old=json.load(open(D+'/fpp/seeds.json')); new=json.load(open(D+'/dr4/out/cap.json'))
SD=[s for s in range(1,9) if f'CC_dssi_{s}' in new]; cap={s:np.load(D+f'/dr4/out/cap_{s}.npz') for s in SD}
def zother(s,cfg='CC_dssi'): v=old[f'{cfg}_{s}']; return {n:(np.exp(z) if z is not None else 0.) for n,z in zip(v['scen'],v['lnZ'])}
for s in SD:   # pairing check: scenarios not touched must be identical
    a,b=old[f'CC_dssi_{s}'],new[f'CC_dssi_{s}']
    for n,x,y in zip(a['scen'],a['lnZ'],b['lnZ']):
        if n not in('PTP','STP') and x is not None and x>-60: assert abs(x-y)<1e-6,(s,n,x,y)
def run(prior,cfg='CC_dssi'):
    """prior(scen,q,seps)->P; returns per-seed dict list"""
    o=[]
    for s in SD:
        z=zother(s,cfg); c=cap[s]
        for n in('PTP','STP'): z[n]=float(np.sum(np.exp(c[n+'_lnL'])*prior(n,c[n+'_q'],c[n+'_seps'])))/int(c[n+'_N'])
        o.append(z)
    return o
def summ(o):
    f=lambda L:(lambda t:1-(t['TP']+t['PTP']+t['DTP'])/sum(t.values()))({k:sum(z[k] for z in L) for k in L[0]})
    per=[f([z]) for z in o]; loo=[f(o[:i]+o[i+1:]) for i in range(len(o))]; t={k:sum(z[k] for z in o) for k in o[0]}; T=sum(t.values())
    rng=np.random.default_rng(0); bs=[f([o[i] for i in rng.integers(0,len(o),len(o))]) for _ in range(2000)]
    return dict(FPP=f(o),seed_min=min(per),seed_max=max(per),loo_max=max(loo),bs16=np.percentile(bs,16),bs84=np.percentile(bs,84),PTP=t['PTP']/T,STP=t['STP']/T,TP=t['TP']/T,DTP=t['DTP']/T)
def tri(n,q,seps): return np.minimum(1,np.exp(lnprior_bound_TP(.9,2.70718,seps)))
def surv(tag,use=(0,1,2,3),luminf=None,twin=1.,wt=None):
    d=np.load(D+f'/dr4/out/surv_{tag}.npz'); k=d['keep']; m=np.zeros(k.shape[:2],bool)
    for j in use: m|=k[:,:,j]
    fr=(~m).mean(1)*float(d['tot']); qs=d['qs']
    if wt is not None: fr=fr*wt(qs)
    return lambda n,q,seps: np.interp(q,qs,fr)*np.where(q>.95,twin,1)
if __name__=='__main__':
    out={}
    def show(l,p,cfg='CC_dssi'): out[l]=summ(run(p,cfg)); r=out[l]; print('%-44s FPP %.5f  seeds %.5f-%.5f LOO %.5f  STP %.5f PTP %.4f TP %.4f'%(l,r['FPP'],r['seed_min'],r['seed_max'],r['loo_max'],r['STP'],r['PTP'],r['TP']))
    print('seeds',SD); o=[old[f'CC_dssi_{s}']['FPP'] for s in SD]; print('old per seed',np.round(o,4))
    show('CHECK TRICERATOPS own prior + DSSI',tri)
    if len(sys.argv)>1 and sys.argv[1]=='check': sys.exit()
    show('MAIN: DSSI+astrometry+RV+luminosity',surv('main'))
    show(' ladder: no imaging, no Gaia',surv('main',())); show(' ladder: DSSI only (orbit projection)',surv('main',(2,))); show(' ladder: DSSI+astrometry',surv('main',(0,2))); show(' ladder: DSSI+astrometry+RV',surv('main',(0,1,2))); show(' ladder: astrometry only',surv('main',(0,))); show(' ladder: DSSI+luminosity (no astrometry)',surv('main',(2,3))); show(' ladder: astrometry+luminosity (no imaging)',surv('main',(0,3)))
    json.dump(out,open(D+'/dr4/out/fpp_main.json','w'),indent=1,default=float)

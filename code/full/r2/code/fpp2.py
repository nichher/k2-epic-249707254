import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import json,numpy as np,glob,warnings; warnings.filterwarnings('ignore')
from triceratops.priors import lnprior_bound_TP
D=ROOT+''; F=sorted(glob.glob(D+'/r2/out/imp_*.npz')); F=[f for f in F if 'tmp' not in f]; C=[np.load(f) for f in F]; N=int(C[0]['STP_N'])
old=json.load(open(D+'/fpp/seeds.json')); DTP=np.mean([np.exp(old[f'CC_dssi_{s}']['lnZ'][old[f'CC_dssi_{s}']['scen'].index('DTP')]) for s in range(1,9)]); oth=np.mean([sum(np.exp(z) for n,z in zip(old[f'CC_dssi_{s}']['scen'],old[f'CC_dssi_{s}']['lnZ']) if z is not None and n not in('TP','PTP','STP','DTP')) for s in range(1,9)])
W={n:[np.nan_to_num(np.exp(c[n+'_lnL']+c[n+'_lw'])) for c in C] for n in('TTP','PTP','STP')}
def z(n,p): return np.array([np.sum(w*p(c[n+'_q'],c[n+'_seps']))/N for w,c in zip(W[n],C)])
TP=z('TTP',lambda q,s:1.)
def fpp(p,extra=1.,dtp=1.):
    P,S=z('PTP',p),z('STP',p)*extra; g=lambda i:(S[i].mean()+oth)/(TP[i].mean()+P[i].mean()+S[i].mean()+DTP*dtp+oth); a=np.arange(len(C)); jk=np.array([g(np.delete(a,i)) for i in a]); m=g(a); ww=np.concatenate([w*p(c['STP_q'],c['STP_seps']) for w,c in zip(W['STP'],C)]); return m,np.sqrt((len(a)-1)/len(a)*np.sum((jk-jk.mean())**2)),ww.sum()**2/(ww**2).sum()
tri=lambda q,s:np.minimum(1,np.exp(lnprior_bound_TP(.9,2.70718,s)))
def surv(tag='main',use=(0,1,2)):
    d=np.load(D+f'/dr4/out/surv_{tag}.npz'); k=d['keep']; m=np.zeros(k.shape[:2],bool)
    for j in use: m|=k[:,:,j]
    fr=(~m).mean(1)*float(d['tot']); return lambda q,s:np.interp(q,d['qs'],fr)
def leak(q,hi=.058,mid=None,lo=None): return hi
L_best=lambda q:np.where(q>.8,.023/.522,np.where(q>.6,.024/.522,np.where(q>.4,.092/.522,1)))
L_UL=lambda q:np.where(q>.8,.036/.522,np.where(q>.6,.038/.522,np.where(q>.4,.112/.522,1)))
L_dark=lambda q:np.where(q>.4,.262/.522,1)
L_plan=lambda q:np.where(q>.6,.029,1.)
if __name__=='__main__':
    print('runs',len(C),'x',N,'draws'); 
    for n in W: w=np.concatenate(W[n]); print(n,'lnZ %.3f'%np.log(np.mean([x.sum()/N for x in W[n]])),'ESS total',round(w.sum()**2/(w**2).sum()),'rel err %.1f%%'%(100*np.std([x.sum() for x in W[n]])/np.mean([x.sum() for x in W[n]])/len(C)**.5))
    o8=[old[f'CC_dssi_{s}'] for s in range(1,9)]; print('old brute-force lnZ TP',round(np.log(np.mean([np.exp(v['lnZ'][0]) for v in o8])),3))
    out={}
    def sh(l,p): m,e,n=fpp(p); out[l]=(m,e,n); print('%-66s %.3f%% +- %.3f%%  STP ESS %d'%(l,100*m,100*e,n))
    sh('imaging only, TRICERATOPS own prior',tri); s=surv(); sh('imaging only, orbit projection',surv(use=(2,))); sh('imaging+Gaia astrometry+RV',s)
    x=lambda t,L:(lambda q,sp:surv(t)(q,sp)*L(q))
    sh('HEADLINE: + luminosity, leak UL95 normalised by singles',x('main',L_UL)); sh(' luminosity, best-estimate leak',x('main',L_best)); sh(' luminosity, plan wording (UL .029 for q>.6, 1 below)',x('main',L_plan)); sh(' luminosity, pass rate of dark/unknown-light orbits UL (.262)',x('main',L_dark)); sh(' imaging+luminosity UL, no Gaia astrometry',lambda q,sp:surv(use=(2,))(q,sp)*L_UL(q))
    for t in('x2','lo2','circ','thermal','tri','M075','M093'): sh(f' {t}: no luminosity',surv(t)); sh(f' {t}: leak UL',x(t,L_UL))
    tw=lambda f:(lambda q,sp:f(q,sp)*np.where(q>.95,3,1)); sh(' twins x3: no luminosity',tw(s)); sh(' twins x3: leak UL',tw(x('main',L_UL))); sh(' worst stack: errors x2, twins x3, dark-orbit leak',tw(x('x2',L_dark)))
    json.dump(out,open(D+'/r2/out/fpp2.json','w'),indent=1,default=float)

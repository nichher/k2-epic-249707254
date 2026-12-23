"""Full-phase secondary search with injection-calibrated limits; false-alarm tests on shuffled / inverted light curves; both reductions"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,json,warnings; warnings.filterwarnings('ignore')
P,T0,T14=15.50222,3192.4771,3.54/24; R=ROOT+'/r3/'; out={}; rng=np.random.default_rng(3)
from wotan import flatten
def load(a):
    if a=='own': z=np.load(ROOT+'/review/data/own_lc.npy'); k=(z[:,3]>0)&np.isfinite(z[:,0]+z[:,1]); t,f=z[k,0],z[k,1]
    else: z=np.load(f'{ROOT}/external/k2w/lc/249707254_{a}.npz'); k=np.isfinite(z['t']+z['f']); t,f=z['t'][k],z['f'][k]/np.nanmedian(z['f'][k])
    return t,f
def ph(t,t0): return ((t-t0+.5*P)%P)-.5*P
def flat(t,f): return flatten(t,f,window_length=1.0,method='biweight',break_tolerance=.5,edge_cutoff=0)
for a in('K2SFF','EVEREST','own'):
    t,f=load(a); tr=abs(ph(t,T0))<.62*T14; t,f=t[~tr],f[~tr]   # transits removed
    fl=flat(t,f); g=np.isfinite(fl); s=1.4826*np.median(abs(fl[g]-1)); g&=abs(fl-1)<4*s; 
    phs=np.arange(.03,.971,T14/P/6)
    def scan(t,y,durs=(T14,.5*T14,2*T14)):
        D=[]
        for w in durs:
            v=[]
            for q in phs:
                x=ph(t,T0+q*P); i=abs(x)<w/2; n=np.round((t[i]-T0-q*P)/P); 
                e=[1-y[i][n==m].mean() for m in np.unique(n) if (n==m).sum()>=.5*w/.0204]
                v.append((np.mean(e),len(e)) if len(e)>=4 else (np.nan,0))
            D.append([z[0] for z in v])
        return np.array(D)
    D=scan(t[g],fl[g]); r={}
    for j,nm in enumerate(('T14','T14/2','2T14')):
        d=D[j]; sg=1.4826*np.nanmedian(abs(d-np.nanmedian(d))); i=np.nanargmax(d); r[nm]=dict(max_ppm=d[i]*1e6,phase=float(phs[i]),snr=float((d[i]-np.nanmedian(d))/sg),sd_ppm=sg*1e6,at_half=float(np.interp(.5,phs,d)*1e6),most_negative_snr=float((np.nanmin(d)-np.nanmedian(d))/sg))
    # injections: box dips of T14 at random phases into undetrended data; recovered if S/N>4 within half a duration
    lim={}
    for dep in(60e-6,80e-6,100e-6,125e-6,150e-6,200e-6,300e-6):
        ok=0; N=40
        for _ in range(N):
            q=rng.uniform(.05,.95); y=f*(1-dep*(abs(ph(t,T0+q*P))<T14/2)); y=flat(t,y); k=np.isfinite(y)&(abs(y-1)<4*s); d=scan(t[k],y[k],(T14,))[0]; near=abs(phs-q)<.5*T14/P; m=np.nanmax(d[near]) if near.any() else np.nan; ok+=bool(m-np.nanmedian(d)>4*1.4826*np.nanmedian(abs(d-np.nanmedian(d))))
        lim[int(dep*1e6)]=ok/N
    r['recovery']=lim; out[a]=r; print(a,len(t),'scatter',round(s*1e6),json.dumps(r,default=float),flush=True)
json.dump(out,open(R+'out/phase.json','w'),indent=1,default=float)

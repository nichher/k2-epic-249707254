# Reviewer's own companion population and survival vs astrometry (own fit), DSSI and (separately) luminosity.
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
# usage: surv.py TAG lo=3.4 ecc=uni thr=25 infl=1
import numpy as np, pandas as pd, json, sys
sys.path.insert(0,ROOT+'/review/code'); from rvast import Fit, kepler   # own rvast.py (run with -I and explicit path)
R=ROOT+'/review/'; O=dict(wide=2.2,lo=3.4,ecc='uni',thr=25.,infl=0.,n=4000,seed=11,M=0.84,plx=2.6445,mu=5.03,sg=2.28,cf=0.50)
tag=sys.argv[1]
for a in sys.argv[2:]:
    k,v=a.split('='); O[k]=type(O[k])(v)
rng=np.random.default_rng(O['seed']); M=O['M']; plx=O['plx']
F=Fit(ROOT+'/dr4/dl/EPOCH_ASTROMETRY_6254948962674243200.csv',infl=O['infl'] or None)
mj=pd.read_csv(__import__('os').path.dirname(__import__('triceratops').__file__)+'/data/mamajek_dwarf_sequence.csv',comment='#')
mj=mj[(mj.Msun<1.5)].copy()
for c in('M_G','M_Ks','GRp','Msun'): mj[c]=pd.to_numeric(mj[c],errors='coerce')
mj=mj.dropna(subset=['M_G','M_Ks','GRp','Msun']).sort_values('Msun')
I=lambda c:(lambda m:np.interp(m,mj.Msun.values,c))
MG,MK,MRP=I(mj.M_G.values),I(mj.M_Ks.values),I((mj.M_G-mj.GRp).values)
cc={b:np.loadtxt(f'{ROOT}/external/k2final_dl/cc/249707254_gemini_{b}.csv',delimiter=',') for b in(692,880)}
def lim(b,sep):  # contrast limit at sep (arcsec); nothing inside first point, flat beyond last out to 1.2", none beyond
    c=cc[b]; return np.where((sep<c[0,0])|(sep>1.2),-1,np.interp(sep,c[:,0],c[:,1]))
from scipy.stats import norm
lo,hi=O['lo'],8.0; z=lambda x:(x-O['mu'])/O['sg']; rate=O['cf']*(norm.cdf(z(hi))-norm.cdf(z(lo)))
qs=np.r_[np.arange(0.12,0.95,0.02),0.95,0.96,0.97,0.98,0.99,1.0]; n=O['n']; res=[]; tE=np.array([2018.2466-2017.5])
for q in qs:
    u=rng.random(n); lp=O['mu']+O['sg']*norm.ppf(norm.cdf(z(lo))+u*(norm.cdf(z(hi))-norm.cdf(z(lo)))); P=10**lp/365.25; a=(M*(1+q)*P**2)**(1/3)
    u=rng.random(n); e={'uni':0.9*u,'circ':0*u,'thermal':0.95*np.sqrt(u)}[O['ecc']]
    ci=rng.uniform(-1,1,n); si=np.sqrt(1-ci**2); w=rng.uniform(0,2*np.pi,n); Om=rng.uniform(0,2*np.pi,n); M0=rng.uniform(0,2*np.pi,n)
    def rel(t):  # companion relative to primary, mas, (East, North)
        E=kepler(M0[:,None]+2*np.pi*t[None,:]/P[:,None],e[:,None]); X=np.cos(E)-e[:,None]; Y=np.sqrt(1-e**2)[:,None]*np.sin(E)
        x=X*np.cos(w)[:,None]-Y*np.sin(w)[:,None]; y=X*np.sin(w)[:,None]+Y*np.cos(w)[:,None]   # in-plane
        yn=y*ci[:,None]; s=(a*plx)[:,None]
        return s*(x*np.sin(Om)[:,None]+yn*np.cos(Om)[:,None]), s*(x*np.cos(Om)[:,None]-yn*np.sin(Om)[:,None])
    fG=10**(-0.4*(MG(q*M)-MG(M))); pc=q/(1+q)-fG/(1+fG)
    dE,dN=rel(F.t); dc=F.dchi2(pc*(dE*F.sn+dN*F.cs))
    xe,xn=rel(tE); sep=np.hypot(xe,xn)[:,0]/1000
    d880=MRP(q*M)-MRP(M); d692=0.5*(MG(q*M)-MG(M))+0.5*d880
    dGq=MG(q*M)-MG(M)
    seen=(lim(692,sep)>d692)|(lim(880,sep)>d880)|((sep>1.2)&(dGq<4.0))|(sep>O['wide'])   # Gaia resolves dG<4 beyond 1.2"; nothing unresolved beyond 'wide'
    dK=2.5*np.log10(1+10**(-0.4*(MK(q*M)-MK(M))))
    res.append(dict(q=q,rate=rate,pc=pc,dG=MG(q*M)-MG(M),dK_excess=dK,s_ast=np.mean(dc<O['thr']),s_dssi=np.mean(~seen),s_both=np.mean((dc<O['thr'])&~seen),
        s_both_soft=np.mean(np.minimum(1,np.exp(-dc/2))*~seen),a_med=float(np.median(a[(dc<O['thr'])&~seen])) if ((dc<O['thr'])&~seen).any() else np.nan,
        a16=float(np.percentile(a[(dc<O['thr'])&~seen],16)) if ((dc<O['thr'])&~seen).any() else np.nan,a84=float(np.percentile(a[(dc<O['thr'])&~seen],84)) if ((dc<O['thr'])&~seen).any() else np.nan))
d=pd.DataFrame(res); d.to_csv(f'{ROOT}/r3/out/surv2_{tag}.csv',index=False); json.dump(O,open(f'{ROOT}/r3/out/surv2_{tag}.opt','w'))
print(tag,O,'rate',round(rate,3),'infl',F.k); print(d.iloc[::4].round(3).to_string())

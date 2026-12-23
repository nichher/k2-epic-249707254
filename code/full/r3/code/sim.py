"""Survival fraction of bound companions against Gaia DR4 epoch astrometry, epoch RVs, DSSI, luminosity.
python3 -I sim.py TAG [key=value ...]  -> out/surv_TAG.npz"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/dr4/code')
from common import *
import warnings; warnings.filterwarnings('ignore')
from triceratops.funcs import flux_relation, limiting_separation
from triceratops.priors import lnprior_bound_TP
O=dict(M=0.84,Mtri=0.84,ecc='pow0.4',seed=1,n=6000,thr=25.,scale=1.,phot='mamajek',lo=3.4,plx=2.704,flatlow=0,sigK=0.085,resK=0.0446,nsK=3.)
tag=sys.argv[1]
for a in sys.argv[2:]:
    k,v=a.split('='); O[k]=type(O[k])(v) if not isinstance(O[k],float) else float(v)
rng=np.random.default_rng(O['seed']); M=O['M']; plx=O['plx']
S=Star(f'{D}/dl/EPOCH_ASTROMETRY_{SID}.csv'); 
if O['scale']!=1: S.w=S.w*O['scale']; S.Q,_=np.linalg.qr(S.A/S.w[:,None]); S.z=S.y/S.w; S.r=S.z-S.Q@(S.Q.T@S.z)
tr,vr,er=rvload(f'{D}/dl/EPOCH_PARAMETERS_RVS_SINGLE_{SID}.csv'); tr=tr/365.25
# rate density per dex from TRICERATOPS' cumulative rate (it maps P to a with 1 Msun)
lp=np.linspace(3.4,8,2301); a1=((10**lp/365.25)**2)**(1/3); cum=np.exp(lnprior_bound_TP(O['Mtri'],plx,a1*plx/1000*1.0000001)); cum=np.maximum.accumulate(np.nan_to_num(cum)); tot=cum[-1]
if O['lo']<3.4:   # add closer companions with the same per-dex rate as at logP=3.4 (Moe & Di Stefano is roughly flat there)
    d0=(cum[200]-cum[0])/(lp[200]-lp[0]); l2=np.arange(O['lo'],3.4,.002); cum=np.r_[d0*(l2-O['lo']),cum+d0*(3.4-O['lo'])]; lp=np.r_[l2,lp]; tot=cum[-1]
R=[r for r in csv.DictReader(l for l in open(__import__('os').path.dirname(__import__('triceratops').__file__)+'/data/mamajek_dwarf_sequence.csv') if l[0]!='#')]
def seq(c):
    x=np.array([(float(r['Msun']),float(r[c])) for r in R if r[c] and r['Msun'] and float(r['Msun'])<1.5]); x=x[np.argsort(x[:,0])]; return lambda m: np.interp(m,x[:,0],x[:,1])
MGs,MKs=seq('M_G'),seq('M_Ks')
qs=np.r_[np.linspace(0.1/O['Mtri']+1e-4,.95,43),.96,.97,.98,.985,.99,.995,1.0]; n=O['n']; keep=np.zeros((len(qs),n,5),bool); info=np.zeros((len(qs),n,3),'f4')
cc=[f'{ROOT}/external/k2final_dl/cc/249707254_gemini_{b}.csv' for b in(692,880)]
for i,q in enumerate(qs):
    P=10**np.interp(rng.random(n)*tot,cum,lp)/365.25; a=(M*(1+q)*P**2)**(1/3); u=rng.random(n)
    e=dict(uni=u*.95,thermal=np.sqrt(u)*.97,circ=u*0,**{'pow0.4':u**(1/1.4)*.97})[O['ecc']]
    ci=rng.uniform(-1,1,n); w=rng.uniform(0,2*np.pi,n); Om=rng.uniform(0,2*np.pi,n); ph=rng.uniform(0,2*np.pi,n)
    A=np.cos(w)*np.cos(Om)-np.sin(w)*np.sin(Om)*ci; B=np.cos(w)*np.sin(Om)+np.sin(w)*np.cos(Om)*ci; F=-np.sin(w)*np.cos(Om)-np.cos(w)*np.sin(Om)*ci; G=-np.sin(w)*np.sin(Om)+np.cos(w)*np.cos(Om)*ci
    def xy(t):   # relative orbit in mas, E,N
        E=kepler(2*np.pi*t[None,:]/P[:,None]-ph[:,None],e[:,None]); X=np.cos(E)-e[:,None]; Y=np.sqrt(1-e*e)[:,None]*np.sin(E); s=(a*plx)[:,None]
        return s*(B[:,None]*X+G[:,None]*Y), s*(A[:,None]*X+F[:,None]*Y), E
    f=10**(-.4*(MGs(q*M)-MGs(M))) if O['phot']=='mamajek' else float(flux_relation(np.array([q*O['Mtri']]))[0]/flux_relation(np.array([O['Mtri']]))[0])
    pc=q/(1+q)-f/(1+f)     # photocentre relative to barycentre, in units of the relative orbit (sign irrelevant)
    dx,dy,_=xy(S.t); dc,s2=S.dchi2(pc*dx,pc*dy)
    E=kepler(2*np.pi*tr[None,:]/P[:,None]-ph[:,None],e[:,None]); nu=2*np.arctan2(np.sqrt(1+e)[:,None]*np.sin(E/2),np.sqrt(1-e)[:,None]*np.cos(E/2))
    K=29.7847*q/(1+q)*a/P*np.sqrt(1-ci**2)/np.sqrt(1-e*e); v=K[:,None]*(np.cos(nu+w[:,None])+(e*np.cos(w))[:,None]); W=1/er**2
    r=vr-v; r=r-(r@W/W.sum())[:,None]; r0=vr-np.average(vr,weights=W); dv=r**2@W-r0**2@W
    X,Y,_=xy(np.array([2018.2466-2017.5])); sep=np.hypot(X,Y)[:,0]/1000
    dm=np.abs(2.5*np.log10(flux_relation(np.array([q*O['Mtri']]))/flux_relation(np.array([O['Mtri']])))); lim=limiting_separation([dm,dm],cc)[0]
    dMK=2.5*np.log10(1+10**(-.4*(MKs(q*M)-MKs(M))))
    lum=(O['resK']+dMK)>O['nsK']*O['sigK']
    keep[i]=np.column_stack([dc>O['thr'],dv>O['thr'],sep>=lim,np.full(n,lum),dc>4*O['thr']]); info[i]=np.column_stack([a,sep*1000,dc])
np.savez_compressed(f'{ROOT}/r3/out/surv_{tag}.npz',qs=qs,keep=keep,info=info,tot=tot,opt=json.dumps(O))
names=['ast','rv','dssi','lum']; ex=keep
print(tag,O,'total rate',round(tot,3),'jitter',S.j)
print('   q   survive: DSSI  ast  DSSI+ast  +rv   all   | med a of survivors')
for i in range(0,len(qs),4):
    k=ex[i]; s=~(k[:,0]|k[:,1]|k[:,2]); print('%.3f  %.3f %.3f %.3f %.3f %.3f | %s'%(qs[i],np.mean(~k[:,2]),np.mean(~k[:,0]),np.mean(~(k[:,0]|k[:,2])),s.mean(),np.mean(s&~k[:,3]),np.percentile(info[i,s,0],[5,50,95]).round(0) if s.any() else '-'))

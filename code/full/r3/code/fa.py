"""Instrumental false-alarm rate: search upright and INVERTED K2SFF curves of all module-13 C15 targets for 5-8 consistent box dips, 10<P<20 d, duration 3.4 h, at least as significant as the candidate."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,pandas as pd,requests,io,os,sys; from concurrent.futures import ThreadPoolExecutor as TP; from scipy.ndimage import median_filter
R=ROOT+'/r3/'; O=R+'out/fa.csv'; f=pd.read_csv(R+'../r2/out/fold.csv',header=None,usecols=range(9)); ids=[249707254]+[int(x) for x in f[0]]; done=set(pd.read_csv(O,header=None)[0]) if os.path.exists(O) else set()
dt=.0204335; W=7
def search(y,k):  # y dip-positive, gridded; k valid mask; returns best consistent signal
    c=np.r_[0,np.cumsum(y*k)]; n=np.r_[0,np.cumsum(k)]; S=c[W:]-c[:-W]; N=n[W:]-n[:-W]; ok=N>=5; D=np.where(ok,S/np.maximum(N,1),np.nan); s=1.4826*np.nanmedian(abs(D-np.nanmedian(D))); L=len(D); b=(0,)*5
    for P in np.arange(10,20.01,.04)/dt:
        m=int(L//P)+1; ph=np.arange(int(P)); ix=(ph[:,None]+np.round(np.arange(m)*P).astype(int)); v=np.where(ix<L,D[np.minimum(ix,L-1)],np.nan); cnt=np.isfinite(v).sum(1); mu=np.nansum(v,1)/np.maximum(cnt,1); lo=np.nanmin(np.where(np.isfinite(v),v,np.inf),1); hi=np.nanmax(np.where(np.isfinite(v),v,-np.inf),1); sn=np.where((cnt>=4)&(lo>.5*mu)&(hi<1.7*mu),mu/s*np.sqrt(cnt),0); i=sn.argmax()
        if sn[i]>b[0]: b=(sn[i],P*dt,mu[i]*1e6,cnt[i],s*1e6)
    return b
def get(e):
    e=str(e)
    for _ in range(3):
        try: x=requests.get(f'https://archive.stsci.edu/hlsps/k2sff/c15/{e[:4]}00000/{e[4:]}/hlsp_k2sff_k2_lightcurve_{e}-c15_kepler_v1_llc-default-aper.txt',timeout=60); break
        except Exception: x=None
    if x is None or x.status_code!=200: return None
    try: t,y=np.genfromtxt(io.StringIO(x.text),delimiter=',',skip_header=1,usecols=(0,1)).T
    except Exception: return None
    return t,y
def go(e,q):
    if q is None: return None
    t,y=q; g=np.isfinite(t+y)&(y>0); t,y=t[g],y[g]
    if len(t)<1500: return None
    i=np.round((t-t[0])/dt).astype(int); z=np.full(i.max()+1,np.nan); z[i]=y/np.median(y); k=np.isfinite(z); z=np.interp(np.arange(len(z)),np.where(k)[0],z[k]); z=z/median_filter(z,73,mode='nearest')-1; s=1.4826*np.median(abs(z[k])); 
    a=k&(z<4*s); b=k&(z>-4*s); return (e,round(s*1e6),*np.round(search(-z,a),4),*np.round(search(z,b),4))
J=[e for e in ids if e not in done]
with TP(6) as p,open(O,'a') as o:
    for j in range(0,len(J),24):
        B=J[j:j+24]
        for e,q in zip(B,p.map(get,B)):
            r=go(e,q); o.write(','.join(map(str,r if r else (e,)+('',)*11))+'\n'); o.flush()
print('done',flush=True)

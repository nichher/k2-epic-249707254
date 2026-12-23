"""fold every C15 target on module 13 (ch 41-44) at the candidate ephemeris (P, P/2, 2P even/odd); null = 60 other phases"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,pandas as pd,requests,io,os,warnings; warnings.filterwarnings('ignore')
from concurrent.futures import ThreadPoolExecutor as X
R=ROOT+'/r2/'; P,T0,T14=15.50222,3192.4771,3.54/24
d=pd.read_csv(R+'dl/c15_ch.csv'); d=d[d.ch.isin([41,42,43,44])].sort_values('ch',key=lambda c:abs(c-42)); O=R+'out/fold.csv'; done=set(pd.read_csv(O,header=None)[0].astype(str)) if os.path.exists(O) else set()
C=['epic','ch','col','row','mag','n','scat','dep','sn','rank','sn_half','sn_2Pa','sn_2Pb','nev','err']
def box(t,f,p,t0,w):
    ph=((t-t0+.5*p)%p)-.5*p; return abs(ph)<.5*w,(abs(ph)>w)&(abs(ph)<3.5*w),np.round((t-t0)/p)
def stat(t,f,s,p,t0):
    a,b,n=box(t,f,p,t0,T14); D=[]
    for k in np.unique(n[a]):
        i=a&(n==k); o=b&(n==k)
        if i.sum()>=4 and o.sum()>=8: D.append(np.polyval(np.polyfit(t[o]-t0-k*p,f[o],1),0)-np.median(f[i]))
    return (np.mean(D),np.median(D),len(D)) if len(D)>1 else (np.nan,np.nan,0)
def go(r):
    e=str(int(r.epic)); base=[e,r.ch,round(r.col),round(r.row),r.mag]
    for z in range(3):
        try: x=requests.get(f'https://archive.stsci.edu/hlsps/k2sff/c15/{e[:4]}00000/{e[4:]}/hlsp_k2sff_k2_lightcurve_{e}-c15_kepler_v1_llc-default-aper.txt',timeout=60); break
        except Exception: x=None
    if x is None or x.status_code!=200: return base+[0]+['']*8+[str(x and x.status_code)]
    try: q=np.genfromtxt(io.StringIO(x.text),delimiter=',',skip_header=1,usecols=(0,1)); t,f=q.T; k=np.isfinite(t+f)&(f>0); t,f=t[k],f[k]
    except Exception as ex: return base+[0]+['']*8+['parse']
    if len(t)<800: return base+[len(t)]+['']*8+['short']
    f=f/np.median(f); s=1.4826*np.median(abs(np.diff(f)))/2**.5
    real=stat(t,f,s,P,T0); nul=np.array([stat(t,f,s,P,T0+p*P)[0] for p in np.linspace(.03,.97,60)]); nm,ns=np.nanmedian(nul),1.4826*np.nanmedian(abs(nul-np.nanmedian(nul)))
    def g(p,t0):
        v=stat(t,f,s,p,t0)[0]; n=np.array([stat(t,f,s,p,t0+q*p)[0] for q in np.linspace(.05,.95,30)]); return round((v-np.nanmedian(n))/(1.4826*np.nanmedian(abs(n-np.nanmedian(n)))),1)
    return base+[len(t),round(s*1e6),round(real[0]*1e6),round((real[0]-nm)/ns,1),int(np.sum(nul>=real[0])),g(P/2,T0),g(2*P,T0),g(2*P,T0+P),real[2],'']
J=[r for r in d.itertuples() if str(int(r.epic)) not in done]; print(len(J),flush=True)
with X(8) as p,open(O,'a') as o:
    for i,v in enumerate(p.map(go,J)): o.write(','.join(map(str,v))+'\n'); o.flush()
print('done',flush=True)

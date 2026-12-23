"""Vet upright and inverted hits of r3/out/fa.csv with the same tests (plan.md 5)."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys,numpy as np,pandas as pd,requests,io,os
from astropy.io import fits; from scipy.ndimage import median_filter; from scipy.stats import chi2
R=ROOT+'/'; dt=.0204335; W=7
f=pd.read_csv(R+'r3/out/fa.csv',header=None).drop_duplicates(0); f.columns=['e','scat','sn','P','dep','n','s','isn','iP','idep','in','is']
for c in f.columns[1:]: f[c]=pd.to_numeric(f[c],errors='coerce')
J=[(int(r.e),1,r.P) for r in f[(f.sn>20)&(f.n>=6)].itertuples()]+[(int(r.e),-1,r.iP) for r in f[(f.isn>20)&(f['in']>=6)].itertuples()]; print('upright',sum(j[1]==1 for j in J),'inverted',sum(j[1]<0 for j in J))
def grid(t,y,sg):
    g=np.isfinite(t+y)&(y>0); t,y=t[g],y[g]; t0=t[0]; i=np.round((t-t0)/dt).astype(int); z=np.full(i.max()+1,np.nan); z[i]=y/np.median(y); k=np.isfinite(z); z=np.interp(np.arange(len(z)),np.where(k)[0],z[k]); z=z/median_filter(z,73,mode='nearest')-1; s=1.4826*np.median(abs(z[k])); k=k&(sg*z<4*s); return t0,-sg*z,k
def box(y,k,w=W):
    c=np.r_[0,np.cumsum(y*k)];n=np.r_[0,np.cumsum(k)];S=c[w:]-c[:-w];N=n[w:]-n[:-w]; D=np.where(N>=max(2,.7*w),S/np.maximum(N,1),np.nan); return D,1.4826*np.nanmedian(abs(D-np.nanmedian(D)))
def best(D,s,P):
    b=None
    for p in np.arange(P-.06,P+.061,.02)/dt:
        for ph in range(int(p)):
            ix=ph+np.round(np.arange(int(len(D)//p)+1)*p).astype(int); ix=ix[ix<len(D)]; v=D[ix]; v=v[np.isfinite(v)]
            if len(v)<4: continue
            m=v.mean(); 
            if v.min()<=.5*m or v.max()>=1.7*m: continue
            q=m/s*len(v)**.5
            if b is None or q>b[0]: b=(q,p*dt,ph,v)
    return b
rows=[]
for e,sg,P in J:
    E=str(e); x=requests.get(f'https://archive.stsci.edu/hlsps/k2sff/c15/{E[:4]}00000/{E[4:]}/hlsp_k2sff_k2_lightcurve_{E}-c15_kepler_v1_llc-default-aper.txt',timeout=60); t,y=np.genfromtxt(io.StringIO(x.text),delimiter=',',skip_header=1,usecols=(0,1)).T
    t0,z,k=grid(t,y,sg); D,s=box(z,k); b=best(D,s,P)
    if b is None: rows.append(dict(e=e,sg=sg,note='not refound')); continue
    v=b[3]; o=dict(e=e,sg=sg,sn=round(b[0],1),P=round(b[1],2),n=len(v),dep=round(v.mean()*1e6),minS=round(v.min()/s,1),p=float(chi2.sf(((v-v.mean())**2).sum()/s**2,len(v)-1)))
    ph0=b[2]+W/2-.5; w_=[1,2,3,5,7,9,11,13,16,20,25]; q=[]
    for w in w_:
        D2,s2=box(z,k,w); ix=np.round(ph0-w/2+.5+np.arange(8)*b[1]/dt).astype(int); ix=ix[(ix>=0)&(ix<len(D2))]; u=D2[ix]; u=u[np.isfinite(u)]; q.append(u.mean()/s2*len(u)**.5)
    o['bestdur_h']=round(w_[int(np.nanargmax(q))]*dt*24,1)
    # opposite sign at same period = periodic variable
    Do,so=box(-z,k); bo=best(Do,so,P); o['sn_opposite']=round(bo[0],1) if bo else 0.
    fn=R+f'r4/out/ev_{E}.fits'; a=requests.get(f'https://archive.stsci.edu/hlsps/everest/v2/c15/{E[:4]}00000/{E[4:]}/hlsp_everest_k2_llc_{E}-c15_kepler_v2.0_lc.fits',timeout=180); o['ev']=a.status_code
    if a.status_code==200:
        open(fn,'wb').write(a.content); h=fits.open(fn,memmap=False)[1].data; ok=(np.asarray(h['QUALITY']).astype(int)&~(1048576|16384|8192|524288|2**22|2**23|2**24|2**25))==0; te,ye=np.asarray(h['TIME'],float)[ok],np.asarray(h['FLUX'],float)[ok]; os.remove(fn)
        te0,ze,ke=grid(te,ye,sg); De,se=box(ze,ke); tm=t0+(ph0+np.arange(8)*b[1]/dt)*dt; ie=np.round((tm-te0)/dt-W/2+.5).astype(int); ie=ie[(ie>=0)&(ie<len(De))]; ue=De[ie]; ue=ue[np.isfinite(ue)]; ue=ue if len(ue) else np.array([-1.]); o.update(ev_n=len(ue),ev_dep=round(ue.mean()*1e6),ev_min=round(ue.min()*1e6))
    o['i']=o['minS']>3; o['ii']=o['p']>.001; o['iii']=(a.status_code==200) and .5<o['ev_dep']/o['dep']<2 and o['ev_min']>0; o['iv']=1<=o['bestdur_h']<=8; o['ALL']=bool(o['i'] and o['ii'] and o['iii'] and o['iv']); rows.append(o); print(o,flush=True)
q=pd.DataFrame(rows); q.to_csv(R+'r4/out/vet.csv',index=False); print(q.to_string())

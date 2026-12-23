import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np, pandas as pd, requests, io, warnings; warnings.filterwarnings('ignore')
R=ROOT+'/review/'; P,T0,T14=15.50222,3192.4771,3.54/24
o=pd.read_csv(R+'data/k2t.csv'); o['sep']=np.hypot((o.ra-233.735488)*np.cos(np.radians(-19.135)),o.dec+19.134976)*60; o=o[o.k2_campaign_str.astype(str).str.contains('15')].sort_values('sep'); print('C15 targets in box:',len(o),flush=True)
rows=[]
for _,r in o.iterrows():
    e=str(int(r.epic_number)); url=f'https://archive.stsci.edu/hlsps/k2sff/c15/{e[:4]}00000/{e[4:]}/hlsp_k2sff_k2_lightcurve_{e}-c15_kepler_v1_llc-default-aper.txt'
    try:
        x=requests.get(url,timeout=40); assert x.status_code==200; d=pd.read_csv(io.StringIO(x.text),skipinitialspace=True,index_col=False); t=d.iloc[:,0].values.astype(float); f=d.iloc[:,1].values.astype(float)
    except Exception as ex: rows.append(dict(epic=e,sep=round(r.sep,2),kp=r.k2_kepmag,err='nolc')); continue
    k=np.isfinite(t)&np.isfinite(f)&(f>0); t,f=t[k],f[k]
    if len(t)<500: rows.append(dict(epic=e,sep=round(r.sep,2),kp=r.k2_kepmag,err='short')); continue
    med=np.array([np.median(f[(t>a-0.75)&(t<a+0.75)]) for a in t]); f=f/med
    s=1.4826*np.nanmedian(abs(f-1))
    if not np.isfinite(s) or s==0: rows.append(dict(epic=e,sep=round(r.sep,2),kp=r.k2_kepmag,err='bad')); continue
    res=dict(epic=e,sep=round(r.sep,2),kp=r.k2_kepmag,n=len(t),scat_ppm=round(s*1e6))
    for nm,p,t0s in(('P',P,(T0,)),('P/2',P/2,(T0,)),('2P',2*P,(T0,T0+P))):
        best=0;bd=0
        for t0 in t0s:
            ph=((t-t0+0.5*p)%p)-0.5*p; a=abs(ph)<0.5*T14; b=(abs(ph)>T14)&(abs(ph)<3*T14)
            if a.sum()>3:
                dep=np.median(f[b])-np.mean(f[a]); sn=dep/(s/np.sqrt(a.sum()))
                if abs(sn)>abs(best): best,bd=sn,dep
        res['dep_'+nm]=round(bd*1e6); res['snr_'+nm]=round(best,1)
    rows.append(res); print(res,flush=True)
pd.DataFrame(rows).to_csv(R+'data/neigh.csv',index=False)

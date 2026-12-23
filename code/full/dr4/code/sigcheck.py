import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys,numpy as np,json,warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,ROOT+'/external/k2final_code'); from ephem import load,prep
from astropy.timeseries import BoxLeastSquares as B
from astropy.io import fits
P,T0,T14=15.50222,3192.4771,.1475; rng=np.random.default_rng(4); out={}
pg=1/np.arange(1/40,1/1.,1/(88*6*1.)*.5); du=[.1,.15,.25]
def top(t,f):
    s=1.4826*np.median(abs(f-np.median(f))); r=B(t,f-np.median(f),s).power(pg,du,objective='snr',oversample=5); i=np.argmax(r.power); return float(r.power[i]),float(r.period[i])
for a in('K2SFF','EVEREST'):
    t,f=load('249707254',a); t1,f1=prep(t,f,P,T0,T14,mask=False); t2,f2=prep(t,f,P,T0,T14,mask=True)
    f2=np.minimum(f2,1+4e-3); ph=abs((t2-T0+P/2)%P-P/2); m=ph>.75*T14
    real=top(t2,f2); inv=top(t2[m],2-f2[m]); mask=top(t2[m],f2[m])
    d=np.floor(t2[m]).astype(int); u=np.unique(d); tm,fm=t2[m],f2[m]; nul=[]
    for k in range(120):
        pr=rng.permutation(u); F=np.concatenate([fm[d==q] for q in pr]); g=rng.choice([1,1]); nul.append(top(tm,F)[0])
    nul=np.array(nul); s=1.4826*np.median(abs(fm-1)); sm=[]
    # real 3.5 h box noise anywhere out of transit
    c=np.arange(tm.min(),tm.max(),T14); bx=np.array([fm[abs(tm-x)<T14/2].mean()-1 for x in c if (abs(tm-x)<T14/2).sum()>=5])
    ep=[(int(k),round(1e6*(1-f2[abs(t2-T0-k*P)<.4*T14].mean())),int((abs(t2-T0-k*P)<.4*T14).sum())) for k in range(-5,6) if (abs(t2-T0-k*P)<.4*T14).sum()]
    out[a]=dict(range=[t2.min(),t2.max()],real=real,inverted=inv,masked=mask,null_max=float(nul.max()),null_med=float(np.median(nul)),box_noise_ppm=1e6*1.4826*np.median(abs(bx-np.median(bx))),box_std=1e6*bx.std(),n_box=len(bx),deepest_box_oot=-1e6*bx.min(),n_oot_boxes_deeper_800=int((bx<-800e-6).sum()),transits=ep)
    print(a,json.dumps(out[a],default=float),flush=True)
h=fits.open(ROOT+'/external/k2final_dl/tpf/mastDownload/K2/ktwo249707254-c15_lc/ktwo249707254-c15_lpd-targ.fits.gz')[1].data
t=h['TIME']; q=h['QUALITY']; x=h['POS_CORR1']; ok=np.isfinite(t); th=(q&(1<<20))>0; print('thruster cadences',th.sum(),'frac %.3f'%th[ok].mean())
for k in range(-2,4):
    w=ok&(abs(t-T0-k*P)<T14/2); print(k,'n',w.sum(),'thruster',th[w].sum(),'other flags',(q[w]&~(1<<20)>0).sum(),'roll pos percentile %.0f'%(100*np.mean(x[ok]<np.nanmedian(x[w]))),'range',np.round(np.ptp(x[w]),2))
json.dump(out,open(ROOT+'/dr4/out/signal.json','w'),default=float,indent=1)

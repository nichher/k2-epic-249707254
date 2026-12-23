import numpy as np, pandas as pd, requests, io, sys, warnings; warnings.filterwarnings('ignore')
from astropy.timeseries import BoxLeastSquares
P,T0,T14=15.50222,3192.4771,3.54/24
def get(e,ap='default-aper'):
    url=f'https://archive.stsci.edu/hlsps/k2sff/c15/{e[:4]}00000/{e[4:]}/hlsp_k2sff_k2_lightcurve_{e}-c15_kepler_v1_llc-{ap}.txt'
    d=pd.read_csv(io.StringIO(requests.get(url,timeout=40).text),skipinitialspace=True,index_col=False); return d.iloc[:,0].values.astype(float),d.iloc[:,1].values.astype(float)
for e in sys.argv[1:]:
    t,f=get(e); ph=((t-T0+0.5*P)%P)-0.5*P; n=np.round((t-T0)/P)
    for w in(0.75,2.0):
        med=np.array([np.median(f[(t>a-w)&(t<a+w)&(abs(((t-T0+0.5*P)%P)-0.5*P)>0.6*T14)]) for a in t]); g=f/med; s=1.4826*np.median(abs(g-1))
        out=[]
        for k in np.unique(n):
            a=(n==k)&(abs(ph)<0.5*T14); b=(n==k)&(abs(ph)>0.7*T14)&(abs(ph)<2.5*T14)
            if a.sum()>2 and b.sum()>4: out.append((int(k),round((np.median(g[b])-np.mean(g[a]))*1e6),round(s/np.sqrt(a.sum())*1e6)))
        print(e,'window',w,'scatter ppm',round(s*1e6),'per-event (n, depth, white err):',out)
        # null: same statistic at 40 other phases
        nd=[]
        for sh in np.linspace(0.08,0.92,43)*P:
            p2=((t-T0-sh+0.5*P)%P)-0.5*P; a=abs(p2)<0.5*T14; b=(abs(p2)>0.7*T14)&(abs(p2)<2.5*T14); nd.append(np.median(g[b])-np.mean(g[a]))
        a=abs(ph)<0.5*T14; b=(abs(ph)>0.7*T14)&(abs(ph)<2.5*T14); d0=np.median(g[b])-np.mean(g[a]); nd=np.array(nd)
        print('   folded depth %.0f ppm; null phases: std %.0f ppm, max %.0f, min %.0f -> empirical significance %.1f sigma; rank %d/43'%(d0*1e6,nd.std()*1e6,nd.max()*1e6,nd.min()*1e6,d0/nd.std(),(nd>d0).sum()))
    k=np.isfinite(g); b=BoxLeastSquares(t[k],g[k]); per=np.exp(np.linspace(np.log(2),np.log(35),15000)); pw=b.power(per,[0.1,0.15,0.2]); i=np.argmax(pw.power)
    print('   BLS best P %.3f T0 %.3f depth %.0f ppm; power at 15.50: %.3g vs max %.3g'%(per[i],pw.transit_time[i],pw.depth[i]*1e6,pw.power[np.argmin(abs(per-P))],pw.power[i]))
    # binned fold around transit
    bins=np.arange(-3,3.01,0.5)*T14; print('   fold (ppm) in 0.5*T14 bins:',[round((np.mean(g[(ph>=x)&(ph<y)])-1)*1e6) for x,y in zip(bins[:-1],bins[1:])])

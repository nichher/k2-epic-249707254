"""refold 40 random module-13 targets + the 4 flagged + the target with own code"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,pandas as pd,requests,io; from concurrent.futures import ThreadPoolExecutor as X
R=ROOT+'/'; P,T0,D=15.50222,3192.4771,3.54/24; f=pd.read_csv(R+'r2/out/fold.csv',header=None,usecols=range(9)); f=f.set_index(0); s=[int(e) for e in pd.read_csv(R+'r4/out/fold_sample.csv').epic]; L=[249707254,249713491,249723754,249561891,249594118]+s
def go(e):
    E=str(e); x=requests.get(f'https://archive.stsci.edu/hlsps/k2sff/c15/{E[:4]}00000/{E[4:]}/hlsp_k2sff_k2_lightcurve_{E}-c15_kepler_v1_llc-default-aper.txt',timeout=60).text; t,y=np.genfromtxt(io.StringIO(x),delimiter=',',skip_header=1,usecols=(0,1)).T; y=y/np.median(y)
    def dep(t0):
        o=[]
        for n in range(-6,8):
            z=t-t0-n*P; i=abs(z)<.42*D; b=(abs(z)>.75*D)&(abs(z)<3*D)
            if i.sum()>=4 and b.sum()>=10: o.append(np.polyval(np.polyfit(z[b],y[b],2),0)-y[i].mean())
        return np.array(o)
    a=dep(T0); m=np.array([dep(T0+p*P).mean() for p in np.linspace(.04,.96,45)]); return e,round(a.mean()*1e6),round((a.mean()-np.median(m))/(1.4826*np.median(abs(m-np.median(m)))),1),f.loc[e,8],[round(v*1e6) for v in a] if e in L[:5] else ''
with X(4) as p: q=list(p.map(go,L))
for r in q[:5]: print(r)
a=np.array([(r[2],r[3]) for r in q[5:]]); print('sample of 40: max own S/N %.1f, max |r2 S/N| %.1f, correlation %.2f'%(a[:,0].max(),abs(a[:,1]).max(),np.corrcoef(a.T)[0,1]))

"""Is shard (6,2) an ordinary twelfth of campaign 6? Uses brightness, position, observing program and the measured noise of the EPIC neighbours; no hit is read."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import csv,glob,json,numpy as np
from scipy.stats import ks_2samp,chi2_contingency
B=ROOT+'/r5/'; R=[]
for r in csv.reader(open(TMP+'/k2t/c6.csv')):
    try: e,a,d=int(r[0]),float(r[1]),float(r[2])
    except (ValueError,IndexError): continue
    if len(r)>=5 and ('LC' in ' '.join(r[4:]) or 'SC' in ' '.join(r[4:])): R.append((e,a,d,float(r[3]) if r[3].strip() else np.nan))
D={r[0]:r for r in R}; ids=np.array(sorted(D)); M=np.array([D[i] for i in ids]); s=np.arange(len(ids))%12; print('listed',len(ids),'shard 2',(s==2).sum())
for j,n in((3,'Kp'),(1,'RA'),(2,'Dec')):
    a,b=M[s==2,j],M[s!=2,j]; a,b=a[np.isfinite(a)],b[np.isfinite(b)]; print(n,'median',np.round((np.median(a),np.median(b)),3),'KS p',round(ks_2samp(a,b).pvalue,3),'all shards p',[round(ks_2samp(M[s==k,j],M[s!=k,j],nan_policy='omit').pvalue,2) for k in range(12)])
N={}
for f in glob.glob(B+'out/run/k2fa-c6-*/search.csv'):
    for l in open(f):
        v=l.split(',')
        if len(v)>8 and v[1]=='ok' and v[2]=='upright': N[int(v[0])]=float(v[8])
nz=np.array([N.get(i,np.nan) for i in ids]); print('noise (ppm) median per shard',[None if k==2 else round(float(np.nanmedian(nz[s==k]))*1e6,1) for k in range(12)])
i=np.where(s==2)[0]; nb=np.nanmean([nz[i-1],nz[np.minimum(i+1,len(nz)-1)]],0); print('shard 2 neighbours median',np.nanmedian(nb)*1e6,'all',np.nanmedian(nz)*1e6)
q=[l.split(',') for l in open(B+'out/run_incomplete/k2fa-c6-2/search.csv')]; u={int(v[0]):float(v[8]) for v in q if len(v)>8 and v[2]=='upright'}; print('stars searched before the stall',len(u),'median noise',np.median(list(u.values()))*1e6)

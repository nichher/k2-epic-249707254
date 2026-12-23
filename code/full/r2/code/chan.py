import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/r2/pyl')
import numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from K2fov import fov,fields
f=fields.getKeplerFov(15); d=pd.read_csv(ROOT+'/r2/dl/c15.csv',skipinitialspace=True); d.columns=['epic','ra','dec','mag','inv']; d=d[pd.to_numeric(d.ra,errors='coerce').notna()]; d['ra']=d.ra.astype(float); d['dec']=d.dec.astype(float)
def ch(r,dd):
    try: c,col,row=f.getChannelColRow(r,dd); return c,col,row
    except Exception: return np.nan,np.nan,np.nan
print('target',ch(233.735488,-19.134976)); print('n targets',len(d))
x=np.array([ch(a,b) for a,b in zip(d.ra,d.dec)]); d['ch'],d['col'],d['row']=x.T; d.to_csv(ROOT+'/r2/dl/c15_ch.csv',index=False); print(d.ch.value_counts().reindex([41,42,43,44])); print(fields.getFieldInfo(15) if hasattr(fields,'getFieldInfo') else '')
from astropy.io import fits
h=fits.open(ROOT+'/external/k2final_dl/tpf/mastDownload/K2/ktwo249707254-c15_lc/ktwo249707254-c15_lpd-targ.fits.gz'); print({k:h[0].header.get(k) for k in('CHANNEL','MODULE','OUTPUT')},{k:h[1].header.get(k) for k in('1CRV5P','2CRV5P','1CRPX5','2CRPX5')})

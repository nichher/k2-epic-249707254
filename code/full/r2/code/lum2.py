"""Consistent DR4 luminosity test + real-binary control"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,pandas as pd,glob,json,warnings; warnings.filterwarnings('ignore')
from scipy.stats import beta
R=ROOT+'/r2/'; HID=6254948962674243200
g=pd.read_csv(R+'dl/galah.csv').rename(columns={'gaiadr3_source_id':'source_id','parallax':'plx3','ruwe':'ruwe3'})
cat=lambda k:pd.concat([pd.read_csv(f) for f in sorted(glob.glob(R+f'dl/c/{k}_*.csv'))]).reset_index(drop=True)
S=cat('src'); T=cat('tbo'); M=cat('mas'); print('galah',len(g),'dr4 rows',len(S),'orbits',len(T),'masses',len(M))
if HID not in set(g.source_id): print('host missing!')
d=g.merge(S[['source_id','phot_g_mean_mag','parallax','parallax_error','tentative_parallax_bias','ruwe','rv_assumed_sb2','fraction_double_lined']].rename(columns={'phot_g_mean_mag':'G4','ruwe':'ruwe4'}),on='source_id',how='left')
print('no DR4 id',d.parallax.isna().sum(),'bias NaN',d.tentative_parallax_bias.isna().sum(),'bias med',d.tentative_parallax_bias.median())
d['p4']=d.parallax-d.tentative_parallax_bias
def resid(d,pl,AKf=.31):
    d=d[(d.source_id==HID)|np.isfinite(d[pl])]; h=d[d.source_id==HID].iloc[0]; MK=d.ks_m+5*np.log10(d[pl].clip(lower=.1)/100)-AKf*d.ebv
    good=(d.flag_sp==0)&(d.snr_px_ccd3>30)&(d.ruwe4<1.2)&(d.ebv<.5)&(d[pl]>2)
    # ridge as smooth surface: cubic in Teff, quadratic in FeH, cross term; fit to the densest band (iterated +-0.12 mag about the mode)
    x=(d.teff-5223)/300; y=(d.fe_h+.23)/.3; X=np.column_stack([x**0,x,x**2,x**3,y,y**2,x*y]); k=good.values.copy(); p=np.linalg.lstsq(X[k],MK[k],rcond=None)[0]
    for _ in range(60):
        r=MK.values-X@p; hh,e=np.histogram(r[good],np.arange(-1.2,.8,.02)); m=e[np.argmax(np.convolve(hh,np.ones(5),'same'))]+.01; k=good.values&(abs(r-m)<.12); p=np.linalg.lstsq(X[k],MK[k],rcond=None)[0]
    r=MK.values-X@p; loc=good&(abs(d.teff-h.teff)<100)&(abs(d.fe_h-h.fe_h)<.12); c=np.median(r[loc&(abs(r)<.12)]); return pd.Series(r-c,index=d.index),good,loc
if __name__=='__main__':
    for pl in('p4','parallax','plx3'):
        r,good,loc=resid(d,pl); rh=float(r[d.source_id==HID].iloc[0]); q=r[loc]; print('%-9s host resid %+.3f  local n %d  faint-side sigma %.3f  single tail P(r>=rh-.1) %.3f P(r>=rh) %.3f  n(r>rh+.15,.2,.3,.45)='%(pl,rh,loc.sum(),np.sqrt(np.mean(q[(q>0)&(q<.4)]**2)),np.mean(q>=rh-.1),np.mean(q>=rh)),[int((q>rh+v).sum()) for v in(.15,.2,.3,.45)],[round(max(np.mean(q>rh+v),.5/len(q))/np.mean(q>rh),4) for v in(.15,.2,.3,.45)])

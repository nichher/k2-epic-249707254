"""GALAH dwarfs -> DR4 parallax/bias/NSS (ESA TAP) -> neighbours <2.5" (IRSA Gaia DR3 upload). Resumable."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import subprocess,sys,os,csv,numpy as np,pandas as pd
R=ROOT+'/r2/dl/'; TAP=ROOT+'/external/gaia_dr4_koi/note/code/tap.py'
C="gaiadr3_source_id,teff,e_teff,logg,fe_h,e_fe_h,ebv,phot_g_mean_mag,bp_rp,j_m,h_m,ks_m,ks_msigcom,ruwe,parallax,flag_sp,flag_fe_h,snr_px_ccd3,vsini,rv_comp_1,rv_comp_2,e_rv_comp_2"
parts=[]
for a in range(4850,5600,50):
    f=R+f'g_{a}.csv'
    if not os.path.exists(f): subprocess.run([sys.executable,'-I',ROOT+'/dr4/code/dc.py','https://datacentral.org.au/vo/tap/sync',f"SELECT {C} FROM galah_dr4.mainstartable WHERE teff>={a} AND teff<{a+50} AND fe_h BETWEEN -0.6 AND 0.3 AND logg>3.8 AND parallax>2.0",f],stdout=subprocess.DEVNULL)
    parts.append(pd.read_csv(f))
d=pd.concat(parts).drop_duplicates('gaiadr3_source_id'); d=d[(d.ks_msigcom<.04)&(d.gaiadr3_source_id>0)]; d.to_csv(R+'galah.csv',index=False); print(len(d),flush=True)
import pyvo; from astropy.table import Table
if not os.path.exists(R+'pairs.csv'):
    s=pyvo.dal.TAPService('https://irsa.ipac.caltech.edu/TAP'); P=[];Q=[]; ids=d.gaiadr3_source_id.values
    for i in range(0,len(ids),12000):
        fc=R+f'pc_{i}.csv'
        if os.path.exists(fc): P.append(pd.read_csv(fc)); continue
        t=Table({'sid':ids[i:i+12000].astype('int64')})
        a=s.run_async("SELECT g.source_id,g.ra,g.dec FROM gaia_dr3_source AS g, TAP_UPLOAD.t AS t WHERE g.source_id=t.sid",uploads={'t':t}).to_table()
        b=s.run_async("SELECT t.source_id AS sid,t.ra AS ra0,t.dec AS dec0,n.source_id AS nid,n.ra AS nra,n.dec AS ndec,n.phot_g_mean_mag AS ng,n.parallax AS nplx,n.parallax_error AS nplxe,n.pmra AS npmra,n.pmdec AS npmdec FROM gaia_dr3_source AS n,TAP_UPLOAD.t AS t WHERE CONTAINS(POINT('ICRS',n.ra,n.dec),CIRCLE('ICRS',t.ra,t.dec,0.0007))=1",uploads={'t':a}).to_table().to_pandas()
        P.append(b[b.sid!=b.nid]); P[-1].to_csv(fc,index=False); print('pairs',i,len(P[-1]),flush=True)
    pd.concat(P).to_csv(R+'pairs.csv',index=False)

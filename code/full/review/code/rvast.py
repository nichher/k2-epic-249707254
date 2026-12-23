# Reviewer's own astrometry: CCD-level 5-parameter fit of Gaia DR4 epoch data + injection of companion photocentre orbits.
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np, pandas as pd, json, sys
R=ROOT+'/review/'
def arr(s): return np.array([float(x) if x.strip() not in('NaN','') else np.nan for x in s.strip('()').split(',')])
def barr(s): return np.array([x.strip()=='true' for x in s.strip('()').split(',')])
def load(path):
    d=pd.read_csv(path); T=[];Y=[];E=[];PSI=[];PF=[];TR=[]
    for i,r in d.iterrows():
        t=arr(r.obs_time_tcb); y=arr(r.centroid_pos_al); e=arr(r.centroid_pos_error_al); psi=arr(r.scan_pos_angle); u=barr(r.used_by_agis_al)
        k=u&np.isfinite(y)&np.isfinite(e)&np.isfinite(psi)
        T+=list(t[k]); Y+=list(y[k]); E+=list(e[k]); PSI+=list(psi[k]); PF+=[r.parallax_factor_al]*k.sum(); TR+=[i]*k.sum()
    T=np.array(T)/1e9/86400/365.25+2010.0-2017.5
    return T,np.array(Y),np.array(E),np.radians(PSI),np.array(PF),np.array(TR)
class Fit:
    def __init__(s,path,infl=None):
        s.t,s.y,s.e,s.psi,s.pf,s.tr=load(path); s.sn,s.cs=np.sin(s.psi),np.cos(s.psi)
        s.A=np.column_stack([s.sn,s.cs,s.t*s.sn,s.t*s.cs,s.pf])
        w=s.e; x,*_=np.linalg.lstsq(s.A/w[:,None],s.y/w,rcond=None); r=(s.y-s.A@x)/w; s.chi2_formal=float(r@r); s.x=x; s.n=len(s.y)
        s.red=s.chi2_formal/(s.n-5); s.k=max(1,np.sqrt(s.red)) if infl is None else infl; s.w=s.e*s.k
        s.Q,_=np.linalg.qr(s.A/s.w[:,None]); z=s.y/s.w; s.r=z-s.Q@(s.Q.T@z); s.res_mas=s.y-s.A@x
    def dchi2(s,sig):  # sig (norb,nobs) in mas along scan: chi2 of (data - sig) refitted minus chi2(data)
        M=sig/s.w; M=M-(M@s.Q)@s.Q.T; return np.sum((s.r-M)**2,1)-s.r@s.r
    def extra(s,cols): # dchi2 for adding columns
        C=cols/s.w[:,None]; C=C-s.Q@(s.Q.T@C); q,_=np.linalg.qr(C); return float(np.sum((q.T@s.r)**2))
def kepler(M,e):
    E=M+e*np.sin(M)
    for _ in range(12): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E
if __name__=='__main__':
    F=Fit(ROOT+'/dr4/dl/EPOCH_ASTROMETRY_6254948962674243200.csv')
    ntr=len(np.unique(F.tr)); tm=np.array([F.res_mas[F.tr==i].mean() for i in np.unique(F.tr)]); nn=np.array([(F.tr==i).sum() for i in np.unique(F.tr)])
    em=np.array([np.sqrt(np.mean(F.e[F.tr==i]**2)/ (F.tr==i).sum()) for i in np.unique(F.tr)])
    out=dict(n_ccd=F.n,n_transit=ntr,span=[float(F.t.min()+2017.5),float(F.t.max()+2017.5)],chi2_formal=F.chi2_formal,red=F.red,fit=F.x.tolist(),
        rms_ccd=float(F.res_mas.std()),med_err_ccd=float(np.median(F.e)),rms_transit_mean=float(tm.std()),expected_transit_err=float(np.median(em)),
        chi2_transit_means=float(np.sum((tm/em)**2)),
        dchi2_accel=F.extra(np.column_stack([F.t**2*F.sn,F.t**2*F.cs])),dchi2_accel_jerk=F.extra(np.column_stack([F.t**p*g for p in(2,3) for g in(F.sn,F.cs)])))
    print(json.dumps(out,indent=1)); json.dump(out,open(R+'data/ast_fit.json','w'),indent=1)

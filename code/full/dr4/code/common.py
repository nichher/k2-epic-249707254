"""Shared: load Gaia DR4 epoch astrometry/RV, single-star fit. Reuses load_ast/rvload from gaia_dr4_koi epoch_fit.py."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys, os, json, math, csv, numpy as np
D=ROOT+'/dr4'
_src=open(ROOT+'/external/gaia_dr4_koi/note/code/epoch_fit.py').read().split("for line in open(os.path.join(D, 'ids.txt'))")[0]
_ns={}; _a=sys.argv; sys.argv=['x',TMP+'/_ep']; exec(_src.replace("os.makedirs(O, exist_ok=True)","None"),_ns); sys.argv=_a
load_ast,rvload,kepler=_ns['load_ast'],_ns['rvload'],_ns['kepler']; T0=_ns['T0']
SID='6254948962674243200'
class Star:
    """transit-level AL positions; t in yr from J2017.5; errors get a jitter so the 5-parameter fit has reduced chi2>=1"""
    def __init__(s,path,jit=None):
        t,y,e,psi,pf=load_ast(path); s.t=t/365.25; s.y=y; s.e0=e; s.sn,s.cs,s.pf=np.sin(psi),np.cos(psi),pf
        A=s.A=np.column_stack([s.sn,s.cs,s.t*s.sn,s.t*s.cs,pf]); 
        def c5(j,k=None):
            w=np.hypot(e,j); k=np.ones(len(y),bool) if k is None else k; x,*_=np.linalg.lstsq(A[k]/w[k,None],y[k]/w[k],rcond=None); r=(y-A@x)/w; return float(np.sum(r[k]**2)),r,x
        k=np.ones(len(y),bool)
        c,r,x=c5(0); s.chi2_raw=c; s.n=len(y)
        def J(k):
            if c5(0,k)[0]<=k.sum()-5: return 0.
            lo,hi=0,20
            for _ in range(60):
                m=(lo+hi)/2; lo,hi=(m,hi) if c5(m,k)[0]>k.sum()-5 else (lo,m)
            return hi
        s.j=J(k) if jit is None else jit; s.w=np.hypot(e,s.j); c,s.res,s.x=c5(s.j); s.c5=c
        Q,_=np.linalg.qr(A/s.w[:,None]); s.Q=Q; s.z=y/s.w; s.r=s.z-Q@(Q.T@s.z)
    def accel(s,extra=(2,3)):
        """dchi2 for adding quadratic(+cubic) motion"""
        C=np.column_stack([g for p in extra for g in (s.t**p*s.sn,s.t**p*s.cs)])/s.w[:,None]; C=C-s.Q@(s.Q.T@C); q,_=np.linalg.qr(C); return float(np.sum((q.T@s.r)**2))
    def dchi2(s,dx,dy):
        """dx,dy (mas, E,N) arrays (n_orbit,n_transit): chi2(data-orbit,5p)-chi2(data,5p)"""
        M=(dx*s.sn+dy*s.cs)/s.w; M=M-(M@s.Q)@s.Q.T; return np.sum((s.r-M)**2,1)-s.r@s.r, np.sum(M**2,1)

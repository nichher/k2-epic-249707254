"""load and detrend one light curve (.npz with time t and flux f)"""
import os, warnings, numpy as np
from wotan import flatten
warnings.filterwarnings("ignore")
ROOT=os.environ.get("EPIC_ROOT",".")
def load(e,a):
    z=np.load(f"{ROOT}/external/k2w/lc/{e}_{a}.npz"); t,f=z["t"],z["f"]; ok=np.isfinite(t)&np.isfinite(f); return t[ok],f[ok]
def prep(t,f,P,t0,T14,mask=True):
    # split at gaps, biweight
    kw=dict(window_length=max(0.5,3*T14),method='biweight',break_tolerance=0.5,edge_cutoff=0.0)
    if mask:
        from wotan import transit_mask
        mk=transit_mask(time=t,period=P,duration=1.5*T14,T0=t0)
        fl,tr=flatten(t,f,return_trend=True,**kw)  # placeholder
        # masked: compute trend on unmasked then interpolate
        fm,trm=flatten(t[~mk],f[~mk],return_trend=True,**kw)
        ok=np.isfinite(trm); tr_i=np.interp(t,t[~mk][ok],trm[ok]); fl=f/tr_i
    else: fl=flatten(t,f,**kw)
    ok=np.isfinite(fl); t,fl=t[ok],fl[ok]
    s=1.4826*np.median(np.abs(fl-np.median(fl)))
    k=(fl<1+4*s)&(fl>1-8*s) if False else (fl<1+4*s)
    return t[k],fl[k]

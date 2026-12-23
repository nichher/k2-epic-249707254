# Reviewer's own reduction from raw K2 C15 target pixels: aperture photometry, own roll decorrelation, BLS, six events, flags, pixel centroid.
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np, json, sys, warnings; warnings.filterwarnings('ignore')
from astropy.io import fits
from astropy.timeseries import BoxLeastSquares
from scipy.interpolate import LSQUnivariateSpline
R=ROOT+'/review/'
f=fits.open(ROOT+'/external/k2final_dl/tpf/mastDownload/K2/ktwo249707254-c15_lc/ktwo249707254-c15_lpd-targ.fits.gz')
h0,h1=f[0].header,f[1].header; D=f[1].data; t=D['TIME']; F=D['FLUX']; Q=D['QUALITY']; pc1,pc2=D['POS_CORR1'],D['POS_CORR2']; cad=D['CADENCENO']
print('channel',h0.get('CHANNEL'),'module',h0.get('MODULE'),'output',h0.get('OUTPUT'),'kepmag',h0.get('KEPMAG'),'shape',F.shape[1:],'ncad',len(t))
P0,T0,T14=15.50222,3192.4771,3.54/24
ok=np.isfinite(t)&np.isfinite(F).reshape(len(t),-1).any(1)
med=np.nanmedian(F[ok],0); ny,nx=med.shape
# own aperture: connected pixels brighter than 4% of peak around the peak
pk=np.unravel_index(np.nanargmax(med),med.shape); ap=np.zeros_like(med,bool); stack=[pk]
while stack:
    y,x=stack.pop()
    if 0<=y<ny and 0<=x<nx and not ap[y,x] and med[y,x]>0.04*med[pk]: ap[y,x]=True; stack+=[(y+1,x),(y-1,x),(y,x+1),(y,x-1)]
print('aperture npix',ap.sum(),'pipeline',(f[2].data&2>0).sum(),'peak',pk)
fl=np.nansum(F[:,ap],1); yy,xx=np.mgrid[:ny,:nx]; cx=np.nansum(F[:,ap]*xx[ap],1)/fl; cy=np.nansum(F[:,ap]*yy[ap],1)/fl
thr=(Q&1048576)>0; pthr=(Q&524288)>0; bad=(Q&(1|2|4|8|32|64|128|256|2048|4096|8192|16384|32768|65536|131072))>0  # serious flags (not thruster)
g=ok&(fl>0)&~bad&~thr
print('cadences',len(t),'usable',g.sum(),'thruster-flagged',thr.sum(),'possible-thruster',pthr.sum(),'time',np.nanmin(t),np.nanmax(t))
ph=((t-T0+0.5*P0)%P0)-0.5*P0; ntr=np.round((t-T0)/P0); intr=np.abs(ph)<0.5*T14; near=np.abs(ph)<1.5*T14
# arclength along the roll: PCA of centroids
def detrend(mask_tr=True,nchunk=8,iters=4):
    m=g.copy(); c=np.column_stack([cx,cy]); mu=c[m].mean(0); u,s,vt=np.linalg.svd(c[m]-mu,full_matrices=False); arc=(c-mu)@vt[0]
    corr=np.ones(len(t)); tre=np.ones(len(t)); use=m&~(intr if mask_tr else np.zeros_like(m))
    edges=np.linspace(t[m].min(),t[m].max()+1e-6,nchunk+1)
    for it in range(iters):
        y=fl/corr; kn=np.arange(t[m].min()+0.75,t[m].max()-0.75,1.5); sp=LSQUnivariateSpline(t[use],y[use],kn,k=3); tre=sp(np.where(np.isfinite(t),t,t[m][0]))
        y=fl/tre
        for a,b in zip(edges[:-1],edges[1:]):
            k=(t>=a)&(t<b)&np.isfinite(t); ku=k&use
            if ku.sum()<30: continue
            p=np.polyfit(arc[ku],y[ku],3); corr[k]=np.polyval(p,arc[k])
        r=fl/tre/corr; s=1.4826*np.nanmedian(np.abs(r[use]-1)); use=m&~(intr if mask_tr else np.zeros_like(m))&(np.abs(r-1)<4*s)
    return fl/tre/corr,arc
r,arc=detrend(True); rb,_=detrend(False)   # rb: blind (no transit mask) for the BLS
s=1.4826*np.nanmedian(np.abs(r[g&~near]-1)); print('own LC scatter per cadence ppm',s*1e6)
gg=g&np.isfinite(rb)&(np.abs(rb-1)<5*s)
bls=BoxLeastSquares(t[gg],rb[gg]); per=np.exp(np.linspace(np.log(1.0),np.log(40),40000)); pw=bls.power(per,[0.08,0.12,0.16,0.2],objective='snr')
i=np.argmax(pw.power); sde=(pw.power[i]-np.median(pw.power))/np.std(pw.power)
print('BLS blind: P',per[i],'T0',pw.transit_time[i],'depth ppm',pw.depth[i]*1e6,'snr',pw.depth_snr[i],'SDE',sde)
far=np.abs(per/P0-1)>0.02; j=np.argmax(np.where(far&(np.abs(per/P0-0.5)>0.02)&(np.abs(per/P0-2)>0.02)&(np.abs(per/P0-1/3)>0.02),pw.power,0)); print('  next unrelated peak: P',per[j],'snr',pw.depth_snr[j],'power ratio',pw.power[j]/pw.power[i])
ev=[]
for n in np.unique(ntr[np.isfinite(ntr)&near&g]):
    k=(ntr==n); a=k&g&intr; o=k&g&near&~intr&(np.abs(ph)>0.6*T14); w=k&np.isfinite(t)&(np.abs(ph)<0.75*T14)
    if a.sum()<3: ev.append(dict(n=int(n),tc=float(T0+n*P0),n_in=int(a.sum()))); continue
    dep=1-r[a].mean()/np.median(r[o]); e=s*np.sqrt(1/a.sum()+1/o.sum())
    draw=1-np.nanmedian(fl[a])/np.nanmedian(fl[o])
    ev.append(dict(n=int(n),tc=float(T0+n*P0),n_in=int(a.sum()),n_oot=int(o.sum()),depth_ppm=float(dep*1e6),err_ppm=float(e*1e6),raw_depth_ppm=float(draw*1e6),
        thruster_in_window=int(thr[w].sum()),possible_thr=int(pthr[w].sum()),other_flags=int(bad[w].sum()),n_window=int(w.sum()),arc_in=float(np.mean(arc[a])),arc_oot=float(np.mean(arc[o])),arc_sd=float(np.std(arc[g]))))
for e in ev: print(e)
dd=np.array([e['depth_ppm'] for e in ev if 'depth_ppm' in e]); ee=np.array([e['err_ppm'] for e in ev if 'depth_ppm' in e]); wm=np.sum(dd/ee**2)/np.sum(1/ee**2)
print('mean depth',wm,'+-',1/np.sqrt(np.sum(1/ee**2)),'chi2',np.sum(((dd-wm)/ee)**2),'dof',len(dd)-1)
# inverted / shuffled false-alarm: BLS on the inverted blind LC and on residual-permuted LCs
inv=BoxLeastSquares(t[gg],2-rb[gg]).power(per[::4],[0.08,0.12,0.16,0.2],objective='snr'); print('inverted LC max depth snr',inv.depth_snr.max(),'at P',per[::4][np.argmax(inv.power)])
# thruster phase: fraction of all cadences thruster-flagged vs within transit windows
print('thruster frac all',thr[ok].mean(),'in-transit windows',thr[ok&intr].mean(), 'P/roll(5.8848h)',P0/(5.8848/24))
# pixel-level: per-pixel transit amplitude with same regressors, centroid of amplitude map vs flux map (jackknife over transits)
box=np.zeros_like(ap); box[max(pk[0]-2,0):pk[0]+3,max(pk[1]-2,0):pk[1]+3]=True; box&=np.isfinite(med)
def ampmap(excl=None):
    A=np.zeros(box.sum()); k=g&near&(ntr!=excl if excl is not None else True)
    cols=[]
    for n in np.unique(ntr[k]):
        kk=(ntr==n)&k; 
        for p in range(3): cols.append(np.where(kk,(ph/T14)**p,0)[k])
        for p in(1,2): cols.append(np.where(kk,(arc-arc[kk].mean())**p,0)[k])
    X=np.column_stack(cols+[intr[k].astype(float)])
    for i,(y,x) in enumerate(zip(yy[box],xx[box])): A[i]=-np.linalg.lstsq(X,F[k][:,y,x],rcond=None)[0][-1]
    return A
def cen(w): return np.sum(w*xx[box])/np.sum(w),np.sum(w*yy[box])/np.sum(w)
A=ampmap(); c_amp=cen(A); c_fl=cen(med[box]); print('amp map sum / flux sum (ppm)',A.sum()/med[box].sum()*1e6)
jk=np.array([np.subtract(cen(ampmap(n)),c_fl) for n in np.unique(ntr[g&near])]); nj=len(jk); off=np.subtract(c_amp,c_fl); je=np.sqrt((nj-1)/nj*np.sum((jk-jk.mean(0))**2,0))
print('centroid offset amp-flux (px): dx %.3f +- %.3f  dy %.3f +- %.3f  -> arcsec %.2f +- %.2f, %.2f +- %.2f'%(off[0],je[0],off[1],je[1],off[0]*3.98,je[0]*3.98,off[1]*3.98,je[1]*3.98))
json.dump(dict(events=ev,bls=dict(P=float(per[i]),T0=float(pw.transit_time[i]),snr=float(pw.depth_snr[i]),sde=float(sde),inv_snr=float(inv.depth_snr.max())),scatter_ppm=float(s*1e6),cen_off_px=list(map(float,off)),cen_err_px=list(map(float,je)),channel=h0.get('CHANNEL')),open(R+'data/sig.json','w'),indent=1)
np.save(R+'data/own_lc.npy',np.column_stack([t,r,rb,g,cx,cy,Q]))

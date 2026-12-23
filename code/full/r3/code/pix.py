"""Where on the detector is the signal? (1) image model of the target (3 pixel-integrated Gaussians) for aperture fractions; (2) per-pixel transit amplitudes; (3) dchi2 of a source at every catalogued star, calibrated on 40 null phases."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,json,warnings,pandas as pd; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.special import erf; from scipy.optimize import least_squares
R=ROOT+'/r3/'; P,T0,T14=15.50222,3192.4771,3.54/24
h=fits.open(ROOT+'/external/k2final_dl/tpf/mastDownload/K2/ktwo249707254-c15_lc/ktwo249707254-c15_lpd-targ.fits.gz'); d=h[1].data; Fx=d['FLUX'].astype(float); t=d['TIME']; p1,p2=d['POS_CORR1'],d['POS_CORR2']; bad=(d['QUALITY']&~(524288|1048576|16384|8192))>0; thr=(d['QUALITY']&1048576)>0
ok=np.isfinite(t)&np.isfinite(p1)&np.isfinite(p2)&~bad&~thr; t,Fx,p1,p2=t[ok],Fx[ok],p1[ok],p2[ok]; O=np.nanmedian(Fx,0); good=np.isfinite(O); ny,nx=O.shape; yy,xx=np.mgrid[:ny,:nx]
w=WCS(h[2].header); star=lambda ra,de:np.array(w.all_world2pix([[ra,de]],0)[0]); ap0=(h[2].data&2)>0
g1=lambda x,m,s:.5*(erf((x+.5-m)/(2**.5*s))-erf((x-.5-m)/(2**.5*s)))
def img(q,x0,y0):  # unit total flux; q = widths and shares, with x/y offsets of the 2nd and 3rd part
    s1,r1,s2,r2,s3,r3,f2,f3,a,b,c,e=q; f2,f3=abs(f2),abs(f3); n=1+f2+f3
    G=lambda s,r,X,Y:g1(xx,X,abs(s))*g1(yy,Y,abs(r)); return (G(s1,r1,x0,y0)+f2*G(s2,r2,x0+a,y0+b)+f3*G(s3,r3,x0+c,y0+e))/n
def fit():
    pk=np.nansum(O); r=lambda v:((v[0]*pk*img(v[4:],v[1],v[2])+v[3]-O)/np.sqrt(abs(O)+30+(.02*abs(O))**2))[good]
    return least_squares(r,np.r_[1,4.1,3.45,0,.4,.5,.8,.9,1.6,1.8,.5,.1,0,0,0,0],x_scale=.1,max_nfev=4000)
s=fit(); v=s.x; tot=v[0]*np.nansum(O); print('image fit: total/stamp sum %.3f, centre %.2f %.2f, resid rms/peak %.4f'%(v[0],v[1],v[2],np.sqrt(np.mean((tot*img(v[4:],v[1],v[2])+v[3]-O)[good]**2))/np.nanmax(O)))
print('model width',np.round(v[4:],2)); tx=star(233.735470,-19.134972); off=v[1:3]-tx; print('WCS target',tx,'offset fit-WCS px',off)
def tmpl(x):
    a=np.clip((abs(x)-.42*T14)/(.10*T14),0,1); return 1-a   # trapezoid, unit depth
def amps(t0,only=None):
    num=0;den=0;per=[]
    for n in range(-6,8):
        x=t-t0-n*P; k=abs(x)<.6
        if k.sum()<40 or (abs(x)<.4*T14).sum()<4: continue
        x=x[k]; a,b=p1[k]-p1[k].mean(),p2[k]-p2[k].mean(); X=np.column_stack([x**0,x,x*x,a,b,a*a,a*b,-tmpl(x)]); Y=np.nan_to_num(Fx[k].reshape(k.sum(),-1))
        g=np.ones(k.sum(),bool)
        for _ in range(3): c=np.linalg.lstsq(X[g],Y[g],rcond=None)[0]; r=Y-X@c; tt=r.sum(1); g=abs(tt-np.median(tt[g]))<4*1.4826*np.median(abs(tt[g]-np.median(tt[g])))
        s2=(r[g]**2).sum(0)/(g.sum()-8); va=s2*np.linalg.inv(X[g].T@X[g])[-1,-1]; num=num+c[-1]/va; den=den+1/va; per.append(c[-1])
    return num/den,1/np.sqrt(den),np.array(per)
A,sA,per=amps(T0); use=(good.ravel())&np.isfinite(A)&(sA>0)
null=[]
for ph in np.linspace(.04,.96,47):
    if min(abs(ph),abs(1-ph))<.03: continue
    a,_,pe=amps(T0+ph*P); 
    if len(pe)>=5: null.append(a)
null=np.array(null)[:,use]; print('null phases',len(null)); z=null/sA[use]; infl=np.sqrt(np.mean(z**2,0)); print('null scatter / formal error per pixel: median %.2f max %.2f'%(np.median(infl),infl.max()))
# covariance from nulls, shrunk to its diagonal
n_,m_=null.shape; C=null.T@null/n_; Dg=np.diag(np.diag(C)); lam=.5; Cs=(1-lam)*C+lam*Dg; Ci=np.linalg.inv(Cs); Cid=np.linalg.inv(Dg)
def chi(x0,y0,Ci):
    m=img(v[4:],x0,y0).ravel()[use]; a=max(0,(m@Ci@A[use])/(m@Ci@m)); r=A[use]-a*m; return r@Ci@r,a
grid=np.arange(-1.5,1.51,.05); res={}
for nm,K in(('cov',Ci),('diag',Cid)):
    G=np.array([[chi(v[1]+i,v[2]+j,K)[0] for i in grid] for j in grid]); j,i=np.unravel_index(G.argmin(),G.shape); L=np.exp(-.5*(G-G.min())); L/=L.sum(); mx=(L.sum(0)*grid).sum(); my=(L.sum(1)*grid).sum(); sx=np.sqrt((L.sum(0)*(grid-mx)**2).sum()); sy=np.sqrt((L.sum(1)*(grid-my)**2).sum())
    c0,a0=chi(v[1],v[2],K); flat=np.ones(use.sum()); af=(flat@K@A[use])/(flat@K@flat); rf=A[use]-af; cnone=A[use]@K@A[use]
    res[nm]=dict(offset_px=[mx,my],sigma_px=[sx,sy],chi2_min=G.min(),chi2_target=c0,npix=int(use.sum()),chi2_flat=float(rf@K@rf),chi2_nosignal=float(cnone),depth_ppm=a0/tot*1e6)
print(json.dumps(res,indent=1,default=float))
# neighbours
S=pd.read_csv(ROOT+'/external/k2final_dl/gaia/249707254_dr4_cone.csv',comment='#'); S['dx']=(S.ra-233.735470)*np.cos(np.radians(19.135))*3600; S['dy']=(S.dec+19.134972)*3600; S['sep']=np.hypot(S.dx,S.dy); S=S[S.sep>1].sort_values('sep')[['source_id','ra','dec','sep','phot_g_mean_mag']]; S['src']='Gaia'
p=pd.read_csv(R+'dl/ps1_stack.csv'); r,de='raStack','decStack'
if r not in p: r,de='raMean','decMean'
p['sep']=np.hypot((p[r]-233.735470)*np.cos(np.radians(19.135)),p[de]+19.134972)*3600; p=p[(p.nStackDetections>=2)&(p.sep>1)]
for q in p.itertuples():
    ra,dec=getattr(q,r),getattr(q,de)
    if np.min(np.hypot((S.ra-ra)*np.cos(.334),S.dec-dec)*3600)>1.2: m=q.rPSFMag if q.rPSFMag>0 else q.iPSFMag+.5; S.loc[len(S)+1000]=[0,ra,dec,q.sep,m,'PS1']
hk=fits.open(R+'dl/k2sff.fits'); he=fits.open(R+'dl/everest.fits'); APS=dict(pipeline=ap0,K2SFF=hk['PRF_APER_TBL'].data[1]>0,EVEREST=he['APERTURE MASK'].data>0,all_stamp=good)
T=img(v[4:],v[1],v[2]); rows=[]
for q in S.itertuples():
    x,y=star(q.ra,q.dec)+off; m=img(v[4:],x,y); f=10**(-.4*(q.phot_g_mean_mag-13.888)); o=dict(src=q.src,id=str(q.source_id),sep=q.sep,G=q.phot_g_mean_mag,x=x,y=y,fluxratio=f)
    for k,a in APS.items(): o['X_'+k]=f*m[a].sum()/T[a].sum()
    for nm,K in(('cov',Ci),('diag',Cid)): c,am=chi(x,y,K); o['dchi2_'+nm]=c-res[nm]['chi2_target']; o['need_'+nm]=am/(tot*f)
    rows.append(o)
Q=pd.DataFrame(rows).sort_values('sep'); Q.to_csv(R+'out/neigh.csv',index=False); print({k:int(a.sum()) for k,a in APS.items()}); print(Q.drop(columns='id').round(5).head(24).to_string())
json.dump(dict(res=res,infl=float(np.median(infl)),nnull=len(null),ap={k:int(a.sum()) for k,a in APS.items()},apfrac={k:float(T[a].sum()) for k,a in APS.items()}),open(R+'out/pix.json','w'),indent=1,default=float)
np.savez(R+'out/pix.npz',v=v,A=A,sA=sA,use=use,Cs=Cs,off=off,tot=tot,O=O)

"""luminosity test: M_Ks (and M_G) residual of the host against GALAH dwarfs of the same Teff,[Fe/H]"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import csv,numpy as np,json
D=ROOT+'/dr4'
R=list(csv.DictReader(open(D+'/dl/galah_cmp.csv'))); g=lambda c:np.array([float(r[c]) if r[c] not in('','nan') else np.nan for r in R])
sid=np.array([r['gaiadr3_source_id'] for r in R]); T,F,plx,ru,ebv=g('teff'),g('fe_h'),g('parallax'),g('ruwe'),g('ebv'); K,G=g('ks_m'),g('phot_g_mean_mag'); L=g('logg')
h=sid=='6254948962674243200'; plx=np.where(h,2.6445,plx)
MK=K+5*np.log10(plx/100)-0.31*ebv*1.0; MG=G+5*np.log10(plx/100)-2.7*ebv
ok=(g('flag_sp')==0)&(g('snr_px_ccd3')>40)&(g('ks_msigcom')<.035)&np.isfinite(MK+MG)&(plx>2.)&(abs(T-T[h][0])<120)&(abs(F-F[h][0])<.15)&(~h)
out={}
for nm,M in(('MKs',MK),('MG',MG)):
  for lab,cut in(('ruwe<1.2',ru<1.2),('all',ru<99)):
    m=ok&cut; X=np.column_stack([np.ones(m.sum()),(T[m]-T[h])/100,(F[m]-F[h])/.1]); y=M[m]
    # locus = ridge of single stars: iterative asymmetric clip
    k=np.ones(m.sum(),bool)
    for _ in range(30):
        p=np.linalg.lstsq(X[k],y[k],rcond=None)[0]; r=y-X@p; r-=0; s=1.4826*np.median(abs(r[k]-np.median(r[k]))); k=(r>-2.0*s)&(r<2.5*s)
    r=y-X@p; faint=r[r>0]; sig=np.sqrt(np.mean(faint[faint<.5]**2)); rh=float((M[h]-p[0])[0])
    out[nm+' '+lab]=dict(n=int(m.sum()),locus=float(p[0]),slopeT=p[1],slopeF=p[2],sigma_faint=float(sig),host_M=float(M[h][0]),host_resid=rh,frac_brighter_than_host=float(np.mean(r<rh)),pct=np.percentile(r,[.3,1,5,16,50,84,95]).round(3).tolist())
    print(nm,lab,json.dumps(out[nm+' '+lab],default=float))
    if nm=='MKs' and lab=='ruwe<1.2': np.save(D+'/out/cmd_resid.npy',r); print(np.histogram(r,np.arange(-1.1,.7,.1)))
json.dump(out,open(D+'/out/cmd.json','w'),default=float,indent=1)

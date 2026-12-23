import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import glob,numpy as np
from astropy.io import fits
T0,P=2458025.4771,15.50222; tc=T0+179*P
for f in sorted(glob.glob(ROOT+'/external/k2final_dl/tess/249707254/**/*.fits*',recursive=True)):
    h=fits.open(f); d=h[1].data; print(f.split('/')[-1],d.names,h[1].header.get('BJDREFI')); t=np.asarray(d['TIME'],float)+h[1].header.get('BJDREFI',2457000)
    qn=[n for n in d.names if 'QUAL' in n.upper()]; 
    for q in qn:
        Q=np.asarray(d[q]).astype(np.int64); w=abs(t-tc)<.37; u,c=np.unique(Q[w],return_counts=True); print('  ',q,'in +-2sig window:',dict(zip(u.tolist(),c.tolist())),'unflagged overall %.2f'%np.mean(Q==0)); 
        good=Q==0; g=np.sort(t[good&np.isfinite(t)]); j=np.where(np.diff(g)>.2)[0]; print('   unflagged spans',[round(g[0],2)]+[(round(g[i],2),round(g[i+1],2)) for i in j]+[round(g[-1],2)])
    for y in[n for n in d.names if n.upper() in('SAP_FLUX','KSPSAP_FLUX','DET_FLUX','FLUX','SYS_RM_FLUX')]:
        v=np.asarray(d[y],float); v=v/np.nanmedian(v)
        for off in np.arange(-.36,.37,.12):
            k=abs(t-tc-off)<.06; print('   ',y,'off %.2f d n %d med %.4f sd %.4f'%(off,np.isfinite(v[k]).sum(),np.nanmedian(v[k]) if k.any() else np.nan,np.nanstd(v[k]) if k.any() else np.nan))

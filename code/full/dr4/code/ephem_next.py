import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,glob,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.time import Time; import astropy.units as u
from astropy.coordinates import SkyCoord,EarthLocation,AltAz,get_sun
T0,P=2454833+3192.4771,15.50222; sT,sP=.0016,.00085
for f in glob.glob(ROOT+'/external/k2final_dl/tess/249707254/**/*.fits*',recursive=True):
    try:
        d=fits.open(f)[1].data; n=[c for c in d.names if c in('SAP_FLUX','DET_FLUX','KSPSAP_FLUX','FLUX')]; t=np.array(d['TIME'],float)
        for c in n:
            y=np.array(d[c],float); q=np.array(d['QUALITY']) if 'QUALITY' in d.names else 0*t; k=np.isfinite(t+y)&(q==0); T,Y=t[k],y[k]; Y=Y/np.median(Y)
            b=np.floor(T/.1475); m=np.array([Y[b==z].mean() for z in np.unique(b) if (b==z).sum()>15]); df=np.diff(m); print(f[-60:],c,'n',k.sum(),'3.54h-box noise ppm %.0f'%(1e6*1.4826*np.median(abs(df-np.median(df)))/2**.5),'span',T.min(),T.max())
    except Exception as e: print(f[-50:],repr(e)[:80])
s=SkyCoord(233.735488,-19.134976,unit='deg'); sites={n:EarthLocation(lat=a*u.deg,lon=o*u.deg,height=h*u.m) for n,a,o,h in(('Chile',-30.24,-70.74,2700),('Hawaii',19.8,-155.5,4200),('Australia',-31.3,149.1,1100),('SAfrica',-32.4,20.8,1800),('Canaries',28.8,-17.9,2300))}
n0=int(np.ceil((2461396.5-T0)/P))
for n in range(n0,n0+17):
    t=T0+n*P; e=np.hypot(sT,n*sP); T=Time(t,format='jd'); o=[]
    for k,l in sites.items():
        a=AltAz(obstime=T,location=l)
        if s.transform_to(a).alt.deg>30 and get_sun(T).transform_to(a).alt.deg<-12: o.append(k)
    print(n,T.iso[:16],'+-%.1f h'%(24*e),'sun sep %.0f'%get_sun(T).separation(s).deg,o)

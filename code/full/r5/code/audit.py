import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,json,csv,sys; sys.dont_write_bytecode=True; sys.path.insert(0,ROOT+'/dr4/code'); from common import *
W=ROOT+'/'
print('A radius'); Re=109.076
for l in('K2SFF','EVEREST'):
    c=np.load(W+f'data/chain_{l}_rhop.npy'); print(l,c.shape); k=c[:,2]; print('  k %.5f +- %.5f; Rp with R 0.76+-0.03: %.3f +- %.3f'%(k.mean(),k.std(),k.mean()*.76*Re,np.hypot(k.std()*.76,k.mean()*.03)*Re))
ks=[np.load(W+f'data/chain_{l}_rhop.npy')[:,2] for l in('K2SFF','EVEREST')]; km=np.mean([k.mean() for k in ks]); sk=max(k.std() for k in ks); sy=abs(ks[0].mean()-ks[1].mean())/2; print('  average k %.5f, stat %.5f, half difference %.5f -> Rp %.3f +- %.3f'%(km,sk,sy,km*.76*Re,np.sqrt((sk*.76)**2+(sy*.76)**2+(km*.03)**2)*Re))
for n,k,s in(('refit K2SFF',.03111,.0008),('refit EVEREST',.03092,.0006)): print('  ',n,'%.3f +- %.3f'%(k*.76*Re,np.hypot(s*.76,k*.03)*Re))
print('D astrometry'); f=D+f'/dl/EPOCH_ASTROMETRY_{SID}.csv'; R=list(csv.DictReader(open(f))); s=Star(f); s0=Star(f,jit=0.); r=s0.res*s0.w
print('  rows',len(R),'used in fit',s0.n,'blended/multipeak rows',sum(x['blended']=='true' or x['multipeak']=='true' for x in R),'years %.3f to %.3f span %.2f'%(2017.5+s0.t.min(),2017.5+s0.t.max(),np.ptp(s0.t)),'chi2 %.2f dof %d red %.3f jitter %.4f plx %.4f'%(s0.chi2_raw,s0.n-5,s0.chi2_raw/(s0.n-5),s.j,s0.x[4]),'rms %.4f weighted rms %.4f'%(r.std(),np.sqrt(np.sum((r/s0.w)**2)/np.sum(1/s0.w**2))),'accel 2 par %.2f, accel+jerk %.2f'%(s0.accel((2,)),s0.accel()),'CCD used',sum(sum(v.strip()=='true' for v in x['used_by_agis_al'].strip('()').split(',')) for x in R))
print('E transits'); P,sP,T0,sT=15.50222,.00085,2458025.4771,.0016
from astropy.time import Time; from astropy.coordinates import SkyCoord,EarthLocation; import astropy.units as u
from astropy.utils import iers; iers.conf.auto_download=False; iers.conf.iers_degraded_accuracy='ignore'
sc=SkyCoord(233.735470*u.deg,-19.134972*u.deg); loc=EarthLocation.from_geodetic(0,0,0)
for n in range(int((Time('2027-03-10').jd-T0)/P)+1,int((Time('2027-07-01').jd-T0)/P)+1):
    bj=T0+n*P; t=Time(bj,format='jd',scale='tdb',location=loc); lt=t.light_travel_time(sc).to(u.min).value; print('  n',n,Time(bj,format='jd',scale='tdb').utc.iso[:16],'sigma %.2f h'%(24*np.hypot(sT,n*sP)),'BJD-JD %.1f min -> geocentric UTC %s'%(lt,Time(bj-lt/1440,format='jd',scale='tdb').utc.iso[:16]))
c=np.load(W+'data/chain_K2SFF_rhop.npy'); print('  chain cov(T0,P) corr %.3f sd P %.5f T0 %.5f'%(np.corrcoef(c[:,0],c[:,1])[0,1],c[:,1].std(),c[:,0].std()),'median T0',np.median(c[:,0])+2454833)
print('F RV')
for m in(5,10): K=28.4329*(m*5.9722e24/1.89813e27)*(.84+m*3.003e-6)**(-2/3)*(P/365.25)**(-1/3); a=(.84*(P/365.25)**2)**(1/3); print('  %d Me K %.2f m/s (M 0.78: %.2f, 0.90: %.2f)'%(m,K,K*(.84/.78)**(2/3),K*(.84/.9)**(2/3)),'inc for b=.33: %.2f deg'%np.degrees(np.arccos(.33/(a*215.03/.76))))
a=(.84*(P/365.25)**2)**(1/3); L=(.76**2)*(5210/5772)**4; print('  a %.4f AU insolation %.1f Teq(A=0) %.0f (A=.3) %.0f'%(a,L/a**2,278.5*(L/a**2)**.25,278.5*(L/a**2)**.25*.7**.25))

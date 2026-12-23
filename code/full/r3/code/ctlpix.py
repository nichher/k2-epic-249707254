"""Control stars: same position measurement, with the same signal injected at the same transit times, on isolated module-13 C15 targets of similar magnitude. Also at two other phases."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,pandas as pd,subprocess,os,sys,json,re
R=ROOT+'/r3/'; f=pd.read_csv(R+'../r2/out/fold.csv',header=None,usecols=range(9),names=['epic','ch','col','row','mag','n','scat','dep','sn']); c=pd.read_csv(R+'../r2/dl/c15_ch.csv')[['epic','ra','dec']]; f=f.merge(c,on='epic'); f=f[(f.epic!=249707254)&(abs(f.mag-13.86)<.45)&(f.scat<330)&(abs(f.sn)<4)]; f['o']=abs(f.mag-13.86)+.3*(f.ch!=42); f=f.sort_values('o')
print('candidates',len(f)); src=open(R+'code/pix.py').read().split('# neighbours')[0]
src=src[:src.index('null=[]')]; src=src.replace("tx=star(233.735470,-19.134972); off=v[1:3]-tx;","tx=v[1:3]; off=0;"); OUT=R+'out/ctlpix.csv'; done=set(pd.read_csv(OUT,header=None)[0]) if os.path.exists(OUT) else set(); TPF=ROOT+"/external/k2final_dl/tpf/mastDownload/K2/ktwo249707254-c15_lc/ktwo249707254-c15_lpd-targ.fits.gz"
from scipy.optimize import minimize
n=len(set(done))
for r in f.itertuples():
    if n>=45: break
    if r.epic in done: continue
    e=str(int(r.epic)); p=R+f'dl/tpf_{e}.fits.gz'; u=f'https://archive.stsci.edu/missions/k2/target_pixel_files/c15/{e[:4]}00000/{e[4:6]}000/ktwo{e}-c15_lpd-targ.fits.gz'
    q=f'http://gaia/'  # isolation judged from the image itself: second peak in the stamp
    if subprocess.run(['curl','-sf','-m','120',u,'-o',p]).returncode: continue
    try:
        ns={}; code=src.replace(TPF,p).replace("np.r_[1,4.1,3.45,0","np.r_[1,PX,PY,0").replace("def fit():","PY,PX=np.unravel_index(np.nanargmax(np.where(good,O,-1)),O.shape)\ndef fit():")
        import io,contextlib
        with contextlib.redirect_stdout(io.StringIO()): exec(compile(code,'pix','exec'),ns)
        v,O,use,A,sA,amps,img,good,tot=[ns[k] for k in('v','O','use','A','sA','amps','img','good','tot')]; T0,P=ns['T0'],ns['P']
        res=(tot*img(v[4:],v[1],v[2])+v[3]-O); bad=np.nanmax(abs(res))/np.nanmax(O)
        if bad>.02: print(e,'not isolated / poor image fit %.3f'%bad,flush=True); os.remove(p); continue
        F0=ns['Fx'].copy(); t=ns['t']
        for ph in(0.,.21,.37,.55,.73,.88):
            x=((t-T0-ph*P+.5*P)%P)-.5*P; ns['Fx']=F0*(1-1.2e-3*ns['tmpl'](x))[:,None,None]; exec('Fx=Fx',ns); a,s,per=amps(T0+ph*P)
            if len(per)<5: continue
            w=1/s[use]**2; ff=lambda q:(lambda m:(lambda b:float(np.sum(w*(a[use]-b*m)**2)))(max(0,np.sum(w*m*a[use])/np.sum(w*m*m))))(img(v[4:],v[1]+q[0],v[2]+q[1]).ravel()[use]); z=minimize(ff,[0,0],method='Nelder-Mead',options=dict(xatol=.003,fatol=.01,initial_simplex=[[-.1,-.1],[.15,0],[0,.15]])).x
            open(OUT,'a').write(f'{e},{r.mag},{r.ch},{ph},{z[0]:.4f},{z[1]:.4f},{bad:.4f},{len(per)}\n')
        n+=1; print(n,e,r.mag,'ok',flush=True)
    except Exception as ex: print(e,'ERR',repr(ex)[:100],flush=True)
    if os.path.exists(p): os.remove(p)
print('done',n)

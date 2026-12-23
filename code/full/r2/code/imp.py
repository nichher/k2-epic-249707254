"""Importance-sampled TTP/PTP/STP evidence. Transforms the uniform draws fed to TRICERATOPS' own prior samplers; exact weights."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import re
s=open(ROOT+'/dr4/code/capture.py').read().split('for sd, c in todo:')[0].replace('/dr4/out/cap.json','/r2/out/imp.json')
s=s.replace("todo = [","todo0 = [").replace("if not todo:\n    print('all done'); sys.exit()","")
exec(compile(s,'cap','exec'))
import inspect
args={}
class Stop(Exception): pass
import triceratops.triceratops as trm
o1=trm.lnZ_TTP; o2=trm.lnZ_STP; o3=trm.lnZ_PTP
def mk(n,real):
    def f(*a,**k): args[n]=(a,k); return real(*a[:N_I[n]],20000,*a[N_I[n]+1:],**k)
    return f
N_I={'TTP':8,'PTP':11,'STP':11}
trm.lnZ_TTP,trm.lnZ_PTP,trm.lnZ_STP=mk('TTP',o1),mk('PTP',o3),mk('STP',o2)
def boom(*a,**k): raise Stop
trm.lnZ_SEB=boom
np.random.seed(1)
try: T.calc_probs(time=bt,flux_0=bf,flux_err_0=err,P_orb=P,N=20000,contrast_curve_file=CC,filt='Vis',verbose=0,exptime=29.4244/1440,dilution_corrected=False)
except Stop: pass
print({k:len(v[0]) for k,v in args.items()},flush=True)
# proposals
LW={}
def mix(x,lo,hi,p,key):
    """x~U(0,1) -> mixture p*U(lo,hi)+(1-p)*U(0,1); log weight stored"""
    n=len(x); a=np.random.rand(n)<p; y=np.where(a,lo+(hi-lo)*x,x); d=(1-p)+p*((y>=lo)&(y<=hi))/(hi-lo); LW[key]=-np.log(d); return y
_inc,_rp,_e=ml.sample_inc,ml.sample_rp,ml.sample_ecc
def inc_(x,*a,**k): return _inc(mix(x,.93,1.,.9,'inc'),*a,**k)
def rp_(x,M,fl):
    M=np.asarray(M); lo,hi=RP; g=np.linspace(0,1,4001); y=x.copy()
    out=np.zeros(len(x)); lw=np.zeros(len(x))
    for m in(M>.45,M<=.45):
        if not m.any(): continue
        r=_rp(g.copy(),np.full(len(g),.9 if M[m][0]>.45 else .3),fl); a,b=np.interp([lo,hi],r,g); yy=mix(x[m],a,b,.9,'t'); lw[m]=LW.pop('t'); out[m]=_rp(yy.copy(),M[m],fl)
    LW['rp']=lw; return out
ml.sample_inc,ml.sample_rp=inc_,rp_
CAP={}
def l2(x,*a,**k): CAP['x']=x.copy(); return _l(x,*a,**k)
ml._log_mean_exp=l2
def q2(x,M):
    lo,hi=(np.interp(.55,_qg(M),G0),1.) if QM else (0.,1.); return_=_q(mix(x,lo,hi,.7 if QM else 0,'q'),M).copy(); ST['q']=return_; return return_.copy()
G0=np.linspace(0,1,2001); _qg=lambda M:_q(G0.copy(),M)
ml.sample_q_companion=q2
NI=int(float(os.environ.get('NIMP','60000')))
for sd in range(1,int(os.environ.get('NSI','24'))+1):
    fo=f'{W}/r2/out/imp_{sd}.npz'
    if os.path.exists(fo): continue
    np.random.seed(1000+sd); t1=time.time(); r={}
    for n,fn,rr,qm in(('TTP',o1,(1.8,3.4),0),('PTP',o3,(1.8,4.2),0),('STP',o2,(2.2,9.),1)):
        RP=rr; QM=qm; LW.clear(); ST.pop('cap',None); ST['q']=np.zeros(NI); ST['seps']=np.zeros(NI)
        a,k=args[n]; i=N_I[n]; 
        with contextlib.redirect_stdout(io.StringIO()): fn(*a[:i],NI,*a[i+1:],**k)
        x=CAP['x']; lw=sum(LW.values()); m=np.isfinite(x)&(x>np.max(x)-30)
        r.update({f'{n}_lnL':x[m],f'{n}_lw':lw[m],f'{n}_q':ST['q'][m],f'{n}_seps':ST['seps'][m],f'{n}_N':NI}); w=np.exp(x+lw-np.nanmax(x)); w=np.nan_to_num(w); print(sd,n,'lnZ',round(float(np.log(w.sum()/NI)+np.nanmax(x)),3),'ESS',round(w.sum()**2/(w**2).sum()),round(time.time()-t1),flush=True)
    np.savez(fo+'.tmp.npz',**r); os.replace(fo+'.tmp.npz',fo)

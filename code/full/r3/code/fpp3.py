import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import json,glob,numpy as np,sys,os,pandas as pd
R=ROOT+'/r3/'; sys.path.insert(0,ROOT+''); 
from triceratops.priors import lnprior_bound_TP
S_=json.load(open(ROOT+'/dr4/out/capS.json')); g=lambda n:np.mean([np.exp(S_[f'CC_dssi_{s}']['lnZ'][S_[f'CC_dssi_{s}']['scen'].index(n)]) for s in range(1,5)]); tp_=g('TP'); DTP_=g('DTP')/tp_; OTH=sum(np.nan_to_num(np.mean([np.exp(S_[f'CC_dssi_{s}']['lnZ'][i] or -1e3) for s in range(1,5)])) for i,n in enumerate(S_['CC_dssi_1']['scen']) if n not in('TP','PTP','STP','DTP'))/tp_
LZ=np.load(R+'out/lam.npz'); lam=lambda k:(lambda q:np.interp(q,LZ['qg'],LZ[k]))
one=lambda q:np.ones_like(q)
def load(c): 
    F=sorted(glob.glob(R+f'out/imp_{c}_*.npz')); return [np.load(f) for f in F if 'tmp' not in f]
C={c:load(c) for c in('adopt','ever','tic','Mlo','Mhi','Rlo','Rhi','err15')}
def surv(tag,use=(0,1,2)):
    d=np.load(R+f'out/surv_{tag}.npz'); k=d['keep']; m=np.zeros(k.shape[:2],bool)
    for j in use: m|=k[:,:,j]
    fr=(~m).mean(1)*float(d['tot']); return lambda q:np.interp(q,d['qs'],fr)
def comb(c,p,full=False,wt=None):
    L=C[c]; N=int(L[0]['STP_N']); z=lambda x,n,f:np.sum(np.nan_to_num(np.exp(x[n+'_lnL']+x[n+'_lw']))*(f(x[n+'_q']) if n!='TTP' else 1))/N
    T=np.array([z(x,'TTP',None) for x in L]); 
    if wt is None: P=np.array([z(x,'PTP',p) for x in L]); S=np.array([z(x,'STP',p) for x in L])
    else: f=lambda x,n:np.sum(np.nan_to_num(np.exp(x[n+'_lnL']+x[n+'_lw']))*wt(x[n+'_q'],x[n+'_seps']))/N; P=np.array([f(x,'PTP') for x in L]); S=np.array([f(x,'STP') for x in L])
    h=lambda i:(lambda t,a,b:((b+OTH*t)/(t*(1+DTP_+OTH)+a+b),t/(t*(1+DTP_+OTH)+a+b),a/(t*(1+DTP_+OTH)+a+b)))(T[i].mean(),P[i].mean(),S[i].mean()); A=np.arange(len(L)); m=h(A); jk=np.array([h(np.delete(A,i))[0] for i in A]) if len(L)>1 else np.array([m[0]])
    per=[h(np.array([i]))[0] for i in A]; return m[0],np.sqrt((len(A)-1)/len(A)*np.sum((jk-jk.mean())**2)),m[1],m[2],min(per),max(per)
if __name__=='__main__':
    print({c:len(v) for c,v in C.items()},'DTP/TP %.2e other/TP %.2e'%(DTP_,OTH)); out={}
    def sh(l,c,p,wt=None):
        if not C[c]: print(l,'MISSING'); return
        r=comb(c,p,wt=wt); out[l]=r; print('%-52s FPP %.4f%% +- %.4f  TP %.4f PTP %.4f | seeds %.3f-%.3f%%'%(l,100*r[0],100*r[1],r[2],r[3],100*r[4],100*r[5]))
    s=surv('main'); x=lambda t,l='adopted',use=(0,1,2):(lambda q:surv(t,use)(q)*lam(l)(q)); tw=lambda f:(lambda q:f(q)*np.where(q>.95,3,1))
    tri=lambda q,sp:np.minimum(1,np.exp(lnprior_bound_TP(.84,2.704,sp)))
    sh('IMG stock TRICERATOPS weight','adopt',None,wt=tri); sh('IMG orbit simulation','adopt',surv('main',(2,))); sh('IMG+AST','adopt',s); sh('ADOPTED','adopt',x('main'))
    if '-q' in sys.argv: sys.exit()
    sh('A EVEREST','ever',x('main')); sh('B star TIC','tic',x('tic')); sh('B M-','Mlo',x('M078')); sh('B M+','Mhi',x('M090')); sh('B R-','Rlo',x('main')); sh('B R+','Rhi',x('main'))
    sh('C Gaia errors x2','adopt',x('x2')); sh('D P 100-2500 d','adopt',x('lo2')); sh('E twins x3','adopt',tw(x('main'))); sh('F circular','adopt',x('circ')); sh('F thermal','adopt',x('thermal')); sh('G TRICERATOPS photocentre','adopt',x('tri')); sh('seed2 orbits','adopt',x('seed2'))
    for k,l in(('H shift -0.04','shift-0.04'),('H shift +0.04','shift+0.04'),('I UL95','UL95'),('I bw .03','bw03'),('I bw .10','bw10'),('I no logg cut','nologg'),('I orbits only','orbits'),('I pass/fail UL','passfail'),('J colour sequence','colour sequence'),('info clean RUWE','clean RUWE<1.4')): sh(k,'adopt',x('main',l))
    sh('K no imaging','adopt',x('main',use=(0,1))); sh('K no astrometry','adopt',x('main',use=(2,))); sh('K no luminosity','adopt',s); sh('L err x1.5','err15',x('main'))
    sh('EVEREST no luminosity','ever',s); sh('EVEREST imaging only','ever',surv('main',(2,))); sh('TIC star imaging only','tic',surv('tic',(2,))); sh('TIC star stock weight','tic',None,wt=lambda q,sp:np.minimum(1,np.exp(lnprior_bound_TP(.90,2.70718,sp)))); sh('TIC star no luminosity','tic',surv('tic'))
    sh('STRESS dark','adopt',x('main','dark')); sh('STRESS dark+err x2+twins x3','adopt',tw(x('x2','dark'))); sh('STRESS no lum + twins x3','adopt',tw(s)); sh('STRESS no lum + err x2','adopt',surv('x2')); sh('STRESS EVEREST dark+err x2+twins x3','ever',tw(x('x2','dark')))
    # product instead of joint survival, and luminosity only on STP: size of the errors the referee worried about
    a,b=surv('main',(0,1)),surv('main',(2,)); tot=float(np.load(R+'out/surv_main.npz')['tot']); sh('info product of marginals, no lum','adopt',lambda q:a(q)*b(q)/tot)
    json.dump(out,open(R+'out/fpp3.json','w'),indent=1)

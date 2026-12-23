"""code-2 luminosity ratio with its own estimator for every variation; q-provenance tests"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys,io,contextlib,json,importlib.util; import numpy as np
import pandas as pd
_t=pd.DataFrame.to_csv; pd.DataFrame.to_csv=lambda self,p=None,*a,**k:(_t(self,p,*a,**k) if p is None or '/r4/' in str(p) else None)   # importing r2 code must not rewrite r2/r3 files
def modload(n,p):
    m=importlib.util.module_from_spec(s:=importlib.util.spec_from_file_location(n,p)); sys.modules[n]=m; s.loader.exec_module(m); return m
sys.path.append(ROOT+'/r2/code')
with contextlib.redirect_stdout(io.StringIO()): L3=modload('lum3',ROOT+'/r3/code/lum3.py')
import numpy as np,glob
from scipy.stats import beta
R3=ROOT+'/r3/'; R4=ROOT+'/r4/'
d,P,HID=L3.d,L3.P,L3.HID; r=d.r; loc=L3.B.loc; rh=float(r[d.source_id==HID].iloc[0]); rs=r[loc].dropna().values
U=L3.controls(); print('types',U.groupby('t').size().to_dict()); 
hi=U[U.q>.6]; print('q>0.6 by type',hi.groupby('t').size().to_dict(),'scatter of delta by type',{t:round(float(np.subtract(*np.percentile(g.delta,[84,16]))/2),3) for t,g in U.groupby('t')},'median',U.groupby('t').delta.median().round(3).to_dict())
S=pd.read_csv(R3+'out/surv2_main.csv'); qc=(np.arange(200)+.5)/200; dKc=lambda q:np.interp(q,S.q,S.dK_excess)
def lam2(U,rh_=rh,rs_=rs,h=.1,w0=.15,ul=False,extra=0.,rng=None):
    o=[];N=[]
    dl=U.delta.values
    for q in qc:
        w=abs(U.q.values-max(q,.55))<w0; n=((abs(dl-(rh_+dKc(q)))<h)&w).sum(); m=w.sum(); f=(n+1)/(m+1) if not ul else beta.ppf(.95,n+1,m-n) ; o.append(f/np.mean(abs(rs_-rh_)<h)); N.append(n)
    return np.minimum(o,1.5),np.array(N)
F=[json.load(open(f)) for f in glob.glob(R3+'out/ev/K2SFF_0.84_0.76_*.json')]
def fpp2(L_,sv=S,tw=1.):
    W=np.interp(qc,sv.q,sv.s_both*sv.rate)*L_*tw; v=np.array([[1.]+[np.exp(f[i]['lnZ']-f[0]['lnZ'])*np.sum(np.array(f[i]['qhist'])*W) for i in(1,2)] for f in F]).mean(0); return 100*v[2]/(v[0]*1.00093+v[1]+v[2])
sys.argv=['x']; F3=modload('fpp3',R3+'code/fpp3.py')
s1=F3.surv('main'); K={}
def fpp1(LL,qg): return 100*F3.comb('adopt',lambda q:s1(q)*np.interp(q,qg,LL))[0]
out={}
def go(n,U_,rh_=rh,rs_=rs,k1={},k2={},sv1=True):
    qg,a=L3.lam(U_,rh_,rs_,**k1); b,N=lam2(U_,rh_,rs_,**k2); f1,f2=fpp1(a,qg),fpp2(b); out[n]=[f1,f2]; K[n]=b
    k=[np.argmin(abs(qc-x)) for x in(.6,.8,.95)]; print('%-26s n %4d code1 %.4f  code2 %.4f | L1 %s L2 %s counts %s'%(n,len(U_),f1,f2,np.round(np.interp([.6,.8,.95],qg,a),4),np.round(b[k],4),N[k]),flush=True)
go('adopted',U); go('shift -0.04',U,rh_=rh-.04); go('shift +0.04',U,rh_=rh+.04)
go('narrow window',U,k1=dict(bw=.03),k2=dict(h=.06)); go('wide window',U,k1=dict(bw=.10),k2=dict(h=.15))
go('no gravity cut',L3.controls(logg=False)); go('orbits+sb2 only',L3.controls('orbits')); go('pairs only',L3.controls('pairs')); go('dark',L3.controls('dark')); go('clean RUWE',U[U.ruwe3<1.4])
b,N=lam2(U,ul=True); print('UL95 code2 %.4f'%fpp2(b)); out['UL95']=[fpp1(np.load(R3+'out/lam.npz')['UL95'],np.load(R3+'out/lam.npz')['qg']),fpp2(b)]; K['UL95']=b
rc,lc=L3.colour_resid(); rhc=float(rc[d.source_id==HID].iloc[0]); rsc=rc[lc].dropna().values; go('colour sequence',L3.controls(rcol=rc),rh_=rhc,rs_=rsc)
cut=rh-.1; ps=np.mean(rs>=cut); pf=np.ones(200)
for a,z in((.6,1.01),(.4,.6)): u=U[(U.q>a)&(U.q<=z)]; k=int((u.res>=cut).sum()); pf[(qc>a)&(qc<=z)]=beta.ppf(.95,k+1,len(u)-k)/ps
out['pass/fail']=[34.8e-3,fpp2(pf)]; print('pass/fail code2 %.4f'%fpp2(pf))
# q provenance: companion luminosity scatter at fixed mass, s mag, shifts true companion light; pairs do not see it because q comes from Delta G
rng=np.random.default_rng(4); f=lambda dk:10**(.4*dk)-1
for s in(.1,.2,.3):
    V=pd.concat([U]*20); isp=V.t.values=='pair'; dk=dKc(V.q.values) ; e=rng.normal(0,s,len(V))*isp; V=V.assign(delta=V.delta.values-(2.5*np.log10(1+f(dk)*10**(-.4*e))-dk)); 
    qg,a=L3.lam(V,rh,rs,pseudo=20.); 
    o=[(((abs(V.delta.values-(rh+dKc(q)))<.1)&(w:=abs(V.q.values-max(q,.55))<.15)).sum()/20+1)/(w.sum()/20+1)/np.mean(abs(rs-rh)<.1) for q in qc]; out['companion scatter %.1f'%s]=[fpp1(a,qg),fpp2(np.minimum(o,1.5))]; print('companion scatter',s,np.round(out['companion scatter %.1f'%s],4))
# q read too low by dq for every pair (true q higher than photometric)
for dq in(-.05,.05,.1): V=U.copy(); p=V.t=='pair'; V.loc[p,'q']=(V.q[p]+dq).clip(.4,1); V['delta']=V.res+L3.dK(V.q.values); go('pair q %+.2f'%dq,V)
# q kernel
def lamk(U,sg,refl=False,rh_=rh):
    qg=np.linspace(.1,1,181); gk=L3.gk; dl,qq=U.delta.values,U.q.values; o=[]
    for q in qg: k=gk(qq-max(q,.45),sg)/gk(0,sg); k=k+(gk(2-qq-q,sg)/gk(0,sg) if refl else 0); o.append((np.sum(k*gk(dl-(rh_+L3.dK(q)),.05))+1/1.5)/(k.sum()+1))
    return qg,np.array(o)/np.mean(gk(rs-rh_,.05))
for l,a in(('q kernel 0.08',(.08,)),('q kernel 0.25',(.25,)),('reflect at q=1',(.15,True))):
    qg,x=lamk(U,*a); w={'q kernel 0.08':.08,'q kernel 0.25':.25}.get(l); out[l]=[fpp1(x,qg),fpp2(lam2(U,w0=w)[0]) if w else None]; print(l,out[l],np.round(np.interp([.6,.8,.95,1],qg,x),4))
# who are the binaries that look like the target?
t=U[(U.q>.6)&(abs(U.delta-(rh+L3.dK(U.q.values)))<.1)]; print('resembling, q>.6:',len(t),t.groupby('t').size().to_dict(),'RUWE',np.round(sorted(t.ruwe3.dropna()),1).tolist()); print({k:len(U[(U.t==k)&(U.q>.6)]) for k in U.t.unique()})
for g,u in U[U.q>.6].groupby('t'): k=int((abs(u.res-rh)<.1).sum()); print(g,k,len(u),'%.4f'%(k/len(u)))
np.savez(R4+'out/lam2.npz',qc=qc,**K); json.dump(out,open(R4+'out/lum4.json','w'),indent=1)

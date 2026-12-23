"""Luminosity likelihood ratio Lam(q)=p(r_host|companion q)/p(r_host|single), density form, from real binaries with known q."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys,io,contextlib,json; sys.path.insert(0,ROOT+'/r2/code')
with contextlib.redirect_stdout(io.StringIO()): import binctl as B; from lum2 import *
import numpy as np,pandas as pd
R3=ROOT+'/r3/'; d,P,Mb,s2=B.d,B.P,B.M,B.s2; HIDrow=d[d.source_id==HID].iloc[0]
seqm=np.array([(float(z['Msun']),float(z['M_Ks'])) for z in B.Rm if z['M_Ks'] and z['Msun'] and float(z['Msun'])<1.3]); seqm=seqm[np.argsort(seqm[:,0])]; MK=lambda m:np.interp(m,seqm[:,0],seqm[:,1])
dK=lambda q,M=.84:2.5*np.log10(1+10**(-.4*(MK(q*M)-MK(M))))
def colour_resid():   # sequence in (BP-RP)0 instead of GALAH Teff,[Fe/H]: no spectroscopic label except nothing; Ks and parallax only on the y axis
    x=d.bp_rp-1.339*d.ebv; MKs=d.ks_m+5*np.log10(d.p4.clip(lower=.1)/100)-.31*d.ebv; h=d.source_id==HID; g=(d.ruwe4<1.2)&(d.ebv<.5)&(d.p4>2)&(d.logg>4.2); u=(x-x[h].iloc[0]); X=np.column_stack([u**0,u,u*u,u**3]); k=(g&(abs(u)<.25)).values; p=np.linalg.lstsq(X[k],MKs[k],rcond=None)[0]
    for _ in range(40):
        r=MKs.values-X@p; hh,e=np.histogram(r[(g&(abs(u)<.25)).values],np.arange(-1.2,.8,.02)); m=e[np.argmax(np.convolve(hh,np.ones(5),'same'))]+.01; k=(g&(abs(u)<.25)).values&(abs(r-m)<.2); p=np.linalg.lstsq(X[k],MKs[k],rcond=None)[0]
    r=MKs.values-X@p; loc=g&(abs(u)<.04); r=r-np.median(r[loc&(abs(r)<.2)]); return pd.Series(r,index=d.index),loc
def controls(kind='all',logg=True,rcol=None):
    r=d.rb if rcol is None else rcol; dd=d[['source_id','teff','fe_h','logg','ruwe4','ruwe3']].assign(res=r.values); L=[]
    ok=P.nplx.isna()|(abs(P.nplx-P.plx3)<5*np.hypot(P.nplxe,.05)+.3); A=P[ok&(P.sep<2)&(P.q>.4)]
    if kind in('all','pairs'): L.append(A[['source_id','q']].assign(t='pair'))
    M_=Mb.copy(); M_['q']=M_.m2/M_.m1
    if kind in('all','orbits'): L.append(M_[(M_.q>.4)&(M_.fluxratio_lower>.1 if False else M_.fluxratio_lower>.02+.08*(M_.q>.6))][['source_id','q']].assign(t='orbit')); z=s2[np.isfinite(s2.q)&(s2.q>.4)]; L.append(z[['source_id','q']].assign(t='sb2'))
    if kind=='dark': L.append(M_[(M_.q>.4)&~(M_.fluxratio_lower>.1)][['source_id','q']].assign(t='dark'))
    U=pd.concat(L).drop_duplicates('source_id').merge(dd,on='source_id'); U['q']=U.q.clip(upper=1); U=U[np.isfinite(U.res)&(U.res>-3)|(U.res<=-3)]
    if logg: # dwarf line from the single stars, minus 0.75 mag allowance is already inside 0.35 dex
        s=d[(d.ruwe4<1.2)&(d.logg>4.3)]; c=np.polyfit(s.teff,s.logg,2); U=U[(U.logg>4.2)&(abs(U.logg-np.polyval(c,U.teff))<.35)]
    U['delta']=U.res+dK(U.q.values); return U
gk=lambda x,s:np.exp(-.5*(x/s)**2)/(s*np.sqrt(2*np.pi))
def lam(U,rh,rs,bw=.05,boot=None,pseudo=1.,qg=np.linspace(.1,1,181)):
    """density of the control deviations at delta=rh+dK(q); controls near in q get more weight (sigma .15)"""
    ps=np.mean(gk(rs-rh,bw)); dl=U.delta.values; qq=U.q.values; out=[]
    w=np.ones(len(dl)) if boot is None else boot.multinomial(len(dl),np.ones(len(dl))/len(dl)).astype(float)
    for q in qg: k=w*gk(qq-max(q,.45),.15)/gk(0,.15); ne=k.sum(); out.append((np.sum(k*gk(dl-(rh+dK(q)),bw))+pseudo/1.5)/(ne+pseudo))
    return qg,np.array(out)/ps
if __name__=='__main__':
    r=d.r; loc=d['loc'] if 'loc' in d else B.loc; loc=B.loc; rh=float(r[d.source_id==HID].iloc[0]); rs=r[loc].values; rs=rs[np.isfinite(rs)]
    print('host',HIDrow[['teff','fe_h','logg','ebv','bp_rp','ks_m','p4']].to_dict(),'rh %.3f'%rh,'singles',len(rs),'scatter (68%%) %.3f'%(np.subtract(*np.percentile(rs[abs(rs)<.4],[84,16]))/2)); print('dK(q)',{q:round(float(dK(q)),3) for q in(.3,.4,.5,.55,.6,.7,.8,.9,1.)})
    out={}; rng=np.random.default_rng(5); S={}
    def add(n,U,rh_=rh,rs_=rs,**k): qg,L=lam(U,rh_,rs_,**k); S[n]=L; print('%-34s n=%5d  Lam(q=.45,.5,.55,.6,.7,.8,.9,1)='%(n,len(U)),np.round(np.interp([.45,.5,.55,.6,.7,.8,.9,1],qg,L),4)); return qg
    U=controls(); print(U.groupby('t').size().to_dict(),'med delta',U.delta.median().round(3),'scatter',(np.subtract(*np.percentile(U.delta,[84,16]))/2).round(3)); qg=add('adopted',U); U.to_csv(R3+'out/controls.csv',index=False)
    bs=np.array([lam(U,rh,rs,boot=rng)[1] for _ in range(400)]); S['UL95']=np.percentile(bs,95,axis=0); print('UL95',np.round(np.interp([.45,.5,.55,.6,.7,.8,.9,1],qg,S['UL95']),4))
    add('bw03',U,bw=.03); add('bw10',U,bw=.10); add('nologg',controls(logg=False)); add('orbits',controls('orbits')); add('pairs',controls('pairs')); add('shift-0.04',U,rh_=rh-.04); add('shift+0.04',U,rh_=rh+.04); add('clean RUWE<1.4',U[U.ruwe3<1.4]); add('dark',controls('dark')); add('dark nologg',controls('dark',logg=False))
    cut=rh-.1; ps=np.mean(rs>=cut); L=np.ones(len(qg))
    for a,b,lo in((.6,1.01,.6),(.4,.6,.4)): u=U[(U.q>a)&(U.q<=b)]; k=int((u.res>=cut).sum()); ul=beta.ppf(.95,k+1,len(u)-k); L[(qg>a)&(qg<=b)]=ul/ps; print('pass/fail q %.1f-%.1f: %d/%d UL %.4f / single %.3f = %.3f'%(a,b,k,len(u),ul,ps,ul/ps))
    S['passfail']=L
    rc,lc=colour_resid(); rhc=float(rc[d.source_id==HID].iloc[0]); rsc=rc[lc].values; rsc=rsc[np.isfinite(rsc)]; print('COLOUR sequence: host resid %.3f, singles %d scatter %.3f'%(rhc,len(rsc),np.subtract(*np.percentile(rsc[abs(rsc)<.5],[84,16]))/2)); add('colour sequence',controls(rcol=rc),rh_=rhc,rs_=rsc)
    np.savez(R3+'out/lam.npz',qg=qg,rh=rh,**S); json.dump(dict(rh=rh,rhc=rhc),open(R3+'out/lam.json','w'))

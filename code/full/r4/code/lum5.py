import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import re; s=open(ROOT+'/r4/code/lum4.py').read(); s=s[:s.index("go('adopted',U); go(")]; exec(s)
A=L3.B.P; A=A.assign(okk=A.nplx.isna()|(abs(A.nplx-A.plx3)<5*np.hypot(A.nplxe,.05)+.3)); q=A[(A.sep<2)&(A.q>.4)]; print('pairs q>.4 sep<2: total',len(q),'parallax missing',int(q.nplx.isna().sum()),'cut as inconsistent',int((~q.okk).sum()),'of these q>.6',int(((~q.okk)&(q.q>.6)).sum()))
def pairs(sel):  # rebuild the control list with another pair selection
    keep=L3.P; L3.P=sel; u=L3.controls(); L3.P=keep; return u
nc=A.copy(); nc['nplx']=np.nan; go('pairs without parallax cut',pairs(nc)); 
x=nc[(nc.sep<2)&(nc.q>.4)&~nc.okk]; rr=L3.d.set_index('source_id').rb.reindex(x.source_id).values; print('cut pairs: resid quantiles',np.nanpercentile(rr,[5,25,50,75,95]).round(2),'resembling host',int(np.nansum(abs(rr-rh)<.1)),'of',int(np.isfinite(rr).sum()))
go('sep<1 only',pairs(A[(A.sep<1)])); go('sep 1-2 only',pairs(A[A.sep>=1]))
has=A[A.nplx.notna()]; go('both parallaxes measured',pairs(has))
S2=pd.read_csv(R3+'out/surv2_x2.csv'); tw=np.where(qc>.95,3,1); D=L3.controls('dark'); ld,_=lam2(D); 
print('code2 own dark+x2+twins %.4f'%fpp2(ld,S2,tw)); out['dark own']=fpp2(ld); out['stress own']=fpp2(ld,S2,tw)
b,_=lam2(U); 
for t in('main','x2','lo2','circ','thermal'): print('code2 check',t,'%.4f'%fpp2(b,pd.read_csv(R3+f'out/surv2_{t}.csv')))
o=L3.controls('orbits'); bo,No=lam2(o); lw=np.array([(abs(o.q-max(z,.55))<.15).sum() for z in qc]); 
print('orbits: own count without +1', round(fpp2(np.array([n/max(m,1) for n,m in zip(No,lw)])/np.mean(abs(rs-rh)<.1)),4),'controls per window',lw[[120,160,190]])
gm=pd.read_csv(R3+'out/controls.csv'); print('no-lum+twins catalog star:'); 
z=json.load(open(R3+'out/ev/K2SFF_0.9_0.730158_1.json')); W=np.interp(qc,S.q,S.s_both*S.rate); g=lambda W:(lambda a,c:100*c/(1.00093+a+c))(*[np.exp(z[i]['lnZ']-z[0]['lnZ'])*np.sum(np.array(z[i]['qhist'])*W) for i in(1,2)]); print('code2 catalog nolum+twins %.3f'%g(W*tw),'nolum %.3f'%g(W)); print('code1 catalog nolum+twins %.3f'%(100*F3.comb('tic',lambda q:F3.surv('tic')(q)*np.where(q>.95,3,1))[0]))
json.dump(out,open(R4+'out/lum5.json','w'),indent=1,default=float)

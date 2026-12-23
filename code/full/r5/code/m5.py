import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/r5/code')
exec(open(ROOT+'/r5/code/boot.py').read().split("rng=np.random.default_rng(11)")[0])
E=pd.read_csv(O5+'epstat.csv',header=None,names='id t st n c5 raw ac plx e0 t0 t1'.split()); print(E.groupby('t').st.value_counts()); first=set(pd.read_csv(O5+'epstat_first.csv',header=None)[0]); E=E[E.st=='ok']
for c in('n','c5','ac','plx'): E[c]=pd.to_numeric(E[c])
E['ex']=E.c5-(E.n-5); E['ok']=(E.ex<25)&(E.ac<25)
M1=C['M1 RUWE<1.2']; A=ctl(lambda u:np.isfinite(u.p4)); ids=set(M1.source_id); E['m1']=E.id.isin(ids)
cp=lambda k,n:(beta.ppf(.025,k,n-k+1) if k else 0.,beta.ppf(.975,k+1,n-k) if k<n else 1.)
ru=d.set_index('source_id'); E['G']=ru.G4.reindex(E.id).values; E['ru']=ru.ruwe4.reindex(E.id).values
f=E[E.t=='field']; print('field',len(f),'accel+jerk>25:',int((f.ac>25).sum()),cp(int((f.ac>25).sum()),len(f)),'| any flag',int((~f.ok).sum()),'| RUWE<1.2 only:',len(f[f.ru<1.2]),int((f[f.ru<1.2].ac>25).sum()),int((~f[f.ru<1.2].ok).sum()),cp(int((f[f.ru<1.2].ac>25).sum()),len(f[f.ru<1.2])))
F1_=E[(E.t=='M1')&E.id.isin(set(M1[M1.q>.6].source_id))]; print('M1 random subset q>.6',len(F1_),'pass',int(F1_.ok.sum()),cp(int(F1_.ok.sum()),len(F1_)),'fail chi2 only',int(((F1_.ex>=25)&(F1_.ac<25)).sum()),'median G',F1_.G.median(),'pass by G',{str(k):(int(v.ok.sum()),len(v)) for k,v in F1_.groupby(pd.cut(F1_.G,[0,11,12,13,15]))})
print('plx fit vs catalogue raw parallax: median diff',(F1_.plx-ru.parallax.reindex(F1_.id).values).median())
def fpp(U,l):
    m=mats(U); o=np.ones((1,len(U))); a=g1(L1(m,o,np.mean(gk(rs-rh,.05))))[0]; b=g2(L2(m,o,ps_b))[0]; u,N,Mw=lam2(U,True); k=[np.argmin(abs(qc-x)) for x in(.7,.8,.9,.97)]; print('%-44s N %d (q>.6 %d) code1 %.4f code2 %.4f limit %.3f lookalikes %s of %s'%(l,len(U),(U.q>.6).sum(),a,b,max(g1(u),g2(u)),N[k],Mw[k])); return a,b,max(g1(u),g2(u)),int((U.q>.6).sum())
lowq=M1[M1.q<=.6]; ok=set(E[E.ok].id); R={}
R['sub']=fpp(pd.concat([lowq,M1[(M1.q>.6)&M1.source_id.isin(set(F1_.id))]]),'M1 subset with epoch data, before test'); R['m5']=fpp(pd.concat([lowq,M1[(M1.q>.6)&M1.source_id.isin(set(F1_[F1_.ok].id))]]),'M5: subset that passes the epoch test')
al=pd.concat([lowq,A[(A.q>.6)&A.source_id.isin(ok)]]); R['m5all']=fpp(al,'M5 incl. first 33 and other pairs')
L=M1[(M1.q>.6)&(abs(M1.delta-(rh+L3.dK(M1.q.values)))<.1)]; print(L[['source_id','q']].assign(fetched=L.source_id.isin(set(E.id)),passes=L.source_id.isin(ok)).to_string()); print('residual vs excess: spearman',spearmanr(F1_.set_index('id').ex.reindex(M1.source_id).dropna(),M1.set_index('source_id').delta.reindex(F1_.id.values).reindex(F1_.set_index('id').ex.reindex(M1.source_id).dropna().index)))
# diagnostics for matched weights
la=lams=L1(mats(M1),np.ones((1,len(M1))),np.mean(gk(rs-rh,.05)))[0]; D={}; X=F3.C['adopt']; N=int(X[0]['STP_N']); tp=np.mean([np.nan_to_num(np.exp(x['TTP_lnL']+x['TTP_lw'])).sum()/N for x in X]); h=np.zeros(4)
for n in('PTP','STP'):
    W=np.concatenate([np.nan_to_num(np.exp(x[n+'_lnL']+x[n+'_lw']))*s1(x[n+'_q'])*np.interp(x[n+'_q'],qc,la) for x in X]); Q=np.concatenate([x[n+'_q'] for x in X]); D[n]=[W.sum()/N/len(X)/tp,round(W.sum()**2/(W**2).sum(),-2),100*W.max()/W.sum()]
D['share']=[round(100*W[(Q>=a)&(Q<b)].sum()/W.sum()) for a,b in((0,.6),(.6,.8),(.8,.95),(.95,1.01))]; print(D)
nf,kf=len(f),int((f.ac>25).sum()); fc=f[f.ru<1.2]; n1,k1=len(F1_),int(F1_.ok.sum()); lo,hi=cp(kf,nf); a,b=cp(k1,n1); lc,hc=cp(int((fc.ac>25).sum()),len(fc))
out=dict(next_text='%.2f\\% (limit %.2f\\%)'.replace('\\%)','\\%%)').replace('\\% ','\\%% ')%(max(R['m5'][:2]),R['m5'][2]),pass_pct='%.0f\\%%'%(100*k1/n1),nums=dict(n1=n1,k1=k1,nf=nf,kf=kf,nc=len(fc),kc=int((fc.ac>25).sum())),diag=D,R=R,field_text='Among %d other GALAH stars of similar brightness, chosen without regard to RUWE, %d show acceleration above the cut (%.0f\\%%, %.0f--%.0f\\%%). Some of these are real binaries; of the %d with RUWE below 1.2, %d do (%.0f--%.0f\\%%).'%(nf,kf,100*kf/nf,100*lo,100*hi,len(fc),int((fc.ac>25).sum()),100*lc,100*hc),
 m5_text='I downloaded the epoch data for a random %d of the 283 pairs with $q>0.6$, a number set by the time available. Of these, %d pass the same test as \\epic\\ (%.0f\\%%, 95\\%% interval %.0f--%.0f\\%%). Using only those that pass gives an FPP of %.3f\\%% and %.3f\\%% in the two codes, with a limit of %.2f\\%%. The limit is weaker because the sample is smaller.'%(n1,k1,100*k1/n1,100*a,100*b,R['m5'][0],R['m5'][1],R['m5'][2]),
 m5_row='Pairs passing the epoch test & %.3f & %.3f & %.2f \\\\\n'%tuple(R['m5'][:3]))
json.dump(out,open(O5+'m5.json','w'),indent=1,default=float); print(out['field_text'],'\n',out['m5_text'])

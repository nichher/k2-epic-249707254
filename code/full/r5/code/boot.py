import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/r5/code'); from match import *
# linear response: for fixed weights, FPP depends on Lambda(q) only through sums; use fast forms
T=[];P=np.zeros(200);S=np.zeros(200)
for x in F3.C['adopt']:
    w=lambda n:np.nan_to_num(np.exp(x[n+'_lnL']+x[n+'_lw'])); T.append(w('TTP').sum()); b=lambda n:np.bincount(np.minimum((x[n+'_q']*199.999).astype(int),199),w(n),200); P+=b('PTP'); S+=b('STP')
t=sum(T); s1q=np.interp(qc,Z['main']['qs'],(~(Z['main']['keep'][:,:,0]|Z['main']['keep'][:,:,1]|Z['main']['keep'][:,:,2])).mean(1)*float(Z['main']['tot'])); P1,S1=P/t*s1q,S/t*s1q
def g1(L): a,c=(P1*L).sum(-1),(S1*L).sum(-1); return 100*(c+F3.OTH)/(1+F3.DTP_+F3.OTH+a+c)
P2=np.mean([np.exp(f[1]['lnZ']-f[0]['lnZ'])*np.array(f[1]['qhist']) for f in EV],0)*s2; Q2=np.mean([np.exp(f[2]['lnZ']-f[0]['lnZ'])*np.array(f[2]['qhist']) for f in EV],0)*s2
def g2(L): a,c=(P2*L).sum(-1),(Q2*L).sum(-1); return 100*c/(1.00093+a+c)
qg=np.linspace(.1,1,181)
def mats(U,bw=.05,sq=.15,span=1.5,h=.1,w0=.15):
    dl,qq=U.delta.values,U.q.values; K=gk(qq[None]-np.maximum(qg,.45)[:,None],sq)/gk(0,sq); D=gk(dl[None]-(rh+L3.dK(qg))[:,None],bw); W=abs(qq[None]-np.maximum(qc,.55)[:,None])<w0; H=(abs(dl[None]-(rh+dKc(qc))[:,None])<h)&W
    return K,K*D,W.astype(float),H.astype(float)
def L1(m,w,ps,add=1.,span=1.5): K,KD,_,_=m; return np.array([np.interp(qc,qg,v) for v in np.atleast_2d((w@KD.T+add/span)/(w@K.T+add))])/np.atleast_1d(ps)[:,None]
def L2(m,w,ps,add=1.): _,_,W,H=m; return np.minimum((np.atleast_2d(w)@H.T+add)/(np.atleast_2d(w)@W.T+add)/np.atleast_1d(ps)[:,None],1.5)
rng=np.random.default_rng(11); out={}; B=2000
f_s=lambda bw:gk(rs-rh,bw)
for n in('v4','M1 RUWE<1.2','M2 RUWE<1.4','M3 DR4 parallax'):
    U=C[n]; m=mats(U); N=len(U); one=np.ones((1,N)); p1,p2=np.mean(f_s(.05)),ps_b
    a0,b0=g1(L1(m,one,p1))[0],g2(L2(m,one,p2))[0]
    w=rng.multinomial(N,np.ones(N)/N,B).astype(float); wb=rng.multinomial(len(rs),np.ones(len(rs))/len(rs),B).astype(float)/len(rs); q1=wb@f_s(.05); q2=wb@(abs(rs-rh)<.1).astype(float)
    A,Bq=g1(L1(m,w,q1)),g2(L2(m,w,q2)); As,Bs=g1(L1(m,one,q1)),g2(L2(m,one,q2)); pc=lambda v:np.percentile(v,[2.5,16,50,84,97.5]).round(4).tolist()
    print('\n==',n,'N',N,'point',a0.round(4),b0.round(4)); print(' bootstrap both: code1',pc(A),'code2',pc(Bq)); print(' singles only: code1',pc(As)[::4],'code2',pc(Bs)[::4])
    lo=np.ones((N,N))-np.eye(N); la,lb=g1(L1(m,lo,p1)),g2(L2(m,lo,p2))
    for l,v,z in(('code1',la,a0),('code2',lb,b0)): i=np.argsort(v)[:3]; print(' leave-one-out',l,'range %.4f-%.4f'%(v.min(),v.max()),[(int(U.source_id.iloc[j]),U.t.iloc[j],'q %.2f RUWE4 %.2f res %.2f -> %.4f'%(U.q.iloc[j],U.ruwe4.iloc[j],U.res.iloc[j],v[j])) for j in i])
    r={}
    for bw in(.03,.05,.1,.15): r[f'kernel {bw} / window {bw*2:.2f}']=(g1(L1(mats(U,bw=bw),one,np.mean(f_s(bw))))[0],g2(L2(mats(U,h=2*bw),one,np.mean(abs(rs-rh)<2*bw)))[0])
    for sq in(.08,.15,.25): r[f'q width {sq}']=(g1(L1(mats(U,sq=sq),one,p1))[0],g2(L2(mats(U,w0=sq),one,p2))[0])
    for ad in(.1,.5,1,2): r[f'added count {ad}']=(g1(L1(m,one,p1,ad))[0],g2(L2(m,one,p2,ad))[0])
    for sp in(.75,1.5,3): r[f'span {sp}']=(g1(L1(m,one,p1,1.,sp))[0],None)
    # exact Poisson-like interval: gamma posterior per independent control contribution is the bootstrap; also coherent beta posterior (Jeffreys) with one common quantile
    _,_,W,H=m; k,M=H.sum(1),W.sum(1); J={u:g2(np.minimum(beta.ppf(u,k+.5,M-k+.5)/p2,1/p2)) for u in(.025,.5,.975)}; print(' Jeffreys per window, common quantile (code 2 form): 2.5%% %.4f 50%% %.4f 97.5%% %.4f'%tuple(J.values())); JP={u:100*(P1*0).sum()+g1(np.minimum(beta.ppf(u,k+.5,M-k+.5)/p2,1/p2)) for u in(.025,.5,.975)}; print('   same with code 1 evidences: %.4f %.4f %.4f'%tuple(JP.values()))
    for a,b in r.items(): print('  %-26s code1 %.4f code2 %s'%(a,b[0],'%.4f'%b[1] if b[1] is not None else '-'))
    out[n]=dict(point=[a0,b0],boot1=pc(A),boot2=pc(Bq),jeff=list(J.values()),jeff1=list(JP.values()),loo1=[la.min(),la.max()],loo2=[lb.min(),lb.max()],choices=r)
json.dump(out,open(O5+'boot.json','w'),indent=1,default=float)

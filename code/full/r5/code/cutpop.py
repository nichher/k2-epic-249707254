import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/r5/code'); import io,contextlib
exec(open(ROOT+'/r5/code/boot.py').read().split("rng=np.random.default_rng(11)")[0])
U=C['M1 RUWE<1.2']; m=mats(U); one=np.ones((1,len(U))); LA,LB=L1(m,one,np.mean(gk(rs-rh,.05)))[0],L2(m,one,ps_b)[0]; UL=lam2(U,True)[0]
P1b,S1b=P/t,S/t; P2b=P2/s2; Q2b=Q2/s2; r2rate=S2.rate[0]
def fp(sA,sB,la=LA,lb=LB,rq=1.):   # survival*rate arrays on qc for code 1 and 2; rq reweights the q density
    a,c=(P1b*sA*la*rq).sum(),(S1b*sA*la*rq).sum(); x=100*(c+F3.OTH)/(1+F3.DTP_+F3.OTH+a+c); a,c=(P2b*sB*lb*rq).sum(),(Q2b*sB*lb*rq).sum(); return x,100*c/(1.00093+a+c)
def surv(z,cut=25,w=None,img=True):
    I,K=z['info'],z['keep']; dc=I[:,:,2]; k=(np.exp(np.clip(-.5*(dc+I[:,:,5]),-700,50)) if cut is None else ((dc<=cut)&~K[:,:,1]).astype(float))*(~K[:,:,2] if img else 1); w=np.ones_like(dc) if w is None else w; return np.interp(qc,z['qs'],(k*w).mean(1)*float(z['tot']))
z=Z['main']; out={}
def show(n,sA,sB,**k): a=fp(sA,sB,**k); kk=dict(k); kk.update(la=1.,lb=1.); b=fp(sA,sB,**kk); kk.update(la=UL,lb=UL); c=fp(sA,sB,**kk); out[n]=[*a,*c,*b]; print('%-34s code1 %.4f code2 %.4f | limit %.3f %.3f | no luminosity %.3f %.3f'%(n,*a,*c,*b))
# code 2 survival scaled by the same ratio as code 1's orbits
base=surv(z); sc=lambda s:s2*s/base
show('base',base,s2)
for c in(4,9,16,25,36,49,100): s=surv(z,c); show(f'cut {c}',s,sc(s))
s=surv(z,None); show('likelihood weight',s,sc(s))
for f in(.5,1.5,2,3): show(f'F x{f}',base*f,s2*f)
qp=lambda g:(lambda r:r/((r*(P1b)).sum()/P1b.sum()))( (np.maximum(qc,.1))**g )
# q density used by the codes: q^.3 below .3, q^-.95 above plus 5% twins; renormalise over that prior, not over evidence
pri=np.where(qc<.3,qc**.3,.3**(.3+.95)*qc**-.95)*(qc>.12); pri=pri/pri.sum()*.95+.05*(qc>.95)/(qc>.95).sum()
def rw(new): new=new*(qc>.12); new=new/new.sum(); return np.where(pri>0,new/np.maximum(pri,1e-12),0)
tw=(qc>.95)/(qc>.95).sum()
for n,p_ in(('q slope +0.5',.95*(lambda v:v/v.sum())(np.where(qc<.3,qc**.3,.3**.75*qc**-.45)*(qc>.12))+.05*tw),('q slope -0.5',.95*(lambda v:v/v.sum())(np.where(qc<.3,qc**.3,.3**1.75*qc**-1.45)*(qc>.12))+.05*tw),('q flat',(qc>.12)*1.),('no twin excess',(lambda v:v/v.sum())(np.where(qc<.3,qc**.3,.3**1.25*qc**-.95)*(qc>.12))),('twin excess 15%',.85*(lambda v:v/v.sum())(np.where(qc<.3,qc**.3,.3**1.25*qc**-.95)*(qc>.12))+.15*tw),('flat + 15% twins',.85*(lambda v:v/v.sum())((qc>.12)*1.)+.15*tw)): show(n,base,s2,rq=rw(p_))
lp=z['info'][:,:,3]; nt=float(z['tot']); den,ed=np.histogram(lp.ravel(),np.arange(3.4,8.01,.1),density=True); d0=np.interp(lp,ed[:-1]+.05,den); from scipy.stats import norm
for n,g in(('log-normal periods (Raghavan)',lambda x:norm.pdf(x,5.03,2.28)),('flat in log P',lambda x:x*0+1),('tilt +0.2/dex to long',lambda x:10**(0)*np.exp(np.log(1.2)*(x-5.7))*np.interp(x,ed[:-1]+.05,den)),('tilt -0.2/dex to short',lambda x:np.exp(-np.log(1.2)*(x-5.7))*np.interp(x,ed[:-1]+.05,den))):
    w=g(lp)/d0; w/=w.mean(); s=surv(z,25,w); show(n,s,sc(s))
s=surv(Z['lo2']); show('periods 100-2500 d added',s,sc(s))
D=L3.controls('dark'); md=mats(D); od=np.ones((1,len(D))); la,lb=L1(md,od,np.mean(gk(rs-rh,.05)))[0],L2(md,od,ps_b)[0]
for f in(.1,.3,1.): show(f'dark share {f}',base,s2,la=(1-f)*LA+f*la,lb=(1-f)*LB+f*lb)
s=surv(z,25,img=False); show('imaging dropped',s,sc(s)); show('F x2, flat q, 15% twins',base*2,s2*2,rq=rw(.85*(lambda v:v/v.sum())((qc>.12)*1.)+.15*tw))
# completeness map of the cut
I,K=z['info'],z['keep']; print('\ncompleteness of astrometry alone (dchi2>25), n and 95% band'); 
for a,b in((.12,.4),(.4,.6),(.6,.8),(.8,.95),(.95,.98),(.98,1.01)):
    j=(z['qs']>=a)&(z['qs']<b); o=[]
    for u,v in((3.4,4),(4,4.5),(4.5,5),(5,5.5),(5.5,6),(6,8)):
        x=(lp[j]>=u)&(lp[j]<v); n=x.sum(); k=(K[:,:,0][j]&x).sum(); o.append('%.2f [%.2f-%.2f]'%(k/n,beta.ppf(.025,k+.5,n-k+.5),beta.ppf(.975,k+.5,n-k+.5)))
    print('q %.2f-%.2f'%(a,b),o)
json.dump(out,open(O5+'cutpop.json','w'),indent=1,default=float); np.savez(O5+'final_lam.npz',qc=qc,L1=LA,L2=LB,UL=UL,P1=P1b*base,S1=S1b*base,P2=P2,S2=Q2)
# distance of priors: code's own q prior check
h=np.zeros(200)

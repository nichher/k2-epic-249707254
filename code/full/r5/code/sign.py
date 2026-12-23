"""Eq. 1 sign: fake binaries built from pairs of real single stars; residual relative to the sequence must fall by dK. Also label test."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/r5/code'); from match import *
S=d[loc&np.isfinite(d.r)]; g=np.random.default_rng(1); p=S.iloc[g.integers(0,len(S),4000)]
for q in(.5,.6,.8,1.):
    dk=float(L3.dK(q)); f=10**(-.4*p.ks_m.values); MK=lambda m:np.interp(m,L3.seqm[:,0],L3.seqm[:,1]); f2=f*10**(-.4*(MK(q*.84)-MK(.84))); K=-2.5*np.log10(f+f2); r=p.r.values+(K-p.ks_m.values); de=r+float(L3.dK(q)); print('q',q,'r_binary - r_primary median %.4f (expected %.4f)'%(np.median(r-p.r.values),-dk),'| delta=r+dK equals primary residual, max diff %.1e'%abs(de-p.r.values).max(),'| target r %.3f needs delta %.3f'%(rh,rh+dk))
# Lambda on a synthetic population: binaries = singles + light, no disturbance; estimator must equal p_single(r+dK)/p_single(r)
q=g.uniform(.4,1,200000); b=S.r.values[g.integers(0,len(S),200000)]; U=pd.DataFrame(dict(q=q,delta=b-L3.dK(q)+L3.dK(q))); qg,a=L3.lam(U,rh,rs); ps=np.mean(gk(rs-rh,.05)); print('synthetic check q=.45,.5,.55,.6: estimator',np.interp([.45,.5,.55,.6],qg,a).round(4),'direct',[round(float(np.mean(gk(rs-rh-L3.dK(x),.05))/ps),4) for x in(.45,.5,.55,.6)])
p_=C['M1 RUWE<1.2']; print('clean pairs: median delta by q (label/light effect)',{f'{a}-{b}':(round(float(p_.delta[(p_.q>a)&(p_.q<=b)].median()),3),int(((p_.q>a)&(p_.q<=b)).sum())) for a,b in((.4,.5),(.5,.6),(.6,.7),(.7,.8),(.8,.9),(.9,1.01))})
h=p_[(p_.q>.6)&(abs(p_.delta-(rh+L3.dK(p_.q.values)))<.1)]; print(h[['q','sep','ruwe4','res','delta','teff','logg','fe_h']].round(3).to_string())
sd={f'{a}-{b}':round(float(np.subtract(*np.percentile(p_.delta[(p_.q>a)&(p_.q<=b)],[84,16]))/2),3) for a,b in((.4,.6),(.6,.8),(.8,1.01))}; print('scatter',sd)
# required planet radius against q
MR=np.loadtxt(R3+'out/seq.txt'); 
for x in(.3,.4,.5,.55,.6,.7,.8,.9,1.): R=min(np.interp(x*.84,MR[:,0],MR[:,1]),.76); rr=10**(-.4*(np.interp(x*.84,MR[:,0],MR[:,2])-np.interp(.84,MR[:,0],MR[:,2]))); fr=rr/(1+rr); print('q %.2f R* %.2f light share %.3f Rp %.2f Re, depth on companion %.4f'%(x,R,fr,np.sqrt(.0325**2/fr)*R*109.076,.0325**2/fr))
# evidence shares by q
z=np.load(O5+'final_lam.npz'); c=np.cumsum(z['S1'])/z['S1'].sum(); print('q below which 1%% of STP weight (no luminosity): %.2f'%np.interp(.01,c,qc)); b=S1b=None

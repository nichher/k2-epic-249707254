import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/r5/code'); from ld import *
import json,glob; from scipy.stats import beta,spearmanr
R3=ROOT+'/r3/'; O5=ROOT+'/r5/out/'
F3=modload('fpp3',R3+'code/fpp3.py'); d,HID=L3.d,L3.HID; loc=L3.B.loc; rh=float(d.r[d.source_id==HID].iloc[0]); rs=d.r[loc].dropna().values
Z={t:np.load(O5+f'sim_{t}.npz') for t in('main','lo2')}; S2=pd.read_csv(R3+'out/surv2_main.csv'); qc=(np.arange(200)+.5)/200
EV=[json.load(open(f)) for f in glob.glob(R3+'out/ev/K2SFF_0.84_0.76_*.json')]
def f1(w): return 100*F3.comb('adopt',w)[0]
def f2(W): v=np.array([[1.]+[np.exp(f[i]['lnZ']-f[0]['lnZ'])*np.sum(np.array(f[i]['qhist'])*W) for i in(1,2)] for f in EV]).mean(0); return 100*v[2]/(v[0]*1.00093+v[1]+v[2])
s1=F3.surv('main'); s2=np.interp(qc,S2.q,S2.s_both*S2.rate); gk=L3.gk; dKc=lambda q:np.interp(q,S2.q,S2.dK_excess); ps_b=np.mean(abs(rs-rh)<.1)
def lam1(U,**k): return L3.lam(U,rh,rs,**k)
def lam2(U,ul=False,h=.1,w0=.15,add=1.):
    o=[];N=[];M=[]; dl,qq=U.delta.values,U.q.values
    for q in qc: w=abs(qq-max(q,.55))<w0; n=int(((abs(dl-(rh+dKc(q)))<h)&w).sum()); m=int(w.sum()); o.append((beta.ppf(.95,n+1,m-n) if m>n else 1.) if ul else (n+add)/(m+add)); N.append(n); M.append(m)
    return np.minimum(np.array(o)/ps_b,1.5 if not ul else 1/ps_b),np.array(N),np.array(M)
def both(U):
    qg,a=lam1(U); b,N,M=lam2(U); c,_,_=lam2(U,True); return f1(lambda q:s1(q)*np.interp(q,qg,a)),f2(s2*b),f2(s2*c),f1(lambda q:s1(q)*np.interp(q,qc,c)),a,b,N,M
def ctl(sel):
    """controls from the pair table alone; sel(row table)->mask; parallax-consistency cut off"""
    keep=L3.P; P=keep.copy(); P['nplx']=np.nan; L3.P=P; U=L3.controls('pairs'); L3.P=keep
    x=d.set_index('source_id')[['p4','r','parallax_error']]; U['p4']=x.p4.reindex(U.source_id).values; U['pe']=x.parallax_error.reindex(U.source_id).values; U['sep']=keep.drop_duplicates('sid').set_index('sid').sep.reindex(U.source_id).values; return U[sel(U)]
C={'v4':L3.controls(),'M3 DR4 parallax':ctl(lambda u:np.isfinite(u.p4)),'M2 RUWE<1.4':ctl(lambda u:np.isfinite(u.p4)&(u.ruwe4<1.4)),'M1 RUWE<1.2':ctl(lambda u:np.isfinite(u.p4)&(u.ruwe4<1.2)),'M4 M1 sep<1':ctl(lambda u:np.isfinite(u.p4)&(u.ruwe4<1.2)&(u.sep<1)),'dropped: DR3 parallax only':ctl(lambda u:~np.isfinite(u.p4)),'dropped: orbits':L3.controls('orbits')}
if __name__=='__main__':
    out={}
    for n,U in C.items():
        a,b,c,c1,L1,L2,N,M=both(U); k=[np.argmin(abs(qc-x)) for x in(.6,.7,.8,.9,.97)]; h=U[U.q>.6]; out[n]=dict(n=len(U),n6=len(h),code1=a,code2=b,ul2=c,ul1=c1); print('%-28s N %4d q>.6 %4d | code1 %.4f code2 %.4f | UL95 code2 %.4f code1 %.4f | look-alike %s of %s | med delta %.3f sd68 %.3f'%(n,len(U),len(h),a,b,c,c1,N[k],M[k],U.delta.median(),np.subtract(*np.percentile(U.delta,[84,16]))/2),flush=True)
    # forward check
    for bw in(.05,.1):
        ps0=np.mean(gk(rs-rh,bw)); 
        def ps(x): return (np.array([gk(rs-v,bw).sum() for v in np.ravel(x)])+1/1.5)/(len(rs)+1)/ps0
        xg=np.linspace(-.3,1.3,321); pg=ps(xg)
        for t in('main','lo2'):
            z=Z[t]; q=z['qs']; K=z['keep']; I=z['info']; tot=float(z['tot'])
            for lab,wt in(('cut 25',~(K[:,:,0]|K[:,:,1]|K[:,:,2])),('exp(-dchi2/2)',np.exp(np.clip(-.5*(I[:,:,2]+I[:,:,5]),-700,50))*~K[:,:,2])):
                mu=5*np.log10(2.704/(2.704-np.clip(I[:,:,4],-2,2))); J=np.array([(wt[j]*np.interp(rh+float(L3.dK(q[j]))-mu[j],xg,pg)).mean()*tot for j in range(len(q))]); S=wt.mean(1)*tot
                w=lambda x:np.interp(x,q,J); print('forward bw %.2f %s %-14s joint: code1 %.4f code2 %.4f | no luminosity code1 %.3f code2 %.3f'%(bw,t,lab,f1(w),f2(np.interp(qc,q,J)),f1(lambda x:np.interp(x,q,S)),f2(np.interp(qc,q,S)))); out[f'forward {bw} {t} {lab}']=[f1(w),f2(np.interp(qc,q,J)),f1(lambda x:np.interp(x,q,S))]
    print('single stars fainter than r+dK by q',{q:int((rs>rh+float(L3.dK(q))-.1).sum()) for q in(.55,.6,.7,.8,.9,1.)},'of',len(rs))
    U=C['M3 DR4 parallax']; 
    for a,b in((.4,.6),(.6,.8),(.8,1.01)):
        u=U[(U.q>a)&(U.q<=b)]; print('q %.1f-%.1f n %d'%(a,b,len(u)),{k:'rho %.2f p %.1e'%spearmanr(v,u[k])[:2] for v in(u.delta,) for k in('ruwe4','pe')},{k:'|delta-med| rho %.2f p %.1e'%spearmanr(abs(u.delta-u.delta.median()),u[k])[:2] for k in('ruwe4','pe')})
    A=ctl(lambda u:u.q>0); h=A[A.q>.6]; h=h.assign(cl=np.select([h.ruwe4.isna(),h.ruwe4<1.2,h.ruwe4<1.4,h.ruwe4<3],['no DR4 solution','<1.2','1.2-1.4','1.4-3'],'>3'),like=abs(h.delta-(rh+L3.dK(h.q.values)))<.1); print(h.groupby('cl').like.agg(['sum','size'])); json.dump(out,open(O5+'match.json','w'),indent=1,default=float)

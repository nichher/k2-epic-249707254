"""independent refit: own transit model (numerical occultation), own detrending inside the fit window, own affine sampler; per-transit depths"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np
R=ROOT+'/'; G=np.random.default_rng(3); ex=29.4244/1440
xg,wg=np.polynomial.legendre.leggauss(40)
def occ(z,k,u1,u2):
    z=np.atleast_1d(z); o=np.zeros(len(z)); nrm=np.pi*(1-u1/3-u2/6); m=z<1+k
    if not m.any(): return o
    zz=z[m]; lo=np.maximum(0,zz-k); hi=np.minimum(1,zz+k); h=.5*(hi-lo); th=np.pi/2*xg; r=lo[:,None]+h[:,None]*(1+np.sin(th)); w=h[:,None]*np.cos(th)*np.pi/2*wg
    ca=np.clip((r*r+zz[:,None]**2-k*k)/(2*r*zz[:,None]+1e-12),-1,1); mu=np.sqrt(np.maximum(0,1-r*r)); I=1-u1*(1-mu)-u2*(1-mu)**2; o[m]=(2*r*np.arccos(ca)*I*w).sum(1)/nrm; return o
def model(t,P,T0,k,b,rho,u1,u2,ns=7):
    a=4.2083*(rho*P*P)**(1/3); s=((np.arange(ns)+.5)/ns-.5)*ex; x=((t[:,None]+s-T0+.5*P)%P)-.5*P; ci=b/a; ph=2*np.pi*x/P; z=a*np.sqrt(np.sin(ph)**2+(ci*np.cos(ph))**2)
    zg=np.linspace(0,1+k+.01,160); og=occ(zg,k,u1,u2); return 1-np.interp(z.ravel(),zg,og,right=0).reshape(z.shape).mean(1)
P0,T00,D=15.50222,3192.4771,3.54/24; out={}
for lc in('K2SFF','EVEREST'):
    q=np.load(f'{ROOT}/external/k2w/lc/249707254_{lc}.npz'); t,f=q['t'],q['f']; g=np.isfinite(t+f); t,f=t[g],f[g]; W=[]
    for n in range(-2,4):
        x=t-T00-n*P0; w=abs(x)<.6; W.append([t[w],f[w]/np.median(f[w]),x[w]])
    def lnlike(th,sig,full=False):
        P,T0,k,b,rho=th[:5]; c=0;r=[]
        for tt,y,x in W:
            m=model(tt,P,T0,k,b,rho,.55,.17); X=np.column_stack([m,m*x,m*x*x]); p=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@p; r.append(e); c+=np.sum(np.minimum((e/sig)**2,25))
        return (-.5*c,r) if full else -.5*c
    th=np.array([P0,T00,.0325,.33,1.9]); e=np.concatenate(lnlike(th,1,True)[1]); s=1.4826*np.median(abs(e)); 
    b_=[]; 
    for r in lnlike(th,1,True)[1]:
        for j in range(0,len(r)-6,7): v=r[j:j+7]; v=np.clip(v,-5*s,5*s); b_.append(v.mean()*7**.5)
    beta=max(1,np.std(b_)/s); sg=s*beta; print(lc,'point scatter ppm %.0f beta %.2f'%(s*1e6,beta))
    for prior in(True,False):
        def lp(th):
            P,T0,k,b,rho=th
            if not(15.45<P<15.55 and abs(T0-T00)<.1 and .005<k<.1 and 0<=b<1+k and .05<rho<8): return -np.inf
            return lnlike(th,sg)-(.5*((rho-1.91)/.30)**2 if prior else 0)
        nw=24; X=th+G.normal(size=(nw,5))*[8e-4,1.5e-3,8e-4,.1,.2]; X[:,3]=abs(X[:,3]); L=np.array([lp(x) for x in X]); C=[]
        for it in range(1300):
            for h in(0,1):
                S=np.arange(h,nw,2); O=np.arange(1-h,nw,2); j=G.choice(O,len(S)); z=((G.random(len(S))*(2**.5-2**-.5)+2**-.5)**2); Y=X[j]+z[:,None]*(X[S]-X[j]); 
                for i,si in enumerate(S):
                    l=lp(Y[i]); 
                    if np.log(G.random())<4*np.log(z[i])+l-L[si]: X[si]=Y[i];L[si]=l
            if it>=400: C.append(X.copy())
        C=np.concatenate(C); P,T0,k,b,rho=C.T; a=4.2083*(rho*P*P)**(1/3); T14=24*P/np.pi*np.arcsin(np.sqrt(np.maximum(0,(1+k)**2-b*b))/a/np.sqrt(1-(b/a)**2)); print(lc,'rho prior' if prior else 'free rho',{n:np.percentile(v,[16,50,84]).round(5).tolist() for n,v in dict(P=P,T0=T0,k=k,b=b,rho=rho,T14=T14,Rp=k*.76*109.076).items()},flush=True)
    # single transit depths relative to the mean shape
    m0=th; ds=[]
    for tt,y,x in W:
        m=model(tt,P0,T00,.0325,.33,1.9,.55,.17); X=np.column_stack([x**0,x,x*x,1-m]); w=np.ones(len(x),bool)
        for _ in range(3): p=np.linalg.lstsq(X[w],y[w],rcond=None)[0]; e=y-X@p; w=abs(e)<5*s
        cov=np.linalg.inv(X[w].T@X[w])*sg**2; ds.append((-p[3],cov[3,3]**.5,w.sum()))
    d=np.array(ds); a,sd=d[:,0],d[:,1]; mu=np.sum(a/sd**2)/np.sum(1/sd**2); c=np.sum(((a-mu)/sd)**2); from scipy.stats import chi2; mdp=(1-model(np.array([T00]),P0,T00,.0325,.33,1.9,.55,.17))[0]*1e6
    print(lc,'depths ppm',(a*mdp).round(0),'+-',(sd*mdp).round(0),'chi2 %.1f / 5 p %.4f'%(c,chi2.sf(c,5)),'odd-even sigma %.2f'%((lambda A,B:(A[0]-B[0])/np.hypot(A[1],B[1]))(*[(np.sum(a[i::2]/sd[i::2]**2)/np.sum(1/sd[i::2]**2),np.sum(1/sd[i::2]**2)**-.5) for i in(0,1)])),flush=True)

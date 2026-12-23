import numpy as np
# Torres, Andersen & Gimenez 2010 calibrations
a=[1.5689,1.3787,.4243,1.139,-.1425,.01969,.1010]; b=[2.4427,.6679,.1771,.705,-.21415,.02306,.04173]
f=lambda c,T,g,m:10**(c[0]+c[1]*(X:=np.log10(T)-4.1)+c[2]*X*X+c[3]*X**3+c[4]*g*g+c[5]*g**3+c[6]*m)
rng=np.random.default_rng(1); T=rng.normal(5210,60,20000); g=rng.normal(4.58,.05,20000); m=rng.normal(-.23,.08,20000); 
for n,c in(('M',a),('R',b)): x=f(c,T,g,m)*(1+rng.normal(0,.064 if n=='M' else .032,20000)); print('Torres',n,np.percentile(x,[16,50,84]).round(3))
import pandas as pd
mj=pd.read_csv(__import__('os').path.dirname(__import__('triceratops').__file__)+'/data/mamajek_dwarf_sequence.csv',comment='#')
for c in('Teff','Msun','M_Ks','Mbol','R_Rsun','BCv','V-Ks','M_V'):
    if c in mj: mj[c]=pd.to_numeric(mj[c],errors='coerce')
q=mj.dropna(subset=['Teff','M_Ks','BCv','VKs','Msun']) if mj.VKs.dtype!=object else mj.assign(VKs=pd.to_numeric(mj.VKs,errors='coerce')).dropna(subset=['Teff','M_Ks','BCv','VKs','Msun']); q=q[(q.Msun<1.3)&(q.Msun>.5)].sort_values('Teff'); bc=lambda t:np.interp(t,q.Teff,q.BCv+q.VKs)
for ebv in(.09,.168):
    MK=11.933+5*np.log10(2.704/100)-.31*ebv; mb=MK+bc(5210); L=10**(-.4*(mb-4.74)); R=L**.5*(5772/5210)**2; s=q.sort_values('M_Ks'); print('E(B-V)',ebv,'M_Ks %.3f L %.3f R %.3f  mass from M_Ks (Mamajek, solar) %.3f'%(MK,L,R,np.interp(MK,s.M_Ks,s.Msun)))
print('rho adopted %.2f TIC %.2f'%(.84/.76**3,.9/.730158**3))

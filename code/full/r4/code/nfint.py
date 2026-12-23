"""NFPP integrand by magnitude and separation, assumed completeness, why doubling the error matters little; empirical Gaia completeness"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import io,contextlib,json,numpy as np,pandas as pd
R=ROOT+'/'; s=open(R+'r3/code/nfsum.py').read(); s=s[:s.index("for l,a in(('adopted'")]; exec(s)
def grid(infl=1,pos=True,cat=True,gaiafar=True,rmax=8.):
    if pos: C=np.array(c['cov'])*3.98**2*infl**2; o=(np.array(c['obs'])-np.array(c['inj_mean']))*3.98; I=np.linalg.inv(C); dd=np.stack([xx-o[0],yy-o[1]],-1); L=np.exp(-.5*(np.einsum('...i,ij,...j',dd,I,dd)-o@I@o)); 
    else: L=np.ones(rho.shape)
    T=np.zeros((len(gc),5)); sb=[0,.1,.5,1.2,4,8]
    for i,(G,nn) in enumerate(zip(gc,n)):
        dG=G-13.888; ok=(rho<rmax)&((dG>lim) if cat else True)
        if cat and G<20.75 and gaiafar: ok=ok&(rho<4)
        if cat and dG<4: ok=ok&(rho<1.2)
        e=nn*float(z(10**(-.4*dG)))/PT*.04**2
        for j in range(5): T[i,j]=e*(L*(ok&(rho>=sb[j])&(rho<sb[j+1]))).sum()
    return T,L
o={}
EX=json.load(open(ROOT+'/r4/out/nebext.json')); xe=np.array(EX['X'][1:]); ze=np.max([v[1:] for v in EX['Z'].values()],0); XX=np.r_[X,xe]; ZZ=np.r_[Zm,ze]; z=lambda x,T=None:np.where(np.asarray(x)<XX[0],0,np.exp(np.interp(np.log(np.maximum(x,1e-9)),np.log(XX),np.log(ZZ)))); print('extended evidence',np.round(ze,3))
for l,a in(('adopted',{}),('errors x2',dict(infl=2)),('no position',dict(pos=False)),('no far catalogue veto',dict(gaiafar=False)),('no catalogue or imaging at all',dict(cat=False)),('no position, no far veto',dict(pos=False,gaiafar=False)),('no position, no catalogue, no imaging',dict(pos=False,cat=False))):
    T,L=grid(**a); o[l]=T.sum(); print('%-40s %.2e  effective area %.2f sq as | by sep 0-.1-.5-1.2-4-8:'%(l,T.sum(),L[rho<8].sum()*.0016),['%.1e'%v for v in T.sum(0)])
T,_=grid(); Tn,_=grid(pos=False); rows=[]
for a in range(13,22): k=(gc>a)&(gc<a+1); rows.append((a,n[k].sum(),float(z(10**(-.4*(a+.5-13.888)))),T[k].sum(),Tn[k].sum())); print('G %d-%d  n %.2e  E(mid) %.1e  contrib %.1e  nopos %.1e'%(a,a+1,*rows[-1][1:]))
json.dump(dict(tot=o,rows=rows),open(ROOT+'/r4/out/nfint.json','w'),indent=1)
# steeper evidence x10, counts x3
print('evidence x10 and counts x3, no position: %.1e'%(30*Tn.sum()))
# empirical: neighbours of G 13-14.8 stars in the 20' Gaia field, ring counts against expectation
F=pd.read_csv(ROOT+'/review/data/field20.csv'); print(F.columns.tolist()[:12],len(F)); x=(F.ra-F.ra.mean())*np.cos(np.radians(F.dec.mean()))*3600; y=(F.dec-F.dec.mean())*3600; g=F.phot_g_mean_mag.values; r0=np.hypot(x,y); br=np.where((g>12.8)&(g<14.9)&(r0<r0.max()-15))[0]; X=np.column_stack([x,y]); A=np.pi*r0.max()**2; print('bright stars',len(br))
for glo,ghi in((14,18),(18,19.5),(19.5,20.75)):
    m=(g>glo)&(g<ghi); den=m.sum()/A
    for a,b in((1.2,2.5),(2.5,4),(4,6),(6,8),(8,12)): 
        cnt=sum(((np.hypot(*(X[m]-X[i]).T)>a)&(np.hypot(*(X[m]-X[i]).T)<b)).sum() for i in br); print('G %.1f-%.1f ring %.1f-%.1f found %d expected %.1f'%(glo,ghi,a,b,cnt,den*np.pi*(b*b-a*a)*len(br)))

import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import numpy as np,pandas as pd,json
R=ROOT+'/r3/'; g=json.load(open(R+'out/nebgrid.json')); X=np.array(g['X']); Z={k:np.maximum(v,1e-300) for k,v in g['Z'].items()}; Zm=np.max([Z[k] for k in Z],0); PT=.98
z=lambda x,T=Zm:np.where(x<X[0],0,np.exp(np.interp(np.log(np.maximum(x,1e-9)),np.log(X),np.log(T))))
Q=pd.read_csv(R+'out/neigh.csv'); c=json.load(open(R+'out/cen.json')); q_=json.load(open(R+'out/ctlsum.json')); c['cov']=q_['cov']; c['inj_mean']=q_['mean']; out={}
print('nearest star',Q.iloc[0][['sep','G','fluxratio','X_pipeline','X_K2SFF','X_EVEREST','dchi2_diag','dchi2_cov']].to_dict()); print('fraction of the star light inside aperture:',{k:Q.iloc[0]['X_'+k]/Q.iloc[0].fluxratio for k in('pipeline','K2SFF','EVEREST')},'eclipse needed',{k:round(1.14e-3/max(Q.iloc[0]['X_'+k],1e-9),2) for k in('pipeline','K2SFF','EVEREST')},'if fully inside',1.14e-3/Q.iloc[0].fluxratio)
for k in('K2SFF','pipeline','EVEREST','all_stamp','full'):
    x=Q.fluxratio if k=='full' else Q['X_'+k]; zz=z(x.values); lr=np.exp(-.5*Q[['dchi2_diag','dchi2_cov']].min(axis=1).values/4)   # /4 = position errors doubled
    out['resolved_'+k]=dict(nopos=float(zz.sum()/PT),pos=float((zz*lr).sum()/PT),nopos_sep20=float(zz[Q.sep<20].sum()/PT),maxstar=float(zz.max())); print(k,out['resolved_'+k])
# unseen stars
F=pd.read_csv(ROOT+'/review/data/field20.csv'); F=F[(F.sep<600)&(F.sep>5)]; A=np.pi*600**2; ge=np.arange(13,22.01,.25); n=np.histogram(F.phot_g_mean_mag,ge)[0]/A; gc=ge[:-1]+.125; k=gc>20; n[k]=np.interp(20.0,gc,n)*10**(.25*(gc[k]-20))   # Gaia incomplete below 20: extrapolate
print('density G<21.3 per arcsec2 %.2e'%n[gc<21.3].sum()); cc=[np.loadtxt(f'{ROOT}/external/k2final_dl/cc/249707254_gemini_{b}.csv',delimiter=',') for b in(692,880)]
s=np.arange(-8,8.001,.04); xx,yy=np.meshgrid(s,s); rho=np.hypot(xx,yy); lim=np.full(rho.shape,-9.); m=(rho>=.1)&(rho<=1.2); lim[m]=np.maximum(*[np.interp(rho[m],a[:,0],a[:,1]) for a in cc])
def unseen(infl=1,pos=True,rmax=8.,T=Zm):
    if pos: C=np.array(c['cov'])*3.98**2*infl**2; o=(np.array(c['obs'])-np.array(c['inj_mean']))*3.98; I=np.linalg.inv(C); d=np.stack([xx-o[0],yy-o[1]],-1); L=np.exp(-.5*(np.einsum('...i,ij,...j',d,I,d)-o@I@o))
    else: L=np.ones(rho.shape)
    t=0
    for G,nn in zip(gc,n):
        dG=G-13.888; ok=(rho<rmax)&(dG>lim)
        if G<20.75: ok&=rho<4       # Pan-STARRS stack and Gaia show nothing to 12"
        if dG<4: ok&=rho<1.2       # Gaia resolves these beyond 1.2"
        t+=nn*float(z(10**(-.4*dG),T))*(L*ok).sum()*.04**2
    return t/PT
for l,a in(('adopted',{}),('scatter x2',dict(infl=2)),('no position',dict(pos=False)),('no position 12as',dict(pos=False,rmax=8)),('base EB star',dict(T=Z['base']))): out['unseen_'+l]=float(unseen(**a)); print('unseen',l,'%.2e'%out['unseen_'+l])
out['NFPP_adopted']=out['resolved_K2SFF']['pos']+out['unseen_adopted']; out['NFPP_EVEREST_aper']=out['resolved_EVEREST']['pos']+out['unseen_adopted']; out['NFPP_allstamp']=out['resolved_all_stamp']['pos']+out['unseen_adopted']; out['NFPP_scatterx2']=out['resolved_K2SFF']['pos']+out['unseen_scatter x2']; out['NFPP_nopos_full']=out['resolved_full']['nopos_sep20']+out['unseen_no position']; out['NFPP_nopos_K2SFF']=out['resolved_K2SFF']['nopos']+out['unseen_no position']
print({k:'%.2e'%v for k,v in out.items() if k.startswith('NFPP')}); json.dump(out,open(R+'out/nfpp.json','w'),indent=1)

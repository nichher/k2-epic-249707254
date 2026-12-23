"""all rows of the new Table 2: matched Lambda in both codes. Survival variants come from the r3 simulations (code 1) and surv2 (code 2)."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/r5/code')
exec(open(ROOT+'/r5/code/boot.py').read().split("rng=np.random.default_rng(11)")[0])
M1=C['M1 RUWE<1.2']; LAM={}
def lams(U,**k): m=mats(U,**{a:b for a,b in k.items() if a in('bw','sq','h','w0')}); o=np.ones((1,len(U))); bw=k.get('bw',.05); h=k.get('h',.1); return L1(m,o,np.mean(gk(rs-rh,bw)))[0],L2(m,o,np.mean(abs(rs-rh)<h))[0]
A,B=lams(M1); UL=lam2(M1,True)[0]; one=np.ones(200); tw=np.where(qc>.95,3,1.)
sv1={t:F3.surv(t) for t in('main','x2','lo2','circ','thermal','tri','tic','M078','M090')}; img,ast=F3.surv('main',(2,)),F3.surv('main',(0,1)); a1=lambda f:f(qc)
s2t=lambda t,c='s_both':(lambda d:np.interp(qc,d.q,d[c]*d.rate))(pd.read_csv(R3+f'out/surv2_{t}.csv'))
def F1(c,s,L): return 100*F3.comb(c,lambda q:np.interp(q,qc,s*L))[0]
E2={}
def F2(lc,mr,s,L):
    k=(lc,mr)
    if k not in E2: E2[k]=[json.load(open(f)) for f in glob.glob(R3+f'out/ev/{lc}_{mr}_*.json')]
    v=np.array([[1.]+[np.exp(f[i]['lnZ']-f[0]['lnZ'])*np.sum(np.array(f[i]['qhist'])*s*L) for i in(1,2)] for f in E2[k]]).mean(0); return 100*v[2]/(v[0]*1.00093+v[1]+v[2])
AD='0.84_0.76'; T='0.9_0.730158'; R=[]
def row(n,kind,c1=None,c2=None,L=(A,B)):
    x=F1(*c1,L[0]) if c1 else None; y=F2(*c2,L[1]) if c2 else None; u=F1(*c1,UL) if c1 else None; v=F2(*c2,UL) if c2 else None; R.append(dict(n=n,kind=kind,c1=x,c2=y,ul=max(z for z in(u,v) if z is not None))); print('%-9s %-40s %s %s | with 95%% limit %.3f'%(kind,n,'%.4f'%x if x else '  -   ','%.4f'%y if y else '  -   ',R[-1]['ul']),flush=True)
m1,m2=a1(sv1['main']),s2t('main'); ad1,ad2=('adopt',m1),('K2SFF',AD,m2)
row('Imaging only','stage',('adopt',a1(img)),('K2SFF',AD,s2t('main','s_dssi')),(one,one)); row('Imaging only, catalog star','stage',('tic',a1(F3.surv('tic',(2,)))),('K2SFF',T,s2t('main','s_dssi')),(one,one)); row('Imaging, astrometry','stage',ad1,ad2,(one,one)); row('Imaging, astrometry, catalog star','stage',('tic',a1(sv1['tic'])),('K2SFF',T,m2),(one,one))
row('ADOPTED matched','adopted',ad1,ad2); row('Pairs closer than 1 arcsec','single',ad1,ad2,lams(C['M4 M1 sep<1'])); row('RUWE < 1.4','single',ad1,ad2,lams(C['M2 RUWE<1.4'])); row('any RUWE with DR4 parallax','single',ad1,ad2,lams(C['M3 DR4 parallax'])); row('v4 sample','single',ad1,ad2,lams(C['v4'])); row('orbit binaries only','single',ad1,ad2,lams(C['dropped: orbits']))
row('95% limit','single',ad1,ad2,(UL,UL)); row('catalog star','single',('tic',a1(sv1['tic'])),('K2SFF',T,m2)); row('EVEREST','single',('ever',m1),('EVEREST',AD,m2)); row('own pixels','single',None,('own',AD,m2)); row('errors x1.5','single',('err15',m1),None)
for n,c,t,e in(('M-','Mlo','M078','0.78_0.76'),('M+','Mhi','M090','0.9_0.76'),('R-','Rlo','main','0.84_0.73'),('R+','Rhi','main','0.84_0.79')): row(n,'single',(c,a1(sv1[t])),('K2SFF',e,m2))
for n,t in(('Gaia errors x2','x2'),('periods 100-2500 d','lo2'),('circular','circ'),('thermal','thermal')): row(n,'single',('adopt',a1(sv1[t])),('K2SFF',AD,s2t(t)))
row('other photocenter','single',('adopt',a1(sv1['tri'])),None); row('twins x3','single',('adopt',m1*tw),('K2SFF',AD,m2*tw))
for sh in(-.04,.04):
    q=rh; rh=q+sh; row('residual %+.2f'%sh,'single',ad1,ad2,lams(M1)); rh=q
row('narrow window','single',ad1,ad2,lams(M1,bw=.03,h=.06)); row('wide window','single',ad1,ad2,lams(M1,bw=.10,h=.20)); row('q width .08','single',ad1,ad2,lams(M1,sq=.08,w0=.08)); row('q width .25','single',ad1,ad2,lams(M1,sq=.25,w0=.25))
m=mats(M1); o=np.ones((1,len(M1))); 
for n,a in(('added count 0.1',.1),('added count 2',2.)): row(n,'single',ad1,ad2,(L1(m,o,np.mean(gk(rs-rh,.05)),a)[0],L2(m,o,ps_b,a)[0]))
# colour sequence with the matched rows
rc,lc=L3.colour_resid(); q0,r0=rh,rs; k=L3.P; Pp=k.copy(); Pp['nplx']=np.nan; L3.P=Pp; Uc=L3.controls('pairs',rcol=rc); L3.P=k; Uc=Uc[Uc.source_id.isin(M1.source_id)|((Uc.ruwe4<1.2)&Uc.source_id.isin(d.source_id[np.isfinite(d.p4)]))]; rh=float(rc[d.source_id==HID].iloc[0]); rs=rc[lc].dropna().values; row('color sequence','single',ad1,ad2,lams(Uc)); rh,rs=q0,r0
row('imaging dropped','single',('adopt',a1(ast)),('K2SFF',AD,s2t('main','s_ast'))); row('astrometry dropped','single',('adopt',a1(img)),('K2SFF',AD,s2t('main','s_dssi'))); row('luminosity dropped','single',ad1,ad2,(one,one))
cp=json.load(open(O5+'cutpop.json'))
for n,v in cp.items():
    if n in('base','periods 100-2500 d added','imaging dropped','dark share 1.0') or ', ' in n or 'flat +' in n: continue
    R.append(dict(n=n,kind='single',c1=v[0],c2=v[1],ul=max(v[2:4])))
D=lams(L3.controls('dark')); x1,x2=a1(sv1['x2']),s2t('x2')
row('dark companions','stress',ad1,ad2,D); row('dark, errors x2, twins x3','stress',('adopt',x1*tw),('K2SFF',AD,x2*tw),D); row('matched, errors x2, twins x3','stress',('adopt',x1*tw),('K2SFF',AD,x2*tw)); row('matched limit, errors x2, twins x3','stress',('adopt',x1*tw),('K2SFF',AD,x2*tw),(UL,UL)); row('<1", errors x2, twins x3','stress',('adopt',x1*tw),('K2SFF',AD,x2*tw),lams(C['M4 M1 sep<1'])); row('F x2, flat q, 15% twins','stress') if 0 else R.append(dict(n='F x2, flat q, 15% twins',kind='stress',c1=cp['F x2, flat q, 15% twins'][0],c2=cp['F x2, flat q, 15% twins'][1],ul=max(cp['F x2, flat q, 15% twins'][2:4])))
row('no luminosity, twins x3','stress',('adopt',m1*tw),('K2SFF',AD,m2*tw),(one,one)); row('matched, twins x3 (v4 failing case with test)','stress',('adopt',m1*tw),('K2SFF',AD,m2*tw)); row('no luminosity, twins x3, catalog star','stress',('tic',a1(sv1['tic'])*tw),('K2SFF',T,m2*tw),(one,one))
s=[(max(z for z in(r['c1'],r['c2']) if z is not None),r['n']) for r in R if r['kind'] in('single','adopted')]; print('\nTOP single variations',sorted(s,reverse=True)[:8]); print('single variations',len(s),'all <1%:',max(s)[0]<1); print('single variations taken with the 95% limit instead: max',sorted([(r['ul'],r['n']) for r in R if r['kind']=='single' and r['n']!='luminosity dropped'],reverse=True)[:5]); json.dump(R,open(O5+'final.json','w'),indent=1,default=float)

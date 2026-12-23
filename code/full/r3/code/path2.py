"""Second code path for the headline: ev.c evidences (own fold, transit model, priors, Mamajek M-R-L) x surv2.py orbits (Raghavan period law, own epoch-astrometry fit) x windowed-count luminosity ratio."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import json,glob,numpy as np,pandas as pd
R=ROOT+'/r3/'; U=pd.read_csv(R+'out/controls.csv'); A=pd.read_csv(R+'../r2/out/lum_all.csv'); rs=A.r[A['loc']].dropna().values; rh=json.load(open(R+'out/lam.json'))['rh']
mj=pd.read_csv(R+'../r3/out/seq.txt',sep=' ',header=None); 
qc=(np.arange(200)+.5)/200; S=pd.read_csv(R+'out/surv2_main.csv')
def LAM(q,h=.1): # counts of controls with |delta-(rh+dK)|<h among +-0.15 in q; +1 added to the count
    k=np.interp(q,S.q,S.dK_excess); w=abs(U.q-max(q,.55))<.15; n=((abs(U.delta-(rh+k))<h)&w).sum(); return (n+1)/(w.sum()+1)/np.mean(abs(rs-rh)<h)
L=np.array([LAM(q) for q in qc]); L=np.minimum(L,1.5); o={}
def go(tag,lc,m,r):
    F=[json.load(open(f)) for f in sorted(glob.glob(R+f'out/ev/{lc}_{m}_{r}_*.json'))]
    if not F: return
    for l,col,lam in(('imaging only','s_dssi',0),('imaging+astrometry','s_both',0),('adopted','s_both',1)):
        W=np.interp(qc,S.q,S[col]*S.rate)*(L if lam else 1); v=[]
        for f in F: v.append([1.]+[np.exp(f[i]['lnZ']-f[0]['lnZ'])*np.sum(np.array(f[i]['qhist'])*W) for i in(1,2)])
        v=np.array(v); g=lambda a:a[2]/(a[0]*1.00093+a[1]+a[2]); p=[g(a) for a in v]; o[f'{tag} {l}']=g(v.mean(0)); print('%-26s %-20s FPP %.4f%%  sd of mean %.4f  n=%d'%(tag,l,100*g(v.mean(0)),100*np.std(p,ddof=1)/len(p)**.5 if len(p)>1 else 0,len(p)))
print('Lam2 at .5 .55 .6 .7 .8 .9 1',np.round(np.interp([.5,.55,.6,.7,.8,.9,1],qc,L),4))
go('K2SFF','K2SFF',.84,.76); go('EVEREST','EVEREST',.84,.76); go('own pixels','own',.84,.76)
for m,r in((.78,.76),(.9,.76),(.84,.73),(.84,.79),(.9,.730158)): go(f'K2SFF M{m} R{r}','K2SFF',m,r)

F=[json.load(open(f)) for f in glob.glob(R+'out/ev/K2SFF_0.84_0.76_*.json')]
def V(l,sv,L_):
    W=np.interp(qc,sv.q,sv.x*sv.rate)*L_; v=np.array([[1.]+[np.exp(f[i]['lnZ']-f[0]['lnZ'])*np.sum(np.array(f[i]['qhist'])*W) for i in(1,2)] for f in F]).mean(0); o['V '+l]=v[2]/(v[0]*1.00093+v[1]+v[2]); print('V %-24s %.4f%%'%(l,100*o['V '+l]))
S['x']=S.s_both; tw=np.where(qc>.95,3,1); g=lambda t:pd.read_csv(R+f'out/surv2_{t}.csv').assign(x=lambda d:d.s_both)
for t in('x2','lo2','circ','thermal'): V(t,g(t),L)
V('twins x3',S,L*tw); V('no imaging',S.assign(x=S.s_ast),L); V('no astrometry',S.assign(x=S.s_dssi),L); V('no luminosity',S,1.); V('no lum twins x3',S,tw)
Lz=np.load(R+'out/lam.npz')
for k in Lz.files:
    if k not in('qg','rh','adopted'): V('Lam '+k,S,np.interp(qc,Lz['qg'],Lz[k]))
V('STRESS dark+x2+twins',g('x2'),np.interp(qc,Lz['qg'],Lz['dark'])*tw)
o['ratio_STP']=float(np.mean([np.exp(f[2]['lnZ']-f[0]['lnZ']) for f in F])); o['ratio_PTP']=float(np.mean([np.exp(f[1]['lnZ']-f[0]['lnZ']) for f in F])); print(o['ratio_PTP'],o['ratio_STP'])
json.dump(o,open(R+'out/path2.json','w'),indent=1)

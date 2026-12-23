import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys,importlib.util,numpy as np,json,glob
sys.dont_write_bytecode=True; s=importlib.util.spec_from_file_location('f3',ROOT+'/r3/code/fpp3.py'); F=importlib.util.module_from_spec(s); s.loader.exec_module(F)
su,la=F.surv('main'),F.lam('adopted'); L=F.C['adopt']; N=int(L[0]['STP_N']); one=lambda q:np.ones_like(q)
w=lambda x,n,f:np.nan_to_num(np.exp(x[n+'_lnL']+x[n+'_lw']))*(f(x[n+'_q']) if n!='TTP' else 1)
tp=np.mean([w(x,'TTP',one).sum()/N for x in L]); o={}
for n in('TTP','PTP','STP'):
    for l,f in(('no weight',one),('imaging',F.surv('main',(2,))),('imaging+astrometry',su),('all',lambda q:su(q)*la(q))):
        if n=='TTP' and l!='no weight': continue
        W=np.concatenate([w(x,n,f) for x in L]); z=[w(x,n,f).sum()/N for x in L]; o[n+' '+l]=[np.mean(z)/tp,W.sum()**2/(W**2).sum(),W.max()/W.sum(),np.std(z,ddof=1)/np.mean(z)/len(z)**.5]; print(n,l,'Z/ZTP %.3e ESS %.0f max share %.4f sem %.3f'%tuple(o[n+' '+l]))
print('DTP',F.DTP_,'others',F.OTH); S=F.S_['CC_dssi_1']['scen']
for i,n in enumerate(S): z=np.mean([np.exp(F.S_[f'CC_dssi_{k}']['lnZ'][i] or -1e3) for k in range(1,5)])/F.tp_; o['stock '+n]=z; print(n,'%.1e'%z,end='; ')
json.dump(o,open(ROOT+'/r4/out/diag.json','w'),indent=1)
# posterior q of the surviving weight
h=np.zeros(4)
for x in L:
    q=x['STP_q']; v=w(x,'STP',lambda q:su(q)*la(q)); h+=[v[(q>=a)&(q<b)].sum() for a,b in((0,.6),(.6,.8),(.8,.95),(.95,1.01))]
print('\nfinal STP weight by q <.6,.6-.8,.8-.95,>.95',(h/h.sum()).round(3)); st=json.load(open(F.R+'out/stock.json')); v=[100*x['FPP'] for x in st.values()]; print('stock adopted mean sd',np.mean(v),np.std(v,ddof=1),len(v)); a=[]
c=json.load(open(ROOT+'/fpp/seeds.json')); print(str(c)[:300])

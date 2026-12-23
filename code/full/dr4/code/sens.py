import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys; sys.path.insert(0,ROOT+'/dr4/code')
import io,contextlib,json,csv,numpy as np
from fpp import *
R=[r for r in csv.DictReader(l for l in open(__import__('os').path.dirname(__import__('triceratops').__file__)+'/data/mamajek_dwarf_sequence.csv') if l[0]!='#')]
x=np.array([(float(r['Msun']),float(r['M_Ks'])) for r in R if r['M_Ks'] and r['Msun'] and float(r['Msun'])<1.5]); x=x[np.argsort(x[:,0])]; MK=lambda m:np.interp(m,x[:,0],x[:,1])
dK=lambda q,M=.84:2.5*np.log10(1+10**(-.4*(MK(q*M)-MK(M))))
print('dMK(q):',[(q,round(float(dK(q)),3)) for q in(.4,.5,.6,.7,.8,.9,1.)])
res=np.load(D+'/dr4/out/cmd_resid.npy'); print('faint tail of real stars: frac>0.15,.2,.255,.3,.4',[round(float(np.mean(res>v)),5) for v in(.15,.2,.255,.3,.4)])
soft=lambda s,s0=.0446:(lambda q:np.minimum(1,np.exp(-.5*((s0+dK(q))**2-s0**2)/s**2)))
def emp(q):  # share of real GALAH stars whose residual is as faint as the host's primary would have to be, relative to the density at the host (KDE sigma .03)
    k=lambda r:np.mean(np.exp(-.5*((res[None]-np.atleast_1d(r)[:,None])/.03)**2),1); return np.minimum(1,k(.0446+dK(q))/k(.0446))
out={}
def show(l,p,cfg='CC_dssi'):
    r=out[l]=summ(run(p,cfg)); print('%-62s FPP %.3f%%  seeds %.3f-%.3f%%'%(l,100*r['FPP'],100*r['seed_min'],100*r['seed_max']))
def both(l,tag,use=(0,1,2,3),**k): show(l+' | all four',surv(tag,use,**k)); show(l+' | without luminosity',surv(tag,tuple(j for j in use if j!=3),**k))
both('MAIN','main'); both('other orbit draws','seed2')
for t,l in(('uni','flat ecc'),('thermal','thermal ecc'),('circ','circular'),('M075','M*=0.75'),('M093','M*=0.93'),('x2','Gaia errors x2'),('lo2','add pairs with P 100-2500 d'),('tri','TRICERATOPS fluxes in photocentre')): both(l,t)
both('threshold 100','main',(4,1,2,3)); both('twins x3','main',twin=3.)
show('luminosity sigma 0.12 hard 3 sigma',surv('sig12'))
for s in(.085,.12,.15,.2): show(f'luminosity as likelihood, sigma {s}',surv('main',(0,1,2),wt=soft(s)))
show('luminosity as likelihood, real-star scatter',surv('main',(0,1,2),wt=emp))
# likelihood weights for astrometry instead of the hard cut
d=np.load(D+'/dr4/out/surv_main.npz'); W=np.exp(-.5*np.clip(d['info'][:,:,2],0,None))*(~d['keep'][:,:,2]); fr=W.mean(1)*float(d['tot'])
show('astrometry as likelihood, no luminosity',lambda n,q,s:np.interp(q,d['qs'],fr)); show('astrometry+luminosity as likelihoods (.085)',lambda n,q,s:np.interp(q,d['qs'],fr*soft(.085)(d['qs'])))
a,b=surv('main',(0,1,2,3)),surv('main',(1,2,3)); show('20% of astrometric exclusions wrong | all four',lambda n,q,s:.8*a(n,q,s)+.2*b(n,q,s)); a2,b2=surv('main',(0,1,2)),surv('main',(1,2)); show('20% of astrometric exclusions wrong | without luminosity',lambda n,q,s:.8*a2(n,q,s)+.2*b2(n,q,s))
wst=dict(x2='x2'); show('WORST STACK: errors x2, twins x3, lum likelihood sigma .15',surv('x2',(0,1,2),wt=soft(.15),twin=3.))
json.dump(out,open(D+'/dr4/out/fpp_sens.json','w'),indent=1,default=float)
# excluded fraction and what is left (weights: STP evidence)
q=np.concatenate([cap[s]['STP_q'] for s in SD]); w=np.concatenate([np.exp(cap[s]['STP_lnL']) for s in SD]); k=d['keep']; i=np.searchsorted((d['qs'][1:]+d['qs'][:-1])/2,q)
wq=np.bincount(i,w,len(d['qs'])); wq/=wq.sum()
for l,u in(('DSSI',(2,)),('astrometry',(0,)),('RV',(1,)),('luminosity',(3,)),('DSSI+astrometry+RV',(0,1,2)),('all',(0,1,2,3))):
    m=np.zeros(k.shape[:2],bool)
    for j in u: m|=k[:,:,j]
    print('STP companions excluded by',l,'%.2f%%'%(100*np.sum(wq*m.mean(1))))
for l,u in(('DSSI+ast+RV',(0,1,2)),('all',(0,1,2,3))):
    m=np.zeros(k.shape[:2],bool)
    for j in u: m|=k[:,:,j]
    ww=(wq[:,None]*(~m)).ravel(); 
    for c,nm in((0,'a AU'),(1,'sep mas')):
        v=d['info'][:,:,c].ravel(); o=np.argsort(v); cs=np.cumsum(ww[o])/ww.sum(); print(' left after',l,nm,[round(float(v[o][np.searchsorted(cs,p)]),1) for p in(.05,.5,.95)])
    qq=np.repeat(d['qs'],k.shape[1]); o=np.argsort(qq); cs=np.cumsum(ww[o])/ww.sum(); print('   q',[round(float(qq[o][np.searchsorted(cs,p)]),2) for p in(.05,.5,.95)],'share of left with q>.95: %.2f'%(ww[qq>.95].sum()/ww.sum()))
# luminosity-test control: GALAH stars with a second spectral component
G=list(csv.DictReader(open(D+'/dr4/dl/galah_cmp.csv'))); g=lambda c:np.array([float(r[c]) if r[c] not in('','nan') else np.nan for r in G]); C=json.load(open(D+'/dr4/out/cmd.json'))['MKs ruwe<1.2']
r=g('ks_m')+5*np.log10(g('parallax')/100)-.31*g('ebv')-C['locus']-C['slopeT']*(g('teff')-5223.17)/100-C['slopeF']*(g('fe_h')+.2324)/.1
ok=(abs(g('teff')-5223)<120)&(abs(g('fe_h')+.2324)<.15)&(g('ks_msigcom')<.035); sb=ok&np.isfinite(g('rv_comp_2')); print('GALAH SB2-like n',sb.sum(),'resid pct 5,50,95',np.percentile(r[sb],[5,50,95]).round(2),'share as faint as host (>0.0): %.3f, > -0.1: %.3f'%(np.mean(r[sb]>0),np.mean(r[sb]>-.1)))
hi=ok&(g('ruwe')>2); print('RUWE>2 n',hi.sum(),'pct',np.percentile(r[hi],[5,50,95]).round(2))

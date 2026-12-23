"""T7 checks. usage: checks.py ROOT(r5 out folder)"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys,json,glob,numpy as np
from scipy.stats import binomtest,beta,poisson
from scipy.optimize import brentq
from scipy.integrate import quad
O=sys.argv[1]
def share(kF,kU,m=1):   # flat priors; m null searches per star. density of s=F/(F+R): s^kF (1+m s)^-(kU+kF+2)
    f=lambda s:s**kF*(1+m*s)**-(kU+kF+2.); n=quad(f,0,1,epsabs=0)[0]; return [brentq(lambda x:quad(f,0,x,epsabs=0)[0]/n-p,0,1) for p in(.5,.025,.975)]
def jeff(kU):
    f=lambda u:(1+np.sin(u)**2)**-(kU+1.); n=quad(f,0,np.pi/2)[0]; return [np.sin(brentq(lambda x:quad(f,0,x)[0]/n-p,0,np.pi/2))**2 for p in(.5,.025,.975)]
P=lambda v:[round(100*x,3) for x in v]; R={}
R['C15']=share(0,22); R['scr']=share(0,22,2); R['shallow']=share(0,3); R['pooled']=share(0,36); R['jeffreys']=jeff(22); R['jeff_shallow']=jeff(3); R['one_untested']=share(1,22); R['two_untested']=share(2,22); R['fail_t2_only']=share(0,4); R['shallow_target_in']=share(0,4)
for k,v in R.items(): print(k,P(v))
n=22
while 40**(1/(n+1))-1>=.01: n+=1
print('hits needed for upper end:',n,'P(<1%%) k=22: %.3f k=3: %.3f'%tuple((1-1.01**-(k+1))/(1-2.**-(k+1)) for k in(22,3)))
print('campaign rates',22/23266,14/55793,'two-sample p',binomtest(22,36,23266/79059).pvalue,'ratio',22/23266/(14/55793),'as T7 (rate fixed) p',poisson.cdf(14,22/23266*55793))
H=[]
for f in glob.glob(O+'/run/*/vet.jsonl'):
    c=int(f.split('k2fa-c')[1].split('-')[0]); H+=[dict(json.loads(l),c=c) for l in open(f) if '"END"' not in l]
V=[o for o in H if 'tests' in o]; T=249707254
for lab,sel in(('C15 inverted',lambda o:o['c']==15 and o['mode']=='inverted'),('all inverted',lambda o:o['mode']=='inverted'),('all scr',lambda o:o['mode'][:3]=='scr'),('C15 scr',lambda o:o['c']==15 and o['mode'][:3]=='scr')):
    v=[o for o in V if sel(o)]; print(lab,len(v),'fail t2',sum(not o['tests']['t2'] for o in v),'dchi<=-8.92',sum(o['dchi']<=-8.92 for o in v))
j=[o for o in V if o['mode']=='injected' and 20<o['sn']<35 and abs(o['search_P']/o['inj']['P']-1)<.01]; k=sum(not o['tests']['t2'] for o in j); print('inj',len(j),k,sum(o['dchi']<=-8.92 for o in j),'CP',beta.ppf(.025,k,len(j)-k+1),beta.ppf(.975,k+1,len(j)-k)); 
p9=[o for o in j if all(v for a,v in o['tests'].items() if a!='t2')]; print('  passing the other nine',len(p9),sum(not o['tests']['t2'] for o in p9),sum(o['dchi']<=-8.92 for o in p9))
u=[o for o in V if o['c']==15 and o['mode']=='upright' and o['epic']!=T and all(v for a,v in o['tests'].items() if a!='t2')]; print('upright',len(u),'fail t2',sum(not o['tests']['t2'] for o in u),[(o['epic'],round(o['P'],3),int(o['depth']),round(o['dchi'],1),o['tests']['t2']) for o in sorted(u,key=lambda o:o['depth'])])
for r in(8/156,6/156):
  for f in(.25,.5,19/37): o=R['C15'][0]/(1-R['C15'][0])*f/r; print('real fail %.3f false fail %.2f -> %.1f%%'%(r,f,100*o/(1+o)), 'range',[round(100*(lambda z:z/(1+z))(x/(1-x)*f/r),2) for x in R['C15'][1:]])
json.dump({k:v for k,v in R.items()},open(sys.argv[2],'w'),indent=1)

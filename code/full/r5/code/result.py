"""posterior of P(false | passes). usage: result.py  (reads out/run/k2fa-cN-S/{search.csv,vet.jsonl})"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import glob,json,sys,numpy as np
B=ROOT+'/r5/'; TG=249707254
def post(kF,nF,kU,nU,a=1.,M=400000,seed=1):
    """kF false hits in nF null searches; kU upright hits in nU stars; lamU=lamF+lamR, priors lam^(a-1). Null posterior by quantiles times a grid in lamR."""
    g=np.random.default_rng(seed); 
    F=g.gamma(kF+a,1/nF,M); 
    lR=np.linspace(-12,np.log((kU+8*np.sqrt(kU+1)+10)/nU),800); r=np.exp(lR); f=np.quantile(F,(np.arange(600)+.5)/600); FF,RR=np.meshgrid(f,r); LU=FF+RR; L=kU*np.log(LU*nU)-LU*nU; L=np.exp(L-L.max())*RR**a; q=(FF/LU).ravel(); p=L.ravel(); o=np.argsort(q); c=np.cumsum(p[o])/p.sum(); return [float(np.interp(v,c,q[o])) for v in(.5,.025,.975)]
def load(c):
    n={}; H=[]; st={}
    for d in sorted(glob.glob(B+f'out/run/k2fa-c{c}-*')):
        s=open(d+'/search.csv').read().splitlines(); assert s[-1]=='END',d
        for l in s[:-1]:
            v=l.split(','); st[v[1]]=st.get(v[1],0)+(v[1]!='ok' or v[2]=='upright')
            if v[1]=='ok': n[v[2]]=n.get(v[2],0)+1
        v=[json.loads(l) for l in open(d+'/vet.jsonl')]; assert v[-1].get('END'),d; H+=v[:-1]
    return n,H,st
def passed(o,drop=(),t10=False): return 'tests' in o and all(v for k,v in o['tests'].items() if k not in drop and (t10 or k!='t10'))
if __name__=='__main__':
    D={c:load(c) for c in(15,14,6) if glob.glob(B+f'out/run/k2fa-c{c}-*')}; out={}
    T=[o for o in D[15][1] if o['epic']==TG and o['mode']=='upright']; print('TARGET',T); tf=[k for k,v in (T[0].get('tests',{}) if T else {}).items() if not v]; print('target fails',tf)
    for lab,cs in(('C15',(15,)),('C14+C6',(14,6)),('all',(15,14,6))):
        n={}; H=[]
        for c in cs:
            if c in D:
                for k,v in D[c][0].items(): n[k]=n.get(k,0)+v
                H+=D[c][1]
        if not n: continue
        print('\n==',lab,n,D[cs[0]][2]); 
        for dl,mx in(('all depths',1e9),('depth<2500',2500)):
            for tl,kw in(('tests 1-9',{}),('tests 1-10',dict(t10=True)),('tests the target passes',dict(drop=tuple(tf),t10=True))):
                K=lambda m,x=False:sum(o['mode'].startswith(m) and passed(o,**kw) and o['depth']<mx and not(x and o['epic']==TG) for o in H)
                U,I,Sc=K('upright',True),K('inverted'),K('scramble'); nS=n.get('scramble1',0)+n.get('scramble2',0); r={'counts':(U,I,Sc)}
                r['inverted']=post(I,n['inverted'],U,n['upright']); r['scrambled']=post(Sc,nS,U,n['upright']); r['inverted, target in']=post(I,n['inverted'],K('upright'),n['upright']); r['inverted, Jeffreys']=post(I,n['inverted'],U,n['upright'],.5); out[f'{lab}|{dl}|{tl}']=r; print(dl,'|',tl,'| upright %d inverted %d scrambled %d'%(U,I,Sc),{k:np.round(np.array(v)*100,3).tolist() for k,v in r.items() if k!='counts'})
        for m in('upright','inverted','scramble','injected'):
            h=[o for o in H if o['mode'].startswith(m)]; t=[o for o in h if 'tests' in o]; print(m,'raw hits',len(h),'vettable',len(t),'not vettable',{b:sum(o.get('bad','')[:9]==b for o in h) for b in {o['bad'][:9] for o in h if 'bad' in o}},'pass each',{k:sum(o['tests'][k] for o in t) for k in (t[0]['tests'] if t else {})},'pass 1-9',sum(passed(o) for o in t))
        h=[o for o in H if o['mode']=='injected' and 'inj' in o and abs(o['search_P']/o['inj']['P']-1)<.01]; print('injections: made',n.get('injected'),'recovered at P',len(h),'pass 1-9 of vettable',sum(passed(o) for o in h),'/',sum('tests' in o for o in h))
    json.dump(out,open(B+'out/result.json','w'),indent=1)

"""pre-launch check with injections only: 60 already searched module-13 stars that gave no hit; the target and all r3 hits are excluded. No upright/inverted result is computed."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys,json,numpy as np,pandas as pd,time; sys.path.insert(0,ROOT+'/r5/code'); import k2fa as K
f=pd.read_csv(ROOT+'/r3/out/fa.csv',header=None).drop_duplicates(0); f[2]=pd.to_numeric(f[2],errors='coerce'); f[7]=pd.to_numeric(f[7],errors='coerce'); f[1]=pd.to_numeric(f[1],errors='coerce'); f=f[(f[2]<12)&(f[7]<12)&(f[1]<400)&(f[0]!=249707254)]; ids=f.sample(int(sys.argv[1]),random_state=int(sys.argv[2]))[0].tolist()
al,pos=K.targets(15); print('listed',len(al)); xy=np.radians(pos); u=np.column_stack([np.cos(xy[:,1])*np.cos(xy[:,0]),np.cos(xy[:,1])*np.sin(xy[:,0]),np.sin(xy[:,1])]); R=[]; cache={}
def raw(e):
    if e not in cache: cache[e]=K.sff_txt(15,e)
    return cache[e]
ts=tv=0; N=0; out=open(ROOT+'/r5/out/dev'+sys.argv[2]+'.jsonl','w')
for e in ids:
    z=raw(e)
    if z is None or len(z[0])<1500: continue
    N+=1; q,inj=K.inject(e,z[0]); m=dict(sign=1,inj=inj); a=time.time(); t,y=K.apply(*z,m); g=K.grid(t,y); b,s=K.search(g[1],g[2]); ts+=time.time()-a
    if not(b[0]>20 and b[3]>=6): continue
    i=np.where(al==e)[0][0]; o=np.argsort(-(u@u[i])); o=o[al[o]!=e][:20]; a=time.time()
    try: r=K.vet(15,e,t,y,b[1],b[2],m,[int(v) for v in al[o]],raw)
    except Exception as x: import traceback; traceback.print_exc(); continue
    tv+=time.time()-a; r['inj']=q; r['ssn']=b[0]; r['match']=abs(b[1]/q['P']-1)<.01
    if 'bad' not in r: r['tests']={k:bool(v) for k,v in K.tests(r).items()}
    out.write(json.dumps(r,default=float)+'\n'); out.flush(); R.append(r)
print('stars',N,'recovered hits',len(R),'P match',sum(r['match'] for r in R),'bad',[r['bad'] for r in R if 'bad' in r],'search s %.2f vet s %.1f'%(ts/N,tv/max(len(R),1)))
G=[r for r in R if 'tests' in r and r['match']]; print({k:'%d/%d'%(sum(r['tests'][k] for r in G),len(G)) for k in G[0]['tests']},'all 1-9:',sum(all(v for k,v in r['tests'].items() if k!='t10') for r in G),'thruster share',[round(r['thr'],2) for r in G][:12],'p_thr',[round(r['p_thr'],2) for r in G][:12])
for r in G:
    if not all(r['tests'].values()): print([k for k,v in r['tests'].items() if not v],{k:round(float(r[k]),3) for k in('sn','ssn','dchi','minev','nev','p_eq','oe','T','tau','p_arc','p_thr','nb','ev_ratio','ev_sn','ev_min','opp','depth')},'inj T %.1f d %.0f'%(r['inj']['T']*24,r['inj']['dep']*1e6))

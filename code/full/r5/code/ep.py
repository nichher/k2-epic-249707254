"""epoch astrometry of control pairs and unselected field stars; keeps only fit statistics (resumable)"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys,os,subprocess,json,numpy as np,pandas as pd; sys.dont_write_bytecode=True; sys.path.insert(0,ROOT+'/dr4/code'); from common import *
from concurrent.futures import ThreadPoolExecutor as X
R=ROOT+'/r5/out/'; O=R+'epstat.csv'; L=pd.read_csv(R+'ep_ids.csv',dtype=str); done=set(l.split(',')[0] for l in open(O)) if os.path.exists(O) else set(); jt=Star(f'{D}/dl/EPOCH_ASTROMETRY_{SID}.csv').j
STOP=1797958800   # 2026-12-22 17:00 UTC
import time
def go(a):
    if time.time()>STOP: return ''
    s,t=a; f=f'{TMP}/ep_{s}.csv'
    for _ in range(4):
        c=subprocess.run(['curl','-sS','-m','170',f'https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{s}&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&RELEASE=Gaia+DR4&FORMAT=csv&DATA_STRUCTURE=DATAMODEL_STANDARD','-o',f,'-w','%{http_code}'],capture_output=True,text=True).stdout
        if c=='200': break
    else: return f'{s},{t},http{c}'
    try: z=Star(f,jit=jt); r=f'{s},{t},ok,{z.n},{z.c5:.2f},{z.chi2_raw:.2f},{z.accel():.2f},{z.x[4]:.5f},{np.median(z.e0):.4f},{z.t.min():.3f},{z.t.max():.3f}'
    except Exception as e: r=f'{s},{t},{type(e).__name__}'
    os.path.exists(f) and os.remove(f); return r
J=[(a,b) for a,b in zip(L.id,L.t) if a not in done]; print(len(J),'jitter',jt,flush=True)
with X(3) as p,open(O,'a') as o:
    for r in p.map(go,J): r and o.write(r+'\n'); o.flush()
print('done',flush=True)

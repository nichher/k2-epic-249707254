import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys, json, numpy as np
sys.path.insert(0, ROOT+'/external/roman_val/code')
from fppv import pool_lnZ, jackknife_fpp, fpp_from_lnZ
r = json.load(open(ROOT+'/fpp/seeds.json')); out = {}
for c in ('noCC', 'CC_dssi'):
    v = sorted([x for k, x in r.items() if k != 'meta' and x['config'] == c], key=lambda x: x['seed'])
    Z = np.array([[z if z is not None else -np.inf for z in x['lnZ']] for x in v]); scen = v[0]['scen']
    F, NF, p = fpp_from_lnZ(pool_lnZ(Z)); jf, jn = jackknife_fpp(Z) if len(v) >= 3 else (np.nan, np.nan)
    sc = {}
    for s_, q in zip(scen, p): sc[s_] = sc.get(s_, 0) + float(q)
    fs = [x['FPP'] for x in v]
    out[c] = dict(n_seeds=len(v), seeds=[x['seed'] for x in v], FPP_seeds=[round(x, 4) for x in fs], NFPP_seeds=[x['NFPP'] for x in v],
                  FPP_pooled=round(F, 4), NFPP_pooled=NF, FPP_LOO_max=round(jf, 4), NFPP_LOO_max=jn, FPP_seed_min=min(fs), FPP_seed_max=max(fs),
                  FPP_seed_std=float(np.std(fs, ddof=1)) if len(fs) > 1 else None, scen_pooled={k: round(q, 4) for k, q in sorted(sc.items(), key=lambda x: -x[1])[:6]})
    print(c, json.dumps(out[c]))
json.dump(out, open(ROOT+'/fpp/pooled.json', 'w'), indent=1)

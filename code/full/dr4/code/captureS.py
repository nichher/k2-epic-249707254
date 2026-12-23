"""Multi-seed TRICERATOPS FPP/NFPP for EPIC 249707254 (K2 C15).
Same inputs as k2final_code/fpp_k2.py (K2SFF fold, 30-min bins, pipeline aperture, dilution_corrected=False),
but: N draws per seed, NSEED seeds, common random numbers for the noCC and CC configs, per-seed lnZ stored,
pooled FPP (= one run with NSEED*N draws) and leave-one-seed-out (jackknife) FPP via roman_val fppv functions.
Resumable: results in fpp/seeds.json (one entry per config/seed).
usage: python3 -I fpp_ms.py   env NDRAW (1e6), NSEED (8)"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys, os, json, time, contextlib, io, warnings
warnings.filterwarnings('ignore')
import numpy as np
sys.path.insert(0, ROOT+'/external/k2final_code'); sys.path.insert(1, ROOT+'/external/roman_val/code')
from ephem import load, prep
from fppv import pool_lnZ, jackknife_fpp, fpp_from_lnZ
W = ROOT+''; OUT = f'{W}/dr4/out/capS.json'
epic, camp, ra, dec = 249707254, 15, 233.73564, -19.135016
N = int(float(os.environ.get('NDRAW', '1e6'))); NSEED = int(os.environ.get('NSEED', '8'))
CC = [f'{ROOT}/external/k2final_dl/cc/{epic}_gemini_692.csv', f'{ROOT}/external/k2final_dl/cc/{epic}_gemini_880.csv']
CONFIGS = {'CC_dssi': CC}
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
todo = [(s, c) for s in range(1, NSEED + 1) for c in CONFIGS if f'{c}_{s}' not in res]
if not todo:
    print('all done'); sys.exit()
E2 = json.load(open(ROOT+'/external/k2final_dl/ephem2.json'))[str(epic)]
T0, P, T14 = E2['T'], E2['P'], E2['T14']
t, f = load(str(epic), 'K2SFF'); t_, f_ = prep(t, f, P, T0, T14, mask=True)
Wd = max(3 * T14, 0.4); n = np.round((t_ - T0) / P); dt = t_ - (T0 + n * P); w = np.abs(dt) < Wd; dt, fl = dt[w], f_[w]
bw = 30 / 1440; edges = np.arange(-Wd, Wd + bw, bw); idx = np.digitize(dt, edges)
u = np.unique(idx)
bt = np.array([dt[idx == i].mean() for i in u]); bf = np.array([fl[idx == i].mean() for i in u]); cnt = np.array([(idx == i).sum() for i in u])
k = cnt > 2; bt, bf = bt[k], bf[k]
oot = np.abs(bt) > 0.75 * T14; err = float(np.std(bf[oot])); depth = float(1 - np.mean(bf[np.abs(bt) < 0.3 * T14]))
print('fold', len(bt), 'depth', depth * 1e6, 'err', err * 1e6, flush=True)
os.chdir(f'{W}/fpp')
import triceratops.triceratops as tr
import lightkurve as lk
import triceratops.marginal_likelihoods as ml
ST = {}; REC = []
_q, _p, _l = ml.sample_q_companion, ml.lnprior_bound_TP, ml._log_mean_exp
def q_(x, M): ST['q'] = _q(x, M).copy(); return ST['q'].copy()
def p_(M, plx, seps): ST['cap'] = True; ST['seps'] = np.array(seps); ST['MP'] = (float(M), float(plx)); return np.zeros(len(seps))
def l_(x, *a, **k):
    if ST.pop('cap', False):
        m = x > np.max(x) - 25; REC.append(dict(q=ST['q'][m], lnL=x[m], seps=ST['seps'][m], N=len(x), MP=ST['MP']))
    return _l(x, *a, **k)
ml.sample_q_companion, ml.lnprior_bound_TP, ml._log_mean_exp = q_, p_, l_
tpf = lk.KeplerTargetPixelFile(f'{ROOT}/external/k2final_dl/tpf/mastDownload/K2/ktwo{epic}-c15_lc/ktwo{epic}-c15_lpd-targ.fits.gz')
with contextlib.redirect_stdout(io.StringIO()):
    T = tr.target(ID=epic, sectors=np.array([camp]), mission='K2', ra=ra, dec=dec, search_radius=10,
                  trilegal_fname=f'{W}/fpp/{epic}_gaia_background.csv')
mask = tpf.pipeline_mask; tx, ty = tpf.wcs.all_world2pix([[ra, dec]], 0)[0]
rows, cols = np.nonzero(mask); ap = np.array(T.pix_coords[0][0]) + np.vstack([cols - tx, rows - ty]).T
T.calc_depths(tdepth=depth, all_ap_pixels=[ap], dilution_corrected=False)
for c_, v_ in dict(mass=.84, rad=.76, Teff=5210., plx=2.6445).items(): T.stars.loc[T.stars.index[0], c_] = v_
s0 = T.stars.iloc[0]
meta = dict(N=N, depth_ppm=depth * 1e6, err_ppm=err * 1e6, nbins=len(bt), star0={c: float(s0[c]) for c in ('Tmag', 'mass', 'rad', 'Teff', 'plx')},
            nstars=int(len(T.stars)), stars=T.stars[['ID', 'Tmag', 'sep (arcsec)', 'fluxratio', 'tdepth']].head(6).round(5).astype(str).values.tolist())
print(meta, flush=True)
for sd, c in todo:
    t1 = time.time(); np.random.seed(sd); REC.clear()
    with contextlib.redirect_stdout(io.StringIO()):
        T.calc_probs(time=bt, flux_0=bf, flux_err_0=err, P_orb=P, N=N, contrast_curve_file=CONFIGS[c], filt='Vis', verbose=0,
                     exptime=29.4244 / 1440, dilution_corrected=False)
    z = np.array(T.lnZ, float)
    res[f'{c}_{sd}'] = dict(config=c, seed=sd, FPP=float(T.FPP), NFPP=float(T.NFPP), lnZ=[float(x) if np.isfinite(x) else None for x in z],
                            scen=list(T.probs.scenario), sec=round(time.time() - t1))
    assert len(REC) == 2, len(REC)
    np.savez(f'{W}/dr4/out/capS_{sd}.npz', **{f'{n}_{k}': r[k] for n, r in zip(('PTP', 'STP'), REC) for k in r})
    res['meta'] = meta
    json.dump(res, open(OUT + '.tmp', 'w')); os.replace(OUT + '.tmp', OUT)
    print(c, sd, T.FPP, T.NFPP, round(time.time() - t1), flush=True)
print('all done', flush=True)

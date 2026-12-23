"""Search for additional transiting planets in EPIC 249707254 K2 C15 (known transits masked)."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys, json, numpy as np, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0, ROOT+'/external/k2final_code')
from ephem import load
from wotan import flatten
from astropy.timeseries import BoxLeastSquares
W = ROOT+''
tr = json.load(open(f'{W}/data/transit_K2SFF.json')); T0, P = tr['T0'][0], tr['P'][0]; T14 = tr['T14_h'][0] / 24
out = {}
for au in ('K2SFF', 'EVEREST'):
    t, f = load('249707254', au)
    ph = (t - T0 + 0.5 * P) % P - 0.5 * P; m = np.abs(ph) > 1.0 * T14
    t, f = t[m], f[m]
    fl = flatten(t, f, window_length=0.75, method='biweight', break_tolerance=0.5)
    ok = np.isfinite(fl); t, fl = t[ok], fl[ok]
    s = 1.4826 * np.median(np.abs(fl - 1)); k = fl < 1 + 4 * s; t, fl = t[k], fl[k]
    periods = np.exp(np.linspace(np.log(0.5), np.log(40), 30000))
    res = []
    bls = BoxLeastSquares(t, fl, dy=np.full_like(fl, s))
    pw = bls.power(periods, [0.04, 0.08, 0.12, 0.2], objective='snr')
    snr = np.array(pw.power); o = np.argsort(snr)[::-1]
    # SDE-like normalisation
    sde = (snr - np.median(snr)) / np.std(snr)
    tops = []
    for i in o:
        if all(abs(periods[i] / p - 1) > 0.01 for p, *_ in tops):
            st = bls.compute_stats(periods[i], pw.duration[i], pw.transit_time[i])
            tops.append((float(periods[i]), float(pw.depth[i] * 1e6), float(snr[i]), float(sde[i]), float(pw.transit_time[i]), float(pw.duration[i]),
                         int(np.sum(np.array(st['per_transit_count']) > 0))))
        if len(tops) >= 6: break
    # single-event search: box 2-8 h sliding
    singles = []
    for dur in (0.1, 0.2, 0.3):
        for tc in np.arange(t.min() + 0.5, t.max() - 0.5, 0.02):
            inb = np.abs(t - tc) < dur / 2; ref = (np.abs(t - tc) > dur) & (np.abs(t - tc) < dur + 0.5)
            if inb.sum() < 3 or ref.sum() < 10: continue
            dep = np.mean(fl[ref]) - np.mean(fl[inb]); e = s * np.sqrt(1 / inb.sum() + 1 / ref.sum())
            singles.append((tc, dur, dep * 1e6, dep / e))
    singles = np.array(singles); oo = np.argsort(singles[:, 3])[::-1]
    top_s = []
    for i in oo:
        if all(abs(singles[i, 0] - x[0]) > 0.5 for x in top_s): top_s.append(singles[i].round(4).tolist())
        if len(top_s) >= 5: break
    out[au] = dict(sig_ppm=s * 1e6, bls_top=tops, single_top=top_s, single_snr_std=float(np.std(singles[:, 3])))
    print(au, json.dumps(out[au]))
json.dump(out, open(f'{W}/data/bls2.json', 'w'), indent=1)

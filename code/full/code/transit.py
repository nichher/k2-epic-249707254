"""Step 1 for EPIC 249707254: MCMC transit fit, odd/even, per-transit, secondary, phase-0.8 dip.
usage: python3 -I transit.py AUTH(K2SFF|EVEREST) [NSTEP]  -> data/transit_<AUTH>.json, figs/"""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys, json, os, time, numpy as np, warnings
warnings.filterwarnings('ignore')
sys.path.insert(0, ROOT+'/external/k2final_code')
from ephem import load, prep
import batman, emcee
W = ROOT+''; au = sys.argv[1]; NSTEP = int(sys.argv[2]) if len(sys.argv) > 2 else 6000
E2 = json.load(open(ROOT+'/external/k2final_dl/ephem2.json'))['249707254']
T0, P, T14 = E2['T'], E2['P'], E2['T14']
t, f = load('249707254', au); t, f = prep(t, f, P, T0, T14, mask=True)
EXP = 29.4244 / 1440
RHOP = [float(x) for x in os.environ['RHOP'].split(',')] if os.environ.get('RHOP') else None
SUF = '_rhop' if RHOP else ''
n_all = np.round((t - T0) / P); ph = t - (T0 + n_all * P)
sig0 = 1.4826 * np.median(np.abs(f - np.median(f)))
win = np.abs(ph) < 0.6
tw, fw = t[win], f[win]
epochs = np.unique(n_all[win]).astype(int)
print(au, 'points', len(t), 'in windows', len(tw), 'epochs', epochs, 'sig ppm', sig0 * 1e6, flush=True)
G = 6.674e-11
def aRs_from_rho(rho, P):  # rho in g/cc
    return ((G * rho * 1000 * (P * 86400) ** 2) / (3 * np.pi)) ** (1 / 3)
pm = batman.TransitParams(); pm.t0 = T0; pm.per = P; pm.rp = 0.03; pm.a = 30; pm.inc = 89.5; pm.ecc = 0; pm.w = 90; pm.u = [0.5, 0.2]; pm.limb_dark = 'quadratic'
mdl = batman.TransitModel(pm, tw, supersample_factor=7, exp_time=EXP)
def lc(th, tt=None):
    t0, p, k, b, lrho, q1, q2 = th[:7]
    a = aRs_from_rho(np.exp(lrho), p)
    if b >= 1 + k or b < 0 or a <= 1: return None
    pm.t0, pm.per, pm.rp, pm.a = t0, p, k, a
    pm.inc = np.degrees(np.arccos(b / a))
    s = np.sqrt(q1); pm.u = [2 * s * q2, s * (1 - 2 * q2)]
    if tt is None: return mdl.light_curve(pm)
    return batman.TransitModel(pm, tt, supersample_factor=7, exp_time=EXP).light_curve(pm)
def lnp(th):
    t0, p, k, b, lrho, q1, q2, lns = th
    if not (0 < k < 0.2 and 0 <= b < 1 + k and -3 < lrho < 4 and 0 < q1 < 1 and 0 < q2 < 1 and -12 < lns < -5): return -np.inf
    if abs(t0 - T0) > 0.1 or abs(p - P) > 0.05: return -np.inf
    m = lc(th)
    if m is None: return -np.inf
    s2 = np.exp(2 * lns)
    # weak LD prior around Claret Kepler-band values for Teff~5300, logg~4.6 (u1~0.50, u2~0.20), sigma 0.2
    s = np.sqrt(q1); u1, u2 = 2 * s * q2, s * (1 - 2 * q2)
    lp = -0.5 * ((u1 - 0.50) / 0.2) ** 2 - 0.5 * ((u2 - 0.20) / 0.2) ** 2
    if RHOP: lp += -0.5 * ((np.exp(lrho) / 1.41 - RHOP[0]) / RHOP[1]) ** 2
    return lp - 0.5 * np.sum((fw - m) ** 2 / s2 + np.log(s2))
rho0 = np.log(1.7 * 1.41)
x0 = np.array([T0, P, E2['k'], 0.3, rho0, 0.4, 0.35, np.log(sig0)])
nw = 32; rng = np.random.default_rng(42)
p0 = x0 + rng.normal(0, 1, (nw, 8)) * np.array([1e-3, 3e-4, 1e-3, 0.05, 0.05, 0.05, 0.05, 0.05])
p0[:, 3] = np.abs(p0[:, 3])
sam = emcee.EnsembleSampler(nw, 8, lnp)
t1 = time.time(); sam.run_mcmc(p0, NSTEP, progress=False)
try: tau = sam.get_autocorr_time(tol=0)
except Exception: tau = np.full(8, np.nan)
ch = sam.get_chain(discard=NSTEP // 3, thin=10, flat=True)
lpch = sam.get_log_prob(discard=NSTEP // 3, thin=10, flat=True)
best = ch[np.argmax(lpch)]
names = ['T0', 'P', 'k', 'b', 'lnrho', 'q1', 'q2', 'lnsig']
def q(x): a = np.percentile(x, [16, 50, 84]); return [float(a[1]), float(a[2] - a[1]), float(a[1] - a[0])]
out = dict(auth=au, nstep=NSTEP, runtime=round(time.time() - t1), tau=[float(x) for x in tau], acc=float(np.mean(sam.acceptance_fraction)),
           epochs=epochs.tolist(), sig_ppm=sig0 * 1e6)
for i, nme in enumerate(names): out[nme] = q(ch[:, i])
rho = np.exp(ch[:, 4]); out['rho_gcc'] = q(rho); out['rho_solar'] = q(rho / 1.41)
a = aRs_from_rho(rho, ch[:, 1]); out['aRs'] = q(a)
k = ch[:, 2]; b = ch[:, 3]; inc = np.arccos(b / a)
T14s = ch[:, 1] / np.pi * np.arcsin(np.sqrt(np.clip((1 + k) ** 2 - b ** 2, 0, None)) / a / np.sin(inc))
out['T14_h'] = q(T14s * 24); out['depth_k2_ppm'] = q(k ** 2 * 1e6)
for R, tag in ((0.77, 'R077'), (0.73, 'R073')):
    out[f'Rp_Re_{tag}'] = q(k * R * 109.2)
out['frac_b_gt_0.9'] = float(np.mean(b > 0.9)); out['frac_grazing'] = float(np.mean(b > 1 - k))
mb = lc(best); out['model_depth_ppm_best'] = float((1 - mb.min()) * 1e6); out['best'] = best.tolist()
out['chi2_red_best'] = float(np.sum((fw - mb) ** 2) / np.exp(2 * best[7]) / (len(fw) - 8))
np.save(f'{W}/data/chain_{au}{SUF}.npy', ch[::5])
# ---- per-transit / odd-even: depth scale A per epoch with shape fixed at best; timing by shift scan
m0 = 1 - mb; s = np.exp(best[7]); Th = out['T14_h'][0] / 24
nw_ = np.round((tw - best[0]) / best[1]).astype(int)
per = []
for e in epochs:
    sel = nw_ == e
    nin = int((np.abs(tw[sel] - (best[0] + e * best[1])) < 0.5 * Th).sum())
    if nin < 3: continue
    X = np.vstack([np.ones(sel.sum()), -m0[sel]]).T
    c, *_ = np.linalg.lstsq(X, fw[sel], rcond=None); cov = np.linalg.inv(X.T @ X) * s ** 2
    ts = np.linspace(-0.04, 0.04, 161); chi = []
    for dt in ts:
        th = best.copy(); th[0] = best[0] + dt
        mm = 1 - lc(th); X2 = np.vstack([np.ones(sel.sum()), -mm[sel]]).T; c2, *_ = np.linalg.lstsq(X2, fw[sel], rcond=None)
        chi.append(np.sum((fw[sel] - X2 @ c2) ** 2) / s ** 2)
    chi = np.array(chi); i = np.argmin(chi); okk = chi < chi[i] + 1
    per.append(dict(epoch=int(e), A=float(c[1]), sA=float(np.sqrt(cov[1, 1])), n_in=nin,
                    dt_min=float(ts[i] * 1440), sdt_min=float((ts[okk].max() - ts[okk].min()) / 2 * 1440)))
lc(best)  # restore model state
out['per_transit'] = per
A = np.array([p['A'] for p in per]); sA = np.array([p['sA'] for p in per]); wA = 1 / sA ** 2
Am = np.sum(A * wA) / wA.sum(); out['per_transit_chi2'] = float(np.sum((A - Am) ** 2 * wA)); out['per_transit_dof'] = len(A) - 1
odd = np.array([p['epoch'] % 2 == 1 for p in per])
def wm(m): return float(np.sum(A[m] * wA[m]) / wA[m].sum()), float(1 / np.sqrt(wA[m].sum()))
(ao, so), (ae, se) = wm(odd), wm(~odd)
out['odd_even'] = dict(odd=[ao, so], even=[ae, se], diff_sigma=float(abs(ao - ae) / np.hypot(so, se)))
dts = np.array([p['dt_min'] for p in per]); sdts = np.array([max(p['sdt_min'], 1.0) for p in per])
out['ttv_chi2'] = float(np.sum((dts / sdts) ** 2)); out['ttv_rms_min'] = float(np.std(dts))
# ---- secondary eclipse / phase scan over the full LC: box of width T14, local reference
phase = ((t - best[0]) / best[1]) % 1
scan = []
for p0_ in np.arange(0.05, 0.951, 0.0025):
    d = np.abs(((phase - p0_ + 0.5) % 1) - 0.5) * best[1]
    inb = d < Th / 2; ref = (d > Th) & (d < 3 * Th)
    if inb.sum() < 5 or ref.sum() < 10: continue
    dep = np.mean(f[ref]) - np.mean(f[inb]); sd = np.std(f[ref]) * np.sqrt(1 / inb.sum() + 1 / ref.sum())
    scan.append((p0_, dep * 1e6, sd * 1e6, int(inb.sum())))
scan = np.array(scan); snr = scan[:, 1] / scan[:, 2]
i5 = np.argmin(np.abs(scan[:, 0] - 0.5))
out['secondary_phase0.5'] = dict(depth_ppm=float(scan[i5, 1]), err_ppm=float(scan[i5, 2]))
out['phase_scan_max'] = dict(phase=float(scan[np.argmax(snr), 0]), depth_ppm=float(scan[np.argmax(snr), 1]), snr=float(snr.max()))
out['phase_scan_min'] = dict(phase=float(scan[np.argmin(snr), 0]), depth_ppm=float(scan[np.argmin(snr), 1]), snr=float(snr.min()))
out['phase_scan_snr_std'] = float(np.std(snr)); out['phase_scan_snr_mad'] = float(1.4826 * np.median(np.abs(snr - np.median(snr))))
out['sec_3sig_ppm'] = float(max(scan[i5, 1], 0) + 3 * scan[i5, 2])
cyc = np.floor((t - best[0]) / best[1]).astype(int)
sel = (phase > 0.775) & (phase < 0.835); contrib = {}
for e in np.unique(cyc[sel]):
    s_ = sel & (cyc == e); near = (cyc == e) & (phase > 0.70) & (phase < 0.91) & ~s_
    if s_.sum() and near.sum():
        contrib[int(e)] = dict(n=int(s_.sum()), depth_ppm=float((np.mean(f[near]) - np.mean(f[s_])) * 1e6), t_mid=float(np.mean(t[s_])),
                               err_ppm=float(np.std(f[near]) * np.sqrt(1 / s_.sum() + 1 / near.sum()) * 1e6))
out['dip_0.8_by_cycle'] = contrib
json.dump(out, open(f'{W}/data/transit_{au}{SUF}.json', 'w'), indent=1)
np.save(f'{W}/data/phasescan_{au}{SUF}.npy', scan)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(2, 1, figsize=(7, 7))
x = (tw - best[0] - np.round((tw - best[0]) / best[1]) * best[1]) * 24
o = np.argsort(x); ax[0].plot(x, (fw - 1) * 1e6, '.', ms=3, c='0.6'); ax[0].plot(x[o], (mb[o] - 1) * 1e6, 'r-')
bb = np.arange(-14, 14.01, 1.0); ib = np.digitize(x, bb); xb = [x[ib == j].mean() for j in np.unique(ib)]; yb = [(fw[ib == j] - 1).mean() * 1e6 for j in np.unique(ib)]
ax[0].plot(xb, yb, 'ko'); ax[0].set_xlabel('hours from mid-transit'); ax[0].set_ylabel('ppm'); ax[0].set_title(f'EPIC 249707254 {au}')
ax[1].errorbar(scan[:, 0], scan[:, 1], scan[:, 2], fmt='.', ms=2); ax[1].set_xlabel('phase'); ax[1].set_ylabel('box depth ppm')
fig.tight_layout(); fig.savefig(f'{W}/figs/transit_{au}{SUF}.png', dpi=110)
print(json.dumps({k: v for k, v in out.items() if k not in ('per_transit', 'dip_0.8_by_cycle')}), flush=True)
print('per', per); print('dip', contrib)

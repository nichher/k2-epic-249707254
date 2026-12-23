"""Difference-image centroid test for EPIC 249707254 (K2 C15 TPF).
Each in-transit cadence is paired with the K out-of-transit cadences (same transit, within +-1.5 d) whose pointing
(pos_corr1/2) is closest, so the K2 roll is matched. Difference = OOT - IN. Centroid of the mean difference image vs
the mean OOT image centroid; errors from bootstrap over transits and from a null test at random phases."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import sys, json, numpy as np, warnings
warnings.filterwarnings('ignore')
from astropy.io import fits
W = ROOT+''
fn = ROOT+'/external/k2final_dl/tpf/mastDownload/K2/ktwo249707254-c15_lc/ktwo249707254-c15_lpd-targ.fits.gz'
h = fits.open(fn); d = h[1].data; ap = h[2].data
t = d['TIME']; F = d['FLUX'].astype(float); q = d['QUALITY']; p1, p2 = d['POS_CORR1'], d['POS_CORR2']
ok = np.isfinite(t) & (q == 0) & np.isfinite(p1) & np.isfinite(p2) & np.all(np.isfinite(F.reshape(len(t), -1)) | True, axis=1)
t, F, p1, p2 = t[ok], F[ok], p1[ok], p2[ok]
F = np.nan_to_num(F, nan=0.0)
tr = json.load(open(f'{W}/data/transit_K2SFF.json'))
T0, P = tr['T0'][0], tr['P'][0]; T14 = tr['T14_h'][0] / 24
K = 6
from astropy.wcs import WCS
wcs = WCS(h[2].header)
ra, dec = 233.73564, -19.135016
tx, ty = wcs.all_world2pix([[ra, dec]], 0)[0]
mask = (ap & 2) > 0
def diff_for(T0s, scale_in=0.35):
    """returns list of (epoch, diff image, oot image, n_in)"""
    out = []
    for e in range(-5, 8):
        tc = T0s + e * P
        din = np.abs(t - tc)
        inn = np.where(din < scale_in * T14)[0]
        oot = np.where((din > 0.9 * T14) & (din < 1.5))[0]
        if len(inn) < 3 or len(oot) < 30: continue
        D = []; O = []
        for i in inn:
            dd = np.hypot(p1[oot] - p1[i], p2[oot] - p2[i]); j = oot[np.argsort(dd)[:K]]
            o = F[j].mean(0); D.append(o - F[i]); O.append(o)
        out.append((e, np.mean(D, 0), np.mean(O, 0), len(inn)))
    return out
def cen(img, m):
    y, x = np.mgrid[:img.shape[0], :img.shape[1]]
    w = np.where(m, img, 0)
    return np.array([np.sum(w * x) / np.sum(w), np.sum(w * y) / np.sum(w)])
# use a 5x5-ish box around the target for centroiding (the pipeline mask, grown by one pixel)
from scipy.ndimage import binary_dilation
mbox = binary_dilation(mask, iterations=1)
res = diff_for(T0)
D = np.mean([r[1] for r in res], 0); O = np.mean([r[2] for r in res], 0)
off = cen(D, mbox) - cen(O, mbox)
rng = np.random.default_rng(1); boots = []
for _ in range(2000):
    ii = rng.integers(0, len(res), len(res))
    Db = np.mean([res[i][1] for i in ii], 0); Ob = np.mean([res[i][2] for i in ii], 0); boots.append(cen(Db, mbox) - cen(Ob, mbox))
boots = np.array(boots)
# null: same machinery at random phase offsets (no transit), scaled to the real depth is not needed: centroid of noise is undefined,
# so instead inject: report the depth-weighted SNR of the difference image at the target pixel
per = [dict(epoch=int(r[0]), n_in=r[3], off_px=(cen(r[1], mbox) - cen(r[2], mbox)).round(3).tolist()) for r in res]
# per-pixel depth map (diff / oot) and its significance using epoch scatter
Dst = np.array([r[1] for r in res]); sD = Dst.std(0, ddof=1) / np.sqrt(len(res))
snrmap = D / np.where(sD > 0, sD, np.inf)
ipk = np.unravel_index(np.argmax(snrmap * mbox), D.shape)
# fractional depth in the aperture
dep_ap = float(D[mask].sum() / O[mask].sum())
# PSF-fit-free check: correlation of D with O (if the transit is on the target, D ~ depth*O)
m2 = mbox & (O > 0)
coef = np.polyfit(O[m2], D[m2], 1); resid = D[m2] - np.polyval(coef, O[m2])
out = dict(n_transits=len(res), offset_px=off.tolist(), offset_arcsec=(off * 3.98).tolist(), offset_sig_px=boots.std(0).tolist(),
           offset_sigma=float(np.hypot(*(off / boots.std(0)))), target_pix=[float(tx), float(ty)], oot_centroid=cen(O, mbox).tolist(),
           diff_centroid=cen(D, mbox).tolist(), peak_snr_pixel=[int(ipk[1]), int(ipk[0])], peak_snr=float(snrmap[ipk]),
           brightest_oot_pixel=[int(np.unravel_index(np.argmax(O * mbox), O.shape)[1]), int(np.unravel_index(np.argmax(O * mbox), O.shape)[0])],
           depth_in_aperture_ppm=dep_ap * 1e6, D_vs_O_slope_ppm=float(coef[0] * 1e6),
           D_vs_O_corr=float(np.corrcoef(O[m2], D[m2])[0, 1]), resid_rms_over_D_rms=float(resid.std() / D[m2].std()), per_transit=per)
json.dump(out, open(f'{W}/data/diffimg.json', 'w'), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != 'per_transit'}, indent=0)); print(per)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 3, figsize=(12, 4))
for a, im, ttl in zip(ax, (O, D, snrmap), ('OOT', 'OOT-IN', 'diff SNR')):
    a.imshow(im, origin='lower'); a.plot(tx, ty, 'r+', ms=12); a.contour(mask, [0.5], colors='w'); a.set_title(ttl)
fig.savefig(f'{W}/figs/diffimg.png', dpi=100)
# ---- shift fit: D ~ a * O shifted by (dx,dy) (OOT image as empirical PSF), chi2 with per-pixel errors from epoch scatter
from scipy.ndimage import shift as nshift
m3 = binary_dilation(mask, iterations=2) & (O > 0.02 * O.max())
sig = np.where(sD > 0, sD, np.median(sD[sD > 0]))
def shiftfit(Dimg, sg):
    best = None; grid = np.arange(-1.5, 1.51, 0.05); chi = np.zeros((len(grid), len(grid)))
    for i, dy in enumerate(grid):
        for j, dx in enumerate(grid):
            S = nshift(O, (dy, dx), order=3, mode='nearest')[m3]; w = 1 / sg[m3] ** 2
            a = np.sum(w * S * Dimg[m3]) / np.sum(w * S * S); chi[i, j] = np.sum(w * (Dimg[m3] - a * S) ** 2)
    i, j = np.unravel_index(np.argmin(chi), chi.shape); okk = chi < chi.min() + 2.3
    yy, xx = np.meshgrid(grid, grid, indexing='ij')
    return dict(dx=float(grid[j]), dy=float(grid[i]), dx_1sig=[float(xx[okk].min()), float(xx[okk].max())], dy_1sig=[float(yy[okk].min()), float(yy[okk].max())],
                chi2_min=float(chi.min()), chi2_at0=float(chi[np.argmin(np.abs(grid)), np.argmin(np.abs(grid))]), npix=int(m3.sum()))
sf = shiftfit(D, sig)
sf['offset_arcsec'] = float(np.hypot(sf['dx'], sf['dy']) * 3.98)
# null calibration: same machinery at phases with no transit (phase 0.25/0.6/0.7 offsets)
nulls = []
for dph in (0.25, 0.4, 0.6, 0.7):
    rn = diff_for(T0 + dph * P); Dn = np.mean([r[1] for r in rn], 0)
    nulls.append(dict(dphase=dph, max_abs_D_over_sig=float(np.max(np.abs(Dn[m3]) / sig[m3])), D_target_sum=float(Dn[mask].sum())))
sf['nulls'] = nulls; sf['D_target_sum'] = float(D[mask].sum())
out['shiftfit'] = sf
json.dump(out, open(f'{W}/data/diffimg.json', 'w'), indent=1)
print('SHIFTFIT', json.dumps(sf))

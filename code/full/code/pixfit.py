"""Per-pixel transit amplitude map for EPIC 249707254 (K2 C15).
For each pixel and each transit window (+-1.2 d): pixel flux = quadratic(time) + quadratic(pos_corr1,pos_corr2) + amp*template
(template = best-fit transit shape, unit depth), fitted jointly by least squares. Amplitude per pixel combined over transits.
Then the amplitude map is fitted as a*OOT image shifted by (dx,dy) -> where the signal is. Same machinery at null phases."""
import os; ROOT=os.environ.get('EPIC_ROOT','.'); TMP=os.environ.get('EPIC_TMP','/tmp')
import json, numpy as np, warnings, sys
warnings.filterwarnings('ignore')
from astropy.io import fits
from scipy.ndimage import shift as nshift, binary_dilation
sys.path.insert(0, ROOT+'/code')
W = ROOT+''
h = fits.open(ROOT+'/external/k2final_dl/tpf/mastDownload/K2/ktwo249707254-c15_lc/ktwo249707254-c15_lpd-targ.fits.gz')
d = h[1].data; ap = h[2].data
t = d['TIME']; F = d['FLUX'].astype(float); q = d['QUALITY']; p1, p2 = d['POS_CORR1'], d['POS_CORR2']
ok = np.isfinite(t) & (q == 0) & np.isfinite(p1) & np.isfinite(p2)
t, F, p1, p2 = t[ok], np.nan_to_num(F[ok]), p1[ok], p2[ok]
tr = json.load(open(f'{W}/data/transit_K2SFF.json'))
import batman
b = tr['best']; T0, P = b[0], b[1]
def template(tt, t0):
    G = 6.674e-11; a = ((G * np.exp(b[4]) * 1000 * (P * 86400) ** 2) / (3 * np.pi)) ** (1 / 3)
    pm = batman.TransitParams(); pm.t0 = t0; pm.per = P; pm.rp = b[2]; pm.a = a; pm.inc = np.degrees(np.arccos(b[3] / a)); pm.ecc = 0; pm.w = 90
    s = np.sqrt(b[5]); pm.u = [2 * s * b[6], s * (1 - 2 * b[6])]; pm.limb_dark = 'quadratic'
    m = batman.TransitModel(pm, tt, supersample_factor=7, exp_time=29.4244 / 1440).light_curve(pm)
    return (1 - m) / (1 - m.min())
mask = (ap & 2) > 0
O = np.median(F, 0)
def ampmap(t0):
    A = np.zeros((0,) + O.shape);
    num = np.zeros(O.shape); den = np.zeros(O.shape); per = []
    for e in range(-5, 8):
        tc = t0 + e * P; w = np.abs(t - tc) < 1.2
        if w.sum() < 60 or (np.abs(t[w] - tc) < 0.05).sum() < 2: continue
        tt = t[w] - tc; x1 = p1[w] - p1[w].mean(); x2 = p2[w] - p2[w].mean()
        tm = template(t[w], tc)
        X = np.vstack([np.ones_like(tt), tt, tt ** 2, x1, x2, x1 ** 2, x2 ** 2, x1 * x2, -tm]).T
        Y = F[w].reshape(w.sum(), -1)
        c, *_ = np.linalg.lstsq(X, Y, rcond=None); r = Y - X @ c
        s2 = (r ** 2).sum(0) / (len(tt) - X.shape[1]); cov = np.linalg.inv(X.T @ X)[-1, -1]
        amp = c[-1].reshape(O.shape); var = (s2 * cov).reshape(O.shape)
        num += amp / var; den += 1 / var; per.append(amp)
    return num / den, 1 / np.sqrt(den), np.array(per)
Amp, sAmp, per = ampmap(T0)
m3 = binary_dilation(mask, iterations=2) & (O > 0.01 * O.max())
def shiftfit(Dimg, sg):
    grid = np.arange(-2.0, 2.01, 0.05); chi = np.zeros((len(grid), len(grid))); aa = np.zeros_like(chi)
    w = 1 / sg[m3] ** 2
    for i, dy in enumerate(grid):
        for j, dx in enumerate(grid):
            S = nshift(O, (dy, dx), order=3, mode='nearest')[m3]
            a = np.sum(w * S * Dimg[m3]) / np.sum(w * S * S); chi[i, j] = np.sum(w * (Dimg[m3] - a * S) ** 2); aa[i, j] = a
    i, j = np.unravel_index(np.argmin(chi), chi.shape); okk = chi < chi.min() + 2.3
    yy, xx = np.meshgrid(grid, grid, indexing='ij'); i0 = np.argmin(np.abs(grid))
    return dict(dx=float(grid[j]), dy=float(grid[i]), dx_1sig=[float(xx[okk].min()), float(xx[okk].max())], dy_1sig=[float(yy[okk].min()), float(yy[okk].max())],
                chi2_min=float(chi.min()), chi2_at0=float(chi[i0, i0]), npix=int(m3.sum()), depth_ppm_at_best=float(aa[i, j] * 1e6), depth_ppm_at0=float(aa[i0, i0] * 1e6))
sf = shiftfit(Amp, sAmp)
sf['offset_arcsec'] = float(np.hypot(sf['dx'], sf['dy']) * 3.98)
sf['ap_depth_ppm'] = float(Amp[mask].sum() / O[mask].sum() * 1e6); sf['ap_depth_err_ppm'] = float(np.sqrt((sAmp[mask] ** 2).sum()) / O[mask].sum() * 1e6)
sf['snr_peak_pixel'] = np.unravel_index(np.argmax(Amp / sAmp), O.shape)[::-1]; sf['snr_peak_pixel'] = [int(x) for x in sf['snr_peak_pixel']]
sf['brightest_pixel'] = [int(x) for x in np.unravel_index(np.argmax(O), O.shape)[::-1]]
sf['max_snr'] = float((Amp / sAmp).max())
# per-transit centroid of the amplitude map (inside the mask only), and chi2 of amplitude vs PSF-shape at zero shift
nulls = []
for dph in (0.2, 0.3, 0.4, 0.6, 0.7, 0.9):
    An, sAn, _ = ampmap(T0 + dph * P)
    nulls.append(dict(dphase=dph, ap_depth_ppm=float(An[mask].sum() / O[mask].sum() * 1e6), max_snr=float(np.max(np.abs(An / sAn)[m3]))))
sf['nulls'] = nulls
from astropy.wcs import WCS
tx, ty = WCS(h[2].header).all_world2pix([[233.73564, -19.135016]], 0)[0]
sf['target_pix'] = [float(tx), float(ty)]
y, x = np.mgrid[:O.shape[0], :O.shape[1]]
sf['oot_centroid_mask'] = [float((O * mask * x).sum() / (O * mask).sum()), float((O * mask * y).sum() / (O * mask).sum())]
Ap = np.clip(Amp, 0, None) * mask
sf['amp_centroid_mask'] = [float((Ap * x).sum() / Ap.sum()), float((Ap * y).sum() / Ap.sum())]
json.dump(sf, open(f'{W}/data/pixfit.json', 'w'), indent=1)
print(json.dumps(sf))
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(1, 3, figsize=(12, 4))
for a, im, ttl in zip(ax, (O, Amp, Amp / sAmp), ('median image', 'transit amplitude e/s', 'amplitude SNR')):
    a.imshow(im, origin='lower'); a.plot(tx, ty, 'r+', ms=12); a.contour(mask, [0.5], colors='w'); a.set_title(ttl)
fig.savefig(f'{W}/figs/pixfit.png', dpi=100)

"""read Gaia DR4 epoch astrometry and velocities; Kepler solver"""
import csv, math, os, sys
import numpy as np
csv.field_size_limit(10**7)
T0 = 7.5 * 365.25   # J2017.5 in days from J2010.0
D = os.path.join(sys.argv[1], "data") if len(sys.argv) > 1 else "data"
def arr(s): return np.array([float(x) if x.strip() not in ('', 'null') else np.nan for x in s.strip('()').split(',')])
def boo(s): return np.array([x.strip() == 'true' for x in s.strip('()').split(',')])
def kepler(M, e):
    M = np.mod(M + np.pi, 2 * np.pi) - np.pi
    E = M + 0.85 * e * np.sign(np.sin(M))
    for _ in range(12):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E
def load_ast(p):
    out = []
    for r in csv.DictReader(open(p)):
        y, s, u = arr(r['centroid_pos_al']), arr(r['centroid_pos_error_al']), boo(r['used_by_agis_al'])
        psi = arr(r['scan_pos_angle']); t = arr(r['obs_time_tcb'])
        g = u & np.isfinite(y) & np.isfinite(s) & (s > 0); g[0] = False
        if g.sum() < 3 or r['blended'] == 'true' or r['multipeak'] == 'true' or not r['parallax_factor_al']: continue
        med = np.median(y[g]); mad = 1.4826 * np.median(np.abs(y[g] - med)) + 1e-3
        g &= np.abs(y - med) < 5 * max(mad, np.median(s[g]))
        w = 1 / s[g]**2
        out.append((np.mean(t[g]) / 86400e9 + float(r['obs_time_bary_corr'] or 0) / 86400e9 - T0, np.sum(w * y[g]) / w.sum(),
                    w.sum()**-0.5, math.radians(np.mean(psi[g])), float(r['parallax_factor_al'])))
    return np.array(sorted(out)).T
def rvload(p):
    o = []
    for r in csv.DictReader(open(p)):
        if r['rv_validity_flag'] != 'true' or not r['radial_velocity']: continue
        o.append((float(r['obs_time_rv']) - T0, float(r['radial_velocity']), float(r['radial_velocity_error'])))
    o = np.array(sorted(o)).T if o else np.zeros((3, 0))
    if o.shape[1] > 5:
        for _ in range(3):
            m = np.median(o[1]); s = 1.4826 * np.median(np.abs(o[1] - m)); o = o[:, np.abs(o[1] - m) < np.maximum(5 * s, 5 * o[2])]
    return o
if __name__ == '__main__':
  for line in open(os.path.join(D, 'ids.txt')): pass

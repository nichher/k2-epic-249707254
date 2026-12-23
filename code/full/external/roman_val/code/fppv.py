"""pool the evidences of several TRICERATOPS seeds"""
import numpy as np
SCEN_PLANET = (0, 3, 9)   # TP, PTP, DTP


def pool_lnZ(lnZ_seeds):
    """lnZ_seeds: (nseed, nscen) per-seed log-evidences (each a log-mean over N draws). Returns the log of the mean of
    the per-seed evidences, i.e. the estimate from all nseed*N draws pooled. -inf rows/entries are handled."""
    a = np.asarray(lnZ_seeds, float)
    m = np.max(np.where(np.isfinite(a), a, -np.inf), axis=0)
    out = np.full(a.shape[1], -np.inf)
    ok = np.isfinite(m)
    with np.errstate(over='ignore', invalid='ignore'):
        out[ok] = m[ok] + np.log(np.mean(np.where(np.isfinite(a[:, ok]), np.exp(a[:, ok] - m[ok]), 0.0), axis=0))
    return out


def jackknife_fpp(lnZ_seeds):
    """Leave-one-seed-out pooled FPP/NFPP (max over the left-out seed): a result that hinges on one seed's lucky draw fails.
    Needs >=3 seeds; with fewer returns (nan, nan)."""
    a = np.asarray(lnZ_seeds, float)
    if a.shape[0] < 3: return float('nan'), float('nan')
    r = [fpp_from_lnZ(pool_lnZ(np.delete(a, i, axis=0)))[:2] for i in range(a.shape[0])]
    return max(x[0] for x in r), max(x[1] for x in r)


def fpp_from_lnZ(lnZ):
    """Same normalisation as TRICERATOPS calc_probs: probs = softmax(lnZ); FPP = 1 - p[TP,PTP,DTP]; NFPP = sum p[15:]."""
    lnZ = np.asarray(lnZ, float)
    if not np.isfinite(lnZ).any(): return float('nan'), float('nan'), np.full(lnZ.shape, np.nan)
    p = np.exp(lnZ - np.max(lnZ[np.isfinite(lnZ)])); p[~np.isfinite(p)] = 0.0; p /= p.sum()
    return float(1 - p[list(SCEN_PLANET)].sum()), float(p[15:].sum()) if len(p) > 15 else 0.0, p

#!/usr/bin/env python3
"""Download the two public light curves of EPIC 249707254 from the MAST archive.

usage: python3 get_lightcurves.py OUT_DIR

Writes OUT_DIR/K2SFF.csv and OUT_DIR/EVEREST.csv with two columns: time (BJD - 2454833)
and flux divided by its median. Needs numpy, astropy and requests.
K2SFF: Vanderburg & Johnson (2014). EVEREST: Luger et al. (2018).
"""
import io
import sys
from pathlib import Path

import numpy as np
import requests
from astropy.io import fits

BASE = "https://archive.stsci.edu/hlsps/"
K2SFF = BASE + "k2sff/c15/249700000/07254/hlsp_k2sff_k2_lightcurve_249707254-c15_kepler_v1_llc-default-aper.txt"
EVEREST = BASE + "everest/v2/c15/249700000/07254/hlsp_everest_k2_llc_249707254-c15_kepler_v2.0_lc.fits"
NOT_ERRORS = 1048576 | 16384 | 8192 | 524288 | 2**22 | 2**23 | 2**24 | 2**25  # quality flags that are ignored


def get(url):
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    return r.content


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    lines = get(K2SFF).decode().splitlines()[1:]
    a = np.array([[float(v) for v in l.split(",")[:2]] for l in lines if "," in l])
    d = fits.open(io.BytesIO(get(EVEREST)))[1].data
    t, f = np.array(d["TIME"], float), np.array(d["FLUX"], float)
    good = np.isfinite(t + f) & ((np.array(d["QUALITY"]).astype(np.int64) & ~NOT_ERRORS) == 0)
    for name, t, f in (("K2SFF", *a.T), ("EVEREST", t[good], f[good])):
        np.savetxt(out / f"{name}.csv", np.c_[t, f / np.median(f)], delimiter=",", fmt="%.7f",
                   header="time_bkjd,relative_flux", comments="")
        phase = (t - 3192.4771 + 7.75111) % 15.50222 - 7.75111
        inside, near = abs(phase) < 0.05, (abs(phase) > 0.12) & (abs(phase) < 0.5)
        print(f"{name}: {len(t)} points, mean dip {1e6 * (1 - np.median(f[inside]) / np.median(f[near])):.0f} ppm")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])

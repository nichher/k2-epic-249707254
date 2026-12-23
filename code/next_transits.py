#!/usr/bin/env python3
"""Predict transits of EPIC 249707254 with their errors, for an observer at the center of the Earth.

usage: python3 next_transits.py [START END]     (dates, default 2027-03-10 2027-07-01)

Needs astropy. A site is listed if the star is above 30 degrees and the Sun is
below -12 degrees at mid-transit.
"""
import sys
import warnings

import astropy.units as u
import numpy as np
from astropy.coordinates import AltAz, EarthLocation, SkyCoord, get_sun
from astropy.time import Time
from astropy.utils import iers

iers.conf.auto_download = False
iers.conf.iers_degraded_accuracy = "ignore"
warnings.filterwarnings("ignore")
P, SP, T0, ST = 15.50222, 0.00085, 2458025.4771, 0.0016  # period and mid-transit (BJD) with errors, days
STAR = SkyCoord(233.735470 * u.deg, -19.134972 * u.deg)
SITES = {"Chile": (-30.24, -70.74, 2700), "Hawaii": (19.8, -155.5, 4200), "Australia": (-31.3, 149.1, 1100),
         "South Africa": (-32.4, 20.8, 1800), "Canaries": (28.8, -17.9, 2300)}
start, end = (Time(d).jd for d in (sys.argv[1:3] if len(sys.argv) > 2 else ("2027-03-10", "2027-07-01")))
center = EarthLocation.from_geocentric(0, 0, 0, unit=u.m)
for n in range(int(np.ceil((start - T0) / P)), int((end - T0) / P) + 1):
    bjd = Time(T0 + n * P, format="jd", scale="tdb", location=center)
    t = bjd - bjd.light_travel_time(STAR)
    sites = []
    for name, (lat, lon, h) in SITES.items():
        frame = AltAz(obstime=t, location=EarthLocation(lat=lat * u.deg, lon=lon * u.deg, height=h * u.m))
        if STAR.transform_to(frame).alt.deg > 30 and get_sun(t).transform_to(frame).alt.deg < -12:
            sites.append(name)
    print(t.utc.iso[:16], "UT  +- %.1f h  " % (24 * np.hypot(ST, n * SP)), ", ".join(sites) or "(no listed site)")

# Plan: does Gaia DR4 lower the companion probability of EPIC 249707254? (PRIVATE; written BEFORE any new FPP)
Known when this was written: old FPP 1.64% (all STP); DR4 row checked (RUWE 0.926, excess noise 0, no NSS/RV rows, all as the second AI assistant said);
epoch astrometry (68 used transits, 2015.0-2020.0) and epoch RVs (21 valid) downloaded; single-star fit has chi2 68.6/63, rms 0.045 mas, no acceleration (dchi2 4.4 for 4 terms). No companion simulation and no FPP run yet.

## 1. Companion population = what TRICERATOPS assumes (read in priors.py, marginal_likelihoods.py)
- STP/PTP: mass ratio from sample_q_companion (q^0.3 to 0.3, q^-0.95 above, 5% twins q>0.95, m2 >= 0.1 Msun). Companion rate = lnprior_bound_TP: Moe & Di Stefano 2017 rate, ONLY logP > 3.4 (P > 2500 d, closer pairs assumed to suppress planets), up to the period at the limiting separation, times (0.65+0.35 M). It sets a = separation, no eccentricity, no orientation, total mass 1 Msun.
- I draw logP from the derivative of that same cumulative rate (3.4-8), same q law. TRICERATOPS has no companion eccentricity, so I add p(e) ~ e^0.4 (Moe & Di Stefano, solar type, long P), isotropic orientation, random phase, total mass M*(1+q), M*=0.84.
- m-L: Mamajek M_G for the photocentre; TRICERATOPS' own flux relation for the imaging limits and the light-curve likelihood.

## 2. Detection of each simulated companion
- Astrometry: photocentre orbit, factor q/(1+q) - f/(1+f), put at the 68 real scan times and angles, subtracted from the real data, 5 parameters refitted. EXCLUDED if chi2 rises by > 25 over the no-companion fit (errors carry the jitter that makes the single-star fit reduced chi2 = 1).
- RV: primary's orbit against the 21 epoch RVs with free zero point, dchi2 > 25. (Expected useless beyond 2500 d.)
- DSSI: EXCLUDED if projected separation at 2018-03-31 is beyond TRICERATOPS' own limiting separation for that contrast (both bands). No limit is assumed inside 0.1". NIRC2 not used in the main number (shallower).
- Luminosity: empirical spread of M_G for single-star-sequence stars with the same Teff and [Fe/H]; companion EXCLUDED if star + companion would be brighter than observed at > 3 sigma (sigma = intrinsic spread + parallax + extinction + Teff/[Fe/H] errors).
- RUWE, excess noise, no NSS: NOT used; they come from the same astrometry. Image-shape parameters: NOT used in the main number (no calibrated model); reported only.
## 3. No double counting
TRICERATOPS' prior is replaced, not multiplied: new prior(q) = total rate(3.4<logP<8) x fraction of orbits at that q surviving (astrometry OR RV OR DSSI OR luminosity on the SAME draw). The DSSI curve is not also given to TRICERATOPS. Applied to STP and PTP alike. Background scenarios (DTP, BTP, BEB) keep the old DSSI treatment. TP keeps weight 1.
Check first: the per-draw likelihoods, recorded with the same 8 seeds x 1e6, must return the old 1.64% with TRICERATOPS' own prior.
## 4. Control
Same code on (a) independently known tight binaries (adaptive-optics/masking pairs from Kraus+2016 KOI hosts, similar G), (b) DR4 acceleration/orbit stars with G 13.4-14.4, parallax 2.2-3.2, (c) planet hosts from the same Kraus survey with no companion, (d) random field stars of the same G and parallax with RUWE<1.2. Flag = dchi2 > 25 for adding acceleration + jerk or an orbit-like curve. Need: most of (a),(b) with predicted signal above threshold flagged, >= 90% of (c)/(d) passing. If the control fails, the astrometric exclusion is not used.
## 5. Reporting rule
MAIN NUMBER = pooled FPP with all four constraints above. Report it first, whatever it is, with the ladder (DSSI only, + astrometry, + RV, + luminosity). Then sensitivity: seeds, leave-one-out, eccentricity law, M*, threshold 25->100, errors x2, no luminosity cut, companions with logP 2-3.4 added (no suppression), twin fraction x3, TRICERATOPS fluxes in the photocentre, likelihood weights instead of hard cuts.
"Validated by standard criteria" only if main number < 1%, NFPP < 0.1%, it stays < 1% in every sensitivity case, controls pass, and the signal is reliable (section 6). Otherwise "not validated", saying what fails.
## 6. Signal reliability
Bootstrap/inversion false-alarm test on this light curve, transit count, roll-phase and C15-wide coincidences of the transit times, second pipeline; TESS coverage and expected S/N; ephemeris forward.
AMENDMENT 1 (before any FPP or luminosity residual was computed): the luminosity test uses 2MASS M_Ks as the statistic, not M_G: dust matters 8x less and red companions add more light. M_G is the check. Comparison stars: GALAH DR4 dwarfs, same survey/pipeline as the host's Teff and [Fe/H].

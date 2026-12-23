# R3 plan (PRIVATE). Written before any R3 number was computed. 2026-12-22.
Known beforehand (from r1, dr4, r2): imaging only 1.52-1.64%; +astrometry 0.87% (0.49% with M=.84,R=.76, 4 noisy seeds); +luminosity 0.064%; dark-orbit pass rate 0.44%; worst stack 1.02%; twins x3 without luminosity 1.71%. TRICERATOPS gave NFPP=0 because the G=19.4 star at 12.4" has modelled aperture flux 4e-4.

## Decision rule (given in the brief, fixed)
"Statistically validated" ONLY if FPP<1% AND NFPP<1e-3 in the adopted case AND in every single variation listed below, with stress tests in the abstract. Otherwise "likely planet" throughout, title included. No tuning toward either. Both code paths must satisfy it.

## Adopted case
- Light curve: K2SFF fold as in r1. Star: M=0.84, R=0.76, Teff=5210, parallax 2.704 mas (the paper's own values; r2 used TIC values 0.90/0.73/5262/2.707, which becomes a variation).
- Companion weight, same function for every scenario with a bound companion (PTP, STP; EB versions checked):
  w(q)= F(3.4<logP<8) x S(q) x Lam(q). F = Moe & Di Stefano rate coded in TRICERATOPS. S(q)= share of simulated orbits surviving imaging AND astrometry AND RV on the SAME orbit. It REPLACES the TRICERATOPS weight.
  Lam(q)= p(r_host|companion q)/p(r_host|single). TP has weight 1.
- Lam(q): density ratio, not pass/fail. For each control binary with known q: delta = r - expected shift(q). p(r_host|q) = KDE of delta at r_host + dK(q), bandwidth 0.05 mag, Bayesian +1 pseudo-count spread uniformly over 1.5 mag so it is never 0. p(r_host|single)= KDE of local single stars. Evaluated at the q of every draw (no bins). Controls: GALAH dwarfs (logg>4.2 AND within 0.35 dex of the dwarf logg line at that Teff; reported also without the cut), q>0.4, light seen from both stars. All binaries kept, including disturbed parallaxes.
- NFPP = sum over all resolved stars to 40" of Z(NEB,NEBx2P,NTP)/(sum of all Z), Z from the aperture flux fraction (real mask, empirical PRF of this target incl. wings) times the pixel-position likelihood ratio exp(-dchi2/2), dchi2 divided by the null-phase scatter factor; plus an added term for stars Gaia misses, from Pan-STARRS to 40" and from the background density where Pan-STARRS cannot see.
## Single variations (every one must pass)
A. light curve: EVEREST. B. star: TIC values; M+-1s, R+-1s. C. Gaia errors x2. D. add P=100-2500 d. E. twins x3. F. eccentricity law circular / thermal. G. photocentre fluxes from TRICERATOPS. H. host residual shifted by -0.04 and +0.04 mag (extinction, [Fe/H] scale). I. Lam at its bootstrap 95% upper limit; bandwidth 0.03 / 0.10; controls without logg cut; orbit binaries only; pass/fail instead of density. J. sequence built without GALAH labels (colour instead of spectroscopy). K. leave one constraint out: no imaging; no astrometry; no luminosity. L. light-curve errors x1.5. M. for NFPP: K2SFF aperture and largest aperture; centroid scatter x2; second pixel reduction.
## Stress tests (shown in the abstract, do not decide)
dark-orbit companions as controls; dark + Gaia errors x2 + twins x3; NFPP with no position information at all.
## Second code path
Own C integrator (own transit model, priors re-coded from the papers, mass-radius-flux from the Mamajek table, own detrending, own orbit simulation). Agreement asked: TP/PTP/STP evidence ratios within 25%, headline FPP within a factor 1.5; differences explained, not tuned.
## Anchor
Unmodified TRICERATOPS 1.1.0 with the two speckle curves: the 8 seeds x 1e6 of r1, plus 4 new unmodified seeds with the adopted star. Compare with importance sampling + TRICERATOPS' own weight.
## Also
Full-phase secondary search (both reductions, injection-calibrated limit). Instrumental false-alarm chance: shuffled/inverted light curves here, and the rate from other C15 stars; stated separately, not in FPP. Cadence caveat: Giacalone thresholds were calibrated on 2-min TESS data, not 30-min. Distance 1/2.704 = 370 pc. All other numbers rechecked by script. damboiu named only as the ExoFOP username.

# R2 plan: closing the reviewer's gaps (PRIVATE). Written before any R2 number.
1. LUMINOSITY, consistent DR4: parallax = DR4 parallax - tentative_parallax_bias (gaia_source column) for host AND comparison stars, same dust map for all, M_Ks. Variants: raw DR4 for all; Lindegren DR3 for all; narrower Teff/[Fe/H].
   Test statistic r = M_Ks - single-star ridge at the star's own GALAH Teff,[Fe/H]; r_h = host.
2. REAL-BINARY CONTROL (q > 0.6), Teff 4850-5600, [Fe/H] -0.6..0.3, logg_GALAH > 4.0 (as in the comparison sample), residual to the same ridge:
   (a) DR4 SB2 orbits (q = K1/K2 measured); (b) DR4 astrometric/AstroSpectro orbits with nss_masses m2/m1 > 0.6 (lower limit > 0.6 for the strict set); (c) Gaia pairs < 2" blended in 2MASS and the GALAH fibre, same parallax/proper motion or chance probability < 5%, dG -> q > 0.6.
   GALAH SB2 list cleaned: rv_comp_2 within 200 km/s, not the known sky-line/spurious value, RUWE or DR4 support reported.
   SELECTION BIAS that must be avoided: logg_GALAH uses luminosity; logg>4.0 keeps equal-mass pairs of normal dwarfs (0.75 mag = 0.3 dex), checked by dropping the cut.
   PASS = r >= r_h - 0.10 (deliberately lenient: 0.10 mag brighter than the host still counts as a pass). Report k/n, Clopper-Pearson 95% upper limit (one-sided), overall and for q 0.6-0.8, 0.8-1.
   LEAK used in the FPP: weight for q>0.6 = (95% upper limit of pass rate, conservative) and separately the best estimate; companions q<0.6: weight = pass rate measured if data exist, otherwise 1.
   Each passing object is listed and looked at, but NOT removed after the fact from the headline number unless a rule above excludes it.
3. STP/PTP/TP by importance sampling (cos i, Rp in prior CDF, q proposals as mixtures with the prior), weights exact; must agree with the old brute-force lnZ within errors; target STP MC error < 10%.
4. Channel fold: all C15 targets on module 13 (channels 41-44), K2SFF, transit-masked local detrend, at P, P/2, 2P with free T0 = target's; calibrate S/N with 40 null phases; ghost position and crosstalk pixels checked against the target list and bright Gaia stars. 
5. Literature by reading tables; standards at source.
HEADLINE rule: FPP quoted = DSSI + astrometry + luminosity with the measured leak UPPER LIMIT, and always next to it the imaging-only value and the no-luminosity value. No threshold is changed if the number comes out above 1%.
AMENDMENT 1 (host residual in consistent DR4 = +0.085 known; NO binary residual looked at yet): orbit binaries whose companion may be a white dwarf (dark, q>0.6) are not the hypothesis under test (the transit host must be a main-sequence star; TRICERATOPS' STP companions are dwarfs). For control (b) the strict set needs m2/m1>0.6 AND nss_masses fluxratio_lower>0.1; the rest is reported separately, not hidden. Pairs (c): sep<2.0", dG<3.2 (q>0.6 on the Mamajek sequence), parallax consistent within 5 sigma+0.3 mas or missing; contamination from the annulus 2-2.5" count.

# Data tables

**search_counts.csv**: number of light curves searched, by K2 campaign and mode. `upright` is the normal curve, `inverted` is upside down, `scramble1` and `scramble2` have their 2-day blocks in random order, `injected` contains an artificial transit.

**search_hits.csv**: every signal the search found (S/N above 20 and at least six dips).

| Column | Meaning |
|---|---|
| campaign, epic, mode | K2 campaign, star number, mode as above |
| search_sn, search_period_d, search_dips | S/N, period (days) and number of dips in the first search |
| period_d, t0_bkjd, duration_h, depth_ppm, sn | trapezoid fit; time is BJD − 2454833 |
| shape_dchi2 | smooth dip minus trapezoid in chi-squared; negative means that the smooth dip fits better |
| not_testable | short reason why the tests could not be run (cut to 14 characters) |
| injected_period_d | true period of an artificial transit |
| test1 to test10 | 1 passed, 0 failed, empty not tested. The tests are described in Section 3.1 of the paper |

A hit is not a claim that a star has a planet. Most hits are eclipsing binaries or noise. All 36 upright hits besides our target that pass every test except perhaps test 2 are already in the list of Dattilo et al. (2019) or in the NASA Exoplanet Archive, some with another period.

**control_pairs.csv**: pairs of stars closer than 2 arcseconds, used to calibrate the luminosity test. `source_id` is the Gaia DR3 number of the brighter star and `q` the mass ratio from the Gaia brightness difference. `residual_mag` is the brightness relative to single stars (positive is fainter), and `delta_mag` the same with the light of the companion taken out. `matched` marks the 756 pairs with a DR4 parallax and RUWE below 1.2. `epoch_test` is `pass` or `fail` for the 222 of them checked with Gaia epoch astrometry. `teff`, `fe_h` and `logg` are from GALAH DR4.

**single_stars.csv**: the same residual for 2265 single stars like the target.

**companion_grid.csv**: for each mass ratio q of a companion, relative to a planet on a single star: the evidence for a planet on the brighter star (`PTP`) and on the companion (`STP`), before any weight; the companion rate times the share of simulated companions that survive imaging and astrometry (`survive`) or imaging alone (`survive_imaging`); and the brightening in magnitudes (`dK`). `code1` and `code2` are the two calculations of the paper.

**constants.json**: the residual of the target and the small remaining scenarios.

Sources: K2SFF (Vanderburg & Johnson 2014), EVEREST (Luger et al. 2018), Gaia DR3 and DR4 (ESA/Gaia/DPAC), GALAH DR4 (Buder et al. 2025), 2MASS (Skrutskie et al. 2006). Their own terms apply to values taken from them.

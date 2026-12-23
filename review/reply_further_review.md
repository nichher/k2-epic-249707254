# Reply to a further review of the fourth draft

The author supplied this review. Its text is not published here, because its origin and terms of use were not confirmed. This is our reply of 2026 December 22, for the fifth draft. "v4" is the fourth draft. The final version words the limits more carefully and changes the instrumental numbers (see `reply_3.md`).

 Plan hashed before any new FPP (plan_review.md, plan_review.sha256; one amendment, also hashed).

**The headline moves: astrophysical FPP 0.012% -> 0.022%, with a 95% upper limit of 0.06%.** It rises because v4 used the wrong control binaries, and the right sample is smaller. It stays below 1% in every single variation (largest: 0.57% without the luminosity test). The paper no longer calls the planet validated.

**The limit depends on a stand-in.** The matched sample uses RUWE < 1.2. A random 222 (of 231 requested; 9 failed) of its 283 pairs with q > 0.6 were checked with the real epoch-astrometry test; only 78 pass. With those alone the FPP is 0.006% (code 1) and 0.08% (code 2), limit 0.22%. That sample has two look-alikes near q = 0.7 and none above q = 0.85, where it holds only 12-20 pairs. It is the strictest version of the right sample, so the honest range of the limit is 0.06-0.24%. The abstract gives both.

Tags: **E** error, **A** assumption needing support, **L** limitation, **O** optional improvement.

| Point | Tag | What was run | Old -> new |
|---|---|---|---|
| 1.1 Are S and Lambda independent? | E | The product is right only if Lambda comes from binaries that would survive. v4 used all binaries. Matched sample: DR4 parallax, RUWE < 1.2, no orbit binaries, 756 pairs (283 with q > 0.6) | code 1 0.0064 -> 0.0042%; code 2 0.0116 -> 0.0217%; limit 0.021 -> 0.060% |
| 1.1 Parallax statement | E | v4 said all stars used DR4 parallaxes. 492 of 1,655 pairs and about 271 of 286 orbit binaries used DR3 | corrected in the text |
| 1.1 Gaia data counted twice? | A, now supported | Parallax refitted for every surviving simulated orbit: shift in M_Ks at most 0.02 mag (0.05 with periods of 100-2500 d). Joint likelihood without control binaries, with and without the cut | at most 0.001% (check only) |
| 1.1 Closest analogues | L | Pairs closer than 1 arcsec: 72 with q > 0.6, none looks like the star | 0.087%, limit 0.24% |
| 1.2 Uncertainty of Lambda | A | Bootstrap of pairs and singles; leave-one-out; kernel, q width, added count, span | counts 0.0005-0.05%; bootstrap 0.002-0.009% / 0.016-0.030%; choices 0.003-0.010% / 0.005-0.039% |
| 1.2 Old range 0.005-0.04% | E (labelling) | It showed modelling choices, not sampling error | now separate |
| 1.2 Sign of Eq. 1 | O | Derived in the text; tested with 4,000 artificial pairs per q | sign correct |
| 1.3 Why 25? | A, now supported | 5 sigma rule. Chance of excluding a real companion through noise: at most 3e-7 (Gaussian); 0 of 400,000 with shuffled real residuals | FPP for cuts 9 / 16 / 25 / 36: 0.019 / 0.020 / 0.022 / 0.023%; no cut 0.016% |
| 1.3 False rejection of single stars | L | Imaged singles 1 of 16 flagged (0.2-30%). Field stars with RUWE < 1.2: 3 of 46 flagged | small samples |
| 1.3 Completeness | O | New Figure 4b with bands; nearly complete below 1e4 d at q = 0.6-0.8, poor for twins | - |
| 1.3 Covariance | A, already done | Position, proper motion and parallax are refitted for every orbit | now stated |
| 1.3 Are the 22 pairs representative? | L | No. They test the method, not its completeness | now stated |
| 1.4 TP / PTP / STP / DTP | O | Defined in a list; evidence to FPP shown with numbers | - |
| 1.5 "Validated" | L | Word dropped from abstract and conclusion. We go further than the reviewer's wording | "planet candidate" |
| 1.6 Instrumental | L | 23,266 Campaign 15 stars, 0 inverted hits against 22 upright after the tests the target passes (it fails the shape test) | 3.1% (0.11-17%); not shown below 1%. Shallow hits only: 17% (0.6-80%; corrected later to 0.6-85%) |
| 2.1 q limit | E (small) | Radius against q plotted (Figure 6). 99% of the evidence lies above q = 0.59, not 0.55 | 0.55 -> 0.59 |
| 2.2 Population | A, now supported | Rate x0.5 / x2: 0.011 / 0.042%. Flat q 0.023%. Twins x3 0.052%. Period laws 0.018-0.025%. Dark companions 10 / 30 / 100%: 0.029 / 0.043 / 0.092% | robust while the luminosity test holds; without it, rate x2 gives 1.05% |
| 2.3 Two codes | L | Now says "not independent evidence" | - |
| 2.4 Control sample | O | Table of cuts in the paper; star list in data/control_pairs.csv. 50 systems were both pair and orbit, counted once | - |
| A. Radius | E (small) | Recomputed from the chains: 2.66 +- 0.14. Table 1 gave Rp/R* for K2SFF only | 2.67 -> 2.66; Rp/R* 0.0325 -> 0.0321 |
| B. Rounding | O | 0.0217% -> 0.022% throughout | - |
| C. NFPP | - | Bins add up to 1.1e-6, and 2.4e-5 without position; G = 18-19 gives 2.3e-5 of that. Worst catalogue case 9.9e-5 | bound < 1e-4 holds, with no margin in that worst case |
| D. Astrometry | E (wording) | 87 transits in the file, 68 used, 5.01 yr, chi2 68.6 for 63, RUWE 0.926, rms 0.045 mas | text now gives both counts |
| E. Transit times | O | Recomputed; errors 4.55-4.67 h. Light-travel correction 4-8 min, now applied | times up to 9 min earlier |
| F. RV | - | 1.44 and 2.88 m/s for 5 and 10 Earth masses | confirmed |
| 4. Presentation | O | Shorter abstract, Figures 4 and 5 redrawn, Table 3 grouped, limitations paragraph | - |

## Stress case (1.34% in v4)
It has no luminosity test, so a new Lambda cannot change it: still 1.34%. With the matched test, three times more twins give 0.052% (limit 0.15%). Errors x2 and twins x3 together give 0.059% (limit 0.17%).

## Where I disagree with the reviewer
- The worry that dependence between the two tests makes the FPP too low is not borne out by the parallax bias, which is negligible for surviving companions. The real fault was the choice of control binaries.
- The false-rejection rate of single stars is not what sets the FPP. What matters is how often a real companion is wrongly excluded.

## What the present data cannot do
- Give enough control binaries that are unresolved, pass the epoch test and have a known mass ratio. The resolved pairs are wider than the companions in question.
- Show how a hidden companion changes the GALAH labels. That needs simulated blended spectra through the GALAH pipeline.
- Calibrate a validation threshold for 30-minute data.
- Finish the epoch test for all 283 pairs in the time set. 52 were not requested before the preset stop, and 9 failed.

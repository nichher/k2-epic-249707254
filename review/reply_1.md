# Reply to referee report 1

Written for the third draft (2026 December 22). Later drafts changed several numbers and dropped the word "validated".

| Point | Verdict | What was found and changed |
|---|---|---|
| **1. Nearby stars** | | |
| NFPP = 0 is indefensible; a G = 19.4 star could mimic the signal with a 17% eclipse | Right, with a corrected magnitude | 19.4 was the TESS magnitude. The star has G = 19.94, is 12.09 arcsec away, and would need a 30% eclipse if fully in the aperture. Only 0.6% of its light is in the K2SFF aperture. NFPP is now a bound: 5 x 10^{-7} computed, 2 x 10^{-5} with no position information, quoted as <10^{-4} (Sec. 3.3). |
| Separation, aperture fraction, position constraint | Done | Real masks (8, 11 and 36 pixels) and an image model fitted to this star. Delta chi^2>240 against the neighbor. |
| Search radius beyond 15 arcsec | Done | All Gaia and Pan-STARRS sources to 40 arcsec. |
| Catalog completeness | Done | Star counts integrated over the area that imaging and the catalogs leave open. |
| Untargeted stars can escape the module test | Right | Kept as a caveat. A flat light pattern is excluded; a star-like ghost is not. |
| New: position offset | Found by us | 0.20 and 0.37 arcsec. Looked like p=0.002; 41 control stars give p=0.07, about 1.8 sigma. Reported in Sec. 3.2 and Fig. 2. |
| **2. Weighting** | | |
| Show the equation per scenario | Done | Eqs. 3 and 4. |
| Was imaging counted twice? | No | Checked in the code: the original weight is set to one and replaced. Original weight 0.90%, orbit simulation 0.92% for imaging alone. |
| Joint survival per orbit; the product of the two fractions would understate the FPP | Joint survival was already used; the sign is the opposite | At q=0.6: 39% survive imaging, 71% astrometry, 10% both. The product would be 28%, so it would overstate the FPP (0.79% instead of 0.56%). |
| Apply it to planet-on-primary with a companion | Already done | Same w(q) for PTP and STP; now stated. |
| Anchor to unmodified `TRICERATOPS` | Done | New seeds (four) with the adopted star: 0.97% (0.85-1.09%). Eight seeds with the catalog star: 1.64%, against 1.52% from importance sampling. |
| Second code | Done | Agrees within 5% before the luminosity test for the adopted star (up to 37% lower for the catalog star, not traced); 1.8 times higher after it, traced to how a few binaries are counted. The higher value is quoted. |
| **3. Luminosity** | | |
| 0.056 against 0.07 | Explained, then dropped | 0.07 came from limits in two separate q ranges. The pass/fail version is now only a variation. |
| Density ratio, not pass/fail; integrate over q | Done | Eq. 2. Lambda(q) is evaluated for every draw. |
| Extinction and [Fe/H] scale | Done | Same treatment for all stars, now stated. Shifts of +- 0.04 mag are variations. |
| GALAH labels use Gaia and 2MASS | Right | The control binaries went through the same pipeline, so the effect is in the calibration. A color sequence with no spectroscopic temperature is a variation. |
| Match binaries to dwarfs | Done | Gravity cut; the result without it is also given. |
| Dark companions are not a scenario weight | Accepted | Shown only as a stress test. |
| **4. Other checks** | | |
| FPP from EVEREST | Done | In Table 2, for both codes. The second code also uses our own pixel reduction. |
| Full-phase secondary search | Done | Nothing significant. Eclipses of 300 ppm always recovered, 200 ppm in 40-90% of trials. |
| Stellar parameters | Done | The r2 runs used the catalog star, not the paper's own values. Both are now shown. The adopted values are justified by three routes that do not use the FPP. |
| Instrumental false alarms | Done | Three of 1642 inverted light curves pass a simple search (0.2%, limit 0.5%). Stated separately, not in the FPP. |
| Threshold calibrated on 2-minute data | Right | In the abstract, Sec. 5.2 and the discussion. |
| Stress values in the abstract | Done | 0.14% and 1.34%. The value without the luminosity test, 0.57%, stands beside the adopted one. |
| **5. Numbers** | | |
| Distance 375 pc | Wrong in r2 | 369.8 pc everywhere. |
| Free-fit density 1.5 against 1.96 | Explained | Median of a skewed distribution; 1.9 with a density prior. |
| Lower end of the K_s brightening | Fixed | 0.17 mag at q=0.55, on the Pecaut & Mamajek sequence. |
| "Transits" used for Gaia | Fixed | Now "field-of-view transits". |
| Castro González et al. temperature cut | Confirmed at source | Teff<4100 K; now stated. |
| **6. Credit** | | |
| Identity of an ExoFOP user | Not used | Only the public username appears in the paper. The guess at the person behind it was not used and is removed from the published report. Nobody was contacted. |

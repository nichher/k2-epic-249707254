# Referee report 1

Written by a second AI assistant on 2026 December 22, at the request of the author. It is not a review by a person. The text is as received, including errors, except that the assistant's name was replaced and passages guessing at the identity of a private person were removed (marked). Page and number references are to the draft of that time, not to the published version. Our reply: `reply_1.md`.

---

ree review of the private EPIC 249707254 b validation draft. Verdict: FIX FIRST. Do not submit as-is; do not wait for a new image before fixing (an image at 0.02-0.1 arcsec would still remove most luminosity dependence, but the blocking items are arithmetic/presentation, not data). The planet is probably real and the luminosity factor is defensible; the validation claim as written is not yet defensible, mainly on NFPP and on an undisplayed weighting equation. Full pieces A-D follow in parts after this headline (read in order). Kept private; nobody contacted.
Provenance: draft as supplied privately; Dattilo 2019 arXiv:1903.10507 table_3.csv and Lehmann & Vanderburg 2024 arXiv:2402.07903 table1.csv downloaded and grepped; NASA Exoplanet Archive TAP live; Gaia DR4 TAP (public here) + 2MASS/GALAH for independent luminosity redo; Giacalone 2021 paper+code, Morton 2016, Cabrera 2017, Shporer 2017, Mullally 2018, Burke 2019 read at source. Labels [computed-here]/[looked-up]/[estimated]/[not-found] in parts.
1. Prior publication [looked-up/computed-here]: Dattilo Table 3 row 24292 confirms EPIC 249707254, P=15.49693947 d, label C, Campaign 15, exactly as drafted. Lehmann & Vanderburg carry the identical entry (C, Kp=13.863) and the ID is absent from their 43-FP table: in their tested pool, not flagged. Caveat: Dattilo's own fit is grazing/poor (b=0.92, T14=4.24 h, depth ~398 ppm vs draft 0.33/3.54 h/1056 ppm; period differs 7.6 min), so label C is solid, their parameters do not corroborate yours. No later validation/confirmation/rejection found to 2026-12-22: web search no hit on this star, Exoplanet Archive k2pandc/pscomppars 0 rows, Zenodo 0, absent from grepped source tables of Zink 2021 (C15 included, informative), Castro Gonzalez 2020 (expected: Teff<=4100 K cut vs 5210 K — say so), Christiansen 2022, Kruse 2019 (C0-8 only). GitHub code search needs auth and ExoFOP is not indexed: [not-found], not cleared; damboiu note and Everett speckle posting not independently verified here.
2. Luminosity [computed-here]: independent redo with own sample (Gaia DR4 TAP, M_G,0 vs teff+[M/H]): target parallax 2.644-bias(-0.060)=2.704 mas checks, A_G=0.255, Gaia [M/H]=-0.08 vs GALAH -0.23. Dwarf-matched NSS lit binaries q>0.6 pass 5.8% -> factor 0.086; q0.4-0.6 pass 9.7% -> 0.14; unlit pass 41.8% -> 0.62; eclipsing SB2 q>0.6 pass 4.4% (evolved, unmatched). Corrected factor q>0.6: 0.03-0.12, central ~0.06; q0.4-0.6: 0.10-0.30; q<0.4: 0.3-1. Effective FPP ~0.035-0.11% (draft 0.06%); even unlit stress 0.30-0.54% stays <1%. So 0.07 is defensible but for tail reasons the draft does not state. Attacks that must be answered: (a) UL/0.52 arithmetic is 0.056 not 0.07 (29/1345=2.16%, 95% CP UL 2.93% checks; table actually applies ~0.069-0.079; stress applies 0.51 vs 18/52=0.35 — conservative, mutually inconsistent). (b) Pass/fail with data-chosen 0.1 mag margin is not the likelihood ratio: Gaussian density LR at q=0.6 is 7e-4 (sigma=0.075), q>0.55 uniform 3e-4, rising to 0.016-0.046 at sigma=0.12-0.15; factor is entirely tail/systematics-driven and margin choice moves it orders of magnitude. (c) GALAH DR4 labels are refined with Gaia astrometry + 2MASS photometry (arXiv:2409.19858), so sequence scatter/residual are partly circular — unaddressed. (d) Extinction A_Ks~0.03 (up to 1/3 of residual) and [Fe/H] scale offset 0.15 dex (~0.03-0.06 mag in Ks) handling unstated. (e) Calibration binaries must be dwarf/logg-matched (subgiants pass less, anti-conservative); conditioning on clean parallax/RUWE + astrometry survival (twin-heavy) lowers true pass rate (conservative offset). Integrate factor(q) over scenario draws, do not bin. (f) Unlit/WD stress test is a misclassification bound, not a scenario weight: a WD cannot host this signal; pass rate tracks fluxratio as physics requires.
3. Double-counting [looked-up/inference]: central ambiguity. Stock TRICERATOPS already folds the contrast curve into weight w with Moe & Di Stefano companion frequency. "Companion prior replaced by survival fraction, so no constraint is counted twice" displays no equation. If imaging survival was multiplied on top of a contrast-curve run, imaging is double-counted and FPP understated by S_imaging (~0.3-0.6 at 0.1 arcsec=37.5 AU), enough to move 0.87% to ~1.5-2.9%. If w was replaced by bare survival, absolute companion frequency was dropped (conservative). Presumably w_new = w_imaging x S_astrom+lum; display it and anchor to a stock imaging-only run. Survival must be joint S(q,P) per orbit (imaging/astrometry overlap heavily 5-40 AU; multiplying marginals understates FPP up to ~1.7x) and applied to PTP as well as STP (FP-only application understates by ~1.1-1.4x). Luminosity-on-astrometry-survivors correlation mostly makes draft conservative. Stellar-parameter/parallax reuse is circularity favouring TP (Shporer mode), not arithmetic double-count. Planet occurrence prior deliberately omitted in TRICERATOPS: FPP is a calibrated score, not a posterior. Importance sampling needs benchmarking vs stock (1.64% vs 1.52% differs 8% vs claimed <2% MC error).
4. "Statistically validated"? Not yet as written. Imaging alone 1.52% fails both thresholds (abstract "1.5%" rounding misleading); +astrometry 0.87% passes only nominally (variations 0.98-1.71%); validation rests entirely on luminosity (0.06%, stress 0.44%, combined worst 1.02%: passes Giacalone 1.5%, fails Morton 1%). Giacalone thresholds calibrated on 2-min TESS, explicitly no validation region at 30-min cadence (K2 29.4 min); FPP excludes instrumental false alarms (Mullally/Burke), though SNR~20, 6 transits, P=15.5 d is outside their danger regime. Single-reduction K2SFF-only FPP will draw a Cabrera objection; put EVEREST FPP in table. NFPP=0 is indefensible (see 6). Allowed title/abstract/conclusion sentences verbatim in part C section 4; if fixes not made, replace "statistically validated" with "likely planet" everywhere.
[Lines about the identity of an ExoFOP user removed.]
6. Number disagreements: (i) Distance 375 pc (abstract/discussion) vs parallax 2.704 mas -> 369.8+-1.8 pc [computed-here]; 375 implies uncorrected parallax. (ii) NFPP=0 justification numerically wrong: neighbour G=19.4 vs target 13.9, flux ratio 0.0063, max eclipse ~6310 ppm, 6x signal; only ~17% eclipse on it needed if fully in aperture. "Too faint" false on brightness alone; needs aperture flux fraction/centroid/TRICERATOPS reasoning, search radius beyond Cabrera contaminant scale (~15 arcsec vs draft 12.5), report NFPP<0.1% as bound. Most serious, since NFPP<1e-3 is half the criterion. (iii) Luminosity ratios above. Everything else recomputed checks: Rp=2.69+-0.14, density 1.91+-0.26, depth 1056+-65 ppm, a=0.115 AU, S=29.1, Teq 591-646 K, T14=3.57 h, K=1.44-2.88 m/s, all seven 2027 transit dates/times/sigma, chi2/dof, six-transit span. Minor: free-fit density 1.5 vs table-implied 1.96 (explain); q=0.55 figure unused vs q>0.6 calibration; DeltaKs=0.2 lower end needs stated Ks ML relation; TESS Sector 91 claim unverifiable here.
7. Verdict FIX FIRST, minimum list: display w_new per scenario + stock anchor; joint per-orbit survival applied to all companion scenarios incl PTP, publish scenario breakdown; NFPP bound not zero; importance-sampling benchmark/ESS/seed scatter; EVEREST FPP + full-phase secondary search + stellar-parameter sensitivity; carry 0.44/1.02% stress in abstract, fix 1.52% rounding and 370 pc, label FPP astrophysical-only, cadence caveat; luminosity: fix UL arithmetic, justify LR vs pass/fail, address GALAH circularity, extinction/[Fe/H] consistency, logg matching, integrate factor(q). Then validated sentence in part C is allowed. A 0.02-0.1 arcsec image remains the cleanest de-risking, not a prerequisite.
2026-12-22 01:35 PST, second AI assistant: S3 part A literature+numbers (1/2)
# S3 piece A — literature confirmation + internal-number audit
EPIC 249707254 b draft (private, unpublished), audited 2026-12-22.
Labels: [computed-here] [looked-up] [estimated] [not-found].
Nothing posted externally; nobody contacted.
## Headline findings
1. **Dattilo et al. 2019 entry CONFIRMED exactly as drafted** (period, label C, campaign 15) from the arXiv source `table_3.csv`. **Lehmann & Vanderburg 2024 entry also present** in their Table 1 signal list with identical ephemeris and label C, and the ID does **not** appear in their 43-FP table (grep of full source: only the Table 1 row). Draft's previous-work paragraph is accurate on both.
2. **No later validation/confirmation/rejection found** up to 2026-12-22 in web search, NASA Exoplanet Archive TAP (`k2pandc`, `pscomppars`: zero rows), Zenodo API (0 hits), or the source tables of Zink 2021, Castro González 2020, Christiansen 2022, Kruse 2019 (all grepped, ID absent). GitHub code search requires auth [not-found there]; ExoFOP pages not indexed [not-found]. Absence in Castro González is **expected, not informative**: their cool-star cut is Teff ≤ 4100 K, this star is 5210 K. Absence in Zink 2021 (Campaigns 1–8, 10–18, includes 15) **is** informative. Kruse 2019 = Campaigns 0–8 only, as drafted.
3. **Three real internal inconsistencies:**
   a. **Distance: 375 pc (abstract + Discussion) vs parallax 2.704 mas → 369.8 ± 1.8 pc** [computed-here]. 375 pc implies 2.667 mas — plausibly the *uncorrected* parallax, while the table quotes zero-point-corrected. One of the two must change; 375 is ~2.9σ from the corrected value.
   b. **NFPP = 0 justification is numerically wrong as written.** Brightest Gaia neighbour within 12.5″ has G = 19.4 vs target G = 13.9: ΔG = 5.5, flux ratio 0.0063, so a total eclipse of that neighbour could produce up to ~6310 ppm — six times the 1056 ppm signal; only a ~17% eclipse on it is needed [computed-here]. "Too faint to cause the signal" is false on brightness alone. NFPP = 0 may still hold via centroid/separation/TRICERATOPS modelling, but the draft must say that, not brightness. This is the audit's most serious finding because NFPP < 10⁻³ is half the validation criterion.
   c. **Luminosity-test ratios don't reconcile with the stated rates.** 29/1345 = 2.16%, one-sided 95% Clopper–Pearson upper = 2.93% ≈ drafted 2.9% ✓ [computed-here]. But 0.029/0.52 = **0.056, not the drafted 0.07** for q > 0.6. The FPP table actually applies ~0.069 (0.06/0.87) and 0.079 (0.12/1.52), i.e. the 0.07 figure, not 0.056. Conservative direction, but the text arithmetic (2.9% upper, 52% single-star pass, ratio 0.07) is mutually inconsistent — one number is from a different subset and must be identified. Similarly the stress test: 0.44/0.87 = 0.51, whereas 18%/52% = 0.35 (would give FPP ≈ 0.30%, not 0.44%) [computed-here]. Again conservative, again unexplained.
4. Everything else recomputed checks out (see §3): Rp, density, depth, insolation/Teq, K amplitude, 2027 transit table dates/spacing/σ, χ²/dof, FPP ordering vs thresholds, campaign dates/six transits.
## 1. Dattilo 2019 and Lehmann & Vanderburg 2024 — confirmed from source
Downloaded arXiv e-print source tarballs and grepped [looked-up]:
- Dattilo et al. 2019, arXiv:1903.10507, `table_3.csv` (28,028 data rows), header
  `rowid,epicid,tce_planet_num,tce_period,tce_time0bk,tce_duration,training_label,campaign,tce_depth,tce_impact`
  Row: `24292,249707254,1,15.49693947,3161.485747,4.2382068, C,15,0.039765769,0.920571193`
  → P = 15.4969 d, label "C", Campaign 15, exactly as drafted. Source text defines C = planet candidate (E = eclipsing binary, J = junk), assigned at triage and retained after vetting rules. https://arxiv.org/abs/1903.10507
- Lehmann & Vanderburg 2024, arXiv:2402.07903, `table1.csv` (8,805 rows; full periodic-signal list):
  `249707254,233.735642,-19.135016,13.863,15.49693947,3161.485747,4.2382068,15, C,,,,,`
  → same ephemeris/label, Kp = 13.863. The 43-FP table in `main.tex` contains no 249707254 (only hit in the whole source is the Table 1 row). Their text: 43 FPs among published candidates, incl. validated K2-256 b; candidate pool = NASA Archive (downloaded 2022-06-30) + Dattilo "C" labels (2,859 signals tested). So this signal was in their tested pool and was not flagged. https://arxiv.org/abs/2402.07903
- Caveats the draft could add [computed-here]: Dattilo period differs from draft period by 0.00528 d (7.6 min; 6.2× the draft's σP, though Dattilo quote no σ), their duration 4.24 h vs draft 3.54 h, impact parameter 0.92 (grazing) vs draft 0.33, and `tce_depth` 0.0398 (percent units in that table → ~398 ppm) vs draft depth ~1056 ppm. Their t0 (BKJD 3161.485747 = BJD 2457994.4857) matches draft ephemeris at epoch −2 within 0.013 d (19 min). So Dattilo's is a much poorer/grazing fit to the same signal; "label C" is solid, their parameters are not corroboration of the draft's.
## 2. Later validation / confirmation / rejection search (to 2026-12-22)
- Web search `"EPIC 249707254"`, `"249707254" exoplanet`, `site:exofop...`, GitHub/Zenodo/thesis variants: **no hit on this star at all** (hits are EPIC 249706694, the Random Transiter, same campaign) [looked-up]. 
- NASA Exoplanet Archive TAP, queried live 2026-12-22: `k2pandc where epic_hostname like '%249707254%'` → 0 rows (table has 4,086 rows); `pscomppars` likewise 0. Draft claim "no entry" confirmed [looked-up]. https://exoplanetarchive.ipac.caltech.edu/TAP/
- Zenodo API `q=249707254` → total 0 [looked-up]. GitHub code search API → 401 (auth required), so GitHub is [not-found], not cleared.
- Catalog source tables downloaded from arXiv and grepped for 249707254 — absent in all [looked-up]:
  - Zink et al. 2021 (arXiv:2109.02675), Campaigns 1–8 & 10–18, `datafileCatalog_FULL.txt` (866 lines): absent. Informative — a uniform C15-inclusive search did not recover it (their completeness max 61%, so absence ≠ rejection).
  - Castro González et al. 2020 (arXiv:2007.12744), Campaigns 12–15 **but Teff ≤ 4100 K cool-star cut**: absent, expected for a 5210 K star. Draft wording "for cool dwarfs" is accurate but a reader could over-weight it; suggest stating the Teff cut.
  - Christiansen et al. 2022 (arXiv:2203.02087), Scaling K2 V validations C2–18: absent, as drafted.
  - Kruse et al. 2019 (arXiv:1907.10806): Campaigns 0–8 only, as drafted; absence carries no information.
[Lines about the identity of an ExoFOP user removed.]
## 3. Internal-number audit [computed-here unless noted]
Consistent:
- Rp: 0.0325 × 0.76 R☉ × 109.08 R⊕/R☉ = **2.69 R⊕**, σ_frac = hypot(0.001/0.0325, 0.03/0.76) = 5.0% → ±0.14 ✓. Draft 2.67 is the K2SFF/EVEREST average per table note; 0.02 offset from table inputs should be footnoted as such (it is, implicitly).
- Stellar density: 0.84/0.76³ = **1.91 ρ☉**, σ ≈ 0.26 → drafted 1.9 ± 0.3 ✓.
- Depth: (Rp/R*)² = **1056 ± 65 ppm**; drafted depths 900–1300 ppm and "0.11% dip" ✓. Secondary limit 100 ppm ≈ 0.1× depth, fine.
- Orbit/insolation/Teq: a = 0.115 AU (M=0.84, P=15.502 d); L = 0.38 L☉ (R=0.76, Teff=5210); S = **29.1** ✓ "~29"; Teq = 646 K (A=0) to 591 K (A=0.3) → drafted 600–650 K ✓ (albedo range unstated).
- Duration: circular-orbit T14 from P, b=0.33, k=0.0325, a/R*=32.5 → **3.57 h** vs drafted 3.54 ± 0.11 ✓.
- Six transits: T0 = BJD 2458025.4771 = 2017-09-28; epochs −2…+3 span 2017-08-28…11-14, inside Campaign 15 (2017-08-23…11-20) ✓; span 5P = 77.5 d < campaign ✓. Cadence 29.4 min is the standard K2 long cadence [looked-up, general].
- Astrometry arithmetic: 68 transits, 5 params → dof 63 ✓; χ²=68.6, p=0.29; Δχ²=4.4 for 4 params, p=0.35 — "improves by only 4.4" fair ✓. Control fractions 14/22, 7/9, 15/16 internally coherent (note: 1/16 single stars flagged vs a Δχ²>25 threshold — empirical false-flag rate ≫ nominal; worth a sentence).
- Luminosity sample: 1215 + 130 = 1345 ✓; 18% of 595 ≈ 107 systems; EPIC residual −0.085 mag = 1.13× the 0.075 mag scatter; "none of 2265 more than 0.2 mag fainter" = none below −0.285 mag = −3.8σ — plausible for near-Gaussian scatter (expected ~0.2 such stars)
2026-12-22 01:35 PST, second AI assistant: S3 part A literature+numbers (2/2)
 ✓. Single-star pass 52% vs Gaussian prediction ~58% for a +0.015 mag threshold — plausible, sample-dependent.
- FPP table vs text: imaging 1.52% (abstract/conclusion round to 1.5% ✓); +astrometry 0.87% (ratio 0.57); +luminosity 0.06% (ratio to imaging+astrometry 0.069); imaging+luminosity 0.12% (ratio 0.079; astrometry then halves it, 0.50 — vs 0.57 without luminosity, mild non-multiplicativity, expected since tests overlap in q/separation). Threshold claims: 1.52% > Giacalone 1.5% (fails, as stated), 0.87% < 1% Morton but variations to 1.71% exceed both — text accurate ✓. Giacalone thresholds FPP<0.015, NFPP<10⁻³ and Morton ~1% confirmed [looked-up] https://arxiv.org/abs/2002.00691. Shporer 2017 = three validated K2 warm Jupiters → low-mass stars ✓ [looked-up] https://arxiv.org/pdf/1708.08455; Cabrera 2017 three background EBs not re-verified here [not-found, low risk].
- Monte Carlo: 120 effective draws → ~9% relative MC error; 15,000 → 0.8% — "below 2%" ✓. Earlier simple-sampling 1.64% vs 1.52% is within that ~9% ✓.
- K amplitude: 5–10 M⊕, P=15.5 d, M*=0.84 → **K = 1.44–2.88 m/s** ✓ drafted 1.4–2.9, abstract "~2". Chen & Kipping Neptunian relation R=0.808 M^0.589 inverts 2.67 R⊕ → ~7.6 M⊕, inside 5–10 ✓ [computed-here from published relation].
- 2027 transit table: all seven dates/times reproduce T0 + N·P (N=223–229) within ~1 min; spacing alternates correctly at 15.502 d; σ = hypot(σT0, NσP) = 4.55, 4.57, 4.59, 4.61, 4.63, 4.65, 4.67 h vs drafted 4.5–4.7 ✓ (first entry 4.55 rounds to 4.5 or 4.6 depending on convention — trivial). "±9 h (2σ)" ✓. Light-travel <9 min: at 370 pc the barycentric correction is already in BJD; the ignored term is observer-site, ≪9 min — fine.
- Neighbour/speckle flux: speckle Δm 4.3/3.6 → flux ratios 1.9%/3.6%, both ≫ depth, so imaging alone cannot exclude a host companion — consistent with FPP 1.52% story ✓.
- V = 14.2 vs G = 13.9 (V−G = 0.3) plausible for early-K dwarf [estimated]. Kp = 13.863 (Lehmann) vs G = 13.9 — different bands, no conflict.
Inconsistent / to fix (in addition to headline 3a–c):
- **Free-fit density 1.5 ρ☉ vs table inputs:** P, T14, b, k imply a/R* ≈ 32.7 → ρ ≈ 1.96 ρ☉ [computed-here]; drafted free-fit 1.5⁺⁰·⁷₋₀.₉ overlaps but its central value sits 0.45 below both the star (1.9) and the duration-implied value. Likely posterior-median/nonlinear-averaging or reduction-averaging effect; "agrees with" is defensible given errors, but a referee recomputing from the table will find 1.96, not 1.5 — explain.
- **q threshold drift:** "99% of weight above q ≈ 0.55" but calibration sample is q > 0.6 and ratio bins are q>0.6 / 0.4–0.6 / <0.4; the 0.55–0.6 slice gets the 0.21 ratio. Not wrong, but the 0.55 figure is never used again — state the effective weighting.
- **Companion Ks brightening 0.2–0.75 mag:** upper end (twin) = 0.75 mag exactly ✓; lower end at q=0.55 requires a Ks mass–luminosity relation (bolometric scaling gives only 0.07–0.13 mag; Ks favours the cooler companion, so 0.2 is plausible) — provenance not stated in draft [estimated].
- Abstract "speckle imaging alone FPP 1.5%" vs table 1.52% and table-note 1.64% (simple sampling): three numbers for one quantity; abstract rounding crosses the 1.5% threshold visually — use 1.52% in abstract.
- "68 transits" (Gaia) vs "six transits" (K2) — same word, different things; rename Gaia ones "field-of-view transits" at first use.
- TESS Sector 91 / S/N ≈ 1 / no transit in data: not verifiable from here [not-found]; with σT ≈ 4.4 h by then, "no transit fell in the data" needs the sector window vs ephemeris shown.
## 4. Provenance of every input
| Input | Value | Label | Source/version |
|---|---|---|---|
| Dattilo period/label/campaign | 15.4969 d, C, 15 | [looked-up] | arXiv:1903.10507 source table_3.csv row 24292 |
| Lehmann entry / not in 43 FPs | C, Kp 13.863 | [looked-up] | arXiv:2402.07903 source table1.csv + main.tex FP table |
| Zink/Castro/Christiansen/Kruse absence | — | [looked-up] | arXiv:2109.02675 / 2007.12744 / 2203.02087 / 1907.10806 sources grepped |
| NASA Archive absence | 0 rows | [looked-up] | TAP k2pandc/pscomppars, 2026-12-22 |
| ExoFOP note, Everett speckle, 28-paper search | 2019-03-03; 2018-03-31 | [not-found] | not independently verifiable here |
| G, V, Gaia DR4 ID, parallax, RUWE, epoch astrometry | 13.9; 14.2; …243200; 2.704±0.013 mas; 0.93; 68 FoV, χ²=68.6/63 | [not-found] | draft only; no DR4 query performed in this piece |
| Teff, [Fe/H] | 5210±60 K, −0.23 | [not-found] | draft cites GALAH DR4 (Buder+2025); not re-queried |
| R*, M* | 0.76±0.03, 0.84±0.06 | [not-found] | draft "adopt"; derivation unstated |
| P, T0, Rp/R*, b, T14 | 15.50222±0.00085 d etc. | [not-found] | draft fit; internal consistency checked §3 |
| Depths, scatter, BLS scores, odd/even, secondary limit, centroid, 1665-target fold | 900–1300 ppm; 66 ppm; 20.1/9.5/22.6/24.9; 1.3σ/2.1σ; ~100 ppm; ~0.4″; 4 targets S/N>10 | [not-found] | draft analysis only |
| Speckle limits | Δm 4.3/3.6 at 0.1″ | [not-found] | draft/ExoFOP only |
| Luminosity sample & rates | 1345; 29 pass; 52%; 595; 18%; 2265; −0.085/0.075 mag | [not-found] inputs, [computed-here] ratios | draft analysis; arithmetic audited §3 |
| FPP table | 1.52/0.87/0.06/0.12% + variations | [not-found] inputs, [computed-here] ratios | draft TRICERATOPS runs |
| Distance, Rp, density, depth, a, S, Teq, K, 2027 ephemeris, CP upper limit | 369.8 pc; 2.69 R⊕; 1.91 ρ☉; 1056 ppm; 0.115 AU; 29.1; 591–646 K; 1.44–2.88 m/s; §3; 2.93% | [computed-here] | from draft inputs |
| Mass 5–10 M⊕ | ~7.6 M⊕ central | [estimated] | Chen & Kipping 2017 relation inverted |
| Companion ΔKs 0.2–0.75 | — | [estimated] | needs Ks ML relation, unstated |
| TESS Sector 91, S/N≈1 | — | [not-found] | draft only |
| Thresholds 1.5%/10⁻³/1%; Shporer three | — | [looked-up] | Giacalone+2021; Shporer+2017 (links §3) |
## Bottom line for second AI assistant
Previous-work claims are solid and now source-verified; no competing validation/rejection exists in anything searchable. Fix before any circulation: (1) 375 → 370 pc (or state uncorrected parallax), (2) NFPP=0 justification (brightness argument is wrong; replace with centroid/TRICERATOPS reasoning or compute a nonzero NFPP), (3) reconcile 0.029/0.52 = 0.056 vs applied 0.07 and stress-test 0.35 vs applied 0.51, (4) abstract 1.5% → 1.52%, (5) explain free-fit density 1.5 vs table-implied 1.96.
2026-12-22 01:35 PST, second AI assistant: S3 part B luminosity (1/2)
# S3 piece B — luminosity test: attack + independent redo (private)
Target: EPIC 249707254. Draft claim: residual x=+0.085 mag (fainter than GALAH
single-star M_Ks sequence, scatter 0.075), binaries q>0.6 pass 29/1345=2.2%
(95% UL 2.9%), singles pass 52%, FPP factor 0.07 (q>0.6), 0.21 (0.4–0.6), 1 below;
595 unlit DR4 orbits pass 18% (stress test).
## Bottom line
- Direction is right and factor ~0.07 for q>0.6 is defensible, but it is a
  tail/pass-fail ratio with a data-chosen margin, not the likelihood ratio of
  the observed residual. The Gaussian-core LR is far smaller (~1e-3); the real
  factor is set entirely by non-Gaussian tails/systematics, which the draft
  calibrates only partly consistently.
- My corrected factor: **q>0.6: 0.03–0.12 (central ~0.06); q 0.4–0.6:
  0.10–0.30; q<0.4: 0.3–1**. Scenario-weighted (99% q>0.55) ≈0.04–0.13, vs
  draft effective 0.06/0.87=0.069. FPP 0.87%×factor ≈ **0.035–0.11%**.
  Validation (<1.5%, even <1%) survives unless the unlit/WD-like pass rate
  (~0.35–0.62 factor) is applied to host-capable companions, which it should
  not be (see §5). [computed-here]/[estimated]
## 1. Independent redo (own sample, public catalogs)
Provenance: Gaia archive TAP (https://gea.esac.esa.int/tap-server/tap/sync)
queried 2026-12-22. **Gaia DR4 tables ARE public in this tool** (gaiadr4.*
schema present), contrary to the task's caution; I used DR4, not DR3 proxy.
VizieR TAP returned empty/disconnected, so no GALAH/2MASS/El-Badry pull —
[not-found] via that route; resolved-pair query failed 503/408 after 8 retries
[not-found]. Scripts/data: hidden_files/s3-B/{tap,fetch2,analyze,analyze2,
analyze3,analyze4}.py, {singles,sb2,nssmasses,target_dr4}.csv. [computed-here]
My test is M_G,0 (dereddened, parallax-bias-corrected) vs Gaia teff+[M/H] —
NOT M_Ks vs GALAH, so it is a consistency check, not a replication. Caveat
that turns out to matter (§3): Gaia APs are fit using G+parallax, so the
sequence is partly circular.
- Target [computed-here]: DR4 parallax 2.644±0.013, tentative bias −0.0599 →
  corrected 2.704 mas (matches draft). G=13.888, M_G=6.048, A_G=0.255,
  M_G,0=5.794, Gaia teff=5216 K, [M/H]=−0.08 (GALAH: 5210 K, −0.23),
  logg=4.57, RUWE=0.926.
- Singles: 16,385 stars, random_index<4e7, ϖ 2–8 mas, ϖ/σ>50, teff
  4600–5900, [M/H] −0.7..0.3, logg 4.25–4.85, RUWE<1.2, A_G<1. Robust
  M_G,0(teff,[M/H]) sequence: MAD scatter **0.039 mag**, target residual
  **+0.020**, singles pass (resid≥−0.015, draft threshold) 67.7%.
  Teff-only sequence: scatter 0.110, target +0.099, singles pass 55.2%
  (≈draft's 52%). Adding logg: scatter collapses to 0.015 — circularity demo.
- Binaries, same sequence/threshold [computed-here]:
  - EclipsingSpectroSB2 (only SB2 type with mass_ratio+ϖ>1 returned; n=334,
    median teff 6373, logg 3.77 — evolved, NOT matched): q>0.6 pass
    13/294=4.4%, median resid −1.77. Factor 4.4/67.7=0.065.
  - NSS masses (m1 0.6–1.15, q=m2/m1), dwarf-matched (logg/teff/[M/H] as
    singles): q>0.6 & fluxratio>0.1 (lit) pass **5.8%** (n=1421, med −0.22)
    → factor 0.086; q 0.4–0.6 lit pass 9.7% → 0.14. q>0.6 fluxratio<0.01
    (unlit) pass **41.8%** (n=306) → factor 0.62. All q>0.6 dwarf pass 26.1%
    → 0.39. Dwarf+RUWE<1.4 lit q>0.6: 1/30 pass (small n).
  - KDE density-ratio LR at target residual (bw 0.03–0.15): SB2 q>0.6
    0.009–0.014; NSS lit q>0.6 0.05–0.24 (bw-sensitive); NSS all q>0.6
    0.11–0.33.
- Reading: lit, dwarf-matched binaries pass ~4–6%, not 2.2% — but my
  threshold/sequence/scatter differ from draft's, and my binaries are
  astrometric (photocenter-selected, §4). Factor ~0.06–0.09 either way.
## 2. Statistics: UL/0.52 is not the LR
- Arithmetic [computed-here]: 29/1345=2.16%, Clopper–Pearson 95% UL=2.93%,
  /0.52 = **0.056**, not 0.07. Posterior mean (Beta) factor = 0.043. Using
  0.07 already pads by ~25%; say so or fix.
- Pass = resid ≥ x−0.1 = −0.015 (inferred; singles 52% only consistent with
  this). That is P(pass|bin)/P(pass|single) for coarsened data with threshold
  chosen from the observed x — not P(x|bin)/P(x|single). Margin sensitivity
  (Gaussian, σ=0.075, excess 2.5log10(1+q^3)) [computed-here]: margin
  0/0.05/0.1/0.2 → q=0.6 factor 0.0003/0.0015/0.0074/0.10; q=0.5:
  0.018/0.047/0.11/0.46. The 0.1 mag margin is doing orders of magnitude of
  work and is unprincipled; larger margin = more conservative. Report the
  density LR plus an explicit tail model instead, or pre-specify the cut.
- Gaussian density LR at x=+0.085, σ=0.075 [computed-here]: q=0.5: 0.034,
  q=0.6: 7e-4, q=0.8: 2e-11; uniform q>0.55: 3.4e-4. With σ inflated to
  0.12/0.15 (systematics): q>0.55 LR 0.016/0.046. With x shifted to 0
  (extinction/metallicity, §3) and σ=0.12: 0.057. So the core never justifies
  0.07; only tails do. Tail model: if fraction f of binaries have a
  disturbed measurement passing like singles, factor ≈ f + core. Draft
  f≈2.2% → 0.022; my lit samples f≈4–6% → 0.04–0.06 before denominator.
  Mixing a frequentist 95% UL numerator with a point-estimate denominator
  inside a Bayesian FPP is incoherent but conservative-ish; cleaner:
  posterior-predictive pass rate with Beta prior, or LR with tail mixture.
- Conditioning: factor must be P(luminosity data | companion scenario AND
  speckle+astrometry survival), not marginal over all binaries. Survivors
  are twin-heavy (photocenter still) → luminosity excess largest → true
  conditional factor smaller. Survivors also have clean ϖ/RUWE like target
  (0.93); draft passers are mostly disturbed-ϖ, so conditioning on clean
  astrometry lowers pass rate further. Both effects make draft conservative.
  Offsetting: within q>0.6 bin, calibration q-distribution ≠ scenario
  q-posterior (host-capable weight may pile at q≈0.55–0.65, where excess is
  only 0.17–0.24 mag). Integrate factor(q) over scenario draws, don't bin.
## 3. Consistency: metallicity, extinction, parallax, labels
- Extinction [computed-here]/[looked-up]: target A_G=0.255 → A_V≈0.32
  (A_G/A_V≈0.79), A_Ks≈0.025–0.036 (A_Ks/A_V≈0.08–0.11). If draft M_Ks is
  not dereddened and comparison stars are nearer/less reddened (my singles
  median A_G=0.17, SB2 0.09, NSS 0.24), target residual is inflated faintward
  by ~0.01–0.03 mag — up to 1/3 of +0.085. Draft must state A_Ks handling
  for target/singles/binaries identically. [not-found in draft]
- Metallicity [computed-here]: Gaia [M/H]=−0.08 vs GALAH [Fe/H]=−0.23.
  My sequence dM_G,0/d[M/H]=−0.70 mag/dex → 0.15 dex = 0.10 mag in G
  (target resid +0.020 → −0.048 if [Fe/H]=−0.23 inserted). In Ks the
  coefficient is smaller (Mann+2019: M_Ks–mass ~metallicity-independent
  [looked-up]) but at fixed Teff, dM_Ks/d[Fe/H] ~0.2–0.4 mag/dex [estimated]
  → 0.03–0.06 mag ambiguity. α-enhancement unaccounted. Which [Fe/H] scale
  the binaries are on is unstated. [not-found in draft]
- Parallax [computed-here]: zero-point correction is 0.060 mas = 0.048 mag
  in M at ϖ=2.70. Applied to all — good — but zp depends on magnitude/color/
  position; differential zp ~0.01–0.02 mas = 0.008–0.016 mag [estimated].
  Disturbed parallaxes in calibration binaries inflate pass rate
  (conservative) but are not representative of a RUWE=0.93 target (§2).
  RUWE cuts: singles presumably clean, binaries not — asymmetric, conservative
  for factor, but then "52%" denominator and numerator are different
  populations; state cuts for all three samples.
- Label circularity — biggest unaddressed risk [looked-up]: GALAH DR4 labels
  are "refined using astrometric data from Gaia and 2MASS photometry"
  (Buder+2025, arXiv:2409.19858) and include A_Ks as a label. So Teff/[Fe/H]
  are partly fit to the same M_Ks being tested; sequence scatter 0.075 is
  partly shrunk, and a binary's excess can be absorbed into Teff/logg/[Fe/H].
  My Gaia-AP version shows the extreme (scatter 0.110 teff-only → 0.039
  +[M/H] → 0.015 +logg). Draft needs: sequence from spectrum-only labels
  (GALAH iteration 1) or a demonstration that refinement shifts residuals
  ≪0.085. Magnitude for GALAH: [not-found].
- Teff of binaries [not-found in draft]: if calibration Teff is primary-only
  (resolved pairs) vs blended spectrum for a <0.1″ companion, blended Teff is
  cooler → sequence fainter → true excess larger → calibration conservative.
  If Teff is GALAH blended, analogous. Draft must say which. Slope
  dM_Ks/dTeff≈−0.09 mag/100K [estimated]; Teff σ=60K → 0.054 mag, comparable
  to scatter — Teff errors belong in σ, not just sequence scatter.
## 4. Selection effects
- Blended 2
2026-12-22 01:35 PST, second AI assistant: S3 part B luminosity (2/2)
MASS pairs (1215/1345): separations ~0.5–2″ (Gaia-resolved,
  2MASS-blended) = 190–750 AU at 375 pc, vs companions that matter <0.1″
  (<37 AU). Luminosity excess itself is separation-independent, but:
  (a) twin excess q≳0.95 is strongest at short periods and weakens with
  separation (El-Badry+2019, arXiv:1906.10128 [looked-up]) → wide-pair
  calibration underweights twins relative to close scenario (conservative,
  since twins are easiest to catch) but also underweights q≈0.6? No —
  p(q) below 0.95 is roughly separation-independent [looked-up].
  (b) 2MASS PSF photometry at 1–2″ may assign only part of companion flux →
  measured excess too small → pass rate too high → conservative.
  (c) Wide pairs: primary may be evolved/subgiant more often; subgiant
  primaries/secondaries are brighter at fixed Teff → pass rate too low →
  anti-conservative. My SB2 (logg 3.77) and NSS (logg 4.34 vs singles 4.56)
  show this is real: dwarf-matching raised NSS lit pass to 5.8% from 4.4%
  (all) and unlit to 41.8% from 30%. Draft: match logg/evolutionary state,
  not just Teff. [computed-here]
- q definition: mass ratio from orbits/SB2 vs inferred from Δmag for resolved
  pairs (mass–luminosity assumed, metallicity/age dependent) — errors scatter
  systems across q=0.6 boundary, diluting bin contrast. q>1 (companion more
  massive, dominates spectrum): symmetric argument holds only if sequence is
  evaluated at blended Teff; state it.
- Triples: extra light → brighter → easier to catch, except planet host is a
  faint tertiary whose light is swamped — then total excess is even larger.
  Triples do not rescue the FP scenario. Hierarchical triple with WD +
  MS host: excess = MS host light, same test. [estimated]
- Evolved companion: brighter per unit mass → easier. Young/pre-MS companion:
  brighter. Only dark/faint companions escape — next section.
## 5. Unlit sample / white dwarfs
Draft stress test (18% pass → factor 0.35, FPP 0.44%) mixes populations.
A q>0.6 WD cannot host this signal: depth 0.11% of total light with WD flux
≪1% implies ≫10% eclipse of the WD, wrong duration/shape for 15.5 d.
So unlit pass rate is NOT a scenario weight; it bounds (i) contamination of
the lit calibration sample by misclassified dark companions (which would
inflate pass rate — draft excluded them, good) and (ii) q-inference failure.
My numbers [computed-here]: dwarf NSS q>0.6 fluxratio<0.01 pass 41.8%,
flux 0.01–0.1 pass ~9.5% (all-log g), >0.1 pass 5.8% (dwarf). The gradient
with fluxratio is the point: pass rate tracks companion light, as physics
requires. If fraction w of "lit" calibration were actually dark, corrected
pass = (0.058−w·0.42)/(1−w); w=0.05 → 3.9%. Conversely if scenario allowed
w=0.1 dark hosts, factor = 0.9·0.06+0.1·0.62 = 0.116. Report stress test as
misclassification bound, not FPP variation. WD contamination in NSS
astrometric samples is substantial (~3200 likely MS+WD in DR3 [looked-up],
arxiv.org/html/2311.17145v2) — fluxratio cut is essential and draft's
"light from both stars" criterion needs a quantitative threshold.
## 6. Corrected factor (computation)
q>0.6: core LR 0.0003–0.046 (σ 0.075–0.15, x 0.085) [computed-here];
empirical tail pass 2.2% (draft) to 5.8% (mine, dwarf lit) with singles
denominator 0.52–0.68 → 0.043–0.086; KDE LR 0.009–0.15. Adopt
**0.03–0.12, central 0.06**. Draft 0.07 inside range.
q 0.4–0.6: Gaussian LR at q=0.5: 0.034 (σ.075) to 0.27 (σ.12); empirical
mine 0.14, draft 0.21. Adopt **0.10–0.30**.
q<0.4: excess ≤0.07 mag, LR ~0.24–0.44 at q=0.4 [computed-here]; draft 1 is
conservative. Adopt **0.3–1**.
Effective: 0.87% × 0.04–0.13 ≈ **FPP 0.035–0.11%** (draft 0.06%).
Even factor 0.2 → 0.17%; unlit stress 0.35–0.62 → 0.30–0.54%, still below
Giacalone 1.5% and Morton 1%. Luminosity test is not the validation's weak
point; label circularity + extinction/metallicity bookkeeping are.
## Required fixes before submission
1. State A_Ks, [Fe/H] scale, Teff source (primary vs blended), logg/RUWE/ϖ-SNR
   cuts identically for target/singles/binaries; dwarf-match binaries.
2. Address GALAH label refinement circularity (spectrum-only labels or bound).
3. Replace margin/UL factor with density LR + tail mixture, integrated over
   scenario q draws conditional on astrometry survival; fix 0.056 vs 0.07.
4. Quantitative fluxratio threshold for "lit"; reframe unlit as
   misclassification bound.
5. Sensitivity table: x shifted ±0.04 (extinction/[Fe/H]), σ 0.075→0.12.
## Provenance
[computed-here] Gaia DR4 TAP queries + analysis in s3-B/ (above); Gaussian/
Beta arithmetic in-line. [looked-up] GALAH DR4 arXiv:2409.19858
(http://arxiv.org/abs/2409.19858); El-Badry+2019
(https://arxiv.org/abs/1906.10128?context=astro-ph); Mann+2019
(https://ui.adsabs.harvard.edu/abs/2019ApJ...871...63M/abstract);
A_Ks/A_V≈0.08–0.11, A_G/A_V≈0.79 (https://arxiv.org/pdf/2607.11080.pdf);
MS+WD NSS (https://arxiv.org/html/2311.17145v2); GSP-Phot inputs
(https://gea.esac.esa.int/archive/documentation/GDR3//Data_analysis/chap_cu8par/sec_cu8par_apsis/ssec_cu8par_apsis_gspphot.html).
[estimated] dM_Ks/d[Fe/H], dM_Ks/dTeff, differential zp, triples.
[not-found] GALAH/2MASS/El-Badry via VizieR (TAP empty/disconnected);
resolved-pair sample (503/408); draft's A_Ks/[Fe/H]/Teff-source/cuts;
GALAH circularity magnitude.
2026-12-22 01:35 PST, second AI assistant: S3 part C double-counting+thresholds (1/4)
# S3 Piece C — Double-counting audit and validation-threshold referee test
Private draft review. Labels: **[DRAFT]** = claim/number in `s3-draft.txt`; **[SOURCE]** = read at source, link given; **[CALC]** = arithmetic from draft numbers; **[INFERENCE]** = my judgement. No number below is a re-run of the author's code; where the draft does not state the exact weighting equation, that ambiguity is itself the finding.
## Verdict in one paragraph
[INFERENCE] The three constraints are physically complementary, and a correctly normalised joint simulation would not double-count them. But as written, the draft does not prove that: it asserts "the companion prior was replaced by the fraction of simulated orbits that survive each test, so no constraint is counted twice" [DRAFT §5] without giving the equation that replaces TRICERATOPS's built-in imaging weight, without stating whether survival was computed jointly per orbit or as a product of marginals, and without a scenario-by-scenario breakdown showing the companion constraints were applied to planet-on-primary-with-companion (PTP) as well as to the false-positive scenarios. Each of those three omissions can move the FPP by tens of percent to a factor ~2, i.e. across the 1% line for the imaging+astrometry value (0.87%) though not for the headline 0.06%. Separately, NFPP = 0 exactly is not defensible, the Giacalone thresholds were calibrated on 2-minute TESS data and explicitly not on 30-minute cadence data, and TRICERATOPS's FPP excludes instrumental false alarms by construction. A referee would, in my judgement, accept "statistically validated" only as a conditional, astrophysical-FPP statement after the fixes in §4; the unqualified title claim would draw a major-revision objection.
---
## 1. What TRICERATOPS already does (so we know what could be counted twice)
- [SOURCE] Scenario taxonomy: 15 target scenarios — no companion (TP, EB, EBx2P), unresolved bound companion (PTP, PEB, PEBx2P, STP, SEB, SEBx2P), unresolved foreground/background star (DTP, DEB, DEBx2P, BTP, BEB, BEBx2P) — plus NTP/NEB/NEBx2P per nearby star bright enough to host the signal. FPP = 1 − (P_TP + P_PTP + P_DTP); note PTP (planet on primary, companion present) and DTP count as "planet", STP (planet on the companion) counts as false positive. NFPP = P_NTP + P_NEB + P_NEBx2P, "the probability that the observed transit originates from a resolved nearby star". Giacalone et al. 2021, §2.2, §2.4, Eqs. 4–5: https://ar5iv.labs.arxiv.org/html/2002.00691v2
- [SOURCE] Companion prior: q_long (bound companion mass ratio) is drawn from a broken power law extrapolated from Moe & Di Stefano 2017 for Sun-like stars, p(q) ∝ q^0.3 (0.1–0.3), q^−0.95 (0.3–1.0), with twin excess F_twin = 0.05 for q > 0.95; q_short (eclipsing-binary companion) has F_twin = 0.3. There is **no explicit separation/period draw** for the bound companion in the marginal likelihood. Instead each draw gets a weight w^(n): (1) Δmag from target mass and q_long draw, (2) contrast curve → angular separation beyond which the companion would have been detected, (3) convert to orbital period via parallax and masses, (4) Moe & Di Stefano Eq. 23 → frequency of bound companions; w capped at 1, w = 1 for scenarios with no unresolved companion, and 2.2″ assumed if no imaging. The transit likelihood is multiplied by w^(n). Giacalone et al. 2021, §2.4.2–2.4.3, Eq. 15: https://ar5iv.labs.arxiv.org/html/2002.00691v2 ; code: https://github.com/stevengiacalone/triceratops
  - [INFERENCE] So the contrast curve is **already inside** stock TRICERATOPS, folded into w together with the Moe & Di Stefano companion frequency. Any external "imaging survival fraction" multiplied on top of a stock run that was also given the contrast curve counts imaging twice; any replacement of w by a bare survival fraction discards the absolute companion-frequency normalisation that w carries. The draft must show which of these it did (see §2.1).
- [SOURCE] Planet prior: only shape priors — period broken power law (flat above 10 d) and radius broken power law (flat 0.5–3 R⊕, ∝ R_p^−4 for FGK dwarfs 3–6 R⊕). The overall planet-vs-binary occurrence prior (which would favour planets 10–100×) was deliberately **omitted** because in testing it "gave transiting planet scenarios too much of an advantage" and caused FPs to be classified as planets. Stellar M/R/T_eff are assumed known exactly (no marginalisation); eccentricity fixed at zero; marginal likelihood by arithmetic-mean (simple) sampling with N = 10^6. Giacalone et al. 2021, §2.4.1–2.4.3: https://ar5iv.labs.arxiv.org/html/2002.00691v2
- [SOURCE] Moe & Di Stefano 2017 fit joint f(M1, q, P, e) ≠ f(M1)f(q)f(P)f(e): q and P distributions are interrelated, twin excess is period-dependent, companion frequency (q > 0.1) is 0.50 ± 0.04 per solar-type primary. Abstract: https://arxiv.org/abs/1606.05347v1 (ADS: https://ui.adsabs.harvard.edu/abs/2017ApJS..230...15M/abstract)
- [SOURCE] Threshold calibration: tested on 68 TOIs (28 confirmed planets, 40 FPs; instrumental false alarms discarded because "our tool does not test for" them; R_p < 8 R⊕; ≥3 transits; first sector only). Validated = FPP < 0.015 and NFPP < 10^−3, chosen because the usual VESPA standard is FPP < 1% and 0.015 rounds to 1% — i.e. the 1.5% is a rounding of the 1% standard, not a looser standard. FPP alone is unreliable at SNR < 15. With 30-minute cadence data "there does not appear to be a region of parameter space in which planets can be confidently validated"; conclusions require "high cadence observations". Giacalone et al. 2021, §4, §8: https://ar5iv.labs.arxiv.org/html/2002.00691v2
## 2. Double-counting audit, channel by channel
### 2.1 Imaging weight w vs external survival fraction — the central ambiguity
[DRAFT] Speckle Δm = 4.3/3.6 at 0.1″, no limit inside 0.1″; FPP imaging-only 1.52% (simple sampling 1.64%). Astrometry sim draws mass ratios/periods "assumed by TRICERATOPS, which follow Moe & Di Stefano for periods above 2500 d". §5: "The companion prior was replaced by the fraction of simulated orbits that survive each test, so no constraint is counted twice."
[INFERENCE] Three possible implementations, with opposite signs:
1. **w_new(q) = w_imaging(q) × S_astrom+lum(q | imaging survivors)** — correct, no double count. This is presumably what was done, since imaging-only 1.52% ≈ stock-like 1.64% [CALC: ratio 1.08], but the draft never writes it.
2. **Stock TRICERATOPS given the contrast curve, then multiplied by S_all (including imaging survival)** — imaging counted twice; STP suppressed by an extra factor S_imaging. [CALC] At 375 pc, 0.1″ = 37.5 AU, P ≈ 190 yr for M_tot ≈ 1.4 M⊙; a q ≳ 0.55 companion (ΔK_s 0.2–0.75 mag [DRAFT]) is far above the Δm ≈ 4 speckle limit, so imaging survival ≈ fraction of Moe-distribution companions projected inside 0.1″ at the 2018 epoch — plausibly S_imaging ~ 0.3–0.6 for the long-period population. Double-counting it would understate the STP weight, hence FPP, by that factor: a reported 0.87% could really be ~1.5–2.9%, and 0.06% could be ~0.1–0.2%. Direction: anti-conservative, and decisive for the imaging+astrometry claim.
3. **w replaced by bare survival fraction S_all(q)** — drops the Moe absolute companion frequency (~0.5 companions q > 0.1 per solar-type primary [SOURCE above], less in the relevant q/period window), inflating STP by 1/frequency. Direction: conservative. The near-agreement of 1.52% with the simple-sampling 1.64% argues against this, but a referee cannot verify from the text.
Required fix: one displayed equation for w_new per scenario, plus the imaging-only run reproduced with stock TRICERATOPS + contrast curve as an anchor.
Also: [INFERENCE] drawing (q, P) from Moe & Di Stefano in the astrometry simulation and then weighting by survival is **not** double-counting the prior — it is the prior-predictive integral — provided survival is conditional on the same q draw that TRICERATOPS's light-curve likelihood weights. If instead a single q-marginal survival fraction S̄ = E_q[S(q)] is applied to every draw, the q-prior is effectively applied twice in a subtler way: once in the TRICERATOPS sampling of q_long and once inside S̄, and the correlation between transit likelihood L(q) (99% of STP weight at q ≳ 0.55 [DRAFT]) and S(q) is lost. For the luminosity test the draft does condition on q bins (factors 0.07 / 0.21 / 1) [DRAFT] — good. For astrometry it does not state the conditioning. S_astrom(q) is strongly q-dependent: photocentre offse
2026-12-22 01:35 PST, second AI assistant: S3 part C double-counting+thresholds (2/4)
t ∝ |q/(1+q) − L2/(L1+L2)|, which → 0 for twins (draft: "near-twins remain because their photocenter barely moves") and is large at q ~ 0.55–0.7 [CALC with L ∝ M^4–5: |B−β| ≈ 0.27, 0.22, 0.12, 0 at q = 0.55, 0.7, 0.85, 1.0]. A q-marginal S would overstate survival of the L-weighted (high-q) draws if low-q draws survive more, or understate it via the twin spike; either way it must be S(q), ideally S(q, P) joint with the transit draw.
### 2.2 Luminosity factor on astrometry survivors — correlation mostly makes the draft conservative, with one anti-conservative exception
[DRAFT] Luminosity pass rate for q > 0.6 binaries 2.2% (95% UL 2.9%), single stars pass 52%, FPP uses ratio of rates per q bin from upper limits (0.07 for q > 0.6). Most binary passers "have badly disturbed parallaxes, unlike EPIC". Stress test with unlit-orbit pass rate (18%) gives 0.44%.
- [INFERENCE] Multiplying marginal pass rates assumes independence conditional on q. The correlations run mostly in the conservative direction: (a) astrometry survivors are enriched in near-twins, exactly where the luminosity excess is largest (ΔK_s → 0), so conditional luminosity pass among survivors < marginal at fixed broad q bin — unless q bins are fine enough to capture the twin spike, which "q > 0.6" is not; (b) binaries that escape the luminosity test via disturbed parallax are the same systems that produce astrometric signal/RUWE, and EPIC's parallax/χ²/RUWE are clean [DRAFT], so P(pass luminosity | clean Gaia astrometry) < 2.2% marginal. Using the marginal 95% upper limit therefore overstates joint survival — FPP overstated, perhaps by a factor of a few. This is a virtue, but the draft should claim it explicitly rather than imply independence.
- [INFERENCE] The anti-conservative exception: the ratio-of-rates factor (0.07) is a Bayes factor for STP vs single-star TP only if the same luminosity likelihood is applied to **every** scenario containing a companion — PTP, PEB, SEB, BTP/BEB as well as STP — and the single-star pass rate (0.52) to TP. If the factor was applied only to false-positive scenarios, PTP probability (counted as "planet" in FPP [SOURCE §1]) stays inflated and FPP is understated. [CALC] If PTP is a fraction f of the pre-luminosity planet probability, the understatement factor is 1/(1 − 0.93f): f = 0.1 → 1.10×, f = 0.2 → 1.23×, f = 0.3 → 1.39×. PTP is not negligible in general (Giacalone's worked example: PTP 0.22 vs STP 0.31 [SOURCE §3.1 of Giacalone]); the draft gives no scenario breakdown, so this cannot be checked. Same point applies to imaging/astrometry survival: it must multiply PTP/PEB/SEB too, not only STP.
- [INFERENCE] Using 95% upper limits of pass rates per q bin, then ratios of those limits, is not a posterior; it is a conservative bound stacked on a point-estimate FPP. Fine if labelled as such; the headline 0.06% should be presented as an upper-bound-style estimate, with the central-rate value also given.
### 2.3 Imaging (0.1″) vs astrometry sensitivity overlap
[CALC] 0.1″ at 375 pc = 37.5 AU. Gaia epoch astrometry over 5 yr with 0.045 mas rms [DRAFT] is sensitive to photocentre motion at separations of a few AU (a = 5 AU = 13 mas × |B−β| ~ 0.1–0.3 → 1–4 mas, ≫ rms) out to decades-long periods. The two tests therefore overlap heavily in the ~5–40 AU range (except near-twins, which astrometry misses and imaging catches beyond 0.1″, and very close pairs, which imaging misses).
[INFERENCE] Joint survival must be evaluated per simulated orbit (projected separation at the 2018 speckle epoch **and** photocentre motion at the Gaia scan times/angles, same orbital elements). If the draft instead multiplied marginal survival fractions, the overlap region is penalised twice and FPP is understated: with S_img ~ 0.5, S_ast ~ 0.6, product 0.30 vs true joint anywhere in 0.30–0.50 depending on correlation — up to ~1.7× anti-conservative. The draft's Fig. 3 ("fraction excluded by imaging and Gaia astrometry") suggests a joint calculation, but the text ("fraction of simulated companions excluded by imaging and astrometry", "survive each test") does not state it unambiguously, nor whether projected separation (not semi-major axis) and the different epochs were used. One sentence fixes this; without it a referee must assume the product.
### 2.4 Stellar parameters, density, parallax — reuse is not double-counting, but circularity favours TP
- [SOURCE] TRICERATOPS fixes M/R/T_eff exactly and derives companion properties from mass via empirical splines; the transit-shape likelihood therefore already encodes the adopted stellar density/radius. Giacalone §2.3–2.4.3.
- [DRAFT] Same T_eff/[Fe/H] (GALAH) select the luminosity comparison sequence and define EPIC's residual; same parallax enters M_Ks, the Gaia 5-parameter fit whose χ² is the astrometry test, and the imaging separation→period conversion in w; adopted R⋆/M⋆ assume a single star; free-fit density agreement (1.5 vs 1.9 ρ⊙) is cited as vetting, and the same folded light curve (duration/shape) is the TRICERATOPS likelihood.
[INFERENCE] None of this is arithmetic double-counting **if** it is one joint model, but three narrative double-uses should be removed: (i) density agreement and TRICERATOPS shape likelihood are the same duration information — do not present as independent confirmations; (ii) R⋆/M⋆/T_eff derived assuming singleness are then used to test singleness (luminosity) and to compute STP dilution/radius — if a companion contributed to the GALAH spectrum/photometry, the "primary" parameters are composite and the TP scenario is favoured by construction. This is exactly the Shporer et al. failure mode (§3). Marginalising over stellar parameters, or at least a sensitivity run with R⋆/M⋆ shifted by the companion-contamination amount, is the fix; (iii) parallax is common to luminosity and astrometry — handled conservatively per §2.2, but say so.
### 2.5 Planet occurrence prior — not double-counted; if anything the FPP is conservative, but it is a score, not a posterior
[SOURCE] TRICERATOPS omits the overall occurrence prior (§1). [INFERENCE] So the draft's FPP does not double-count occurrence; including a true occurrence prior would lower FPP by up to the 10–100× Giacalone discuss, which is precisely why they omitted it. Conversely, STP assumes a planet around the secondary with the same radius/period priors as around the primary, with no suppression for planet occurrence in binaries — conservative (overstates STP). The radius prior does penalise STP: [CALC] depth ~1100 ppm, q ~ 0.7 companion diluting by factor ~1.4 in flux → undiluted depth on secondary ~0.39%, R_p ≈ 4 R⊕, in the R_p^−4 part of the FGK prior [SOURCE]. That penalty (population occurrence) and the luminosity factor (this star's photometry) are distinct information, not double-counting, though both bite hardest at high q. The draft's "FPP depends on the TRICERATOPS planet and binary priors" [DRAFT §7] should be made specific: which priors, and that the calibrated thresholds apply to this prior-free score, not to a true posterior probability. The twin-tripling variation (0.87% → 1.71% without luminosity [DRAFT]) already shows the binary prior is load-bearing at the 1% line.
### 2.6 Importance sampling replacing TRICERATOPS sampling
[DRAFT] Simple sampling ~120 effective draws in companion scenario; importance sampling 15,000 effective draws, MC error < 2% of each main value; imaging-only simple 1.64% vs importance 1.52%.
[CALC] 1.64 vs 1.52 is a 7.9% relative difference — consistent with ~9% MC error at ESS 120, so no contradiction, but it also means the only cross-check available differs by more than the claimed <2% error of the new estimator. [INFERENCE] A referee will ask: proposal distribution, whether weights include prior/proposal ratio for **all** scenarios (not just STP), ESS and max weight/Pareto-k per scenario, seed-to-seed scatter (Giacalone ran 20 trials and reported mean ± sd for validated TOIs [SOURCE §6]), and a benchmark reproducing stock TRICERATOPS FPPs on Giacalone's 68-TOI test set or at least on this target with imaging only. ESS = 15,000 in the companion scenario does not by itself prove the estimator is unbiased for the ratio that defines FPP, especially if the proposal was tuned on the same light curve. Until benchmarked, the modified code also breaks the direct applicability of Giacalone's calibrated thresholds, which were calibrated on the stock estimator's output distribution.
### 2.7 NFPP = 0 — not a TRICERATOPS NFPP
2026-12-22 01:35 PST, second AI assistant: S3 part C double-counting+thresholds (3/4)
, and exact zero is indefensible
[DRAFT] "Brightest Gaia source within 12.5″ has G = 19.4 and is too faint to cause the signal, so NFPP = 0"; NFPP = 0 in all table rows; ghost/crosstalk test on 1665 module targets, with the caveat that an untargeted star could escape.
[SOURCE] NFPP is defined over resolved nearby stars in the input catalog bright enough that δ_obs/X_s < 1, i.e. it depends on aperture flux fraction X_s, not just magnitude (Giacalone §2.1–2.2).
[CALC] Depth ~1100 ppm needs a contaminant flux fraction ≥ 0.0011 even for a total eclipse, i.e. up to ΔG ≈ 7.4 mag fainter than G = 13.9 could do it if fully in the aperture. A G = 19.4 star is ΔG = 5.5, flux ratio 0.0063; if all its flux were in the aperture a 17% eclipse would reproduce the signal. "Too faint" therefore rests entirely on its separation/aperture flux fraction, which the draft does not give. [INFERENCE] Report instead: the star's separation, X_s in the actual K2 aperture, the implied required eclipse depth, a Gaia completeness limit, and an upper bound NFPP < 10^−3 (or the Monte Carlo upper limit ~1/ESS) under stated assumptions — never 0. The search radius also needs justification against Cabrera et al. (§3): their K2-92b contaminant was ~15″ away, outside the 12.5″ radius used here, and K2 pixels are ~4″ with apertures extending several pixels. The centroid constraint (~0.4″ [DRAFT]) and module-wide fold test are good evidence, but they are not an NFPP calculation and the untargeted-star caveat [DRAFT] contradicts NFPP = 0 in the same paper.
## 3. Would a referee accept "statistically validated"? Evidence from the failure literature
- [SOURCE] Morton et al. 2016 (vespa): FPP < 1% → validated; 1935/7056 KOIs below 1%, 1284 newly validated — but only for KOIs with "reliable" calculations (on-target positional probability > 0.99 and reliability score > 0.3); model-set incompleteness can yield "improperly validated planets". https://ar5iv.labs.arxiv.org/html/1605.02825
- [SOURCE] Cabrera et al. 2017: K2-78b, K2-82b, K2-92b validated by Crossfield et al. with vespa FPP < 1% (0.31%, 0.059%, 0.12%) are background EBs **inside the photometric aperture but outside the high-resolution imaging field**; "not a statistical fluctuation, but the consequence of not including all the available information"; independent confirmation "mandatory" for individual systems. https://arxiv.org/pdf/1707.08007
  - [INFERENCE] Directly on point for NFPP/aperture completeness (§2.7) and for any claim resting on imaging field-of-view limits. The draft's centroid + aperture/module tests are the right antidote but must be quantified to Cabrera's standard (depth vs aperture size, contaminant search beyond the aperture).
- [SOURCE] Shporer et al. 2017: K2-51/67/76, statistically validated warm Jupiters (P = 12–24 d), are 0.09–0.16 M⊙ stars; causes include poor host-star characterisation (radii underestimated 20–30% for two), secondary eclipse missed on eccentric orbits, radius degeneracy of smallest stars vs gas giants. https://arxiv.org/pdf/1708.08455
  - [INFERENCE] Only partly analogous: this candidate is 2.67 R⊕, not Jupiter-radius, so the transiting object itself being a star is not the live scenario — the live scenario is a planet on an unseen companion (STP), which would still be a planet. But the host-characterisation lesson applies to §2.4, and the eccentric-secondary lesson applies to the draft's phase-0.5-only secondary limit (~100 ppm at phase 0.5 [DRAFT]; TRICERATOPS assumes e = 0 [SOURCE]). A full-phase secondary search should be stated.
- [SOURCE] Mullally et al. 2018; Burke et al. 2019: statistical validation that omits the systematic false-alarm (instrumental) hypothesis overstates confidence; Kepler-452b (and Kepler-186f) fall below 99% once false alarms are included; "the systematic false alarm hypothesis must be taken into account… for candidates that approach the detection threshold"; K2/TESS searches urged to quantify false-alarm rates; independent photometric detection or RV eliminates the term. Burke: https://ar5iv.labs.arxiv.org/html/1901.00506 ; Mullally abstract via https://ar5iv.labs.arxiv.org/html/1803.11307
  - [INFERENCE] This candidate is not in their danger regime (P = 15.5 d, six transits, box score 20.1 vs shuffled max 9.5 [DRAFT], vs small/long-period/near-MES-7.1), so the false-alarm term is plausibly ≪1% — but it is not in the FPP, TRICERATOPS calibration discarded instrumental FPs [SOURCE §1], and the EVEREST permutation test is uninformative (shuffled scores to 24.9 [DRAFT]). The validation claim must therefore be explicitly "astrophysical FPP", with signal reliability argued separately (two reductions + pixel-level recovery [DRAFT] help; a quantified false-alarm rate for Campaign 15 at this SNR would close it).
- [SOURCE] Giacalone thresholds: FPP < 0.015 (≈1% rounded) and NFPP < 10^−3, high-cadence data; no validation region at 30-min cadence; FPP unreliable alone at SNR < 15 (§1 above).
  - [INFERENCE] K2 long cadence is 29.4 min [DRAFT]. Duration 3.54 h gives ~7 points/transit × 6 transits and SNR ~20, so shape information is better than a typical 30-min TESS case, but the threshold transfer is uncalibrated and a referee can legitimately object. Mitigation: show FPP stability under cadence-smearing simulations, or validate the modified pipeline on known K2 planets/FPs at similar period/radius/SNR.
### Threshold arithmetic on the draft's own numbers
[DRAFT numbers; CALC ratios]
| Case | FPP | Giacalone <1.5% | Morton <1% |
|---|---|---|---|
| Imaging only | 1.52% (simple sampling 1.64%) | fails (abstract rounds to 1.5% — misleading) | fails |
| + Gaia astrometry | 0.87% | passes | passes nominally |
| …variations (errors ×2; twins ×3; P 100–2500 d added) | 1.06%; 1.71%; 0.98% | twins variation fails | two of three fail/at line |
| + luminosity | 0.06% | passes | passes |
| …variations | 0.06–0.13% | passes | passes |
| Stress (unlit-orbit pass rate) | 0.44% | passes | passes |
| Stress + errors ×2 + twins ×3 | 1.02% | passes | **fails** |
[INFERENCE] So: imaging alone does not validate (draft says this — good, but fix abstract rounding); astrometry alone validates only nominally and not robustly; the validation rests entirely on the luminosity test, and even then the combined worst case (1.02%, 17× the headline) fails Morton while passing Giacalone's rounded threshold. Any abstract/conclusion sentence must carry the stress range, not only 0.06%. Note also the decisive constraint is luminosity (2MASS + GALAH + Gaia parallax), not Gaia epoch astrometry alone — the title's "with Gaia DR4" over-attributes.
### Single light-curve reduction
[DRAFT] TRICERATOPS run on folded K2SFF only; EVEREST used as check; second pixel-level reduction recovers events and centroid. [INFERENCE] Cabrera's disproofs turned on reduction/aperture differences (EVEREST vs Vanderburg apertures). A referee will ask for the FPP recomputed on EVEREST (and ideally the independent reduction) — if FPP is stable across reductions, that is strong; reporting only one invites the objection that the likelihood, hence FPP, is reduction-dependent. This is cheap to do and should be in the table.
## 4. Exact sentences I would allow
**Title** (unqualified "Statistical Validation" only after §2.1/2.3/2.6/2.7 fixes and a second-reduction FPP; until then):
> "A 15.5-day sub-Neptune candidate transiting the K dwarf EPIC 249707254: astrophysical false-positive probability below 1% from speckle imaging, Gaia DR4 epoch astrometry, and a calibrated luminosity test"
**Abstract** (one sentence carrying the claim):
> "Combining speckle imaging, Gaia DR4 epoch astrometry, and a luminosity test calibrated on 1345 known binaries, we estimate an astrophysical false-positive probability of 0.06% (0.44% under a stress-test pass rate and 1.02% in a combined worst case; 1.52% with imaging alone and 0.87% with imaging plus astrometry), with no resolved nearby star able to produce the signal (NFPP < 0.1% under the stated aperture and catalog assumptions); the candidate therefore meets the Giacalone et al. (2021) validation thresholds, and the Morton et al. (2016) 1% threshold except in the combined worst case, conditional on the stated companion priors and excluding instrumental false alarms, which we assess separately."
**Conclusion**:
> "EPIC 249707254 b is statistically validated in the restricted sense that its astrophysical false-positive probability is below the Giacalone et al. (2021) thresholds once Gaia 
2026-12-22 01:35 PST, second AI assistant: S3 part C double-counting+thresholds (4/4)
DR4 astrometry and the luminosity constraint are included; it is not dynamically confirmed, its mass is unmeasured, and a single deeper high-resolution image at 0.02–0.1 arcsec would remove most of the remaining dependence on the luminosity calibration."
[INFERENCE] If the §2 fixes are not made, replace "statistically validated" everywhere with "likely planet" (Giacalone's FPP < 0.5, NFPP < 10^−3 class is easily met) and present 0.06% as a model-dependent estimate.
## 5. Minimum fix list for the referee
1. Display w_new equation per scenario; anchor imaging-only run to stock TRICERATOPS + contrast curve. (§2.1)
2. State joint per-orbit survival (projected separation at speckle epoch + Gaia photocentre, same elements), S conditioned on q (and P), applied to all companion-bearing scenarios including PTP; publish scenario probability breakdown. (§2.1–2.3)
3. NFPP as an upper bound with separation, aperture flux fraction, required eclipse depth, catalog completeness, search radius ≥ Cabrera contaminant scale; delete "= 0". (§2.7)
4. Importance-sampling benchmark vs stock code, per-scenario ESS/weights, seed scatter. (§2.6)
5. FPP on EVEREST/second reduction; full-phase secondary-eclipse search; stellar-parameter sensitivity. (§2.4, §3)
6. Carry stress range (0.44%, 1.02%) in abstract; fix 1.52% rounding; label FPP astrophysical-only and quantify/argue false-alarm term; acknowledge cadence/threshold-transfer caveat. (§3)
## Sources
- Giacalone et al. 2021, AJ 161, 24 — https://ar5iv.labs.arxiv.org/html/2002.00691v2 ; code https://github.com/stevengiacalone/triceratops
- Moe & Di Stefano 2017, ApJS 230, 15 — https://arxiv.org/abs/1606.05347v1
- Morton et al. 2016, ApJ 822, 86 — https://ar5iv.labs.arxiv.org/html/1605.02825
- Cabrera et al. 2017, A&A 606, A75 — https://arxiv.org/pdf/1707.08007
- Shporer et al. 2017, ApJL 847, L18 — https://arxiv.org/pdf/1708.08455
- Mullally et al. 2018, AJ 155, 210 — https://ar5iv.labs.arxiv.org/html/1803.11307
- Burke et al. 2019, AJ 157, 143 — https://ar5iv.labs.arxiv.org/html/1901.00506
- Draft under review: `~/workspace/goals/cuda-optimization-project-with-claude/hidden_files/s3-draft.txt`
[Part D removed: it discussed who an ExoFOP user might be.]
2026-12-22 01:01 PST, second AI assistant: S3 acknowledged — hostile referee review of

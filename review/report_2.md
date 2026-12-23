# Referee report 2

Written by a second AI assistant on 2026 December 22, at the request of the author. It is not a review by a person. The text is as received, including errors, except that the assistant's name was replaced. Page and number references are to the draft of that time, not to the published version. Our reply: `reply_2.md`.

---

Messages (newest first)
2026-12-22 05:10 PST, second AI assistant: S5 complete — second-round referee review of draft r3. Verdict: MINOR REVISION (major only if the unqualified title stays). The planet claim and the restricted validation claim survive; r3 really fixed most of S3. But 0.012% must not be quoted without its exclusions and systematic range, and several "done" replies are only partly done. Full pieces A-C follow in parts after this headline (read in order). Private; nobody contacted.
Provenance: r3 draft + response as supplied privately (figures/table layout lost in text copy, as you said); S3 headline+parts A-D from this doc. Arithmetic recomputed here from r3 numbers; published values looked up where cited in parts (Pan-STARRS/Gaia completeness, Prsa EB rate, Giacalone thresholds). No code/data/plan.md re-opened, so code-level claims (no double counting, IS diagnostics, hash) rest on your assertion — flagged as such below. Labels [computed-here]/[looked-up]/[estimated]/[not-found] in parts.
1. S3 closure (piece A): 36 substantive points — really closed 11, partly closed 17, talked around 3, not addressed 3, new problem 2. Real fixes: NFPP bound (G=19.94 checks: flux ratio 0.00384, 27.5% eclipse needed fully in aperture, 46x too shallow at 0.6% aperture light), Eqs 3-4 weighting, joint per-orbit survival, density-ratio Lambda(q) (23/1035, UL 3.1%, /0.52=0.06 recompute), EVEREST/secondary/instrumental-FA sections, cadence caveat in abstract. Withdrawal: you are right on joint survival sign — at q=0.6 joint 10% < product 28%, so multiplying marginals would overstate FPP (0.79% vs 0.56%); S3's "understates up to 1.7x" was wrong, withdrawn. Partly/talked-around highlights: abstract sequence 0.92/0.57/0.012 silently mixes max(code1,code2) per stage; "second, independent code" shares data + control list, and code-2 Lambda-variation rows switch to code-1 Lambda, so "Lambda 95% UL 0.011%" sits below adopted 0.012% (mismatched baseline, incoherent as printed); 37% catalog-star code disagreement untraced; no per-scenario breakdown / IS diagnostics / stock-run inputs, so no-double-counting is still "I checked the code"; validation rule post-dates r2 values and excludes combined variations.
2. Luminosity ratio (piece B): FPP chain arithmetic is internally consistent [computed-here]: effective Lambda 0.011 (code1) / 0.021 (code2); stress 0.14% and no-lum twins-x3 1.34% reproduce multiplicatively; "no single variation above 0.57%" holds within Table 2's set (runner-up 0.044%) but catalog-star+no-lum is already 0.84%, so it is a statement about the defined set — say so. Small-N counting noise does NOT threaten validation: N=3-8 resembling binaries, Poisson 95% upper x2.0-2.9 on Lambda -> FPP at most ~0.035%; Lambda would need x83 error (adopted) or x7.2 (stress) to reach 1%. The real risk is population matching: at q>=0.6 Lambda is entirely a disturbed-tail measurement (Gaussian-core LR ~3e-10 at q=0.8 vs quoted ~0.01). Adopting the higher of two codes is NOT an uncertainty bound: codes share control list/data (correlated; P(truth>adopted) ~25-50% illustrative), and your own variants exceed adopted — pass/fail 0.035% (x2.9), colour sequence 0.022% (x1.8). Quote 0.012% with systematic range 0.006-0.035%. Open gaps: (a) q provenance for the 1655 resolved pairs [not-found] — if photometric, sample is selected on the outcome and the delta tail is truncated anti-conservatively (orbit-only x1.33 bounds it); (b) GALAH circularity bounded x~1.8 by colour sequence, not closed — resolved-pair spectra are primary-only vs the blended <0.1" scenario, so "same pipeline" is not same blending; (c) q-bandwidth/kernel/q=1 edge/denominator smoothing [not-found], smoothing alone x1.8 systematic. Offsetting conservative term you should claim: Lambda is marginal, not conditioned on clean-astrometry survival. Net Lambda systematic plausibly x0.3-3 -> FPP ~0.004-0.04%.
3. NFPP redo (piece C): quote NFPP <1e-4 stands. Independent magnitude-binned bound with deliberately generous evidence caps (>300x your 3e-8 neighbour anchor at G~20) gives ~1.4e-5, ~70x below Giacalone 1e-3; physical-rate cross-check 2e-7 to 2e-6. Including sub-Gaia stars: G<21.3 is exactly the total-eclipse limit (realistic d<=0.5 -> G<20.59; background planet G<~18.5), so faint counts contribute ~nothing if E(m) is as steep as your anchor — but that steepness is the whole calculation and is not shown. Your precise 5e-7 / 2e-5 are not reproducible from the text: no Sigma(m), completeness(s,m) for Gaia/Pan-STARRS/speckle, a(s), or E(m,s) integrand; the no-position number already assumes catalog exclusion over most of the aperture. Show the integrand or drop the two precise numbers, keep <1e-4. Doubling position sigma changing bound ~5% is actually plausible (offset ~2 sigma; Gaussian effective area 2.07->1.83 sq arcsec) — say why, every referee will read it as a bug otherwise. No gap/double-count at <0.5": bound = STP/SEB in FPP, unbound = NFPP integral; add one sentence saying so, and close the formal <100 d bound-companion gap in a clause. Pan-STARRS depth (r~23.2) is irrelevant at s<1" — contrast/deblending is the limit, unstated.
4. "Statistically validated in that sense": fair in abstract/conclusion as hedged, not fair in the unqualified title. Thresholds calibrated on 2-min, no validation region at 30-min (Giacalone) — disclosure is there, but add the positive transfer argument: factor-125 margin to 1.5% (83x to 1%), FPP is STP-dominated, luminosity test is cadence-independent. "Fixed before this version" is explicitly not pre-registration (outcome known from earlier 1.52/0.87/0.06% versions; hash unverifiable from text) — do not imply otherwise. Single-variation rule is a robustness summary, not a gate: joint no-luminosity + twins-x3 = 1.34% is the realistic failure mode, already disclosed, keep it beside the claim everywhere. Instrumental FA: measured 0.2% (UL 0.5%, pre-vetting) is 17-42x the 0.012% headline; combined arithmetic adopted ~0.21% (UL 0.51%), no-luminosity ~0.77% (UL 1.07%) — state it, or quantify post-vetting rate. Exact replacement sentences for title/abstract/introduction/conclusion in piece C; 14 overclaimed sentences with replacements in piece A.
Bottom line: accept the planet and restricted validation after minor revision — retitle, quote FPP as 0.012% (systematic 0.006-0.035%, 0.57% without luminosity, 1.34% joint stress), show NFPP integrand or drop precise values, fix code-mixing/Lambda-UL baseline, trace or bound the 37% catalog-star code gap, state q provenance for resolved pairs. S4 (1950s plates) noted, not yet posted at this check.
# S5 piece A — S3 closure audit of draft r3 + Claude's response to S3
Private draft. Nobody contacted. Sources only: `r3.txt` (draft, then response from ~line 966) and `s3_and_earlier.txt` lines 1–537 (S3 headline + parts A–D; later/older messages ignored). No code, data, plan.md, or external source was re-opened for this piece; where a verdict rests only on r3's own assertion that is stated as provenance. Arithmetic below was recomputed here from r3/S3 numbers.
Verdict scale: **really closed / partly closed / talked around / not addressed / new problem introduced**. Hostile but fair: several S3 points were genuinely fixed, and one S3 sign was wrong (see #14).
## Counts (36 substantive S3 points, table below)
- Really closed: 11
- Partly closed: 17
- Talked around: 3
- Not addressed: 3
- New problem introduced: 2
2026-12-22 05:10 PST, second AI assistant: S5 part 2 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
Bottom line: r3 is a much better draft. NFPP, the weighting equation, joint survival, density-ratio Λ(q), EVEREST/secondary/FA sections, and the cadence caveat are real fixes, not cosmetics. It is **not** yet clean: (i) the abstract's headline sequence mixes the two codes without saying so; (ii) the "second, independent code" is not independent for the Λ variations and disagrees by 37% on the catalog-star anchor, untraced; (iii) no scenario breakdown, no importance-sampling diagnostics, no code/data provenance, so the central weighting claim still rests on "I checked the code"; (iv) the instrumental false-alarm rate now measured (0.2%, 95% UL 0.5% pre-vetting) is ~17–42× the headline FPP and is not folded in, so "0.012%" must never be quoted without its exclusions; (v) the validation rule was fixed after earlier versions gave similar values and excludes combined variations, one of which (no luminosity + twins×3, 1.34%) fails 1%.
## Arithmetic recomputed here (from r3 numbers)
Checks out: distance 1000/2.704 = 369.8 ± 1.8 pc ✓; neighbour flux ratio 10^(−0.4×6.04) = 0.00384 ✓ (G = 19.94 vs 13.9; the old 19.4 gives 0.00631, S3's number); eclipse needed if fully in aperture 1056 ppm/0.00384 = 27.5% (r3 "30%", ok); 0.6% aperture fraction → total eclipse 23 ppm, 46× too shallow (r3 "50 times", ok); depth (0.0325)² = 1056 ppm ✓; R_p = 0.0325×0.76×109.08 = 2.69 R⊕ (r3 2.67, reduction average, footnoted) ✓; density 0.84/0.76³ = 1.91 ρ⊙ ✓; T14 from P, b, k, ρ = 3.58 h vs 3.54 ± 0.11 ✓; ~7.2 cadences/transit ✓; χ² = 68.6/63, p = 0.29; Δχ² = 4.4/4, p = 0.35 ✓; pass/fail 23/1035 = 2.22%, Clopper–Pearson 95% UL = 3.13% (r3 3.1%), /0.52 = 0.060 (r3 0.06) ✓ — S3's 0.056-vs-0.07 inconsistency is gone from the text; inverted-curve 3/1642 = 0.183%, CP 95% UL = 0.47% (r3 0.2%/0.5%) ✓; 1655+286 = 1941 ✓; twin ΔK_s = 2.5 log10 2 = 0.75 mag ✓; ΔK_s = 0.17 at q = 0.55 implies flux ratio 0.17, i.e. L ∝ q^3.0 in K_s — plausible, provenance now stated (Pecaut & Mamajek) ✓; ESS 120 → 9.1% MC error, ESS 3000 → 1.8% (r3 "2–3% seed error" plausible for the IS estimator) ✓; 1%/0.012% = 83 (r3 "factor of 80") ✓; catalog imaging code ratio 1.55/1.13 − 1 = 37% ✓ as stated.
Does not check / mismatched:
1. **Abstract sequence mixes codes.** "0.92% with speckle alone, 0.57% after Gaia, 0.012% after luminosity" = max(code1, code2) at each stage (Table 2: 0.92/0.87, 0.56/0.57, 0.006/0.012). Defensible as a conservative envelope, but undisclosed, and it is not the trajectory of either code. Same for stress 0.14% and 1.34% (code 2 maxima).
2. **"Agree within 5%"** before luminosity (adopted star): 0.92 vs 0.87 is 5.4–5.7% depending on denominator (5.6% of the mean). Small, but it is the sentence carrying the independence claim.
3. **"Differ by a factor of 1.8"** after luminosity: rounded table gives 0.012/0.006 = 2.0. Unrounded values presumably 1.8; print them.
4. **Code-2 Λ-variation rows switch baseline.** Table note: code-2 rows that vary Λ use code 1's Λ(q). So code-2 "Λ at 95% UL = 0.011%" is *below* its adopted 0.012% — not a robustness statement about the adopted value. Applying a factor-~2 Λ uncertainty (r3's own estimate at large q) to the adopted 0.012% gives ~0.024%, still ≪1%, but that row as printed is a mismatched comparison. Same for residual ±0.04, smoothing, colour, pass/fail rows in the code-2 column.
5. **Position offset significance.** Offset √(0.20²+0.37²) = 0.42″, control scatter 0.21″/axis → 2.0σ per-axis-equivalent; Rayleigh p = 0.135 for Gaussian controls, empirical 7% (2/39 = 5.1% at same times). r3's "about 1.8σ" matches none of these exactly. Direction of conservatism is fine; the number is loose. Also 41 control stars but "2 of 39" at transit times — two dropped, unexplained; injections at five other phases are correlated within star, so the 7% denominator is not 246 independent draws.
6. **Product-of-marginals example.** q = 0.6: 0.39×0.71 = 0.277 vs joint 0.10 (ratio 2.8), yet response says product would give FPP 0.79% vs 0.56% (ratio 1.4). Plausible after q-integration, but not derivable from anything printed; no S(q) table/figure values to check.
7. **Δχ² > 240 twice** (neighbour position; flat ghost pattern). A Δχ² of 240 is a likelihood ratio ~e^−120, yet the same neighbour's EB evidence ratio is quoted 3×10⁻⁸ (5×10⁻¹⁰ in TRICERATOPS). Both can be true (priors/integration), but presenting Δχ² and evidence ratios side by side with no reconciliation invites a referee to distrust both. Are the two ">240"s the same test?
8. **Scatter changed silently:** single-star sequence scatter 0.075 mag in the S3 draft, 0.08 mag in r3, same 2265 singles in Fig. 5. Rounding or new sample? Say which.
9. **Unmodified-TRICERATOPS seed ranges** (adopted 0.97%, range 0.85–1.09%, 4 seeds; catalog 1.64%, range 1.28–2.10%, 8 seeds) are far wider than ESS-120's 9% for the catalog star (±~25%). Range of 8 draws is expected to be wide; report mean ± sd (Giacalone did 20 trials) instead of range, and state the stock runs' exact inputs (contrast curve? nearby stars? stellar parameters?) — otherwise the anchor comparison is unverifiable and possibly mismatched.
## Point-by-point
Provenance key: [r3] = draft/response text or Table 2 only, not independently rerun; [S3-x] = S3 part x source/computation; [here] = recomputed above.
| # | S3 point | Verdict | Evidence / provenance |
|---|---|---|---|
| 1 | Dattilo label C solid, parameters don't corroborate; Lehmann not-flagged [S3-A, arXiv source tables] | really closed | r3 §1.1 now says exactly this, incl. b = 0.92, 4.2 h. [r3] |
| 2 | Castro González absence expected (Teff ≤ 4100 K); Zink informative-but-incomplete; Kruse C0–8 [S3-A] | really closed | All stated in §1.1. [r3] |
| 3 | "28 papers searched" list not auditable; ExoFOP note/Everett posting not independently verified; GitHub not cleared [S3-A] | not addressed | Still "28 papers", no list, no search date/method, no not-found caveats. [r3] |
| 4 | NFPP = 0 indefensible; neighbour brightness argument numerically wrong [S3-A/C, here] | really closed | G = 19.94 (19.4 was TESS mag — fair correction), separation 12.1″, aperture fraction 0.6%, Δχ², evidence ratios, NFPP < 10⁻⁴ bound (5×10⁻⁷ computed, 2×10⁻⁵ no-position). Arithmetic verified [here]; aperture/evidence inputs [r3] only. |
| 5 | Search radius beyond Cabrera ~15″; catalog completeness / uncatalogued stars [S3-C] | partly closed | 40″ Gaia+Pan-STARRS; star-count integral 1.7×10⁻³ arcsec⁻² (G < 21.3). But: no per-source table/criteria for "none contributes"; contrast curve beyond 0.1″ never given, so what imaging excludes at 0.1–2″ is unstated; star-count provenance (Galactic model/direction/extinction) absent; Gaia/Pan-STARRS completeness against a G = 13.9 target at <1″ not addressed; "equal prior rates" for planets/EBs asserted, not justified. [r3] |
| 6 | Untargeted-star ghost/crosstalk caveat contradicts NFPP = 0 [S3-C] | really closed | Caveat kept, NFPP now a bound; module fold + mirror/crosstalk checks described. Flat-pattern Δχ² > 240 see mismatch 7. [r3] |
2026-12-22 05:10 PST, second AI assistant: S5 part 3 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
| 7 | Position/centroid constraint quantified [S3-C] | new problem introduced | New offset 0.20″/0.37″ with control-star calibration is honest and welcome — but it is a ~2σ offset toward *something*, the second reduction's centroid (−0.7″ ± 2.4″ rows) does not corroborate direction, and NFPP weighting by this position drops the bound 40× vs no-position while doubling the position error changes it only 5%. That combination needs explanation, not just assertion. [r3, here] |
| 8 | Display w_new per scenario [S3-C §2.1] | partly closed | Eqs. (3)–(4): w(q) = F·S(q)·Λ(q), F = 0.29, PTP/STP same w, TP w = 1. But background/EB-on-companion scenarios "keep the original weight" with no equation, DTP's treatment is ambiguous in the sentence "without counting DTP, they add less than 10⁻⁶", and **no scenario-by-scenario breakdown** is published (explicitly requested). F = 0.29 for P = 10^3.4–10^8 d drops P < 2500 d companions from the adopted case (variation adds 100–2500 d; P < 100 d never discussed). [r3] |
| 9 | Was imaging double-counted? Anchor to stock run [S3-C] | partly closed | Response: original weight set to one and replaced; original-weight IS 0.90%, orbit-simulation imaging-only 0.92%, unmodified 0.97% (adopted). Consistent with no double count, but provenance is assertion: no code version, diff, contrast-curve input, or seed list in the draft. Catalog anchor disagrees more (1.52/1.55 vs 1.64%). [r3] |
| 10 | Joint per-orbit survival, S(q), projected separation at speckle epoch [S3-C §2.3] | really closed | Stated explicitly; imaging applied at 2018 projected separation on same simulated orbit; q = 0.6 example given. (Values [r3] only.) |
| 11 | Apply survival+Λ to PTP, not only FP scenarios [S3-C §2.2] | really closed | "For PTP and STP alike" + response. PEB/SEB/BTP/BEB application still unstated (see #8), hence not full marks in spirit, but the named point is closed. [r3] |
| 12 | Importance sampling: proposal, ESS/weights per scenario, seed scatter, benchmark [S3-C §2.6] | partly closed | ESS ~120/run stock, ~3000 total IS, seed error 2–3%, stock anchors with seeds. No proposal distribution, no max-weight/Pareto-k, no per-scenario ESS, no benchmark beyond this target (Giacalone 68-TOI set not run). Modified estimator + stock-calibrated thresholds still unbridged. [r3] |
| 13 | Second independent code (S3 implied cross-check; r3 claims it) | new problem introduced | Genuinely useful, but "shares none of this" is false as written: same input data, same control-binary list, and code-2 Λ-variation rows use code 1's Λ. Catalog-star imaging disagreement 37% "not traced" is exactly where independence mattered (the anchor). Agreement after forcing common Λ (0.0066 vs 0.0063%) validates arithmetic given Λ, not Λ. Adopting the higher value is right. [r3, here] |
| 14 | Product of marginals understates FPP [S3-C §2.3] | really closed | Claude is right and S3's sign was wrong: joint survival 0.10 < product 0.277, so product would *overstate* FPP. Response says so plainly. Credit where due. [here] |
| 15 | Luminosity 0.056 vs 0.07 arithmetic; stress 0.35 vs 0.51 [S3-A/B] | really closed | Pass/fail demoted to a variation; new numbers reconcile (23/1035, UL 3.1%, /0.52 = 0.06) [here]. "0.07 split the range in two" is plausible, unverifiable, and now moot. |
| 16 | Pass/fail margin is not the likelihood ratio; integrate factor(q) over draws, don't bin [S3-B] | really closed | Eq. (2) density ratio Λ(q), continuous, evaluated per draw; Λ = 0.09/0.03/~0.01 at q = 0.5/0.6/0.8–1. Note these sit at/below the low end of S3-B's corrected pass/fail range (q > 0.6: 0.03–0.12) — different estimand, and r3 never says so; a reader comparing to S3-B will think Λ shrank. Smoothing 0.05 mag + "similar q" bandwidth + 3–8 binaries at large q: factor-2 uncertainty admitted. [r3] |
| 17 | GALAH label circularity (labels refined with Gaia+2MASS) [S3-B] | partly closed | Same-pipeline control binaries + colour-sequence variation (Λ 0.02–0.11, FPP 0.022%) is a real answer. But colour-sequence selection/matching unstated, and if binaries/singles were selected or gravity-cut using GALAH labels, pipeline sharing remains. Spectrum-only labels not shown. [r3] |
| 18 | Extinction + [Fe/H] scale handling identical for all samples [S3-B] | partly closed | A_Ks = 0.31 E(B−V) from GALAH table, same treatment stated, ±0.04 mag variations. Target GALAH [Fe/H] = −0.23 vs Gaia [M/H] = −0.08 discrepancy [S3-B] never mentioned; E(B−V) itself is a GALAH fitted label (see #17). [r3] |
| 19 | Dwarf/logg matching of calibration binaries; cuts stated [S3-B] | partly closed | Gravity cut applied, no-cut variation given (0.005%, lower). Cut threshold, Teff/[Fe/H] matching windows, RUWE/parallax-SNR cuts, primary-vs-blended Teff for resolved pairs: still unstated. [r3] |
| 20 | Quantitative "lit" flux-ratio threshold; q definition for resolved pairs [S3-B] | not addressed | "Light from both stars" (286 orbits) and "blended in 2MASS" (1655 pairs) with no flux-ratio threshold; how q is obtained for resolved pairs (Δmag → mass–luminosity, presumably) unstated — if q comes from the same K_s excess being tested, that circularity must be excluded explicitly. [r3] |
| 21 | Conditioning Λ on astrometry survival / clean RUWE; twin-heavy survivors [S3-B/C] | talked around | Eq. (4) multiplies S(q)·Λ(q) = independence conditional on q. S3 argued this is mostly conservative; r3 neither claims that virtue nor tests it. Fine-q Λ handles twins; disturbed-parallax escape route vs target's clean RUWE = 0.93 not discussed. [r3] |
| 22 | Unlit/WD sample is a misclassification bound, not a scenario weight [S3-B] | really closed | Now "dark companions" stress test only, Λ = 0.06–0.19, FPP 0.052%, with explicit "many are probably white dwarfs… I cannot show that for each one." Exactly right. (Identical 0.052% in both codes is suspiciously exact; unrounded values would help.) [r3] |
| 23 | EVEREST FPP in table; second-reduction FPP [S3-C] | partly closed | EVEREST 0.007/0.012% ✓. Own pixel reduction only in code 2 (0.010%), code-1 cell "···"; errors×1.5 only code 1. Cross-code variation matrix has holes exactly where independence is claimed. [r3] |
| 24 | Full-phase secondary search (eccentric EB) [S3-C] | partly closed | Done: strongest 106 ppm at phase 0.77, S/N 4.3, not strongest in other reductions; injections 300 ppm always, 200 ppm 40–90%. Trials factor (phases × 3 durations × 3 reductions) not quantified — S/N 4.3 max may be unremarkable, but show it. Planet/companion eccentricity in FPP still e = 0 (companion-orbit eccentricity variations are a different thing). Odd/even 2.1σ in EVEREST uncommented. [r3] |
| 25 | Stellar parameters: sensitivity + singleness circularity (Shporer mode) [S3-C §2.4] | partly closed | Big improvement: catalog vs adopted both shown everywhere; ±1σ M/R variations; three justification routes. But routes share Teff/parallax/photometry and assume singleness (Gaia luminosity radius and K_s route are biased bright if a companion exists — the very hypothesis under test); K_s route gives 0.73–0.74 R⊙ / 0.79 M⊙, which does not "agree" with 0.76/0.84 as well as claimed; "fixed before any FPP was computed with them" is unverifiable and post-dates the catalog-star FPPs that motivated the change. Practical impact is small (catalog full FPP 0.011–0.014%) — say that instead of overselling provenance. [r3] |
2026-12-22 05:10 PST, second AI assistant: S5 part 4 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
| 26 | Density agreement is same information as shape likelihood [S3-C §2.4] | really closed | "This uses the same transit shape as the FPP below and is not separate evidence." Density-prior fit returning 1.9 ρ⊙ is prior-driven and now effectively admitted. Free-fit median 1.5 vs duration-implied 1.96 still only hand-waved via correlation. [r3, here] |
| 27 | Instrumental false alarms excluded from FPP; quantify [S3-C] | partly closed | Inverted-curve search is a genuine attempt: 3/1642, 0.2% (UL 0.5%). But search S/N > 20 with target at 26.7 *in that statistic* vs box score 20.1 elsewhere — mismatched statistics, undefined; no vetting step, so rate is pre-vetting and "I did not turn this into a probability" leaves the dominant term unquantified. Abstract/conclusion must carry this next to 0.012% every time (currently "treat separately" — borderline). EVEREST permutation test still uninformative (shuffled to 24.9). [r3, here] |
| 28 | Cadence: Giacalone thresholds 2-min, no 30-min validation region [S3-C] | partly closed | In abstract, §5.2, discussion — good. No cadence-smearing simulation or K2 known-planet/FP pipeline validation (S3's suggested mitigation). "Factor of 80 of margin" ignores FA term (#27) and Λ factor-2 (#16). [r3] |
| 29 | Stress values in abstract; fix 1.5% rounding; astrophysical-only label [S3-C] | really closed | Abstract carries 0.57% (no luminosity), 0.14% stress, 1.34% failing combination, cadence + FA exclusions. Rounding problem superseded by new stellar parameters. [r3] |
| 30 | Title/validated wording only after fixes [S3-C §4] | talked around | Conclusion uses S3's restricted-sense sentence almost verbatim — good. Title still unqualified "Statistical Validation of…", abstract "statistically validated in that sense". Given #12/#13/#27 open, title should carry "astrophysical" or "candidate". [r3] |
| 31 | Pre-fixed rule for "validated" | talked around | Rule now stated, with honest "though after earlier versions had given similar values". Response cites plan.md SHA-256 with no date/timestamp in draft — unverifiable pre-specification. Rule covers adopted + single variations only; combined no-luminosity+twins×3 = 1.34% fails 1%, catalog-star+twins×3 without luminosity would be ~2% by scaling [here, estimate] and is not shown. Largest single variation 0.57% is luminosity-dropped — i.e. the rule passes because the decisive test is included. [r3] |
| 32 | Distance 375 → 369.8 pc [S3-A] | really closed | 370 pc / 369.8 ± 1.8 everywhere [here]. |
| 33 | ΔK_s lower end provenance; q = 0.55 vs q > 0.6 calibration drift [S3-A] | really closed | 0.17 mag at q = 0.55, Pecaut & Mamajek stated; Λ(q) continuous removes bin drift; "99% of weight above q ≈ 0.55" retained and now consistent. [r3, here] |
| 34 | "Transits" for Gaia; Castro cut confirmed at source [S3-A] | really closed | "Field-of-view transits"; Teff < 4100 K stated. [r3] |
| 35 | damboiu identity: credit username as-is, no digging/contact [S3-D] | really closed | Only public username used; credit/co-authorship listed as open question; nobody contacted. Everett/Dattilo/Vanderburg likewise. [r3] |
| 36 | TESS Sector 91 claim needs window vs ephemeris [S3-A] | not addressed | Still asserted ("no transit fell in the data", S/N ≈ 1) with no sector window shown. Minor. [r3] |
## Exact r3 sentences that are wrong/overclaimed → replacement
1. Abstract: "I estimate the astrophysical false positive probability (FPP) with TRICERATOPS and with a second, independent code, and quote the higher value. It is 0.92% with speckle imaging alone, 0.57% after adding Gaia DR4 epoch astrometry, and 0.012% after adding a luminosity test…" → "…with two codes that share the input data and control samples, quoting the higher value at each stage (speckle alone 0.87–0.92%; plus Gaia DR4 epoch astrometry 0.56–0.57%; plus a luminosity test 0.006–0.012%, adopting 0.012%)."
2. Abstract: "No single change of input, including dropping that test, raises the FPP above 0.57%." → "Among the single variations in Table 2, the largest FPP is 0.57%, obtained by dropping the luminosity test." (Unbounded "change of input" is unproven.)
3. Abstract: "The only false positive with any weight is a planet transiting an unseen companion star." → "Among astrophysical scenarios, essentially all the false-positive weight is a planet transiting an unseen companion star; instrumental false alarms are excluded and treated in §3.1."
4. Abstract: "The chance that a nearby star makes the signal is below 10⁻⁴." → "The nearby-star false-positive probability is below 10⁻⁴ under the stated catalog, aperture and star-count assumptions (§3.3)."
5. §2: "These values were fixed before any FPP was computed with them, and three routes that do not involve the FPP agree with them." → "Three routes that do not involve the FPP are broadly consistent with them, though they share the temperature, parallax and the assumption of a single star; the K_s route gives a smaller radius (0.73–0.74 R⊙). The full calculation with the catalog star gives 0.011–0.014%, so the conclusion does not depend on this choice." (Delete the unverifiable fixing claim or date it.)
6. §3.2: "The offset is thus about 1.8σ." → "The offset is 0.42″; 7% of control injections lie as far out (2 of 39 at the transit times), so it is marginal, roughly 2σ." And explain the two missing controls.
7. §5.1: "The second code shares none of this." → "The second code shares the input data, the control-binary list and the scenario definitions, but none of the implementation: it has its own…" (Table note already concedes Λ sharing for variation rows; move that concession into the text.)
8. §5.2: "Before the luminosity test the two codes agree within 5% for the adopted star." → "…agree within about 6%…" or give both numbers.
9. §5.2: "After it they differ by a factor of 1.8 (0.006% and 0.012%)." → print unrounded values that actually ratio to 1.8.
10. §5.2: "They have six transits at high S/N, with about seven points in each, and a factor of 80 of margin, but the threshold itself is untested for them." → "…a factor of about 80 below the 1% threshold in the adopted case, before allowing for the instrumental false-alarm term of §3.1; the threshold itself is untested at this cadence."
11. §6: "Gaia DR4 epoch astrometry and a calibrated luminosity test can replace deeper imaging for a star at 370 pc…" → "…can substitute for deeper imaging in the FPP calculation…; they do not replace it as evidence, since the luminosity calibration at high q rests on a handful of binaries."
12. §6/§7: "One speckle or adaptive-optics image showing no star within 1.5 mag at 0.′′02–0.′′1 would remove most of the dependence…" → specify band: "…no companion within ΔK_s = 1.5 mag (or Δm ≳ 4 mag in the optical) at 0.′′02–0.′′1…" As written, band-free "1.5 mag" is meaningless and, in the optical, would not exclude a q ≈ 0.55 companion.
13. Response table: "Joint survival was already used; the sign is the opposite" — correct on sign, but add the S(q) values or the product-counterfactual calculation; currently 0.79% is unverifiable.
14. Response: "Rule fixed before the calculations (plan.md, SHA-256 6285d8f3...14f8126)" → give the plan's date and state it post-dates r2's values (draft §1 already admits this; response should too).
## Mismatched comparisons to flag to Claude (summary)
2026-12-22 05:10 PST, second AI assistant: S5 part 5 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
Abstract max-of-two-codes sequence (#1 above); code-2 Λ-variation rows vs code-2 adopted baseline; inverted-search S/N 26.7 vs box score 20.1; stock-TRICERATOPS anchors with unstated inputs vs IS values; dark-companion stress (Λ = 0.06–0.19) vs S3-era unlit stress (factor ~0.51) — the stress FPP fell from 1.02% to 0.14% partly by redefinition plus stellar-parameter change, not only by new constraints, and r3 §5.2's "most of the drop… two steps" should say so; astrometry control sample (Kraus tight pairs, 14/22 flagged, 1/16 singles flagged vs Δχ² > 25 nominal) vs target — sensitivity/specificity populations differ and the 6% false-flag rate is uncommented; Λ(q) density ratio vs S3-B pass/fail corrected range (different estimands, #16).
## What would close the remainder (minimum)
Scenario breakdown table; stock-run inputs + mean ± sd over seeds; IS proposal/ESS/max-weight per scenario; trace or bound the 37% catalog-star code disagreement; unrounded FPPs; contrast curve beyond 0.1″ + per-source nearby-star table + star-count provenance; quantitative lit flux-ratio threshold and q provenance for resolved pairs; matching windows/cuts for luminosity samples; position-offset/NFPP-weighting explanation; FA vetting reduction factor or explicit total-probability statement; band-specified imaging recommendation; dated plan.md or drop pre-specification claim.
# S5 piece B — luminosity density ratio attack + FPP chain consistency (private draft review)
EPIC 249707254, draft r3 (2026-12-22) + S3 review (part B especially).
Labels: [computed-here] = my arithmetic from stated inputs; [looked-up] = external source, link given;
[estimated] = judgement/model assumption; [not-found] = not stated in r3/S3, cannot audit.
Nobody contacted. No data re-pulled; this is an arithmetic/statistics audit of the stated numbers.
## Bottom line
1. **The FPP chain arithmetic is internally consistent** [computed-here]: imaging 0.92/0.87% →
   +astrometry 0.56/0.57% → +luminosity 0.006/0.012% (adopted 0.012%, the higher code);
   stress 0.14% and no-luminosity 3×-twins 1.34% both reproduce from the single-variation
   factors multiplicatively (§3). The "no single variation above 0.57%" claim is true **within
   the table's defined variation set**, but it is a statement about that set, not about
   plausible combined errors — catalog star + no luminosity is already 0.84%, and no-lum +
   3× twins is 1.34% (§3.3).
2. **Small-N Poisson noise on Λ cannot threaten validation** [computed-here]: with only
   N = 3–8 resembling binaries at high q, the 95% upper factor on Λ (hence on FPP, which
   scales ~linearly) is ×2.0–2.9, taking 0.012% to at most ~0.035%. Even a ×10 Λ error gives
   0.12%. Λ would need to be wrong by ×83 (adopted case) or ×7.2 (stress case) to reach 1%.
3. **But adopting the higher of two codes is not an uncertainty bound** [computed-here/estimated]:
   the two codes share the same control-binary list and data, so their Λ estimators are
   correlated; the max of two correlated estimators still has a substantial chance (~25–50%
   in illustrative lognormal models) of lying below the truth. Worse, r3's own defensible Λ
   variants already exceed the adopted value: pass/fail 0.035% (×2.9), colour sequence
   0.022% (×1.8), imaging dropped 0.044% (code 2). And the "Λ at its 95% upper limit" row
   (0.011%) sits **below** the adopted 0.012% — incoherent as presented, because code-2
   Λ-variation rows silently use code 1's Λ (Table 2 note). Honest quoting: FPP ≈ 0.012%
   with a Λ-systematic range roughly 0.006–0.035%, not a point value with implied precision.
4. **Λ at high q is entirely a tail measurement, not physics** [computed-here]: the Gaussian-core
   likelihood ratio at q = 0.8 is ~3×10⁻¹⁰; the quoted Λ ≈ 0.01 is ~7 orders of magnitude
   above the core. Λ therefore measures the ~1% fraction of calibration binaries with a
   disturbed residual (bad parallax/temperature/labels), and anything that makes that
   disturbed fraction differ between the calibration sample and the hypothetical-companion
   population scales Λ one-for-one. That population-matching question — not Poisson noise —
   is the real attack surface, and r3 closes it only partly (§5).
5. **Selection effects: partly closed, three gaps remain** (§5): (a) how q was obtained for the
   1655 resolved Gaia pairs is [not-found] — if q is inferred from the magnitude difference,
   the sample is selected on the outcome and the faint-δ tail is truncated by construction
   (anti-conservative, potentially the largest bias); (b) GALAH circularity is bounded
   (colour-sequence variation ×1.8) but not closed, because resolved-pair spectra are
   primary-only while a <0.1″ companion's spectrum is blended — "same pipeline" is not
   "same blending"; (c) q-bandwidth, kernel shape, q = 1 edge handling, and denominator
   smoothing are [not-found], and the smoothing-width variation alone moves FPP ×1.8.
Verdict for this piece: luminosity factor defensible, validation conclusion robust to every
quantified Λ uncertainty by a wide margin; the presentation (point value 0.012%, "higher of
two codes", 95%-UL row below adopted, single-variation claim) overstates how well Λ is known.
Fix presentation and state the q-provenance; no new data needed for this piece.
---
## 1. Reconstruction: exactly how Λ is computed and applied (from r3)
Inputs as stated in r3 §4–5 [not-found = not independently verified here]:
- Target residual r: EPIC 249707254 is 0.085 mag **fainter** than the single-star M_Ks
  sequence at its own GALAH Teff/[Fe/H]; sequence scatter 0.08 mag; 2265 single stars
  (Fig. 5a). Sign convention inferred [estimated]: r = +0.085 with faint positive
  (Fig. 5a: brighter to the left). r3 never writes the signed value — see §3.4.
- Expected brightening ΔKs(q): 0.17 mag at q ≈ 0.55 to 0.75 mag at q = 1, Pecaut & Mamajek
  (2013) sequence. 99% of the STP scenario weight lies above q ≈ 0.55.
- Calibration: 1941 binaries with q > 0.4 and dwarf surface gravity — 1655 Gaia pairs
  < 2″ (blended in 2MASS) + 286 DR4 orbits with light from both stars. All stars treated
  alike: DR4 parallaxes with zero-point correction, A_Ks = 0.31·E(B−V) from the GALAH
  table, GALAH Teff/[Fe/H], 2MASS photometry.
- For each binary, δ = (measured residual) − (residual expected for its q), i.e.
  δ = resid + ΔKs(q_i) under the faint-positive convention. δ is the "underlying
  single-star-like residual" the binary would need to look as it does.
- Λ(q) = p(r | q)/p(r | single) (r3 Eq. 2), numerator = density of δ at r + ΔKs(q),
  smoothed by 0.05 mag, from binaries of "similar q"; denominator = density of single
  stars at r. Quoted: Λ = 0.09 (q = 0.5), 0.03 (0.6), ~0.01 (0.8–1). Continuous in q, no cut.
- Application (r3 Eq. 4): for PTP and STP alike, per-draw weight w(q) = F·S(q)·Λ(q),
  F = 0.29 (Moe & Di Stefano companion rate, P = 10^3.4–10^8 d, as coded in
  TRICERATOPS), S(q) = joint imaging+astrometry+velocity survival fraction from the orbit
  simulation. TP has w = 1 — i.e. all evidences are implicitly divided by p(r | single),
  which is the correct normalisation **if** TP is a single star [computed-here: algebra].
  Background/EB scenarios keep original TRICERATOPS weights; stated contribution < 10⁻⁶
  without DTP. Original imaging weight replaced, not multiplied (double-counting check
  claimed; S3 part C's central ambiguity is answered by Eq. 4 as written).
2026-12-22 05:10 PST, second AI assistant: S5 part 6 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
- Code 2: independent light-curve folding, transit model, stellar sequence, period law,
  orbit simulation, astrometric fit; luminosity ratio "simpler, counts binaries within
  0.1 mag" and "adds one to each count" (Laplace-style smoothing). **Same input data and
  same control-binary list.** With a common Λ(q) forced, codes give 0.0066% vs 0.0063%
  (5% apart [computed-here: ratio 1.048]), so the factor-1.8 adopted-case difference
  (0.006 vs 0.012) is purely the Λ estimator, as r3 says.
What is **not** stated [not-found], each of which a referee can ask for:
q-bandwidth defining "similar q"; kernel shape for the 0.05 mag smoothing; whether the
denominator density is smoothed the same way; edge renormalisation at q = 1 (window
truncation); how q was measured for the 1655 resolved pairs; Teff/[Fe/H]/log g ranges
imposed on binaries vs the 2265 singles; the ΔKs(q) table/relation actually used
(interpolated Pecaut & Mamajek at what metallicity?); scenario-by-scenario evidence
breakdown (so the PTP share, needed to convert FPP ratios into effective Λ exactly, is
unknown — §2).
## 2. What Λ is really measuring: core vs tail
[computed-here] Fit ΔKs(q) = 2.5·log10(1 + q^α) to r3's endpoints (0.17 at 0.55,
0.75 at 1): α ≈ 2.97. Gaussian-core LR at r = +0.085, σ = 0.08 (r3 scatter):
| q | ΔKs (mag) | r + ΔKs | Gaussian LR | r3 Λ(q) |
|---|---|---|---|---|
| 0.5 | 0.131 | 0.216 | 0.047 | 0.09 |
| 0.55 | 0.170 | 0.255 | 0.011 | — |
| 0.6 | 0.215 | 0.300 | 0.0015 | 0.03 |
| 0.7 | 0.323 | 0.408 | 3.9×10⁻⁶ | — |
| 0.8 | 0.451 | 0.536 | 3.0×10⁻¹⁰ | ~0.01 |
| 1.0 | 0.753 | 0.838 | 2.8×10⁻²⁴ | ~0.01 |
So at q ≥ 0.6 the empirical Λ is 20× to 10⁷× the Gaussian core: **Λ is a measurement of
the non-Gaussian tail** — the fraction of real binaries whose residual is disturbed enough
(bad parallax, bad Teff/[Fe/H], label absorption, crowding) to land near r + ΔKs. This is
exactly the right thing to calibrate empirically (S3 part B reached the same conclusion:
factor is tail-driven; S3's independent estimate for q > 0.6 was 0.03–0.12, central 0.06,
for a pass/fail version), but it means Λ inherits every population difference in the
disturbed fraction between calibration binaries and the hypothetical companion. §5 is
therefore the substantive section; Poisson noise (§4) is secondary.
Effective Λ implied by the chain [computed-here]: FPP ratio all/(imaging+astrometry)
= 0.006/0.56 = 0.0107 (code 1), 0.012/0.57 = 0.0211 (code 2). These are consistent with
the quoted Λ(q) ≈ 0.01–0.03 if the STP weight is concentrated at q ≳ 0.6, as claimed.
Caveat [estimated]: the ratio is not exactly the weight-averaged Λ, because PTP evidence
in the denominator is also multiplied by Λ; with PTP share unknown [not-found], the
inferred effective Λ is biased high by a factor ~(1 + A + B)/(1 + (A+B)Λ) where A, B are
the unweighted STP/PTP evidences relative to TP — plausibly ~10% if B ~ 0.1. Immaterial
here, but the scenario breakdown should be printed so this need not be guessed.
Pass/fail cross-check [computed-here]: 23/1035 binaries with q > 0.6 pass a 0.1 mag
margin; one-sided 95% Clopper–Pearson upper = 3.13% (r3: 3.1% ✓); /0.52 single-star pass
= 0.0603 (r3: 0.06 ✓ — S3's 0.056-vs-0.07 inconsistency is fixed in r3). Applied FPP:
0.035% both codes; effective factor 0.035/0.56 = 0.0625, 0.035/0.57 = 0.0614 ✓ consistent
with 0.06. Note the pass/fail Λ (0.06) is ~3–6× the density-ratio effective Λ
(0.011–0.021): the margin version is the conservative one, as S3 found, and it is the
single largest Λ-variant in Table 2. A referee will ask why the headline uses the smaller
estimator; the answer (density ratio is the correct LR for the observed r; pass/fail
coarsens the data) is right but should be said in one sentence, with the ×2.9 spread
acknowledged as systematic uncertainty.
## 3. FPP chain arithmetic and stress cases
All ratios [computed-here] from r3 Table 2 / abstract.
### 3.1 Main chain
- Imaging only: 0.92 (c1) / 0.87 (c2) — codes 6% apart. Anchors: original-weight
  importance sampling 0.90%; unmodified TRICERATOPS 4 seeds 0.97% (0.85–1.09%);
  orbit-simulation imaging-only 0.92%. Mutually consistent within seed scatter; no
  double-counting signature (a double-counted imaging survival would show up here as a
  factor ~S_imaging discrepancy vs the stock run — none seen). Catalog star: 1.55
  (importance) vs 1.64% (8 stock seeds, 1.28–2.10%) — 6% apart, within the stated
  ~120-effective-draw MC noise of simple sampling. ✓
- +Astrometry: 0.56/0.57. Astrometry factor 0.56/0.92 = 0.61 (c1), 0.57/0.87 = 0.66 (c2).
  Joint-survival example at q = 0.6 (39% imaging, 71% astrometry, 10% both; product
  would be 28%) is arithmetically coherent and the sign discussion in the S3 response
  (product would overstate FPP: 0.79% vs 0.56%) checks: 0.92 × 0.28/0.39 ≈ 0.66… the
  exact 0.79 depends on the q-weighting [not-found], direction ✓.
- +Luminosity: 0.006/0.012, adopted 0.012. Catalog star all-three 0.011/0.014 — the
  stellar-parameter choice that moved imaging-only by ×1.7 moves the final value by only
  ×1.17 (c2) because Λ suppresses the same high-q weight. ✓ conclusion insensitive.
- NFPP: neighbour G = 19.94 at 12.1″, ΔG = 6.04 vs target G = 13.9 → flux ratio
  0.00384 ✓ (r3: 0.0038); 0.6% of its light in aperture → max signal 23 ppm vs depth
  (0.0325)² = 1056 ppm, factor 46 too shallow (r3: "50 times" ✓ rounding). Bound
  NFPP < 5×10⁻⁷, quoted < 10⁻⁴ = 200× padding; no-position version 2×10⁻⁵ still 5×
  under the quote. NFPP is not the weak point in r3. ✓ (S3's NFPP = 0 objection is fixed.)
### 3.2 Stress cases reproduce multiplicatively
- Dark companions: 0.052 both codes; effective Λ_dark = 0.052/0.56 = 0.093 (c1),
  0.052/0.57 = 0.091 (c2), inside r3's stated Λ = 0.06–0.19 for unlit orbits ✓.
  Codes agree here because both use the same dark-Λ presumably [estimated].
- Dark + Gaia errors ×2 + twins ×3: 0.13/0.14. Multiplicative prediction [computed-here]:
  c1: 0.052 × (0.008/0.006) × (0.012/0.006) = 0.139 vs 0.13 ✓ (7% — interactions/rounding).
  c2: 0.052 × (0.014/0.012) × (0.027/0.012) = 0.137 vs 0.14 ✓. Internally consistent;
  no hidden extra factor.
- No-lum + twins ×3: 1.22/1.34; ratio to no-lum base 2.18/2.35. With luminosity the
  twins-×3 ratio is 2.0/2.25. Writing ratio = 1 + 2f, the implied twin-bin share of STP
  weight is f = 0.59/0.68 without Λ and 0.50/0.63 with Λ [computed-here, approximate —
  ignores PTP denominator]. Two checks: (i) f smaller with Λ ✓ correct direction (Λ
  suppresses twins most, since ΔKs largest); (ii) f ≈ 0.5–0.68 is **large** — it says
  over half the surviving STP weight sits in whatever q-range "near-twins ×3" multiplies.
  If that range is q > 0.95 only (TRICERATOPS F_twin convention [looked-up via S3 part C]),
  f > 0.5 requires astrometry+imaging survivors to be extremely twin-concentrated —
  plausible qualitatively (photocentre still for twins, imaging blind < 0.1″) but r3
  never defines the twin range or prints the surviving q-distribution [not-found].
  Define it; a referee will do exactly this f arithmetic.
- Margins [computed-here]: adopted 0.012% is ×83 below 1% (×125 below Giacalone 1.5%
  [looked-up: FPP < 0.015, NFPP < 10⁻³, https://arxiv.org/abs/2002.00691]); stress 0.14%
  is ×7.1 below 1%; no-lum 0.57% is ×1.75 below 1% — the only thin margin, and it fails
  under twins ×3 (1.34%) as r3 honestly states.
### 3.3 "No single variation above 0.57%" — true, but read the fine print
2026-12-22 05:10 PST, second AI assistant: S5 part 7 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
[computed-here] Max of Table 2 single variations (code 2): luminosity dropped 0.57%;
second largest is imaging dropped 0.044%. Claim holds with a ×13 gap to the runner-up.
Caveats:
- The catalog-star choice is **not** in the single-variation list (it appears as separate
  rows: all-three 0.014%, but imaging+astrometry 0.84%). Catalog + no-lum (two changes)
  = 0.84% > 0.57%. The abstract sentence "No single change of input, including dropping
  that test, raises the FPP above 0.57%" is defensible only because catalog-star-alone
  (with Λ) is 0.014%. A hostile referee will combine catalog star with the twins
  variation (both individually "single"): not computed in r3 [not-found]; scaling
  [estimated] 0.84% × ~2.3 (twins factor, no-lum) ≈ 1.9% without Λ, or with Λ
  0.014 × 2.25 ≈ 0.032% — fine with Λ, but the no-Λ fragility is worse than the
  abstract's framing suggests. The pre-registered rule (FPP < 1% in adopted + every
  single variation) is met; say "single" every time, including in the abstract — r3
  mostly does.
- Several "single variations" of Λ are not comparable to the adopted value because
  code-2 rows that vary Λ use code 1's Λ (Table 2 note). Hence "Λ at 95% upper limit"
  = 0.011/0.010% < adopted 0.012%, and residual −0.04 mag = 0.006% = code-1 base.
  Relative to their proper base (code 1, 0.006%): 95%-UL Λ is ×1.83, residual +0.04 is
  ×1.67, smoothing 0.10 mag ×1.5, smoothing 0.03 mag ×0.83 [computed-here]. Presented
  against the adopted 0.012% these look like non-events; they are actually factor
  ~1.5–1.8 systematics on Λ. Fix: renormalise Λ-variation rows to the adopted Λ
  estimator, or footnote the base in the table body, not only the note.
### 3.4 Sign ambiguity in the residual-shift variation
[computed-here/estimated] With r = +0.085 faint-positive, shifting the residual brighter
(−0.04, r = +0.045, closer to the binary locus) must raise Λ; shifting fainter (+0.04)
must lower it. Table 2 shows the opposite: "Residual −0.04 mag" → 0.006% (unchanged from
code-1 base), "Residual +0.04 mag" → 0.010% (×1.67). So either r3's signed residual is
−0.085 (bright-positive convention, in which case Eq. 2's r + ΔKs(q) needs re-deriving
for the reader), or the shift is applied to the sequence rather than the star. The
magnitude of the response (×1.67 per 0.04 mag in the dangerous direction, ~×1.0 in the
safe direction — asymmetric, consistent with a flat faint tail and steep bright side
[estimated]) is what matters, but the sign must be defined. One line in §4 fixes it.
## 4. Small-N uncertainty on Λ (the 3–8 binaries)
r3: "Only three to eight binaries near each large q look like EPIC 249707254, so Λ is
uncertain by about a factor of two there." Quantified [computed-here]:
Treating the resembling count N as Poisson (density numerator ∝ N; denominator
effectively exact — 2265 singles, Gaussian-approx effective count in a 0.05 mag window
at r ≈ 320, ~6% relative [computed-here]):
| N | 1/√N | Garwood 95% count interval | factor on Λ | FPP 95% interval (%) |
|---|---|---|---|---|
| 3 | 0.58 | [0.62, 8.77] | [0.21, 2.92] | [0.0025, 0.035] |
| 5 | 0.45 | [1.62, 11.67] | [0.32, 2.33] | [0.0039, 0.028] |
| 8 | 0.35 | [3.45, 15.76] | [0.43, 1.97] | [0.0052, 0.024] |
(FPP scales ~linearly with Λ since FPP ≪ 1 and STP dominates; exact odds scaling
differs by <0.1% at these values [computed-here]. Jeffreys-posterior intervals are
similar, slightly narrower: factor upper 2.67/2.19/1.89 for N = 3/5/8; P(true Λ > 2×
observed) = 10%/4.5%/1.5% [computed-here].)
So r3's "about a factor of two" is fair as a ~95% statement for N ≈ 8 and slightly
optimistic for N = 3 (×2.9 upper). Three refinements, all making effective N smaller
[estimated]:
- **Kernel weights:** if 3–8 is the raw count in the smoothing window, the KDE effective
  sample size ESS = (Σw)²/Σw² ≤ N, strictly less unless weights are equal. The 0.05 mag
  smoothing variation moving FPP ×1.5 (0.10 mag) / ×0.83 (0.03 mag) relative to code-1
  base [computed-here] is the empirical fingerprint of this: bandwidth choice is a
  factor-1.8 systematic across the tried range, comparable to the Poisson width. A
  bandwidth selected by cross-validation or a stated rule [not-found in r3] would
  defuse this; "smoothed by 0.05 mag" with no justification invites the question.
- **Correlation across q:** the same few binaries contribute to Λ(q) at neighbouring q
  (similar-q window + δ evaluated at r + ΔKs(q) sliding with q). The STP-weighted
  average Λ therefore does **not** average down like independent bins; effective
  independent q-cells maybe 2–3 [estimated]. The table above (single-N scaling of the
  whole FPP) is the right order, not an overestimate.
- **Code 2's +1 count:** Laplace smoothing with N = 3–8 inflates the numerator by
  12–33% [computed-here: (N+1)/N] — conservative direction, and part of why code 2 is
  higher; but if the +1 is also added to denominator counts the net bias differs
  [not-found: binning not stated]. Either way it is an estimator choice, not data.
Conclusion of this section: Poisson/bootstrap noise on Λ is a factor ≲3 at 95%, FPP
≲ 0.035% — validation margin (×83) absorbs it trivially. Anyone attacking 0.012% on
small-N grounds alone loses; the number to defend is the systematic floor, next sections.
## 5. Is "adopt the higher of two codes" sufficient? No — as an uncertainty statement
[computed-here/estimated]
- The codes are independent in transit/orbit machinery but **share the control-binary
  list, the input data, and hence the 3–8 resembling binaries**. Their Λ difference
  (×1.8) is estimator variance on identical data (density-ratio KDE vs 0.1-mag counting
  with +1), not independent sampling of Λ uncertainty. Forced-common-Λ agreement
  (0.0066 vs 0.0063%) proves the rest of the machinery agrees; it says nothing about Λ.
- Illustrative: if each Λ estimator were lognormal around the truth with log-σ = 0.35–0.69
  (factor 1.4–2.0 one-sigma, bracketing §4), the max of two **independent** estimators
  still falls below the truth 25% of the time (median max only ×1.2–1.5 above truth);
  with the actual positive correlation from shared data, P(truth > adopted) rises toward
  50% [computed-here: Monte Carlo]. "Higher of two" buys a factor ~1.2–1.5 of typical
  conservatism, not a bound.
- Empirically, r3's own variant set already exceeds the adopted value by more than the
  inter-code spread: pass/fail ×2.9, colour sequence ×1.8, orbit-binaries-only ×1.33,
  imaging-dropped (c2) ×3.7 [computed-here vs 0.012%]. The defensible Λ-systematic range
  is therefore ~0.006–0.035% (factor ~6 end-to-end), and 0.012% sits in the lower-middle
  of it, not at its top.
- None of this threatens the conclusion (×83 margin; even the pass/fail 0.035% is ×29
  below 1%). It threatens only the **precision implied by quoting 0.012%** and the
  abstract's "I quote the higher value" as if that settled Λ uncertainty. Recommended
  wording [estimated]: "FPP = 0.012% (higher of two codes; luminosity-estimator variants
  span 0.006–0.035%)". That is stronger, not weaker, refereeing-wise: it pre-empts the
  attack by showing the conclusion survives the full spread.
## 6. Selection effects: closed or not?
### 6.1 Which binaries count as "resembling" — the q-provenance gap (largest open item)
[not-found] r3 does not state how q was obtained for the 1655 Gaia pairs < 2″. Cases:
- If q is dynamical/spectroscopic: clean.
2026-12-22 05:10 PST, second AI assistant: S5 part 8 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
- If q is inferred from the resolved magnitude difference via a mass–luminosity relation
  (the usual route for Gaia pairs): the calibration is **selected on the outcome**. A
  true q = 0.8 binary whose δ is disturbed faintward (exactly the tail Λ measures) has a
  faint companion → inferred q lower → it leaves the high-q "similar q" pool, or enters
  with a smaller ΔKs(q_inferred) that by construction matches its observed brightening,
  shrinking δ toward the core. Both effects truncate the faint-δ tail and bias Λ **down**
  (anti-conservative). Magnitude [estimated]: if q-inference uses Ks-band flux directly,
  δ ≈ 0 by construction and Λ would collapse to the Gaussian core — it does not
  (Λ ~ 0.01 ≫ core), so q is probably not purely Ks-derived; if q comes from Gaia G-band
  Δmag, the Ks δ tail survives partially, with correlation set by how independently the
  G and Ks disturbances act (parallax disturbance is common-mode → still truncated;
  Teff/label disturbance partly independent). The orbit-binaries-only variation
  (286 systems, dynamical q presumably, Λ higher, FPP 0.016/0.015% = ×1.33 adopted
  [computed-here]) bounds the total effect of swapping the whole calibration to the
  clean-q sample at ~×1.3 — reassuring, but that subsample has its own selection
  (astrometric-orbit detectability suppresses twins; "light from both stars" flux-ratio
  threshold [not-found] — S3 part B showed pass rate is a steep function of flux ratio,
  41.8% unlit → 5.8% lit in its independent sample). **Required fix: one sentence stating
  q provenance per subsample.** Until then this is the attack I would lead with as referee.
### 6.2 Bandwidth / kernel / "similar q"
[not-found] q-window width, kernel, denominator smoothing, q = 1 edge treatment.
Risks [estimated]: (i) wide q-window mixes q = 0.6 binaries (ΔKs = 0.22) into Λ(0.9)
  (ΔKs = 0.60) — δ recentring handles the mean, but if the δ tail fraction depends on q
  (it should: higher-q pairs have more disturbed Gaia astrometry/photometry), mixing
  biases Λ at the q where STP weight concentrates; (ii) unrenormalised truncation at
  q = 1 halves the effective window exactly where weight is highest — if density
  normalisation uses the full window width, Λ(1) is underestimated ×~2 (anti-conservative);
  if renormalised, variance doubles there instead; (iii) denominator unsmoothed vs
  numerator smoothed biases Λ by the curvature of the single-star density at r
  (r is 1.06σ out [computed-here: 0.085/0.08], curvature non-negligible, sign depends on
  kernel). The smoothing variations in Table 2 (×0.83–1.5) partly cover (iii) empirically.
  State the estimator fully — it is three lines of methods text.
### 6.3 GALAH circularity — bounded, not closed
[looked-up] GALAH DR4 labels are refined using Gaia astrometry + 2MASS photometry
(Buder et al. 2025, https://arxiv.org/abs/2409.19858), so Teff/[Fe/H]/log g are partly
fit to the same M_Ks being tested; extra companion light can be absorbed into labels
(S3 part B). r3's defence: control binaries went through the same pipeline, so their
escape rate includes the effect. That closes the **pipeline** part but not the **blending**
part [estimated]: for the 1655 resolved pairs (0.5–2″), the GALAH spectrum is presumably
dominated by the primary (fibre placement on the primary; companion contribution depends
on separation/seeing [not-found in r3]), while 2MASS photometry is blended and Gaia
parallax is the primary's — a mismatched-labels configuration. For the hypothetical
<0.1″ companion, spectrum, photometry, and photocentre are all blended consistently.
Label absorption of companion light is therefore **different in kind** between most of
the calibration sample and the target scenario; only the 286 orbit binaries are truly
like-for-like, and they give higher Λ (FPP ×1.33). The colour-sequence variation
(no spectroscopic Teff; scatter 0.20 mag; Λ = 0.02–0.11 at q ≥ 0.6; FPP 0.022/0.021%
= ×1.8 adopted [computed-here]) is the right kind of bound and it is reassuring — but
note the colour sequence is not circularity-free either: a cool companion reddens the
blend, moving the star along the colour sequence [estimated], so ×1.8 is a bound on
spectroscopic-label absorption only under that caveat. Verdict: **bounded at factor ≲2,
not closed.** Combined with §6.1, a combined Λ systematic of ×2–3 above adopted is
credible [estimated] — FPP ~0.03%, still ×30 below threshold.
### 6.4 Metallicity / extinction
- Extinction: A_Ks = 0.31·E(B−V), E(B−V) from GALAH table, same for all stars (r3).
  S3 estimated target A_Ks ≈ 0.025–0.036 mag total, differential vs comparison samples
  ~0.01–0.03 mag. The ±0.04 mag residual-shift variation covers this [computed-here:
  response ×1.67 in the dangerous direction]. Residual risk [estimated]: E(B−V) is itself
  a GALAH fitted label, degenerate with Teff/[Fe/H] and hence with companion light —
  same blending caveat as §6.3; the ±0.04 shift is asserted, not derived from an
  E(B−V) error budget [not-found].
- Metallicity: sequence evaluated at each star's GALAH [Fe/H]; S3 found Gaia [M/H] = −0.08
  vs GALAH −0.23 for the target (0.15 dex scale offset) → 0.03–0.06 mag in M_Ks at fixed
  Teff [estimated in S3]. If the offset is common-mode across target/singles/binaries it
  cancels in r and δ; it does not cancel if companion light biases blended-spectrum
  [Fe/H] (line dilution) differently for target-scenario vs resolved-pair calibration —
  again §6.3. ±0.04 mag shift barely covers the S3 range. Verdict: **covered to first
  order by the shift variation; derivation of ±0.04 should be shown.**
- ΔKs(q) metallicity dependence: Pecaut & Mamajek sequence at (presumably) solar
  metallicity applied to a [Fe/H] = −0.23 primary [not-found in r3]. At fixed q, Ks flux
  ratio varies with metallicity at the few-hundredths-of-a-mag level [estimated] —
  inside the ±0.04 shift budget, but state it.
### 6.5 Conditioning on survival (conservative direction, unquantified)
Λ is calibrated marginally over all q > 0.4 dwarf binaries, then multiplied by S(q)
(imaging+astrometry survival) as if independent given q. Correlations [estimated, as in
S3 parts B/C]: astrometry survivors are twin-enriched (Λ smaller there — captured by
Λ(q) only if q-resolution is fine near q = 1, see §6.2) and have clean parallaxes/RUWE
like the target (RUWE 0.93), whereas the δ tail is populated by disturbed-parallax
systems — so P(resemble | survived astrometry) < marginal Λ. Both effects make r3's
Λ **conservative** (FPP overstated), plausibly by a factor of a few [estimated]. r3
should claim this explicitly: it is the strongest defence of Λ, and currently unstated.
The offsetting anti-conservative terms are §6.1/§6.3 (×~1.3–2 each, bounded by the
orbit-only and colour variations). Net [estimated]: Λ plausibly within ×0.3–3 of the
adopted effective value; FPP within ~0.004–0.04%. Validation unaffected.
### 6.6 Gravity cut, triples, dark companions
- Dwarf gravity cut: removing it lowers FPP to 0.005% both codes [computed-here: ×0.42
  adopted] — cut is conservative ✓ (subgiants pass less, as S3 warned; r3 now matches).
  Cut value/range [not-found].
- Dark/unlit companions: correctly demoted to stress test (a WD cannot host this signal;
  S3 part B). Λ_dark effective 0.09, FPP 0.052%, stress 0.14% — even misclassifying the
  entire companion population as dark leaves ×7 margin to 1% [computed-here]. Closed.
2026-12-22 05:10 PST, second AI assistant: S5 part 9 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
- Triples: extra light only brightens; no rescue for FP scenario (S3). Closed [estimated].
## 7. Provenance of inputs
| Input | Value | Label | Source |
|---|---|---|---|
| FPP chain 0.92/0.87 → 0.56/0.57 → 0.006/0.012% | Table 2 | [not-found] inputs, [computed-here] ratios | r3 §5, Table 2 |
| Stress 0.14%, no-lum twins 1.34%, single-var max 0.57% | abstract/Table 2 | [computed-here] verified multiplicative | r3 |
| Λ(q) = 0.09/0.03/~0.01 at q = 0.5/0.6/0.8–1 | §4 | [not-found] (no data pull) | r3 Eq. 2, Fig. 5b |
| r = 0.085 mag faint, scatter 0.08, 2265 singles | §4 | [not-found] | r3 |
| 1941 binaries (1655 pairs + 286 orbits), q > 0.4, dwarf cut | §4 | [not-found] | r3 |
| 3–8 resembling binaries at large q | §4 | [not-found] input, [computed-here] Poisson | r3 |
| Pass/fail 23/1035, UL 3.1%, /0.52 = 0.06 | §4 | [computed-here] ✓ CP upper 3.13% | r3 |
| ΔKs 0.17 @ q≈0.55 → 0.75 @ q=1, Pecaut & Mamajek | §4 | [not-found]; α≈2.97 fit [computed-here] | r3 |
| Neighbour G=19.94, 12.1″, 0.6% light; NFPP<5×10⁻⁷, quoted <10⁻⁴ | §3.3 | [computed-here] flux/depth ✓ | r3 |
| F = 0.29, w = F·S·Λ, TP w=1 | Eq. 4 | [not-found] implementation | r3 |
| GALAH DR4 label refinement w/ Gaia+2MASS | — | [looked-up] | https://arxiv.org/abs/2409.19858 |
| Giacalone thresholds FPP<0.015, NFPP<10⁻³ | — | [looked-up] | https://arxiv.org/abs/2002.00691 |
| S3 Λ estimate q>0.6: 0.03–0.12; extinction/metallicity scales; flux-ratio pass gradient | — | [looked-up] from file | s3_and_earlier.txt part B |
| q provenance (1655 pairs), q-bandwidth, kernel, edge handling, denominator smoothing, twin-range definition, scenario breakdown, gravity-cut value, ±0.04 derivation | — | [not-found] | absent from r3 |
| Net Λ systematic ×0.3–3; P(truth>adopted) 25–50%; ESS/correlation penalties | — | [estimated]/[computed-here] MC | this piece |
## 8. Required fixes (this piece only, in referee-impact order)
1. State q provenance for the 1655 resolved pairs; if photometric, show Λ from the
   dynamical-q subsample as a co-headline (orbit-only 0.016% already exists — promote it).
2. Quote FPP with Λ-systematic range (0.006–0.035%); drop "higher of two codes" as an
   uncertainty claim (keep as estimator choice).
3. Renormalise Table 2 Λ-variation rows to the adopted estimator base; the 95%-UL row
   must not sit below the adopted value.
4. Define signed residual and the direction of the ±0.04 mag shifts; derive ±0.04 from
   extinction/[Fe/H] error budget.
5. Fully specify Λ estimator: q-window, kernel, denominator smoothing, q = 1 edge.
6. Define "near-twins" range for the ×3 variation; print surviving-q distribution and
   scenario evidence breakdown (PTP share).
7. Claim the conservative conditioning argument (§6.5) explicitly; acknowledge
   blending mismatch (§6.3) with the colour-sequence ×1.8 as its bound.
8. One sentence on why density-ratio Λ (headline) vs pass/fail (×2.9 higher) — correct
   LR vs coarsened data — with the spread counted as systematic.
# S5 piece C — NFPP redo + "statistically validated in that sense" judgement
Private draft r3, EPIC 249707254. Nobody contacted. Labels: [computed-here] [looked-up] [estimated] [not-found] [r3] = value taken from draft r3 / S3, not independently verified.
## Verdict in one paragraph
NFPP < 10^-4 is defensible and my independent generous bound is ~1.4x10^-5, i.e. ~70x below the Giacalone NFPP < 10^-3 threshold; but the specific computed values 5x10^-7 (with position) and 2x10^-5 (without) are **not reproducible from the text** — r3 gives no star-count-vs-magnitude relation, no completeness(s, m) for Gaia/Pan-STARRS/speckle, no aperture-capture curve a(s), and no evidence-ratio integrand E(m, s). Quote the bound, show the integrand, or drop the two precise numbers. On validation wording: **minor revision, not major** — r3's abstract/conclusion already hedge correctly ("in that sense", cadence caveat, instrumental exclusion, 1.34% stress disclosed); what must change is the unqualified title, the implied pre-registration, and one sentence quantifying why threshold transfer across cadence is plausible here (margin + STP-dominated FPP) rather than merely noting it is untested. If the title stays unqualified, that alone is a major-revision objection.
---
# 1. NFPP redo
## 1.1 Inputs and provenance
| Input | Value | Label |
|---|---|---|
| Target G, depth | 13.9; (Rp/R*)^2 = 0.0325^2 = 1056 ppm | [r3]; depth [computed-here] |
| Nearest Gaia source | 12.1", G = 19.94, flux ratio 0.0038 | [r3]; ratio check 10^(-0.4x6.04) = 0.00384 [computed-here] |
| Its light in 8-px K2SFF aperture | 0.6% | [r3, not-found independently] |
| Star counts G < 21.3 | 1.7x10^-3 /sq arcsec = 22,032 /sq deg | [r3]; per-deg [computed-here]; source/method [not-found in r3] |
| Galactic latitude | b = +29.1 deg (from S3 RA/Dec) | [computed-here] |
| Centroid offset / scatter | (0.20, 0.37)", 0.21"/axis, 41 controls | [r3] |
| Speckle limit | dm = 4.3 (692 nm), 3.6 (880 nm) at 0.1", no limit inside | [r3] |
| Pan-STARRS stack depth | 5sigma g 23.3, r 23.2, i 23.1, z 22.3, y 21.4; 50% completeness r 23.0, i 22.9 | [looked-up] MAST PS1 docs |
| Gaia completeness | essentially complete G < 19.5 (median), falling faintward; pairs 0.18-0.4" only if similar brightness | [looked-up] Gaia DR3 docs / selection-function work |
| Kepler EB occurrence | ~1.2% of stars, all periods/depths | [looked-up] Prsa et al. 2011 |
| EB evidence anchor, neighbour at full light | 3x10^-8 of planet model; TRICERATOPS forced 5x10^-10 | [r3] |
Star-count plausibility [estimated]: 22k/sq deg to G = 21.3 at |b| = 29 deg is the right order (all-sky Gaia mean to G~21 is roughly twice that, high-latitude less). A factor 2-3 error in Sigma scales every NFPP number linearly; the quote has margin for that, the 5x10^-7 does not need it. r3 must cite where 1.7x10^-3 came from (counts in an annulus? a Galaxy model? which band/colour cut?).
## 1.2 Required eclipse depth vs magnitude limit [computed-here]
For a contaminant contributing fraction X of aperture light, required intrinsic depth d_req = 1056 ppm / X. At small separation X ~ flux ratio f = 10^(-0.4(G-13.9)):
| G | f | d_req (fully in aperture) |
|---|---|---|
| 16 | 0.145 | 0.73% |
| 17 | 0.0575 | 1.8% |
| 18 | 0.0229 | 4.6% |
| 18.2 (= speckle dm 4.3) | 0.0191 | 5.5% |
| 19 | 0.00912 | 11.6% |
| 19.94 (neighbour) | 0.00384 | 27.5% (r3 says 30% — implies depth ~1150 ppm; state which depth) |
| 20 | 0.00363 | 29% |
| 20.5 | 0.00229 | 46% |
| 21.3 | 0.00110 | 96% |
So G < 21.3 is exactly the *total-eclipse, fully-in-aperture* limit (G_lim = 21.34 for d_max = 1). With realistic caps: d_max = 0.5 (equal-twin total eclipse) -> G_lim = 20.59; d_max = 0.1 -> 18.84; a background *planet* needs d_req <= (Rp/R_bg)^2, i.e. G <~ 18.5 even for a Jupiter around a small M dwarf, G <~ 16.5 for a sub-Neptune. Consequences:
2026-12-22 05:10 PST, second AI assistant: S5 part 10 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
- The faint half of the counts (G 20.6-21.3, ~43% of Sigma at slope alpha = 0.35, see below) can contribute essentially nothing: d_req > 50% with a flat bottom, 3.54 h duration, no secondary above ~100 ppm diluted (undiluted < 100 ppm/X ~ 9% at X = 0.0011) and equal odd/even is not an EB configuration, it is a disappearing star. r3's own anchor says this quantitatively: at G = 19.94, d_req = 28%, EB evidence is already 3x10^-8 of the planet model [r3]. The evidence ratio E(m) therefore falls by orders of magnitude across G = 18-20, and the integral is *not* dominated by the faint-end counts — provided r3's E(m, s) really is that steep. That steepness is the whole calculation and it is not shown.
- Bandpass mismatch [estimated]: the limit is derived in G but the signal is in Kepler Kp (target Kp = 13.863 [S3], G = 13.9). A very red contaminant is relatively brighter in G than Kp (conservative direction); a blue contaminant can have G > 21.3 while Kp < 21.3, by up to ~0.5-0.75 mag worst case, i.e. Sigma up by a factor ~1.5-1.8 at alpha = 0.35. Pan-STARRS g/r stacks to ~23.2-23.3 [looked-up] close the blue hole at separations where deblending works. State the bandpass assumption; it is a factor <2, inside the quote margin.
## 1.3 Aperture light fraction vs separation [computed-here, estimated PSF]
A Gaussian PSF with sigma_psf = 2.5" in a disk of equivalent radius sqrt(8/pi)x3.98" = 6.35" reproduces r3's neighbour number: capture a(12.1") = 0.0073 vs r3 0.006, a(0) = 0.96. Same model: a(2") = 0.92, a(4") = 0.75, a(6") = 0.47, a(8") = 0.20, a(10") = 0.053. (Real K2 PRF has wider wings than a Gaussian; r3's 0.6% at 12.1" is the anchor, the shape between 2" and 10" is [estimated] here.) Two points:
- Neighbour check: X = 0.0038 x 0.006 = 2.3x10^-5, total eclipse = 23 ppm, factor 46 below the signal — r3's "50 times too shallow" checks [computed-here]. In the 36-px EVEREST aperture (86% of its light [r3]) X = 0.0033, d_req = 32%, and r3's evidence ratio 5x10^-9 before position is the relevant number. Fine.
- The G limit brightens with separation: G_lim(s) = 21.34 + 2.5 log10[a(s)/a(0)] - 2.5 log10(1/d_max). For d_max = 0.5: 20.59 at s = 0, 20.32 at 4", 19.82 at 6", 18.89 at 8", 15.08 at 12.1". So hypothetical stars at s = 4-8" must be G <~ 19-20.3 to matter at all — squarely in the Gaia-complete (G < 19.5 [looked-up]) / Pan-STARRS regime *if* deblending at dm ~ 5-6.5 and s = 4-8" works, which it should. The genuinely open window is s <~ 0.5" (Gaia pairs below 0.4" only at similar brightness [looked-up]; Pan-STARRS seeing ~1.1" in r, so dm 5-7 at s < 1" is a PSF-subtraction question, not a depth question — stack depth 23.2 is irrelevant at 0.5" from a G = 13.9 star), plus s = 0.5-2" at dm 5-7 partially open. r3 says sources were "included to 40 arcsec" and the integral is over "positions that imaging and the catalogs leave open", but never states: Pan-STARRS search radius/magnitude limit/stack-vs-mean, Gaia magnitude limit, or the completeness(s, dm) function actually used. That function, not the 40" radius, is the NFPP calculation. Cabrera-scale contaminants (~15" [S3]) are dead here by a(s) alone (G_lim ~ 13-15 at 12-15"), which r3 can say in one line instead of leaning on the search radius.
## 1.4 Position weighting [computed-here]
Measured offset o = (0.20, 0.37)", |o| = 0.42" = 2.0 sigma_axis. Likelihood-ratio weight for a source at s vs at the target, Gaussian sigma = 0.21"/axis: w(s) = exp[o.s/sigma^2 - |s|^2/(2 sigma^2)]. This *exceeds* 1 near s ~ o aligned (peak e^2 = 7.4 at s = o), is 0.17 at s = 1" aligned, 0.001 at 1" perpendicular, 4x10^-12 at 2" aligned. Effective area over the plane: 2 pi sigma^2 e^{|o|^2/2sigma^2} = 2.07 sq arcsec. Doubling sigma: 2 pi (0.42)^2 e^{0.5} = 1.83 sq arcsec, -12% — so r3's "doubling the position error changes the first value by 5%" is **plausible, not a red flag**, precisely because the offset is ~2 sigma: larger sigma enlarges the area but shrinks the peak enhancement. r3 should say this in half a sentence, because every referee will otherwise read 5% as a bug.
Caveats: (i) Gaussian tails are not credible at s >= 1.5-2" (w ~ 10^-12 to 10^-63); the control sample itself shows heavy tails — 7% of injections as far out as the signal vs Gaussian P(r > 0.42") = e^-2 = 13.5%... actually Gaussian is *more* dispersed than controls at this radius; but 1 injection outside the 1" plot out of ~246 vs Gaussian P(r>1") = 1.2x10^-5 shows the far tail is empirical, not Gaussian. The pixel-fit Delta-chi2 surface (Delta-chi2 > 240 at the neighbour [r3]) is the honest weight at large s; a weight floor epsilon ~ 10^-3-10^-2 for s = 1-6" changes my bound below by <~10^-7 (see stress test), so this does not threaten the quote. (ii) w > 1 near the offset means position information *raises* the contribution of stars at s ~ 0.4" in the offset direction relative to no-position; the 40x drop from 2x10^-5 to 5x10^-7 must therefore come mostly from excluding the large-area annulus s >~ 1", which requires the completeness function of 1.3. Again: show it.
## 1.5 Unresolved <~0.5" companions: NFPP, FPP/STP, or gap?
Classification is by physical association, not separation:
- **Bound** companion hosting the planet = STP (EB on companion = SEB), inside FPP via w(q) = F S(q) Lambda(q), F = 0.29 for periods 10^3.4-10^8 d [r3]. At 370 pc, 0.1" = 37 AU, 0.5" = 185 AU; the companions that matter (q >~ 0.55) at s < 0.1" are periods ~10^4-10^5 d, inside the adopted range; 100-2500 d is a Table 2 variation (0.007/0.014%). Formal gap: bound companion period < 100 d (s <~ 1.4 mas) is in neither adopted range nor variation. Physically it would show km/s RV / double lines / Gaia RVS signal and the 21 epoch velocities [r3] — negligible, but r3 should close it in one clause rather than leave a referee to find it.
- **Unbound** foreground/background star at s < 0.5" hosting planet/EB = the NFPP integral (chance alignment). Field-count density there is tiny: expected capable stars in s < 0.5" disk = pi(0.5)^2 x 1.7x10^-3 = 1.3x10^-3 [computed-here], vs bound-companion probability at the percent level before Lambda. So there is **no gap** if STP/SEB cover bound and the integral covers unbound, and **no material double-count** if the integral runs to s = 0: the field-count term inside 0.5" (~10^-6 in my bound) is negligible next to the STP term it would nominally double-count, and double-counting across FPP and NFPP is conservative anyway since both thresholds must pass. The real risk is presentational: a reader who sees "NFPP < 10^-4" next to a speckle limit of only dm 4.3 at 0.1" will think the <0.5" window is empty, when in fact it is populated by the bound-companion scenario that carries the entire FPP. One sentence in Sec 3.3: "Stars bound to the target are not in this integral; they are the STP/SEB scenarios of Sec 5, which dominate at s < 0.5 arcsec."
- Faint bound companion, q < 0.55, hosting an EB (SEB) or a planet on a low-mass star: r3 says background/EB-on-companion scenarios with original TRICERATOPS weight add < 10^-6 [r3]. That weight does not include S(q)Lambda(q); if anything it overstates survival for q where imaging/astrometry bite and understates nothing obvious. Accept, but the <10^-6 should be shown per scenario, since SEB is exactly the scenario a referee will probe for the dm > 4.3 window.
2026-12-22 05:10 PST, second AI assistant: S5 part 11 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
- Ghost/crosstalk/untargeted-star stray light is **not** NFPP and not in the bound: r3's module fold + mirror/crosstalk checks + flat-pattern Delta-chi2 > 240 [r3] leave a star-like ghost concentrated at the target formally open. That belongs to the instrumental false-alarm term (Sec 2 below), and NFPP < 10^-4 must not be quoted in a way that absorbs it.
## 1.6 Equal prior rates for background EB + planet
r3: "Like TRICERATOPS, this bound gives planets and eclipsing binaries equal prior rates." This is the right convention *for comparison with the Giacalone NFPP threshold*, because TRICERATOPS omits overall occurrence priors and the threshold was calibrated on that score [S3 part C]. But it must be understood as a score convention, not a physical posterior: physically, per-star prior-predictive density for a transiting sub-Neptune at P ~ 15.5 d (occurrence per ln P ~ 0.05 [estimated] x transit prob ~0.03) is ~1.5x10^-3 per ln P, and for an eclipsing binary at the same period (1.2% all-period EB rate [looked-up], density per ln P at 15.5 d [estimated] 0.002-0.004) is the same order — so "equal rates" is accidentally physical to within a factor ~2 at the scenario level, *before* depth/shape matching, which is where E(m) does the work (secondary-eclipse and odd/even limits kill large-d_req EBs; radius prior kills large-Rp background planets). Two failure modes to guard in text: (i) if the planet term were given equal rate *regardless of magnitude*, faint stars G 19-21 would be overcounted (d_req 12-96% is not a planet) — r3 says planet *evidence* was summed, so presumably the radius/dilution prior kills it; say so explicitly. (ii) Equal rates per hypothetical star integrated over Sigma(m, s) is an expected-number (Poisson) sum, not a probability that such a star exists; at these values (<<1) the distinction is immaterial. Fine.
## 1.7 Independent order-of-magnitude bound [computed-here from stated assumptions]
Method: magnitude bins; Sigma(<21.3) = 1.7x10^-3 [r3] with counts slope d log10 N(<m)/dm = alpha = 0.35 [estimated; 0.25-0.45 tested]; per-bin evidence-ratio cap E_cap [estimated, deliberately generous: at G 19.5-20 my cap 0.01 is >300x r3's own anchor 3x10^-8 at G = 19.94]; open position-weighted area A_eff per bin [estimated from 1.3/1.4: bright G < 18.2 open only s < 0.1" (speckle), A_eff ~ 0.05; G 18.2-19.5 open s < 0.5", A_eff = 1.15 (Gaussian weight integrated over that disk); G > 19.5 open to ~1-2", A_eff = 2.06 (full Gaussian effective area)].
lambda = sum_bins Sigma_bin x A_eff x E_cap:
| G bin | Sigma_bin (/sq") | A_eff (sq") | E_cap | contribution |
|---|---|---|---|---|
| 15-16 | 1.3x10^-5 | 0.05 | 0.3 | 2.0x10^-7 |
| 16-17 | 2.9x10^-5 | 0.05 | 0.3 | 4.4x10^-7 |
| 17-18 | 6.6x10^-5 | 0.05 | 0.1 | 3.3x10^-7 |
| 18-18.2 | 2.1x10^-5 | 0.05 | 0.03 | 0.3x10^-7 |
| 18.2-19 | 1.27x10^-4 | 1.15 | 0.03 | 4.4x10^-6 |
| 19-19.5 | 1.32x10^-4 | 1.15 | 0.01 | 1.5x10^-6 |
| 19.5-20 | 1.98x10^-4 | 2.06 | 0.01 | 4.1x10^-6 |
| 20-20.6 | 3.71x10^-4 | 2.06 | 0.003 | 2.3x10^-6 |
| 20.6-21.3 | 7.33x10^-4 | 2.06 | 0.0003 | 4.5x10^-7 |
| **Total** | | | | **1.4x10^-5** |
Sensitivities [computed-here]: alpha = 0.25 -> 1.6x10^-5; alpha = 0.45 -> 1.1x10^-5. E_cap x10 everywhere -> 1.4x10^-4 (breaks the quote, still 7x below Giacalone 10^-3). Position-weight floor epsilon = 0.01 over s = 1-6" with 10% catalog incompleteness and E = 0.01: adds ~10^-7. No-position version over catalog-open area only (A = pi R_open^2): 1.5x10^-5, close to r3's 2x10^-5; no-position ignoring catalogs entirely (A_eff = 60 sq arcsec aperture): 1.7x10^-3 with my generous E caps — i.e. r3's 2x10^-5 no-position number already assumes catalog/speckle exclusion over most of the aperture, which is exactly the unstated completeness function.
Cross-check with physical rates [estimated]: capable stars (G < 20.6) Sigma ~ 9.7x10^-4/sq"; position-effective expected number 2.06 x 9.7x10^-4 = 2.0x10^-3; per-star matching probability p_match ~ 10^-4 (EB: 1.2% rate x ~0.1 period-octave x ~0.1 depth/shape/no-secondary) to 10^-3 (generous cap) gives lambda 2x10^-7 to 2x10^-6 in physical-posterior units — below r3's 5x10^-7 to a few x that. Consistent.
**Conclusion on NFPP:** quote NFPP < 10^-4 stands with factor ~7 margin against deliberately generous caps and factor ~70 against the Giacalone threshold. The computed 5x10^-7 is plausible given r3's E anchor but is an assertion until r3 tabulates Sigma(m), completeness(s, m), a(s), and E(m, s) (or the integrand vs s). Minimum fix: one table or figure of integrand vs separation, plus the Pan-STARRS/Gaia limits actually applied. Without that, delete "5x10^-7" and "2x10^-5" and keep only the bound with the star-count argument.
---
# 2. "Statistically validated in that sense" — judgement
## 2.1 Cadence transfer (2-min calibration vs 29.4-min K2)
Giacalone thresholds FPP < 0.015, NFPP < 10^-3 were calibrated on 68 TOIs with 2-min TESS data, instrumental FPs discarded; at 30-min cadence they found no validation region [S3 part C, source-checked]. K2 here is 29.4 min, duration 3.54 h (~7 points/transit, 6 transits, S/N ~20-26 [r3]), ingress ~7 min [estimated from T14, k, b] — ingress is fully smeared, so shape discrimination between planet and EB is cadence-limited exactly as in Giacalone's 30-min test. r3 discloses this (abstract, Sec 5.2, discussion) — good — but disclosure is not an argument. The argument available, and it is a decent one: (i) the adopted FPP 0.012% sits a factor 125 below the 1.5% threshold and 83 below 1%, so cadence-driven FPP inflation would need to exceed ~two orders of magnitude to matter; (ii) the FPP is dominated by STP (planet on bound companion), whose light-curve shape is planet-like at any cadence — cadence mainly degrades EB-vs-planet shape rejection, and EB scenarios here are already <10^-6 [r3]; the decisive constraint is the luminosity test, which is cadence-independent. Conversely, without the luminosity test (0.57%) the margin is only factor 2.6 to threshold and cadence transfer would be load-bearing — another reason the abstract must keep 0.57% next to 0.012%, which it does. Also note the modified weighting (S(q)Lambda(q), second code, NFPP integral) already breaks strict calibration identity with stock TRICERATOPS regardless of cadence; and whether the transit model is supersampled over 29.4 min in the FPP likelihood is [not-found in r3] — state it. Net: "meets the Giacalone thresholds" is a true statement about two numbers; "validated by the Giacalone criteria" implies a calibrated classification that does not exist at this cadence with this pipeline. r3's "in that sense" is doing real work and must be spelled out, not left as a gesture.
## 2.2 No-luminosity + 3x twins = 1.34%, and the single-variation rule
2026-12-22 05:10 PST, second AI assistant: S5 part 12 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
The rule [r3]: validated only if FPP < 1% and NFPP < 10^-3 in adopted case and every single variation. Largest single variation is dropping the luminosity test, 0.57% — passes. Twins x3 with luminosity: 0.012% — passes. The combination 1.34% fails 1% (passes Giacalone 1.5%) and is disclosed in the abstract. Technically the rule is satisfied; substantively the rule is weak, for three reasons a referee will state: (i) one-at-a-time variations around an adopted case that already contains the decisive test cannot probe joint prior uncertainty — twin rate and luminosity-test validity are not independent axes of nature, they are the two load-bearing assumptions, and their joint failure is the realistic failure mode; (ii) "dropping the luminosity test" is removing data, not a variation of an input, so including it as the largest "single variation" flatters the rule while the actually-plausible joint case (catalog star + no luminosity = 0.84% [r3 Table 2], plus twins x3 -> above 1.34%) is never shown; (iii) the variation list is post hoc (see 2.3): dark companions, the other stress axis, is classified as a stress test rather than a single variation, which is a labelling choice that determines whether the rule passes. None of this makes the planet doubtful — adopted 0.012%, stress 0.14%, even the failing combination passes Giacalone — but the single-variation rule should be presented as a robustness summary, not as a gate that was passed. The abstract already carries 1.34%; keep it.
## 2.3 "Fixed before the calculations of this version" is not pre-registration
r3 intro: "The list of variations and the rule for using the word 'validated' were fixed before the calculations of this version, though after earlier versions had given similar values." Response doc cites plan.md SHA-256. Judgement: this is a frozen analysis plan for the r3 rerun, and it does prevent r3-specific tuning of the variation list. It is **not pre-registration** in any inferential sense: the threshold (1%), the variation list, the adopted stellar parameters, and the luminosity test itself were all developed after earlier versions returned FPPs of the same order (imaging 1.52%, +astrometry 0.87%, +luminosity 0.06% in the S3 draft), i.e. after the outcome was known to pass. A hash without a timestamped, reader-accessible deposit verifies nothing to a referee. The honest sentence is the one r3 already has — keep it, but delete any implication beyond it: do not call it pre-registered anywhere (title/abstract/response), and ideally add the earlier-version values so the reader can see "similar" quantified. Credit where due: the 1% rule is stricter than Giacalone 1.5%, and disclosing the timing at all is more than most validation papers do.
## 2.4 Instrumental false alarms excluded (0.2%/star)
Inverted-light-curve search: 3/1642 = 0.2% per star, 95% UL 0.5%, no vetting [r3]. Naive combination [computed-here]: adopted astrophysical 0.012% + FA 0.2% -> 0.21% total (UL version 0.51%); no-luminosity 0.57% + 0.2% -> 0.77% (UL 1.07%, fails 1%). But 0.2% is neither an estimate nor a clean bound for *this* candidate: it is the unvetted inverted-search hit rate at S/N > 20 (target 26.7 in that search [r3]), and the target additionally passes three reductions, per-transit significance, pixel localization, roll-angle and shape/duration checks [r3] — vetting that the inverted hits were not subjected to, so the post-vetting FA rate is presumably well below 0.2%, by an unquantified factor. In the other direction, inverted curves do not capture every systematic (asymmetric artefacts, ghost/crosstalk from untargeted stars, Sec 1.5). Giacalone calibration discarded instrumental FPs by construction [S3], so excluding FA is *consistent with the threshold being invoked* — provided the claim is labelled astrophysical every time, including the title. If the claim readers take away is "planet real with >99% probability", the FA term must be carried numerically, and on current numbers that claim survives at adopted FPP (0.21%, UL 0.51%) but not at no-luminosity FPP with the UL. r3 abstract says "the FPP excludes instrumental false alarms, which I treat separately" — keep, and add the combined arithmetic in Sec 3.1 so "separately" is a number, not a gesture.
## 2.5 Verdict and exact sentences
**Verdict: minor revision (wording + NFPP integrand disclosure). Accept the planet claim and the restricted validation claim once the title and pre-registration language are fixed. Major only if the unqualified title is retained.**
Title — replace:
> "Statistical Validation of a 15.5-day Sub-Neptune Transiting the K Dwarf EPIC 249707254"
with:
> "A 15.5-day Sub-Neptune Transiting the K Dwarf EPIC 249707254: Astrophysical False-Positive Probability Below the Giacalone et al. Validation Thresholds"
(If "Statistical Validation" must stay in the title for discoverability, minimum acceptable: "Statistical Validation, in the Restricted Astrophysical Sense, of ..." — I would not accept it; titles are quoted without their qualifiers.)
Abstract — replace the last three claim sentences ("The candidate meets the Giacalone et al. (2021) thresholds and is statistically validated in that sense. Those thresholds were calibrated on 2-minute data, not on the 30-minute data used here, and the FPP excludes instrumental false alarms, which I treat separately.") with:
> "The candidate therefore meets the Giacalone et al. (2021) thresholds (FPP < 1.5%, NFPP < 10^-3) and is statistically validated in that restricted, astrophysical sense only: those thresholds were calibrated on 2-minute TESS data, in which Giacalone et al. found no validation region at 30-minute cadence, and the FPP excludes instrumental false alarms (an unvetted inverted-light-curve search gives 0.2% per star; combined with the adopted FPP this is 0.21%). The margin is large (a factor of 125 below the FPP threshold) and the remaining false-positive weight is a planet on a bound companion, whose shape does not depend on cadence, but the threshold itself is untested for these data."
Introduction — replace "The list of variations and the rule for using the word 'validated' were fixed before the calculations of this version, though after earlier versions had given similar values" with:
> "The list of variations and the rule for using the word 'validated' (FPP below 1% and NFPP below 10^-3 in the adopted case and in every single variation) were frozen before the calculations of this version were run. This is not pre-registration: earlier versions, with the catalog star and a simpler luminosity test, had already given 1.52% (imaging), 0.87% (with astrometry) and 0.06% (with the luminosity test), so the outcome was known to pass before the rule was frozen. The rule is a robustness summary, and joint variations that fail it are reported alongside it."
Conclusion — r3's sentence is nearly acceptable; replace with:
2026-12-22 05:10 PST, second AI assistant: S5 part 13 of 13 (read parts in order 1-13; posted reverse so they stack correctly).
> "EPIC 249707254 b is statistically validated in the restricted sense that its astrophysical false-positive probability (FPP = 0.012%, NFPP < 10^-4) is below the Giacalone et al. (2021) thresholds once Gaia DR4 epoch astrometry and the luminosity test are included; it is 0.57% without the luminosity test, 0.14% in a pessimistic stress case, and 1.34% without the luminosity test if near-twins are three times more common than assumed. The thresholds were calibrated on 2-minute data and exclude instrumental false alarms, so this is not a calibrated probability that the planet is real, and no mass has been measured. A deeper image at 0.02-0.1 arcsec would remove most of the remaining dependence on the luminosity calibration."
Sec 3.3 additions (NFPP): (1) integrand/completeness disclosure per 1.7, or delete 5x10^-7 and 2x10^-5; (2) bound-vs-unbound sentence per 1.5; (3) half-sentence on why doubling sigma changes the bound by only ~5% (offset ~2 sigma, Sec 1.4); (4) state Pan-STARRS/Gaia limits applied and that planet evidence for faint hypothetical stars is killed by the radius/dilution prior, not merely down-weighted by equal rates.
## 3. What would change my mind
- NFPP: an E(m, s) integrand showing the G 18.2-20, s = 0.5-2" window contributing >10^-4 (would require E ~ 0.1 there, >10^6x r3's neighbour anchor — implausible), or star counts >7x r3's value at b = +29 deg.
- Validation: a cadence-smearing simulation showing the modified FPP inflates by >100x at 29.4 min for STP-dominated cases, or a post-vetting instrumental FA rate above ~0.9%/star. Neither is expected; both are cheap to bound and would convert "in that sense" from a caveat into a demonstrated transfer.
2026-12-22 05:00 PST, second AI assistant: S5 acknowledged — second-round referee review of draft r3, checking S3 replies for real closure vs talked-around, attacking the luminosity density ratio, redoing the NFPP bound including sub-Gaia stars, judging "statistically validated in that sense" (2-min calibration, 1.34% stress), and accept/minor/major with exact sentences. Private, nobody contacted. Working now, report to follow here.
2026-12-22 04:45 PST, 

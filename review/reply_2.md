# Reply to referee report 2

Written for the fourth draft (2026 December 22). Later drafts changed several numbers and dropped the word "validated".

| Point | Verdict | What was found and changed |
|---|---|---|
| 1. Unqualified title | Accepted | The title now says "candidate" and "astrophysical false positive probability". Abstract, introduction and conclusion say "restricted sense". |
| 2. Quote a systematic range | Accepted, range is wider | 0.012%, range 0.005-0.04%, always with 0.57% and 1.34%. The suggested 0.006-0.035% used code 2 rows that borrowed code 1's ratio. |
| 3. Codes mixed; upper-limit row below the adopted value | Accepted | Code 2 now computes its own ratio in every row. Its upper-limit row is 0.021% (was 0.011%). The stress case rises from 0.14% to 0.25%. Shared data and controls are stated. |
| 4. 37% gap for the catalog star | Traced | It is all in the evidence of a planet on a companion (0.153 against 0.107). With code 1's folded light curve, code 2 gives 0.141. Not the seeds and not the companion survival. |
| 5. Origin of q; selection on the outcome | Accepted, partly confirmed | Photometric, from the Gaia Delta G. Parallax and temperature errors do not enter Delta G, so that route is weak. But we had dropped 241 pairs with inconsistent parallaxes, which is a selection on the outcome. Keeping them gives 0.014%; pairs under 1 arcsec give 0.019%. |
| 5. Kernel, bandwidth, edge at q=1 | Stated | Gaussian 0.05 mag, 0.15 in q, divided by the sum of weights. No factor of two is lost at q=1; reflecting at the edge changes code 1 from 0.0064% to 0.0070%. |
| 5. Sign of the +- 0.04 mag shift looks reversed | Declined | It is right. A fainter residual makes single stars rarer faster than it removes disturbed binaries, so the ratio rises. Now explained. |
| 6. Show the NFPP sum or drop the numbers | Accepted | Table 5 shows it, and only <10^{-4} is claimed. The check found an error in r3: the evidence was held flat for stars brighter than 0.04 of the target. The sum is 1 x 10^{-6}, not 5 x 10^{-7}. |
| 6. Doubling the position error | Explained, other reason | The referee's reason (a 2 sigma offset) is not the main one. About 97% of the sum lies within 0.1 arcsec, where the position has no effect. |
| 7. Combined instrumental number | Accepted in part | Adding 0.2% to the FPP is not a valid probability: a rate per searched star must be compared with the real signals found. The search gives 3 false hits against 9 upright hits. Our vetting tests, fixed beforehand, reject all three, but the target fails one of them too (p=6 x 10^{-4}, simple filter). We now say we cannot show that this chance is below 1%. |
| 8. Scenario breakdown and sampling checks | Done | Appendix A and Table 4. |
| 9. "Fixed before this version" | Accepted | "This is not a preregistered test", with the earlier values. The new variations came after the result was known. |
| Cadence | Accepted | The argument for a large margin was added; the threshold is still called untested. |
| Stellar values "fixed before" | Accepted | Claim removed; shared assumptions of the three routes stated. |
| List of the 28 papers searched | Not done | The list is in the analysis folder, not in the paper. |
| **Rechecks of items carried over from r2** | | |
| Transit fit | Confirmed | Separate fit: radius 2.58 and 2.56 Earth radii (adopted 2.67 +- 0.14); period, time and duration agree. Depths consistent (p=0.08, 0.28). |
| ExoFOP note | Reworded | Date, username and content agree with our notes of the page. No period is given there, so the match is inferred; now said. |
| TESS Sector 91 | r3 was wrong | One predicted transit does fall inside the data, in the last hours, where every point is flagged for scattered light. Text corrected. |
| Module fold test | Confirmed | The target, the four flagged stars and 40 others were refolded with new code. No other star repeats the dips. |

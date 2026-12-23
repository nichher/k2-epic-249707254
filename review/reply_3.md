# Reply to referee report 3

Written for this version. The report was about the fifth draft.

Every point was checked against the code and tables first. Most numbers can be recomputed with `reproduce.py`.
Verdicts: **accepted**, **accepted in part**, **rejected**, **not done** (with the reason).

## A. Other stars (FPP)

| Point | Verdict | What was found and changed |
|---|---|---|
| "95% confidence" on 0.24% is only a pointwise count limit | Accepted | It is now called a "count-only limit" everywhere. The abstract and conclusion say it is not a 95% limit on the whole FPP. They give 0.02% (adopted) and 0.06 to 0.24% (count-only), and say some joint changes exceed it (0.26% limit; 0.25% central with dark companions). |
| The decisive sample is 283, not 756 | Accepted | The abstract gives 283 pairs with q > 0.6, with 54 to 91 near the dominant q and at most one look-alike. 756 appears once, as a step in the selection. |
| "Best estimates 0.02 to 0.08%" is not an interval | Accepted | Removed. With 0.1 added count instead of 1, the three samples give 0.005, 0.010 and 0.009%, so the spread comes from the added count. |
| The adopted case should use the epoch-matched sample | Rejected | That sample has 78 pairs, and only 12 to 20 at q > 0.85. In code 1 it changes the FPP from 0.004 to 0.006%. In code 2 it goes from 0.022 to 0.079%, but from 0.005 to 0.010% with the smaller added count. Both results and the 0.22% limit are in the paper, which now says the data cannot tell a real effect from the added count. |
| State the q-weighted mean ratio | Accepted | 0.04 for a planet on the companion, 0.48 for a planet on the primary (code 2). |
| Upper limits near twins are only about 5% | Accepted | "With none of 54, a true share of 5% is still possible." |
| The ratio at high q is a pure tail measurement | Accepted | Stated: a twin needs a brightness error of ten times the scatter. |
| 7.5 Earth radii at q = 0.6 should be 6.5 | Rejected | 6.5 follows from the Ks light ratio. The dip was seen in the Kepler band, where the companion is relatively fainter. The text now names the band. |
| Unresolved twins may hide light in the GALAH labels | Accepted as a limit | Now stated as untested. The simulation through the GALAH pipeline is **not done**. |
| Attrition of the control pairs cannot be followed | Accepted; it led to an error of ours | The text mixed two samples. Correct: 1872 pairs, 1325 with a DR4 parallax, 756 with RUWE < 1.2, 283 with q > 0.6. The FPP is not affected. |
| Main-sequence assumption, dark companions | Already in the paper | 0.092% if all companions were dark. |
| Reused mass-luminosity relation; twins among "single" stars | Accepted in part | "Single-star sequence" is now on the list of errors the limits leave out. Cleaning the sequence is **not done**. |

## B. Instrumental false alarm

| Point | Verdict | What was found and changed |
|---|---|---|
| Upper end for shallow hits is 84.7%, not 80% | Accepted: our error | The exact formula gives 17% (0.59 to 84.7%). Our numerical grid left out very small rates of real signals. The other ranges change by at most 0.1 point (17.3 to 17.4; 10.4 to 10.5). |
| 3.1% must not stand alone | Accepted | Abstract, conclusion and a new table give 3.1% (0.11 to 17%) and 17% (0.59 to 85%), each with its assumption. |
| The failed test raises the number to 14 to 29% | Accepted in part: 13 to 24% | Of 37 inverted hits, 19 fail test 2 (51%), against 8 of 156 injected planets. This gives 24%. Counting only failures at least as large as the target's (12 of 37 against 6 of 156) gives 21%. If a quarter of false alarms fail, it is 13%. The reported 29% divides 50% for any failure by 3.8% for large failures, which mixes two definitions. |
| The same for the shallow hits | Added by us | 50 to 67%. |
| One untested inverted hit would matter | Accepted | 7.4% if one had passed. Untested hits are given for all three kinds (2 of 39, 6 of 29, 9 of 136). |
| Campaigns differ, so pooling is wrong | Accepted, with a weaker p value | 9.5 against 2.5 surviving hits per 10,000 stars. The report's p = 2e-10 treats the Campaign 15 rate as exact. Comparing the two counts gives p = 1.4e-4. The pooled value is no longer used. |
| Below 1% was out of reach by construction | Accepted | 370 surviving hits would be needed; we have 22. Stated as a limit of the method. |
| Say that the tests were chosen knowing the target | Accepted | Stated. The rule for a failed test was in the plan before the run. |
| Order of detrending and inversion; treatment of tests 7 to 9 | Accepted | Stated: detrend first, then invert or scramble; roll, EVEREST and neighbors are treated the same way. |
| Two scrambles per star are not independent | Accepted in part | The text says there are two per curve. The scrambled value is not a headline. |
| Drop the combined probability | Accepted | Removed. The section now explains why the two are not combined. |

## C. Title, credit, sources

| Point | Verdict | What was changed |
|---|---|---|
| Title advertises the small term | Accepted | "A 15.5-day transit candidate in K2 Campaign 15 (EPIC 249707254): low chance of a stellar false positive, unresolved chance of an instrumental one" |
| Abstract hides the failed test | Accepted | It says nine of ten, and that 5% of injected planets fail too. The interval (2 to 10%) is in Section 3.1. |
| Credit placeholder; the ExoFOP note is over-read | Accepted | Real acknowledgments. The link between the note and this signal is called an inference. Nobody was contacted, and the paper says so. |
| The search of 28 papers cannot be checked | Accepted | Appendix B lists all 28 arXiv numbers, the date and the method. |
| Software not cited | Accepted | References and versions for all packages (no version is known for K2fov). |
| Position against earlier work on excess brightness | Not done | The paper says that earlier uses were not surveyed and claims no priority. |
| A person must check the work first | Not done | The status line on page 1 says that no independent person has checked it. |
| Trapezoid of 5.1 h against 3.5 h | Already in the paper | Kept beside the failed test. |

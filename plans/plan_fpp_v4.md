# R4 plan (PRIVATE), written 2026-12-22 after reading S5 and r3 code/output, before any new r4 number.
Decision rule: unchanged from r3 plan.md (FPP<1% and NFPP<1e-3 in the adopted case and every single variation, both codes; else "likely planet").
Already known from r3: every r3 number; that q of the 1655 pairs comes from Gaia Delta G (binctl.py q_of), i.e. photometric.
1. Code 2 gets its OWN Lambda for every Lambda variation (count estimator, +1): shifts, window .06/.15, Poisson/CP 95% upper limit, no gravity cut, orbits only, pairs only, dark, colour. No Lambda is borrowed.
2. q bias: (a) pairs / orbits / SB2 separately; (b) q perturbed: companion luminosity scatter 0.2 mag (G and Ks) added to dK; (c) q kernel 0.08 / 0.25 and reflection at q=1. New single variations count for the rule.
3. 37%: swap survival, evidence, seeds between the codes for the catalogue star until the difference is assigned.
4. NFPP: integrand by magnitude and separation; test the assumed Gaia/PS1 completeness; give version with weaker completeness.
5. False alarms: compare inverted hits with upright hits; vet both with the same automatic tests, fixed here: (i) every one of the events deeper than 3 sigma; (ii) event depths consistent, chi2 p>0.001; (iii) same dip in EVEREST at the same ephemeris, depth within a factor 0.5-2 of K2SFF and each event negative; (iv) duration box best between 1 and 8 h. The target must pass the same tests.
6. Rechecks: own transit fit, ExoFOP wording, Sector 91 times, refold of a sample of module-13 stars.

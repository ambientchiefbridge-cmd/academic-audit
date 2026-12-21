# Audit Report: Human entorhinal cortex represents visual space using a boundary-anchored grid.

- Work ID: `psyc-pmc5801057`
- Track: `psych-behavior`
- DOI: `10.1038/s41593-017-0049-1`
- PMCID: `PMC5801057`
- Journal: Nature neuroscience

## Target Work & Canonical Source Anchors

The target is Julian and colleagues, "Human entorhinal cortex represents visual space using a boundary-anchored grid," published in Nature Neuroscience on 2018-01-08. The study reports fMRI from 36 participants during a visual search task, and it relates a 6-fold periodic fMRI signal in bilateral entorhinal cortex to gaze movement direction. The canonical source is the PMC JATS XML (SHA-256 `f70f195fed72ef05e3301ae29eca7cd596d63f04bd79ca6aad99c141cb68beb7`).

The cached text contains no table elements. The statistics audited here are printed in three figure captions (Figure 1 panels c and d, Figure 3 panels c and e) and in the Results text (the square versus rectangular display comparison). The supplement (Supplementary Figures 1, 2, 5, and 6) is not in the cached snapshot, and no check depends on it.

## Audited Claims & Verbatim Quotes

Seven t-test statistics were audited. Each printed t value and degrees of freedom were used to recompute the exact p value with the kernel's `nhst` check. The printed statistics are:

- Figure 1 panel c: aligned, t(35)=1.95, p=0.030; misaligned, t(35)=-2.60, p=0.014. The caption ends with the phrase "two-tailed tests."
- Figure 1 panel d: 90 degrees, t(35)=-1.15, p=0.87; 45 degrees, t(35)=-1.02, p=0.84.
- Results, square versus rectangular display comparison: t(34)=2.26, p=0.015, labelled one-tailed.
- Figure 3 panel c: t(17)=2.89, p=0.005, labelled one-tailed.
- Figure 3 panel e: t(16)=3.81, p=0.002, labelled two-tailed.

The methods anchor for each check is the sentence "Parametric t-tests and non-parametric sign-tests were used throughout the paper." The Figure 1 caption also states "all statistical tests are one-tailed unless otherwise noted." The aligned contrast in panel c is the only printed statistic in this set whose recomputed value changes the significance decision.

## Deterministic Forensic Verification

Rows run: 7 `nhst` checks, all t tests. Rows sealed: 6, all REPRODUCED_CLEAN. The aligned contrast in Figure 1 panel c returned DECISION_P_MISMATCH under a two-tailed reading; on review it was removed from the sealed checks because a one-tailed reading reproduces it and the caption does not rule that reading out (see below). The printed values are t, df, and p. The recomputed p values are derived.

Recomputed p values against printed p values:

- t(35)=1.95 (not sealed): two-tailed recomputed 0.0592 (interval 0.0586 to 0.0598); one-tailed recomputed 0.0296; printed 0.030. The one-tailed value reproduces the printed p.
- t(34)=2.26, one-tailed, positive direction: recomputed 0.0152, printed 0.015. Consistent.
- t(17)=2.89, one-tailed, positive direction: recomputed 0.0051, printed 0.005. Consistent.
- t(16)=3.81, two-tailed: recomputed 0.00154, printed 0.002. Consistent at three decimals. The exact value lies 0.00004 above the 0.0015 rounding boundary.
- t(35)=-2.60, two-tailed: recomputed 0.01356, printed 0.014. Consistent. The exact value lies 0.00006 above the 0.0135 rounding boundary.
- t(35)=-1.15, one-tailed, positive direction: recomputed 0.8710, printed 0.87. Consistent.
- t(35)=-1.02, one-tailed, positive direction: recomputed 0.8426, printed 0.84. Consistent.

Degrees of freedom were checked against the stated group sizes, which is a derived comparison and not a counted check. The df of 35 matches 36 participants. The df of 34 matches two groups of 18. The df of 17 matches 18 participants. The df of 16 matches two groups of 12 and 6.

Sign-test tail reading. Sign counts are not printed, but with n = 36 participants the binomial tail probabilities are discrete. The aligned sign-test p of 0.033 matches a one-tailed test with 24 of 36 (0.0326); the two-tailed values nearest to it are 0.0288 (25 of 36) and 0.0652 (24 of 36). The misaligned sign-test p of 0.029 matches a two-tailed test with 25 of 36 (0.0288); the one-tailed values nearest to it are 0.0326 and 0.0144. This is a derived consistency reading and not a sealed check. Not recomputable from the text: the 90 degree and 45 degree sign-test p values (0.56, 0.93); the V-test (V=5.18, p=0.0421) in Figure 2 panel c; and the voxel-level Rayleigh and small-volume-corrected cluster tests, because voxel data are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the aligned contrast, the printed p of 0.030 is reproduced by a one-tailed test (recomputed 0.0296). The Figure 1 caption places "two-tailed tests" at the end of the misaligned clause, after a semicolon that separates it from the aligned clause, so the caption does not settle which tests the label covers. The sign-test p values in the same parenthesis are consistent with a one-tailed aligned test and a two-tailed misaligned test (see above). Under the two-tailed test, the printed t value would need to be 2.26 to reproduce p = 0.030 at df 35 (derived). The t value that reproduces p = 0.05 at df 35 is 2.03 (derived). The printed t of 1.95 is 0.31 below the value needed for p = 0.030. The value 2.26 appears elsewhere in the paper for a different test with df 34. The source of the difference cannot be determined from the text.

A correction for multiple comparisons cannot change the result in the direction needed. Any correction raises the p value, so a corrected test would move the recomputed 0.0592 further from 0.030.

## Falsification Checks & Alternative Explanations

1. One-tailed reading of the aligned contrast. This reading reproduces 0.030 (0.0296). The "two-tailed tests" label follows the misaligned statistics, and the aligned sign-test p reproduces only as a one-tailed value at n = 36, so the one-tailed reading is not ruled out. The Methods phrase "unless otherwise noted" refers to normality assumptions, not to tails. Under the never-finding rule for a p that matches under a tail or df convention the paper does not rule out, the row is recorded here and not sealed.
2. Degrees of freedom. Df 34 gives 0.0595 and df 36 gives 0.0590. Neither reproduces 0.030, and the df of 35 matches the stated 36 participants.
3. Sign-test p of 0.033 for the aligned contrast. This is a separate, named test with unprinted counts, so it is not sealed; its discrete binomial value is used only as evidence for the tail convention of the aligned clause.
4. Tail direction for the one-tailed statistics. The printed p values for t(34)=2.26, t(17)=2.89, and the two null effects reproduce only for the positive direction. The reversed direction gives 0.985, 0.995, 0.129, and 0.157 respectively. The positive direction is assumed for these four rows, and the assumption is recorded here. It is not a finding.
5. Default two-tailed reading. Read two-tailed, the one-tailed statistics recompute to 0.0303 (t=2.26), 0.0102 (t=2.89), 0.2579 (t=-1.15), and 0.3147 (t=-1.02). The stated one-tailed convention resolves these mismatches, so they are not counted.
6. Fragility screen. The precheck lead for t(34)=2.26 used the two-sided exact p of 0.0303. Under the stated one-tailed test (0.0152) the value is not marginal.
7. Supplement. The Supplementary Figures are not cached, so supplementary statistics were not checked.

## Limitations & Scope of Verdict

The verdict covers six sealed t statistics. The aligned contrast in Figure 1 panel c reproduces as a one-tailed test (0.0296) and not as a two-tailed test (0.0592); because the caption's tail label is ambiguous for that clause, the row is described here and is not part of the verdict. If the aligned test was two-tailed, the printed p would not reproduce and the decision at 0.05 would change; the text does not settle this. The split-half reliability test in Figure 1 panel b has no printed statistic in this text and was not recomputed.

No value was read off a figure image. Recomputed p values, sensitivity thresholds, and degrees-of-freedom comparisons are derived from printed values. The sign-test, V-test, Rayleigh, and cluster-level statistics are outside the scope of this verdict.

# Audit Report: Accumbens dopamine D2 receptors increase motivation by decreasing inhibitory transmission to the ventral pallidum.

- Work ID: `psyc-pmc5852096`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-018-03272-2`
- PMCID: `PMC5852096`
- Journal: Nature Communications (2018)

## Target Work & Canonical Source Anchors

- `pmc_pmc5852096` (`jats_xml`), SHA-256 `f863c9339fe6038a0108ea560fb9e62a61353c34c8f2e748943e124e1d503713`

The paper reports that raising dopamine D2 receptors in indirect-pathway neurons of the mouse nucleus accumbens increases work for food, and that silencing the terminals of those neurons in the ventral pallidum with the DREADD ligand CNO does the same. This audit compares the printed t, F and chi-square statistics with the p values printed beside them. The article has no main-text table. The supplementary files were not retrieved.

## Audited Claims & Verbatim Quotes

- CNO survival curve: "Log-rank test, χ 2 = 7.244, p < 0.001"
- CNO session duration: "t = 3.54, p = 0.005, n = 16/group"
- Design of the CNO test: "All 16 mice received both treatments on different days in counterbalanced fashion."
- Other CNO outcomes: "presses: t = 3.054, p < 0.01; breakpoint: t = 3.128, p < 0.01, n = 16/group"
- Virus effect without and with free chow: "F (1,12) = 8.792, p < 0.05" and "F (1,12) = 8.851, p < 0.05"
- Ventral pallidum responses by current: F[1,4] = 35.2 with p < 0.01, F[1,4] = 15.4 with p = 0.02, and the genotype by current term F[1,8] = 44.34 with p < 0.01
- Methods: "Paired and unpaired two-tailed Student’s t -tests were used to compare 2-group data, as appropriate." and "Log-rank tests were used to analyze survival curves."

## Deterministic Forensic Verification

Nine tests are sealed. Two do not agree with their printed p values.

1. Log-rank chi-square 7.244. Comparing CNO with saline is a comparison of two curves, which has 1 degree of freedom. The p value is 0.0071, and the paper prints p < 0.001.
2. Session duration t = 3.54. With 16 mice measured under both treatments, a paired test has 15 degrees of freedom and p = 0.0030. An unpaired test with 16 per condition has 30 degrees of freedom and p = 0.0013. The paper prints p = 0.005.

Seven agree: lever presses (p = 0.0080) and breakpoint (p = 0.0069) at 15 degrees of freedom, the two virus effects (p = 0.0118 and 0.0116), the two current effects (p = 0.0040 and 0.0172), and the genotype by current interaction (p = 0.0002).

Further rows were recomputed by script and also agree, but are not sealed because the paper does not print their degrees of freedom. They are the progressive ratio comparisons (chi-square 4.631; t = 2.309 and 2.188), the slice recordings (t = 4.709, 5.105, 2.448, 4.284, 1.3 and 1.4) and the calcium transient frequencies (t = 1.97, 1.73, 0.383 and 1.405).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the survival comparison, p < 0.001 at 1 degree of freedom would need a chi-square above 10.83. The p value of a fixed chi-square only grows as degrees of freedom are added (0.0267 at 2), so the result does not depend on the choice of 1. A printed bound of p < 0.01 would agree with 7.244.

For session duration, rounding of t between 3.535 and 3.545 moves the paired p only between 0.0029 and 0.0030. The printed 0.005 would need about 10 or 11 degrees of freedom. A printed p < 0.005 would agree with the statistic, so a changed operator sign is one possible reading.

Both effects remain significant at the 0.05 level the paper uses. The second recomputed p value is smaller than the printed one. Neither difference changes the direction or the reported significance of a result.

## Falsification Checks & Alternative Explanations

- Degrees of freedom: none are printed for these two tests. The log-rank mismatch holds at every whole number of degrees of freedom. The t-test mismatch holds for the paired, unpaired and Welch readings, which together span 15 to 30.
- Tails: the Methods state two-tailed t-tests, and a one-tailed reading gives 0.0015. The log-rank statistic uses the upper tail.
- Sample size: the text and the figure legend both give 16 mice per condition. The one exclusion the Methods mention belongs to the separate random ratio task.
- Adjustment: no covariate or multiple-comparison correction is stated for either test. Doubling the paired p gives 0.0059, which would print as 0.006.

## Limitations & Scope of Verdict

The verdict covers printed statistics and p values only. The degrees of freedom for the CNO tests are derived from the stated design, as shown above. The raw survival times were not available, so the chi-square itself was not recomputed and the audit cannot say whether the statistic or the p value was misprinted.

Three items stay unsealed for stated reasons. A pooled t rebuilt from the rounded quinpirole means and standard errors is 5.00 to 5.09 against a printed 5.105; no kernel check can test this, and the variance form of the test is not stated. The Kolmogorov-Smirnov Z of 1.13 gives an asymptotic p of 0.152 to 0.159, which is inside the rounding of the printed 0.15. The virus by ratio interactions, F(5,60) = 3.179 and 3.302, agree at the printed degrees of freedom, but no sphericity handling is stated.

This audit makes no statement about the biology or about the paper's overall conclusions.

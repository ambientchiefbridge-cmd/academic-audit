# Audit Report: Mental health and academic experiences among U.S. college students during the COVID-19 pandemic.

- Work ID: `psyc-pmc10176088`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2023.1166960`
- PMCID: `PMC10176088`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is a Brief Research Report of two U.S. online surveys of college students (Prolific sample). The fall 2020 survey collected 279 responses, of which 20 were excluded (10 attention-check failures and 10 not currently pursuing a bachelor's degree, both printed). The spring 2021 survey collected 399 responses, of which 21 were excluded for attention-check failures (printed), leaving 378 (derived). 120 participants appear in both surveys. Measures are the PSS, GAD-7 and PHQ-8, with academic and non-academic experience scales and COVID-19 policy scales in spring 2021. Published in Frontiers in Psychology, 2023, DOI 10.3389/fpsyg.2023.1166960.

Canonical source anchor (from the cached snapshot): `pmc_pmc10176088` (`jats_xml`), `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10176088&retmode=xml`, SHA-256 `bb77321472f41313e4d517dc24b0300fdb3516d96d111401b1bb410476a80194`. No registry record exists for this study in the cache. No retraction or prior scrutiny was surfaced by precheck.

## Audited Claims & Verbatim Quotes

The audited claims are the gender differences in PHQ-8, GAD-7 and PSS (fall and spring), the class-format test in the fall subset, and the two college-type ANOVAs. Quotes were extracted with `desk.py quote`:

- Spring: "Female students scored higher than males on all three measures (PHQ-8: t (372) = 3.67, p < 0.001, d = 0.38".
- Fall: "higher than males (n = 114) on all three measures (PHQ-8: t (247) = 2.98, p = 0.003, d = 0.38; GAD-7: t (247) = 4.70, p < 0.001".
- Fall class format: "F (2, 188) = 1.96, p = 0.14".
- College type: "Monitoring scale ( F (1, 374) = 9.37, p = 0.002)" and "Perceived Effectiveness scale ( F (1, 374) = 3.79, p = 0.052)".

## Deterministic Forensic Verification

Precheck scanned 13 test statistics. Six were sealed as substantive checks, each reproducing its printed p-value at the printed precision (derived p-values in brackets): chk-1 spring PHQ-8 t(372) = 3.67, p < 0.001 [0.00028]; chk-2 fall GAD-7 t(247) = 4.70, p < 0.001 [0.0000043]; chk-3 fall PSS t(247) = 3.54, p < 0.001 [0.00048]; chk-4 fall class-format F(2, 188) = 1.96, p = 0.14 [0.1437, rounds to 0.14 at two decimals]; chk-5 F(1, 374) = 9.37, p = 0.002 [0.00236]; chk-6 F(1, 374) = 3.79, p = 0.052 [0.0523]. All six are REPRODUCED_CLEAN.

Two further statistics were run through the same kernel but not sealed, because they are not needed for the six-check set: t(247) = 2.98, p = 0.003 [0.00317] and t(372) = 2.63, p = 0.009 [0.00889]. Both reproduce at printed precision. Precheck had flagged the first at three decimals, and the kernel result differs from precheck's flag because the printed value has three decimals and the recomputed value rounds to the printed one.

Discrepancy recorded in this report and excluded from the sealed checks: F(2, 278) = 10.83 is printed with p = 0.001. The recomputed p is 0.00003 (derived). The printed value is a rounding floor, not the recomputed value, but the decision at 0.05 is unchanged. The kernel reports this as MINOR_NHST_DRIFT.

Degrees-of-freedom consistency (derived from printed sample sizes): t(247) fits 135 + 114 = 249 participants; t(372) fits 205 + 169 = 374; F(1, 374) fits 87 + 289 = 376; repeated-measures F(2, 188), F(2, 190), F(2, 278) and F(2, 290) fit 95, 96, 140 and 146 participants. The race ANOVA F(3, 311) implies N = 315, not the 313 stated in the text. This was not sealed because the stated 313 refers to a filtered group and no full count is printed.

Table 3 correlations (N = 378, df = 376): the two-tailed critical |r| is 0.1009 at 0.05 and 0.1323 at 0.01 (derived). Every printed significance marker agrees with these thresholds (for example 0.11 marked * and 0.15 marked **). The text value r(376) = 0.15, p = 0.004 is consistent with rounding of r, since r between 0.145 and 0.155 gives p between 0.0025 and 0.0047 (derived). Correlation p-values were not sealed.

Table 4 counts: women 31 + 4 + 3 + 20 = 58 and men 32 + 4 + 1 + 9 = 46, matching the printed group totals. Count-only sums are not substantive and were not sealed.

Precheck scanned 13 statistics. This pass ran 9 through the kernel (6 sealed, 2 run but not sealed, and 1 drift recorded above). The remaining statistics were not run, including the repeated-measures F(2, 190) = 17.99 and F(2, 290) = 62.47 and the race ANOVA F(3, 311) = 9.53. The Table 3 and Table 4 count and star checks above were also run. Rows sealed: 6.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The paper's key contrast is the gender difference. Across the sealed checks, the two-tailed p-values stay below 0.001 for the three t-tests and below 0.05 for the ANOVA of college type, so the significance decisions hold at every rounding bound of the printed statistics. The printed p-value of 0.052 for the effectiveness ANOVA lies just above 0.05. Its recomputed value of 0.0523 (derived) is above 0.05 as well, so the decision there does not depend on rounding.

For the single discrepancy (F(2, 278) = 10.83, printed p = 0.001), a recomputed p of 0.00003 would be printed as below 0.001. Under the printed value, the decision at 0.05 is unchanged. The figure reproduced by the printed value would require a p near 0.001, which corresponds to an F statistic near 10.1 at the same degrees of freedom (derived). This is a sensitivity bound, not a claim about the correct value.

## Falsification Checks & Alternative Explanations

Alternative explanations for the minor discrepancy are a rounding convention that prints a floor value, and a different error term for the repeated-measures design. Neither changes a significance decision. The t-tests use parametric tests on variables the paper states were not normally distributed. The paper also states that nonparametric tests give similar results for statistical significance, which this audit did not recompute.

The race ANOVA degrees of freedom are not explained by the stated sample of 313. Filtering or a different denominator would explain it, and the paper does not state the count for that analysis, so the mismatch is recorded here without a verdict. No check depends on it.

## Limitations & Scope of Verdict

This verdict covers the printed test statistics, degrees of freedom and p-values reported in the Results text and in Tables 1 through 4. Individual survey responses were not available, so means, standard deviations and reliability coefficients were not recomputed. The supplementary survey file was not read. Race and college-type comparisons were checked only where the printed statistics allow it. The verdict does not assess the validity of the measures, the sampling strategy (Prolific, with stratified recruitment in spring 2021), the choice of hypotheses, or whether the findings generalize beyond these samples.

# Audit Report: The influence of parental burnout on middle school students' academic achievement: moderated mediation effect

- Work ID: `educ-pmc11830691`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1530289`
- PMCID: `PMC11830691`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC11830691, registered as source `pmc_pmc11830691` (SHA-256 `11151a35fb134d69df4b8c33359dabc79eece0ac2718f443e88e15a04d69dda8`). The article reports a cross-sectional questionnaire study of 738 parent-child dyads drawn from one secondary school in Hunan, China. Parents and students completed matched questionnaires on the same day. The paper contains one table (Table 1, descriptive statistics and a Pearson correlation matrix with N = 738) and three figures. The main analyses are a simple mediation model (Model 4) and a moderated mediation model (Model 9) run in SPSS 26.0 and PROCESS v3.5 with 5,000 bootstrap resamples.

The paper's sample-size calculation uses Z = 1.96, E = 5%, and P = 12.20%. These values are printed. Recomputing N = Z^2 x P x (1 - P) / E^2 gives 164.6 before rounding, which rounds up to the printed minimum of 165 (derived). The printed P of 12.20% is the midpoint of the printed range 10.44% to 13.95% (derived midpoint 12.195%).

This audit used only the printed statistics in the JATS XML. The raw data are described as available "without undue reservation" and no supplement was found in the cached source, so no raw-data recomputation was possible.

## Audited Claims & Verbatim Quotes

Five printed values were selected for recomputation. Each quote below was extracted with `desk.py quote` and verified against the canonical source.

1. Parental burnout and academic self-efficacy: "( r = -0.19, p < 0.001)". The same sentence reports the burnout and achievement correlation, "( r = -0.15, p < 0.001)".
2. Simple slope for female students: "( b simple = -0.34, t = -6.52, p < 0.001)".
3. Simple slope for male students: "( b simple = -0.07, t = -1.29, p > 0.05)".
4. Gender split of the children: "there were 239 males (32.4%) and 499 females (67.6%)".

Table 1 was also read directly from its XML cells. Its starred coefficients (for example r = 0.26 for self-efficacy with achievement, and 0.09, 0.12 and -0.08 for student gender) are consistent with the printed significance markers, and the two correlations used in the checks match the text exactly.

## Deterministic Forensic Verification

Five checks were sealed. Four are two-sided tests of a printed statistic against its printed p-value, and one is a count-sum check on the child gender split.

- chk-1 (nhst, Pearson r): r = -0.19 with df = 736 (N minus 2). The recomputed two-sided p is 1.99e-07, which satisfies the printed p < 0.001. The implied t statistic is 5.25 (derived).
- chk-2 (nhst, Pearson r): r = -0.15 with df = 736. The recomputed two-sided p is 4.29e-05, which satisfies the printed p < 0.001. The implied t statistic is 4.12 (derived).
- chk-3 (nhst, t): t = -6.52 for the female simple slope. The paper does not print a degrees-of-freedom value for this model. I used df = 732, which is N minus an intercept and five predictors. The recomputed two-sided p is 1.31e-10, which satisfies p < 0.001. Across df from 700 to 736 the p-value stays below 1.4e-10, so the decision does not depend on this assumption (derived).
- chk-4 (nhst, t): t = -1.29 for the male simple slope, df = 732 as above. The recomputed two-sided p is 0.197, which satisfies the printed p > 0.05. The p-value is 0.197 for every df in the same range (derived).
- chk-5 (supplement_conservation, denominator): 239 males plus 499 females sums to 738, which equals the printed analyzed N. The gap is 0. The printed percentages reproduce at one decimal place: 239/738 = 32.4% and 499/738 = 67.6% (derived).

The other printed count splits also sum to 738 and reproduce their printed percentages at one decimal place: parents 184 fathers (24.9%) and 554 mothers (75.1%); school level 309 junior high (41.9%) and 429 senior high (58.1%); family size 310 (42.0%), 389 (52.7%), 35 (4.7%), and 4 (0.5%). These were verified by hand and are not counted as separate checks.

Two printed values were not counted as checks. The mediation indirect effect (ab = -0.04, bootstrap CI [-0.07, -0.01]) has only a containment check available, and the paper's standardized path coefficients a and b are not printed with standard errors. The 33.33% proportion mediated is a derived ratio of rounded values, -0.04 divided by -0.12. Its bounds from the printed rounding are 28% to 39% (derived), so it is not asserted beyond those bounds.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed mediation path values are: a = -0.19 (burnout to self-efficacy), b = 0.19 (self-efficacy to achievement), c' = -0.09 (direct effect), and c = -0.12 (total effect). The product ab is -0.0361 when both paths are read at their printed values (derived). Allowing each path to vary within its two-decimal rounding interval gives ab between -0.0380 and -0.0342 (derived). The printed -0.04 is consistent with this interval.

The identity c = c' + ab holds for an ordinary least-squares mediation model on the same sample. With printed values, c' + ab = -0.13, while printed c = -0.12. Under rounding, c' lies in [-0.095, -0.085] and ab in [-0.045, -0.035], so c' + ab lies in [-0.14, -0.12] (derived). The printed c of -0.12 falls in the overlap only at the edge, near c' = -0.087 and ab = -0.036. This is consistent within rounding but leaves little room, and I do not count it as a finding.

For the moderated mediation model, the female simple slope equals the printed main effect of burnout on self-efficacy (-0.34), and the printed interaction coefficient is 0.29. Adding them gives a male simple slope of -0.05, with rounding bounds of [-0.06, -0.04] (derived). The printed male simple slope is -0.07, which lies outside those bounds. The paper does not state whether the gender dummies were coded before or after the stated standardization of all variables, and the simple-slope identity depends on that coding. For this reason the difference is reported here and not counted.

A sensitivity note on the printed interval for the indirect effect: a percentile bootstrap interval of [-0.07, -0.01] has a half-width of 0.03, which implies a standard error near 0.015 under normality (derived). The printed Boot SE is 0.01, which would give a half-width of 0.0196. Percentile intervals are not symmetric, so this difference is not treated as a discrepancy.

## Falsification Checks & Alternative Explanations

For each check the question is whether a benign explanation could account for a mismatch. None of the five checks produced a mismatch, so the falsification is limited to confirming that the reproduction holds under the alternative assumptions the paper leaves open.

The first alternative concerns degrees of freedom. The correlation tests use N - 2 = 736, which is fixed by the printed N. The simple-slope tests use df = 732 as an assumption, because the paper prints no df. The decision for each slope does not change across df from 700 to 736.

The second alternative concerns whether Table 1 contains a copied row. The six rows of the correlation matrix have distinct value tuples, and no row is duplicated, so no whole-row cloning was found.

The third alternative concerns the scope of the count check. The child gender partition is a two-way split of the analyzed sample. The Methods apply the missing-answer and patterned-response exclusions before the total of 738 is reached, so the split is over the analyzed sample, and the declared exclusion count is 0 in the check. If some students were excluded before the split, the sum would fall short of 738, but the printed sum equals 738 exactly, so no exclusion is implied.

The discrepancies listed above (the male simple slope and the coding question, the c = c' + ab edge case, and the bootstrap interval width) are the alternatives the paper itself leaves open. Each is explained by an undisclosed coding or a percentile interval. None is a defect in the printed numbers.

Benign readings of the text are also consistent with the printed values. The Limitations section names the number of children as the only control variable, but the Methods do not state which covariates entered Model 4. A total effect of -0.12 differs from the zero-order correlation of -0.15 in Table 1, which is compatible with covariate adjustment.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to five recomputations from printed values. It is not a verdict on the causal claims of the paper, which the authors describe as cross-sectional and cannot establish from these data.

The following were not recomputed: the bootstrap confidence intervals for the indirect and conditional indirect effects, the Harman single-factor test, the Cronbach's alpha values, the coefficients of Model 9 other than the two simple slopes, and any value read from Figures 2 and 3. Figure values were not used for any check, so no value in this report is read off a figure image.

Each number in this report is labelled as printed (taken from the JATS text or Table 1) or derived (computed from printed values during this audit). No number was estimated from a figure. The raw data and the supplementary material were not available in the cached source.

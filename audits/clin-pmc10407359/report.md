# Audit Report: Efficacy of single-dose oral secnidazole for the treatment of trichomoniasis in women co-infected with trichomoniasis and bacterial vaginosis: a post hoc subgroup analysis of phase 3 clinical trial data.

- Work ID: `clin-pmc10407359`
- Track: `clinical-trials`
- DOI: `10.1136/bmjopen-2023-072071`
- PMCID: `PMC10407359`
- Journal: BMJ open

## Target Work & Canonical Source Anchors

The target is a 2023 post hoc subgroup analysis in BMJ open of a randomised, double-blind, placebo-controlled, delayed-treatment phase 3 trial of single-dose oral secnidazole 2 g for trichomoniasis in women. The subgroup is women with Trichomonas vaginalis who were also co-infected with bacterial vaginosis (BV) at baseline. The article reports a modified intent-to-treat (mITT) population of 131 women (64 secnidazole, 67 placebo) and a per-protocol (PP) population of 119 women (59 secnidazole, 60 placebo). BV is analysed under two definitions: at least three of four Amsel criteria, and all four Amsel criteria.

The canonical sources are the PMC JATS full text (`pmc_pmc10407359`, SHA-256 `d34f72192047bd9445725eff908101dc7dd1bd81c455cb726710cc53bf555c77`) and the ClinicalTrials.gov record NCT03935217 (`ctgov_nct03935217`, SHA-256 `5ee1f1004e681d7b8fb8a6f4b662618af060422678ace1bcd68bbfe1709baae7`). Every number checked below is printed in the article's Results text or in Table 1, or is derived from those printed numbers as stated. Figure 1 is a participant flow chart, and no value was read from its image. The ClinicalTrials.gov record is cached in the snapshot, but no check in this bundle depends on it.

## Audited Claims & Verbatim Quotes

Four claims were audited, one for each row of Table 1 that reports a cure proportion with its arm counts. The mITT rows read, in the article's Table 1: "based on ≥3 Amsel’s criteria 97.7 (42/43) 0 (0/36) <0.001 BV based on four Amsel’s criteria 95.2 (20/21) 0 (0/17) <0.001". The per-protocol rows read: "based on ≥3 Amsel’s criteria 97.6 (40/41) 0 (0/33) <0.001 BV based on four Amsel’s criteria 95.2 (20/21) 0 (0/15) <0.001".

The Results text gives the subgroup sizes that these rows must add to: "a total of 79 women had BV based on ≥3 Amsel’s criteria (secnidazole, n=43; placebo, n=36) and 38 had BV based on four Amsel’s criteria (secnidazole, n=21; placebo, n=17)". For the PP population it states "74 women had BV based on ≥3 Amsel’s criteria (secnidazole, n=41; placebo, n=33) and 36 had BV based on four Amsel’s criteria (secnidazole, n=21; placebo, n=15)".

The Results text also prints confidence intervals for each cell, for example "cure rates for trichomoniasis were 97.7% (95% CI: 87.7%, 99.9%) in the secnidazole group and 0% (95% CI: 0.0%, 10.58%) in the placebo group". That placebo upper bound is discussed in the counterfactual section.

## Deterministic Forensic Verification

Four `contingency` checks were run, one per Table 1 row. Each check builds the two-arm by cured or not-cured table from the printed counts and tests three things: the row totals equal the printed arm sizes, the stated subject total equals the sum of the two arms, and each printed percentage reproduces from its count and denominator at one decimal.

- chk-1, mITT, BV by three or more criteria: 42/43 = 97.674%, printed 97.7. 0/36 = 0.0%, printed 0. Arm sizes 43 + 36 = 79, matching the Results text. Unadjusted Fisher exact p = 9.3 x 10^-22 and chi-square p = 4.5 x 10^-18; the printed bound p < 0.001 is consistent.
- chk-2, PP, BV by three or more criteria: 40/41 = 97.561%, printed 97.6. 0/33 = 0.0%, printed 0. Arm sizes 41 + 33 = 74. Fisher exact p = 3.0 x 10^-20 and chi-square p = 5.7 x 10^-17.
- chk-3, mITT, BV by four criteria: 20/21 = 95.238%, printed 95.2. 0/17 = 0.0%, printed 0. Arm sizes 21 + 17 = 38. Fisher exact p = 6.3 x 10^-10 and chi-square p = 5.0 x 10^-9.
- chk-4, PP, BV by four criteria: 20/21 = 95.238%, printed 95.2. 0/15 = 0.0%, printed 0. Arm sizes 21 + 15 = 36. Fisher exact p = 2.9 x 10^-9 and chi-square p = 1.4 x 10^-8.

The population totals in the Results text were also reconciled by hand. 79/131 = 60.31%, printed 60.3. 74/119 = 62.18%, printed 62.2. 43/64 = 67.19%, printed 67.2 (the Discussion's secnidazole co-infection share). 36/67 = 53.73%, printed 53.7 (the placebo share). These four were computed by me and are not counted as checks.

Printed values are the counts, percentages, arm sizes and p-value bounds quoted above. Derived values are the exact percentages, the Fisher and chi-square p-values, and the exact 95% Clopper-Pearson intervals in the next section. The Figure 1 flow chart was not used for any value.

Rounding bounds: a percentage printed to one decimal accepts exact values within half a unit of the printed figure. For 97.7 that band is [97.65, 97.75), and 42/43 = 97.674 lies inside it, 0.024 above the lower edge. The largest gap between any derived and printed Table 1 percentage is 0.039 points (97.561 against 97.6), which is inside the 0.10-point band.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram follows the reconciliation path for the mITT BV subgroup. The 131 randomised mITT women give 79 women with BV by three or more criteria, split 43 secnidazole and 36 placebo, and the cure counts for each arm sit at the right. The four-criteria branch gives 38 women, split 21 and 17.

One printed value does not reproduce under the stated denominator. The Results text gives the placebo cell of the mITT, three-or-more-criteria subgroup as 0% (95% CI: 0.0%, 10.58%). With 0 of 36 cured, the exact 95% Clopper-Pearson upper bound is 9.74%. The printed 10.58% equals the exact upper bound for 0 of 33 (10.576%), and 33 is the placebo count of the per-protocol, three-or-more-criteria subgroup. Under the 33 denominator the printed bound reproduces. The mismatch therefore disappears under another denominator that the paper prints elsewhere. It is recorded as a discrepancy and is not counted as a finding.

Sensitivity to the tolerance rule: a row would flag only when the derived and printed values differ by more than two half-units. For a two-decimal bound the half-unit is 0.005, so the threshold is 0.01 percentage points. The gap between 9.74 and 10.58 is 0.84 points under the 36 denominator, so that row would exceed the threshold; the gap between 10.576 and 10.58 under the 33 denominator is 0.004 points, below it. For the one-decimal Table 1 percentages the threshold is 0.10 points, and no printed percentage exceeds it.

Other values that would reproduce the printed figures: for 43 women the only integer count that prints as 97.7% is 42, since 41/43 is 95.3% and 43/43 is 100%. For 41 women the only integer count that prints as 97.6% is 40. The printed lower bounds of the three-or-more-criteria cells match the exact values: 87.7% for 42 of 43 (exact 87.71%) and 87.1% for 40 of 41 (exact 87.14%).

Other Results intervals were also recomputed as exact Clopper-Pearson intervals. For 20 of 21 the interval is 76.18% to 99.88%, printed as 76.2% to 99.9%. For 0 of 17 the upper bound is 19.51%, printed 19.5%. For 0 of 15 the upper bound is 21.80%, printed 21.8%. For 0 of 33 the upper bound is 10.58%, printed 10.6% in the per-protocol text. These all match.

## Falsification Checks & Alternative Explanations

Each check cites the article's Methods sentence on the test: "the between-treatment-group difference in the primary endpoint was compared post hoc using a two-sided Cochran-Mantel-Haenszel test adjusted for clinical symptoms (present/absent) of trichomoniasis at baseline." The adjusted test was not recomputed, because the article does not print counts stratified by baseline symptoms. The unadjusted Fisher and chi-square tests were used as the reference. Each printed bound of p < 0.001 is consistent with both unadjusted tests. The adjusted result is therefore not checked against the printed bounds.

Alternative explanations considered:

1. Whole-row duplication. The two four-criteria rows share the secnidazole cell 20/21. The placebo cells differ (0/17 in the mITT, 0/15 in the PP), and so do the denominators. No whole row, test statistic included, is repeated, so no cloned-tuple finding is made.
2. Population mismatch in the four-criteria rows. The secnidazole arm is 21 in both populations, while the placebo arm falls from 17 to 15. The Methods state that the PP population drops participants who did not receive their assigned medication or lacked a test-of-cure visit. Dropping placebo participants alone in this subgroup is consistent with that definition, so the pattern is not treated as a mismatch.
3. Typographical error in a single cell. The discrepancy above is a confidence bound, not a count, and it is matched exactly by a neighbouring denominator. It is therefore reported only as a discrepancy and not counted.

## Limitations & Scope of Verdict

The verdict covers four Table 1 two-by-two tables, the subgroup sizes printed in the Results text, and the population totals in the Results and Discussion. Four substantive checks reproduced, which meets the threshold for REPRODUCED_CLEAN. One printed placebo confidence bound did not reproduce under its stated denominator and is recorded as a discrepancy only.

The verdict does not cover the adjusted Cochran-Mantel-Haenszel test, because the baseline-symptom strata are not printed. It does not cover the parent trial's primary results beyond the percentages and intervals the article prints, and the parent-trial cell counts behind those percentages are derived, not printed. The article states that patient-level data are available on written request, so no patient-level data were examined. The supplementary material linked from the PMC record was not read. The ClinicalTrials.gov record was cached but not used in any check.

The verdict concerns only the internal arithmetic of the printed numbers. It does not assess the design of the post hoc analysis, the trial's conduct, or the clinical interpretation of the cure rates.

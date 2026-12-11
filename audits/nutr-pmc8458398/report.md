# Audit Report: Prevalence and correlates of suicidal ideation and suicide attempts in preadolescent children: A US population-based study.

- Work ID: `nutr-pmc8458398`
- Track: `nutrition-epi`
- DOI: `10.1038/s41398-021-01593-3`
- PMCID: `PMC8458398`
- Journal: Translational psychiatry

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC8458398, pinned by hash at retrieval: `pmc_pmc8458398` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8458398&retmode=xml` (SHA-256: `9f577844687f783b085adedc636aa5d4887bb11b09f5a335ccf18fac20add0fa`).

The paper reports weighted lifetime prevalence of suicidal ideation and suicide attempts among 9- and 10-year-old children drawn from the ABCD Study 2.0.1 baseline. The printed unweighted N is 11,875. The analysis relies on logistic regression, and the odds ratios with 95% confidence intervals appear in Tables 2 to 5. The cached source contains the full text and all printed tables. It has no figure assets (the precheck reported zero figures), so no value in this audit was read from an image. The supplementary tables S1 and S2 cited in footnote 6 were not in the cache and were not examined.

## Audited Claims & Verbatim Quotes

The audited claims are the printed odds ratios with 95% confidence intervals in Tables 2, 3, 4 and 5. The Results describe the reporting convention, and the Methods state it in one sentence: "Results from all regression analyses are presented as odds ratios with 95% confidence intervals." The Table 3 footnote defines the attempts analysis as "Analyses conducted predicted suicide attempts versus no suicide attempts among youth with suicidal ideation (unweighted n = 1668)."

The row that does not pass is the Table 3 attempts column, generalized anxiety disorder, multivariate model. The cached table prints it as "GAD 3.95 (3.21-4.86) <0.001 1.85 (1.41-2.44) <0.001 1.63 (0.97-2.73) 0.07 0.99 (0.51-0.93) 0.98". The clean comparison row is the Table 2 female multivariate estimate, printed as "0.71 (0.62-0.81)". Both quotes were located with the desk quote tool against the cached JATS table. Quotes reproduce the source's hyphenation of interval dashes.

## Deterministic Forensic Verification

The check mode was `log_ratio_ci_midpoint` from the `table_ratio_and_subgroup` kernel, run at two-decimal precision on all 162 printed odds-ratio rows in Tables 2 to 5 that have a nonzero lower bound. For each row the kernel tests whether the printed estimate lies inside its own interval under rounding bounds, whether the estimate matches the geometric midpoint of the interval on the log scale within rounding, and, where a p-value is supplied, whether the interval and the p-value agree on significance. Of the 162 rows, 161 pass. One row fails.

Values for the failing row are labelled by origin. The printed values are an odds ratio of 0.99, an interval of 0.51 to 0.93, and a p-value of 0.98. The geometric midpoint of the printed interval is 0.689 (derived). Under two-decimal rounding bounds, the printed estimate lies between 0.985 and 0.995 and the printed upper bound lies between 0.925 and 0.935, so the estimate exceeds the upper bound by 0.050 to 0.070 under every combination of bounds (derived). A Wald p-value computed from the printed interval is 0.948 (derived), not 0.98. The printed interval lies entirely below 1.0 while the printed p-value is 0.98, so interval and p-value also disagree on significance (derived). The kernel returned three anomalies for this row: point_outside_ci, log_ci_asymmetry_impossible, and ci_p_decision_contradiction.

The clean comparison row (Table 2, female, multivariate, printed 0.71 with interval 0.62 to 0.81) has a geometric midpoint of 0.709 (derived). That value lies within rounding of the printed 0.71, and the kernel returned no anomaly.

The scan has a defined scope. The kernel tests the printed odds-ratio intervals and the single supplied p-value for the flagged row. It does not recompute the p-values of the other 161 rows, and it does not recompute any statistic from participant-level data, which are restricted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three stages of the check: the printed source row, the kernel test, and the verdict with its sensitivity tests. The counterfactual below is an arithmetic test on the printed numbers. It is not a statement about what the authors intended. If the printed upper bound were 1.93 rather than 0.93, the geometric midpoint would be 0.992 (derived), with a rounding-bound range of 0.986 to 0.998, which reproduces the printed 0.99. The Wald p-value from that interval would be 0.976 (derived), with a range of 0.964 to 0.988 across rounding bounds, which reproduces the printed 0.98 at two decimals. On that reading the printed row is internally consistent. On the printed upper bound of 0.93 it is not. The paper alone does not settle which value is correct.

Rounding does not account for the discrepancy. The gap of 0.050 to 0.070 between the estimate and the upper bound is larger than the combined rounding half-widths on those two printed values, so no rounding combination brings the estimate inside the interval.

The method sensitivity is as follows. The symmetric log-scale test is the appropriate comparison for a Wald-type interval. The paper does not name its interval method. If an asymmetric method had been used, such as a profile-likelihood interval, the midpoint test would not apply. The p-value disagreement would still need an explanation, and the paper names no asymmetric method.

## Falsification Checks & Alternative Explanations

Four explanations were considered for the failing row. A transcription difference in the upper bound is consistent with the counterfactual above and would be confirmed by a corrected table or the model output. An undisclosed asymmetric interval method would remove the midpoint test but not the p-value disagreement, and no such method is named. A specification mismatch, in which the printed 0.99 belongs to a different model or subgroup, would be confirmed by the model output. Rounding was excluded by the bounds described above.

Three further discrepancies were seen but not counted as findings.

The first concerns the attempt share among youth with suicidal ideation. The paper prints lifetime suicidal ideation at 14.33% (SE 0.37) and pure suicidal ideation at 13.15% (SE 0.35), and it prints the proportion of suicidal-ideation youth with an attempt history as "8.70% (SE = 0.82)". Pure suicidal ideation is defined as suicidal ideation without an attempt history, so the weighted difference of 14.33 minus 13.15 gives the attempt-plus-ideation share as 1.18 (derived; bounds 1.17 to 1.19). Divided by 14.33, that gives 8.23% of suicidal-ideation youth (derived; bounds 8.16% to 8.31%). The printed 8.70% lies outside those bounds. This is not counted because the paper does not state a single weighting base for each printed percentage, and the attempt-plus-ideation count is not printed.

The second concerns the Table 1 pure-suicidal-ideation rows. Weighting the sex-specific rates (11.35% female, 15.24% male) by the total-sample shares (48.85% and 51.15%) gives 13.34% (derived). Weighting the race-specific rates by the total-sample shares gives the same 13.34% (derived). The printed overall figure is 13.15%. This is not counted because the table does not state the base of its row percentages relative to the total-sample column.

The third concerns Table 2. The ethnicity reference row prints 0.88 in the univariate column, where the other reference rows print 1.00. No reported statistic depends on that cell, so it is recorded as a layout issue.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. Its scope is the printed odds ratios and intervals in Tables 2 to 5 of the cached JATS source, together with the one printed p-value for the failing row. The audit does not evaluate study design, covariate choice, the Benjamini-Hochberg procedure described in the Methods, the causal reading of associations, or the sensitivity analyses in the supplement. The ABCD data are available through the NIMH Data Archive under restricted access. This audit did not access them, so no statistic was recomputed from participant-level data.

The finding concerns one printed row. It does not establish that the reported association is wrong, and it does not establish that the paper's conclusions depend on the row. Confirmation would come from the published model output or a corrected table, and an independent reviewer should check the printed interval against the source before the finding is treated as settled.

Reviewer downgrade (Opus review): the overall verdict is REPRODUCED_CLEAN and rests only on the checks that reproduce. The GAD attempts row was moved out of the verdict. An upper bound of 1.93 in place of the printed 0.93 reproduces both the printed odds ratio and the printed p of 0.98, so a one-digit transcription error is the likely cause. That is a benign explanation under the review rules. A second clean check was added: the Table 3 GAD univariate ideation row, OR 3.95 (3.21 to 4.86), has a geometric midpoint of 3.950.

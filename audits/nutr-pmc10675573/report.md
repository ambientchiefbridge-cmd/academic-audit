# Audit Report: Adverse Childhood Experiences and Electronic Cigarette Use among U.S. Young Adults.

- Work ID: `nutr-pmc10675573`
- Track: `nutrition-epi`
- DOI: `10.3390/toxics11110907`
- PMCID: `PMC10675573`
- Journal: Toxics (2023)

## Target Work & Canonical Source Anchors

The target is a 2023 secondary analysis of 2021 Behavioral Risk Factor Surveillance System data for 2,537 U.S. young adults aged 18 to 24 years. The canonical source is the PMC JATS XML record (`pmc_pmc10675573`, `jats_xml`), bound by SHA-256 `21c2f0d68c496265652f1593e083e1b8799f2330e69847215b62df00bcb2fc76`. The paper prints four tables. Table 1 compares characteristics by current e-cigarette use (502 current users, 2,035 non-users). Table 2 compares characteristics by cumulative ACE score. Table 3 gives unadjusted and adjusted odds ratios for cumulative ACEs. Table 4 gives odds ratios for nine individual ACE types. The table notes state that counts are unweighted and percentages are weighted.

## Audited Claims & Verbatim Quotes

The audited claims are the 36 printed odds ratios with 95% confidence intervals and p-values in Tables 3 and 4, and the unweighted counts in Tables 1, 2 and 4. The methods state: "We used the BRFSS-provided sampling weights". The analysis was run in SPSS Complex Samples, so the odds ratios are design-weighted estimates. The weights are not printed in the paper.

## Deterministic Forensic Verification

Six substantive checks were run and sealed. Each is a log-scale midpoint check on a printed odds ratio, with the printed p-value as the decision check. They cover the unadjusted and adjusted odds ratios for four or more ACEs (3.69 and 2.73), the adjusted odds ratio for three ACEs (2.20), the adjusted odds ratio for one ACE (1.25), the unadjusted odds ratio for emotional abuse (2.14), and the adjusted odds ratio for sexual abuse (1.59, p = 0.049).

Across all 36 printed odds ratios, the geometric midpoint of the two printed bounds lies within 0.0085 of the printed value. For each of the six sealed rows, the midpoint range that results from allowing each bound to move by 0.005 overlaps the printed value's rounding interval. For 2.14, 2.73, 2.20 and 3.69, the printed value lies inside the range. For 1.25 and 1.59 the overlap is narrow, at about 1.2379 to 1.2496 and 1.5930 to 1.6041 respectively.

Table 1 counts. All five splits sum to 2,537 overall, 2,035 non-users and 502 users. The printed percentages are weighted and do not reproduce from the counts, so no conservation check was counted from them.

Table 2 counts. Sex, race, income and tobacco rows sum to the group totals of 602, 543, 378, 228 and 786 in every ACE group. The education rows sum correctly in the first four groups. In the group with four or more ACEs, the education rows sum to 732 against the printed column total of 786. This row is treated under the single-count rule in the next section.

Table 4 counts. The Yes and No counts for each of the nine ACE types sum to 502.

Rows that miss or sit near a threshold, reported as discrepancies and not counted:

- Table 2, education, four or more ACEs. The printed counts 413 (52.4%), 217 (34.6%) and 102 (13.0%) sum to 732, not 786. The printed weighted percentages sum to 100.0. The count implied by the column total and the two other cells is 271 (786 minus 413 minus 102), and 271 is 34.5% of 786. The printed 217 and the implied 271 differ by a transposition of digits. Under the single-count rule the implied count of 271 is stated, and the miss is not counted.
- Table 3, adjusted odds ratio 0.71 (0.44 to 1.13) for the non-Hispanic other or multiracial category, p = 0.145. The rounding range of the interval gives a p-value of about 0.148 to 0.161. The printed p-value lies just outside that range. The significance decision at 0.05 is unchanged, so the row is not counted.
- Table 4, adjusted odds ratio 1.59 (1.01 to 2.53) for sexual abuse, p = 0.049. This row sits at the 0.05 boundary. The recomputed p-value from the interval is 0.0477, with a rounding range of 0.0461 to 0.0494. It is sealed as check chk-4 because the printed decision is reproduced.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the relation used in the six sealed checks. A Wald interval for an odds ratio is symmetric on the log scale, so the geometric mean of the bounds equals the point estimate, and the two-sided p-value follows from the interval width. Rounding each printed bound to two decimals allows the midpoint to move by up to about 0.01, which is the basis of the ranges above.

The odds ratios cannot be recomputed from the printed unweighted counts. For example, the crude odds ratio for four or more ACEs versus none from the Table 2 counts is (235 / 551) / (67 / 535) = 3.41, while the printed unadjusted odds ratio is 3.69. The difference is consistent with the survey weights, which are not printed. The 271 count implied for the education cell is the value that reproduces the column total with the two other cells. The weighted percentages do not independently fix that count.

Values in this report are classed as printed, derived or read from a figure. The odds ratios, intervals, p-values and counts are printed. The midpoints, rounding ranges, recomputed p-values, crude odds ratio and implied count of 271 are derived. No figure was used.

## Falsification Checks & Alternative Explanations

The six sealed checks passed under the rounding allowance above. No alternative scheme was needed to clear them. For the unweighted-count rows, an alternative denominator would not change the printed counts, since the counts are direct tallies.

For the education cell, the benign alternatives are a count transcription error, a missing category in the printed row, or a column total that differs from the row sum. The table prints no unspecified education category, and the printed percentages sum to 100.0, which points to the counts rather than to a missing category. The discrepancy is therefore reported with its implied count and is not counted.

For the crude-versus-adjusted difference, the survey weights and covariate adjustment are the expected explanation. This is not counted because the weights are not printed.

For the adjusted odds ratio near p = 0.145, the printed p-value and the interval-based range differ by about 0.003 at the edge of the range. The significance decision is unchanged, so this is not counted.

## Limitations & Scope of Verdict

The verdict covers only the printed tables, the abstract and the methods sentence in the JATS XML. The survey weights, design variables and model specification are not printed. The weighted percentages and odds ratios could therefore be tested only for interval midpoint and p-value consistency, not recomputed from counts. The abstract values were not tested separately. Precheck listed no supplement, and no figure was used. The study is cross-sectional, and the verdict makes no claim about causation or about the clinical question.

The REPRODUCED_CLEAN verdict rests on six substantive checks, each a printed odds ratio from Table 3 or Table 4 with its printed p-value decision. The discrepancies listed above are reported with their computed values and were not counted under the single-count and near-threshold rules.

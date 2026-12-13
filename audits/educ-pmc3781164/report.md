# Audit Report: Adolescent health and high school dropout: a prospective cohort study of Norwegian adolescents (the Young-HUNT)

- Work ID: `educ-pmc3781164`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0074954`
- PMCID: `PMC3781164`
- Journal: PloS one (2013)

## Target Work & Canonical Source Anchors

The target is a population-based cohort analysis of 8,873 adolescents from the Young-HUNT 1 survey (1995 to 1997) linked to the Norwegian National Education Database, with a sibling fixed-effect secondary analysis of 698 siblings discordant on high school completion. The only canonical source pinned for this bundle is the PMC JATS full text, `pmc_pmc3781164` (`jats_xml`), with SHA-256 `648a13e1d53ba15db346daf6d0716c5986c949063563c2243bcbd29d96bdb29e` as recorded in `source_snapshot.json`. The four table images on the S3 manifest were not used, because the same tables are present as structured XML.

The printed cohort counts are consistent with one another. The methods state that 8,949 adolescents completed the questionnaire and that 76 were then excluded. The listed exclusion sub-counts (8, 4, 4, 30, and 30) sum to 76, and 8,949 - 76 = 8,873, which matches the Table 1 observation count for the total cohort. The Methods section also gives the population as 8,950, which differs from the 8,949 completers by one and is noted below but not counted.

## Audited Claims & Verbatim Quotes

The paper's headline quantitative claims are the adjusted risk differences in Table 3 (for example, "11.7 (6.3 to 17.0)" for obesity), the odds ratios in Table 2, the family-level intraclass correlation in Table 4, and the cohort composition in Table 1. The methods anchor used for the odds-ratio checks is: "Point estimates obtained from logistic regression analyses are presented as odds ratios (OR) and risk differences (RD) with 95% confidence intervals (CI)." The methods anchor used for the percentage checks is the Table 1 footnote: "Figures are numbers (percentages), unless stated otherwise."

The Table 2 entries checked are "2.20 (1.64 to 2.95)" (adjusted obesity), "4.18 (1.11 to 15.7)" (within-family obesity), "1.42 (1.25 to 1.62)" (adjusted somatic symptoms), and "2.13 (1.88 to 2.43)" (crude concentration difficulties). The Table 1 entries checked are "1488 (17)" (high school dropout in the total cohort) and "4463 (50)" (male participants in the total cohort).

## Deterministic Forensic Verification

Four odds-ratio checks were run with the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode, using two decimals and a 0.95 confidence level. Each check tests whether the printed odds ratio is the geometric midpoint of the printed interval within its rounding bounds. The kernel returned `REPRODUCED_CLEAN` for all four. My own recomputation of the geometric midpoints agrees: 2.20 gives 2.1995 (printed 2.20); 4.18 gives 4.1746 (printed 4.18; the derived value lies 0.0004 below the lower rounding bound of 4.175, a miss far below the 0.2 threshold, and the kernel's interval-overlap test reports it as consistent); 1.42 gives 1.4230 (printed 1.42); and 2.13 gives 2.1374 (printed 2.13).

Two percentage checks were run with the `contingency` kernel in percentage mode. The kernel compares count / denominator, rounded to the printed decimal place, with the printed value. The derived values are 1488 / 8873 = 16.77 %, printed 17 %, and 4463 / 8873 = 50.30 %, printed 50 %. Both returned `REPRODUCED_CLEAN`.

Additional arithmetic was derived by hand and found consistent. The Table 3 risk-difference intervals are symmetric on the linear scale around their printed estimates within 0.05, for example 3.6 (1.7 to 5.5) and 14.1 (8.4 to 19.7). The family-level intraclass correlation in Table 4 (41.8 %) is the figure cited in the text as "0.42", and the printed median odds ratios in Table 4 are the ones quoted in the text. The text gives dropout rates of 20 % for boys and 14 % for girls. With male participants at 50.3 % of the cohort (4,463 / 8,873, Table 1), the weighted average is 16.97 %, which matches the printed overall rate of 17 %.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram is the path from a printed estimate and its printed interval to a symmetry test on the log scale. The counterfactual is whether a different printed estimate, within its rounding bound, would have produced an interval with a different geometric midpoint. For the within-family obesity estimate, the interval 1.11 to 15.7 is very wide, and its log-scale half-width is 0.676. Because the interval is wide, across the printed rounding intervals of both bounds (1.105 to 1.115 for the lower bound and 15.65 to 15.75 for the upper bound), the geometric midpoint ranges from 4.159 to 4.191, which contains the printed 4.18, so the symmetry test is stable under the printed precision.

For the percentage checks the sensitivity is the rounding bound. The 1488 / 8873 value (16.77 %) sits well inside the printed rounding interval of 16.5 to 17.5. The 4463 / 8873 value (50.30 %) sits inside the printed interval 49.5 to 50.5. Neither check depends on an alternative denominator, because the printed observation count of 8,873 is used directly.

## Falsification Checks & Alternative Explanations

The `REPRODUCED_CLEAN` verdicts for the two kernel families require a methods quote, which is given above for each check. The odds-ratio checks used the printed ratio and interval only; they do not test whether the interval is correct for the model, only whether it is arithmetically symmetric on the log scale. The percentage checks confirm only that the printed percentages match the printed counts and the printed cohort size.

Several printed percentages in Table 1 do not reproduce from their own printed counts and the printed denominators. These cells are reported below and were not counted as defects. Each is a single cell whose printed percentage conflicts with its own printed count and the printed observation count of its column. No other cell or sentence in the paper supplies a different count for the same cell, and no alternative plausible denominator explains the mismatch. Under the audit rules a single-cell typo that the printed column count contradicts is not a finding, so these cells were left out of the checks.

The alternative explanation that the printed percentages use a different denominator (for example, the number of participants with complete data) was tested for the affected cells. The missing-data rows in Table 1 are small (0 to 7 participants), and they do not reproduce the printed values for the affected cells. For the sibling column, 1,118 / 3,253 = 34.4 % and 1,118 / 3,256 = 34.3 %, while the printed value is 35 %. For the discordant column, 160 / 698 = 22.9 % against a printed 22 %, and reproducing 22 % for 160 participants would require a denominator of 712 to 744, which exceeds the 698 siblings in the column.

## Limitations & Scope of Verdict

The verdict covers six arithmetic checks: four odds-ratio intervals and two cohort percentages. It does not verify the regression models, the adjusted estimates beyond their interval symmetry, the risk-difference derivations, the multilevel intraclass correlation, or the sibling fixed-effect estimates, because the paper does not print the model specifications, the raw data, or the test statistics. No individual participant data were available.

The Table 4 relation between the intraclass correlation and the median odds ratio was tested by hand. Using the latent-threshold variance formula, an intraclass correlation of 41.8 % gives a median odds ratio of about 4.33, while the printed value is 4.30. The same formula gives 3.70 against the printed 3.68 and 3.00 against the printed 2.98. The gap is 0.02 to 0.03 on the odds-ratio scale, which is below the 0.2 threshold the audit rules set for non-counted discrepancies, and the paper's exact variance formula is not printed, so it was not counted.

## Discrepancies Noted But Not Counted

- Table 1, Male, siblings with different outcome: printed "330 (53)". With the printed column observation count of 698, 330 / 698 = 47.3 %, and 370 / 698 = 53.0 %. Reproducing 53 % with 330 participants would require a denominator of 617 to 628, which the printed 698 does not allow. The count and the percentage conflict within the cell. Treated as a single-cell typo and not counted.
- Table 1, Individual health factors, somatic disease (1 or more), siblings with different outcome: printed "160 (22)". 160 / 698 = 22.9 %. Treated as a single-cell typo and not counted.
- Table 1, somatic symptoms (2 or more), all siblings: printed "1118 (35)". 1,118 / 3,253 = 34.4 %. Treated as a single-cell typo and not counted.
- Table 1, family living situation (traditional family), total cohort: printed "6418 (74)". 6,418 / 8,871 = 72.3 %. Treated as a single-cell typo and not counted. The sibling and discordant cells in the same row (76 % and 64 %) are not affected.
- Table 1, maternal intermediate education, total cohort: printed "4404 (49.5)". 4,404 / 8,873 = 49.6 %, a miss of 0.13 points, below the 0.2 threshold. Not counted.
- Table 1, maternal primary education, all siblings: printed "835 (25.5)". 835 / 3,256 = 25.6 %, a miss of 0.14 points. Not counted.
- Methods state 8,950 participants, while the participants section states 8,949 completed the questionnaire. The one-person difference is within a rounding or counting convention and was not counted.
- Table 4 median odds ratios differ from the latent-threshold relation to the printed intraclass correlations by 0.02 to 0.03, as described above. Not counted.
- The text reports 20 % dropout among boys and 14 % among girls. Weighting these equally gives 17 %, consistent with the printed overall rate. This is a consistency check, not a discrepancy.

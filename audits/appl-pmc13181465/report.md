# Audit Report: Effect of hemoglobin A1c levels on 30-day complications after elective anterior cervical discectomy and fusion: a retrospective cohort study.

- Work ID: `appl-pmc13181465`
- Track: `applied-econ`
- DOI: `10.21037/jss-25-153`
- PMCID: `PMC13181465`
- Journal: Journal of spine surgery (Hong Kong)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record, retrieved as `pmc_pmc13181465` (`jats_xml`) from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13181465&retmode=xml` (SHA-256: `2e0afdf5157d5a7c860e4ed6a356a6e1ae2e672af92c53ab1cfa5c4c2a703798`).

The study is a retrospective cohort of adults aged 18 years or older who underwent elective anterior cervical discectomy and fusion from 2021 to 2023 with recorded HbA1c values in a national surgical registry; the acknowledgments name ACS NSQIP as the data source. Patients are grouped into five HbA1c categories. The printed group sizes are 4,520 (below 5.7 percent), 3,218 (5.7 to 6.49 percent), 1,558 (6.5 to 7.49 percent), 723 (7.5 to 8.49 percent), and 489 (8.5 percent or above). Their sum, 10,508, is derived in this audit and is not printed as a total. The outcomes are 30-day complications, analyzed unadjusted in Table 2 and by multivariable logistic regression in Table 3. The precheck reports four supplements; none was examined in this audit.

Values in this report are labeled three ways. Printed values are copied from the article's tables or text. Derived values were computed in this audit from printed values. No values were read from figure images, and the figures were not used.

## Audited Claims & Verbatim Quotes

Table 1 prints the sex counts and integer percentages by HbA1c group. The verbatim row reads: "Female 2,382 [53] 1,606 [50] 678 [44] 296 [41] 198 [40] Male 2,138 [47] 1,612 [50] 880 [56] 427 [59] 291 [60]". The column order is the five HbA1c groups above.

Table 2 prints unadjusted 30-day complication counts and percentages. The verbatim row for any complication reads: "Any complication 187 [4.1] 142 [4.4] 69 [4.4] 45 [6.2] 28 [5.7] 0.09". The printed p-value in the final column is 0.09.

The Results text states: "HbA1c 7.5–8.49% was associated with higher odds of sepsis (OR =2.53; 95% CI: 0.95–6.15; P=0.048)." Table 3 prints the same odds ratio and interval with P=0.048 marked as significant.

The Methods state: "Categorical variables were summarized as counts and percentages and compared using Chi-squared or Fisher’s exact tests, as appropriate."

## Deterministic Forensic Verification

Two checks were sealed, both at REPRODUCED_CLEAN.

chk-1 (`contingency`) takes the sex counts from Table 1 as a two-by-five table, with the five printed group sizes as column totals. The column sums reconcile exactly: 2,382 + 2,138 = 4,520; 1,606 + 1,612 = 3,218; 678 + 880 = 1,558; 296 + 427 = 723; 198 + 291 = 489. All ten printed percentages reproduce at integer precision. Derived values: female 52.70 (printed 53), 49.91 (50), 43.52 (44), 40.94 (41), and 40.49 (40); male 47.30 (47), 50.09 (50), 56.48 (56), 59.06 (59), and 59.51 (60).

chk-2 (`contingency`) takes the Table 2 any-complication counts against the five printed group sizes. The "no complication" row is not printed for this outcome; it was derived as group size minus the printed count, so the column totals reconcile by construction. The five printed percentages reproduce at one decimal: 4.1372 (printed 4.1), 4.4127 (4.4), 4.4288 (4.4), 6.2241 (6.2), and 5.7260 (5.7). The derived total of any-complication counts is 471.

The two checks test different tables and different printed statistics, so they are counted as two. The verdict needs at least two substantive checks, and both are counted here.

Derived values not counted as checks: the printed sex p-value of "<0.001" is consistent with a derived uncorrected Pearson chi-square of 77.46 on 4 degrees of freedom, which gives a p-value far below 0.001. The any-complication p-value discrepancy is described below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed counts and group sizes to the two sealed checks.

Rounding bounds were derived for the integer percentages in Table 1. For the 7.5 to 8.49 percent group, the printed 40 for females (column size 489) requires an exact percentage from 39.5 up to 40.5, which corresponds to female counts from 194 through 198. A female count of 199 would give 40.70 and print as 41. For the 6.5 to 7.49 percent group (column size 1,558), the printed 44 requires a female count of at least 678, since 677 gives 43.45 and prints as 43. The printed value therefore limits the female count to the range 678 through 693 in that column (derived). These bounds show how tightly the printed percentages constrain the counts, and they are the values a reader would need to recheck a different count.

For Table 2, the closest rounding margin is 0.0128 for the 4.1 percent rate, measured from the exact value 4.1372 to the nearest rounding boundary at 4.15. The margins for the other four rates are 0.0373, 0.0212, 0.0259, and 0.0240 (derived).

## Falsification Checks & Alternative Explanations

The sepsis claim in the Results text and Table 3 gives an odds ratio of 2.53 with a 95 percent interval of 0.95 to 6.15, and P=0.048 marked as significant. The printed interval includes 1.0, so the printed interval and the printed p-value point to different decisions. Derived values: if the interval were a symmetric Wald interval on the log scale, the p-value implied by the printed interval would lie between 0.0502 and 0.0527 across the rounding corners. The printed interval is not symmetric on the log scale (its log-scale midpoint is 2.42 against the printed 2.53), so the test that produced P=0.048 cannot be identified from the printed values, and the Methods do not name it. This discrepancy is recorded and not counted as a finding.

The any-complication p-value is printed as 0.09. A derived uncorrected Pearson chi-square on the two-by-five table gives 8.19 on 4 degrees of freedom, with p = 0.0847. The printed and derived values differ, but both lie above 0.05, so the significance decision is unchanged. A discrepancy of this kind is not a finding and is not counted.

Alternative explanations for the reported patterns are design and confounding explanations, which these deterministic checks do not test. Table 1 prints a higher share of ASA class 3 and class 4 patients in the higher HbA1c groups (47 percent in the lowest group against 75 percent in the highest group for class 3, and 1.8 against 5.5 percent for class 4). Differences in case mix of this kind could contribute to the unadjusted complication rates in Table 2, which is why the adjusted analyses in Table 3 are the relevant comparison.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic consistency of the sex counts in Table 1 and the any-complication counts in Table 2 with the printed group sizes. The two sealed checks do not test the odds ratios, the confidence intervals, the spline or Cox analyses, the propensity-weighted sensitivity analysis, the Youden threshold results in Table 4, or the regression-based p-values. Table 3 was not used as a check because its cell-to-column alignment is not uniform across rows in the source text. The four supplements were not examined. The registry data are not available to this audit, so no re-estimation was possible. Authorship, funding, and the causal interpretation of the reported associations are outside the scope of this audit.

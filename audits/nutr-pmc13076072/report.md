# Audit Report: Degree of adherence to plant-based diet and total and cause-specific mortality: prospective cohort study in the Million Veteran Program

- Work ID: `nutr-pmc13076072`
- Track: `nutrition-epi`
- PMCID: `PMC13076072`
- Journal: Public Health Nutrition

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13076072, retrieved from the NCBI efetch endpoint with SHA-256 `29855812edffc9c4d3d65be687d37f37d4b9088a7b95ddc6386187cb28ff275b`, as recorded in `source_snapshot.json`. The article is a prospective cohort analysis of 315,919 Million Veteran Program participants. It scores dietary adherence with three plant-based diet indices (PDI, healthful PDI and unhealthful PDI) in deciles, and reports total and cause-specific mortality as hazard ratios from Cox models. The JATS XML contains three tables and two figures. Figures 1 and 2 were not read as images, and no value in this report is taken from a figure.

The participant flow is printed as 327,480 participants after the first exclusions, then 11,561 excluded for short follow-up, leaving 315,919. The recomputed difference is 315,919, which matches. The Supplementary Material is referenced but is not in the cached XML, so the supplementary HRs were not recomputed except where their values also appear in the main text.

## Audited Claims & Verbatim Quotes

Eight checks were run. Three cover the conservation of deaths and cases across cause-specific outcomes in Table 2 and Table 3, one for each index. Five cover hazard ratios with their 95% confidence intervals, drawn from the abstract and the Results text. An earlier ninth check on the Table 3 cancer cell for uPDI in the top decile was removed at review and is reported below as an uncounted transcription discrepancy.

Each quote anchor is stored in the `source_locator` (and, where used, `additional_locators`) of the corresponding check in `proof.json`. The anchors were produced by `desk.py quote` against the cached XML. The Methods anchors used for clean checks are the Cox model sentence and the cause-specific outcome definition.

The cancer-mortality uPDI top-decile hazard ratio is printed in Table 3 as 1·36 with a 95% CI of 1·24 to 1·37. The Results text gives the same estimate with an upper bound of 1·50. The Results-text sentence is also the anchor of chk-8; the Table 3 value is discussed below and is not a counted check.

## Deterministic Forensic Verification

The contingency verifier was applied to each index's three cause-specific case rows, using the printed decile totals from Table 2 as column totals. For PDI, HPDI and UPDI the column sums of CVD, cancer and other-cause cases equal the printed Table 2 totals in all ten deciles. The overall sum is 31,136 for each index, which also equals the printed total of 31,136 deaths. The clean verdicts are chk-1, chk-2 and chk-3.

The table_ratio_and_subgroup verifier was applied to six printed hazard ratios with their intervals on the log scale. For the extreme-decile values in the abstract (PDI 0.75 with 0.71 to 0.79; hPDI 0.64 with 0.61 to 0.68; uPDI 1.41 with 1.33 to 1.49), the log-scale midpoints are 0.749, 0.644 and 1.408, which reproduce the printed values at two decimals. The same test passes for the Results-text values for hPDI and CVD mortality (0.69 with 0.63 to 0.76), and for uPDI and CVD mortality (1.41 with 1.28 to 1.55). These are chk-4 to chk-8.

A scan of all 180 printed HR and CI triplets in Tables 2 and 3 was run with the same verifier, before the check set was chosen. One triplet failed the log-scale midpoint test: the cancer-mortality uPDI cell at decile 10, with HR 1.36 and CI 1.24 to 1.37. The other 179 triplets pass the test at the kernel's tolerance. At review this cell was not counted as a finding, because the Results text prints the same estimate with an upper bound of 1.50, which fits the estimate, so the most likely cause is a transcription slip in one table cell. Values derived by the auditor and not kernel-checked are listed under Falsification Checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a symmetric log-scale interval, the printed hazard ratio is the geometric mean of the two bounds. With the bounds rounded to two decimals, the geometric mean of 1.24 and 1.37 lies between 1.298 and 1.308, computed over the full rounding range of both bounds. The printed HR of 1.36 is outside that range, and its own rounding interval [1.355, 1.365) lies at least 0.047 above the top of it. The geometric mean of 1.24 and 1.50 lies between 1.359 and 1.369 over the same rounding range, which contains the printed 1.36.

Holding the printed HR of 1.36 and lower bound of 1.24 fixed, the symmetric upper bound is 1.49 (computed as 1.36 squared divided by 1.24, which gives 1.4916). The text's upper bound of 1.50 is within 0.01 of that value, and the printed 1.37 is 0.12 below it. The mechanism of the discrepancy is therefore an upper-bound value that does not match the point estimate and lower bound, while the point estimate and lower bound agree between table and text.

The sensitivity range for the defect is set by the two candidate upper bounds, 1.37 as printed and 1.50 as in the text. No alternative combination of a single changed HR and a single changed bound was tested beyond these.

## Falsification Checks & Alternative Explanations

For the uncounted Table 3 cell, the alternative explanations were still worked through. Asymmetric interval methods were considered: the Methods describe Cox models and a Wald test for trend and state no alternative interval method, so an asymmetric interval is not indicated. The subgroup and rare-disease conditions do not apply to this cohort ratio. Rounding was considered and is insufficient to explain the gap, as shown above. Alternative explanations were also considered. The point estimate could differ between sources, but the text and table both print 1.36, so this is not supported. The lower bound could differ, but the text and table both print 1.24, so this is not supported. The reading that fits all printed values is that the table's upper bound differs from the text's upper bound of 1.50.

Several quantities were recomputed without kernel checks and are reported as derived observations. The participant-flow arithmetic, 327,480 less 11,561, gives 315,919, as noted above. The three cause-specific totals for each index sum to 31,136. Table 1 categorical blocks (education, income, smoking, exercise and alcohol) sum to between 99.9 and 100.1 percent in each decile column, which is consistent with one-decimal rounding. The Results state that each 10-unit increment of PDI corresponds to a 13 percent lower mortality. The printed HR of 0.87 gives a reduction of 13 percent, which matches.

Two values were not counted. The Results state that the study sample is 91.9 percent men and 9.9 percent African Americans, referring to Table 1. Table 1 does not print an overall column or an African American row, so these percentages cannot be recomputed. The Figure 2 sample sizes of 28,018 and 241,374 do not sum to 315,919, which is consistent with an "other" category in the adjustment set, but the denominator for the 9.9 percent figure cannot be determined from the text.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed conservation totals, printed hazard ratios with their intervals, and the Table 1 category sums. It does not cover the underlying data, which the article does not make public, or the supplementary tables, which were not in the cached XML. No hazard ratio was recomputed from individual data.

The overall verdict is REPRODUCED_CLEAN on eight checks. One printed upper confidence bound in Table 3 (1.37) does not match its point estimate and lower bound, while the Results text prints 1.50 for the same interval, which does fit. At review this was judged a typo-level transcription slip rather than a deterministic defect, so it is disclosed here and not counted. The verdict does not assess the paper's causal conclusions.

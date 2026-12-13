# Development of a clinical polygenic risk score assay and reporting workflow

This audit covers the Nature Medicine report by Hao and colleagues (DOI 10.1038/s41591-022-01767-6), which describes a genotype-array polygenic risk score (PRS) assay and its replication in the Mass General Brigham Biobank (MGBB). The audit tests the printed arithmetic: odds ratios, confidence intervals, and frequency counts in Table 1, Table 2, and the abstract.

## Target Work & Canonical Source Anchors

The canonical source is the PubMed Central JATS full text (PMC9117136), retrieved with the sha256 recorded in `source_snapshot.json`. A second source is the ClinicalTrials.gov record for NCT04331535, which the paper cites for the GenoVA implementation study. The paper reports 36,423 MGBB participants, a prospective sample of the first 227 GenoVA participants, and six disease PRS (breast cancer, colorectal cancer, prostate cancer, atrial fibrillation, coronary artery disease, and type 2 diabetes). Table 1 has six disease rows and five columns (overall, white, Black, Asian, other or unknown). Table 2 gives counts and percentages for the prospective sample. The precheck found two tables, twelve figure blobs, and no retracted references.

## Audited Claims & Verbatim Quotes

The Results state that, at the published standardized thresholds, the replicated odds ratio ranged from 1.75 (95% CI: 1.57-1.95) for T2D to 2.38 (95% CI: 2.07-2.73) for breast cancer in the overall MGBB cohort. The abstract states that the frequency of the high-risk PRS ranged from 13/227 (5.7%) for colorectal cancer to 23/150 (15.3%) for prostate cancer. The footnote to Table 1 defines each cell as the count of cases with a high-risk PRS over the count of controls with a high-risk PRS, and the count of cases without over the count of controls without. The Methods state that for each PRS and disease, odds of disease (n cases /n controls) were calculated for each of 50 PRS quantiles. The Methods do not name the interval method used for the odds ratios in Table 1.

## Deterministic Forensic Verification

Ten checks were run through the kernel. Check chk-1 applied the contingency kernel to the breast cancer overall 2x2 cells (286, 1400, 1427, 16606) and to the printed high-risk percentage of 8.6 over the derived count of 1,686 of 19,719 (8.55 percent, printed, and reproduced). Checks chk-2 to chk-7 applied the log-ratio midpoint kernel to the overall odds ratios and confidence intervals for breast cancer, type 2 diabetes, colorectal cancer, prostate cancer, atrial fibrillation, and coronary artery disease. Checks chk-8 and chk-9 applied the contingency kernel to the abstract counts for colorectal and prostate cancer. Check chk-10 applied it to the breast cancer column of Table 2 (10 of 77, 13.0 percent).

Outside the kernel, I recomputed every odds ratio in Table 1 from its printed 2x2 cells using the usual cross-product ratio and a log-scale Wald interval. There are 30 odds ratio cells; one (colorectal cancer, Asian, 0 of 35 cases with a high-risk PRS) has a zero cell, so 29 were computed. Each of the 29 odds ratios and each of the 58 printed bounds lies within half a unit of the last printed decimal of my recomputed value, with a maximum absolute deviation of 0.00498. These 87 values are derived values, not printed ones. The sum of the five race strata equals the overall cell for all six diseases (derived). The printed Table 1 high-risk percentages reproduce within rounding: for breast cancer 1,686 of 19,719 is 8.55 percent (derived), printed 8.6; for prostate cancer 2,196 of 16,702 is 13.15 percent (derived), printed 13.1.

Table 2 column totals sum correctly (high-risk plus average-risk equals total analysed in every column; derived). The printed percentages for the abstract counts and the breast cancer column reproduce within rounding.

Text percentages in the Results were also recomputed as derived values: 2,651 of 30,716 is 8.63 percent (printed 8.6), 75 of 1,807 is 4.15 percent (printed 4.2), 516 of 30,716 is 1.68 percent (printed 1.7), and 1,606 of 1,807 is 88.88 percent (printed 88.9).

## Counterfactual Mechanism & Sensitivity Analysis

The only zero cell in Table 1 is the colorectal cancer Asian stratum, printed as an odds ratio of 0 with an undefined interval (NaN). Adding 0.5 to each cell, a common continuity correction that the paper does not describe, gives a derived OR 1.398 (95% CI 0.078 to 24.967). The printed zero therefore depends on the uncorrected cross-product, and the corrected value is a sensitivity result, not a printed one. No other stratum has a zero cell.

The high-risk percentages in the Table 1 column labelled "High risk (%)" use the sum of the two high-risk cells as numerator and the sum of all four cells as denominator (derived). The denominators (19,719 for breast cancer, 36,422 for colorectal cancer) are smaller than the 36,423 participants stated in the caption, because the disease-specific analysed subset is used. Using the 36,423 caption total as the denominator would give 4.6 percent for breast cancer (1,686 of 36,423, derived), which does not match the printed 8.6, so the cell-sum denominator is the one consistent with the printed values.

## Falsification Checks & Alternative Explanations

The checks were designed to fail if the printed odds ratios used a different cell arrangement, a different interval method, or a different denominator. None failed. The cell arrangement from footnote c reproduces every printed odds ratio. The Wald-type log-scale interval reproduces every printed bound. The cell-sum denominator reproduces the printed percentages. An alternative explanation that the odds ratios are adjusted estimates from a regression model is not supported by the printed numbers, since the crude 2x2 values match to rounding.

Four observations were not counted as discrepancies, because each falls within the tolerance rules or has an undisclosed denominator. In Table 2, the printed 7.1 percent for coronary artery disease high-risk results is 7.05 percent when recomputed (16 of 227, derived), a difference of 0.05 points. The printed 92.9 percent average-risk value for the same column is 92.95 percent (211 of 227, derived), again 0.05 points. The Results text states the prevalence of the high-risk PRS as 13.2 percent for prostate cancer "in men", whereas Table 1 prints 13.1 percent for the overall prostate cancer row; the men-only denominator is not printed, and the difference is 0.1 point. The Table 2 totals for breast cancer (77) and prostate cancer (150) differ from the 227 stated in the caption, but they sum to 227 (derived), which suggests a sex-based split that the paper does not state explicitly.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the printed arithmetic that this audit could check. It does not cover the adjusted models, the population-structure adjustment, the PRS weights, or the assay performance data in the wider paper, because the printed tables do not contain the underlying individual data. The Methods do not describe the interval method for Table 1, so the agreement with the Wald log-scale interval is an observed match, not a documented procedure. The clinical trial registry record was checked for presence only; registry-to-paper outcome comparison was not part of this audit. Supplementary tables were not available in the cached source, so no check touched them. Figure values were not read from images and are not used as evidence here.

![Mechanism of the odds ratio reproduction](diagrams/mechanism.svg)

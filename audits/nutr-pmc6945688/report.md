# Audit Report: Multi-omic serum biomarkers for prognosis of disease progression in prostate cancer

- Work ID: `nutr-pmc6945688`
- Track: `nutrition-epi`
- DOI: `10.1186/s12967-019-02185-y`
- PMCID: `PMC6945688`
- Journal: Journal of translational medicine

## Target Work & Canonical Source Anchors

The source is the PMC JATS full text of the article (`pmc_pmc6945688`, `jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6945688&retmode=xml` (SHA-256 `f869066b4f7ee9f639d8fcecf217a183f7d2730bd1d3e7f5958f1a66e0066dbe`). The article is a retrospective cohort of 382 patients enrolled in a prostate disease research biospecimen databank. Table 1 reports 72 patients with a biochemical recurrence (BCR) event, 18.8 percent of 382 as printed, over a median follow-up of 6.9 years. The cohort is split into a training set of 267 patients (50 BCR events) and a testing set of 115 patients (22 BCR events). Table 4 reports Cox hazard ratios for four serum markers added to a standard-of-care model. Table 3 summarizes receiver operating characteristic results, and the Results text gives area-under-curve and odds-ratio figures for the validation sets. The cached source lists one supplementary entry, which was not examined, and figures were not examined.

## Audited Claims & Verbatim Quotes

The audit covers the counts and percentages in Table 1 (race, pathological T stage, Gleason sum, surgical margin and BCR status), the training and testing counts in Table 2 for the same variables, the age means and standard deviations across the two tables, the seven Table 4 hazard ratios with their 95 percent intervals and P values, and the odds ratio for the combined marker and pathology panel in the abstract and the Fig. 4 caption.

The six sealed findings rest on these printed values:

- Table 1, African American row: "16 (13.5)" with a row total of 68.
- Table 1, surgical margin negative row: "263 (84.5)" with a row total of 311.
- Table 2, training Gleason sum 3+3 row: "24 (90.8)" and "12 (9.2)".
- Table 2 against Table 1, Gleason sum 3+3 without recurrence: 24 in training and 60 in testing, against 178 in the whole cohort.
- Abstract against Fig. 4 caption, lower 95 percent limit for the combined panel: "4.45-32.05" against "12.47 (4.85, 32.05)".
- Abstract against Fig. 4 caption, odds ratio for the combined panel: "OR (12.4)" against "12.47".

## Deterministic Forensic Verification

Thirty-two checks were sealed: 20 contingency checks on printed counts and percentages, two subgroup weighted-mean checks on the age rows, seven regression-consistency checks on the Table 4 ratios, one flow check and two matched-claim checks. Twenty-six reproduce and six do not.

The first finding is the Table 1 African American row. Sixteen of 68 is 23.5 percent, and the printed value is 13.5. The second is the Table 1 surgical margin negative row. Two hundred sixty-three of 311 is 84.57 percent, which rounds to 84.6, and the printed value is 84.5. The third is the Table 2 training Gleason 3+3 row. Twenty-four of 36 is 66.7 percent, and the printed value is 90.8. The fourth concerns the same cell. The Methods say the cohort was split into training and testing groups, so 24 and 60 should add up to the 178 in Table 1, but they add up to 84. The fifth and sixth are the abstract values for the combined panel, which differ from the Fig. 4 caption: a lower limit of 4.45 against 4.85, and an odds ratio of 12.4 against 12.47.

The checks that pass include the other Table 1 percentages, the Table 2 race, T stage, testing Gleason and surgical margin percentages, and both age checks. All seven Table 4 hazard ratios reproduce with their intervals and P values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the race cell, no whole count out of 68 gives 13.5 at one decimal: 9 gives 13.2 and 10 gives 14.7. The count of 16 agrees with Table 2 (12 plus 4), so the percentage is the likely outlier, and 23.5 differs from it by one digit.

For the margin cell, no whole count out of 311 gives 84.5: 262 gives 84.2 and 263 gives 84.6. This is a miss of 0.1 point. Cutting 84.57 to one decimal without rounding would give 84.5, but the same table prints 76.47 as 76.5, so that is not its general rule.

For the two Gleason findings, a single changed count explains both. Table 1 prints 178 and the testing column prints 60, which leaves 118 for training. With 118 in place of 24, the row total is 130, and 118 of 130 is 90.8 percent, exactly as printed. The count of 24 is also the count printed two rows lower in the same column. The two checks therefore describe one misprinted cell, not two separate problems.

For the combined panel, the log-scale midpoint of 4.85 and 32.05 is 12.47, which matches the printed odds ratio. The midpoint of 4.45 and 32.05 is 11.94, which matches neither 12.4 nor 12.47. The caption values are the internally consistent set. Both intervals exclude 1, so the reported direction and significance are the same under either version.

## Falsification Checks & Alternative Explanations

Table layout was checked against the row and column structure of the source XML. Each Table 2 row has six data cells under the printed training and testing headers, so the Gleason and margin cells are not shifted.

Missing data does not explain the findings. The percentages use row totals that the tables print or that follow from the two printed counts in the row. For the split between training and testing, every other race, T stage, Gleason and margin cell in Table 2 adds up exactly to its Table 1 cell.

The abstract prints its interval beside the AUC, but an AUC cannot exceed 1, and the upper limit of 32.05 is the same as in the odds-ratio interval of the caption. The two passages therefore describe the same quantity.

Items examined and not sealed:

- Table 2 surgical margin P values. The paper names no test for this table. For the testing group (printed 0.114), a linear-association chi-square gives 0.114 and an uncorrected Pearson chi-square gives 0.113, so the printed value is reproducible under one standard test. For the training group (printed 0.001), the two-sided tests tried give 0.0017 (Pearson), 0.0018 (linear association), 0.0024 (Wald), 0.0034 (likelihood ratio), 0.0035 (Yates) and 0.0039 (Fisher). None rounds to 0.001, but the test is not stated, so this is reported as unresolved. All variants keep the training comparison below 0.05 and the testing comparison above it.
- Table 3, training row for Tenascin C. The printed sensitivity of 0.30 and specificity of 0.41, with 50 patients with recurrence and 217 without, give a positive predictive value of 0.11 and a negative predictive value of 0.72. The table prints 0.19 and 0.82. The other seven marker rows agree with this calculation within rounding. A sensitivity of 0.60 would reproduce both printed values. The verifier has no check for this relation, and the two-by-two counts are not printed, so the row is reported here and not sealed.

## Limitations & Scope of Verdict

The verdict covers arithmetic and reporting consistency of the printed values only. The raw data, the supplementary file and the figure images were not examined, and the supplementary methods may name the tests used in Table 2. The areas under the curve, the first panel's odds ratio and the negative predictive values in the text cannot be recomputed from the printed material. The covariates and event counts per variable in the Cox model are not fully stated, so the hazard ratios were checked for internal consistency only.

The findings concern printed values and do not attribute a cause. They do not change the outcome counts, the Table 4 hazard ratios or the direction of the combined panel result.

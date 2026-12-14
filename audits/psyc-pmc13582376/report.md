# Audit Report: Association between cumulative symptom burden and cognitive impairment among breast cancer survivors: a cross-sectional study.

- Work ID: `psyc-pmc13582376`
- Track: `psych-behavior`
- DOI: `10.1007/s10549-026-08064-7`
- PMCID: `PMC13582376`
- Journal: as recorded in the bundle work metadata

## Target Work & Canonical Source Anchors

The target is a cross-sectional analysis of breast cancer survivors, reporting perceived cognitive impairment measured by the FACT-Cog perceived cognitive impairment (PCI) subscale and objective verbal memory measured by the HVLT. The printed analysis sample is N = 260 (printed in the Table 1 caption and in the Results text). The canonical source anchor is the JATS XML full text, `pmc_pmc13582376`, held in the desk cache and recorded in the bundle source snapshot. The precheck reported three tables, one figure, one clinical trial identifier (NCT04837820, held as a registry record in the cache), and two funding groups. Precheck flagged two fabrication-screen leads in total: a baseline Carlisle lead and a bounded-scale lead on HADS-A. Both are discussed below.

Values in this report are labelled as printed (read from the XML table cells or the Results text), derived (computed by the auditor from printed values), or kernel-computed (returned by the forensic kernel for the stated inputs). No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The Results text states that among the 260 participants the mean age was 56.6 years (SD 10.4), and that all 260 completed the FACT-Cog PCI assessment with a mean PCI score of 36.0 (SD 14.0). The verbatim statement of the PCI result, returned by `desk.py quote` from the Results section, reads: "All 260 participants completed the FACT-Cog PCI assessment, with a mean PCI score of 36.0 (SD = 14.0)." The total mean and SD used in the two subgroup checks are these printed values.

The Table 1 subgroup cells used by the checks are the age split (under 55: 121, mean PCI 31.7 (SD 13.5); 55 and over: 139, mean PCI 39.8 (SD 13.4)) and the chemotherapy split (yes: 139, mean PCI 33.4 (SD 13.9); no: 121, mean PCI 39.0 (SD 13.6)). The count checks use the printed category counts and percentages for age, chemotherapy, radiation therapy and BMI.

The methods statement used for every check reads: "Differences in subjective and objective cognitive outcomes across demographic and clinical characteristics were evaluated using independent-samples t-tests for binary variables and one-way analysis of variance (ANOVA) for variables with more than two categories."

## Deterministic Forensic Verification

Four count-sum checks use the `contingency` check type. Each lists the category counts of one Table 1 variable, sets the reported column total to the stated N of 260, and tests each printed percentage against its count over 260 at one decimal place. All four reproduce (kernel-computed row totals 121 and 139 for age, with grand total 260). Chemotherapy, radiation therapy and the three-level BMI variable were checked the same way. The printed percentages reproduce within rounding for every cell in these four variables (derived).

Two subgroup checks use the `table_ratio_and_subgroup` check type in mode `subgroup_weighted_mean_conservation`, with the subgroup n, mean and SD, the total N of 260, the printed total mean of 36.0 and the printed total SD of 14.0. For the age split, the kernel-computed weighted mean is 36.03 (printed total 36.0), and the feasible total SD range allowing for rounding is 13.96 to 14.08 (kernel-computed), which contains the printed 14.0. For the chemotherapy split, the weighted mean is 36.006 and the feasible SD range is 13.96 to 14.08 (kernel-computed). Both checks reproduce.

The number of checks that reproduce is six, which meets the requirement of at least two substantive verified checks for REPRODUCED_CLEAN. The count-sum checks and subgroup conservation checks are the substantive checks used here.

Table 2 and Table 3 coefficients were not used as checks. Each printed coefficient lies inside its printed interval, and several intervals are arithmetically symmetric about the coefficient (for example, chemotherapy in Table 2, -5.0 with interval -8.3 to -1.7). Without a printed standard error or test statistic, a regression containment check alone does not test the reported p values, so these rows are described in the discrepancy list rather than counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No check flagged, so no counterfactual value is required. The sensitivity of the subgroup checks to rounding was computed as the feasible SD range above (derived). The printed total SD of 14.0 lies inside that range for both splits, so a different rounding of the subgroup means would not change the result for these checks.

Discrepancies that were seen but not counted:

1. Table 1 category counts that sum below N = 260 for several variables: race (54 + 203 = 257), ethnicity (26 + 233 = 259), education (26 + 233 = 259), employment (134 + 36 + 84 = 254) and marital status (95 + 163 = 258) (derived). The printed percentages for these variables reproduce when each percentage is computed over the category sum rather than 260 (derived). The Results text states "Some number may not add up due to missing data," so the shortfall is disclosed and the percentages are consistent with it. Not counted.
2. Results text versus Table 1 for education: the text states "at least a college education (195, 77.0%)," while Table 1 prints College or above as 233 (90.0). The table row is internally consistent (26 + 233 = 259, with percentages reproducing), and the text count is a single-cell disagreement with the table. Not counted.
3. Table captions for Tables 2 and 3 read "Multivariate logistic regression," while the Methods describe "multivariable linear regression," and the printed coefficients (for example a constant of 15.8 and a CSS coefficient of -3.0) are on the scale of the continuous PCI score. The label is inconsistent with the Methods, and no odds ratios are printed. Not counted; the auditor does not determine which model was fitted.
4. Age coefficients differ between Table 2 (0.3, interval 0.1 to 0.4) and Table 3 (0.2, interval 0.1 to 0.4). The models differ in covariates, so this is not a discrepancy. The printed interval midpoint is 0.25 (derived), which sits at a rounding boundary for both printed values. Not counted.
5. The precheck Carlisle baseline lead lists p values of 0.0 for most Table 1 subcategory rows, which appears to carry each group-level p value down to every subcategory. The printed p column in Table 1 tests the association between each characteristic and the cognitive outcome in a non-randomized sample. It does not test baseline balance between randomized arms, which is the question the Carlisle method addresses. The lead is treated as not applicable and not counted.
6. Bounded-scale lead on HADS-A (mean 9.2, SD 4.1, n = 260). The kernel assumed a 0 to 10 range, under which the largest SD possible for that mean is 2.72 (kernel-computed). The Methods state that HADS-A is scored from 0 to 21. Under that range the largest possible SD for a mean of 9.2 is 10.42 (derived, the square root of 9.2 times 11.8), so the printed SD of 4.1 is feasible. Not counted.

## Falsification Checks & Alternative Explanations

The required falsification field for REPRODUCED_CLEAN, `methods_quote`, is present in every check. No defect verdict was reached, so the defect falsification fields were not required.

The alternative explanations for the Table 1 count shortfalls in item 1 are missing responses and an undisclosed exclusion. The paper states that numbers may not add up due to missing data, which makes the missing-data explanation the one the paper itself gives. The text-table disagreement in item 2 could be a typographical error in either the text or the table; the table row is internally consistent, so the text is the cell that disagrees. The model-label inconsistency in item 3 could be a caption error or a methods-description error; the auditor cannot determine which from the printed values.

Both fabrication-screen leads from precheck were examined. The Carlisle lead is discussed in item 5. The bounded-scale lead is discussed in item 6. It rests on a 0 to 10 scale, which the paper does not use for HADS-A.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 counts, percentages and subgroup means and SDs, and the printed overall PCI mean and SD in the Results text, as checked above. It does not assert that the regression models are correctly specified or that the associations are valid. The regression coefficients in Tables 2 and 3 were not recomputed because the printed values do not include standard errors or test statistics from which the reported p values could be derived. The raw data, the registry record for NCT04837820, and the supplementary material were not analysed. The audit used only the JATS XML full text in the desk cache.

The methods section describes t-tests and ANOVA for the Table 1 p values. The p values themselves were not recomputed because the test statistics were not printed and the variance assumption (pooled or Welch) is not stated in the text. The verdict is limited to the arithmetic consistency of the printed values listed above.

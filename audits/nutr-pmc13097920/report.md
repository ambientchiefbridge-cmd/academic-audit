# Audit Report: Association between anti-citrullinated peptide antibodies and subclinical interstitial lung disease in community-dwelling adults: the multi-ethnic study of atherosclerosis.

- Work ID: `nutr-pmc13097920`
- Track: `nutrition-epi`
- DOI: `10.1186/s12931-026-03616-3`
- PMCID: `PMC13097920`
- Journal: Respiratory research

## Target Work & Canonical Source Anchors

The target is a period cross-sectional analysis within the Multi-Ethnic Study of Atherosclerosis (MESA). It examines whether the number of positive anti-citrullinated protein antibodies (ACPAs), measured at Exam 2 or 3 (2003-2005), is associated with interstitial lung abnormalities (ILA) on full-lung chest CT at Exam 5 (2010-2012). The analysed sample is 868 participants, of whom 100 (11.5%) had ILA. The canonical source is the PMC JATS XML record (`pmc_pmc13097920`), and every number, table, and methods sentence used below was taken from that record.

The snapshot lists one source only, and no registry record applies because the paper names no trial identifier. The precheck found a supplement reference, but no supplement file was present in the cache. The supplementary tables (Supplemental Tables 1 to 5, which include the 90th and 99th percentile cutoffs and the per-race interaction results) were therefore not examined.

## Audited Claims & Verbatim Quotes

Four printed values were audited. The first two are the adjusted odds ratio for the log-transformed number of positive ACPAs, OR 0.83 (95% CI 0.68 to 1.01, p = 0.062), and the Hispanic stratum, OR 0.58 (95% CI 0.36 to 0.91, p = 0.02). The third and fourth are the sex and race counts in Table 1.

The verbatim passages used are these. Results, ACPAs and ILA: "(OR 0.83 95% CI 0.68 to 1.01, p = 0.062; Table 2 ; Figure 1 )". Results, stratified analyses: "42% lower odds of ILA among Hispanic participants (OR 0.58, 95% CI 0.36 to 0.91, p = 0.02; Table 4 ; Figure 2 C)". Table 1: "Female sex, n (%) 432 (49.8) 53 (53) 379 (49.4)". The methods statement of the adjustment set is: "The multivariable logistic regression model was adjusted for age, sex, self-reported race/ethnicity, education, cigarette pack-years, and smoking status."

## Deterministic Forensic Verification

Four checks were run, and each returned a clean verdict. Checks one and two test whether the printed odds ratio is the midpoint of its printed confidence interval on the log scale, and whether the printed p-value is consistent with that interval. For a symmetric Wald interval, the midpoint is the geometric mean of the bounds. For the adjusted OR, sqrt(0.68 x 1.01) is 0.8288, which prints as 0.83. For the Hispanic OR, sqrt(0.36 x 0.91) is 0.5724, which prints as 0.57, not the printed 0.58.

Allowing each printed value its two-decimal rounding range gives a geometric midpoint range of 0.8236 to 0.8338 for the adjusted OR. The implied two-sided Wald p-value range is 0.056 to 0.070, which contains the printed 0.062. For the Hispanic OR the midpoint range is 0.5668 to 0.5779. That range reaches the values that print as 0.58 only near its upper end, and the implied p-value range of 0.0168 to 0.0199 prints as 0.02. The printed Hispanic OR is therefore consistent with a symmetric interval only at the upper edge of the rounding range. The paper does not state the interval method, so symmetry on the log scale is an assumption of these checks.

Checks three and four test the Table 1 counts. The female row (53 with ILA, 379 without) sums to the printed 432. The male row (47 with ILA, 389 without) sums to 436, but these male counts are derived by subtraction from the printed 868 and are not printed in the paper. The ILA row for race (41, 22, 24, 13) sums to the printed 100, and the non-ILA row (326, 158, 185, 99) sums to the printed 768. The race column totals (367, 180, 209, 112) sum to 868.

All values in this section are either printed in the paper or derived by the computations above. The derived values are the geometric midpoints, the implied p-value ranges, the male counts, and the sums. No value was read from a figure image. The Figure 1 overall p-value of 0.057 comes from a smoothing model that is different from the Table 2 model, and it was not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed odds ratios come from logistic regression models adjusted for age, sex, race/ethnicity, education, pack-years, and smoking status. The adjusted model itself was not recomputed because the MESA data are available only by request. The counterfactual question for the checks is whether a different printed value would have been consistent with the printed interval. For the adjusted OR, the geometric midpoint ranges from 0.8236 to 0.8338 across the rounding range, and the printed 0.83 lies inside that range. For the Hispanic OR, the printed value of 0.58 would need the midpoint to lie between 0.575 and 0.585. Only the upper part of the rounding range (0.5750 to 0.5779) meets that requirement, so the printed value would have been inconsistent with a symmetric interval if the true bounds lay at the lower end of their rounding ranges.

The stratified results were not adjusted for multiple comparisons, as the methods state. No correction was computed here, and the printed race-stratum p-values (0.04 for African American and 0.02 for Hispanic participants) are reported as printed.

## Falsification Checks & Alternative Explanations

The CI-midpoint checks would have flagged a printed OR outside its interval or a p-value on the wrong side of 0.05 for the printed interval. Neither occurred. A benign alternative is that the paper used exact or profile-likelihood intervals, which are asymmetric on the log scale. In that case the symmetric-midpoint test would be expected to disagree with the printed OR, and the agreement observed here is then partly coincidental. The paper does not state the interval method, so this alternative cannot be excluded.

The Table 1 margin checks would have failed if the counts did not sum to the printed denominators. They did not fail. A benign explanation for the small percentage differences noted below is rounding applied to a different denominator or to adjusted percentages. None of those differences changes a count.

The Table 1 percentages for the non-ILA column differ from standard rounding in three cells. These are noted in the limitations and are not counted as checks.

## Limitations & Scope of Verdict

The verdict covers four deterministic checks on printed values: two symmetric-interval checks on the adjusted and Hispanic odds ratios, and two margin checks on Table 1. The adjusted regression models, the per-ACPA analyses, the 90th and 99th percentile sensitivity analyses, and the supplementary tables were not recomputed. The MESA data are available by request, and no individual-level data were available for this audit.

Several items were seen and not counted. First, three Table 1 percentages in the non-ILA column differ from standard rounding of their counts: 326 of 768 is 42.45% before rounding, which rounds to 42.4 but is printed as 42.5; 158 of 768 is 20.57%, printed as 20.5; and 379 of 768 is 49.35%, printed as 49.4. Each difference is 0.05 percentage points or less, and no count is affected. Second, the text reports 1,949 participants with ACPA measurements and 2,430 with CT scans, but the step from these to the 868 analysed participants is not shown in a flow diagram. Third, the Figure 1 overall p-value (0.057) and the Table 2 adjusted p-value (0.062) come from different models and are not directly comparable. Fourth, the interaction tests for race and the stratified results were not adjusted for multiple comparisons, as the methods state. The verdict is limited to the arithmetic of the checked printed values and does not assess the causal or mechanistic interpretation offered in the discussion.

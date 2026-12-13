# Audit Report: Predicting and understanding the response to short-term intensive insulin therapy in people with early type 2 diabetes

- Work ID: `nutr-pmc6358589`
- Track: `nutrition-epi`
- DOI: `10.1016/j.molmet.2018.11.003`
- PMCID: `PMC6358589`
- Journal: Molecular metabolism

## Target Work & Canonical Source Anchors

- `pmc_pmc6358589` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6358589&retmode=xml` (SHA-256: `78114300131c5af042a59021264bc1b584a45b2159b261485403a5f853d80698`)
- `ctgov_nct01270789` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01270789` (SHA-256: `70a5a6dfcdf828921fd7bf428dc53815c036513b9452ccfe5a244b4971ad525c`)

The study compares 12 nonresponders with 12 responders to short-term intensive insulin therapy, using baseline clinical variables (Table 1, panels A and B) and plasma miRNA profiles (Table 2). Table 1 panel A reports group means with standard deviations and p-values for baseline differences. Panel B reports Pearson correlations, with n = 24, between baseline variables and the percent change in ISSI-2. The Results also report a random-forest classifier with 91.7% accuracy and an odds ratio of 121 in the abstract.

This bundle audits the Table 1 panels and the abstract odds ratio. Table 2 p-values come from mixed-effect models that need individual-level data, which the bundle does not contain, so they are not recomputed. No registry check was run against NCT01270789 in this bundle.

## Audited Claims & Verbatim Quotes

Methods, Section 2.6, states the tests used: "assessed using the Welch two sample t test (for continuous variables) or the Fisher exact test (for categorical variables)". The same section states "Standard Pearson's correlations between baseline levels" of clinical variables and the percent change in ISSI-2 were calculated.

The Results, Section 3.1, state: "These baseline imbalances (in duration of diabetes, HbA1c, HOMA-IR and AUC glucagon, P < 0.05)".

Table 1 panel B prints "HbA1c § 24 0.69 2.1E-04" and "AUC glucagon (Mercodia) 24 0.54 0.007". Table 1 panel A prints "Female 4 (33.3) 3 (25.0)" for the sex split, and "HOMA IR § 4.5 (3.1) 7.5 (6.5) 0.086" for the HOMA-IR group comparison.

The abstract states: "accurately (91.7%) predicted the response to IIT (OR = 121 [95% CI: 6.7, 2188.3])". Section 2.4 states that "By comparing these predictions based on the out-of-bag data to their known class, estimates of the performance of the classifier can be obtained."

## Deterministic Forensic Verification

Four checks are submitted, all with the claimed verdict REPRODUCED_CLEAN.

1. Pearson r, HbA1c (chk-1). Printed r = 0.69 with n = 24 (df = 22) and p = 2.1E-04. Recomputed two-sided p from the printed r is 0.00019 (derived). Rounding the printed r to two decimals gives r between 0.685 and 0.695 and p between 0.00016 and 0.00022 (derived). The printed p lies inside that range.

2. Pearson r, AUC glucagon (chk-2). Printed r = 0.54 with n = 24 and p = 0.007. Recomputed p from the printed r is 0.00645 (derived). The rounding range for r (0.535 to 0.545) gives p between 0.00589 and 0.00707 (derived). The printed p lies inside that range.

3. Fisher exact test, sex split (chk-3). Table 1 prints 4 of 12 nonresponders and 3 of 12 responders as female, with p = 1. Recomputed Fisher exact p is 1.000 (derived). The printed percentages 33.3 and 25.0 match 4/12 and 3/12 (derived). Row totals of 12 and 12 and column totals of 7 and 17 are consistent with the printed cells.

4. Odds ratio interval symmetry (chk-4). The reported OR of 121 with 95% CI 6.7 to 2188.3 is checked for midpoint symmetry on the log scale. The log of the lower bound is 1.9021 and the log of the upper bound is 7.6912, so the log-scale midpoint is 4.7965, which corresponds to an OR of 121.09 (derived). The printed OR of 121 implies a range of 120.5 to 121.5, or log values 4.7916 to 4.7999 (derived). The midpoint lies inside that range.

Derived values not submitted as checks. The 91.7% figure equals 22/24 (derived), which is consistent with positive and negative predictive values both equal to 91.7% as printed in Section 3. A 2x2 table with cells 11, 1, 1 and 11 reproduces OR = 121 and 91.7% accuracy, and its Woolf 95% interval is 6.69 to 2188.2 (derived). The cell counts are not printed, so this reconstruction is not counted.

Welch t-tests were recomputed from the printed means and standard deviations for the untransformed continuous rows only (n = 12 per group). Bounds use a corner search over plus or minus 0.05 on each printed mean and standard deviation (derived). Age: p = 0.088 (bounds 0.082 to 0.094), printed 0.085. BMI: p = 0.273 (0.245 to 0.303), printed 0.283. Waist circumference: p = 0.106 (0.100 to 0.112), printed 0.104. Fasting glucose: p = 0.860 (0.715 to 1.000), printed 0.883. Fasting glucagon: p = 0.176 (0.147 to 0.208), printed 0.169. 2-hour glucose: p = 0.390 (0.345 to 0.436), printed 0.391. ISSI-2: p = 0.293 (0.2905 to 0.2956), printed 0.289. AUC glucagon: p = 0.0161 (0.0146 to 0.0178), printed 0.013. Rows marked with the dagger or section symbol were log or square-root transformed, the printed scale is not stated, and individual values are not printed, so those rows are not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows which printed values feed each submitted check and which discrepancies were left uncounted. The sensitivity questions below were computed with the printed summary values only.

For the HOMA-IR sentence in Section 3.1, the table value of p = 0.086 is above 0.05. The untransformed Welch recomputation gives p = 0.169 (derived). A lognormal approximation built from the printed mean and standard deviation gives p near 0.146 (derived, reference only). Neither computation reaches 0.05, so the text statement is not supported by the table under either scale. The HOMA-IR correlation in panel B (r = 0.42, p = 0.044) does reach 0.05, and it is a different comparison.

For the AUC glucagon row, the printed p = 0.013 matches a pooled-variance Student t test with 22 degrees of freedom, which gives p = 0.0133 (derived). The methods section names the Welch test, which gives p = 0.0161. Both values are below 0.05, so the significance decision is the same under either test.

For the metformin row, the Fisher exact p is 0.3707 (derived) and the printed value is 0.369. A Yates-corrected chi-square test gives 0.3691 (derived). The difference between the Fisher value and the printed value is 0.0017, and both are non-significant.

## Falsification Checks & Alternative Explanations

The falsification field for each submitted check quotes the methods sentence that names the test or the performance estimate used. For the correlation checks, the Pearson sentence is quoted. For the Fisher check, the Fisher sentence is quoted. For the odds ratio check, the out-of-bag performance sentence is quoted.

Three alternatives were considered and not counted. First, the Results sentence on HOMA-IR may refer to the panel B correlation row, which does reach p < 0.05. The bundle cannot establish which comparison that sentence refers to, and it does not assert one. Second, the AUC glucagon and metformin p-values match pooled-variance or Yates-corrected tests rather than the tests named in the methods. Both changes leave the significance decision unchanged. Third, the odds ratio is produced by a random forest with out-of-bag estimation, and Section 2.4 does not describe how the confidence interval was computed. The interval's midpoint symmetry on the log scale is checked, but the method behind the interval cannot be verified from the text.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the four submitted checks only: two correlation p-values, one Fisher exact p-value, and the log-scale symmetry of the abstract odds ratio interval. It does not cover the Table 2 mixed-effect models, which need individual-level data, or the classifier's cross-validation outputs, which are not printed in the text.

One discrepancy is not counted as a finding and is left for reviewer attention. Section 3.1 states that baseline HOMA-IR differed at P < 0.05, while the Table 1 panel A row prints P = 0.086 for the same group comparison. The submitted check types take a reported test statistic, and no t statistic is printed for this comparison, so the kernel cannot confirm or reject the conflict. The recomputed values above do not reach 0.05 under either scale.

The minor p-value differences in the AUC glucagon, metformin and ISSI-2 rows are recorded above and are not counted, because each leaves the significance decision unchanged or lies within 0.2 percentage points of its bound. The printed transformed-scale rows, the registry entry, and the supplementary material were not audited.

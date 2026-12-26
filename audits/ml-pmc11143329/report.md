# Audit Report: Deep brain stimulation of symptom-specific networks in Parkinson's disease.

- Work ID: `ml-pmc11143329`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-024-48731-1`
- PMCID: `PMC11143329`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc11143329` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11143329&retmode=xml` (SHA-256 as recorded in the source snapshot)

The target is a Nature Communications article on deep brain stimulation (DBS) of the subthalamic nucleus in Parkinson's disease. The authors build a symptom-response tract model from stimulation fields and clinical improvements in a discovery cohort of 129 patients from three centres, then test it in an independent validation cohort I of 93 patients, a monopolar review cohort of 10 patients with 20 electrodes, and a prospective feasibility cohort of five patients. The Abstract gives a cohort of 237 patients from five centres. The cache holds the JATS XML full text with one table (the cohort demographics) and nine figure images, whose values were not read. Five supplementary files are listed in the media manifest; they were not downloaded, so supplementary methods and figures (for example Figures S30 to S35) were not checked. The article metadata links a Crossref correction notice dated 2024-08-20; its text was not retrieved.

## Audited Claims & Verbatim Quotes

The audit covered the Abstract, the Results and Methods statements that report correlation coefficients, p values, test statistics and sample sizes, and the demographic table. Five correlation statements were checked with a two-tailed test, since the Methods state that the correlation analysis is a two-tailed Spearman's rho test (Methods: "We used the non-parametric ordinal method (Spearman’s rho) as a metric for our correlation analysis"). The verbatim statements are:

1. Results, 10-fold cross-validation: "(bradykinesia: R = 0.20, p = 0.02; rigidity R = 0.20, p = 0.02; axial symptoms R = 0.22, p = 0.01, also see Fig. 2)", with the discovery cohort stated as "across the N = 129 discovery cohort".
2. Results, validation cohort I: "the validation cohort I, which the model had not seen (R = 0.23, p = 0.03)", with the validation cohort stated as "an independent set of 93 patients".
3. Figure 5 caption: "C Estimation of UPDRS-III improvements in the test set (R = 0.37, p = 0.0006, R2 = 0.07, RMSE = 0.22, MAE = 17.16), based on the original symptom response model, using two-tailed correlation analysis", with "the independent test dataset (N = 93)".

4. Results, single-tract model: "R = 0.28, p = 0.0015, mean absolute error: 18.11% ± 13.9%. Fig. 4B". Figure 4 caption, panel B: "R = 0.28, p = 0.01, mean absolute error: 18.11%".

Quotes are reproduced from the cached JATS XML as flattened text, so spacing around minus signs and inline tags differs from the typeset article.

## Deterministic Forensic Verification

The verification ran five `nhst` checks in the Pearson r form, with the degrees of freedom set to N minus 2 from the stated sample size. Four reproduce: the three discovery cross-validation correlations (N = 129, df = 127) and the validation cohort I correlation (N = 93, df = 91). Recomputed two-tailed p values are 0.0231 for R = 0.20 (printed 0.02), 0.0231 for the rigidity R = 0.20 (printed 0.02), 0.0122 for R = 0.22 (printed 0.01) and 0.0266 for R = 0.23 (printed 0.03). The test-set correlation does not reproduce. The printed p = 0.0006 for R = 0.37 with N = 93 corresponds to t = 3.80, df = 91, and a two-tailed p of 0.000262, which is 2.3 times smaller than printed. Rounding R anywhere in 0.365 to 0.375 gives p from 0.00021 to 0.00032. At N = 93 the printed p corresponds to R = 0.349. The printed p reproduces at N = 82 (p = 0.00062) or N = 83 (p = 0.00058); the paper states N = 93 for this test set in both the Figure 5 caption and the text, and does not state any exclusion. The finding is sealed as a tier-2 table-arithmetic discrepancy that does not affect the headline. The correlation remains significant at p < 0.001 under both values.

A sixth check compares two printed values of one result (`claim_consistency`, matched mode). The Results text gives p = 0.0015 for the single-tract model and cites Figure 4B; the Figure 4B caption gives p = 0.01. R (0.28) and the mean absolute error (18.11%) are the same in both places. The p values differ by 0.0085, against a rounding tolerance of 0.00505. With the discovery cohort of 129, the two-tailed p for R = 0.28 is 0.0013 (0.0011 to 0.0016 over the rounding of R, derived), which agrees with the text. It is sealed as tier 3 and does not affect the headline.

The sealed set is 6 checks: 4 pass (REPRODUCED_CLEAN) and 2 are findings (`chk-5` and `chk-6`). Pearson and Spearman share the same t approximation for a coefficient at this sample size, so the Spearman test named in the Methods does not change the recomputation.

Count and flow checks. The demographic table gives centre cohort sizes of 129, 93, 10 and 5 patients, which sum to 237, matching the Abstract and the Methods statement of CT (184) and MRI (53) totals. These are count-only sums with no printed percentages, so they are not substantive checks and are not included in the count of checks above. The Methods state that the rest of the data was N = 113 for validation, against 108 patients (93 + 10 + 5) outside the discovery cohort. The 113 equals 93 plus the 20 electrodes of validation cohort II; the unit of the printed 113 is not stated, so the discrepancy depends on an unstated unit and is not sealed.

The text gives the discovery sub-cohorts as Würzburg 43, Amsterdam 35 and Berlin 51, while Table 1 gives 44, 34 and 51. Both sum to 129. The one-person differences are inside the whole-number tolerance of the matched-value check, so they are listed here and not sealed.

Covariate model. The text prints t = 3.0 with p = 0.03 for sex. In the same model, t = 3.2 has p = 0.0017 and t = 3.3 has p = 0.001. At any residual df above 100, t = 3.0 gives p of about 0.003 (derived). The residual df is not printed, so this is listed and not sealed.

Power statement. Fisher z recomputation at N = 129 and alpha 0.05 (two-tailed) gives power 0.87 for r = 0.27, consistent with the printed "greater than 87%". This is a consistency observation and not a kernel check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values: R = 0.37, N = 93, p = 0.0006. Derived values: the two-tailed p for those inputs is 0.00026 (t = 3.80, df = 91). The printed p equals the two-tailed value at R = 0.349, or at N = 82 or 83 with R = 0.37. Read off the diagram: none; the diagram shows the three printed and derived values. Had the printed p been 0.00026, the sentence would match the recomputation and the significance statement would be unchanged.

## Falsification Checks & Alternative Explanations

For the test-set correlation the alternatives considered were a one-tailed test (p = 0.00013, which does not match the printed value either), a different sample size (N = 82 or 83, which matches the printed p but is not stated), and a rank-based exact test for Spearman's rho (not reproducible from the printed values; the t approximation is the standard test at this size and the Methods name no other test). The printed R2 = 0.07 in the same sentence is not the square of R = 0.37 (0.137), and cross-validated R2 is a different quantity, so it was not used to test the correlation. Each alternative is recorded; none clears the discrepancy against the stated sample size.

For the single-tract p values the alternatives considered were rounding (0.0015 would print as 0.00 at two decimals), a different model (R and the mean absolute error are identical, and the text cites the figure) and a different test (the caption states a two-tailed correlation analysis, and no other test is named). None explains the difference.

For the four passing correlations the alternative considered was a different sample size. Recomputation at the stated N reproduces each printed p at the printed precision, which makes the stated N the consistent denominator.

## Limitations & Scope of Verdict

The verdict covers the printed content of the cached JATS XML: the Abstract, the Results and Methods statements, the Figure 5 caption and the demographic table. The figure images were not read, supplementary files were not downloaded, and the degrees of freedom of several t statistics are not printed. Inventory items that could not be tested are listed in the examination inventory with reasons: the one-sample t-test across electrodes (T = 4.155, p = 0.00053; the printed p matches the two-sided value for 19 df, while the figure caption describes a one-sided test), the permutation t statistic (T = 93.7), the regression t statistics and their sample size, the mixed-effects correlation, and several correlations whose sample sizes are not printed. The regression R2 values were not tested against their R values. The audit does not evaluate the modelling choices, the clinical interpretation or the causal reading of the tract model.

# Audit Report: Explainable MRI radiomics identifies a PTEN-associated imaging phenotype in adult gliomas.

- Work ID: `ml-pmc13533706`
- Track: `ml-compbio`
- DOI: `10.3389/fonc.2026.1900609`
- PMCID: `PMC13533706`
- Journal: Frontiers in oncology

## Target Work & Canonical Source Anchors

The audited article is a retrospective radiomics study of 195 adult glioma patients drawn from the TCIA MU-Glioma-Post database, with 184 PTEN-negative and 11 PTEN-positive cases (Methods, study design). The canonical source is the PMC JATS XML for PMC13533706, cached in the desk workspace. The article's analysis code is linked as a GitHub repository in the Methods; that repository was not retrieved for this audit, and no code-based check was run.

Three structured elements carry the numbers used here. Table 1 reports cohort characteristics stratified by PTEN status, with a footnote naming the Mann-Whitney U test for continuous variables and Fisher's exact test for categorical variables. Table 2 reports inner and outer cross-validated performance for four classifiers, with printed confusion-matrix counts (TP, FP, TN, FN) for each. Table 3 lists top feature families and is not used for any recomputation. Figures 1 to 5 were not read as numeric sources; no value in this report was taken from a figure image.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The first audited claim is the set of Table 2 metrics for the primary elastic-net model. The article states: "The confusion matrix included 10 true positives, 52 false positives, 132 true negatives, and 1 false negative ( Table 2 )." The same passage reports sensitivity of 90.9%, specificity of 71.7%, and balanced accuracy of 81.3%.

The second audited claim concerns the L2-regularized logistic regression comparison model, whose Table 2 row reads, in the verified extraction, "11 50 134 0" for TP, FP, TN, FN, with sensitivity printed as 1.000 and specificity printed as 0.728.

The third audited claim is the Table 1 p-value for sex at birth. The verified table row reads "Female 74/184 (40.2%) 3/11 (27.3%) 0.532", and the table footnote states: "Categorical variables were compared using Fisher’s exact tests."

Printed values are the numbers appearing in the article. Derived values are computed here from printed counts or printed cohort totals. No figure-read values were used.

## Deterministic Forensic Verification

Check chk-1 applies the classification-metric algebra in the stem_metrics_forensics kernel to the elastic-net row. Printed counts give precision 10/62 = 0.16129 (derived; printed 0.161, printed-rounding interval 0.1605 to 0.1615) and recall 10/11 = 0.90909 (derived; printed 0.909, interval 0.9085 to 0.9095). Specificity 132/184 = 0.71739 (derived; printed 0.717, interval 0.7165 to 0.7175). The kernel returned REPRODUCED_CLEAN with no issues.

Check chk-2 applies the same kernel to the L2 row. Precision 11/61 = 0.18033 (derived; printed 0.180, interval 0.1795 to 0.1805), recall 11/11 = 1.00000 (printed 1.000), specificity 134/184 = 0.72826 (derived; printed 0.728, interval 0.7275 to 0.7285). The kernel returned REPRODUCED_CLEAN.

Check chk-3 applies the contingency kernel to the sex row of Table 1, as a 2x2 table with female counts 74 (PTEN-negative) and 3 (PTEN-positive), and male counts 110 and 8. The exact two-sided Fisher p-value is 0.53172 (derived; printed 0.532, interval 0.5315 to 0.5325). The kernel returned REPRODUCED_CLEAN, with the row totals 184 and 11 and the grand total 195 matching the stated cohort.

Further values were computed outside the kernels, as a cross-check on the other Table 1 rows. For the IDH table, which is 3 by 2, the exact multivariate Fisher p-value computed by enumeration is 0.401922 (derived; printed 0.402). For the MGMT table, which has four categories, the exact p-value is 0.376542 (derived; printed 0.377, which is at the lower edge of rounding). The contingency kernel does not compute exact Fisher tests for tables larger than 2 by 2; for the IDH table it reported the uncorrected chi-square p-value of 0.2222 and flagged a mismatch. That flag reflects the kernel's test choice and is not counted as a defect in the article. The uncorrected chi-square p-value for the sex row is 0.3936, which is not the printed test.

Derived values used in the interpretation: PTEN-positive prevalence 11/195 = 0.05641 (printed as 5.6% in the text). Brier score of a constant predictor at that prevalence is p(1-p) = 0.05323. The printed model Brier scores of 0.052 to 0.053 therefore sit close to this baseline. Taking the printed 0.052 with its rounding interval 0.0515 to 0.0525 gives a skill relative to the constant baseline of roughly 1.4% to 3.3%. This is reported as a derived observation, not as a verified check.

## Counterfactual Mechanism & Sensitivity Analysis

The counterfactual question for chk-1 and chk-2 is whether any integer confusion matrix consistent with the printed counts would produce different metrics at printed precision. Here the counts are printed directly, so the counterfactual is a rounding test: each printed metric lies inside the interval implied by its counts, and the intervals are stated above. No alternative count set was assumed.

For chk-3, the counterfactual is the printed p-value. The derived Fisher value 0.53172 lies inside the printed-rounding interval, so no alternative test is needed to explain the printed number. The uncorrected chi-square value 0.3936 and the Yates-corrected value 0.5922 do not match the printed value, which indicates the printed test is the exact Fisher test. The diagram summarizes this path.

The sensitivity analysis on the confidence intervals in Table 2 is reported in the next section, where those intervals are not counted.

## Falsification Checks & Alternative Explanations

The falsification field required for REPRODUCED_CLEAN is a methods quote for each check. For chk-1 and chk-2, the Methods sentence "Secondary metrics included precision, recall, AUC, Brier score, sensitivity, specificity, balanced accuracy, and confusion-matrix counts" establishes that those metrics were reported and that the confusion-matrix counts are the printed source. For chk-3, the Table 1 footnote states that categorical variables were compared with Fisher's exact tests, which matches the test that reproduces.

Several printed quantities were checked and not counted, because the method behind them is not stated or the expected value cannot be derived from the printed text.

The 95% confidence intervals in Table 2 were compared with Wilson, Clopper-Pearson, and Wald intervals for the printed counts. For the elastic-net sensitivity (10 of 11), the printed interval 0.700 to 1.000 differs from the Wilson interval 0.623 to 0.984 and the Clopper-Pearson interval 0.587 to 0.998. For the elastic-net specificity (132 of 184), the printed 0.651 to 0.783 is within 0.001 of the Wald interval 0.652 to 0.782 and differs from the Clopper-Pearson interval 0.646 to 0.781. The elastic-net NPV interval, the ensemble sensitivity interval, and several others also do not match a single standard method. The Methods do not name the interval method, so these differences are reported and not asserted as errors.

The AUC interval was checked with the Hanley and McNeil approximation, using the printed AUC 0.874 and the class sizes 11 and 184. That approximation gives 0.739 to 1.009, while the printed interval is 0.808 to 0.936, about half the width. The article does not state its interval method, and the approximation is known to be rough at 11 positive cases. This difference is reported and not counted.

The age row in the Firth-penalized analysis reports an odds ratio of 1.96 with 95% CI 0.78 to 4.96 and p = 0.043 via penalized likelihood ratio test. The Methods define p below 0.05 as statistically significant, and the text calls this result trend-level. Because the stated interval includes 1, the reported p-value and the interval may come from different procedures, and the article does not say which. This is reported as a wording and method question.

The printed p-values for the three Firth odds ratios (0.004 to 0.005) are smaller than the values implied by a Wald test on the printed intervals (about 0.008 to 0.017). The penalized likelihood ratio test is not the same as a Wald test, so this is not treated as a discrepancy.

The Mann-Whitney p-value for age (0.028) cannot be recomputed from the printed medians, interquartile ranges, and means, because the test uses the per-patient values, which are not printed.

The feature-stability section reports a mean pairwise Jaccard similarity of 0.250 and a Kuncheva index of 0.583. The Kuncheva index assumes subsets of equal size, while the fold selection counts are reported as 50.0 plus or minus 30.6, so the index cannot be reproduced from the printed summary. Not counted.

Table 3 lists feature families and SHAP-style contributions without numeric values that can be recomputed, and no check was run on it.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed confusion-matrix counts for two of the four classifiers, one Fisher p-value from Table 1, and the derived Brier baseline. It does not cover the modeling pipeline, the nested cross-validation procedure, the feature-selection code, or the external validity of the findings. The article states that its findings are exploratory and that no external validation was performed, and this report does not assess that conclusion.

The analysis code and Supplementary Tables 1 and 2 were not retrieved, so the feature-selection details and the baseline MRI-timing and treatment tables could not be checked. The article's Table 1 supplement, referenced for additional dataset characteristics, was not cached.

The ensemble and Extra Trees rows were not run through a check kernel. Their printed sensitivity, specificity, balanced accuracy, and NPV values were recomputed in the scratch analysis and agree with the printed values at three decimals, but they are not counted, and their confidence intervals are not counted for the reasons given above.

No figure image was used as a numeric source. The Hanley and McNeil and Wilson comparisons are approximations used to show that the printed intervals are not reproduced by those methods; they are not asserted as the correct intervals.

The verdict is limited to the stated scope. It does not assert that the article's claims are correct or incorrect, and it does not characterize the authors' choices beyond the printed numbers.

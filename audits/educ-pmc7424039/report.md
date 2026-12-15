# Audit Report: Examining the Factor Structure of the Home Mathematics Environment to Delineate Its Role in Predicting Preschool Numeracy, Mathematical Language, and Spatial Skills

- Work ID: `educ-pmc7424039`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2020.01925`
- PMCID: `PMC7424039`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc7424039` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7424039&retmode=xml` (SHA-256: see `source_snapshot.json`)

The study is a cross-sectional psychometric and structural equation analysis of preschool children (Table 2 reports N = 129, mean age 4.71 years) and their parents' home mathematics environment (HME) reports. It compares seven confirmatory factor models of the HME, selects a two-factor bifactor model with 11 retained items, and then regresses three direct assessments (numeracy, mathematical language, and spatial skills) on the HME factors. The source is the JATS XML cached from PMC. The record lists no supplement. Figure 1 and Figure 2 were not used for any value.

## Audited Claims & Verbatim Quotes

The fit-comparison claims in the Results are the anchors for the deterministic checks. The text reads: "the 1-factor model (Δχ 2 = 37.48, df = 1, p < 0.001; ΔAIC > 10, ΔBIC > 10)" and "it did not significantly differ in fit from the 3-factor model (Δχ 2 = 3.60, df = 2, p = 0.165; ΔAIC < 10, ΔBIC < 10)."

The final model's row in Table 4 is the anchor for the third check. The printed row reads "Final model 7a 2-Factor bifactor DHNE + IHNE vs. spatial with 10 items removed 51.53 33 0.021 4465.49 4452.17 0.07 0.03 0.10 0.95 0.92 0.05."

The Methods sentence that defines the comparison test is quoted as the methods quote on each check: "the χ 2 difference test was used to compare nested models where significant χ 2 difference test indicates a worse fit for the more constrained model."

## Deterministic Forensic Verification

Three substantive checks were run, each an exact analytical p-value recomputation from a printed chi-squared statistic and its degrees of freedom. Each returned REPRODUCED_CLEAN.

Check chk-1 used the difference between the one-factor model (Table 4, Model 1, chi-squared 479.31, df 189) and the two-factor Model 3 (chi-squared 441.83, df 188). The printed difference of 37.48 with df 1 reproduces from the two printed rows (derived as 479.31 minus 441.83, and 189 minus 188). The recomputed p-value is about 9.2 times 10 to the power of minus 10, consistent with the printed P less than 0.001.

Check chk-2 used the difference between the two-factor Model 3 and the three-factor Model 5 (chi-squared 438.23, df 186). The printed difference of 3.60 with df 2 reproduces (derived as 441.83 minus 438.23; 188 minus 186). The recomputed p-value is 0.1653, consistent with the printed 0.165.

Check chk-3 used the chi-squared of the final Model 7a, 51.53 with df 33. The recomputed p-value is 0.0210, consistent with the printed 0.021.

Values computed outside the kernel, from printed numbers only. Printed: sample size 129 for age and parent education (Table 2), missing-data share of 4.7 to 7.0 percent (Methods). Derived: the item-level sample sizes of 121, 120, and 123 out of 129 give missing shares of 6.2, 7.0, and 4.7 percent, so the printed range reproduces at both ends. Derived RMSEA from each printed chi-squared, degrees of freedom, and N = 129 with the standard single-group formula: Model 7a 0.066 (printed 0.07), Model 1 0.110 (printed 0.11), Model 3 0.103 (printed 0.10), Model 6 0.089 (printed 0.09). These assume N = 129 and the standard formula, and were not counted as checks. The fit-comparison statements about AIC and BIC differences of more than 10 or less than 10 also reproduce from the printed AIC and BIC columns in Table 4 for the comparisons the text names.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the analysis sequence from item selection and factor comparison to the final bifactor model and the outcome regressions. It describes the reported procedure and does not assert a causal path.

Sensitivity of the fit-comparison conclusions to the printed rounding is small. The Model 3 versus Model 5 difference (3.60 on 2 df) gives p = 0.165 under the exact chi-squared survival function, and any rounding of the printed statistic to two decimals moves that p-value only in the third decimal. The final-model p-value of 0.021 sits at the printed value under the same function. No value was required to be counterfactual to reproduce any printed number checked.

## Falsification Checks & Alternative Explanations

The item-level retention rule (removal of items with non-significant or negative loadings, and removal of items with more than 50 percent "never" responses) is described in the Methods and in the Table 1 column for "never" responses. Items 22 to 24, the three low-use items, show 55.6, 66.7, and 56.6 percent "never" responses, which matches the Methods statement that all three exceeded 50 percent.

The authors note that the bifactor structure was selected in part because the direct and indirect numeracy factors correlate at r = 0.93. The chi-squared differences reproduce, but that does not test whether the selected structure generalizes, and the paper reports only one sample.

Several printed items do not reconcile exactly. They are recorded here and were not counted as findings.

1. Table 3 marks the correlation between mathematical language and spatial skills (r = 0.27) with three asterisks, which denotes P less than 0.001. With at most 129 cases, a two-sided test of r = 0.27 gives a p-value of about 0.002 (derived), which corresponds to two asterisks. The significance decision (P less than 0.01) is unchanged, so this was not counted.
2. The post hoc and structural model coefficients (for example beta = 0.36, p = 0.004; beta = 0.22, p = 0.015) cannot be recomputed because no standard errors, t statistics, or sample sizes for each coefficient are printed. They were not checked.
3. The text reports the model fit statistics CFI = 0.91, TLI = 0.87, RMSEA = 0.07 for the structural model; these are not recomputable from the printed values.

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of the printed chi-squared differences and the final-model chi-squared p-value, and the reproduction of the missing-data range from printed sample sizes. Factor loadings, structural coefficients, and their p-values were not recomputed because no standard errors or raw data were printed. No raw data or supplement was available. The item-level loadings in Table 5 and the RMSEA derivations were not used as checks.

The verdict is REPRODUCED_CLEAN on the three checked rows. The discrepancies above are reported for the record and do not change the verdict, since they were not counted. The verdict makes no statement about whether the home mathematics environment causes differences in preschool skills.

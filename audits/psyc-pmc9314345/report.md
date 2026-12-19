# Audit Report: Analysis of family stigma and socioeconomic factors impact among caregivers of patients with early- and late-onset Alzheimer's disease and frontotemporal dementia.

- Work ID: `psyc-pmc9314345`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-022-16400-2`
- PMCID: `PMC9314345`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc9314345` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9314345&retmode=xml` (SHA-256: `1045ca1d371b6423198ee91b49a3bb5cdb28be127dcf052277248617d7237c7e`)

The target is a cross-sectional study of 151 non-dementia family caregivers in Medellin, Colombia, published in 2022. The caregivers were grouped by the diagnosis of the relative they care for: early-onset Alzheimer's disease (EOAD, n = 45), frontotemporal dementia (FTD, n = 51) and late-onset Alzheimer's disease (LOAD, n = 55). The outcomes are caregiver burden, depressive symptoms, anxiety trait and quality of life, and the main predictor is a family stigma score. The JATS source prints three tables: Table 1 (demographics, with ANOVA F values and chi-squared statistics), Table 2 (socioeconomic categories, with chi-squared statistics) and Table 3 (regression coefficients). The Results text prints three multivariate F tests from Wilks' criterion. The precheck found one figure, one supplement and no retractions.

## Audited Claims & Verbatim Quotes

The Results text states: "family stigma (Wilk’s Λ = 0.52, F (4, 131) = 30, p < 0.001), diagnostic group (Wilk’s Λ = 0.88, F (8, 262) = 2.20, p = 0.028) and behavioral change FBI (Wilk’s Λ = 0.89, F (4, 131) = 4.22, p = 0.003)."

The methods state: "we performed bivariate and multivariate comparisons (ANOVA and chi-squared tests) and multivariate analysis of covariance (MANCOVA)."

Table 1 prints the caregiver age row as "Caregiver's age EOAD 45 46 11.4 11.5 0.000* FTD 51 55 11.6 LOAD 55 58 12.9". Table 2 prints the insurance row as "Insurance company None 0.00% 0.00% 1.82% 19.549 0.003* Sisben (Public) 17.8% 5.88% 3.64%".

## Deterministic Forensic Verification

Seven kinds of printed statistic were examined.

Three multivariate F tests from the Results text were sealed as nhst checks, using their printed numerator and denominator degrees of freedom. Family stigma F(4, 131) = 30 gives p < 0.001, and the recomputed p is below that bound. Diagnostic group F(8, 262) = 2.20 gives p = 0.028, recomputed 0.0278. Behavioral change F(4, 131) = 4.22 gives p = 0.003, recomputed 0.0030. All three reproduce at the printed precision and were sealed as REPRODUCED_CLEAN.

Five one-way ANOVA F values in Table 1 were recomputed from the printed group sizes, means and standard deviations (n = 45, 51, 55; the FAST row uses n = 44 for EOAD). Their denominator degrees of freedom are derived as N minus k (148, or 147 for FAST), because they are not printed. Each printed F lies inside the range produced by the half-unit rounding of the printed means and standard deviations: age 10.70 to 15.52 (printed 11.5), education 6.52 to 7.42 (printed 6.87), children 0.62 to 0.72 (printed 0.64), FBI 3.74 to 3.97 (printed 3.81), and FAST 4.16 to 4.52 (printed 4.35). These five were not sealed because the nhst kernel must bind a printed df, and these df are not printed.

Nine chi-squared statistics in Tables 1 and 2 were recomputed with degrees of freedom derived from the table dimensions (three diagnostic groups times the number of categories minus one). Eight reproduce within the printed rounding: caregiver gender 3.06 (p 0.217), marital status 5.03 (0.540), employment in Table 1 14.6 (0.148), patient's behavior 7.56 (0.272), cared for another relative 7.24 (0.027), insurance 19.549 (0.003), employment in Table 2 14.589 (0.148), and housing 12.561 (0.014). They were not sealed for the same binding reason as the ANOVA values. The ninth, who helps to provide care (15.596, df 8), gives p 0.0485 against the printed 0.046. This is recorded below as a discrepancy and is not counted.

Table 3 was not sealed. Its residual degrees of freedom are not printed, so the coefficient, standard error and confidence-interval algebra cannot be run, and the column headers are garbled in the source. The odds ratios in the text (1.11, 1.10 and 1.23) are attributed to logistic regressions whose outputs are not printed, so they cannot be recomputed from the printed values.

Rows run: 3 text F tests, 5 Table 1 ANOVA F values, 9 chi-squared statistics, 3 odds ratios and Table 3. Rows sealed: 3 (all three text F tests, all REPRODUCED_CLEAN). The sealed checks are the substantive basis for the verdict.

Discrepancies recorded but not counted. First, the who-helps-to-provide-care p-value (15.596) is printed as 0.046, and the recomputed value with df 8 is 0.0485. The significance decision is unchanged at alpha 0.05. Second, two rows of Table 2 (cared for another relative, and who helps to provide care) reproduce their FTD percentages with a denominator of 50, while the printed FTD n is 51 and every other FTD row in Table 2 reproduces with 51. Because the paper does not disclose an exclusion, this is recorded rather than counted as a finding. Third, Table 1 prints the EOAD male caregiver share as 22.00%, while the female share is 77.80% and the count of 10 out of 45 gives 22.2%; the pair sums to 99.8, and this single cell is recorded as a discrepancy. Fourth, the ANOVA F of 4.35 for FAST gives p = 0.0146 when recomputed at df 147, against the printed 0.014. The significance decision is unchanged.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The verdict rests on the three sealed F tests, so the relevant sensitivity is whether each printed F and p pair is internally consistent at its printed precision. For Wilks' F(4, 131) = 30, a p below 0.001 is consistent across the printed precision, so no rounding change alters the decision. For F(8, 262) = 2.20, a half-unit change in the printed F (2.195 to 2.205) moves the recomputed p between 0.0275 and 0.0282, which contains the printed 0.028. For F(4, 131) = 4.22, the same change (4.215 to 4.225) moves p between 0.00300 and 0.00305, which contains the printed 0.003. The significance decisions at alpha 0.05 are the same in every case.

The two unsealed items that could in principle change a decision were tested in the same way. For the who-helps chi-squared (15.596, df 8), the printed p of 0.046 would require a statistic of about 15.76, which is outside the printed precision of 15.596; the recomputed p of 0.0485 remains below 0.05. For the FAST ANOVA, the printed p of 0.014 would require a statistic of about 4.36 or more, which is outside the printed precision of 4.35 (at most 4.355, giving p of 0.0145); the recomputed p remains below 0.05. Neither changes a decision at alpha 0.05, so neither alters the headline result.

## Falsification Checks & Alternative Explanations

The alternatives the paper does not rule out were considered for each sealed check. The degrees of freedom are printed for every sealed F test, so no alternative df was substituted. The F tests use the Wilks' criterion, and the paper does not state the exact multivariate test variant, so the recomputation checks only that the printed F, df and p are mutually consistent. It cannot confirm which multivariate model produced them.

For the unsealed chi-squared statistics, the alternative explanations are the df convention and the missing-response handling. The FTD denominator of 50 in two Table 2 rows is consistent with one FTD caregiver missing those items. The paper does not state missing-response handling, so the FTD n = 50 pattern is recorded as a discrepancy rather than resolved. A different df for the who-helps test (for example 10 rather than 8) would give a different p-value; the paper does not state its df convention, so this alternative remains open.

## Limitations & Scope of Verdict

The verdict covers the three multivariate F tests printed in the Results text, which are sealed, and the printed Table 1 and Table 2 statistics, which were recomputed but not sealed. It does not cover Table 3 coefficients, the odds ratios, or the Supplemental Table 1 analyses; the supplementary Word file was listed in the S3 manifest but was not retrieved. The sample is 151 caregivers from one Colombian clinical cohort, and the paper states the analysis was exploratory with no multiplicity correction. The findings reported here concern whether the printed statistics are arithmetically consistent. They do not assess whether the model specification or the causal reading in the Discussion is appropriate. The audit makes no statement about how the figures were produced and draws no conclusion beyond the printed arithmetic.

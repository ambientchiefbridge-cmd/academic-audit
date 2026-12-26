# Audit Report: Increasing STEM career interest: The role of out-of-school time STEM programs designed for underrepresented minorities.

- Work ID: `psyc-pmc12594387`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0336418`
- PMCID: `PMC12594387`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12594387` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12594387&retmode=xml` (SHA-256: `87e9203d646c18f41a4361fdeb3ba11519b5309544f357b27ab5e33aa322ac44`)

The article reports a cross-sectional survey of college students. The Methods state that the sample consisted of "responses from 15,725 students of 592 instructors at 119 institutions", and that the logistic regression analysis used 14,176 students after multiple imputation. The outcome is interest in a STEM career at the end of high school. The main predictor is attendance at a general population STEM program or at a program designed for underrepresented minority (URM) students.

Two tables carry printed counts or statistics that can be recomputed: Table 1 (participant demographics, with counts and percentages) and Table 6 (logistic regression results for Models 1 and 2, with odds ratios, 95% confidence intervals, standard errors and p-values). Table 5 gives participation percentages with group sizes but no printed counts. Tables 2, 3 and 4 list careers, programs and variable definitions. The supplementary tables S1 to S4 and the supporting PDF were not retrieved, so the Model 3 comparison and the interaction models are outside this audit.

## Audited Claims & Verbatim Quotes

Claims checked against the tables:

- Table 1 counts and percentages for race/ethnicity, gender and first-generation status. The methods sentence reads: "Sample characteristics were averaged across the imputed datasets, as shown in Table 1".
- The stated sample total, "15,725 students", against the Table 1 blocks.
- Table 6, Model 2, URM row: "URM STEM program vs. No program 2.41 (1.94,3.01) 0.11 <0.001". The abstract states that URM program attendance gave "2.4 times the odds of reporting an interest in a STEM career at the end of high school".
- Table 6, Model 2, general population row: "1.31 (1.19, 1.43) 0.05 <0.001". The text states "only 1.3 times the odds".
- The 20 odds ratios in Table 6, Models 1 and 2, each with its printed interval and p-value.

The narrative percentages in the Results (23%, 10%, 13%, 46% and 7% for race/ethnicity; 54% and 46% for gender; 45%, 53% and 2% for first-generation status) repeat the Table 1 values and reproduce from the printed counts.

## Deterministic Forensic Verification

Rows run: 23 (3 Table 1 blocks covering 11 printed rows, and 20 Table 6 odds ratios). Rows sealed: 23. Verdict of each sealed check: pass (REPRODUCED_CLEAN).

Table 1 (`contingency`, one check per block, denominator 15,725 from the text, percentages at 0 decimals):

- Race/ethnicity (6 rows, `chk-t1-race-block`). Derived unrounded percentages: Hispanic 23.36, Black 9.99, Asian or Pacific Islander 12.62, White 45.55, Native American/Alaskan Native/multiracial/other 7.17, Missing 1.31. All six printed values reproduce.
- Gender (2 rows, `chk-t1-gender-block`). Derived: Female 54.13, Non-female 45.87. Both reproduce.
- First-generation status (3 rows, `chk-t1-firstgen-block`). Derived: First generation 44.75, Not first generation 53.08, Missing 2.17. All three reproduce.

Count sums (derived, not kernel checks): the gender and first-generation blocks each sum to 15,725, equal to the stated sample. The race/ethnicity block sums to 15,724. This is one below the stated total and is recorded in the falsification section below.

Table 6 (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, decimals 2, reported p with its printed decimals): all 20 odds ratios pass. The midpoint of each printed interval on the log scale is compared with the printed odds ratio, allowing half a unit of rounding on the ratio and on each limit, and each printed p-value is compared with the decision its interval implies. Two rows sit close to a threshold and are discussed in the sensitivity section: Model 2 Black and Model 2 URM.

Table 6 p-values (derived, not sealed). The printed table gives odds ratios and standard errors on the log scale, not the coefficients. The kernel for regression parameters needs the coefficient and its standard error on the same scale, so it was not applied. Instead, p was recomputed from each odds ratio and standard error, with rounding bounds on both. Every printed p-value falls inside its computed range. The pooled degrees of freedom for the multiply imputed estimates are not stated, so a normal reference was used and the ranges are approximate.

Table 5 (derived, not sealed). Table 5 has no overall row and no printed counts. Pooling the three splits gives an implied URM participation of 4.49% from race/ethnicity (n = 15,518 with the Missing group excluded), 4.08% from gender (n = 15,725), and 4.00% from first-generation status (n = 15,383). Rounding ranges of each split overlap, with a common range of 3.99% to 4.50%. Conservation was not sealed because the paper does not state whether the percentages are weighted, although it describes the sample as nationally representative, and because no overall row is printed. Every row of Table 5 sums to 100 except Non-female (3 + 50 + 46 = 99), which the table note attributes to rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1. The race/ethnicity counts sum to 15,724 against 15,725. The sum would reach 15,725 if one printed count were one higher, for example White at 7,163 instead of 7,162. Doing so leaves that row at 46% (7,163 / 15,725 = 45.56%), so the percentages do not discriminate between these explanations. The methods state that Table 1 values were averaged across imputed datasets. Six values each rounded to the nearest integer can differ from 15,725 by up to three, so the one-unit difference is within what that rounding allows.

Table 6, Model 2, Black. The printed odds ratio is 0.83, with limits 0.69 and 0.98. The geometric midpoint of the printed limits is 0.8223, which rounds to 0.82, so the printed 0.83 is reachable only when the unrounded limits sit in the upper part of their rounding intervals (for example 0.694 and 0.9845 give 0.8266). The kernel accepts this because each printed value carries its own half-unit tolerance. The p-value is also at the edge. The central value from the printed odds ratio and standard error (0.83 and 0.09) is 0.038, which would round to 0.04. The printed 0.03 is reproduced with odds ratio 0.825, standard error 0.0875 and limits 0.69498 and 0.97934 (rounding to 0.69 and 0.98), which give p = 0.028. Under every combination in the rounding bounds, p lies between 0.024 and 0.058, so the decision at alpha 0.05 is unchanged.

Table 6, Model 2, URM. The printed odds ratio is 2.41, with limits 1.94 and 3.01. The geometric midpoint of the printed limits is 2.4165, which rounds to 2.42. The printed 2.41 requires unrounded limits in the lower part of their intervals; 1.935 and 3.005 give 2.4114. The text rounds this value to "2.4 times", which is consistent.

For all other rows, the geometric midpoint of the printed interval lies within half a unit of the printed odds ratio, and every printed p-value lies inside the recomputed range.

## Falsification Checks & Alternative Explanations

- Averaging across imputations. The race/ethnicity one-unit difference is explained by the stated averaging of Table 1 values over imputed datasets. The gender and first-generation blocks both sum exactly to 15,725, so the averaging statement does not account for them, but it does not make them inconsistent either.
- Sample size used in the models. Table 6 reports N = 14,176, which the text states is the analysed sample after persistent missingness. The Table 1 denominators are 15,725. The two figures describe different analyses and are not compared directly.
- Weighting. The paper describes the sample as nationally representative but does not say whether percentages or regressions were weighted. Conservation of weighted means and percentages was therefore not tested. If weights were applied, the Table 5 split comparison and the Table 1 percentages would need a different denominator, and the implied overall values given above would not apply.
- Degrees of freedom. The pooled degrees of freedom for multiply imputed logistic regression are not stated. This is recorded as an unstated model parameter, and the p-value ranges above use the normal reference for that reason.
- Text claims not sealed. The text reports a 1.9 odds ratio for URM against general population programs (Supplementary Table S1). That table was not retrieved and the value was not checked. The predicted probabilities for Figure 1 (for example 27%, 32%, 42%, 44%, 33% and 29%) are model-based and depend on covariate values that are not printed, so they cannot be recomputed from the printed tables.
- Prior work numbers in the Introduction and Discussion (for example the 97%, 61% and 20% figures for the RISE program) refer to other studies and are outside this paper's data.

## Limitations & Scope of Verdict

The verdict covers the printed values of Table 1 and Table 6 and the text statements that repeat them. It does not cover the supplementary tables S1 to S4 (not retrieved), the microdata or survey instrument (not downloaded), Figure 1 (read from the text only), or Table 5 beyond the derived implied values reported above. The design, the measures, the self-reported program attendance, and the causal reading of the odds ratios are not assessed. The REPRODUCED_CLEAN verdict means that the sealed checks reproduce from the printed values; it does not mean that the estimates would hold under other specifications. Two Table 6 rows (Model 2 Black and Model 2 URM) reproduce only at the edges of their rounding intervals, and the verdict depends on the half-unit tolerance applied to the printed values.

# Audit Report: A multinational, multicentre study on the psychological outcomes and associated physical symptoms amongst healthcare workers during COVID-19 outbreak.

- Work ID: `psyc-pmc7172854`
- Track: `psych-behavior`
- DOI: `10.1016/j.bbi.2020.04.049`
- PMCID: `PMC7172854`
- Journal: Brain, behavior, and immunity (2020)

## Target Work & Canonical Source Anchors

The target is a cross-sectional questionnaire study of 906 healthcare workers from five hospitals in Singapore (n = 480) and India (n = 426), surveyed between February 19 and April 17, 2020. Outcomes were DASS-21 depression, anxiety and stress subscales and an IES-R post-traumatic stress disorder screen. The audit used the full-text JATS XML of the article as the canonical source:

- `pmc_pmc7172854` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7172854&retmode=xml` (SHA-256: `0907659338107ee3e7f7636ba0245ac626cbc0538a13e459f16ee4351d657a85`)

Three tables were used: Table 2 (country comparison of outcome prevalence), Table 3 (univariate comparison by any physical symptom), and Table 4 (linear regressions of each symptom on each psychological score, N = 906; the printed adjusted R-squared values are consistent with one predictor). The Methods name Pearson chi-square (or Fisher exact) tests for categorical variables, Student t-tests for continuous variables, and linear and multivariable logistic regression. No raw participant data were available, so every value below is either printed in the article or derived from printed values.

## Audited Claims & Verbatim Quotes

The Table 2 p-value for depression is printed as a country difference:

> "Depression 96 (10.6%) 43 (9%) 53 (12.4%) 0.089"

The Table 3 comparison of female proportions and the Table 3 age comparison are printed as:

> "Female Gender 371 (61.4%) 212 (70.2%) 0.009"

> "Age 31.40 (±9.4) 29.2 (±9.4) 0.001"

The Table 4 regression row for throat pain is printed as:

> "Throat pain 272 (30%) 0.026 0.025 0.292* (0.176, 0.408)"

The abstract states the logistic-regression results, including a p value for stress that is discussed under falsification below:

> "stress (OR 3.06, 95% CI 1.27-7.41, p = 0.13), and PTSD (OR 2.20, 95% CI 1.12-4.35, p = 0.023) remained significantly associated with the"

The Methods sentence used for the test-family falsification field reads: "Pearson’s chi-square test (or Fisher’s Exact Test, where appropriate) was used to evaluate categorical variables."

## Deterministic Forensic Verification

Eleven checks were run. Each printed p value was recomputed from the printed 2x2 counts with scipy 1.18.1 (`chi2_contingency`, `correction=False`), and the result was compared with the printed three-decimal value. Each Table 4 row was checked by computing the standard error from the printed 95% interval, then t, then R-squared = t^2/(t^2 + 904), and adjusted R-squared from the printed R-squared.

Table 2, country comparison (rows Singapore 480 and India 426; printed counts are the source of every derived value):

- Depression: recomputed Pearson p = 0.0891 (chi2 = 2.890), printed 0.089. Matches.
- Anxiety: recomputed p = 0.2539 (chi2 = 1.302), printed 0.254. Matches.
- Stress: recomputed p = 0.0672 (chi2 = 3.351), printed 0.067. Matches.
- Post-traumatic stress disorder: recomputed p = 0.8981 (chi2 = 0.016), printed 0.898. Matches.

Table 3, symptom comparison (rows any symptom 604 and none 302):

- Female: recomputed p = 0.00934, printed 0.009. Matches.
- Married: recomputed p = 0.0998, printed 0.100. Matches.
- Stress (41 of 604 versus 6 of 302): recomputed p = 0.00213, printed 0.002. Matches.
- PTSD (56 of 604 versus 11 of 302): recomputed p = 0.00227, printed 0.002. Matches.
- Age (31.40 with SD 9.4 in n = 604; 29.2 with SD 9.4 in n = 302), supplementary and not one of the eleven counted checks: derived pooled two-sample t = 3.321 and p = 0.00093, printed 0.001. Across the rounding bounds of the printed means (SDs held at 9.4) p ranges from 0.00069 to 0.00125; varying the SDs between 9.35 and 9.45 as well widens the range to 0.00065 to 0.00132. Every value rounds to 0.001. Matches.

Supplementary arithmetic, not counted as checks: the printed multivariable logistic odds ratios were back-calculated from their printed intervals. Depression (OR 2.79, 95% CI 1.54-5.07) gives a Wald p of 0.0007, anxiety (OR 2.18, 1.36-3.48) gives 0.0011, and PTSD (OR 2.20, 1.12-4.35) gives 0.0227, which round to the printed 0.001, 0.001 and 0.023. The unadjusted female-gender odds ratio computed from the Table 3 counts is 0.676 (95% CI 0.503-0.909), which matches the printed 0.68 (0.50-0.91). Its Wald p is 0.0095, which rounds to the 0.010 given in the Results text, while Table 3 prints 0.009 (the Pearson value). The comorbidity odds ratio from the Table 3 counts is 2.871 (95% CI 1.942-4.243), matching the printed 2.87 (1.94-4.24).

Table 4, linear regressions (n = 906, df = 904):

- Throat pain, IES-R: derived SE 0.0591, t = 4.94, R-squared 0.0263 (rounding-bound range 0.0260 to 0.0266), printed 0.026. Derived adjusted R-squared 0.0249, printed 0.025. Matches.
- Insomnia, IES-R: derived SE 0.0558, t = 9.59, R-squared 0.0923 (range 0.0914 to 0.0932), printed 0.092. Derived adjusted R-squared 0.0910, printed 0.091. Matches.
- Anxiety, IES-R: derived SE 0.0540, t = 12.02, R-squared 0.1377 (range 0.1364 to 0.1390), printed 0.137. Derived adjusted R-squared 0.1360, printed 0.136. Matches.

Across all Table 4 rows the CI midpoint equals the printed beta to within 0.0015, and every starred coefficient has a CI that excludes zero, while the unstarred coryza coefficient in the IES-R block has a CI that includes zero. The star level (single versus double asterisk) does not always match the footnote, as noted below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the audit path: printed counts or printed beta and interval enter, a derived statistic is computed, and the derived value is compared with the printed value at its printed precision. For the contingency checks the sensitivity question is which test produced the printed p. The uncorrected Pearson value matches all eight printed p values. The Yates-corrected values are larger for every comparison (for example depression 0.1114 and female 0.01154), and the Fisher exact values are 0.1046 for depression and 0.0728 for stress, against printed values of 0.089 and 0.067. The printed values therefore correspond to the Pearson test named in the Methods, not to the corrected or exact alternatives.

For the regression checks the sensitivity question is how much the printed rounding could move the result. Varying beta and each CI bound by plus or minus 0.0005 moves the implied R-squared by at most 0.0003 (throat pain), 0.0009 (insomnia) and 0.0013 (anxiety) across the three rows checked, and each resulting range overlaps the printed three-decimal value. A counterfactual R-squared that would reproduce the printed value requires the printed interval to be consistent with the printed R-squared; in the three checked rows it is.

Values in this section were computed by the auditor. Printed values are those in Tables 2 to 4 and the abstract. Derived values are the recomputed p values, t statistics, standard errors, R-squared and adjusted R-squared. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

Alternative explanations for each reproduced p value were tested. The two alternatives the Methods allow, a Yates continuity correction and a Fisher exact test, were recomputed for each contingency row. Neither reproduces every printed value: the Yates values are larger in all eight comparisons, and the Fisher values differ from the printed values at the printed precision in seven of the eight comparisons (the Table 3 PTSD comparison is the exception). The uncorrected Pearson test is the only one of the three that matches all eight printed p values, and the Methods quote names it.

The Table 4 Joint/muscle pain row did not reproduce at the stated sample size and is recorded here as a discrepancy, not as a finding. Its four printed R-squared values (0.101, 0.087, 0.062, 0.072) are about 1.9 times the values implied by its printed betas and intervals at n = 906 (0.0546, 0.0467, 0.0327, 0.0382). The printed intervals are internally consistent with R-squared at a denominator of about 464 to 467 (n about 466), and the printed adjusted R-squared values (0.099, 0.085, 0.060, 0.070) match that n exactly, while they do not match n = 906. A subsample of roughly 466 participants would explain all four blocks, but the article does not disclose one. Because the mismatch disappears under an alternative denominator that the paper does not rule out, it is not counted as a finding.

Other discrepancies noticed and not counted:

- Abstract and Results give the stress odds ratio p as 0.13 (OR 3.06, 95% CI 1.27-7.41). The printed interval excludes 1, and the Wald p implied by the interval is 0.0129, which rounds to 0.013. The text describes stress as significantly associated. The printed 0.13 is a single-cell value that the interval and the text contradict, so it is recorded here and not counted.
- The Results text gives the female-gender p as 0.010 (OR 0.68, 95% CI 0.50-0.91). Table 3 prints 0.009, which matches the recomputed Pearson value 0.00934. The difference does not change the significance decision.
- Table 3 prints 12.0% for the no-symptom group with comorbidity. The count 36 of 302 gives 11.92%. The difference is 0.08 points, below the 0.2-point tolerance, so it is not counted.
- Table 4 prints the nausea/vomiting DASS-Anxiety upper CI bound as "875" (no decimal point) in place of 0.875, which is a printed truncation; the R-squared values in that block were not affected.
- Several Table 4 stars are single asterisks (p < 0.05) where the printed intervals imply p < 0.001 (for example throat pain, IES-R, t = 4.94). The footnote rule is not a change in the significance decision, so it is not counted.

## Limitations & Scope of Verdict

The verdict covers the printed contingency tables (Tables 2 and 3) and three rows of the single-predictor regression table (Table 4). The printed age comparison and the printed logistic odds ratios were recomputed as supplementary arithmetic, and are not counted among the checks. The audit did not recompute the multivariable logistic regressions, because covariate-level data are not printed, and did not recompute the Table 4 rows beyond the three checked. The Joint/muscle pain row and the stress odds-ratio p value are recorded as discrepancies. The verdict does not extend to the raw data, to the supplement, or to the classification thresholds for DASS-21 and IES-R, which the article describes but does not reproduce.

Summary of verdict scope: the printed statistics in the checked tables are internally consistent within printed rounding. The checks establish arithmetic consistency of those printed values, not the validity of the design or the conclusions.

# Audit Report: Coverage of insecticide-treated mosquito nets in preschool consultations and factors associated with non-use of insecticide-treated mosquito nets among children in the Democratic Republic of Congo: A base population cross-sectional study

- Work ID: `educ-pmc13196968`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0345190`
- PMCID: `PMC13196968`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc13196968` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13196968&retmode=xml` (SHA-256: `dccdee239fb7cad9a70fd91d647ee06c1bce92cbbe7917cf6699b2ef7bcfc246`)

The target is a 2026 PLOS ONE analytical cross-sectional study. Data were collected from 1 July to 30 August 2025 in 156 health facilities providing preschool consultations across six provinces of the Democratic Republic of the Congo. The analysed sample is 1,247 guardian and child pairs, with children aged 6 to 59 months. Of these, 779 households reported an insecticide-treated net (ITN) received during consultations, and 747 of those children slept under a net the night before the survey, leaving 32 non-users. The bivariate comparison of non-users with users is printed in Table 3, and the univariate and multivariate logistic models are printed in Table 4. Figure 1 reports a coverage comparison with a log-rank test. The figure image was not read for this audit.

Provenance labels used below: P marks a value printed in the JATS tables or text. D marks a value computed by this audit from printed counts. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

The Results text states that non-use was more frequent among parents living without a partner (p < 0.001), among those with a low level of education (p = 0.016), and among those with low income (p = 0.009). The printed Table 3 rows that carry these values are quoted in the proof anchors for the two checks in this bundle. The education row prints 29 non-users (90.6%) and 600 users (80.3%) at the low level, and 3 non-users (9.4%) and 147 users (19.7%) at the high level, with p = 0.016. The income row prints 30 non-users (93.8%) and 625 users (83.7%) at the low level, and 2 non-users (6.3%) and 122 users (16.3%) at the high level, with p = 0.009. Both p-values are P values.

The Methods state that associations were assessed using the chi-square test for categorical variables, Student's t-test for normally distributed continuous variables, and the Mann-Whitney U test for non-normally distributed continuous variables. The sample-size and significance threshold are stated as p < 0.05.

## Deterministic Forensic Verification

Two checks were run with the contingency kernel. Each uses a two-by-two table whose rows are the non-use and use groups and whose columns are the two categories of the factor. The row totals 32 and 747 match the printed group sizes, and the column totals (D) are 629 and 150 for education and 655 and 124 for income.

Education, table [[29, 3], [600, 147]], printed p = 0.016 (P):
- Pearson chi-square without continuity correction: chi2 = 2.095 (D), p = 0.148 (D).
- Pearson chi-square with Yates continuity correction: p = 0.223 (D).
- Fisher exact test, two-sided: p = 0.175 (D). One-sided: p = 0.106 (D).
- Likelihood-ratio G test: p = 0.117 (D).
- Wald test on the crude odds ratio: OR = 2.368 (D), z = 1.405 (D), p = 0.160 (D).

Income, table [[30, 2], [625, 122]], printed p = 0.009 (P):
- Pearson chi-square without continuity correction: chi2 = 2.330 (D), p = 0.127 (D).
- Pearson chi-square with Yates continuity correction: p = 0.201 (D).
- Fisher exact test, two-sided: p = 0.145 (D). One-sided: p = 0.092 (D).
- Likelihood-ratio G test: p = 0.089 (D).

The printed p-values carry three decimals. The rounding interval for 0.016 is [0.0155, 0.0165), and the interval for 0.009 is [0.0085, 0.0095) (D). A chi-square statistic with one degree of freedom would need to be about 5.80 for the education row and about 6.82 for the income row to give the printed values (D). The recomputed statistics are 2.095 and 2.330. Neither printed value falls within any of the recomputed tests above, and the difference is far larger than rounding. Both printed p-values are below 0.05, while every recomputed two-sided test is above 0.05, so the significance decision changes for both rows.

A wider arithmetic check covered Tables 1 to 3. Every printed percentage was recomputed from its printed count and denominator and rounded to one decimal place. All reproduce except the dry-season use cell in Table 3 (see the discrepancy list below). Table 1 category counts sum to 1,247 in each block. Table 2 reason counts sum to 468 for non-owners and to 747 for users. Table 3 group totals sum to 32 and 747 for each factor, except the season block, which is discussed below. Table 3 text claims of p < 0.001 for marital status and for community sensitization reproduce from the printed counts (D: p = 6.7e-7 and p = 3.5e-23).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a direct recomputation from the printed counts. The counts are integers, so no count-rounding bounds apply to the two checks. The only rounding involved is the one-decimal percentages and the three-decimal p-values. Holding the printed counts fixed, the chi-square statistic needed to produce the printed education p-value is about 5.80, against 2.095 recomputed. The equivalent statistic for the printed income p-value is about 6.82, against 2.330 recomputed (D). The printed odds ratio for education, 2.37, matches the crude odds ratio from the counts (2.368, D), and its printed upper confidence limit of 7.88 matches the Woolf interval from the counts (upper limit 7.881, D). The printed lower limit of 1.12 does not match the counts, which give 0.712 (D).

The printed income odds ratio in Table 4 is 1.71, while the crude odds ratio from Table 3 is 2.928 (D), with a Woolf interval of 0.691 to 12.41 (D). The two values do not match, and this is reported only as a discrepancy.

Season cell. Table 3 prints 259 dry-season users, but also prints 79.5% for that cell. Against the column total of 747, 79.5% implies 594, and the only integer within the rounding interval [79.45%, 79.55%) of 747 is 594 (D). The printed counts 153 and 259 sum to 412, not 747, while 153 and 594 sum to 747. This is treated as a single-cell typographical error and is not counted as a check. With 594, the season row reproduces the text claim of p < 0.001 (D: chi-square p = 2.8e-14).

## Falsification Checks & Alternative Explanations

Each DECISION_P_MISMATCH check was run against its required falsification fields.

- Model adjustment. Table 3 is a bivariate comparison without covariates, and no adjusted p-value is printed for these two rows. The Table 4 univariate education odds ratio reproduces from the Table 3 counts (P 2.37, D 2.368), which indicates the same data basis, but the Table 4 univariate income odds ratio does not (P 1.71, D 2.93). A different model therefore does not explain the Table 3 p-values for these rows, since the counts themselves, not a model, produce the recomputed values.
- Tailedness. Both one-sided and two-sided tests were computed. The one-sided Fisher values (0.106 for education and 0.092 for income) also do not match the printed values.
- Methods statement. The Methods name the chi-square test for categorical variables. The chi-square and Fisher tests above are the tests the Methods name or the standard alternatives for small expected counts.

Alternative explanations that could not be tested. A different denominator, such as the full 1,247 sample, cannot be tested for these rows, because Table 3 is restricted to the 779 ITN owners and no matching education or income counts for that restricted set are printed. A decimal-place transcription difference is a possible explanation for the education value: the Wald p-value from the crude odds ratio is 0.160 (D), which is ten times the printed 0.016. The Results text repeats 0.016, so the paper cannot be used to determine which value was intended.

Discrepancies seen but not counted. These are listed for the record and were left out of the checks, following the rules in the brief.
- Housing p. Printed 0.017. Pearson p = 0.021, two-sided Fisher p = 0.028 (D). The one-sided Fisher p is 0.0166 (D), which rounds to the printed value. The decision is unchanged.
- Occupation p. Printed 0.237. The one-sided Fisher p is 0.2369 (D), which matches. The two-sided Fisher p is 0.465 (D). The decision is unchanged. The Methods do not disclose one-sided testing.
- Child's age p. Printed 0.009. A pooled Student t-test from the printed means and standard deviations gives t = 4.45 and p < 0.001 (D). Welch gives p = 0.0005 (D). The decision is unchanged.
- Age at ITN receipt p. Printed 0.241. Pooled t-test gives p = 0.125 (D). The decision is unchanged.
- Mother's age p. Printed 0.460. Pooled t-test gives p = 0.448 (D). The gap is below 0.2 point, so it is not counted.
- Table 1 season block. The rainy and dry counts (614 and 633) sum to 1,247, but the heading refers to ITN acquisition season, which exists only for the 779 owners.
- Table 4 confidence intervals. Wald intervals for an odds ratio are symmetric on the log scale. Several printed intervals are not, for example the adjusted odds ratio of 4.57 (2.72 to 8.66), whose log-scale midpoint is 4.85 (D). The regression_consistency kernel does not treat such rows as substantive without a printed standard error or test statistic, so they are not counted.
- Table 4 education p. The adjusted education p of 0.959 and the CI-implied value of about 0.84 (D) differ, and the decision is unchanged.

## Limitations & Scope of Verdict

The verdict covers two bivariate p-values in Table 3, for the education and income rows, and the counts those p-values are computed from. The verdict is provisional, as the brief requires for a finding of this kind. The multivariable models in Table 4 were not reproduced, because the paper's raw data are not available in this audit. Figure 1 was not read, and the supplementary database (S1 File, XLSX) was not retrieved, so no microdata were checked. The checks do not assess the causal interpretation, the sampling design, or the choice of covariates. The audit makes no statement about intent. Its only claim is that the printed p-values for the two rows do not reproduce from the printed counts under the tests the Methods name or the standard alternatives.

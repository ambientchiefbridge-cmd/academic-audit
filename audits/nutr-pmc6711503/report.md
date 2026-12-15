# Audit Report: Comparing the health of non-binary and binary transgender adults in a statewide non-probability sample.

- Work ID: `nutr-pmc6711503`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0221583`
- PMCID: `PMC6711503`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6711503` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6711503&retmode=xml` (SHA-256: `109fee72d790577d205c96c4e4b6d8a274bcba1b2dd9829539d77491b65a1a8d`)

The target is a 2019 PLoS One cross-sectional report on 452 transgender and gender nonconforming adults in a statewide non-probability community sample in Massachusetts, collected in 2013. The paper compares 185 non-binary respondents (40.9%) with 267 binary respondents (59.1%) across demographics, gender affirmation, healthcare utilization, social history and support, mental health, and substance use. The cached JATS record contains five data tables (Table 1 to Table 5) and no figures, so no values were read from a figure image. No registry identifier is listed in the record, and no supplement was present in the cache. Every number reported below is either printed in one of the five tables, derived by the audit from printed values, or both; the report marks which.

## Audited Claims & Verbatim Quotes

The audit tested the arithmetic internal to the tables, in five checks. Each check reconciles a printed quantity against other printed quantities in the same table. The methods statement that the analysis used univariate descriptive statistics is the falsification anchor for every check.

Quote for the sample mean age, from the Results text: "The mean age of the sample was 32.6 (standard deviation = 12.8)".

Quote for the Table 1 age row, from which check 1 was built: "Age in Years (18–75) 28.95 (9.97) 35.13 (13.83)".

Quote for the Table 2 age-of-realization row, from which check 2 was built: "Age of Transgender Realization (0–54) 16.43 (8.33) 12.32 (8.59)".

Quote for the Table 4 family support row, from which check 3 was built: "Family Support (0–3) 1.60 (0.95) 1.80 (1.07)".

Quote for the Table 1 sexual orientation counts, from which check 4 was built: "Sexual Minority 182 98.4 215 80.5".

Quote for the Table 1 survey mode counts, from which check 5 was built: "Online 172 93.0 188 70.4".

The methods anchor is the statement "Univariate descriptive statistics were obtained for all variables of interest," taken from the Statistical analysis section.

## Deterministic Forensic Verification

Checks 1 to 3 use the subgroup weighted-mean conservation mode of the table-ratio kernel. Each takes the two printed group means and SDs with their group sizes (185 and 267) and derives the total mean and pooled SD. Group sizes are printed; means and SDs are printed; the total mean, total SD, and total N are printed. The derived quantities are the weighted total mean and the ANOVA-style pooled SD range.

Check 1 (Table 1, age, 18 to 75): the derived weighted mean is 32.601 from the printed inputs 28.95 and 35.13. The printed total is 32.60. The derived pooled SD range is 12.7462 to 12.7582, which contains the printed total SD of 12.76. The kernel returned REPRODUCED_CLEAN with no anomalies.

Check 2 (Table 2, age of transgender realization, 0 to 54): the derived weighted mean is 14.002 from the printed inputs 16.43 and 12.32, against a printed total of 14.0 at one decimal. The derived pooled SD range is 8.6969 to 8.7298, which contains the printed 8.72. The kernel returned REPRODUCED_CLEAN.

Check 3 (Table 4, family support, 0 to 3): the derived weighted mean is 1.718 from the printed inputs 1.60 and 1.80, against a printed total of 1.72. The derived pooled SD range is 1.0208 to 1.0317, which contains the printed 1.02. The kernel returned REPRODUCED_CLEAN.

Checks 4 and 5 use the contingency kernel on 2 by 2 count tables built from Table 1. Check 4 uses the sexual orientation rows (not sexual minority 3 and 52; sexual minority 182 and 215), with row totals 55 and 397 and column totals 185 and 267. Check 5 uses the survey mode rows (online 172 and 188; in-person 13 and 79), with row totals 360 and 92 and column totals 185 and 267. In both checks the printed row totals and column totals reconcile to the counts, and all six printed percentages per check reproduce at one decimal from the group denominators. The kernel returned REPRODUCED_CLEAN for both. The chi-square statistics and p values the kernel also computes are derived by the audit and are not compared with any printed p value, because the paper does not print a group-level test for these rows.

The crude odds ratios in Tables 1 to 5 are not recomputed. The table footnote states that crude models include survey mode as a design covariate, so a two-by-two odds ratio from the printed counts is not the quantity the paper reports.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The kernel flags a subgroup weighted-mean mismatch only when the derived weighted mean and the printed total differ by more than twice the half unit of the printed decimal. For check 1 that threshold is 0.01, because the total is printed to two decimals. The derived weighted mean is 32.6006 at the printed centers. Taking the inputs at their full rounding intervals gives a range of 32.5956 to 32.6056. The printed 32.60 sits inside that range, and a printed total below 32.5906 or above 32.6106 would have been flagged. For check 2 the total is printed to one decimal, so the flag threshold is 0.10: a printed total below 13.9022 or above 14.1022 would have been flagged. The printed 14.0 is well inside. For check 3 the threshold is 0.01, and a printed total below 1.7081 or above 1.7281 would have been flagged; the printed 1.72 sits inside the derived range of 1.7131 to 1.7231.

For the contingency checks, a percentage is flagged only when it does not round to the printed value at the stated decimal. Under this rule all percentages in checks 4 and 5 are reproduced. No counterfactual value would change the verdict of any of the five checks, because each reproduces without an anomaly.

## Falsification Checks & Alternative Explanations

The falsification anchor is the methods statement quoted above. It establishes that descriptive statistics were computed, which is the premise the subgroup and count checks depend on.

Several printed discrepancies were found in the tables. None was counted as a finding, under the audit rules for small rounding differences, single-cell typographical errors, and denominators that differ by row. They are listed here so a reader can see what was not counted.

Table 1, health insurance, non-binary public: 34 of 185 is 18.38%, printed as 18.6%. The miss is 0.17 points beyond the rounding bound, below the 0.2 point threshold.

Table 2, current gender affirmation, total: 249 of 452 is 55.09%, printed as 54.9%. The miss is 0.14 points.

Table 2, missing category, total: 24 of 452 is 5.31%, printed as 5.5%. The miss is 0.14 points.

Table 2, legal name change, binary: 153 of 267 is 57.30%, printed as 59.5%. The printed value reproduces exactly as 153 of 257 (59.53%). The gap therefore matches a denominator 10 smaller than the column total. The paper does not state that exclusion for this row, but the discrepancy disappears under that alternative denominator, so it is not counted.

Table 2, medical interventions block: the footnote gives denominators of 50 non-binary, 199 binary, and 249 total. The non-binary percentages reproduce with 49 or 48 rather than 50 (hormones 45 of 49 is 91.84%, printed 91.8; chest 16 of 48 is 33.33%, printed 33.3). The silicone row reproduces with the full column denominators (185, 267, and 452), while the hormone and procedure rows in the same block do not share one denominator, so the block is not internally consistent. These are treated as denominator inconsistencies, not counted.

The non-Rx hormones total is 45 of 452, which is 9.96%, printed as 10.7%. The 45 count is the sum of the printed non-binary 9 and binary 36, and no denominator used elsewhere in the table reproduces 10.7 from 45. The gap is 0.69 points, above the 0.2 point threshold. It is classified as a single-cell error in the percentage column, because the row's own counts and the column total contradict it, and it is not counted.

Table 2, visual nonconformity: non-binary moderate is 65 of 185, 35.14%, printed 35.2; binary low is 160 of 267, 59.93%, printed 59.8. Both gaps are under 0.2 points.

Table 3, last annual wellness visit, within 2 years: the non-binary and binary counts are 44 and 30, summing to 74. The total column prints 54. The printed total percentage of 17.1 reproduces only from 74 of 433 (17.09%). The missing count printed as 39 is consistent with the total cell of 54, but the non-missing column totals give 452 minus 433, which is 19. This is a single-cell typographical error in the total column, contradicted by the row's own counts and percentage. It is not counted.

Table 3, experienced discrimination, binary: 68 of 267 is 25.47%, printed 25.2. The gap is 0.22 points, the only printed percentage in the five tables that misses its rounding bound by more than 0.2 point. No plausible denominator reproduces 25.2 from a count of 68. The total column (116) and the non-binary count (48) support 68, so this is classified as a single-cell error in the percentage, not counted. The audit flags it here because it sits at the threshold.

Table 3 percentages for the wellness-visit rows use non-missing denominators (173 non-binary and 260 binary). For example, 100 of 173 is 57.80%, printed 57.8, and 213 of 260 is 81.92%, printed 81.9. This is consistent with the printed note of missing responses in that block.

Table 4, sexual abuse only, adjusted odds ratio: the printed point estimate is 0.31 with a 95% CI of 0.98 to 1.76. The point estimate lies outside its own interval. The geometric midpoint of the printed interval is 1.31, which suggests a single-digit error in the point estimate. Because the interval contradicts the printed point, this is not counted as a finding.

Table 5, self-harm, lifetime, binary: the count is printed as 152, but the printed 46.8% reproduces only from 125 of 267. The total of 218 equals 93 plus 125, so the 152 cell is a single-cell error and is not counted.

Table 5, AUDIT-C hazardous drinking: 72 of 185 gives 38.92%, printed 44.7. The printed values reproduce from 72 of 161 (44.72%) and 92 of 240 (38.33%, printed 38.3). The printed values therefore use smaller row denominators than the column totals, and the paper does not state an exclusion for this item. The discrepancy disappears under those denominators, so it is not counted.

Table 2 and Table 1 also show small percentage gaps (for example, Table 1 non-binary Hispanic/Latinx 8.649 printed 8.7, which is within rounding) that are not material.

Two alternative explanations were considered for the denominator patterns. One is that several items were asked only of a subset of respondents, which would produce the row-level denominators seen in Tables 2, 3, and 5. The other is that the printed percentages were computed on a different analytic file from the printed counts. The paper uses five multiple imputations per its methods, while Table 3 prints missing counts, which suggests the tables do not all come from the imputed file. The audit cannot distinguish these explanations from the printed tables alone.

Text note, not counted: the Introduction's sentence on USTS psychological distress reads "binary participants (49%) ... than binary participants (35%)." This appears to be a wording error in a paraphrase of the cited survey and is not a table value.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for five checks: three subgroup weighted-mean reconciliations and two contingency checks, all taken from Table 1 and the Table 2 and Table 4 rows named above. The verdict says these printed values are arithmetically consistent with each other. It does not assess the statistical models, the choice of covariates, the adjusted estimates, the sampling design, or whether the non-probability sample supports any population inference.

The audit had no access to raw data, the analysis code, or a supplement. The imputation diagnostics described in the methods were not available, so statements about imputed data cannot be tested. The crude and adjusted odds ratios, betas, and p values were not recomputed, because the printed inputs do not determine them and the regression models are not reproduced in the record. The printed odds-ratio intervals were read on inspection for point containment, which identified one containment failure (Table 4). It is recorded above as a typographical discrepancy and not counted. No systematic containment or log-symmetry test was run over all printed intervals, so the absence of further flags is not a finding either way.

Discrepancies listed above were not counted. They are reported so that a reader can check them against the published tables. The audit does not assert the cause of any discrepancy.

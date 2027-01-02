# Audit Report: Early pregnancies among middle school students: Attribution of blame and the feelings of responsibility among teachers and parents

- Work ID: `educ-pmc9631486`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.987520`
- PMCID: `PMC9631486`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is a 2022 article in Frontiers in Psychology. It compares empathic concern, attribution of blame and feelings of responsibility between 672 in-service teachers and 690 parents (Participants; Tables 5 and 6), and repeats the comparison by sex (Tables 7 and 8). The canonical source is the PMC JATS XML recorded as `pmc_pmc9631486` (jats_xml, SHA-256 `329131ac21cfcb4411f86260fa0515777037eefdcdd414ed6c7f3090ac189045`). The cached source contains eight tables and one figure and lists no supplementary file. Figure 1 (out-of-school girls by region) was not read, and no value was taken from it. Tables 1, 6 and 8 carry the inferential statistics. Table 4 carries the overall descriptive statistics, which this audit reconciles against the group rows in Tables 5 and 7 and against the group means printed in the Participants paragraph.

## Audited Claims & Verbatim Quotes

- Abstract and Results: feelings of responsibility, "t = 1.727, p < 0.001" (Abstract) and "t (1362) = 1.727, p < 0.001" (Results). Table 6 prints p = 0.054 for the equal-variance row (df 516) and p = 0.042 for the unequal-variance row (df 654.687).
- Results: the age and education differences are called "insignificant", with Table 1 printing p = 0.060 and p = 0.089 for t = 10.390 and t = 18.694.
- Results: the age statistic is given as "t (1362) = 10.784", while Table 1 prints 10.390 for the same contrast.
- Results: gender difference in feelings, "t (1362) = 2.340, p < 0.001"; Table 8 prints p = 0.019 (equal variances) and p = 0.018 (unequal variances).
- Participants: teachers "(Mage = 35, SDage = 2.93)" and parents "(Mage = 42, SDage = 3.73)"; Table 4 prints the overall age as 35.1741 with SD 0.996.
- Table 4 prints overall empathy (3.9390, SD 0.873), attribution (2.9117, SD 0.706) and responsibility (4.1755, SD 0.682), which are compared with Tables 5 and 7.

## Deterministic Forensic Verification

The verification ran 27 checks; all 27 are sealed in `proof.json`. 3 reproduced (REPRODUCED_CLEAN) and 24 failed and are sealed as findings. The reproduced checks are the Table 1 gender p value and the unequal-variance attribution p values in Tables 6 and 8. Each of these is a recomputation from a printed t statistic and printed df.

Failing p-value checks (recomputed two-tailed p from the printed t and df; printed value in brackets):
- Table 1 age, t = 10.390, df 1,362: p about 2 x 10^-24 [0.060]. Decision flip.
- Table 1 education, t = 18.694, df 1,362: p about 1 x 10^-69 [0.089]. Decision flip.
- Table 6 equal-variance feelings, t = 1.727, df 516: p = 0.0848 [0.054]; with df 1,360 (N - 2), p = 0.0844. The printed df 516 is inconsistent with N = 1,362 (kernel verdict DF_SAMPLE_SIZE_MISMATCH).
- Table 6 unequal-variance feelings, t = 1.741, Welch df 654.687: p = 0.0822 [0.042]. Decision flip.
- Results sentence, feelings, t = 1.727, df 1,362: p = 0.0844 against the claimed p < 0.001. Decision flip.
- Table 8 equal-variance feelings, t = 2.340, df 516: p = 0.0197 [0.019]; with df 1,360, p = 0.0194. Kernel verdict DF_SAMPLE_SIZE_MISMATCH.
- Table 8 unequal-variance feelings, t = 2.369, Welch df 181.900: p = 0.0189 [0.018].
- Results sentence, gender feelings, t = 2.340, df 1,362: p = 0.0194 against the claimed p < 0.001.
- Results age statistic: t = 10.784 in the text and t = 10.390 in Table 1 (matched claim check; difference 0.394 against a combined rounding allowance of 0.001).

Failing degrees of freedom and one percentage, where the p value itself agrees with the printed t:
- Tables 6 and 8 print df 516 for every equal-variance row. Two groups with N = 1,362 give df 1,360. The four empathy and attribution rows (t = 5.735, 7.334, 6.784 and 7.756) are sealed for this; the two feelings rows are listed above.
- The Results sentences print t(1362) = 5.735 and t(1362) = 6.784 for empathy. The printed df is N itself, not N - 2 = 1,360.
- The Results sentence prints t(654.991) = 7.298 for the gender difference in attribution; Table 8 prints df 127.991 for the same t.
- Participants: 89.2% of 672 teachers with a bachelor's degree. 599 of 672 is 89.14% and 600 of 672 is 89.29%, so no whole count prints as 89.2%.

Table 4 overall means and SDs (subgroup weighted-mean and pooled-SD conservation, sample-SD form; group rows from Tables 5 and 7, or the Participants paragraph for age; total n = 1,362 from Table 3):

| Variable | Group-weighted mean | Printed overall mean | Gap | Feasible pooled SD | Printed overall SD |
| --- | ---: | ---: | ---: | ---: | ---: |
| Age (teachers 35, parents 42) | 38.546 | 35.1741 | 3.372 | 4.4472 to 5.2238 | 0.996 |
| Empathy, parents and teachers | 3.9206 | 3.9390 | 0.0184 | 0.787 to 0.788 | 0.873 |
| Attribution, parents and teachers | 2.90794 | 2.9117 | 0.00376 | 0.3225 to 0.3235 | 0.706 |
| Responsibility, parents and teachers | 4.16529 | 4.1755 | 0.01021 | 0.6248 to 0.6258 | 0.682 |
| Empathy, female and male | 3.94613 | 3.9390 | 0.00713 | 0.7824 to 0.7834 | 0.873 |
| Attribution, female and male | 2.90842 | 2.9117 | 0.00328 | 0.3279 to 0.3289 | 0.706 |
| Responsibility, female and male | 4.17597 | 4.1755 | 0.00047 | 0.6188 to 0.6198 | 0.682 |

Every row fails. The mean tolerance at 4 decimals is 0.0001 (two half-units) and at 0 decimals is 1. The printed overall SDs lie outside every feasible pooled range. The age row is the largest: the printed overall mean would need a teacher mean of about 28.2, not 35.

Checks that reproduced: the Table 1 gender p (t = 1.348, df 1,359, p = 0.1779, printed 0.178); Table 6 attribution, unequal variances (t = 6.902, df 654.403, p = 0.000); and Table 8 attribution, unequal variances (t = 7.298, df 127.991, p = 0.000). These three checks cover the p value only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the two Table 6 feelings rows, the printed t values reproduce from the printed mean differences and standard errors (0.04416 / 0.02557 = 1.727; 0.04416 / 0.02537 = 1.741), so the statistics are internally consistent and the p values are the discrepancy. To give p = 0.054 at df 516, the printed t would need to be about 1.931. To give p = 0.042 at Welch df 654.687, the printed t would need to be about 2.038. Rounding of t to three decimals (1.7265 to 1.7275) moves the df 1,362 two-tailed p only between 0.0843 and 0.0845, so the rounding of the printed t does not account for the gap.

The Table 1 rows are not close to any rounding bound. A printed p of 0.060 at df 1,362 would require |t| near 1.88, against the printed 10.390. The Table 8 gender rows (0.0197 and 0.0189 against 0.019 and 0.018) are within about 0.001 of the printed values and sit at the rounding margin; they were sealed at tier 3 and do not change any decision at alpha 0.05.

For Table 4, the counterfactual value of each overall mean is the n-weighted mean of the group rows (table above). The overall age mean of 35.1741 is reproduced only if the teacher mean is near 28.2. The printed overall SDs are larger than the pooled range allowed by the group SDs, so no averaging choice within the printed group rows reproduces them.

## Falsification Checks & Alternative Explanations

1. Degrees of freedom. For the gender feelings row, df 1,360 (N - 2) gives p values that round to the printed 0.019, but the printed df 516 is stated in the table and is not N - 2, so the rows are sealed as df mismatches rather than cleared. For the Table 6 feelings row, no df between 516 and 1,360 reproduces 0.054.
2. Tailedness. The unequal-variance feelings row would give a one-tailed p of 0.0411, not 0.042. The table header reads "Sig. (2-tailed)", so the one-tailed reading is not the printed basis, and it reproduces neither printed value.
3. Pooling for Table 4. The overall mean for the sex split under an unweighted average of the two sex means gives 3.939 (empathy) and 2.9117 (attribution), which match the printed values. The paper does not state how its overall means are pooled. Even under that reading, the pooled SD bounds for those two rows (0.7824 to 0.7834 and 0.3279 to 0.3289) exclude the printed SDs (0.873 and 0.706), so the conservation checks stay sealed. Under the unweighted average the other rows give 38.5 (age), 3.9194 (empathy), 2.9085 (attribution), 4.165 (responsibility) and 4.174 (sex-split responsibility); none matches the printed overall mean.
4. Population SD. Using the population-SD form of the pooled SD moves the bounds by less than 0.001 and does not reach any printed overall SD.
5. Text against table. The age statistic in the Results (10.784) and Table 1 (10.390) describe the same unadjusted contrast in the same sample, so the matched comparison is fair. No other printed age t statistic exists.

Discrepancies seen and not sealed, with the reason:
- Table 5 standard errors. Printed SE of the mean is smaller than SD divided by the square root of n in all six rows (parents empathy 0.02752 against 0.03027; teachers empathy 0.01653 against 0.02967; parents attribution 0.01179 against 0.01297; teachers attribution 0.00638 against 0.01145; parents responsibility 0.02144 against 0.02359; teachers responsibility 0.01356 against 0.02434). No kernel tests this identity, so the rows are reported here only.
- Table 6 standard error of the difference. The printed 0.03163 for empathy (equal variances) compares with about 0.04241 from the Table 5 SDs and n, which implies t near 4.28 against the printed 5.735. No kernel takes group SDs and n, so this is not sealed.
- Table 2 factor loadings. Squared standardized loadings do not match the printed R-squared for several items (for example EC1: 0.74 squared is 0.548, against R-squared 0.695; EC2: 0.82 squared is 0.672, against 0.901). This is a latent-variable model, so the least-squares reconstruction does not apply and the comparison is not sealed.
- Table 3 normality. The printed skewness and kurtosis ratios (0.666 / 0.076 = 8.8; -1.536 / 0.152 = -10.1; 1.417 / 0.076 = 18.6 for blame) are large, while the text describes the distributions as normal. No kernel covers this statement.
- Table 4 correlation printed as -318. The cell reads -318 and the text gives -0.318. The correlation kernel rejects entries outside [-1, 1], so it cannot be run as printed. With -0.318 the five-variable matrix is positive semidefinite (minimum eigenvalue 0.078).
- Unequal-variance df. A Welch df cannot be smaller than the smaller group size minus 1, which is 671 for Tables 5 and 6 and 633 for Tables 7 and 8. Table 6 prints about 654 to 655 and Table 8 prints 106.893, 127.991 and 181.900. No kernel tests this bound, so it is reported here only.
- Table 1 gender df. The printed 1,359 is one below N - 2 = 1,360, which one missing answer would explain; the p value reproduces under either.
- Table 1 mean difference. The age mean difference printed as 0.419 does not match the group means printed in the text (42 minus 35 is 7). It is part of the age conservation reasoning above and is not sealed separately.
- Printing errors: "(03%)" for the parents' master's share and "0.784 069" in Table 3 are typographic.

## Limitations & Scope of Verdict

The verdict rests only on the printed values in the cached JATS source and on deterministic recomputation from them. No raw data, questionnaire or analysis output was available, so the verdict does not say which printed value is correct, or whether the error lies in the table, the text or the analysis. The failing checks show that the printed statistics do not reproduce from each other; they do not establish a cause. Claims that depend on the paper's pooling method or df method were treated as unstated, and checks were sealed only where the printed values fail under every stated alternative. The confirmatory factor analysis, the normality statements, the standard-error column and Figure 1 are outside what the kernel can test here and are reported above without a sealed verdict. The cached source lists no supplement, so no supplementary material was checked.

# Audit Report: The Influence of Sports Participation on Body Image, Self-Efficacy, and Self-Esteem in College Students

- Work ID: `educ-pmc7012809`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.03039`
- PMCID: `PMC7012809`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the PubMed Central JATS full-text record for PMC7012809 (DOI 10.3389/fpsyg.2019.03039, Frontiers in Psychology, 2019). The record is a cross-sectional questionnaire study of college students. Of 1,000 questionnaires obtained, 887 were valid (return rate 88.7%), and the sample is described in Table 1 with N = 887. Three scales (self-esteem, body image and self-efficacy) were validated in Table 2, and group comparisons are in Tables 3 and 4. Table 5 gives a Pearson correlation matrix labelled N = 820, and Table 6 gives the decomposition of the body image effect on sports participation. All six tables were read in full from the JATS record. The path diagram (Figure 1) was read only through its caption and the printed coefficients in the text; no figure pixels were measured.

- `pmc_pmc7012809` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7012809&retmode=xml` (SHA-256: `aceb6ce72d27dad101e49062e6e22be68aaaca483289d283a8af4f620552e093`)

No supplementary files are listed in the source record, so no supplementary material was used. Precheck found no retracted references and no prior-scrutiny notice for this article.

## Audited Claims & Verbatim Quotes

The audit covers five groups of printed claims.

1. Sample composition (Table 1). The printed caption reads "Basic information of the sample (N = 887)", and the text reads "Of 1,000 questionnaires obtained, 887 were valid, with a return rate of 88.7%." The table prints "Senior 197 20.74" and "Overweight 184 20.74".
2. Reliability of the self-efficacy scale (Results text, Table 2). The text reads "The internal consistency Cronbach alpha coefficient was 0.82." The Table 2 self-efficacy row reads "Self-efficacy 6 3.193 53.214 53.214 0.80", and the Table 2 footnote reads "Cronbach α coefficient is 0.82" for the same scale.
3. Mediation effects (Abstract, Table 6). The abstract reads "Body image had a direct effect on sports participation, with an effect value of 0.124", and Table 6 prints 0.124, 0.035, 0.079, 0.108, a total mediating effect of 0.222, and relative effects of 35.84, 10.12, 22.83, 31.21 and 64.16.
4. Correlation matrix (Table 5, N = 820). The caption reads "Correlation analysis of body image, self-efficacy, self-esteem, and sports participation in college students (N = 820)."
5. Group comparisons (Tables 3 and 4). Each cell is a mean with an SD in parentheses, followed by t or F values with asterisks.

## Deterministic Forensic Verification

Six kernel checks were sealed. Four are contingency checks on the Table 1 percentages, and two are matched-value comparisons (the self-efficacy reliability and the sign of one t value).

- chk-t1-gender-pct (contingency, REPRODUCED_CLEAN): 2 cells (472 = 53.21%, 415 = 46.79%), both reproduce at two decimals against N = 887.
- chk-t1-grade-pass-pct (contingency, REPRODUCED_CLEAN): 3 cells (234 = 26.38%, 211 = 23.79%, 245 = 27.62%), all reproduce.
- chk-t1-bmi-pct (contingency, REPRODUCED_CLEAN): 3 cells (217 = 24.46%, 486 = 54.79%, 184 = 20.74%), all reproduce.
- chk-t1-grade-senior-pct (contingency, sealed as a discrepancy): 1 cell, 197 of 887 gives 22.21%, but the table prints 20.74%. The gap is 1.47 percentage points, far outside the half-unit band of 0.005.
- chk-self-efficacy-alpha-text-vs-table (claim_consistency, matched mode): the text value 0.82 and the Table 2 row value 0.80 differ by 0.02. At two decimals the tolerance is 0.01, so the comparison fails.
- chk-self-denial-t-sign (claim_consistency, matched mode): the text prints t = 0.02 for self-denial by gender and Table 4 prints -0.02. The gap of 0.04 exceeds the 0.01 tolerance. The text keeps the minus sign on two other gender t values (-7.43 and -3.87), so it is not printing absolute values.

Counts. Table 1 percentage cells were run 9 times, 8 passed and 1 failed. All 9 were sealed, in four checks. Matched comparisons sealed: 2, both failed. The other t and F values quoted in the text match Tables 3 and 4 by hand comparison. Table 2 also prints the footnote alphas for the self-esteem scale (0.80) and the body image scale (0.91), and the text gives the same values; these text-to-table identities were compared by hand and match.

Recomputed by hand and not sealed. No kernel check recomputes a t or F statistic from group means, SDs and sizes, and none tests a sum of path coefficients:

- Table 5 correlations. All 36 printed correlations were tested by a two-tailed t test on r at n = 820. All are significant at p < 0.001, as the asterisks state. The smallest printed r is 0.17, and the smallest r significant at p < 0.001 at n = 820 is 0.115.
- Table 6 decomposition. The indirect effects 0.035, 0.079 and 0.108 sum to the printed total mediating effect of 0.222. The direct effect of 0.124 plus the total mediating effect gives a total effect of 0.346. Relative effects computed as each effect divided by 0.346 are 35.84, 10.12, 22.83, 31.21 and 64.16, which match the printed values to two decimals. Each printed bootstrap interval contains its point estimate.
- Gender t statistics, Tables 3 and 4 (male n = 472, female n = 415). Recomputed from the printed means and SDs with a Student test and a Welch test, each over the rounding band of every printed mean and SD. The physical fitness t is 7.81 printed, against a recomputed band of 8.09 to 8.16. The appearance adaption t is -3.87 printed, against -4.05 to -3.96. The weight concern t is -7.43 printed, against -4.46 to -4.35. The appearance evaluation t is 6.10 printed, against 6.26 to 6.40. The self-affirmation t is 2.13 printed, against 2.15 to 2.27. The self-denial t is -0.02 printed, against -3.53 to -3.39. The self-efficacy t is 6.69 printed, against 6.94 to 7.03. The sports participation t is 5.03 printed, against 5.22 to 5.34. The health evaluation t of 0.39 lies inside its band of 0.29 to 0.43. Eight of nine printed values lie outside both recomputed bands. For self-denial the difference also changes the reading: the printed means and SDs give |t| of about 3.4, which would be significant, while the paper reports no gender difference.
- Grade and BMI F statistics, Tables 3 and 4 (one-way ANOVA with group sizes from Table 1, 3 and 2 numerator degrees of freedom, and 883 and 884 denominator degrees of freedom). All 18 printed F values lie outside their recomputed rounding bands. Two examples: the grade F for physical fitness is printed as 16.21, against a recomputed band of 19.84 to 20.01, and the BMI F for weight concern is printed as 9.17, against 56.25 to 57.11.
- Overall means implied by each split. Each of the three splits (gender, grade and BMI) covers the same 887 respondents, and the Table 1 counts for each split sum to 887. The overall mean that each split implies should therefore be the same. It is not. For physical fitness the implied overall mean is 29.23 by gender, 30.37 by grade and 29.91 by BMI. For weight concern it is 10.92, 9.86 and 10.67. For sports participation it is 17.95, 19.15 and 19.23. Across the nine variables, the spread between splits runs from 0.10 (self-affirmation) to 1.28 (sports participation). No printed overall mean for n = 887 exists in the article to test these against, and the kernel's subgroup conservation mode requires one, so this was not sealed.
- Correlation sample size. Table 5 is labelled N = 820, while Table 1 and the text give 887 valid cases. The article does not state whether 67 cases were excluded from the correlation analysis. Table 5 gives a self-affirmation mean of 13.11, while the three Table 4 splits imply 14.11 to 14.21 for the same construct at n = 887. Two other gaps are larger. Table 5 gives a health evaluation mean of 13.31 against 6.24 to 6.49 implied by the Table 3 splits, and a self-efficacy mean of 24.91 against 13.96 to 15.22 implied by the Table 4 splits. The samples are labelled with different sizes (820 and 887) and the article does not say how the Table 5 scores were formed, so these are not matched quantities and carry no sealed check.
- Scale-fit indices (Table 2 footnotes). The printed chi-square to df ratios and RMSEA values imply a sample of about 224 to 470 under the usual formula (derived). The article prints neither the chi-square and df separately nor the sample used for scale validation, which the kernel check requires, so this is unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed percentage for the Senior row, 20.74%, does not follow from its own count. At the printed N of 887, 197 gives 22.21%, and the sealed contingency check fails by 1.47 percentage points. The only whole-number denominator that gives 20.74% from 197 is 950. The paper prints 887 valid questionnaires and the four grade counts sum to 887, so 950 is not a denominator the article allows. The printed 20.74% equals 184 of 887, which is the count printed in the Overweight BMI row. The four grade percentages sum to 98.53% as printed and to 100.00% with 22.21% in place of 20.74%.

The self-efficacy reliability comparison fails at two decimals. A reported value of 0.81 would fall within the tolerance of 0.01 from 0.82, while 0.80 does not. The text and the Table 2 footnote both give 0.82 for the same scale, so the row value is the one that differs.

Values in this section are of three kinds. Printed values are the counts, percentages, means, SDs, t and F values, correlations, and effects read from the JATS tables and text. Derived values are the percentages, denominators, rounding bands, weighted means and F and t statistics recomputed from the printed numbers. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

The first alternative considered was a different denominator. The printed N of 887, which is also the sum of the grade block, was used for every Table 1 row. The Senior row would pass at 950, but the printed N and the block sum both rule that denominator out.

The second alternative was rounding. The kernel's half-unit band at two decimals is 0.005 for a percentage and 0.005 for each side of a reliability value. Neither finding lies inside its band.

The third alternative was missing data. Table 1 has no footnote describing unanswered items, and its blocks sum exactly to 887, so no unanswered category explains the Senior row.

The fourth alternative concerns the reliability value. Table 2 gives one factor for the self-efficacy scale, so the factor-level and scale-level alphas describe the same quantity. The methods describe a 10-question scale while Table 2 lists 6 items, but the printed explained variance of 53.21% equals the eigenvalue 3.193 over 6 items, so the analysed scale is the 6-item one in both places. A different estimator could produce a different value, but the article does not name one, so the mismatch is reported as printed.

For the unsealed t and F statistics, two test forms were tried, Student and Welch, and neither reproduces the printed values. The article names only "independent-sample t-test" and "one-way ANOVA" and does not state whether variances were pooled or which sample size applied to Tables 3 and 4. These rows carry no sealed verdict because no kernel check can test them, and the by-hand values are reported above for the reader to check.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on three sealed checks: the Senior percentage, the self-efficacy reliability value and the sign of the self-denial t value. The first two are classed as tier 2 table arithmetic and the third as tier 3. None feeds the mediation or correlation results, so all are marked as not affecting the headline findings. The remaining printed values were checked by hand only, as listed above, and none were sealed.

The audit does not verify any t or F statistic from its summary data, because no kernel check recomputes those statistics from means and SDs. It does not verify the weighted-mean agreement across splits, because the article prints no overall mean for n = 887. It does not explain the gap between 820 and 887 in Table 5. Bootstrap intervals in Table 6 were not recomputed, since the resamples are not in the article. Path coefficients in Figure 1 were not measured from the image. The SPSS and AMOS analyses were not re-executed, and no supplementary files were available.

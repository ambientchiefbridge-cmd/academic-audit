# Audit Report: Correlates of resilience among university students in Oman: a cross-sectional study

- Work ID: `educ-pmc9817347`
- Track: `education-policy`
- DOI: `10.1186/s40359-022-01035-9`
- PMCID: `PMC9817347`
- Journal: BMC psychology

## Target Work & Canonical Source Anchors

The source is the PMC JATS full text of the article (`pmc_pmc9817347`, `jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9817347&retmode=xml` (SHA-256 `d13e3f3c11e2f5c27e9b8c66ce9e1e4788d59b51bca9523be40be7392b439574`). The article is a cross-sectional survey of 676 students at one Omani university (1,000 questionnaires distributed, 67.6% returned). It reports descriptive counts (Table 1), bivariate comparisons of resilience scores (Table 2), a correlation matrix (Table 3), and a linear regression (Table 4). No supplementary material is listed in the source, and the article reports no trial registration.

## Audited Claims & Verbatim Quotes

The audit covers the printed sample size and response rate, the mean age and SD of nightly sleep hours and smartphone use given in the Results text, the Table 1 counts and percentages, the Table 2 group means against the overall resilience mean, the Table 4 coefficients with their standard errors, t values and 95% intervals, and the F statistic of the model. Three quotes anchor the sealed findings:

- Results text: "The mean age of the students were 20.77 years" (Table 1 prints AGE M = 20.9).
- Results text: "average of six hours of nightly sleep (SD = 1.277)" (Table 1 prints the sleep SD as 1.23).
- Results text: "The regression model was significant F (9,620) = 42.032, P < 0.05, R2 = 0.38".

## Deterministic Forensic Verification

Thirty-one checks were run. Three are sealed as FINDING_CONFIRMED and the remainder reproduce within tolerance. Printed values are the numbers in the source. Derived values are computed from printed values by hand or by the verifier. No value was read from a figure.

Finding 1 (claim consistency, mean age). The text value 20.77 rounds to 20.8 at one decimal, while Table 1 prints 20.9 for the same 676 students. The gap is 0.13 years (derived), against a matched-claim tolerance of 0.055 years (derived: 0.05 plus 0.005).

Finding 2 (claim consistency, SD of nightly sleep). The text gives SD = 1.277 hours; Table 1 gives SD = 1.23 for "Number of hours sleep". The gap is 0.047 hours (derived) against a tolerance of 0.0055 hours (derived).

Finding 3 (subgroup weighted mean, income). Table 2 prints income-group means of 2.9, 2.9, 2.8 and 2.9 with group counts 283, 181, 98 and 114 from Table 1 (these sum to 676). The implied weighted mean is 2.8855 (derived). The printed overall mean is 2.99 (Table 1). The gap of 0.1045 (derived) exceeds the kernel tolerance of 2 x 0.05 = 0.10 for one-decimal means. The exact rounding bounds give a weighted mean between 2.8355 and 2.9355 (derived), still 0.0495 (derived) below the lowest value compatible with 2.99.

Passing checks. Twenty-eight checks reproduce: twelve contingency checks of Table 1 (gender 208/468 at 30.8/69.2, chronic illness, marital status, place of living, the BRS categories 306/333/37 at 45.3/49.3/5.5, income, and the college, cGPA and living-arrangement percentages), nine regression rows of Table 4, one model F-test, two matched-claim checks and four weighted-mean checks. Each percentage reproduces on N = 676 (derived). The text value of mobile-phone use (5.6 hours, SD 2.69) matches Table 1 (5.7, SD 2.70) at the tolerance boundary (gap 0.1 hours against a tolerance of 0.1, derived), so it is not counted as a mismatch. The nine regression rows of Table 4 (constant, sleep, WHO-5, RSES, and the five cGPA rows) reproduce: the t values lie within the rounding range of B divided by SE (derived), and the CI midpoints and half-widths match B and SE. The model F(9,620) = 42.032 gives p below 0.05 (derived). The four weighted-mean checks for gender, marital status, chronic illness and place of living pass the mean test.

Near-threshold rows, not sealed. The exact-bound SD check for the Table 2 splits passes the verifier's padding but not the exact bound. For gender the minimum total SD compatible with the printed group SDs (0.82 and 0.79, sample divisor) is 0.7937 (derived), against a printed 0.78 whose rounding limit is 0.785. The same holds for marital status (0.7899), place of living (0.7895) and chronic illness (0.7857) (all derived). The verifier allows 2% padding on the total SD, so these pass. The chronic-illness mean check gives an implied weighted mean of 2.90 against 2.99 (gap 0.09, inside the 0.10 tolerance), but the exact bounds (maximum 2.95) lie 0.035 below the lowest value compatible with 2.99 (derived).

Rows not run as sealed checks. (a) The Table 1 college rows sum to 634, the cGPA rows to 631 and the living-arrangement rows to 674, against a printed N of 676. The percentages reproduce on 676, but the paper does not state that the parts make up the whole or give a missing-data count, so these conservation checks are listed, not sealed. The Table 2 weighted-mean check cannot be run for these three variables for the same reason. (b) The PSS coefficient row of Table 4 prints its minus sign as a separate token ("- 0.041"), which the binder cannot bind. By hand: -0.041/0.010 = -4.10 (derived), printed t = -4.079, and the printed interval -0.061 to -0.021 has midpoint -0.041 and half-width 0.020 (derived). The t value is within the rounding range (derived bounds -3.86 to -4.37).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each finding the printed value and the value that would reconcile with the other printed value are as follows. Mean age: a table value of 20.8 would match the text at printed precision (derived); a text value of 20.85 or higher would round to the printed 20.9 (derived). Sleep SD: the population SD (divisor N) instead of the sample SD changes 1.277 by a factor of sqrt(675/676) (derived, 0.07 percent), so it cannot reconcile 1.277 with 1.23. Income weighted mean: raising all four printed income-group means by about 0.10 would bring the implied weighted mean to 2.9855 (derived), inside the printed 2.99.

Table 3 correlations were examined for the star pattern at N = 676, the only sample size the paper states. The two-sided critical value is |r| of about 0.0755 (derived, t = 1.963 at 674 df). Every starred cell is compatible with that threshold at two decimals, and no unstarred cell reaches it. Six pairs of symmetric cells print different values by 0.01: (age, PSS) -0.09 and -0.08; (age, WHO-5) 0.04 and 0.05; (sleep, WHO-5) 0.08 and 0.09; (mobile phone, WHO-5) -0.02 and -0.03; (credit hours, general health) 0.06 and 0.07; (mobile phone, general health) -0.10 and -0.11. A single correlation cannot print two different two-decimal values, so the printed matrix is not symmetric. The matched-claim tolerance of 0.01 passes each pair, so none is sealed.

Table 2 p-values were not sealed. The group means are printed to one decimal and no test statistic is printed, so the mean difference is known only to about 0.1 and the printed p cannot be bound.

## Falsification Checks & Alternative Explanations

Finding 1 and Finding 2 were rerun under the alternatives that the paper leaves open. The text and table values cannot be reconciled by any rounding rule, and the paper prints no alternative sample for age or sleep hours. A population SD divisor was tested for the sleep SD and does not close the gap.

Finding 3 was rerun with the verifier's tolerance and with the exact rounding bounds. Both give a violation (gap 0.1045 against tolerance 0.10; exact-bound gap 0.0495). The bins match the Table 1 partition exactly (283, 181, 98 and 114 sum to 676), so no alternative denominator is available. The labels of the income bins differ between Table 1 (1001-1500, 1501-2000) and Table 2 (1000-1499, 1500-1999); the counts are assumed to refer to the same bins, as the paper does not say otherwise. The result does not depend heavily on that assumption, because no printed income mean exceeds 2.9, so any weighting of the four groups stays below 2.95 at the printed precision. The resilience categories in Table 1 also sum to 676 (306, 333 and 37), so missing resilience scores do not explain the gap. One reading would narrow it: if the group means were cut to one decimal instead of rounded, a printed 2.9 could stand for a value up to 2.99, and the weighted mean could approach the printed overall value. The paper does not state such a rule.

The residual df of 620 in F(9,620) implies N = 620 + 9 + 1 = 630 cases (derived), 46 fewer than the 676 respondents. The paper does not state a regression sample size or a missing-data rule. The printed cGPA counts sum to 631 and cGPA is a predictor, so missing cGPA values could account for most of the difference. The three findings use only values printed for all 676 respondents and do not use the regression sample. The printed R2 of 0.38 gives an F of about 42.2 at df 620 (derived), within the rounding range of the printed 42.032. The Methods state a minimum sample from Slovin's formula, n = N / (1 + N e2). With N = 16,000 and e = 0.05 the formula gives 390.2 (derived), not the 400 printed. This is arithmetic outside any kernel mode and is not sealed. The paper's sample of 676 exceeds both values.

## Limitations & Scope of Verdict

The verdict covers the printed numbers of the JATS full text only. No raw data were available (the article states they are available on reasonable request), so the deterministic checks test internal consistency, not the underlying survey. Table 2 and Table 3 cannot be tested beyond the rows described above, and the Table 1 conservation rows that depend on an unstated missing-data rule remain unsealed. Findings 1 to 3 concern descriptive values and do not bear on the regression or correlation conclusions. The verdict is provisional under the repository rule for FINDING_CONFIRMED and should be read with the near-threshold rows above.

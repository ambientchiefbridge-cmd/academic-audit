# Eight pairs of standard deviations switch columns between Table 2 and Table A1

## Target Work & Canonical Source Anchors

Aucejo, French, Ugalde Araya and Zafar (2020), [The impact of COVID-19 on student experiences and expectations: Evidence from a survey](https://doi.org/10.1016/j.jpubeco.2020.104271), Journal of Public Economics 191, 104271.

[Section 4.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7451187/#s0035) presents [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7451187/#t0010) and directs readers to [Table A1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7451187/#t0025) for the complete set of outcomes. Both put the scenario with COVID-19 in column (1) and the scenario without COVID-19 in column (2). The proof identifies each cell in the [published XML](https://pmc-oa-opendata.s3.amazonaws.com/PMC7451187.1/PMC7451187.1.xml). The tables appear on printed pages 5 and 13.

## Audited Claims & Verbatim Quotes

Which scenario shows greater variation in students’ expected grades? The two tables give opposite answers. Both notes say “Standard deviation in parentheses.” Both tables give a mean semester GPA of 3.48 with the pandemic and 3.65 without it.

- In Table 2, the entries below these two means are “(0.37)” and “(0.50)”.
- In A1, the corresponding cells read “3.48 (0.50)” and “3.65 (0.37)”.

The same reversal occurs for every other outcome with two reported levels. Table 2 places the larger standard deviation in the second column for online classes, semester GPA, study hours, work hours and finding a job. For weekly earnings, the reservation wage and expected earnings at age 35, it places the larger value in the first column. A1 reverses all eight assignments.

![Standard deviations for the same scenarios in Tables 2 and A1. Each row gives two comparisons.](diagrams/mechanism.svg)

## Deterministic Forensic Verification

For each of the eight outcomes, I compared column (1) across tables and then column (2) across tables. Table 2 puts the standard deviations in a separate row immediately below the means. A1 puts them next to the means. Each of the sixteen comparisons has two distinct cell locations, the original numeric tokens and the relevant headers and definitions.

Each standard deviation is printed to two decimal places. The combined rounding allowance is 0.005 + 0.005 = 0.010. The smallest absolute difference is 0.02, for both the reservation wage and earnings at age 35. For GPA, the difference is 0.13, leaving at least 0.12 after rounding. All sixteen comparisons exceed the allowance.

Every row retains both means, the mean change, the standard deviation of the change, the shares reporting a positive or zero change, and both quartiles of the change. The sixteen comparisons describe one recurring pattern. They do not constitute sixteen independent pieces of evidence about its cause.

## Counterfactual Mechanism & Sensitivity Analysis

Exchanging just the two level standard deviations in either table restores agreement in all eight rows. The mean GPA change stays at −0.17 and its standard deviation at 0.33. For two paired measurements, the variance of their difference equals the sum of their variances minus twice their covariance. Exchanging the two variances leaves this expression unchanged.

A separate statement helps distinguish the two GPA assignments. [Section 4.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7451187/#s0040) reports income-group gaps of 0.052 without and 0.098 with the pandemic. [Footnote 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7451187/#fn0020) and [footnote 17](https://pmc.ncbi.nlm.nih.gov/articles/PMC7451187/#fn0085) describe both gaps as significant at the one percent level.

Consider a conventional two-sided comparison of two independent income groups with a pooled variance. Assume the unweighted sample of 1,446 in [Section 2.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7451187/#s0020) and the GPA regressions in [A2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7451187/#t0030). Let L and H be group sizes, N their sum, s the overall sample standard deviation and d the income-group mean difference in one scenario.

```text
Within-group sum of squares W = (N−1)s² − (LH/N)d²
Squared standard error       = W/(N−2) × (1/L + 1/H)
Test statistic               = d / standard error, with N−2 degrees of freedom
```

The rounded earnings changes in [Table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7451187/#t0015) allow 660, 661 or 662 lower-income students. Only 661 also matches both relative differences of 55% and 41% in Section 4.2 if the reported rates use the full sample and ordinary rounding. The corresponding [Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC7451187/#t0020) totals of 187 and 177 imply splits of 106 versus 81 and 96 versus 81 in that reconstruction.

For groups of 661 and 785, the gap of 0.052 gives p ≈ 0.0488 with the Table 2 standard deviation of 0.50 and p ≈ 0.0077 with the A1 value of 0.37. Even the most favorable balanced split, with d = 0.0525 and s = 0.495 at the rounding boundaries, gives p ≈ 0.0437 for Table 2. Either assignment allows significance for the larger gap of 0.098. These calculations favor A1 for GPA under the stated assumptions. The paper does not specify the test behind the footnotes.

## Falsification Checks & Alternative Explanations

The [journal PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC7451187.1/PMC7451187.1.pdf) and the earlier [NBER working paper](https://www.nber.org/papers/w27392) both show the reversal, ruling out a discrepancy introduced solely during XML conversion.

Both tables use the same employment restriction for work hours, the same full-sample definition for weekly earnings and the same monetary units for each level. The checks compare the levels directly. Percentage changes in column (3) have different units. No separate sample, weighting rule or adjustment is indicated for A1.

The work-hours change distribution raises a separate question. A positive share of 0.40 and an upper quartile of zero would be difficult to reconcile for integer changes on a common sample. The survey routes questions by employment status. The actual denominators and treatment of zeros remain uncertain. The social-event row appears only in A1 and has no counterpart in Table 2.

## Limitations & Scope of Verdict

The confirmed finding concerns the assignment of the published standard deviations. Figure 1 plots changes, so its group means and confidence intervals cannot determine which level has the larger dispersion. The GPA inference could change with a different statistical test, sample definition, weighting scheme or error in the footnotes. Neither the original analysis code nor respondent-level data were available to establish the correct order for each outcome.

The proposed exchange leaves the reported changes, their dispersions and the study-hour quartiles of −5 and +4 hours unchanged. It also leaves the headline graduation, employment and earnings shares intact. This audit does not re-estimate those effects.

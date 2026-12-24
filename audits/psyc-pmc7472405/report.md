# Audit Report: Early effects of the COVID-19 pandemic on physical activity and sedentary behavior in children living in the U.S.

- Work ID: `psyc-pmc7472405`
- Track: `psych-behavior`
- DOI: `10.1186/s12889-020-09429-3`
- PMCID: `PMC7472405`
- Journal: BMC public health

Correction (2026-12-23): this audit was first published as reproducing cleanly; it now records nine confirmed discrepancies. The first version listed most of them but set them aside as typing slips or as too small to change a conclusion. They are now sealed. Three statements in the first version were also wrong. It said that 28 participants were unaccounted for, because it overlooked 27 people who withdrew; the gap is one. It said that the biking comparison did not reproduce, because it used 112 girls; with the printed 111 the test reproduces and only the percentage is off. It also missed the two different mean ages. One earlier check, jogging by age group, is replaced by jogging by sex, because the age-group sizes are not printed in the paper.

## Target Work & Canonical Source Anchors

- `pmc_pmc7472405` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7472405&retmode=xml` (SHA-256: `38205461e972773857a659b6cfd947f0197591a5d1ee80fdbec5a935d58c0a9d`)

The target is a 2020 parent-report study of U.S. children aged 5 to 13 years. It describes the previous day's physical activity and sedentary time for each child during April and May 2020, and it compares those values with parents' retrospective ratings of change from February 2020. The printed analytic sample is N = 211 in Table 1, the footnote of Table 3 states n = 207, the footnote of Table 4 states n = 187, and Table 5 states n = 188 for the activity model and n = 187 for the sedentary model. The source XML contains five tables and three figures. No supplementary file was attached to the source, and the precheck found no trial registration, no retraction flag, and no linked code repository.

Every value in this report is one of three kinds. Printed values are numbers that appear in the source tables or text. Derived values are numbers this audit computed from printed values using the stated test or a standard formula. Figure values were not used, because the audited checks rely only on printed tables and text. The audit did not read any value off a figure image.

The methods section states that the tests were chi-square and independent-samples t-tests, that sedentary durations were square-root transformed before t-tests and regressions, and that ordinal logistic regression was used for the parent-perceived change items.

## Audited Claims & Verbatim Quotes

The methods sentence used for the chi-square checks is verbatim: "chi-square and independent samples t-tests compared rates and means for participation in the specific types of PA and SB during the early-COVID-19 period". The Table 2 row for sports practice is printed as "Sports practice/training 41 (19.4) 26 (26.0) 15 (13.5) 5.24 .022". The Table 3 row for playing computer or video games is printed as "Playing computer or video games 50.5 (69.4) 66.3 (79.7) 36.3 (55.2) 2.80 .006". The Table 5 row for female sex is printed as "-0.269 (0.274) 0.327 0.068 [0.447, 1.307]". The recruitment paragraph says that "257 individuals agreed to participate in the study", that thirty-one cases were removed and that "14 participants were missing data on child PA and SB, leaving an analytic sample size of 211". The Table 2 row for jogging is printed as "Jogging/running 43 (20.4) 20 (20.0) 23 (20.7) 0.02 .897 25 (21.2) 18 (19.4) 0.11 0.743". The Table 5 row for the child-age term is printed as "Child age 9-13 years (vs. 5-8 years) 0.838 (0.277) 0.003 2.312 [1.342, 3.979]". The Results text gives the same odds ratio in words: parents of children aged 9 to 13 were "over twice as likely (OR = 2.31, 95% CI [1.34, 3.98])" to report a change toward less activity.

Each quote above was located in the source XML and corresponds to a check in proof.json.

## Deterministic Forensic Verification

Fourteen checks are sealed: five reproduce and nine are confirmed discrepancies.

Reproducing checks:

1. Sports practice by sex, Table 2 (chk-1). 26 of 100 boys and 15 of 111 girls give 26.0 and 13.5 percent, a Pearson chi-square of 5.239 and p = 0.0221, matching the printed 5.24 and .022.
2. Video games by sex, Table 3 (chk-2). t = 2.80 with 205 degrees of freedom (n = 207 less two groups) gives p = 0.0056, matching .006.
3. Child age in the activity model, Table 5 (chk-3 and chk-5). The estimate 0.838 with SE 0.277 gives p = 0.0025, matching 0.003. The odds ratio 2.312 agrees with its interval, 1.342 to 3.979.
4. Jogging by sex, Table 2 (chk-4). 20 of 100 boys and 23 of 111 girls give p = 0.897, as printed.

Confirmed discrepancies:

| Check | Item | Printed | Recomputed |
| --- | --- | --- | --- |
| chk-6 | Table 5, activity, female: odds ratio | 0.068 [0.447, 1.307] | 0.764 from the estimate |
| chk-7 | Table 5, activity, income $55,000-$94,999: upper limit | 3.540 | 2.336 |
| chk-8 | Table 3, television by sex, t = -1.42: p | .456 | .157 |
| chk-9 | Table 3, car travel by sex, t = -0.32: p | .831 | .749 |
| chk-10 | Table 5, sedentary, intercept 1, -0.210 (1.404): p | 0.613 | 0.881 |
| chk-11 | Table 5, sedentary, income below $24,999, 1.001 (0.987): p | 0.316 | 0.310 |
| chk-12 | Table 2, biking, 46 of 111 girls | 41.1% | 41.4% |
| chk-13 | Participants left from 257 after removing 31 and 14 | 211 | 212 |
| chk-14 | Mean child age | 8.71 (text) | 8.73 (Table 1, abstract) |

For biking, the printed chi-square of 0.92 and p of .337 reproduce with 35 of 100 boys and 46 of 111 girls.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each check takes printed inputs, applies the stated test and compares the result with the printed output. Rounding of the inputs was allowed for in every comparison.

In Table 5, the odds ratio is the exponential of the estimate. For female sex this gives 0.7638 to 0.7645, and the midpoint of the printed interval is 0.7643. Both point to 0.764 and neither to 0.068. For the $55,000 to $94,999 row, the lower limit reproduces at 0.554 but the upper limit does not. The printed 3.540 also appears as the upper limit of the income-below-$24,999 row.

For the sedentary model's lowest income row, an SE of 0.997 in place of 0.987 would reproduce the printed p of 0.316 and the printed interval of 0.385 to 19.20. For the two t-tests, the printed p values are larger than any choice of degrees of freedom could give: with a single degree of freedom, t = -1.42 gives 0.39 and t = -0.32 gives 0.80.

All of the corrected p values stay above 0.05, as the printed ones do. The corrected intervals still include 1. No conclusion about statistical significance changes.

## Falsification Checks & Alternative Explanations

Transformed data. Table 3 prints raw means, while the t-tests used square-root transformed data. That prevents the t statistics from being recomputed, so they were not tested. It does not affect the step from a printed t to its p value. It also means that two t values whose signs look reversed against the raw means (reading by sex, time with friends by age) cannot be judged.

Interval method. The paper does not name one. The Results text reports Wald statistics for the ordinal models, and the other Table 5 rows reproduce with a Wald calculation, so a different method for single cells is unlikely.

Denominators. The biking percentage would fit 112 girls, but Table 1 has 111 and the row's own test uses 111. Participants with missing demographic data were kept in the sample, so missing data do not explain the one-person gap in the recruitment count. The 27 people who lost interest are accounted for before the 257.

Mean age. The text's 8.71 could describe a slightly different group, but the paragraph is about the analytic sample and the SD of 2.58 is the same as in Table 1.

Points that are not sealed:

- Sidewalks and roads in the neighborhood. The text gives OR = 1.92, 95% CI [1.04, 4.60], Wald = 4.28, p = .038. The odds ratio and Wald statistic imply an upper limit of about 3.56. The value 4.60 is also the upper limit for home locations in the same sentence. The numbers do not fit together, but the interval check allows some asymmetry and passes this row narrowly (0.344 against a limit of 0.35). The lower limit and p value both support the reported increase.
- Hispanic term, activity model. The estimate 0.867 gives an odds ratio of 2.379 to 2.381, against the printed 2.389. The interval check passes this row.
- Age-group p values in Table 2. Seven of them (for example .053 for classes and .067 for other activities) match the Fisher exact test, while the statistics are Pearson chi-squares. For those two rows the Pearson p values would be .046 and .039. An exact test is a reasonable choice for small counts, but the paper does not say it was used.
- Signs of the age coefficients. The text prints -.838 and .623 where Table 5 prints 0.838 and -0.623. The odds ratios agree, which is what a change of reference category would produce.
- Table 1 prints age as "8.73 + 2.58", where a plus-minus sign is presumably meant.

## Limitations & Scope of Verdict

The verdict covers fourteen checks on printed numbers. The main finding, that parents of older children were more likely to report a decrease in activity, rests on the Table 5 age term, which reproduces. The discrepancies lie in other rows, in descriptive figures and in the recruitment count. The audit cannot tell which stage of preparation produced them.

The verdict does not cover the Table 3 means and standard deviations or the Table 4 coefficients, because the transformed data and the standard errors are not printed. Some Table 2 rows have smaller denominators than Table 1; the free-play row, for example, fits 99 boys. Those rows were not sealed.

No supplementary tables, analysis code or raw data were available. The audit does not assess the measurement design, the parent-report method or whether the sample represents U.S. children, which the paper itself discusses as a limitation.

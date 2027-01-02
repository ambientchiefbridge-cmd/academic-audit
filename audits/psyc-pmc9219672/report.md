# Audit Report: Medical Mistrust, COVID-19 Stress, and Intent to Vaccinate in Racial-Ethnic Minorities.

- Work ID: `psyc-pmc9219672`
- Track: `psych-behavior`
- DOI: `10.3390/bs12060186`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

The analysed source is the PubMed Central JATS XML of the article, listed in `source_snapshot.json` with its SHA-256 digest. The study is a cross-sectional online survey of 779 adults who identify as Black, Asian or Latinx, fielded in November and December 2020. It reports two tables, three figures, group comparisons of medical mistrust and COVID-19 stress, a chi-square test of intent to vaccinate, and logistic and multiple logistic regressions of intent on mistrust and stress. The article record lists no supplementary files. The figure values are not printed in the text or tables and were not read.

## Audited Claims & Verbatim Quotes

The Methods state that 806 respondents were recruited and that 27 were eliminated, which gives the analysed sample of 779. The Results give the group sizes as 270 Black, 262 Asian and 247 Latinx respondents. Table 1 gives counts and percentages for gender, education and political party within each group. Table 2 gives the intent to vaccinate counts and percentages for each group.

The abstract states that "only 50% of Black respondents endorsed intending to vaccinate against COVID-19, followed by 65% and 75% of Latinx and Asian participants, respectively." Table 2 gives 64.4% for Latinx respondents and 74.4% for Asian respondents.

The Results report one chi-square test of intent across groups, X2(2, n = 779) = 34.35, p < 0.001, and ANOVA and logistic results with their F and chi-square values and p-values.

## Deterministic Forensic Verification

Nineteen checks are in the bundle. Checks 1 to 5 are contingency checks on the Table 1 and Table 2 percentages. They cover 39 printed percentage cells, each with its count and its group denominator (270, 262 or 247), and each block's row totals. Check 2 holds the one failing cell. Checks 6 and 7 compare the abstract figures with Table 2 under the matched mode. Checks 8 to 13 and check 19 test the seven ANOVAs printed with 778 error degrees of freedom; all seven fail on the degrees of freedom. Checks 14 to 17 are the age ANOVA and three logistic chi-square p-values, and all four pass. Check 18 is a count-only sum of the sample composition and does not count toward the substantive minimum. In total, 9 checks reproduce and 10 fail.

Rows run and passed: the 39 percentage cells were recomputed from their counts. One failed, the Asian Advanced education share. The other 38 reproduce at their printed decimals, and the three group row totals of the education, gender, party and intent blocks sum to the group denominators. Matched comparisons run: two, both failed. Test-statistic rows sealed: eleven, of which four pass and seven fail on degrees of freedom. One further row did not bind as printed, as listed below.

Failing cell: Table 1, Asian respondents, Advanced education. The printed 64 of 262 gives 24.43%, which rounds to 24.4%, not the printed 24.5%. The same denominator and the other four Asian education cells reproduce, so the error is confined to this value. No integer count gives 24.5% of 262, so the printed percentage cannot come from this denominator with any count.

Matched failures: the abstract gives 65% for Latinx and 75% for Asian respondents. Table 2 gives 64.4% and 74.4%. Each figure rounds to 64 or 74 at whole numbers, and the gap of 0.6 points is larger than the combined half-unit tolerance of 0.55 for the two printed precisions.

Degrees of freedom: the Results print F(2, 778) for individual mistrust (0.44), group mistrust (29.51), danger and contamination (5.48), socioeconomic concerns (24.63), xenophobic fears (5.35), traumatic stress (5.86) and compulsive checking (9.29). Each compares three groups in a sample of 779, so the error degrees of freedom are 779 minus 3, or 776. The printed 778 equals 779 minus 1, the total degrees of freedom. The printed p-value agrees with the printed F in all seven rows. For individual mistrust, F = 0.44 gives p = 0.644, and the rounding range of F from 0.435 to 0.445 gives 0.641 to 0.647, which includes the printed 0.647.

Not sealed: in the second combined model for Black respondents, compulsive checking is printed as B = 0.07 with OR = 1.03. exp(0.07) is 1.07, and the rounding range of B gives 1.067 to 1.078, so the pair does not agree. The first combined model prints the same B with OR = 1.07. No kernel check tests an odds ratio against its coefficient, so this item is unsealed.

Not sealed: the chi-square for education is printed as X2(10, n = 779) = 87.68. The Table 1 counts give X2 = 87.16 with 8 degrees of freedom, because the education table has five categories and three groups. Excluding the "Other" category gives 83.47 with 6 degrees of freedom, and the likelihood-ratio form gives 89.24. None of these reproduces 87.68 at the printed 10 degrees of freedom. No kernel mode recomputes a chi-square statistic from counts, so the discrepancy is listed here and not sealed. Both p-values are below 0.001 under every form, so the decision is unchanged.

Not sealed: the Black group-mistrust chi-square is printed as X2(1, n = 270) = 5.93, p = 0.015. The source prints the p-value as "0 .015", so the value cannot be bound to the quotation. The recomputed p is 0.0149.

Not sealed: the mean age of 39.52 (n = 775) cannot be checked as a weighted mean, because Table 1 gives one age n of 268 and no group n for age. The three group means with the group sizes 270, 262 and 247 give 39.51.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the failing Asian education cell, the alternative denominators were recomputed. A denominator of 261 gives 24.52%, which would print as 24.5%, but the same denominator moves the Asian 13.7% cell to 13.79%, which would print as 13.8%, so no single alternative denominator reproduces the row. Counts of 63 or 65 out of 262 give 24.05% and 24.81%, which do not round to 24.5%. The most consistent reading is that the printed value is a one-digit error in the last place.

For the abstract figures, the sensitivity bound is set by the printed decimals. Table 2 prints 64.4% and 74.4% with one decimal. Rounding those to whole numbers gives 64% and 74%, while the abstract prints 65% and 75%. Changing the abstract to 64% and 74%, or the table to 65.0% and 75.0%, would each remove the mismatch, but neither change is supported by the printed counts: 159 of 247 is 64.37% and 195 of 262 is 74.43%.

For the seven ANOVAs, 778 error degrees of freedom in a three-group design would need 781 respondents, two more than the analysed 779. Replacing 778 with 776 changes no p-value at the printed precision.

The education chi-square sensitivity is computed from the printed counts. The printed statistic 87.68 is 0.52 above the recomputed value of 87.16 at 8 degrees of freedom, and 10 degrees of freedom would be needed for the printed df. The article does not state a category that was dropped, so this is not attributed to a specific change.

## Falsification Checks & Alternative Explanations

Each sealed check cites the Methods sentence on the 806 recruited respondents and the 27 eliminated, which is the basis of the analysed sample. The contingency checks were computed with the group sizes from the Table 2 header as denominators, and the row totals of each block reproduce those sizes.

For the failing education cell, the alternatives considered were a different denominator, a different count and a typographical error in the percentage. Only the last reproduces a consistent table. The table caption gives no other denominator.

For the matched abstract figures, the alternative considered was that the abstract describes a different sample or a different measure. The abstract describes the same 779-person survey, and the Results give the same Latinx and Asian groups. No other source is cited for the abstract figures, so the comparison is treated as a mismatch within one survey.

For the degrees of freedom, the alternatives considered were missing scores and covariates. Both lower the error degrees of freedom below 776, so neither explains a larger printed value. The paper's own age comparison, F(2, 772) with n = 775, follows the N minus 3 rule. The most consistent reading is that the total degrees of freedom were printed in place of the error degrees of freedom.

The remaining statistics were checked against alternative readings. Apart from the B = 0.07 and OR = 1.03 pair listed above, the logistic odds ratios agree with exp(B) at printed precision, for example B = -0.07 can round to OR = 0.94.

## Limitations & Scope of Verdict

The verdict covers the printed percentages in Table 1 and Table 2, the abstract comparison with Table 2, eleven F and chi-square tests, and the sample total. Regression standard errors are not printed, so Wald tests of the logistic coefficients were not recomputed. Figure values were not read. The education chi-square statistic, the B = 0.07 and OR = 1.03 pair, the age weighted mean and the Black group-mistrust p-value are listed above as unsealed. The verdict is FINDING_CONFIRMED on ten sealed kernel failures: seven ANOVA degrees of freedom, the Asian education cell and the two abstract figures. The degrees-of-freedom failures are rated tier 2, and the three percentage failures are last-digit differences of tier 3 size. None is recorded as affecting the headline predictor results.

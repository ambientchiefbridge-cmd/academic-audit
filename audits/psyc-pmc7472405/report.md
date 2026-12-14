# Audit Report: Early effects of the COVID-19 pandemic on physical activity and sedentary behavior in children living in the U.S.

- Work ID: `psyc-pmc7472405`
- Track: `psych-behavior`
- DOI: `10.1186/s12889-020-09429-3`
- PMCID: `PMC7472405`
- Journal: BMC public health

## Target Work & Canonical Source Anchors

- `pmc_pmc7472405` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7472405&retmode=xml` (SHA-256: `38205461e972773857a659b6cfd947f0197591a5d1ee80fdbec5a935d58c0a9d`)

The target is a 2020 parent-report study of U.S. children aged 5 to 13 years. It describes the previous day's physical activity and sedentary time for each child during April and May 2020, and it compares those values with parents' retrospective ratings of change from February 2020. The printed analytic sample is N = 211 in Table 1, the footnote of Table 3 states n = 207, the footnote of Table 4 states n = 187, and Table 5 states n = 188 for the activity model and n = 187 for the sedentary model. The source XML contains five tables and three figures. No supplementary file was attached to the source, and the precheck found no trial registration, no retraction flag, and no linked code repository.

Every value in this report is one of three kinds. Printed values are numbers that appear in the source tables or text. Derived values are numbers this audit computed from printed values using the stated test or a standard formula. Figure values were not used, because the audited checks rely only on printed tables and text. The audit did not read any value off a figure image.

The methods section states that the tests were chi-square and independent-samples t-tests, that sedentary durations were square-root transformed before t-tests and regressions, and that ordinal logistic regression was used for the parent-perceived change items.

## Audited Claims & Verbatim Quotes

The methods sentence used for the chi-square checks is verbatim: "chi-square and independent samples t-tests compared rates and means for participation in the specific types of PA and SB during the early-COVID-19 period". The Table 2 row for sports practice is printed as "Sports practice/training 41 (19.4) 26 (26.0) 15 (13.5) 5.24 .022". The Table 3 row for playing computer or video games is printed as "Playing computer or video games 50.5 (69.4) 66.3 (79.7) 36.3 (55.2) 2.80 .006". The Table 2 row for jogging is printed as "Jogging/running 43 (20.4) 20 (20.0) 23 (20.7) 0.02 .897 25 (21.2) 18 (19.4) 0.11 0.743". The Table 5 row for the child-age term is printed as "Child age 9-13 years (vs. 5-8 years) 0.838 (0.277) 0.003 2.312 [1.342, 3.979]". The Results text gives the same odds ratio in words: parents of children aged 9 to 13 were "over twice as likely (OR = 2.31, 95% CI [1.34, 3.98])" to report a change toward less activity.

Each quote above was extracted with the verified-quote tool and each corresponds to a check in proof.json. Three of the four checks use a Table 2 or Table 3 row directly. The fourth uses the Table 5 row.

## Deterministic Forensic Verification

Four checks were sealed at REPRODUCED_CLEAN. Each recomputes a value from printed inputs and compares it to the printed value.

1. Contingency, Table 2, sports practice by sex. The 2 by 2 table is 26 of 100 boys and 15 of 111 girls, using the row totals printed in Table 1 and the percentages printed in the row. The reproduced percentages are 26.0 and 13.5, matching the printed values. The uncorrected Pearson chi-square is 5.239 (derived), which rounds to the printed 5.24. The two-sided p is 0.0221 (derived), which rounds to the printed .022. The Yates-corrected p would be about 0.034 and the Fisher exact p about 0.024; the printed value matches the uncorrected Pearson test. Verdict REPRODUCED_CLEAN.

2. Two-sample t statistic, Table 3, playing computer or video games by sex. The printed t is 2.80 and the printed p is .006. The degrees of freedom used are 205, derived from the footnote sample of n = 207 minus two groups. The two-sided p is 0.0056 (derived), which rounds to the printed .006. The check uses only the printed t statistic, because the t-test was run on square-root transformed data that the source does not provide. Verdict REPRODUCED_CLEAN.

3. Regression consistency, Table 5, child age term in the activity model. The printed coefficient is 0.838 with standard error 0.277, both on the log-odds scale. The Wald z is 3.025 (derived). The log-odds confidence interval implied by the printed odds-ratio interval is [0.2942, 1.3810] (derived from the printed [1.342, 3.979]). The coefficient lies inside that interval, and the interval half-width of 1.96 times 0.277 reproduces the printed standard error. The coefficient's own 95% interval computed from the printed inputs is [1.343, 3.979] on the odds-ratio scale. Verdict REPRODUCED_CLEAN.

4. Contingency, Table 2, jogging by age group. The 5 to 8 year group is 25 of 118 children and the 9 to 13 year group is 18 of 93 children (row totals derived from the printed percentages 21.2 and 19.4). The reproduced percentages match. The uncorrected Pearson chi-square is 0.108 (derived), which rounds to the printed 0.11, and the two-sided p is 0.7430 (derived), which matches the printed 0.743. Verdict REPRODUCED_CLEAN.

Rounding bounds were computed, not asserted. For check 3, the printed estimate and standard error each carry three decimals, so the true values lie within 0.0005 of the printed ones. Over that range the lower odds-ratio bound lies between 1.3412 and 1.3452, and the upper bound lies between 3.9727 and 3.9845. The printed bounds 1.342 and 3.979 both fall inside these ranges.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a chain of printed inputs, a stated test, and a printed output. For the contingency checks, the printed p matches the uncorrected Pearson test in both rows checked. If a Yates correction had been applied, the sports-by-sex p would be about 0.034 instead of the printed .022, which is a value the audit did not find in the table. For the t-test check, the printed p would have to be about .0056 to round to .006, which it does. For the regression check, the printed standard error limits how far the interval can move, and the rounding bounds above show that the printed interval is consistent.

Several other printed values could not be reproduced exactly, and they are not counted as findings (see the falsification section). Each one was checked against the alternative explanations that could account for it. Most do not change a significance decision. The one exception is the sidewalks and roads odds ratio in the Results text: if its printed upper bound of 4.60 were taken at face value, its p value would be about 0.09 rather than the printed .038. That bound is recorded as a single-cell typo because the same sentence's Wald statistic and p value contradict it, and a reviewer may wish to confirm it against the published article.

## Falsification Checks & Alternative Explanations

The methods quote required for each REPRODUCED_CLEAN verdict is recorded in proof.json. The falsification checks below list the alternatives that were considered and the discrepancies that were recorded but not counted. Each value is printed unless marked derived.

Discrepancies not counted, with reasons:

- Table 5, PA model, female term. The printed odds ratio is 0.068. The printed coefficient -0.269 gives an odds ratio of 0.764 (derived), and the printed interval [0.447, 1.307] has a geometric midpoint of 0.764 (derived). The other cells contradict the printed 0.068, so this is treated as a single-cell typo and not counted.
- Table 5, sedentary model, intercept 1. The printed p is .613. The printed estimate -0.210 with SE 1.404 gives a Wald p of 0.881 (derived). Both values are non-significant, so the decision is unchanged and the value is not counted.
- Table 5, sedentary model, income below $24,999. The printed p is .316 against a Wald p of 0.310 (derived). The printed odds-ratio interval [0.385, 19.20] differs from the Wald interval [0.393, 18.83] (derived). The paper does not state its interval method, so a profile-likelihood interval could explain the difference, and it is not counted.
- Table 5, activity model, income $55,000 to $94,999. The printed interval is [0.554, 3.54], but the printed coefficient 0.129 with SE 0.367 gives an upper bound of 2.336 (derived). The upper bound 3.54 is the same value printed for the income-below-$24,999 row, so this is a single-cell typo that the other cells contradict, and it is not counted.
- Table 5, activity model, Hispanic term. The printed odds ratio is 2.389 against 2.380 (derived) from the printed coefficient 0.867. The difference is 0.009 and is below the counting threshold.
- Table 3, t-test p values. For playing games the p is counted above. For watching television by sex the printed p is .456 against a derived p of 0.157 from t = -1.42 with 205 degrees of freedom. For riding or driving in a car the printed p is .831 against a derived p of 0.749. Neither difference changes a significance decision.
- Table 3, t-test signs. Reading a book by sex has a printed t of +1.33, but the printed male mean (34.7) is below the female mean (47.2). Hanging out with friends by age has a printed t of -0.22, but the 5 to 8 year mean (64.8) is above the 9 to 13 year mean (58.8). Because the tests were run on square-root transformed data that is not printed, the sign cannot be recomputed from the printed summaries, and the values are not counted.
- Table 2, biking by sex. The printed chi-square is 0.92 with p .337. Using the printed counts (35 of 100 boys, 46 of 112 girls, where 112 is implied by the printed 41.1 percent) the uncorrected chi-square is 0.82 (derived) with p 0.364. The gap is under 0.2 units, so it is not counted.
- Table 2, age-column p values. Several printed age p values match Fisher's exact test rather than Pearson's chi-square, while the printed chi-square values match Pearson. For the classes row the printed chi-square is 3.97 and the printed p is .053; Pearson gives 0.046 and Fisher gives 0.053. For the other-activities row the printed p is .067; Pearson gives 0.039 and Fisher gives 0.067. The paper does not disclose which test produced each p, so the mixed scheme is treated as an undisclosed alternative and not counted.
- Text, sign of the age coefficients. The Results text gives an ordered log-odds estimate of -.838 for the activity model and .623 for the sedentary model. Table 5 prints +0.838 and -0.623. The odds ratios in the text (2.31 and 0.54) agree with the table signs, so the sign difference is treated as a convention difference and not counted.
- Text, sidewalks and roads odds ratio. The Results text gives OR = 1.92, 95% CI [1.04, 4.60], Wald = 4.28, p = .038. The printed odds ratio and Wald statistic imply an upper bound of about 3.56 (derived), and an upper bound of 4.60 would imply a p of about 0.09 (derived). The upper bound 4.60 is repeated from the home-location interval in the same paragraph, so it is treated as a single-cell typo contradicted by the same sentence's statistics and is not counted. A reviewer may wish to confirm this value against the source.
- Participant flow. The text states 325 parents expressed interest, 41 were not eligible, 31 were removed for incomplete baselines, and 14 lacked child PA and SB data, leaving 211. Those numbers subtract to 239 (derived), not 211. The difference of 28 would be explained by an exclusion the paper does not describe, so it is not counted.
- Table 1, child age is printed as "8.73 + 2.58". The plus sign is presumably the plus-minus symbol. This is a typesetting issue and is not a statistic.

## Limitations & Scope of Verdict

The verdict covers four checks: two chi-square comparisons, one t-statistic p value, and one regression coefficient interval. It does not cover the Table 3 means and standard deviations, because the source does not provide the square-root transformed data needed to reproduce the t statistics. It does not cover the Table 4 coefficients, because only the coefficients and model R-squared values are printed, without standard errors. The model-level p values in Table 4 are consistent with an F test on the printed R-squared values with eight predictors and n = 187, but that comparison is derived from an assumed predictor count and was not sealed as a check.

Row denominators vary across the paper. The printed Table 2 percentages imply different male and female denominators in several rows (for example 99 boys for the free-play row and 112 girls for the biking row), and the analytic sample is stated as 211 overall. Each sealed check uses the denominators implied by its own printed percentages, which is stated in its parameters.

No supplementary tables, no analysis code, and no raw data were available to this audit. The verdict describes only what the printed tables reproduce. It does not assess the measurement design, the parent-report method, or whether the survey sample represents U.S. children, which the paper itself discusses as a limitation.

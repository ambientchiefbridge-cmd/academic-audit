# Audit Report: The Theory of Planned Behavior during the COVID-19 pandemic: A comparison of health behaviors between Belgian and French residents.

- Work ID: `psyc-pmc8568184`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0258320`
- PMCID: `PMC8568184`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML record for PMC8568184 (`pmc_pmc8568184`, SHA-256 `67bed52e07d59c3278c8832e32dde82b1ff7010e1ea7295b99691fa4272dcfd2`). The study reports an online survey of 4804 respondents (3744 living in Belgium, 1060 in France) collected between March 18 and April 19, 2020. It compares a Theory of Planned Behavior model for handwashing and limitation of social contacts. The source contains three tables: Table 1 (sociodemographics), Table 2 (handwashing correlations, group means, standard deviations and Welch F tests) and Table 3 (the same structure for limitation of social contacts). The results text reports eight paired-sample t-tests.

The questionnaire, full data and analysis code are stated to be on a project repository. They were not downloaded and were not retrieved for this audit, so every check below uses only the article text and tables.

Precheck found one published correction linked to the article (Crossref notice dated 2024-12-11), recorded in the `prior_scrutiny` field. The correction text was not retrieved, so its content is not evaluated here.

## Audited Claims & Verbatim Quotes

Six checks are sealed. Each rests on a verbatim quotation from the cached source:

1. Paired t-test, Belgian social norms compared with social contacts: "t [3743] = -2.838, p = .005" (two-tailed).
2. Paired t-test, Belgian intentions: "t [3743] = 33.435, p < .001".
3. Paired t-test, Belgian perceived control: "t [3743] = 89.456, p < .001".
4. Table 1, age row: "42.48 (16.69)" for 3744 Belgian respondents, "37.09 (13.89)" for 1060 French respondents, and "41.29 (16.27)" for the total of 4804.
5. Paired t-test, French intentions: "t [1059] = 43.196, p < .001".
6. Paired t-test, French social norms: "t [1059] = -7.504, p < .001".

The methods statement "A total of 4804 respondents participated in this study. Of them, 3744 indicated living in Belgium and 1060 in France" matches the Table 1 N row and the abstract, and is used as the methods quotation for check 4.

## Deterministic Forensic Verification

Sealed checks, all reproduced at the printed precision (6 checks run, 6 passed, 6 sealed):

- Check 1 (t = -2.838, df 3743): the two-tailed p is 0.00456, which rounds to the printed .005. The one-tailed value (0.00228) would print as .002, so the printed p corresponds to a two-tailed test.
- Check 2 (t = 33.435, df 3743): two-tailed p = 1.1e-214, consistent with "< .001".
- Check 3 (t = 89.456, df 3743): two-tailed p underflows double precision (scipy returns 0), consistent with "< .001".
- Check 4 (Table 1 age, subgroup weighted-mean conservation): the pooled mean is (3744 x 42.48 + 1060 x 37.09) / 4804 = 41.2907, printed 41.29. The pooled sample SD from the two group SDs and sizes is 16.267, printed 16.27. The two group sizes sum to the printed total N of 4804.
- Check 5 (t = 43.196, df 1059): two-tailed p = 7.3e-236, consistent with "< .001".
- Check 6 (t = -7.504, df 1059): two-tailed p = 1.3e-13, consistent with "< .001".

Rows run by hand and not sealed:

- Paired t-tests, remaining three of eight: Belgian attitudes (t = -6.051, df 3743, two-tailed p = 1.6e-09), French attitudes (t = -6.216, df 1059, p = 7.3e-10) and French perceived control (t = 15.914, df 1059, p = 2.7e-51). Each agrees with its printed "p < .001".
- Welch F tests, 10 rows (Table 2 and Table 3). The recomputed p values, using numerator df 1 (two groups) and the printed denominator df, are: Table 2, 1.000 (attitudes, F = 0.00), 0.182 (social norms, F = 1.78), 0.00272 (perceived control, F = 9.01), 0.0239 (intentions, F = 5.11) and 0.00597 (handwashing, F = 7.58). Table 3, 0.00155 (attitudes, F = 10.05), 0.000004 (social norms, F = 21.52), 1.6e-07 (perceived control, F = 27.65), 0.000004 (intentions, F = 21.24) and 0.791 (social contacts, F = 0.07). All ten agree with the printed p column. These rows were not sealed because the numerator degrees of freedom are not printed. The value 1 follows from the two-group design, but the kernel requires a printed or bound df1 and none exists in the source.
- Correlations, 40 values (20 per table, Belgian upper triangle with n = 3744 and French lower triangle with n = 1060). For each r, the two-tailed p was computed from its n and compared with the printed stars (** = p < .01). All 40 agree. Rounding bounds of plus or minus 0.005 in r do not change any star decision. Table 3 Belgian perceived control with social contacts (r = .03, p = 0.066) and French perceived control with social norms (r = .01, p = 0.745) are unstarred, consistent with the text's statement that these associations were absent.
- Table 1 total percentages (5 rows). Each total equals the n-weighted mean of the two group percentages at printed precision: women 76.21 (printed 76.2), university diploma 77.10 (printed 77.1), infected 10.40 (printed 10.4), family or friends infected 26.41 (printed 26.4) and medical field 27.21 (printed 27.2). Percentages printed without counts were not tested with grim, because the group n's are large and one printed decimal at that size is not a substantive test.
- Table 2 and Table 3 total means (10 rows). Each printed total mean equals the n-weighted mean of the two group means at printed precision. For example, Table 2 social norms: (3.98 x 3744 + 3.93 x 1060) / 4804 = 3.969, printed 3.97.
- Table 2 and Table 3 total SDs (10 rows). Five differ from the recomputed pooled SD by more than half a unit in the last printed decimal: Table 2 intentions (recomputed 0.6675, printed 0.66), Table 2 handwashing (0.9353, printed 0.93), Table 3 attitudes (0.8136, printed 0.82), Table 3 perceived control (1.3442, printed 1.35) and Table 3 social contacts (0.7966, printed 0.79). These are listed as inconclusive, not as findings. The paper discloses listwise deletion and prints no n for the pooled values, so the n behind each total is not stated, and the pooled SD depends on it. No subset calculation was run to establish whether a permitted n reproduces the printed SD.

Discrepancy listed but not sealed: the results text reports the French paired tests for intentions (t[1059] = 43.196, Cohen's d = 0.50) and perceived control (t[1059] = 15.914, Cohen's d = 1.33). For a paired t-test, d equals t divided by the square root of n. The Belgian rows follow this identity: 33.435 / sqrt(3744) = 0.546, printed 0.55, and 89.456 / sqrt(3744) = 1.462, printed 1.46. For the French rows, 43.196 / sqrt(1060) = 1.33 and 15.914 / sqrt(1060) = 0.49. The printed d values for the French intentions row (0.50) and perceived control row (1.33) therefore do not match their printed t values, and the values 1.33 and 0.49 would correspond to the other row. The group means in Tables 2 and 3 are consistent with either pairing. The p values of these rows pass (checks 5 and 6). No kernel mode tests a paired d against a paired t, so the pairing is recorded here and not sealed.

Kernel results: 6 checks were sealed. Each passed. No kernel failure was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the six sealed checks and the verdict. No counterfactual value was needed because no sealed check failed.

Sensitivity to rounding: for check 1, the t statistic could lie between -2.8375 and -2.8385 before rounding. The two-tailed p then ranges from 0.004557 to 0.004571, which rounds to .005 throughout. For checks 2, 3, 5 and 6, the t values are far from any boundary at which the printed "< .001" would change, so their rounding bounds do not matter. For check 4, the total mean 41.29 has rounding bounds of 41.285 to 41.295, and the computed 41.2907 lies inside them. The total SD 16.27 has bounds of 16.265 to 16.275, and the computed 16.2670 lies inside them.

Values derived from printed numbers: all p values, the pooled mean and SD, the d-to-t identity checks and the correlation p values. Values printed in the source: every t statistic, df, p, n, mean and SD used as an input. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Alternative explanation 1, a one-tailed test. The p for check 1 could have been reported one-tailed. The one-tailed p for t = -2.838 is 0.00228, which would print as .002, not .005, so the printed value is consistent only with a two-tailed test. The methods text says paired-sample t-tests were used without naming a tail.

Alternative explanation 2, listwise deletion. The paper states that it relied on listwise deletion. The group sizes (3744 and 1060) are printed and sum to the printed total, and the paired-test df (3743 and 1059) are consistent with those group sizes. The paired tests therefore use the full group n's as printed. The Table 2 and Table 3 SD totals were not sealed because their n is not printed (see the deterministic section).

Alternative explanation 3, the Welch numerator df. The Welch F rows were not sealed, because the numerator df is not printed. Their p values reproduce with df1 = 1, which is the value implied by two groups, but that reproduction is recorded as a hand check only.

Alternative explanation 4, a published correction. A published correction is linked to the article (Crossref, 2024-12-11). Its content was not retrieved. The sealed values were checked against the article as cached, not against the correction.

Unsealed discrepancy, paired d and t pairing for the French rows: described in the deterministic section. Two readings were examined. One pairs the printed t values with the intentions and perceived control rows as the text prints them, and the other swaps them. The printed data do not establish which reading the authors intended, so no sealed finding is made.

Pre-audit scrutiny: one published correction is linked to the article and is recorded in the proof object. It is not treated as a finding in this audit.

## Limitations & Scope of Verdict

The audit used the PMC JATS XML for the article and its three tables. The questionnaire, the analysis code and the raw data were not downloaded and were not retrieved. The paired-test d values, the correlation n's and the pooled total SDs in Tables 2 and 3 therefore could not be checked against the source data.

The verdict REPRODUCED_CLEAN is limited to the six sealed checks: five paired-sample t statistics with their printed p values, and one pooled age mean and SD. These are recomputation checks on printed numbers. They show that the printed values are internally consistent at printed precision. They do not show that the underlying analysis was correct.

The verdict does not cover the unsealed French paired d and t pairing, the ten Welch F rows (not sealed for lack of a printed numerator df), the five Table 2 and 3 SD totals listed as inconclusive, the three remaining paired t-tests, or the content of the 2024 correction notice. Each of these is described above with the reason it was not sealed. Nothing in this report asserts intent on the part of the authors.

# Audit Report: Fear of Uncertainty Makes You More Anxious? Effect of Intolerance of Uncertainty on College Students' Social Anxiety: A Moderated Mediation Model

- Work ID: `educ-pmc7505734`
- Track: `education-policy`
- Publication year: 2020
- Journal: Frontiers in Psychology (cached JATS source)

## Target Work & Canonical Source Anchors

The audited source is the JATS XML full text of PMC7505734, cached from NCBI E-utilities. The study is a cross-sectional survey of 533 valid questionnaires from undergraduates at one university in China. It examines whether intolerance of uncertainty (IU) predicts social anxiety (SA), whether rumination mediates that relation, and whether pessimistic explanatory style (PES) moderates the direct and first-stage paths. The analysis uses SPSS PROCESS Models 4 and 8, reported in Table 2 and summarized in the Results text. Table 1 gives means, standard deviations and a six-variable correlation matrix with a printed significance legend; Table 3 gives conditional direct and indirect effects at three PES levels with bootstrap intervals.

The abstract prints only the sample size (533 students). The cached source contains three figures, which were not examined, and no supplementary file. No value in this report was read from a figure image or a supplement.

## Audited Claims & Verbatim Quotes

The audited claims fall into three groups. The first is the sample composition in the Methods: the return rate (570 distributed, 533 valid, printed as 93.50%), the sex split (233 males, 43.71%; 300 females, 56.29%), the only-child split (166, 31.14%; 367, 68.86%), and the grade split (430 freshmen, 80.67%; 75 sophomores, 14.07%; 27 juniors, 5.07%). The second group is the correlation matrix of Table 1, whose significance stars are read against the table legend. The third group is the regression output: the Table 2 coefficients with standard errors and printed 95% intervals, and the Results-text values for the total, direct, a-path and b-path effects of the simple mediation model, each with a t statistic and interval.

Each claim was quoted from the cached XML with exact-match extraction from the source and carries its verbatim source sentence or table row. The quotes for the two percentage discrepancies are the Methods sentence "A total of 570 questionnaires were distributed, and 533 valid questionnaires were recovered (93.50% recovery rate)" and the grade sentence "430 freshmen (80.67%)". The quote for the star discrepancy is the Table 1 row "Social anxiety 52.58 10.63 -0.05 -0.07 0.39*** 0.15** 0.49***" with the table legend "*p < 0.05; **p < 0.01; ***p < 0.001".

## Deterministic Forensic Verification

Thirty-one checks were run and sealed. Three are discrepancies, sealed as FINDING_CONFIRMED with a severity tier and a headline impact. Twenty-eight pass.

Discrepancies sealed:

1. Recovery rate (`chk-f1-recovery-rate-pct`, contingency, tier 3). 533 of 570 is 93.5088%, which rounds to 93.51. The printed value is 93.50.
2. Freshman share (`chk-f2-freshmen-pct`, contingency, tier 3). 430 of 533 is 80.6754%, which rounds to 80.68. The printed value is 80.67. The exact value is 0.0054 points from the printed value, just above the 0.005 half-unit at two decimals. Contingency percentages are checked with no tolerance, so this is sealed.
3. Star label for the SA-PES correlation (`chk-r14-sa-pes`, nhst r-test, tier 3). For r = 0.15 with n = 533, the two-tailed p is 0.00051 and the one-tailed p is 0.00026. Both are below 0.001, which the legend assigns to ***. The printed ** asserts p of at least 0.001. The kernel returns MINOR_NHST_DRIFT for this printed star.

Passing checks sealed as REPRODUCED_CLEAN:

- Table 1 correlation matrix, all 15 coefficients, each as an r test with the printed star level as the bound and the degrees of freedom derived as N - 2 = 531. Fourteen pass. The one that does not pass is the discrepancy above.
- Methods sample partitions: sex split 233 plus 300 with total 533, only-child split 166 plus 367 with total 533, and the sophomore and junior percentages, each reproducing at 533.
- Table 2 Model 1 and Model 2 coefficients (seven rows, B with SE and printed 95% CI). Each printed interval contains its coefficient and reproduces within rounding of B and SE. The primary row, IU x PES in Model 1 (B = 0.22, SE 0.08, 95% CI [0.05, 0.38]), is the moderation coefficient on which the moderated mediation claim rests.
- Results-text coefficients for the simple mediation model (Model 4), each with its t statistic and interval: total effect 0.57 (t = 9.67, CI [0.46, 0.69]), direct effect 0.37 (t = 6.50, CI [0.26, 0.49]), a-path 0.48 (t = 8.23, CI [0.36, 0.59]) and b-path 0.42 (t = 10.30, CI [0.34, 0.50]).

Derived values recomputed for this report: the Table 3 direct effects equal 0.36 + 0.22 x PES (0.228, 0.36 and 0.492 at PES = -0.6, 0 and +0.6), matching 0.23, 0.36 and 0.49. The Table 3 mediated effects equal (0.45 - 0.25 x PES) x 0.42 (0.252, 0.189 and 0.126), matching 0.25, 0.19 and 0.13. The decomposition shares 65.52% and 34.48% equal 0.38/0.58 and 0.20/0.58 exactly. The correlations quoted in the Results text (IU with SA 0.39, rumination with SA 0.49, PES with rumination 0.21) match Table 1.

Items not sealed, each listed with its reason in the examination inventory:

- Table 1 gender mean 0.57. The gender coding is not stated. Coding females as 1 gives 0.5629 (printed 0.56); coding males as 1 gives 0.4371 (printed 0.44). No printed count gives 0.57, so the mean cannot be tested without a coding rule.
- Grade counts sum to 532 (430 + 75 + 27) against 533 valid questionnaires. The paper prints no missing or unknown grade count, so the one-person shortfall is listed and not sealed.
- Table 2 Model 2 F = 21.67 with R2 = 0.17. With three listed predictors and n = 533, F(3, 529) = 36.1. The printed F instead fits about five predictors. The paper does not state the extra terms, so the degrees of freedom are unstated.
- Results text simple slopes (0.14 at M + 1 SD, 0.58 at M - 1 SD) against Table 3 direct effects (0.49 at +0.6 PES, 0.23 at -0.6 PES). The text labels its values as standardized and Table 3 reports unstandardized B, so the two are not matched quantities. The text also says the relation is more positive at high PES while its own numbers run the other way.
- Table 3 bootstrap intervals, which are not symmetric Wald intervals and were not tested.
- The decomposition sentence gives the direct effect as 0.38, while the preceding sentence gives 0.37; the scale of the decomposition is not stated.
- Alpha coefficients and the Harman figures, which have no second printed source.

Counts for this report: 31 checks run, 31 sealed. Three discrepancies and 28 passing checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the recovery rate, the printed 93.50% would follow from truncation of 93.5088%. The paragraph's other percentages do not truncate: 68.8555% prints as 68.86, 56.2852% as 56.29, and 14.0713% as 14.07. Other denominators do not reproduce the printed value: 533/569 is 93.67% and 533/571 is 93.35%. No whole count with denominator 570 gives 93.50 (532/570 is 93.33%, 534/570 is 93.68%).

For the freshman share, 430/533 is 80.6754%. The printed value would follow from truncation, as in the recovery rate. The adjacent sophomore and junior values round conventionally (14.07 and 5.07), so the truncation reading does not fit the paragraph. Other denominators do not reproduce the value: 430/532 is 80.83% and 430/534 is 80.52%.

For the star label, the two-tailed p at the lower and upper rounding bounds of r (0.145 and 0.155) is 0.00079 and 0.00033. Each is below 0.001, so the rounding of the coefficient does not move it above the ** threshold. Degrees of freedom do not change this result for any sample size near 533.

Sensitivity of the conclusion: the moderated mediation conclusion depends on the Table 2 interaction coefficient (IU x PES, B = 0.22 in Model 1 and -0.25 in Model 2) and on the Table 2 rumination and interaction values. Each of these passed its interval and rounding test. The three discrepancies are in the descriptive Methods and in one correlation star. None of them enters a regression coefficient, so none changes the estimates or the direction of the reported moderated mediation.

## Falsification Checks & Alternative Explanations

For each discrepancy, the benign alternatives that the paper does not rule out were checked. For the recovery rate and the freshman share, alternative denominators (570, 569, 571, 532, 534) and alternative counts (532, 534, 429) were run against the printed value. None reproduces the printed value together with the rest of its paragraph. The table footnotes for Table 1 and Table 2 define no alternative denominator for these figures, and the paper states that participants were required to answer all items, which argues against a missing-data denominator.

For the star label, the alternatives are the tail choice (one-tailed and two-tailed) and the degrees of freedom. Both tails give p below 0.001, and degrees of freedom of N - 2 = 531 or any value above 100 give the same result. The footnote defines the three star levels, so the star is compared with the printed p-value bound and not with a different convention.

The unsealed items were checked against the alternatives the paper leaves open. The gender mean fails under both coding rules. The grade shortfall could arise from an unanswered item, and the paper does not rule that out, so it is listed rather than sealed. The Model 2 F statistic could arise from extra covariates that the paper does not list, so its degrees of freedom are unstated. The simple-slope comparison fails for a scale reason that the paper does not reconcile. The bootstrap intervals rest on a resampling procedure that the paper describes but does not reproduce in the table.

The paper's text uses the phrase "more positive under high level of PES" for the IU to SA relation. This wording matches the Table 2 interaction sign (positive for IU x PES in Model 1) and the Table 3 direct effects. It does not match the text's own simple-slope values, which are reported as 0.14 at high PES and 0.58 at low PES. This disagreement is recorded in the examination inventory and is not sealed.

## Limitations & Scope of Verdict

The verdict covers only the deterministic checks described above, performed on the JATS XML text of this paper. The three figures and the supplement were not examined. Only the Results-text regression values and the Table 2 and Table 3 values were checked against each other, and the Table 3 intervals were not tested because they are bootstrap intervals.

The cross-sectional design and the self-report measures limit what the coefficients can show, but these are design matters and are outside the checks in this bundle. The three discrepancies are small and descriptive. None changes an estimate, an interval, or the direction of the moderated mediation result, so the headline impact is recorded as not affecting the headline. The unsealed items are listed with their reasons and are neither confirmed nor ruled out by this report.

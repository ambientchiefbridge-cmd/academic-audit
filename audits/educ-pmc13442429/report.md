# Audit Report: A study of the effect of peer-led instruction on the improvement of swimming skills of university students

- Work ID: `educ-pmc13442429`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1768744`
- PMCID: `PMC13442429`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13442429` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13442429&retmode=xml` (SHA-256: `b98275c859d9612796454de5c55c6a6c1ca7f2a27f0e2eec41c43e6909fde06b`)

The article reports a quasi-experimental comparison of two intact university swimming classes, 40 students in a traditional teacher-centred group and 40 in a peer-led group, over a 12-week course. The primary outcome is 25-m breaststroke kick time, measured before and after the course. The article contains five tables and one figure. Tables 1 to 5 hold baseline characteristics, a baseline correlation matrix, post-experiment comparisons, gender-stratified means and questionnaire scores. The precheck found no supplementary files in the cached source, and no supplementary material was retrieved for this audit.

The audit covers the printed numbers in Tables 1 to 5 and the statistics quoted in the Abstract, Methods and Results. The article prints no standard errors, no test statistics for the within-group, questionnaire and ANOVA comparisons, and no F statistic for the mixed-design ANOVA described as the primary model.

## Audited Claims & Verbatim Quotes

The audit checked six claim groups. First, the participant flow: 260 students screened, 34 and 18 excluded, 208 remaining, and 80 analysed. Second, the between-group comparison of improvement, reported as t(78) = 2.56, p = 0.02, Cohen's d = 0.57. Third, the within-group improvements of 8.3% and 12.5% in Table 3. Fourth, the gender-stratified means in Table 4. Fifth, the baseline correlations in Table 2, including height (r = -0.26, p = 0.025) and standing long jump (r = -0.38, p = 0.001). Sixth, the Table 1 counts of 20 males and 20 females in each group.

The participant flow sentence reads: "Of the initial 260 students, 34 did not meet swimming competency criteria, and 18 were excluded due to incomplete data". The Methods add: "After eligibility screening, 208 students met the inclusion criteria" and "The final analytical sample was defined a priori as 40 students per condition". The between-group test sentence reads: "group achieved significantly greater improvements than the traditional instruction group ( t (78) = 2.56, p = 0.02; Cohen' s d ≈ 0.57)". Table 4 prints the traditional and peer-led male and female pre- and post-test values, with each row giving a mean and an SD.

## Deterministic Forensic Verification

Five checks are sealed, and all five are recorded as FINDING_CONFIRMED: four subgroup conservation checks (one per group and time point, comparing the two Table 4 gender means with the Table 3 overall values) and one p-value check on the between-group t-test.

Participant flow. The printed counts reconcile: 260 - 34 - 18 = 208, which the Methods print. The Methods then define the analysed sample a priori as 40 students per condition, which gives 80. This row is explained and not sealed. The paper does not say how 40 students were chosen from those available in each condition.

Subgroup conservation. For each Table 4 cell, the two gender means were combined with the stated n of 20 per gender. The weighted mean of the two subgroup means is 35.25 at pre-test for the traditional group, against a printed overall of 42.3 (gap 7.05 s, derived). The same arithmetic gives 32.55 against 38.8 (gap 6.25 s) for the traditional post-test, 35.25 against 41.9 (gap 6.65 s) for the peer-led pre-test, and 30.85 against 36.7 (gap 5.85 s) for the peer-led post-test. Each overall mean lies outside the range of its two subgroup means, which no non-negative weighting can produce. The pooled SDs derived from the subgroup values (3.35, 3.20, 3.20 and 2.93) also fall outside the rounding intervals of the printed overall SDs (3.5, 3.4, 3.8 and 3.2). The sealed checks record these four cells as conservation failures, using the values as printed.

Between-group t-test. The printed t of 2.56 with 78 degrees of freedom gives a two-tailed p of 0.0124, which rounds to 0.01. The paper prints 0.02. The one-tailed p would be 0.0062. Cohen's d of 0.57 agrees with the printed t and n of 40 per group.

Correlation p-values. Table 2 prints no sample size. At n = 80, the height correlation of -0.2612 gives p = 0.019 against the printed 0.025, and the standing long jump correlation of -0.3834 gives p = 0.0004 against the printed 0.001. At n = 74, the same correlations give 0.025 and 0.001, and the vital capacity correlation (-0.3676) also gives the printed 0.001. One unstated sample size reproduces every printed Table 2 p value, so these rows are not sealed.

Five checks are sealed, and the remaining rows were checked by hand. Hand checks that passed or fell inside rounding: the traditional improvement of 8.3%; the peer-led improvement of 12.5% (the derived value is 12.41%, inside the rounding interval 12.19 to 12.63); the four Table 4 improvements (7.8, 11.6, 7.5 and 13.3 percent); the Table 1 counts of 20 + 20 = 40 in each group; the Table 2 correlations for body weight and sit-and-reach (p = 0.090 and 0.65, both above 0.05) and for the 50-m sprint (p below 0.0001); and the match between Table 3, Table 1 and the Results text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows each Table 3 group mean beside the two Table 4 gender means for the same group and time point. In every case the group mean lies above both gender means.

For the between-group test, the two-tailed p falls to 0.01 at df 78. A p of 0.02 would need df of about 30 or fewer (p = 0.0157 at df 30, derived). The paper prints df of 78 and describes an independent-samples test on two groups of 40, so the printed df does not support 0.02. At alpha 0.05 the decision is unchanged.

The subgroup gaps are large, between 5.85 and 7.05 seconds. The mean of two values lying between 34.5 and 36.0 cannot reach 42.3, so the gap does not depend on the choice of weights. A printed sample size per gender different from 20 would be needed to change the subgroup arithmetic, and Table 1 prints 20 males and 20 females in each group.

## Falsification Checks & Alternative Explanations

Subgroup missingness. Table 3 prints n = 40 for each group, equal to the male and female counts of 20 in Table 1. The Methods use complete-case analysis, but the printed n already reflects it, so missingness does not explain the gap.

Rounding. Every printed mean and SD is given to one decimal. The gaps in Table 4 exceed the combined rounding allowance of 0.05 on each value by a wide margin. The pooled SD gaps are also outside the one-decimal intervals.

Tailedness. The Methods state two-tailed tests at alpha 0.05. The one-tailed alternative for the t-test (0.0062) does not reproduce the printed value either.

Degrees of freedom. The t-test df of 78 is printed with the statistic. A Welch-type df would be lower and would raise the p-value, but a df of about 30 or below would be needed to round to 0.02, and the paper gives no unequal-variance test or df.

Correlation sample. Table 2 prints no n. A sample of 74 with complete fitness data would reproduce all of its printed p values, so the correlations are treated as rows with unstated degrees of freedom.

Interpretation. The article describes the gender comparisons as descriptive and exploratory and says no interaction test was run. The between-group comparison uses the Table 3 values, which are internally consistent except for the p-value noted above. Tables 3 and 4 describe the same outcome in the same students, though, and the paper does not show which table is right. The effect of the subgroup discrepancy on the headline comparison is therefore unclear.

Not tested. The within-group p-values in Table 3 and Table 4, the baseline p-values in Table 1, the questionnaire p-values in Table 5, and the mixed-design ANOVA could not be recomputed because the test statistics, degrees of freedom, and standard deviations of change scores are not printed. Their values are reported as untested rather than as consistent.

## Limitations & Scope of Verdict

The verdict is limited to the printed values in the cached full-text source. The audit recomputed each sealed check from those values only and did not access the raw data, the analysis code, or any supplementary file. No supplementary material was retrieved, and none is cited.

The findings concern internal arithmetic and printed statistics. They do not assess whether peer-led instruction causes greater improvement. The article itself describes the design as quasi-experimental with intact classes and no random assignment, and the audit adopts that description without evaluating it.

The subgroup and p-value findings are arithmetic discrepancies in the printed tables and text. Each is sealed as a deterministic finding with its own counterfactual. None is a claim about intent or about how the data were collected. The selection of 40 students per condition from the 208 available is not described, which limits what can be said about the analysed sample.

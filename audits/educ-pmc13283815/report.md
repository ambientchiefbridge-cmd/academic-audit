# Audit Report: The longitudinal relationship between helicopter parenting and depressive symptoms among university students: the serial mediating roles of exercise behavior and physical self-esteem

- Work ID: `educ-pmc13283815`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1834318`
- PMCID: `PMC13283815`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13283815` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13283815&retmode=xml` (SHA-256: `8bda88ab56ffb89e68683b0b694d6ad651e544c291c140b2d68ba972e12fdf0f`)

The paper reports a three-wave online survey of Chinese university students, collected at six-month intervals. Wave 1 enrolled 551 students from five universities in four provinces. The final analysis sample is 491 after 8 incomplete-response exclusions and 17 outlier exclusions. The model is a serial mediation (PROCESS Model 6) with exercise behavior at Wave 2, physical self-esteem at Wave 2, and depressive symptoms at Wave 3, with gender as a covariate and 5,000 bootstrap samples for indirect effects. The article prints two tables and two figures. Table 1 gives correlations with means and standard deviations. Table 2 gives direct and indirect effects with bootstrap intervals. Precheck found no retracted references among the 44 extracted reference DOIs and no prior scrutiny notice for the target work. Figure images were not digitized in this audit.

## Audited Claims & Verbatim Quotes

Claim A, attrition comparison (Participants section): "Independent-samples t -tests indicated no significant differences in age, t (549) = -0.31, p = 0.757, or T1 helicopter parenting scores, t (549) = 0.88, p = 0.379."

Claim B, attrition chi-square (Participants section): "A chi-square test showed no significant difference in gender distribution between the two groups, χ2 (1, N = 551) = 0.16, p = 0.691."

Claim C, scale descriptions (Measures section): the physical self-perception profile is described as having "30 test items" on "a 4-point scoring system", and the Self-Rating Depression Scale as having "20 test items" on "a 4-point scoring system".

Claim D, Table 1 descriptive row: "M 1.99 24.67 2.76 3.10 SD 1.46 17.71 2.36 1.92", with columns in the order T1 helicopter parenting, T2 exercise behavior, T2 physical self-esteem, T3 depressive symptoms.

Claim E, Table 2 direct effect: B = 0.7043, SE = 0.1471, beta = 0.2129, bootstrap 95% CI 0.4153 to 0.9932. Indirect effects are reported in the text as B = 0.0307 (exercise), B = 0.0646 (physical self-esteem) and B = 0.0140 (serial).

## Deterministic Forensic Verification

Rows run: 2 text significance tests, 2 Table 1 descriptive rows checked against the bounded-distribution kernel (the M/SD pairs for physical self-esteem and depressive symptoms), and derived arithmetic on participant counts, retention, the chi-square statistic, the Table 2 standardized-to-unstandardized ratios, the Table 1 correlation significance levels, the direct-effect interval, the correlation matrix, and the Table 2 star labels. Rows sealed: 4. Substantive checks that reproduced: 2 (both attrition t-tests). Checks that failed the kernel: 2 (both Table 1 standard deviations).

| Row | Printed | Recomputed | Result |
|---|---|---|---|
| t(549) = -0.31, age | p = 0.757 | p = 0.7567 | reproduces, sealed |
| t(549) = 0.88, T1 parenting | p = 0.379 | p = 0.3792 | reproduces, sealed |
| T2 physical self-esteem, SD | 2.36 (mean 2.76, scale 1 to 4) | max feasible SD 1.48 | infeasible, sealed |
| T3 depressive symptoms, SD | 1.92 (mean 3.10, scale 1 to 4) | max feasible SD 1.38 | infeasible, sealed |
| Attrition chi-square, gender | chi2 = 0.16, p = 0.691 | chi2 = 0.0023, p = 0.961 | does not reproduce, report only |
| Participant counts by wave | 551, 523, 516, 491 | subgroup sums match all four totals | reconciles, derived |
| Retention | 89.1% | 491 / 551 = 89.11% | reproduces, derived |
| Correlation matrix | six printed r values | all eigenvalues positive (0.695, 0.787, 0.915, 1.603) | positive definite, derived |

Printed values used: all Table 1 M and SD cells, all Table 2 cells, the two t-tests, the chi-square, and the participant counts. Derived values: the recomputed p-values, the SD ceilings, the ratio analysis in the next section, the correlation significance levels, and the retention percentage. No value was read from a figure image.

The SD check for physical self-esteem gives a kernel ceiling of 1.4797 at n = 491 (sample SD basis). The printed SD of 2.36 exceeds it by 0.8803. The check for depressive symptoms gives a ceiling of 1.3783 and a printed SD of 1.92, an excess of 0.5417. Both are sealed as infeasible.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the paper's hypothesized paths as printed in Table 2. The direct effect is 0.7043 (beta 0.2129). The three indirect effects are 0.0307 (exercise), 0.0646 (physical self-esteem) and 0.0140 (serial).

Cross-table relation, derived and not sealed. In a model where all variables are standardized, the beta for each path equals the unstandardized coefficient multiplied by SD(X)/SD(Y), and indirect betas follow the same ratio. Table 2 gives beta/B = 0.3023 for the direct effect (rounding bounds 0.30219 to 0.30238), 0.3029 for the exercise indirect effect (0.3008 to 0.3051), 0.3019 for the physical self-esteem indirect effect (0.3009 to 0.3029), and 0.3000 for the serial effect (0.2954 to 0.3047). All four rows give the same ratio, so the table is internally coherent. The printed Table 1 standard deviations give SD(T1 parenting)/SD(T3 depression) = 1.46 / 1.92 = 0.7604 (bounds 0.7558 to 0.7650). The two ratios differ by a factor of about 2.5. If the depression SD of 1.92 is taken as correct, the implied parenting SD is 0.58. If the parenting SD of 1.46 is taken as correct, the implied depression SD is 4.83, which is itself outside the 1 to 4 range. The discrepancy therefore sits in at least one printed Table 1 cell. No kernel mode in the current schema takes a cross-table ratio, so it is reported here and not sealed.

Sensitivity of the sealed checks. For the physical self-esteem SD, the ceiling is 1.48 on the stated 1 to 4 scale, 1.85 on 0 to 4, and 1.99 on 1 to 5. The printed SD of 2.36 exceeds all three. For depressive symptoms, the ceiling is 1.38 on 1 to 4 and 1.92 is infeasible. On 1 to 5 a feasible distribution exists, but the paper states 4-point scoring for this scale.

Direct-effect interval, derived and not counted. B = 0.7043 and SE = 0.1471 give t = 4.79. A t-based interval using a critical value of about 1.965 gives 0.4153 to 0.9934 against the printed 0.4153 to 0.9932. The printed interval is labeled bias-corrected bootstrap, so agreement is not treated as a reproduction.

## Falsification Checks & Alternative Explanations

For the two sealed infeasibility checks, the following benign alternatives were run through the kernel. The physical self-esteem check fails under population SD, 0 to 4 scoring and 1 to 5 scoring. The depressive symptoms check fails under population SD and under 1 to 4 scoring, and passes only under 1 to 5 scoring. That alternative is excluded by the paper's explicit "4-point scoring system" statement for the scale, so it does not pass the check. Neither check is explained by a different denominator, because the sample size is fixed at 491 by the text and the bounds do not depend on n once n is above 2.

For the two attrition t-tests, the df of 549 matches a 551-person pooled comparison, which is the paper's stated design. Both recomputed p-values agree with the printed values to the third decimal, so no df alternative was needed.

Discrepancies seen but not counted, reported for the record:

1. Attrition chi-square. The paper defines the attrition group as those lost or excluded (60 people: 19 male, 41 female) against the retained group (491: 157 male, 334 female). Under that grouping, Pearson chi-square(1) = 0.0023 (p = 0.961) and Yates-corrected chi-square = 0.0096 (p = 0.922). The printed 0.16 (p = 0.691) does not reproduce. The decision (no significant gender difference) is unchanged, so per the audit rules this is not a finding. Sensitivity note only: other groupings give different results. Lost-at-Wave-3 only (35 people) gives chi-square = 8.58 (p = 0.003). Excluded-only (25 people) gives chi-square = 11.49 (p = 0.0007). Wave 2 attrition (28 people) gives chi-square = 4.23 (p = 0.040). None of these reproduces 0.16.
2. Table 2 significance stars. The physical self-esteem indirect effect (B = 0.0646, 95% CI 0.0083 to 0.1376) and the serial effect (B = 0.0140, 95% CI 0.0008 to 0.0349) are each marked ** (p < 0.01). Their 95% bootstrap intervals support p < 0.05 and do not state a p-value at the 0.01 level. The decision is unchanged.
3. Table 1 correlation stars. Recomputed two-tailed p-values at df 549 are about 0.019 for r = -0.10 (marked *) and below 0.001 for the other five printed correlations (marked ***). These agree with the stars and are not counted.
4. Gender accounting. Wave 3 female count (359) minus final female count (334) equals 25, which equals the 8 incomplete plus 17 outlier exclusions. The male count is unchanged at 157. The printed numbers therefore imply that all 25 exclusions were female. This is a derived implication, not a finding.

## Limitations & Scope of Verdict

The individual-level survey data are not public, and no supplementary file is linked to the PMC record. The regression, mediation and bootstrap estimates in Table 2 were therefore not re-estimated. Only the printed values were checked for internal consistency. The figure images were not digitized, so no value was read from a figure. The Table 1 cells that the sealed checks depend on are the printed means and standard deviations for two variables. The verdict is limited to those cells, to the two attrition t-tests, and to the arithmetic in the sections above. The cross-table coupling between Table 1 and Table 2 is reported as a derived discrepancy that the current kernel schema cannot seal. The verdict is FINDING_CONFIRMED, provisional under the audit rules, with headline impact unclear.

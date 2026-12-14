# Audit Report: Adolescent dropout from brief digital mental health interventions within and beyond randomized trials.

- Work ID: `nutr-pmc8897204`
- Track: `nutrition-epi`
- DOI: `10.1016/j.invent.2022.100496`
- PMCID: `PMC8897204`
- Journal: Internet interventions

## Target Work & Canonical Source Anchors

The audited paper reports whether adolescents completed a single-session digital mental health intervention in two settings: a randomized controlled trial (printed n = 1633) and a program evaluation project (printed n = 803). Completion status has three levels: full completer, post-activity non-completer, and pre-activity non-completer. The cached full text contains five tables and no figures, so every value in this audit was read from printed tables or inline text.

Canonical sources used:

- `pmc_pmc8897204` (`jats_xml`), SHA-256 `9940c6ef99aee32f921aeebea9359350e675ad1d907792e4cfdd4c995babff96`.
- `ctgov_nct04634903` (`clinicaltrials_json`), SHA-256 `3fe529f60ccebb193f319cf6821ae3f60c2fdfd1e7f0fdff4c5b5cb76e46888e`.

Registry fields were read from the record, not computed: the first-submission date is 2020-11-11 and the listed start date is 2020-11-19, so registration preceded the start. The retrospective-registration test (more than 90 days) did not trigger. The editorial metadata lists two OSF deposit URLs; they were not used in this audit.

## Audited Claims & Verbatim Quotes

The Results section (section 3) prints the following tests, which were compared with counts in Tables 1 and 2:

1. Race/ethnicity by completion status, program evaluation: "X 2 (8, N = 746) = 17.69, p = 0.024".
2. Race/ethnicity by completion status, RCT: "X 2 (8, N = 1633) = 3.87, p = 0.87".
3. Completion status by study setting: "X 2 (2, N = 2436) = 583.5, p < 2.2e-16".
4. TGD status by completion status, program evaluation: "X 2 (2, N = 785) = 0.63, p = 0.73".
5. Age group by completion status, program evaluation: "X 2 (4, N = 784) = 6.85, p = 0.14".

The methods sentence that names the test family is: "we conducted Pearson Chi-Square tests for the program evaluation project and the RCT. For each of these tests, a p -value of <0.05". The regression claim in section 3.5 states that the program evaluation participants were "11.11 times more likely" than RCT participants to become post-activity non-completers. That claim is discussed in the sensitivity section below.

## Deterministic Forensic Verification

Five `contingency` checks recompute the uncorrected Pearson test from the printed counts and compare the printed percentages against the printed counts and denominators. All five returned REPRODUCED_CLEAN. Printed values are the values in the text or cells; derived values were computed from the counts.

- chk-1, Table 1 program evaluation, race by status (5 by 3, N = 784 race-coded participants): derived chi-square 17.692 on 8 degrees of freedom, p = 0.02365. Printed 17.69 and p = 0.024. Five race-group percentages reproduce.
- chk-2, Table 1 RCT, race by status (N = 1633): derived chi-square 3.875 on 8 degrees of freedom, p = 0.868. Printed 3.87 and p = 0.87. Six percentages reproduce.
- chk-3, Table 1 totals, setting by status (N = 2436): derived chi-square 583.50 on 2 degrees of freedom. Printed 583.5. The derived p-value is below the precision the kernel reports, so the printed bound p < 2.2e-16 is consistent. Five percentages reproduce (36.86, 25.90, and 37.24 over 803; 4.78 and 10.47 over 1633).

- chk-4, Table 2 program evaluation, TGD status by completion status (N = 785): derived chi-square 0.631 on 2 degrees of freedom, p = 0.729. Printed 0.63 and p = 0.73. Six percentages reproduce.
- chk-5, Table 2 program evaluation, age group by status (N = 784): derived chi-square 6.848 on 4 degrees of freedom, p = 0.144. Printed 6.85 and p = 0.14. Three percentages reproduce.

Other reconciliations, derived but not counted as checks:

- Table 1 RCT counts sum to 1633 for race and for status (1384 + 78 + 171). Program evaluation status totals are 296 + 208 + 299 = 803, while the race-coded subtotals are 288 + 204 + 292 = 784. The 19 participants without a race code are not described in the text.
- Table 2 subgroup totals for the program evaluation are 784 for age (225 + 449 + 110), 785 for TGD status (220 + 565), and 746 for LGBQ+ status (432 + 314). Missing data are not described.
- The race percentages in section 3.1 (6.08, 7.69, 17.34, 49.4, 19.49) reproduce from race-coded counts over 2417 (147, 186, 419, 1194, 471). Over 2436 they would be 6.03, 7.64, 17.20, 49.02, and 19.33. The denominator is not stated. The 7.69 printed value differs from the 2417-based 7.695 by 0.005, within rounding.
- The age shares in section 3.1 (14.19, 81.26, 4.56) reproduce over 2417 except 4.56, which derives to 4.55 (110 / 2417). This is a 0.01 difference.
- Tables 3 and 4 are standardized residuals. Recomputed as adjusted standardized residuals, Table 3 study-by-race (N = 2417), study-by-status (N = 2436), and study-by-LGBQ+ (N = 2371) match every printed cell to two decimals except RCT Latino/Hispanic, printed -9.32 and derived -9.31. Table 4 (program evaluation, race by status, N = 784) matches 14 of 15 cells; the Black pre-activity cell is printed -0.39 and derived -0.40.
- Section 3.3 reports the Kruskal-Wallis statistic 0.52 on 2 degrees of freedom with p = 0.77 (derived 0.771). The Wilcoxon Z of -8.07 with p = 7.22e-16 is consistent: a Z between 8.065 and 8.075 gives two-sided p between 6.75e-16 and 7.32e-16. The ANOVA F(2, 1630) = 0.09 with printed p = 0.92 is consistent under rounding of F: the derived p at F = 0.09 is 0.914, but F between 0.085 and 0.088 yields p between 0.916 and 0.919, which rounds to 0.92.
- Table 5 (multinomial logistic regression, 20 rows with an odds ratio and a 95% CI). The printed odds ratio lies inside the envelope derived from exp(B) in all 20 rows. For 19 of 20 rows, both printed CI bounds also lie inside the envelope derived from B and SE at their printed precision. The exception is discussed in the sensitivity section. The reciprocal multipliers in section 3.5 are reproduced only from the rounded odds ratios: 1/0.09 = 11.11 and 1/0.12 = 8.33. Using the unrounded coefficients, exp(2.41) = 11.13 and exp(2.09) = 8.09; both sets fall inside the printed-OR rounding interval, so they are not counted.

Typographic items not counted: "p = 0.0.035" in section 3.1 (the derived p for chi-square 4.459 with Yates correction is 0.0347, printed as 0.035), "12.37%%" in section 3.1, and "aged 13" where the age band is 11 to 13.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed chi-square statistics reproduce from the counts only under the total N actually present in the table, not under the N printed in the test label. For the program evaluation race test, the label reads N = 746, which equals 784 minus the 38 Black/African American participants. The printed statistic 17.69 is reproduced with all 784 race-coded participants and 8 degrees of freedom. Dropping the 38 participants instead gives 17.53 on 6 degrees of freedom, which does not match the printed 17.69 on 8 degrees of freedom. The study-by-race test is labeled N = 2379, which also equals 2417 minus the same 38 participants. The printed statistic 131.7 reproduces with N = 2417 and 4 degrees of freedom; excluding the 38 participants gives 127.74 on 3 degrees of freedom. These N labels are therefore recorded as label discrepancies, and no statistic in the paper changes the verdict.

Sensitivity thresholds follow the kernel tolerance: a row flags only when the derived and printed values differ by more than 2 x half-unit of the printed precision. For p-values printed to three decimals, 2 x half-unit is 0.001. The derived p for chk-1 is 0.02365 against a printed 0.024, a difference of 0.00035, so the row does not flag. For p-values printed to two decimals, 2 x half-unit is 0.01. The largest derived difference is 0.0041 (chk-5, derived 0.1441 against printed 0.14), so no row flags.

The one row that does not reproduce is the Asian odds ratio in the post-activity Table 5 model. Its printed coefficient is B = -0.29 with SE 0.38, giving an odds ratio of 0.748, which matches the printed 0.75. The printed CI bounds, however, are 0.39 and 1.46. The derived envelope from B and SE is 0.350 to 0.361 for the lower bound and 1.553 to 1.599 for the upper bound. At two-decimal precision, a discrepancy larger than 0.01 would flag under the kernel tolerance, so this row would flag if it were counted. It is not counted, for two reasons. It is one row, and the printed CI bounds themselves imply an SE of about 0.34 (the printed bounds give 0.337). For example, B = -0.285 with SE = 0.34 reproduces all three printed values (0.752 rounds to 0.75; 0.386 to 0.39; 1.464 to 1.46), so the 0.38 SE cell is the most likely single-cell discrepancy. The brief treats such single-cell typos as discrepancies, not findings.

The RCT rows reproduce tightly. For the post-activity RCT coefficient (B = -2.41, SE 0.17), the derived odds ratio is 0.0898, with bounds 0.0634 to 0.0653 for the lower CI and 0.1235 to 0.1272 for the upper. The printed values are 0.09, 0.06, and 0.13. The pre-activity RCT row (B = -2.09, SE 0.14) derives to 0.1237, with lower bound 0.0926 to 0.0954 and upper 0.1603 to 0.1652, matching printed 0.12, 0.09, and 0.16.

Crude odds from the Table 1 counts differ from the adjusted estimates, as expected for a covariate-adjusted model. The crude odds ratio for RCT versus program evaluation, post-activity versus full completion, is 0.080 (78/1384 divided by 208/296). The pre-activity crude odds ratio is 0.122. The printed adjusted values are 0.09 and 0.12. This difference is not a finding, and no check was run on crude against adjusted values.

## Falsification Checks & Alternative Explanations

Alternative explanation for the N labels: the printed N values are typographical, and the statistics were computed on the full race-coded table. The derived statistics support this reading, since they reproduce only with 784 and 2417. The alternative reading, that the 38 participants were excluded, does not reproduce the printed statistics: the program evaluation race test would then give p = 0.0075 rather than 0.024, which is still below 0.05 but is not the printed value.

Alternative explanation for the denominator: the race percentages could be computed over race-coded participants by convention. This reading is consistent with the printed values, and it is recorded as an undisclosed denominator rather than a mismatch.

The TGD and LGBQ+ setting comparisons reproduce only with the Yates continuity correction, which the text names. The uncorrected statistic is not reported, so this audit does not test the choice of correction.

The registry dates show registration before the listed start, so no timing explanation for the completion differences was tested.

## Limitations & Scope of Verdict

This audit used the printed tables, the inline test statistics, and the registry record. The OSF deposits were not used, so no individual-level data were recomputed. The multinomial model's covariate coding, its total sample size, and its reference categories beyond completion status are not fully printed. Table 5 was therefore checked only for internal arithmetic (odds ratio against B, CI bounds against B and SE), not re-estimated.

The REPRODUCED_CLEAN verdict rests on five counted contingency checks, each with a methods sentence and printed p-values that reproduce. The discrepancies above are not counted as findings under the brief's rules, which cover label typos, rounding-level differences, undisclosed denominators, and single-cell typos. The verdict does not state that the reported analyses are correct or incorrect, only that the printed counts reproduce the printed statistics where the kernel could test them.

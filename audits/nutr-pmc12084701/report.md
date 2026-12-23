# Audit Report: Evaluating changes in the breast cancer-related quality of life of young women with breast cancer: long-term results from a multicenter prospective cohort.

- Work ID: `nutr-pmc12084701`
- Track: `nutrition-epi`
- DOI: `10.1177/17588359251337493`
- PMCID: `PMC12084701`
- Journal: Therapeutic advances in medical oncology

## Target Work & Canonical Source Anchors

The target paper reports a multicenter prospective cohort (Joven & Fuerte) of women aged 40 or younger with stage 0 to III breast cancer. Of 590 enrolled women, 477 were retained for trajectory analysis after exclusions for de novo metastatic disease and for questionnaires completed only after recurrence. Group-based multivariate trajectory modeling produced two groups: a Good group of 183 women (38%) and a Poor group of 294 women (62%). Table 1 compares sociodemographic, clinical and treatment characteristics between the two groups. Tables 2 and 3 report univariable and multivariable logistic odds ratios for membership in the Poor group.

The canonical source is the PMC JATS XML, recorded as `pmc_pmc12084701` (`jats_xml`) with SHA-256 `1ad127a2031265f33ee05ae864d0bbb49e6e90ead6a6b3560e9be44c4449324e`. The two supplementary .docx files were not parsed into the bundle.

## Audited Claims & Verbatim Quotes

The audited claims are the printed group-comparison p-values in Table 1 and the printed odds ratios, confidence intervals and p-values in Tables 2 and 3. Each Table 1 check quotes its own table block, located with `desk.py quote`. One example of a verified block is the Education level row, whose printed cells read `223 (47%)`, `83 (45%)`, `140 (48%)` and `0.528`. The methods paragraph names Chi-square tests and Fisher's exact test for between-group comparisons without assigning a test to each row, so the Table 1 checks use the Pearson chi-square statistic, which is one of the named tests and reproduces the printed values for 12 rows.

## Deterministic Forensic Verification

Every count row of Table 1 was reconciled. There are 59 count rows, and for each row the Overall count equals the Good count plus the Poor count. Each printed percentage reproduces to the nearest integer against the denominators 477, 183 or 294. Nothing failed this reconciliation.

Seventeen categorical variables carry a printed p-value. For each, I built a two-column table of non-missing categories by Good and Poor group, excluded the Missing rows, and computed an uncorrected Pearson chi-square. Twelve reproduce at three decimals and were sealed as `contingency` checks with `test_method` set to `chi2_uncorrected`. The computed values were: education 0.5284 (printed 0.528); marital status 0.1319 (0.132); household income 0.6949 (0.695); insurance 0.0560 (0.056); regular exercise 0.3944 (0.394); smoking 0.8244 (0.824); alcohol 0.3782 (0.378); body mass index 0.4374 (0.437); subtype 0.1981 (0.198); chemotherapy scheme 0.0992 (0.099); chemotherapy timing 0.5887 (0.589); radiotherapy 0.4754 (0.475).

Two more rows differ from the printed value by one unit in the third decimal. Employment computed 0.116458 against a printed 0.117, and hormone therapy computed 0.550460 against a printed 0.551. Both differences lie just outside the half-unit tolerance of 0.0005 used by the kernel. Both decisions (not significant) are unchanged, so these two rows were not sealed as checks, and they are not classified as findings.

Three p-values do not reproduce under the uncorrected chi-square (stage 0.4340, breast surgery 0.3167, axillary surgery 0.5718) but do reproduce under Fisher's exact test, which the methods also name. A full enumeration of the two-sided Fisher (Freeman-Halton) test on the non-missing counts gives 0.45602 for stage (printed 0.456), 0.32066 for breast surgery (printed 0.321) and 0.56928 for axillary surgery (printed 0.569). Each of these tables has a sparse row (stage 0 has 11 women, breast surgery "None" has 6, axillary "None" has 7), which is the usual reason to choose Fisher's test. These three were computed outside the kernel and are not among the 12 sealed checks.

For the odds ratios, I checked the log-scale midpoint of each printed 95% interval against the printed odds ratio for 31 rows (25 in Table 2 and 6 in Table 3). Under a symmetric Wald interval, four rows fall outside a 0.02 tolerance on the log scale. Their rounding bounds were computed and do not overlap: Table 2 insurance (public vs private), printed 0.46 (0.19 to 1.00), geometric midpoint 0.4359; Table 2 surgery, none vs mastectomy, printed 0.30 (0.04 to 1.56), midpoint 0.2498; Table 2 axillary surgery, none vs dissection, printed 0.48 (0.09 to 2.20), midpoint 0.4450; and Table 3 adjusted insurance, public vs private, printed 0.41 (0.16 to 0.90), midpoint 0.3795. The rounding-bounded midpoint ranges are [-0.8462, -0.8149], [-1.4555, -1.3266], [-0.8395, -0.7816] and [-0.9876, -0.9508] on the log scale, against log odds-ratio ranges of [-0.7875, -0.7657], [-1.2208, -1.1874], [-0.7444, -0.7236] and [-0.9039, -0.8795]. The remaining rows pass the 0.02 screen, which was not rounding-bounded for every row. The three crude rows are explained by the interval method: profile-likelihood intervals computed from the Table 1 counts are 0.190 to 0.995 for insurance, 0.041 to 1.563 for no surgery and 0.093 to 2.202 for no axillary surgery, which round to the printed 0.19 to 1.00, 0.04 to 1.56 and 0.09 to 2.20. The adjusted insurance row needs individual-level data and was not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual question for Table 1 is which denominator reproduces the printed p-values. When the Missing rows are included as a category, none of the 13 variables that have Missing rows reproduces its printed p-value: the computed values are 0.6077 for education, 0.2375 for marital status, 0.2155 for employment, 0.8063 for household income, 0.1006 for insurance, 0.5251 for exercise, 0.8692 for smoking, 0.6037 for alcohol, 0.5156 for body mass index, 0.1770 for chemotherapy scheme, 0.7136 for chemotherapy timing, 0.6823 for hormone therapy and 0.6654 for radiotherapy. The printed values therefore correspond to a test that excludes the Missing rows, which the paper does not state.

The sensitivity of the decisions is limited. Under exclusion, no reproduced p-value crosses 0.05. Under inclusion, the insurance p-value is 0.1006, which remains above 0.05, so the non-significant decision does not change. The three rows that need Fisher's exact test are also non-significant under both tests.

For the odds-ratio rows with asymmetric log-scale midpoints, the three crude intervals match profile likelihood, the kind of interval that R's `confint` returns for a logistic model; the paper used R but does not name the interval method. Wald intervals from the same counts (for insurance, 0.203 to 1.038) do not match the printed limits. The adjusted insurance interval (0.16 to 0.90) has the same direction of asymmetry, so the same method is a plausible explanation, but that row was not verified.

One text-versus-table difference was found. The Results paragraph on the multivariable model assigns 0.41 (0.16 to 0.90, p = 0.035) to HER2-positive disease and 0.57 (0.35 to 0.94, p = 0.028) to public insurance. Table 3 and the abstract both print the reverse: 0.41 for public insurance and 0.57 for HER2-positive disease. The crude odds ratios in Table 2 (0.46 for insurance, 0.61 for HER2-positive) fit the Table 3 and abstract assignment. The two labels therefore appear exchanged in that one sentence. Both associations are below 0.05 under either assignment. This is disclosed here and was not entered as a check.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the Table 1 reproductions is that the test excluded Missing rows, which I adopted because it is the only assumption under which the printed values reproduce. The methods paragraph names Chi-square, Fisher's exact and Kruskal-Wallis tests without assigning a test to each row. A different test for a row would be a different explanation, and Fisher's exact test is that explanation for the stage, breast surgery and axillary surgery rows.

A second alternative is a Yates continuity correction. For the two-category variables it moves several p-values away from the printed values, for example insurance to 0.0840, so the uncorrected chi-square is the version that matches the printed values.

The Table 2 and Table 3 p-values were not sealed. Recomputing a Wald p-value from the rounded printed interval bounds gives values that differ from the printed p-values by more than 0.0015 for many rows, for example education 0.5419 against 0.528. The rounding of the interval bounds to two decimals is large enough to account for part of this difference, but I did not bound it for each row, so the p-value comparison is not sealed.

## Limitations & Scope of Verdict

The verdict covers the 12 Table 1 p-values that were sealed, the Table 1 count and percentage reconciliation, and the screening of the 31 odds-ratio rows. It does not cover the adjusted odds ratios that need individual-level data, the median comparisons (age and number of children), the trajectory model fit statistics in Supplemental Table 1, or the supplementary files, which were not parsed. The three Fisher p-values, the two one-unit differences, the asymmetric odds-ratio rows and the exchanged labels in the Results sentence are reported above and are not sealed. The audit uses only what the JATS XML states, and it does not assess whether the trajectory classification or the questionnaire scoring is appropriate.

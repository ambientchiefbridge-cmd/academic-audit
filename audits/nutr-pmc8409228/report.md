# Audit Report: Exposure to Perfluoroalkyl Substances and Glucose Homeostasis in Youth.

- Work ID: `nutr-pmc8409228`
- Track: `nutrition-epi`
- DOI: `10.1289/ehp9200`
- PMCID: `PMC8409228`
- Journal: Environmental health perspectives

## Target Work & Canonical Source Anchors

The target paper reports baseline PFAS concentrations and 2-hour oral glucose tolerance test (OGTT) associations in two cohorts. The SOLAR cohort contributed 310 adolescents (132 females and 178 males, printed in Table 1 and the Methods). The Children's Health Study (CHS) cohort contributed 135 young adults (59 females and 76 males, printed in Table 1 and the Methods). Published dates printed in the cached editorial metadata are received 2021-02-22, accepted 2021-08-05, and published 2021-09-01.

The canonical source is the PMC JATS XML cached for this audit, anchor `pmc_pmc8409228` (`jats_xml`, sha256 `4c6296681a6ac8536d44c87facf79c26b9d3c7f1c1f745f5a2d19b6ebe201a8a`). All quotations below were extracted with `desk.py quote` against that cached file. No figure image was used for any number in this report. The precheck reported three tables, two figures, and two supplement files; the supplements were not available in the bundle.

## Audited Claims & Verbatim Quotes

Five printed significance values were selected because each one is a chi-square-based test whose inputs are printed as counts or as a test statistic with degrees of freedom:

1. Household education level, SOLAR females compared with CHS females, printed as p = 2 × 10^-9 in Table 1.
2. Household education level, SOLAR males compared with CHS males, printed as p = 4 × 10^-19 in Table 1.
3. Proportion of samples above the limit of detection for perfluorodecanoic acid (PFDA), females, printed as p = 0.68 in Table 2.
4. Likelihood-ratio chi-square for PFHxS against OGTT glucose in SOLAR males, printed as χ² = 63.3, df 36, p = 0.003 in the Results.
5. Likelihood-ratio chi-square for PFHxS against OGTT glucose in CHS females, printed as χ² = 11.2, df 5, p = 0.048 in the Results.

The Table 1 row quoted for checks 1 and 2 reads "Did not graduate High School 66 (50) — 79 (44) — 12 (20) — 12 (16)", followed by the printed p-values "4 × 10 - 28 2 × 10 - 9 4 × 10 - 19" in the same row block. The Results sentence quoted for checks 4 and 5 reads "( χ 2 = 63.3 ; df: 36; p = 0.003 ; q = 0.062 )" and "( χ 2 = 11.2 ; df: 5; p = 0.048 ; q = 0.51 ; Figure 1B )". The Table 2 footnote states that differences in PFDA proportions "were tested using chi-square tests."

## Deterministic Forensic Verification

Each check recomputes the p-value from the printed counts or statistic using `scipy.stats`. Values labeled printed are copied from the paper. Values labeled derived were computed in this audit.

- Check 1 (education, females): the 2 × 6 table of counts is 66, 30, 14, 3, 2, 17 for SOLAR and 12, 12, 14, 18, 2, 1 for CHS, with the Missing category included. The derived Pearson statistic is χ² = 49.34 with df 5, and the derived p-value is 1.89 × 10^-9. The printed value 2 × 10^-9 agrees at one significant figure. Excluding the Missing category gives a derived p-value of 2.08 × 10^-8, which does not agree with the printed value.
- Check 2 (education, males): the counts are 79, 59, 21, 1, 1, 17 for SOLAR and 12, 9, 21, 19, 12, 3 for CHS. The derived statistic is χ² = 95.91 with df 5, and the derived p-value is 3.85 × 10^-19. The printed value 4 × 10^-19 agrees at one significant figure. Excluding the Missing category gives a derived p-value of 6.51 × 10^-19.
- Check 3 (PFDA, females): the 2 × 2 table is 55 of 132 above the limit of detection in SOLAR and 22 of 59 in CHS. The derived Yates-corrected p-value is 0.6815, and the derived uncorrected p-value is 0.5687. The printed value 0.68 agrees with the Yates-corrected value only. The derived percentages are 41.7% (printed 42) and 37.3% (printed 37).
- Check 4 (PFHxS, SOLAR males): with χ² = 63.3 and df 36, the derived survival-function p-value is 0.00329. The printed value 0.003 agrees. Across the rounding interval of the printed statistic (63.25 to 63.35), the derived p-value ranges from 0.00325 to 0.00333, which rounds to 0.003 throughout.
- Check 5 (PFHxS, CHS females): with χ² = 11.2 and df 5, the derived p-value is 0.04756. The printed value 0.048 agrees. Across the rounding interval of the printed statistic (11.15 to 11.25), the derived p-value ranges from 0.04664 to 0.04849, which includes 0.048.

Derived percent differences from the printed geometric means were also checked against the Results text, but they are not counted as verified checks because the printed inputs are rounded to one or two decimals. Derived overall PFOS geometric-mean ratio, SOLAR over CHS: 147.7%, with rounding bounds 143.8% to 151.7%, which includes the printed 147%. Derived overall PFNA ratio: 65.0%, with bounds 61.5% to 68.6%, which includes the printed 66%. Derived PFHxS ratio in females: 37.5%, with bounds 23.5% to 53.3%, which includes the printed 39%. Derived PFHxS ratio in males, SOLAR lower than CHS: 21.4%, with bounds 14.8% to 27.6%, which includes the printed 25%.

The Table 1 BMI comparisons were recomputed from the printed means, standard deviations, and n values. The overall Student t-test gives a derived p-value of 0.0086, with rounding bounds 0.0047 to 0.0151, which includes the printed 0.006. For females, the Student test gives 0.0069 (bounds 0.0046 to 0.0102), which excludes the printed 0.004, while the Welch test gives 0.0040 (bounds 0.0025 to 0.0062), which includes it. The Methods say only "independent t-tests" and do not state which variant was used, so this comparison was not counted.

Discrepancies seen but not counted:

- Table 2 caption gives SOLAR males as n = 76. The Table 2 column header and Table 1 give n = 178. At n = 76, the printed 81 (46%) would exceed the group size.
- The Table 3 footnote gives 60 CHS female observations, while Table 1 gives 59 CHS females, and the Table 1 row for visits per subject prints 1 for both CHS groups.
- The precheck flagged the Hollingshead index as a bounded-scale SD outlier using a scale parsed as 8 to 19. The Table 1 footnote states the scale runs from 8 to 66. On the 8 to 66 scale, the maximum SD compatible with a mean of 17.7 is derived as 21.6, so the printed SD of 10.6 is compatible. This flag is a parsing artifact and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path: printed counts or statistics enter the test, a derived p-value is produced, and that value is compared with the printed value at printed precision. Two alternative computations were tested as sensitivity variants. For the education tests, excluding the Missing category changes the derived female p-value from 1.89 × 10^-9 to 2.08 × 10^-8, which would print as 2 × 10^-8 rather than 2 × 10^-9. The printed values therefore agree with a test that includes the Missing category. For PFDA, the uncorrected test changes the derived female p-value from 0.6815 to 0.5687, which would print as 0.57 rather than 0.68. The printed values therefore agree with the Yates-corrected test. All derived values in this section are computed from printed counts or statistics, and the sensitivity variants are labeled as such.

## Falsification Checks & Alternative Explanations

The five checks were each tested against the printed value at printed precision. None produced a mismatch. Three alternative explanations were considered for the mismatches that would have appeared in the education and PFDA rows, and each was excluded by the computation above: exclusion of the Missing category, use of an uncorrected chi-square, and a different degrees-of-freedom assumption for the likelihood-ratio tests. The degrees-of-freedom alternative was tested only for the printed df values, so this audit does not establish that no other df would also reproduce the printed p-values.

The Fisher exact test was not computed for the education tables or the PFDA tables. The printed education and PFDA values agree with the chi-square variants computed here, so the audit does not test whether a Fisher test would also agree.

The discrepancies listed under the deterministic section are not counted as falsification outcomes. The Table 2 caption and the Table 3 observation count are internal inconsistencies in the printed material. They do not change any of the five recomputed values, because those values use the Table 1 and Table 2 counts in the columns where the cell totals are consistent with the printed group sizes.

## Limitations & Scope of Verdict

The verdict covers five printed significance values and no others. The mixed-effects glucose and insulin models, the sex-by-exposure interaction tests, the Benjamini-Hochberg q-values, the linear regression for CHS, and the supplementary Tables S1 to S3 were not recomputed. The individual-level data needed for those models are not in the bundle. The Figure 1 confidence intervals were not used, and no value in this report was read from a figure image.

The verdict is REPRODUCED_CLEAN only in the narrow sense that the five selected tests reproduce at printed precision. It does not assess whether the models are appropriately specified, whether the DAG-based covariate set is correct, or whether the PFAS measurement and limit-of-detection handling are appropriate. Those questions require the supplementary material and the individual-level data. The discrepancies noted above remain open for the authors or a reader with access to the full supplement.

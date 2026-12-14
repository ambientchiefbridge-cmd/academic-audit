# Audit Report: Association Between Patent Foramen Ovale and Overt Ischemic Stroke in Children With Sickle Cell Disease.

- Work ID: `nutr-pmc8710657`
- Track: `nutrition-epi`
- DOI: `10.3389/fneur.2021.761443`
- PMCID: `PMC8710657`
- Journal: Frontiers in neurology

## Target Work & Canonical Source Anchors

The target is a 2021 cross-sectional analysis of children with sickle cell anemia drawn from the DISPLACE cohort. The paper reports 5,247 children from 28 US sites, of whom 3,833 were excluded for lacking an echocardiogram or a matching laboratory and clinical assessment, leaving an analysis cohort of 1,414. The printed numbers reconcile: 5,247 minus 3,833 equals 1,414. Within the analysis cohort, 90 children had patent foramen ovale (PFO) and 1,324 did not, and 102 children had an overt ischemic stroke (97 without PFO, 5 with PFO).

The canonical source is the PMC efetch JATS XML, anchored as `pmc_pmc8710657` (`jats_xml`), SHA-256 `4bca50426ce7fae186f2d79ebd79ce994c81ce955119777ffa98110e2f225197`. Three tables were audited: Table 1 (baseline characteristics by PFO status), Table 2 (crude and adjusted odds ratios for ischemic stroke), and Table 3 (crude and adjusted odds ratios for abnormal transcranial Doppler velocity). The methods state complete-case analysis and SAS 9.4. Figure 1 is a participant flow chart; its counts were taken from the text, and the figure image was not read.

## Audited Claims & Verbatim Quotes

The Table 1 sex row prints "Sex * , n (%) 0.2967 Male 725 41 (46.1) 684 (51.8) Female 685 48 (53.9) 637 (48.2)". The Table 1 therapy row prints "Therapy group , n (%) 0.0960 No therapy 617 51 (58.6) 566 (46.6)" with further rows for blood transfusion and hydroxyurea. The Table 2 stroke row prints "Patients with ischemic stroke (%) 102 97 (7.3) 5 (5.6)".

The results text states that the hydroxyurea and transfusion comparison "did not reach statistical significance (p = 0.0516)". The methods state that "Kruskal-Wallis test and Cochran-Mantel-Haenszel test were conducted for continuous and categorical variables respectively." The adjusted odds ratio for stroke is given in the text as "OR: 1.49, 95% CI: 0.20-11.03, p = 0.6994", and the adjusted odds ratio for abnormal TCD as "OR: 0.85, 95% CI: 0.17-4.25, p = 0.8463".

## Deterministic Forensic Verification

Three substantive checks were run with the `contingency` kernel. All three use counts printed in the paper, and two of the three check a printed p-value.

1. Sex (Table 1). The 2x2 table of male and female counts by PFO status is 41/684 and 48/637. Row totals 725 and 685 match. The uncorrected Pearson chi-square with 1 degree of freedom is 1.0889 and gives p = 0.2967, which matches the printed value at four decimals. The Yates-corrected value (0.3503) is not the printed one. The printed percentages reproduce with denominators 89 (PFO) and 1,321 (no PFO), not with the printed group sizes of 90 and 1,324.
2. Therapy group (Table 1). The 3x2 table of no therapy, transfusion, and hydroxyurea counts by PFO status is 51/566, 10/180, and 26/468. Row totals 617, 190, and 494 match. The Pearson chi-square with 2 degrees of freedom is 4.6869 and gives p = 0.0960, which matches the printed Table 1 value. The text value of 0.0516 does not match (see discrepancy D4).
3. Stroke counts (Table 2). The 2x2 table is 5/85 and 97/1,227, where the non-stroke counts are derived by subtracting stroke counts from the printed group sizes. Row totals 90 and 1,324 match. The percentages 5/90 = 5.6% and 97/1,324 = 7.3% reproduce at one decimal.

Odds ratios were recomputed from the printed Table 2 and Table 3 counts as a supporting step; they are not counted as checks. For Table 3 crude, the derived OR is 0.995 with a Woolf 95% CI of 0.488 to 2.027, against printed 0.99 (0.49-2.03). For Table 2 crude, the derived OR is 0.744 with a CI of 0.295 to 1.877, against printed 0.74 (0.30-1.88). The Table 2 lower bound differs by 0.005, which is inside the 0.2-point tolerance.

Discrepancies not counted, listed as the audit requires:

- D1. Table 1, rows "Abnormal TCD" and "History of stroke": the entries under the PFO heading (133 (10.5) and 97 (7.3)) exceed the PFO group size of 90. The entries under the no-PFO heading (9 (10.0) and 5 (5.6)) give percentages that reproduce against 90. The values agree with Table 3 and Table 2 only if the two columns are exchanged. This is a column placement mismatch.
- D2. Table 3, no-PFO TCD entry 133 (10.5): 133 divided by 1,324 is 10.04%, which prints as 10.0. The printed 10.5 reproduces only for a denominator between 1,261 and 1,272, a range derived from the rounding bound 10.45 to 10.55. No such denominator is disclosed. The odds ratio of 0.99 reproduces with 1,324.
- D3. Table 1, age: the no-PFO standard deviation is printed as 46 against a mean of 8.7. A Welch t-test with SD 46 gives p = 0.0049, not the printed p below 0.0001. With SD 4.6 the test gives p below 1e-9. The pattern is consistent with a single-cell transcription error.
- D4. The text reports p = 0.0516 for the transfusion and hydroxyurea comparison; Table 1 prints 0.0960, which reproduces from the counts. Both values exceed 0.05, so the significance decision is unchanged.
- D5. The text states that 6.3% of children had PFO. 90 divided by 1,414 is 6.36%, which rounds to 6.4%. The difference is 0.06 point.
- D6. Table 1 counts do not sum to the group sizes. Sex rows sum to 89 (PFO) and 1,321 (no PFO), and therapy rows sum to 87 and 1,214. The printed percentages reproduce on those subtotals. The paper states complete-case analysis, so the missing counts are not explained by the text.
- D7. Therapy percentages: 26/87 is 29.89% (printed 29.8) and 468/1,214 is 38.55% (printed 38.5). Each differs by less than 0.2 point.
- D8. Methods wording: the text names Kruskal-Wallis and Cochran-Mantel-Haenszel tests, while the Table 1 footnote names t-test or Wilcoxon rank-sum tests and "row mean zero scores".

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sex p-value of 0.2967 is reproduced by the uncorrected Pearson test on the printed counts. A Yates correction would give 0.3503, so the printed value depends on the uncorrected form. The percentages reproduce only with the derived denominators 89 and 1,321. Using the printed group sizes 90 and 1,324 would change the percentage for the PFO male cell from 46.1 to 45.6 (41/90), which is not the printed value.

For D2, the printed 10.5% for the no-PFO TCD cell would reproduce with a denominator of 1,261 to 1,272. Using the printed 1,324 gives 10.04%. For D3, the t-test p-value is sensitive to the no-PFO standard deviation: at SD 46 the p-value is 0.0049, and at SD 4.6 it is far below 0.0001. For the adjusted odds ratios (n = 642), the printed p-values are consistent with the CI-implied Wald p-values. For Table 2 the CI-implied range is 0.6924 to 0.7009, which contains the printed 0.6994. For Table 3 the range is 0.836 to 0.850, which contains the printed 0.8463. These ranges are derived from the rounding bounds of the printed ORs and CIs and are not counted as checks.

## Falsification Checks & Alternative Explanations

The methods statement was checked against each test. The Cochran-Mantel-Haenszel name matches the uncorrected Pearson result for a 2x2 table with no strata, which is what the sex check reproduces. For the 3x2 therapy table, the printed p-value matches a 2-degree-of-freedom general association test on the printed counts. The Table 1 footnote refers to row mean scores, and no row-score statistic was recomputed here, so that wording is not tested.

Alternative explanations for the count mismatches were considered. Exclusions of children with missing sex or therapy values would explain D6 and the 1,261 to 1,272 denominator in D2 only if they were disclosed, and the paper says complete-case analysis without listing exclusions by variable. A transcription error explains D1 and D3 without any other assumption. Whole-row duplication was checked across Tables 1 to 3: no data row is duplicated, and the stroke row (Table 2) and TCD row (Table 3) carry different counts. No cloned-value finding is made.

## Limitations & Scope of Verdict

The verdict covers three contingency checks on printed counts from the cached JATS XML. Individual-level data were not available, so the adjusted odds ratios (n = 642) and the continuous-variable tests in Table 1 were not recomputed from medians and interquartile ranges. The adjusted model's event counts are not printed. The text and table values for the transfusion and hydroxyurea comparison differ, and both were recorded. The verdict says nothing about the validity of the DISPLACE data collection, the echocardiogram ascertainment, or whether the study design supports the causal reading.

The checks are internal to the printed tables. Values are classified as follows. Printed values are the counts and p-values as they appear in the paper. Derived values are the row sums, non-stroke counts, odds ratios, Wald p-value ranges, and percentages computed from printed counts. No value was read off the figure image.

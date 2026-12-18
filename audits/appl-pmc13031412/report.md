# Audit Report: Effects of COVID-19 pandemic on incidence of asthma exacerbation in an urban population

- Work ID: `appl-pmc13031412`
- Track: `applied-econ`
- DOI: `10.1038/s41598-026-41311-x`
- PMCID: `PMC13031412`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The target is a 2026 retrospective cohort study of 162,113 asthma patients in the Montefiore Health System, covering March 2018 through February 2024. The canonical source is the PMC JATS XML for PMC13031412, pinned in the source snapshot by SHA-256 `2e70f5bd7e038d88c9429bdb5efe629ae63017c84ff2ff414ebe64a244890de4`. The audit used the cached full text: the two printed tables (Table 1, patient characteristics; Table 2, pre- and post-pandemic odds ratios with difference-in-differences estimates), the Methods paragraphs on the logistic and interrupted time series models, and the Results text. Figures 1 to 3 were not read as images. The Figure 3 values discussed below are the numbers printed in the Results text. The Supplementary Material (Supplementary Figure 1 and Supplementary Tables 1 and 2) is not in the cache and was not checked.

Values in this report are labelled as printed (taken from a table or the text), derived (computed by the audit from printed values), or read from the text. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

- Cohort size: "The data consisted of 162,113 unique asthma patients." (Methods)
- Table 1 age partition: "Children (≤ 21) 50,840 (31.36%) Adults (> 21) 111,273 (68.64%)".
- Table 1 income partition: "1st: <$38,066 43,972 (27.12%)" through "Unknown Zip Code 6,239 (3.85%)".
- Table 1 insurance partition: "Medicaid 83,794 (51.69%)" through "Uninsured/Missing Data 4,301 (2.65%)".
- Table 1 unmet-need partition: "At Least One Unmet Social Need 7,225 (4.46%)" through "Unknown 114,699 (70.75%)".
- Table 1 race row: "Black 52,272 (32.24%)".
- Results text, cohort paragraph: "This cohort was 61.29% female, 32.36% Black, 9.54% non-Hispanic White, 2.04% other race, and 39.66% Hispanic."
- Table 2 odds ratios: "Other non-Hispanic vs. White non-Hispanic 1.45 (1.31-1.61)" (pre-pandemic), "1.62(1.44-1.82)" (total post-pandemic), "1.11 (0.95-1.30)" (difference-in-differences); "Black non-Hispanic vs. White non-Hispanic 1.37 (1.30-1.44)" (pre-pandemic).
- Methods: "Models were unadjusted, as the primary goal was subgroup stratification rather than causal inference." and "95% confidence intervals and P values for these estimates were calculated using the model covariance matrix".

## Deterministic Forensic Verification

Rows run and sealed. The audit ran 4 Table 1 partitions (age, income quartiles with the unknown-ZIP row, insurance with the missing row, unmet social needs with the unknown row) as exhaustive count-sum checks. The race and ethnicity block was not run as a partition check, because its listed categories do not state that they are exhaustive. The audit ran 33 Table 2 odds ratios (11 pre-pandemic, 11 total post-pandemic, 11 difference-in-differences) through the log-scale CI midpoint kernel; all 33 passed. Eight checks were sealed: the four Table 1 count sums and four Table 2 rows whose intervals are wider than 0.05 and carry no reported p (pre-pandemic other non-Hispanic, total post-pandemic other non-Hispanic, difference-in-differences other non-Hispanic, and pre-pandemic Black non-Hispanic). One text-versus-table difference in the Black share is described below and was not sealed as a check. The four Table 2 checks are substantive because their intervals are wide and no p value is printed beside them.

Table 1 partitions. Each partition sums to the printed cohort total of 162,113. Age: 50,840 + 111,273 = 162,113; derived percentages 31.361 and 68.639 reproduce the printed 31.36 and 68.64. Income quartiles and unknown ZIP: 43,972 + 43,074 + 38,544 + 30,284 + 6,239 = 162,113; derived percentages 27.124, 26.570, 23.776, 18.681 and 3.849 reproduce the printed 27.12, 26.57, 23.78, 18.68 and 3.85. Insurance: 83,794 + 20,671 + 50,408 + 2,939 + 4,301 = 162,113; derived percentages 51.689, 12.751, 31.094, 1.813 and 2.653 reproduce the printed 51.69, 12.75, 31.09, 1.81 and 2.65. Unmet social needs: 7,225 + 40,189 + 114,699 = 162,113; derived percentages 4.457, 24.791 and 70.753 reproduce the printed 4.46, 24.79 and 70.75. The female count 99,353 (61.29 percent) and the race rows non-Hispanic White 15,458 (9.54 percent), other race 3,308 (2.04 percent) and Hispanic 64,298 (39.66 percent) reproduce their printed percentages as derived values. The Black row, 52,272, derives to 32.244 percent, which matches Table 1's printed 32.24 percent but not the Results text (see the next paragraph but one).

Race and ethnicity block. The four listed race and ethnicity counts sum to 135,336, which is 83.5 percent of the cohort. The paper does not state whether these categories are exhaustive, so the 26,777 patients outside the listed counts are not assigned to a category. The block is not run as a conservation check.

Black share in the Results text (open discrepancy, not sealed). The Results cohort paragraph gives Black patients as 32.36 percent of the cohort. Table 1 gives 52,272 (32.24 percent) for the same count over the same 162,113 denominator, and the derived 52,272 / 162,113 = 32.244 percent agrees with the table's own percentage. The text value differs from the table by 0.12 point. A text value of 32.36 percent over 162,113 would correspond to 52,452 to 52,467 patients (derived), and no printed count falls in that range. Because the table count, the table percentage and the cohort total agree with one another and only the single text value departs from them, the difference is recorded here as a transcription-level discrepancy in the text and is not sealed as a check. It does not bear on any Table 2 estimate.

Table 2 odds ratios. The geometric mean of each printed interval was compared with the printed odds ratio. The kernel passed all 33 rows. The largest relative gaps are in the children rows: total post-pandemic children 1.17 (1.15-1.22) has a derived midpoint of 1.1845 (+1.24 percent), and pre-pandemic children 1.11 (1.09-1.15) has a derived midpoint of 1.1196 (+0.86 percent). Both midpoints lie outside the printed rounding bound but inside the kernel's 3 percent tolerance, so the kernel does not flag them and they are not sealed. Pre-pandemic Q3 1.00 (0.94-1.05) has a derived midpoint of 0.9935 (-0.65 percent), which lies 0.0015 below the 0.995 rounding bound. The difference-in-differences unmet-need row 1.47 (1.37-1.59) has a derived midpoint of 1.4759, 0.0009 above the 1.475 bound. The difference-in-differences Medicaid row 1.09 (1.08-1.11) has a derived midpoint of 1.0949 (+0.45 percent), inside its bound. Every other row sits within 0.4 percent of its printed value.

Product relation (derived, not a kernel check). For each subgroup, the pre-pandemic OR multiplied by the difference-in-differences OR should equal the total post-pandemic OR, because the DiD term is the interaction coefficient on the same log-odds scale. For all 11 subgroups, the product lies within the rounding bounds of the printed post-pandemic OR. For example, 1.45 x 1.11 = 1.6095 against a printed 1.62, and the rounding-bound ranges overlap.

Figure 3 values (read from the Results text). Children level change -5.53 with CI -7.29 to -3.78 has a derived CI midpoint of -5.535, consistent with the printed value at the rounding boundary. Adults level change -0.81 with CI -1.04 to -0.58 has a midpoint of -0.81. The printed trend p of 0.034 for children lies inside the range implied by the printed CI bounds (derived 0.023 to 0.039). No standard error is printed, so no regression_consistency check is run on these values.

Rows run and sealed, summarised: 4 Table 1 partitions run and sealed; 33 Table 2 odds ratios run through the kernel, 4 sealed; 1 text-versus-table difference recorded and not sealed; the product relation and Figure 3 midpoints checked by hand and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism the tables describe is a shift in subgroup odds. The pre-pandemic OR gives the baseline gap against the reference group, the difference-in-differences OR gives the change in that gap, and the total post-pandemic OR should equal their product. The product relation holds within rounding for all 11 subgroups, so the two Table 2 columns agree with each other.

For the Black share discrepancy, the value that would reproduce the Results text is a count of 52,452 to 52,467 over the 162,113 cohort. The value that reproduces the printed Table 1 count is 32.24 percent. The 0.12-point gap is a difference between two printed values, and the audit does not infer which one is intended. Equivalently, with the printed count of 52,272, the Results percentage would need a denominator of 161,508 to 161,557 (derived), which is not stated anywhere in the paper.

Sensitivity of the children and related rows. The printed children intervals are not symmetric on the log scale. For total post-pandemic children, the log distance from 1.17 down to 1.15 is 0.0172 and the distance up to 1.22 is 0.0419. The value that would be midpoint-consistent with that interval is 1.18 (derived midpoint 1.1845). For pre-pandemic children, the same comparison gives 1.12 (derived midpoint 1.1196). The Methods paragraph states that CIs were computed from the model covariance matrix. Under the usual Wald construction, that produces intervals symmetric on the log-odds scale, so the asymmetry is not explained by any method the paper discloses.

Sensitivity to the kernel tolerance. Under a tolerance of twice the half-unit rounding bound (0.01 for ratios printed to two decimals), a row would be flagged only when its derived midpoint differs from the printed ratio by more than 0.01. Of the 33 rows, only total post-pandemic children would be flagged (derived 1.1845 against printed 1.17, a difference of 0.0145). Pre-pandemic children (difference 0.0096), pre-pandemic Q3 (0.0065) and the difference-in-differences unmet-need row (0.0059) sit outside the half-unit bound but inside twice that bound. The sealed Table 2 checks would not change, because each sealed midpoint lies inside its half-unit bound: pre-pandemic other 1.4523 within 1.445 to 1.455, total post-pandemic other 1.6189 within 1.615 to 1.625, difference-in-differences other 1.1113 within 1.105 to 1.115, and pre-pandemic Black 1.3682 within 1.365 to 1.375.

## Falsification Checks & Alternative Explanations

Alternative denominators for Table 1. The header total of 162,113 equals the sum of every partition checked, including the unknown-ZIP row, the missing-insurance row and the unknown unmet-need row, so no alternative denominator is needed for the four Table 1 checks. For the race block, a denominator that excludes unlisted patients would give different percentages, but the paper states none, and the Table 1 race percentages all use 162,113.

Alternative denominators for the Black share. The only denominator that reproduces 32.36 percent from 52,272 is 161,508 to 161,557, which would mean excluding 556 to 605 patients from the cohort. The paper does not print or describe such an exclusion. The Methods exclude patients with missing income, insurance or unmet-need values only from subgroup-specific models, and the printed missing rows are 6,239, 4,301 and 114,699, none of which falls in that range. Table 1 gives the Black percentage over 162,113 in the same table as the printed count, so an alternative denominator would contradict the table. The more economical reading is a transcription difference in the single text value, since the table count and the table percentage agree with each other; the audit does not seal it as a check and leaves it open.

Benign explanations for the Table 2 asymmetry. An undisclosed interval method, such as profile-likelihood or bias-corrected intervals, would explain asymmetric log-scale intervals. The Methods name covariance-matrix intervals, which do not produce that asymmetry, so this explanation is not supported. The audit left asymmetric_method_disclosed set to false, because no alternative interval method is described, and the rows pass under the kernel's 3 percent tolerance.

Exclusions. The Methods state that patients with missing income, insurance or unmet-need values were excluded from subgroup-specific models. The subgroup Ns used in those models are not printed, so the Table 2 p values cannot be recomputed from counts. No Table 2 p value is sealed.

Non-findings that the kernel does not flag. The difference-in-differences intervals for Black non-Hispanic (0.93-1.10), Hispanic (0.95-1.12) and other non-Hispanic (0.95-1.30) include 1.0. This is consistent with the Results statement that racial and ethnic disparities showed no significant post-pandemic change. The Table 2 rows listed in the Deterministic section sit near the rounding bound and are recorded there.

## Limitations & Scope of Verdict

The verdict covers the eight sealed checks. Of the 33 Table 2 odds ratios, four are sealed and 29 pass the kernel without being individually sealed. The verdict is REPRODUCED_CLEAN: every sealed check reproduces from printed counts and intervals. The verdict does not cover the Results-text Black share of 32.36 percent, which differs by 0.12 point from the Table 1 value of 32.24 percent and is described above as an open discrepancy.

The Figure 3 values are taken from the Results text and were not read from the figure image. No counterfactual curve, baseline rate (6.00 and 2.28 per 100 patients) or monthly series was checked. The Supplementary Material (Supplementary Figure 1, Supplementary Tables 1 and 2) was not in the cache and was not checked; the precheck listed one supplement. The paper states that its datasets are available from the corresponding author on reasonable request, so no individual-level recomputation was possible.

The verdict concerns whether the printed counts, percentages and intervals reproduce from one another. It does not assess the causal claims in the Discussion. The Methods state that the models were unadjusted and that causal inference was not the goal, and this audit follows that scope.

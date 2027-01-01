# Audit Report: Long-term effect of a 24-week multicomponent intervention on physical performance and frailty in community-dwelling older adults.

- Work ID: `appl-pmc8581390`
- Track: `applied-health`
- PMCID: `PMC8581390`
- Design: prospective non-randomised study with propensity score matching

## Target Work & Canonical Source Anchors

The target is a prospective non-randomised study of a 24-week multicomponent programme (group exercise, nutritional supplements, depression management, medication review and home hazard reduction) in older Koreans living alone or receiving medical aid. The abstract reports 383 participants: 187 who chose the intervention and 196 who received usual care. After one-to-one propensity score matching, 117 participants were retained in each group. Outcomes were short physical performance battery (SPPB) scores, frailty phenotype, frailty index and institutionalisation-free survival over 30 months.

The canonical source is the JATS XML record `pmc_pmc8581390`. Its cached copy is recorded in the source snapshot, and every quotation in this bundle was taken from that copy with the repository's quote tool. The record contains two tables and two figures. The supplementary material (A1 to A4) is not in the source record and was not retrieved. The Methods section states that missing values were imputed by multiple imputation by chained equations. The imputation sentence names the baseline variables CES-D, chair stand and balance, and the outcomes after loss to follow-up. It does not name age, sex or MMSE-DS.

## Audited Claims & Verbatim Quotes

Claim 1 is the abstract's description of the population: "conducted in 383 older Koreans (mean age, 76.8 years; female 72.3%)". Claim 2 is the Table 2 heading for the before-matching and after-matching columns, with the group sizes "Intervention ( N = 187) Comparison ( N = 196)" and "Intervention ( N = 117) Comparison ( N = 117)". Table 2 also gives "Age, mean (SD) 77.1 (5.1) 75.6 (6.2)" before matching and "Female, n (%) 142 (75.9) 134 (68.4)" before matching. Claim 3 is the MMSE-DS row, "MMSE-DS < 24, n (%) 78 (41.7) 59 (30.7) -0.03 45 (38.5) 43 (37.1) 0.03". Claim 4 is the imputation sentence in the Methods, quoted in the bundle. The text also states "mean age, 77.1 [interquartile range (IQR) 74–80] versus 75.6 years", which agrees with the Table 2 group means.

## Deterministic Forensic Verification

Four kernel checks were run, and all four confirmed a defect. The first is a subgroup weighted-mean conservation check (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`). It uses the two before-matching subgroups, intervention with n = 187 and mean 77.1, and comparison with n = 196 and mean 75.6, against the abstract total n = 383 and mean 76.8 at one decimal. The weighted mean is 76.33. The gap of 0.47 is far outside the rounding of the printed means, which can move each mean by at most 0.05. The missing-data flag was set to false, because age has no missing entries in Table 2 and the imputation sentence does not name age. The verdict is RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY.

The second check is a contingency check on the abstract female share. The two before-matching female counts are 142 and 134, summing to 276. Against the abstract denominator of 383, 276 gives 72.06%, which rounds to 72.1 at one decimal. The abstract prints 72.3%, which would need 277. The count of 276 was bound as the sum of two printed cells, and the denominator was bound to the abstract. The verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY.

The third and fourth checks are contingency checks on the comparison-group MMSE-DS row. Before matching, 59 of 196 gives 30.1%, while the table prints 30.7%. The value 30.7% would need 192 as the denominator. After matching, 43 of 117 gives 36.8% (36.75 before rounding), while the table prints 37.1%. The value 37.1% would need 116. Each check was sealed separately, as the row fails in two column contexts. The verdict for each is CONTINGENCY_MARGIN_IMPOSSIBILITY.

A smaller denominator does not explain the MMSE-DS failures. Table 2 prints 48 n (%) pairs in total, across 12 rows and four columns. Of these, 46 reproduce exactly with the printed column N. A denominator of 192 in the before-matching comparison column would move the female percentage (134 of 192 gives 69.8%, against the printed 68.4%), and the enrolled-year and polypharmacy percentages fail as well. No other rows fail, so the MMSE-DS row is the only row that does not reproduce with its printed column N.

Two further hand checks passed. The printed abstract estimates were compared with their intervals by hand, and each sits inside its interval; for example, the 18-month SPPB difference of 1.3 lies at the midpoint of its interval (0.6 to 2.0). The enrolled-year counts also sum to the group totals of 187, 196, 117 and 117.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed values that conflict. Weighting the two before-matching means by their sizes gives 76.33, and the abstract prints 76.8. The gap would need a group mean about 1.0 year higher in the comparison group, or a total n that is not 383, to close. The paper does not state either change. For the female share, a count of 277 in place of 276 would reproduce 72.3%. The paper prints 142 and 134 for the two groups, so the count would need to be one participant greater than the printed sum, which the table does not show. For the MMSE-DS row, the comparison percentage 30.7% would reproduce with a denominator of 192, and 37.1% with a denominator of 116. Neither denominator is printed, and neither agrees with the other comparison-column rows.

The standardised mean difference for MMSE-DS before matching is printed as -0.03. Computed from the printed counts, the standardised difference for 78 of 187 against 59 of 196 is +0.24, with the sign convention used by the other rows of Table 2. There is no kernel mode for standardised mean differences from proportions, so this value is listed here and is not sealed. The after-matching value, +0.035 computed against 0.03 printed, agrees.

## Falsification Checks & Alternative Explanations

For the abstract mean age, the alternative explanations were that the abstract uses a different population, that missing values changed the total, and that the mean is weighted differently. The Methods say that missing values were imputed, which would give complete data and keep n at 383. Age has no missing entries in Table 2. The paper gives no other population for the 76.8 figure, so the conflict remains as stated.

For the abstract sex share, the alternative is that one participant has an unknown sex and the percentage uses 382 as its denominator. That reading would give 276 of 382, or 72.3%. The paper prints n = 383 for the whole sample and does not state a sex-missing count, so the reading is not supported by the paper. The check stands as a discrepancy.

For the MMSE-DS row, the alternatives were that some comparison participants lacked a dementia screen, or that the MMSE-DS percentages were computed after a different cut-off. The paper prints no missing-MMSE count for the comparison group and no different cut-off. The other comparison-group percentages reproduce with the full column N, which rules out a smaller base for the whole column. Each MMSE-DS value therefore remains a discrepancy. The paper names the Mini-Mental State Examination Dementia Screening score in its eligibility text, where a score of 18 or below excludes participants. The table's row threshold of 24 is a different cut-off, and the paper does not explain the cut-off difference.

The matched outcome comparisons (SPPB, frailty phenotype, frailty index and survival) were not recomputed. The mixed-model estimates and Kaplan-Meier curves depend on inputs that are not printed, so they are recorded as inconclusive rather than as passes.

## Limitations & Scope of Verdict

This audit covers the printed values in the abstract, the two tables and the Methods text of the cached JATS XML record. The supplementary material, the two figures and the underlying individual-level data were not available, so the mixed-model differences and survival estimates could not be recomputed. The kernel checks used the printed values only.

Counts for this audit: four kernel rows were run and all four confirmed a defect, so four were sealed. Hand checks covered 48 Table 2 n (%) pairs (46 pass, 2 fail and are sealed), the weighted-mean and sex-share conservation, the standardised mean difference for MMSE-DS (listed, not sealed), and the midpoint of the reported intervals for the abstract estimates. The verdict is FINDING_CONFIRMED, with a tier-two table-arithmetic severity. Each finding is recorded as not affecting the headline, because the discrepancies sit in descriptive baseline values and in one descriptive table row. The matched outcome results were not tested against these values.

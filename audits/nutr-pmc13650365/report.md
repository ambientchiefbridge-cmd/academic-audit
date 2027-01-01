# Audit Report: Federal housing assistance, cancer care, and overall survival among older adults with prostate cancer.

- Work ID: `nutr-pmc13650365`
- Track: `nutrition-epi`
- DOI: `10.1093/jnci/djag099`
- PMCID: `PMC13650365`
- Journal: Journal of the National Cancer Institute

## Target Work & Canonical Source Anchors

The target is a retrospective cohort study of men aged 66 to 95 with a first primary prostate cancer diagnosed from 2007 to 2019, linked across SEER registry records, Medicare claims and HUD housing-assistance records. Individuals with housing assistance at diagnosis were compared with propensity-score-matched men without assistance, in a 3:1 match. The printed analytic samples are 1,839 men with housing assistance and 5,517 matched comparisons for workup and treatment (Table 1 and Table 2), and 4,451 men with housing assistance and 13,353 comparisons for survival (Table 1).

The canonical source is the PMC JATS XML for PMC13650365, retrieved as `pmc_pmc13650365` and hashed in `source_snapshot.json`. The two printed tables are Table 1 (`djag099-T1`, patient characteristics) and Table 2 (`djag099-T2`, stage-specific workup and treatment). Supplementary Figures S1 to S9 and Tables S1 to S2 were not retrieved, and figure images were not read.

## Audited Claims & Verbatim Quotes

The central claims are the abstract and results statements on guideline-concordant workup, active treatment and 2-year overall survival. The workup statement reads: "Receipt of housing assistance was not associated with guideline-concordant workup (62.7% vs. 61.2%, OR = 1.02, 95% CI = 0.97 to 1.07, P = .48)". The survival result is a hazard ratio of 0.88 (95% CI 0.81 to 0.96, P = .004).

The table rows that the sealed checks use are quoted below, as extracted from the source XML. The first quote holds the regional and distant rows of the housing-assistance and survival columns:

"Regional 952 (17.3) 310 (16.9) 708 (8.0) 354 (8.0) Distant 1156 (21.0) 402 (21.9) 1304 (14.6) 652 (14.8) Data Source: Surveillance, Epidemiology, and End Results (SEER)-Medicare: Housing Assistance"

The second quote holds the localized row of the same stage-group block:

"(24.6) 444 (24.1) 3179 (23.8) 1071 (24.1) 2+ 1772 (32.1) 614 (33.4) 4431 (33.2) 1524 (34.2) Stage Group i —No. (%) Localized 6890 (77.4) 3445 (77.4) Localized, low-risk 546 (9.9) 185 (10.1) - -"

The third quote gives the column headers, including the housing-assistance survival n of 4451:

"Housing assistance b No housing assistance Housing assistance n = 5517 n = 1839 n = 13353 n = 4451 Age, y—mean (SD) 75.0 (6.5) 75.2 (6.4) 75.0 (6.5) 75.0 (6.3)"

## Deterministic Forensic Verification

Every count and percentage cell in Table 1 (192 cells) and Table 2 (51 cells) was run through the contingency kernel with its printed count and its column denominator. Table 1 cells reproduce in 188 of 192 runs. Table 2 cells reproduce in 51 of 51 runs. The four Table 1 misses are described next.

The Table 1 demographic blocks (age, race, year, marital status, registry, metropolitan residence, Medicare entitlement, Medicaid, Part D, Yost quintile and Charlson index) each sum exactly to the printed column n in all four columns. The workup stage block also sums exactly to 5,517 and 1,839. The housing-assistance survival stage block sums exactly to 4,451.

Two kernel checks fail. The first is the housing-assistance survival stage block, Distant row: 652 out of 4,451 is 14.648%, which the paper prints as 14.8%. It is sealed as chk-t1-survival-housing-stage-distant with verdict CONTINGENCY_MARGIN_IMPOSSIBILITY. The three remaining misses are the survival control stage cells (6,890, 708 and 1,304). Against the printed column n of 13,353 they fail, but they reproduce exactly on their own sum of 8,902 (77.4, 8.0 and 14.6). They belong to the second failure.

The second failure is the control stage block itself, run through the `supplement_conservation` kernel: 6,890 + 708 + 1,304 = 8,902 against the printed column n of 13,353, a shortfall of 4,451. It is sealed as chk-t1-survival-control-stage-sum with verdict SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY. Each of the three counts is exactly twice the housing-assistance count in the next column (2 x 3,445, 2 x 354 and 2 x 652), while the stated match is 3:1 and 13,353 is exactly three times 4,451.

Table 2 has no sums to reconcile beyond the counts already matched to Table 1. Its column denominators (185, 546, 449, 1,352, 493, 1,511, 310, 952, 402 and 1,156) equal the corresponding Table 1 stage counts.

Text-against-table and text-internal checks were run by hand. The two n values in the results text (1,839 and 5,517; 4,451 and 13,353) match Table 1. The 3:1 match ratio holds exactly (3 x 1,839 = 5,517; 3 x 4,451 = 13,353). The mean age of 75.2 years and the 16.5% Hispanic, 28.9% non-Hispanic Black and 78.1% Medicaid shares in the text match the workup housing-assistance column of Table 1.

The workup and treatment percentages in the abstract do not have printed numerators. Summing the active-treatment complements in Table 2 gives 1,172 of 1,839 (63.7%) and 3,434 of 5,517 (62.2%), which reproduce the printed values. The workup values of 62.7% and 61.2% reproduce only over the eligible high-risk, regional and distant groups (756 of 1,205 and 2,215 of 3,619, derived), as the Table 1 footnote describes. Over the full 1,839 and 5,517 they would need 1,153 and 3,376 guideline-concordant patients, which exceeds the printed bone-scan counts among those eligible (864 and 2,556). Those numerators are not printed, so the workup percentages are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The first sealed check tests one printed percentage against its printed count and column n. The printed count 652 and the printed n of 4,451 give 14.648%, which rounds to 14.6. The printed 14.8 is 0.152 points away from that value, about three times the 0.05 half-unit tolerance for one decimal place. The printed percentages 77.4 and 8.0 reproduce, so the mismatch is confined to one printed value.

To obtain 14.8 from a count of 652, the denominator would have to lie between 4,391 and 4,420 (derived). No such n is printed, and the three counts already add exactly to 4,451. To obtain 14.8 at the printed denominator of 4,451, the count would have to be 657 to 660 (derived). Any of those counts breaks the sum of the three stage counts to 4,451. The printed percentages sum to 100.2 with 14.8 and to 100.0 with 14.6. On the evidence of the printed table, the percentage is the value that does not fit.

The Table 1 stage distribution is descriptive. The survival models in the text adjust for stage, and the printed hazard ratio does not depend on this cell. That finding is therefore recorded as not affecting the headline estimate.

For the control stage block, counts of 10,335, 1,062 and 1,956 (three times the housing-assistance counts, derived) would sum to 13,353. Those are not offered as the correct values, because footnote i says that stage was not matched in the survival cohort, so an exact multiple is not expected at all. The printed counts would fit a 2:1 match on stage. The paper does use a 2:1 ratio, but only for its subgroup analyses. The survival model controls for covariates and uses the 13,353 comparison men, and the text does not show whether the model used the same stage values as the table. The effect on the headline hazard ratio is therefore marked unclear.

## Falsification Checks & Alternative Explanations

The table footnotes were read for the stage block. Footnote i states that stage group was matched in the workup analyses but not in the survival analyses, and it does not mention a missing or unknown stage count. No footnote explains the housing-assistance survival cell. The required falsification quote is the footnote text quoted in the sealed check.

Alternative one, rounding: the gap of 0.152 points exceeds the half-unit tolerance of 0.05, so it is not a rounding artifact. Alternative two, a different denominator: no printed or implied denominator between 4,391 and 4,420 applies to this column. Alternative three, a miscount: counts of 657 to 660 at the printed n would break the count sum. Alternative four, a pair of percentages printed from different bases: 77.4 and 8.0 reproduce on 4,451 and the sum is 100.0 only with 14.6.

For the control stage block, the main alternative is that 4,451 comparison men had no recorded stage. The paper prints no such count. Its Methods define three stage groups, list stage group among the covariates, and exclude people with missing values for the covariates required for matching; the same three rows account for all 4,451 men in the housing-assistance column. Stage was not a matching variable in the survival cohort, so the exclusion sentence alone does not prove that stage was complete. However, missing records would not be expected to leave all three counts at exactly twice the neighbouring ones. Every other block in that column sums to 13,353.

Unsealed item one: the workup percentages 62.7% and 61.2%. Their numerators are not printed. The footnote defines the workup analysis as the high-risk, regional and distant subset, and the values reproduce on those denominators (756 of 1,205 and 2,215 of 3,619, derived). Exact reproduction needs the numerators, so the values are not sealed.

Unsealed item two: the reported p values. For the workup odds ratio (1.02, 95% CI 0.97 to 1.07, P = .48), the central two-sided p derived from the printed interval is 0.43. Over the rounding bounds of the odds ratio and interval limits, the p range is 0.27 to 0.59, which includes .48. The cluster-robust standard error is not printed, so the value is consistent and not a finding. For the active-treatment odds ratio (1.02, 0.99 to 1.06, P = .22), the derived central p is 0.26 and the bounded range is 0.10 to 0.45, which includes .22. For the hazard ratio (0.88, 0.81 to 0.96, P = .004), the bounded range is 0.001 to 0.008, which includes .004. For the housing-choice-voucher subgroup (HR 0.84, 0.70 to 1.00, P = .05), the bounded range is 0.040 to 0.073, which includes .05. For the private multifamily subgroup (HR 0.97, 0.85 to 1.11, P = .67), the bounded range is 0.59 to 0.72, which includes .67.

Unsealed item three: the stage-by-treatment interaction for distant disease (OR 1.08, 95% CI 1.03 to 1.14) is reported with a Benjamini-Hochberg adjusted P of .03. The unadjusted p derived from the interval is about 0.003. The kernel nhst check tests unadjusted p values only, and the adjustment is not reproducible from the printed table, so the value is not sealed.

Unsealed item four: the adjusted 2-year survival rates (84.4%, 95% CI 83.4% to 85.5%, against 82.8%, 95% CI 82.2% to 83.4%). The interval midpoints reproduce the printed values (derived), but the adjusted predictions cannot be refitted from printed tables. The E-value of 1.53 (95% CI 1.25 to 1.77) reproduces from the hazard ratio and its limits (derived).

## Limitations & Scope of Verdict

The verdict is limited to the stage rows of the survival cohort in Table 1: one printed percentage in the housing-assistance column, and the three counts in the comparison column. It does not address the paper's main survival or treatment conclusions, which were checked only for internal consistency between printed intervals, p values and point estimates within rounding. Individual-level SEER-Medicare data are restricted under the data use agreement described in the paper, so no model was refitted.

The workup percentages are listed as unsealed because the paper does not print their numerators. Supplementary Figures S1 to S9 and Tables S1 to S2 were not retrieved, and the figure images in the article were not read. Any statement about the subgroup and sensitivity analyses rests only on what the main text prints.

Every number in this report is either printed in the source, marked as derived from printed values, or stated as read from a table cell. No value was read off a figure image.

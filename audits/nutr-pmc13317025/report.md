# Audit Report: Dietary intake of live microbes is inversely associated with fatigue and modified by serum folate among adults aged 40 years or more.

- Work ID: `nutr-pmc13317025`
- Track: `nutrition-epi`
- DOI: `10.1016/j.maturitas.2026.108868`
- PMCID: `PMC13317025`
- Journal: Maturitas

## Target Work & Canonical Source Anchors

- `pmc_pmc13317025` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13317025&retmode=xml` (SHA-256: `92c7deefb952b0d25315d7297db7e1989585e4b99e7107de4c6ff7cb7633f99e`)

The target is a cross-sectional analysis of adults aged 40 years and older in NHANES 2011 to 2023. It uses survey-weighted logistic regression. The outcome is moderate or severe fatigue, taken from the Patient Health Questionnaire fatigue item. The exposure is live-microbe food intake from two 24-hour dietary recalls, grouped as low, medium, or high, and serum folate metabolites, including 5-methyltetrahydrofolate (5-MTHF). The abstract reports 14,376 participants, 16.3% with moderate or severe fatigue, and a stratified analysis by 5-MTHF level. Precheck found four tables, three figures, one referenced supplement that was not parsed, no retracted references, no prior-scrutiny notice, and no clone, non-PSD, or repository leads. No values in this report were read from figure images.

## Audited Claims & Verbatim Quotes

The audited claims are the odds ratios, confidence intervals, and p-values in Tables 2 to 4, and the headline odds ratios in the abstract. Verbatim passages used in this report:

- Abstract: "High versus low live-microbe intake was associated with lower odds of moderate/severe fatigue (odds ratio [OR] 0.60; 95% confidence interval [CI] 0.46–0.79)."
- Abstract: "Higher serum 5-methyltetrahydrofolate levels were also associated with lower odds of moderate/severe fatigue (OR 0.85; 95% CI 0.73–0.98)."
- Abstract: "high live-microbe intake corresponded to 38–65% lower odds of moderate/severe fatigue only among adults with higher levels of 5-methyltetrahydrofolate".
- Table 2 and Table 3 note: "Values are survey-weighted odds ratios (ORs) and 95% confidence intervals (CIs) from logistic regression models."

## Deterministic Forensic Verification

Rows run through the `table_ratio_and_subgroup` kernel (log-scale CI midpoint mode): 10. Rows sealed: 10. For each row the kernel checks that the printed odds ratio is the geometric midpoint of its printed confidence interval, within the half-unit of the printed decimals, and that the confidence interval and printed p-value agree on significance. The kernel does not recompute p-values from the intervals. Those magnitude comparisons are reported by hand below.

| Row | Printed OR (95% CI) | Printed p | Log-scale midpoint | Asymmetry z |
|---|---|---|---|---|
| Table 2, Model 3, L-H | 0.71 (0.56–0.90) | 0.005 | 0.7099 | 0.001 |
| Table 2, Model 3, H-H | 0.60 (0.46–0.79) | <0.001 | 0.6028 | 0.034 |
| Table 2, Model 2, H-H | 0.52 (0.40–0.68) | <0.001 | 0.5215 | 0.022 |
| Table 2, Model 1, H-H | 0.44 (0.34–0.57) | <0.001 | 0.4402 | 0.004 |
| Table 2, Model 3, MedHi G3 | 0.67 (0.53–0.84) | 0.001 | 0.6672 | 0.035 |
| Table 3, Model 3, 5-MTHF | 0.85 (0.73–0.98) | 0.024 | 0.8458 | 0.066 |
| Table 3, Model 2, total folate | 0.81 (0.70–0.93) | 0.002 | 0.8068 | 0.054 |
| Table 3, Model 1, folic acid | 1.08 (1.00–1.17) | 0.048 | 1.0817 | 0.038 |
| Table 4, High 5-MTHF, L-H | 0.50 (0.35–0.71) | <0.001 | 0.4985 | 0.017 |
| Table 4, Low 5-MTHF, M-M | 0.78 (0.56–1.09) | 0.156 | 0.7813 | 0.010 |

All ten midpoints fall within the half-unit rounding range of their printed odds ratios, and all asymmetry values are below the kernel threshold of 0.35. Each printed p-value is consistent with the printed interval on significance. The p-value for each row with a printed "<0.001" is treated as an upper bound with operator "<".

Printed percentages in Table 1 were not used as checks. The Table 1 percentages are survey-weighted. Dividing the printed counts by 14,376 gives different values: moderate or severe 2,500 is 17.4% (printed 16.3%), none or low 11,876 is 82.6% (printed 83.7%), male 6,770 is 47.1% (printed 46.8%), and NH White 6,698 is 46.6% (printed 70.0%). The table does not state whether the printed counts are weighted, so the basis for these percentages cannot be determined from the table. They are reported, not counted.

Count sums in Table 1 reconcile: male and female sum to 14,376, and the none or low and moderate or severe columns sum to 14,376. The race and education rows also sum to 14,376 in their N columns.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for each sealed row is a symmetry test on the log scale. If the printed odds ratio is the geometric midpoint of its printed interval, the interval is consistent with a Wald-type construction, and the kernel passes the row. No counterfactual value is needed for the ten sealed rows.

One row was checked and is not sealed. Table 2, Model 3, L-M reports 0.80 (0.65–1.02) with p = 0.078. Its geometric midpoint is 0.8142, and the rounding range of that midpoint is 0.809 to 0.819, which does not contain the printed 0.80. The kernel asymmetry value is 0.154, below its threshold of 0.35, so the kernel does not flag the row. The paper does not state an asymmetric interval method. Computed from the printed interval alone (its log-scale midpoint and half-width, normal reference, with the bounds varied over their rounding ranges), the implied p is 0.067 to 0.081 (derived), which contains the printed 0.078. The interval and the p-value therefore agree with each other, and the value that does not fit is the printed odds ratio. A design-df t reference is not needed for the p-value and cannot explain the midpoint miss, because a t-based interval is also symmetric on the log scale. Because the midpoint does not reproduce within rounding, the row is reported and not sealed as a clean check.

The interval-based p-values for the other rows, computed under a normal reference, lie within the rounding ranges of their printed p-values. The Table 3 5-MTHF row gives a normal-reference p of 0.031 (rounding range 0.020 to 0.045), against a printed 0.024. This is within the range and does not change significance. The Table 3 folic acid row (1.08, 1.00 to 1.17, p = 0.048) sits near both the 0.05 threshold and the null value of 1.00. Its normal-reference p is 0.055 with a rounding range of 0.030 to 0.088, so the printed significance cannot be pinned down from the rounded interval. It is sealed because the kernel check passes, and it is listed here as a near-threshold row.

The abstract describes 38 to 65 percent lower odds among adults with higher 5-MTHF. In Table 4, the high-stratum odds ratios are 0.62 (L-M), 0.50 (L-H), 0.51 (M-M), 0.52 (H-M), and 0.35 (H-H). The 0.62 value corresponds to a medium-intake category, so the stated range includes a medium-intake category. This is recorded as a wording note and is not a kernel check.

## Falsification Checks & Alternative Explanations

- Interval method: the log-scale symmetry test assumes a Wald-type interval. The Table 2 and Table 3 notes state survey-weighted odds ratios and confidence intervals from logistic regression models, with no statement of an asymmetric method. The kernel treats a missing asymmetric-method disclosure as the default case, so all ten sealed rows were tested under that default.
- Design degrees of freedom: a t reference with finite design degrees of freedom gives larger p-values than the normal reference for the same odds ratio and interval. It is not needed for the L-M row, whose p-value agrees with its own interval (see above), and it cannot explain that row's midpoint miss. It also cannot account for a printed p-value smaller than the normal-reference value, such as the Table 3 5-MTHF row, which is therefore discussed above only within its rounding range.
- Interaction claims: the Table 4 note reports interaction p-values of 0.027 and 0.012. These are not printed in a table cell and were not recomputed.
- Trend and overall p-values in Tables 2 and 3 depend on design and model terms that are not printed. They were not recomputed.
- Whole-row duplication: no two rows in Tables 2 to 4 repeat the same odds ratio, interval, and p-value tuple, so no cloned-tuple finding arises.

## Rows Not Sealed That Miss or Sit Near a Threshold

All 47 non-reference ratio rows in Tables 2 to 4 (21 in Table 2, 12 in Table 3, 14 in Table 4) were recomputed by hand: the log-scale midpoint of each printed interval, with both bounds varied over their rounding ranges, and the p-value implied by the interval under a normal reference. Ten rows were sealed (above). The rows below miss the midpoint range, the implied-p range, or both. None is counted, for the reasons given with each.

- Table 3, Model 2, MeFox: 1.13 (0.98 to 1.25), p = 0.047. The printed interval includes 1 while the printed p is below 0.05. The interval midpoint range is 1.102 to 1.112 and the interval-implied p is 0.086 to 0.120 (derived), so the interval and the p-value disagree on significance. The Table 3 note states survey-adjusted Wald tests but does not state how the intervals were built; an interval on a design-df t reference with a p-value on a normal reference would be wider than the test implies, and a single-cell typo is also possible. The paper does not rule these out, so the row is not counted.
- Table 3, Model 1, MeFox: 1.15 (1.01 to 1.26), p = 0.017. Midpoint range 1.123 to 1.133 and interval-implied p 0.025 to 0.041 (derived). Significance agrees. Not counted.
- Table 4, Low 5-MTHF stratum, L-M: 0.96 (0.769 to 1.31), p = 0.787. The lower bound is printed to three decimals, unlike every other bound. Midpoint range 1.001 to 1.006 (derived) against the printed 0.96. Reads as a transcription error in the lower bound; significance agrees. Not counted.
- Table 3, Model 3, total folate: 0.87 (0.76 to 1.00), p = 0.061. The upper bound sits on the null, and the interval-implied p is 0.042 to 0.059 (derived), just below the printed 0.061. A design-df t reference gives larger p-values and would close this gap; not counted.
- p-values slightly above their interval-implied ranges, consistent with a design-df t reference, significance unchanged: Table 2, Model 2, M-M, printed 0.001 against 0.0002 to 0.0005; Table 4, Low stratum, L-H, printed 0.776 against 0.730 to 0.774; and Table 4, Low stratum, M-M (sealed as a significance-agreement check), printed 0.156 against 0.138 to 0.155 (all derived). The sealed check tests the midpoint and the significance decision only, and both pass for that row.
- Table 2, Model 3, L-M is described in the section above.

These rows mean the REPRODUCED_CLEAN verdict covers the ten sealed rows only. It does not assert that every printed ratio in Tables 2 to 4 is internally consistent.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN covers ten log-scale symmetry and significance-agreement checks on odds ratios and intervals printed in Tables 2 to 4. It does not cover the survey-weighted Table 1 percentages, the design-based Rao-Scott and Wald p-values, the trend and overall p-values, the interaction p-values, the 15.0% figure in the abstract, or the supplement, which was referenced but not parsed. The Table 2 Model 3 L-M row, the two MeFox rows in Table 3 (including the Model 2 row whose interval and p-value disagree on significance), and the Table 4 low-stratum L-M row are reported and not counted. The Table 1 percentage discrepancy and the abstract wording on 38 to 65 percent are reported and not counted. This report does not assert that any of these is an error, and it does not assert that they are correct.

# Audit Report: Appetite changes reveal depression subgroups with distinct endocrine, metabolic, and immune states.

- Work ID: `psyc-pmc6292746`
- Track: `psych-behavior`
- DOI: `10.1038/s41380-018-0093-6`
- PMCID: `PMC6292746`
- Journal: Molecular psychiatry

## Target Work & Canonical Source Anchors

This bundle audits a 2020 Molecular Psychiatry study that compares three groups: 23 participants with major depressive disorder (MDD) reporting increased appetite (MDD-appetite up), 31 with MDD reporting decreased appetite (MDD-appetite down), and 42 healthy controls. The only source anchor is the PMC JATS full text (`pmc_pmc6292746`). No ClinicalTrials.gov record is linked, and the precheck found no retracted references.

The printed sample description in the Methods states 96 volunteers, with 19 women in each MDD group and 27 women among the healthy controls. The Table 1 counts agree: the male counts of 15, 4 and 12 subtract from the group sizes to give 27, 19 and 19 women.

## Audited Claims & Verbatim Quotes

The audited items are the Table 1 baseline comparisons: the gender chi-square p-value, the BMI one-way p-value, and the Modified Hamilton Depression Rating Scale p-value between the two MDD groups. The Table 1 footnote assigns a one-way test to the age and BMI rows, a chi-square test to gender, and a two-sample t-test to the MDD-appetite up versus down comparisons.

Verbatim anchors used by the checks:

- Table 1 title and group headers: "Sample Demographic and Clinical Characteristics", with the group columns Healthy, MDD Appetite up, and MDD Appetite down.
- Footnote: "a One way test b χ 2 test c Two Sample t-test between MDD Appetite↑ and MDD Appetite↓ group."
- Methods: "Ninety-six volunteers with a body mass index (BMI) ≥18.5 participated in the study".

## Deterministic Forensic Verification

Three checks were run.

1. `chk-t1-gender-chi2` (contingency). The 2 by 3 gender table reproduces the printed p of 0.208. The derived chi-square is 3.14 with 2 degrees of freedom, giving p = 0.2076. All three printed male percentages (35.7, 17.4 and 38.7) reproduce at one decimal.
2. `chk-t1-bmi-anova` (nhst, F). The derived one-way F for BMI is 2.6928 with 2 and 93 degrees of freedom, giving p = 0.0730, matching the printed 0.073.
3. `chk-t1-hamd-ttest` (nhst, t). The derived pooled two-sample t between the MDD groups for the Hamilton Depression scale is 0.6834 with 52 degrees of freedom, giving two-sided p = 0.4974, matching the printed 0.497.

Printed values: all Table 1 counts, means, SDs, group sizes, the printed p-values, and the 96 total. Derived values: the F and t statistics, which were computed from the printed means, SDs and group sizes, and the p-values computed from them. No value was read from a figure image.

Rounding bounds: for each derived statistic, I varied every printed mean and SD by plus or minus 0.005 (the rounding half-unit at two decimals) and recomputed the p-value. The BMI p-value ranges from 0.0714 to 0.0745, and the Hamilton Depression p-value ranges from 0.4931 to 0.5017. Both printed values lie inside these ranges. The printed age one-way p of 0.339 lies inside its rounding range of 0.3348 to 0.3397, although the central derived value is 0.3373.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the group sizes in Table 1. The three tests depend on the printed sizes of 42, 23 and 31. Changing the MDD-appetite up size from 23 to 22 would change the derived Hamilton Depression p from 0.4974 to 0.5034 under the same pooled model, which would not reproduce the printed 0.497. The reproduction therefore uses the printed group size of 23, not the smaller number of completed clinical ratings.

The footnote states that one MDD-appetite up participant and five healthy participants did not complete clinical ratings. The printed Table 1 sizes and the reproduced p-values use 23 and 31 for the MDD groups. The clinical rating counts for each row were not printed, so the rating-based denominator could not be fixed from the paper.

## Falsification Checks & Alternative Explanations

The Hamilton Depression check was tested under a Welch unequal-variance test, which gives p = 0.4911 and does not match the printed 0.497. The pooled test is therefore the scheme that reproduces the printed value. The gender check uses the uncorrected 2 by 3 chi-square; the Yates continuity correction applies only to 2 by 2 tables, and the smallest expected cell count is 7.43 (derived).

Discrepancies seen but not counted:

- Three printed p-values differ from the pooled-t values derived from the printed statistics, and their rounding ranges exclude the printed values: the SHAPS comparison (printed 0.264; derived 0.2496, rounding range 0.2467 to 0.2525), the STAI State comparison (printed 0.404; derived 0.3955, range 0.3935 to 0.3976), and the Hamilton Anxiety comparison (printed 0.497; derived 0.5034, range 0.4995 to 0.5073). The STAI Trait printed value of 0.537 lies inside its range of 0.5350 to 0.5403. The age one-way p of 0.339 differs from the central derived value of 0.3373 but lies inside its rounding range. None of the three out-of-range differences changes a significance decision, since all of the values lie well above 0.05, so none was counted. The printed Hamilton Anxiety p (0.497) is identical to the printed Hamilton Depression p, which may be a repeated value; this was not counted.
- The Table 2 p-values come from Kruskal-Wallis, Wilcoxon, one-way ANOVA with Tukey adjustment, and FDR-corrected tests. Their inputs are not printed and cannot be recomputed from the summary statistics alone, so no Table 2 check was run.
- The Table 2 Cohen's d values and the Table 3 correlations were not recomputed.

## Limitations & Scope of Verdict

The verdict covers three Table 1 baseline comparisons: a chi-square test from printed counts and one F-based and one t-based p-value derived from printed means and SDs. Each derived statistic depends on the assumption, consistent with the printed p-values, that the tests used the printed group sizes and a pooled-variance model. The reproduction does not cover Table 2 biomarker tests, the Table 3 correlations, the fMRI analyses, or the subgroup correlations in the text, all of which depend on data not printed in the main text. The supplementary methods and tables were not available to this bundle.

The verdict is REPRODUCED_CLEAN on the three listed checks. It makes no statement about whether the subgroup biological differences are valid, and it does not reflect on the authors. Several printed p-values differ from the pooled-t values by more than rounding, and those differences were recorded above but not counted because none alters a significance decision.

# Audit Report: Screening and diagnosis of cardiovascular disease using artificial intelligence-enabled cardiac magnetic resonance imaging.

- Work ID: `ml-pmc11108784`
- Track: `ml-compbio`
- DOI: `10.1038/s41591-024-02971-2`
- PMCID: `PMC11108784`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11108784` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11108784&retmode=xml` (SHA-256: `0074dc98c688952dd7fac9a67f64409e46eeb6b6505bcc96a2e1d0f37adb687e`)

The target is a multicenter study of deep learning models applied to cardiac magnetic resonance imaging (CMR), published in Nature Medicine in 2024. The primary dataset, as printed in Table 1, contains 7,900 subjects: 1,250 normal controls and 6,650 patients with cardiovascular disease (CVD) across eleven diagnostic classes. The external test dataset contains 1,819 subjects: 403 normal controls and 1,416 patients with CVD, drawn from seven medical centers. The text describes the pooled internal dataset as 9,719 individuals from eight centers. A gold-standard set of 500 patients, evaluated by the AI model and by physicians at three experience levels, is summarized in Table 2. The canonical source is the PMC JATS XML cached in the audit bundle, and every quoted value below was located with the `desk.py quote` verifier against that file.

## Audited Claims & Verbatim Quotes

Three printed claims were selected for recomputation. The first is the class frequency-weighted F1 row of Table 2. The verifier returned the row as: "Frequency-weighted F 1 0.931 0.734 0.872 0.927 Accuracy 0.932 0.746 0.868 0.928". The four columns are the AI model, physicians with 3 to 5 years, 5 to 10 years, and more than 10 years of experience. The Methods state the aggregate measure: "we computed the class frequency-weighted mean for the F 1 score and the AUC". The per-class rows of Table 2 were taken from the verified quote beginning "score AI model Physician (3-5 years) Physician (5-10 years) Physician (>10 years) 1 HCM 100 0.971 0.957 0.938 0.962".

The second claim is the cohort-by-sex structure of Table 1. The primary row reads: "CVD cohort 6,650 4,680 (70%) 1,970 (30%)", and the normal row reads "Normal control cohort 1,250 700 (56%) 550 (44%)". The external rows read "998 (71%) 418 (29%)" for CVD and "230 (57%) 173 (43%)" for normal controls. The results section states: "9,719 individuals (6,608 male and 3,111 female)".

Table 2 is printed in the main text, so no value in the checks was read from a figure image. The extended data tables are provided as image files in the cached XML and were not read.

## Deterministic Forensic Verification

Four checks were run. Two used the `table_ratio_and_subgroup` kernel in mode `subgroup_weighted_mean_conservation`, one for the AI column and one for the physician column with more than 10 years of experience. Each used the eleven printed class rows, with the class sizes 100, 100, 80, 30, 30, 30, 30, 20, 30, 30 and 20 (sum 500, derived), and the printed frequency-weighted F1 as the total mean at three decimals.

Two used the `contingency` kernel on the Table 1 counts: the primary 2x2 table of cohort by sex, [[700, 550], [4680, 1970]], and the external table, [[230, 173], [998, 418]]. Row totals and column totals were given as printed, and the stated subject counts were 7,900 and 1,819.

Printed values are the Table 2 F1 entries and the Table 1 counts. Derived values are the weighted means and the count sums, all computed in Python from the printed entries. For the AI column the weighted mean is 0.93140 (derived), against a printed 0.931. For the physician column with more than 10 years the weighted mean is 0.92728 (derived), against a printed 0.927. The primary counts sum to 1,250 and 6,650 by cohort, 5,380 and 2,520 by sex, and 7,900 overall (derived, exact integers). The external counts sum to 403 and 1,416 by cohort, 1,228 and 591 by sex, and 1,819 overall (derived, exact integers). All four checks returned the clean verdict. The published sample totals in the text, 9,719 subjects with 6,608 male and 3,111 female, equal the sums of the primary and external sex counts (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No counterfactual is needed for a clean result, so none is reported as a finding. The sensitivity analysis covers only the rounding of the printed values. Each printed per-class F1 is given to three decimals, so each entry can differ from its true value by at most 0.0005 (derived from the printing precision). The class weights sum to one, so the weighted mean can move by at most 0.0005. The AI column therefore has a possible range of 0.93090 to 0.93190 (derived), which overlaps the printed 0.931. The physician column with more than 10 years has a possible range of 0.92678 to 0.92778 (derived), which overlaps the printed 0.927.

The printed accuracy row (0.932 for the AI model) was not recomputed. Accuracy requires the per-class true-positive counts, and these cannot be obtained from F1 values alone. The count checks are exact because the printed counts are integers, so no rounding band applies to them.

Two further consistency observations were derived but are not counted as checks. The text gives the normal control cohort as 38 plus or minus 15 years. Pooling the primary and external normal rows of Table 1 by the standard within-plus-between formula gives a mean of 37.98 and a standard deviation of 14.61 (derived), which rounds to the printed values. The text gives the CVD cohort mean as 47.2 plus or minus 15 years; the pooled primary and external CVD rows give 47.18 and 15.18 (derived), which also rounds to the printed values.

## Falsification Checks & Alternative Explanations

Each clean check records a methods quote, as the clean verdict requires. The weighted-mean checks rely on the Methods sentence that the aggregate F1 is a class frequency-weighted mean. The alternative explanation that the authors weighted by something other than the printed class sizes was tested indirectly: the printed class sizes reproduce the printed aggregate in both physician columns and in the AI column, and the printed supports sum to the stated 500 subjects.

One discrepancy was seen but not counted. The printed external CVD male percentage is 71 percent, for 998 of 1,416 subjects. The ratio is 70.48 percent (derived), which rounds to 70 percent under standard rounding. The counts reconcile exactly with the printed totals, the printed female share of 29 percent is consistent with the count of 418, and the difference is 0.52 percentage points. A labeling or rounding convention could account for it, and it does not affect the count checks, so it was not treated as a defect.

A second observation concerns the diagnostic metrics. The AUC values, F1 values with confidence intervals, and the sensitivity and specificity figures in the Results text were not recomputed, because the confusion matrices behind them are not printed in the readable tables. The verdict therefore does not address them.

## Limitations & Scope of Verdict

The verdict covers four arithmetic consistency checks: two weighted means of printed per-class F1 values in Table 2 and two cohort-by-sex count tables from Table 1. Both checks in Table 2 reproduce the printed frequency-weighted values, and both count tables reproduce the printed totals. The verdict does not evaluate the diagnostic accuracy of the model, the validity of the reference standard, the external validation design, or any AUC or confidence interval.

Six extended data tables and the supplementary tables were not readable from the cached XML, because they are provided as image files or as separate supplementary documents. Values from those sources are therefore absent from this audit. The accuracy row of Table 2 was not recomputed. The single percentage label discrepancy in the external CVD row was noted and not counted. Rounding bounds are stated as derived from the printed precision and were not asserted as properties of the underlying data.

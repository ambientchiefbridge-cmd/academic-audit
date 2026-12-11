# Audit Report: Overall survival in the SIMPLIFY-1 and SIMPLIFY-2 phase 3 trials of momelotinib in patients with myelofibrosis.

- Work ID: `clin-pmc9417985`
- Track: `clinical-trials`
- DOI: `10.1038/s41375-022-01637-7`
- PMCID: `PMC9417985`
- Journal: Leukemia

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC9417985, retrieved as `pmc_pmc9417985` (SHA-256 `20bc98420e2d6ea931adebb76bd48cdd924c472b30ede2b5963624d26e643f30`). The registry records cited for the trials are `ctgov_nct01969838` (SIMPLIFY-1), `ctgov_nct02101268` (SIMPLIFY-2), `ctgov_nct03441113` (the extension protocol) and `ctgov_nct04173494` (MOMENTUM). The paper reports mature overall survival and leukemia-free survival for patients randomized to momelotinib, ruxolitinib or best available therapy in two phase 3 trials. The printed SIMPLIFY-1 randomized population is 432 patients, and the printed SIMPLIFY-2 momelotinib arm has 104 patients and the crossover arm 52.

The cached text has two tables. Table 1 is a univariate Cox analysis of baseline subgroups with events over evaluable patients, median OS, 2-year OS, hazard ratio with 95% CI, and p-value. Table 2 is a multivariate Cox analysis. The Results text also gives several hazard ratios with p-values but no confidence intervals. No figure image was read, and no values were taken from the supplement.

## Audited Claims & Verbatim Quotes

Four rows were checked for hazard-ratio, confidence-interval and p-value agreement. Each row was extracted with `desk.py quote` from the table or text:

1. Table 1, SIMPLIFY-1, transfusion independence: "0.373 (0.267, 0.523)" with p < 0.0001.
2. Table 1, SIMPLIFY-1, spleen volume above 2000 cm3: "1.448 (1.037, 2.022)" with p = 0.0288.
3. Results text, multivariate Cox model: "HR = 0.311 (95% CI, 0.173-0.559), p < 0.0001".
4. Table 2, SIMPLIFY-2, WBC at least 10 x 10^9/L: "4.498 (2.655, 7.621)" with p < 0.0001.

All four are two-level comparisons, so a per-row Wald p and the printed p refer to the same contrast. The Methods state that overall survival used "Kaplan-Meier analyses and compared between groups with stratified log-rank tests and proportional hazard Cox regression models stratified by randomization stratification factors". The Table 1 title reads "Univariate Cox regression analyses of baseline characteristics and overall survival (OS)".

An earlier draft of this bundle also counted two platelet rows of Table 1 (SIMPLIFY-2 "1.926 (1.063, 3.489)" with p = 0.0857, and SIMPLIFY-1 "0.466 (0.281, 0.773)" with p = 0.0035). Table 1 prints a single p-value for each multi-level variable: the platelet, hemoglobin, disease-type and risk-category blocks each carry one p-value on their first row and none on the other non-reference rows. The printed p for those blocks is therefore most likely a variable-level test across all categories, not a per-row Wald test, and a per-row comparison is not valid for them. Both platelet rows were removed from the counted checks.

## Deterministic Forensic Verification

Each row was passed to the repository's `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode. The kernel computes the log-scale midpoint of the printed CI, the asymmetry of the printed HR against that midpoint, and a Wald p from the printed HR and CI (z = |ln HR| divided by the CI-implied standard error). It flags a contradiction when the CI excludes 1.0 while the printed p is at least 0.07, or when the CI includes 1.0 while the printed p is below 0.05 and the implied Wald p is above 0.10. It does not compare p-values numerically, so a clean verdict means only that the significance decision is consistent.

| Check | Printed HR (95% CI) | Printed p | Implied Wald p | Kernel verdict |
|---|---|---|---|---|
| chk-1 | 0.373 (0.267, 0.523) | < 0.0001 | 8.9e-9 | REPRODUCED_CLEAN |
| chk-3 | 1.448 (1.037, 2.022) | 0.0288 | 0.0298 | REPRODUCED_CLEAN |
| chk-5 | 0.311 (0.173, 0.559) | < 0.0001 | 9.5e-5 | REPRODUCED_CLEAN |
| chk-6 | 4.498 (2.655, 7.621) | < 0.0001 | 2.3e-8 | REPRODUCED_CLEAN |

The log-asymmetry z for every checked row is at most 0.011, so the printed CIs are symmetric on the log scale. The overall verdict is REPRODUCED_CLEAN on these four checks.

A separate arithmetic check was run on Table 1. All 40 printed events-over-evaluable percentages were recomputed from the counts and match to one decimal. Flattened text from adjacent cells (for example "≥ 18" and "cm3") was removed before matching. In SIMPLIFY-1, the deaths printed in the text (66 MMB-randomized and 73 crossover, total 139) match the event counts in five Table 1 blocks. In SIMPLIFY-2, the text deaths (47 and 23, total 70) match the Table 1 totals for transfusion independence, total symptom score, hemoglobin, spleen volume, disease type, DIPSS and WBC.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the printed p-values and the Wald p-values implied by the printed HR and CI for the four counted rows. For chk-3, the only counted row with an exact printed p, the implied Wald p is 0.0298 against a printed 0.0288, a difference of 0.0010 that is within what a stratified Cox fit or rounding of the printed interval could produce. For chk-1, chk-5 and chk-6 the implied Wald p lies below the printed bound of 0.0001.

The excluded SIMPLIFY-2 platelet row shows why the per-row reading matters. Its printed interval (1.063, 3.489) implies |z| = 2.16 and a Wald p of 0.0306 (derived), while the printed 0.0857 corresponds to |z| = 1.72. If 0.0857 is the test across all three platelet categories, the two values answer different questions and both can be correct: the highest category differs from the reference while the three-level variable as a whole does not reach 0.05. The same reading explains the disease-type block, where the PET row prints p = 0.0606 against an implied Wald p of 0.131 (derived) and the PPV row, 0.482 (0.237, 0.982), has an interval that excludes 1.0.

## Falsification Checks & Alternative Explanations

For each counted row the methods quote is the Cox statement above. The rows are two-level comparisons, so the printed p and the per-row Wald p refer to the same contrast, and the log-symmetric intervals rule out an asymmetric interval method as a source of disagreement. Clean verdicts depend on the kernel's decision logic, which does not compare the printed and implied p-values numerically, so these rows are checked for agreement of significance decisions; chk-3 additionally agrees numerically within 0.0010.

The provisional finding in the earlier draft rested on the SIMPLIFY-2 platelet row. The falsification review found a benign explanation: the layout of Table 1, with one p-value per variable block, indicates a variable-level test, and the Methods name stratified log-rank tests as well as Cox models without saying which produced each table p-value. Because that explanation cannot be excluded from the printed article, the row does not support a deterministic defect and is not counted. The platelet blocks also show missingness (SIMPLIFY-2 platelet rows sum to 68 deaths and 154 evaluable patients, against 70 and 156 in other blocks, derived), which does not change this conclusion.

## Limitations & Scope of Verdict

This audit used the printed Table 1 and Table 2 values and the Results text. The paper's Kaplan-Meier curves, supplementary tables, and patient-level data were not used, and no figure image was read. The kernel uses a Wald approximation, so a row built with a log-rank test may differ from it for reasons unrelated to error. The verdict is REPRODUCED_CLEAN for the four counted rows and the Table 1 percentage arithmetic, and it does not assess the efficacy, safety, or causal interpretation of momelotinib.

Discrepancies seen but not counted. First, the SIMPLIFY-2 platelet row prints p = 0.0857 next to a CI of (1.063, 3.489) that excludes 1.0; the implied Wald p is 0.0306 (derived). This is consistent with a variable-level p-value and was not counted. Second, the Table 1 row "Hgb 8-<10 g/dL" reports the same hazard ratio and CI, 0.493 (0.302, 0.805), in SIMPLIFY-1 (45/131 events, median 5.01 years) and in SIMPLIFY-2 (29/72 events, median 5.31 years). The two rows have different event counts and medians, so the repeated values may be a transcription issue, but the source data needed to decide are not available; it is recorded for the reader. Third, the disease-type PET row prints p = 0.0606 with an implied Wald p of 0.131 (derived), again consistent with a variable-level test. Fourth, the SIMPLIFY-1 subgroup event totals vary between 137 and 139 across blocks (derived), which is consistent with missing covariates but is not explained in the text.

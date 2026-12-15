# Audit Report: Hospital costs associated with vagus nerve stimulation and medical treatment in pediatric patients with refractory epilepsy.

- Work ID: `appl-pmc9311159`
- Track: `applied-econ`
- DOI: `10.1111/epi.17208`
- PMCID: `PMC9311159`
- Journal: Epilepsia

## Target Work & Canonical Source Anchors

- `pmc_pmc9311159` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9311159&retmode=xml` (SHA-256: `7df86b43cfe383f1ead6e0ea7ce52a65ed4df4ddbc1f9d8195fdcff19744aa1a`)

The target is a 2022 Epilepsia study comparing hospital-based costs for pediatric patients with refractory epilepsy treated with antiseizure medications plus vagus nerve stimulation (VNS) against patients treated with antiseizure medications only. The data are drawn from the Pediatric Health Information System database, and the analysis uses a difference-in-differences design with a two-part model. The audit uses one canonical source, the PMC JATS XML anchored above. Precheck found three tables, one figure, and one supplement reference. Table 1 gives baseline characteristics for the two cohorts. Table 2 gives unadjusted geometric mean costs. Table 3 gives difference-in-differences model output. The paper states the two cohort sizes directly in the results: "This study included 1113 patients who received ASMs plus VNS and 3471 patients who received ASMs only." The figure was not used for any value in this audit.

## Audited Claims & Verbatim Quotes

The audited claim is that the baseline counts in Table 1 are internally consistent with the two printed cohort sizes, 1113 for the VNS cohort and 3471 for the ASM-only cohort. The methods state the inclusion population: "Patients treated with ASMs only or ASMs plus VNS were included in the study." Two categorical variables were checked as complete splits of the cohort: sex (Table 1 rows Male and Female) and comorbidity with CCCs (rows No and Yes). The source locators for both checks are the Table 1 block as extracted by `desk.py quote`.

## Deterministic Forensic Verification

Check 1 (`supplement_conservation`, `denominator_conservation`) uses the sex split. The printed Male and Female counts in the Total column are 2477 and 2107, which sum to 4584. The cohort total of 4584 is derived as 1113 plus 3471, both printed, so the gap is 0. Within cohorts, the VNS counts 640 and 473 sum to 1113, and the ASM-only counts 1837 and 1634 sum to 3471. The printed percentages reproduce: 2477 of 4584 is 54.04%, printed 54.0; 2107 of 4584 is 45.96%, printed 46.0; 640 of 1113 is 57.50%, printed 57.5; 473 of 1113 is 42.50%, printed 42.5; 1837 of 3471 is 52.92%, printed 52.9; and 1634 of 3471 is 47.08%, printed 47.1. The printed counts are exact integers, and each percentage is printed to one decimal place, so its rounding bound is plus or minus 0.05 points. Every derived value lies within its bound.

Check 2 (`supplement_conservation`, `denominator_conservation`) uses the comorbidity split. The printed No and Yes counts are 850 and 3734, which sum to the same derived total of 4584, so the gap is 0. Within cohorts, the VNS counts 43 and 1070 sum to 1113, and the ASM-only counts 807 and 2664 sum to 3471. The printed percentages reproduce: 18.54% for the Total No count (printed 18.5), 81.46% for Total Yes (printed 81.5), 3.86% for VNS No (printed 3.9), 96.14% for VNS Yes (printed 96.1), 23.25% for ASM-only No (printed 23.2), and 76.75% for ASM-only Yes (printed 76.8). Each derived value lies within its one-decimal rounding bound.

Discrepancies seen and not counted are listed here. In the age block, the ASM-only count for ages 12 to 17 is printed as 1026. The VNS count of 336 and the Total count of 997 imply 661 (derived). The printed percentage of 19.1 corresponds to about 663. The ASM-only age column sums to 3836 rather than 3471. This is a single-cell discrepancy and was not counted, and the age mean was not counted either because it shares this variable with the age-count block. In the insurance block, the ASM-only Other count is printed as 311. The Total count of 315 minus the VNS count of 82 implies 233 (derived), and the printed 6.7% corresponds to 233 (233 of 3471 is 6.71%). The ASM-only insurance column sums to 3549 rather than 3471. Also not counted are three percentages that miss their one-decimal rounding bound by less than 0.2 points: the VNS inpatient share (312 of 1113 is 28.03%, printed 28.1), the VNS Hispanic share (190 of 1113 is 17.07%, printed 17.0), and the ASM-only Midwest share (907 of 3471 is 26.13%, printed 26.2).

The layout of Table 2 also contains an apparent extraction artifact. In the all-cause inpatient row, the VNS post-index cell carries an extra value of $2978, and the outpatient post-index interval ($2393, $3706) appears one cell to the right of where its value would be expected. This was recorded as a discrepancy and not counted. In Table 3, the all-cause VNS inpatient first-part odds ratio is printed as 5.63 with interval (4.17, 7.63). The geometric midpoint of the printed bounds is 5.64, and the derived midpoint range is 5.635 to 5.646, against a printed rounding range of 5.625 to 5.635. The miss is about 0.0004 at the boundary, well under 0.2 points, and was not counted. The Table 3 marginal-effect intervals have midpoints that match their printed point estimates, for example 12838 for VNS post-versus-pre total costs from the interval (8171, 17505).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is a sum of printed category counts against a cohort size. For the two checks the sum equals the derived total exactly, so no counterfactual value is needed to reproduce the printed counts. Because the counts are exact integers, the only rounding slack is in the printed percentages, which are given to one decimal place, and every percentage that was checked lies within its bound.

For the two discrepant cells, the value that reconciles each row is derived from the printed totals and cohort columns. In the age block, the ASM-only ages 12 to 17 count that reconciles the row with its Total of 997 and VNS count of 336 is 661, derived. The printed 1026 differs from that value by 365, and the age column would then sum to 3471. In the insurance block, the ASM-only Other count that reconciles the row is 233, derived from 315 minus 82. The printed 311 differs by 78. Both corrected values also match the printed ASM-only percentages within rounding for the insurance row and within about 0.1 points for the age row. These values are reported only as the reconciling figures implied by the printed totals. They are not offered as the intended published values.

## Falsification Checks & Alternative Explanations

The paper declares exclusion of patients with cranial surgery and of patients with missing values on key variables. If such exclusions affected the sex or comorbidity splits, the subgroup counts would not sum to the cohort totals. They do sum, so no undisclosed exclusion is needed to explain these two splits. The declared exclusion count was set to 0 for both checks, consistent with the printed totals.

Two alternative explanations remain for the discrepant cells. The first is a transcription error in the single cell, which the totals and printed percentages both contradict, and which is consistent with the one-cell pattern seen in each affected row. The second is a different denominator for that category, which would need the printed row total to differ from the sum of its printed parts. The Total column of each affected row was checked against its parts, and the total does not support the printed cell value. Whole-row duplication was checked before any cloned-tuple reading, and no Table 1 row repeats another row's values. Precheck reported no cloned-tuple leads, no terminal-digit leads, and no ratio confidence-interval flags across five ratios scanned.

## Limitations & Scope of Verdict

The verdict covers two categorical reconciliations in Table 1: the sex split and the comorbidity split. The verdict does not assess the difference-in-differences model, the two-part model, the adjusted cost estimates, or the causal reading of the cost differences. The underlying PHIS data are not available to this audit, so the cost analysis could not be reproduced. The supplement, which precheck lists as one file, was not parsed. The figure was not used. The age and insurance cells that do not reconcile are reported as discrepancies, so the verdict does not extend to those blocks. The reference-integrity lookup returned an HTTP 429 response, so no citation check was completed. The main-text total of 4584 is derived from the two printed cohort sizes and is not printed as a single number in the paper.
